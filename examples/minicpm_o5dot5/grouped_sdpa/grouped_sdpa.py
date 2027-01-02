"""Opt-in grouped SDPA for MiniCPM-o 5.5's eager Transformers text backbone."""

from collections import Counter
from contextlib import contextmanager, ExitStack
from copy import copy

import torch
from torch.nn.attention import SDPBackend
from torch.nn.functional import scaled_dot_product_attention as sdpa
from transformers.integrations.sdpa_attention import sdpa_attention_forward, use_gqa_in_sdpa
from transformers.models.qwen3_5_moe.modeling_qwen3_5_moe import (
    ALL_ATTENTION_FUNCTIONS,
    Qwen3_5MoeAttention,
)


_SCALE = 1 / 16
_NAME = "minicpmo_5_5_grouped_sdpa"


def _eligible(q, k, v, mask):
    if q.ndim != 4 or k.ndim != 4 or torch.is_grad_enabled() or torch.compiler.is_compiling():
        return False
    width, length = q.size(2), k.size(2)
    if (
        width not in (1, 10, 65)
        or not (3072 if width == 1 else 2048) <= length <= 7680
        or q.shape != (1, 16, width, 256)
        or k.shape != v.shape
        or k.shape != (1, 2, length, 256)
        or not q.dtype == k.dtype == v.dtype == torch.float16
        or not q.device == k.device == v.device
        or q.device.type not in ("cpu", "cuda")
        or any(t.layout != torch.strided or t.stride(-1) != 1 for t in (q, k, v))
        or torch.is_autocast_enabled(q.device.type)
    ):
        return False
    # The final tile of a 65-row mask needs distinct KV head strides.
    if width == 65 and (k.stride(1) == 0 or v.stride(1) == 0):
        return False
    if q.is_cuda:
        with torch.cuda.device(q.device):
            if torch.cuda.get_device_capability(q.device) != (7, 0) or torch.cuda.is_current_stream_capturing():
                return False
    if width == 1:
        return mask is None and use_gqa_in_sdpa(mask, k, v)
    return (
        isinstance(mask, torch.Tensor)
        and mask.shape == (1, 1, width, length)
        and mask.dtype == torch.bool
        and mask.device == q.device
        and mask.layout == torch.strided
        and mask.is_contiguous()
        and not use_gqa_in_sdpa(mask, k, v)
    )


def _grouped(q, k, v, mask):
    # Decline if the SDPA backend selector is unavailable or the dispatch changes.
    selector = getattr(torch, "_fused_sdp_choice", None)
    if selector is None:
        return None

    def choose(*args, **kwargs):
        try:
            return selector(*args, **kwargs)
        except (RuntimeError, TypeError):
            return None

    width = q.size(2)
    if width == 1:
        groups = [(q[:, i * 8:(i + 1) * 8], k[:, i:i + 1], v[:, i:i + 1]) for i in range(2)]
        if choose(q, k, v, scale=_SCALE, enable_gqa=True) != int(SDPBackend.MATH):
            return None
        if any(choose(*group, scale=_SCALE) != int(SDPBackend.MATH) for group in groups):
            return None
        outputs = [sdpa(*group, scale=_SCALE) for group in groups]
        return torch.cat(outputs, dim=1).transpose(1, 2).contiguous()

    # Probe the repeated head count without allocating two 16-head tensors.
    expected = int(SDPBackend.EFFICIENT_ATTENTION if q.is_cuda else SDPBackend.FLASH_ATTENTION)
    probe = [t[:, :1].expand(-1, 16, -1, -1) for t in (k, v)]
    if choose(q, *probe, mask, scale=_SCALE) != expected:
        return None

    queries = q.view(2, 8, width, 256)
    if width == 65:
        # Keep a nonzero KV head stride for the final single-row tile.
        queries = queries.transpose(0, 1)
        keys, values = (t.expand(8, -1, -1, -1) for t in (k, v))
    else:
        keys, values = (t.transpose(0, 1).expand(-1, 8, -1, -1) for t in (k, v))
    if choose(queries, keys, values, mask, scale=_SCALE) != expected:
        return None
    out = sdpa(queries, keys, values, attn_mask=mask, scale=_SCALE)
    if width == 65:
        out = out.transpose(0, 1)
    return out.permute(2, 0, 1, 3).contiguous().view(1, width, 16, 256)


@contextmanager
def grouped_sdpa(llm):
    """Wrap one idle model's full-attention layers. Count optimized calls by query length."""
    hits = Counter()
    targets = [m for m in llm.model.modules() if type(m) is Qwen3_5MoeAttention]
    if not targets or llm.training or getattr(llm, "_llm_runner", None) is not None:
        raise ValueError("Expected an eager MiniCPM-o 5.5 text backbone in eval mode")
    for layer in targets:
        cfg = layer.config
        if (
            cfg.model_type != "qwen3_5_moe_text"
            or cfg._attn_implementation != "sdpa"
            or not layer.is_causal or layer.scaling != _SCALE
            or (cfg.num_attention_heads, cfg.num_key_value_heads, layer.num_key_value_groups, layer.head_dim)
            != (16, 2, 8, 256)
        ):
            raise ValueError("Unsupported full-attention configuration")

    def attention(module, query, key, value, attention_mask, **kwargs):
        if (
            not module.training
            and kwargs.get("dropout") == 0 and kwargs.get("scaling") == _SCALE
            and kwargs.keys() <= {"dropout", "scaling", "position_ids", "use_cache", "output_hidden_states"}
            and _eligible(query, key, value, attention_mask)
        ):
            out = _grouped(query, key, value, attention_mask)
            if out is not None:
                hits[query.size(2)] += 1
                return out, None
        return sdpa_attention_forward(module, query, key, value, attention_mask, **kwargs)

    # Keep the model's mask builder on SDPA. Only the attention modules see
    # the temporary key, and the existing SDPA entry is never overwritten.
    registry = ALL_ATTENTION_FUNCTIONS
    if _NAME in registry or registry["sdpa"] is not sdpa_attention_forward:
        raise RuntimeError("Attention registry already customized")
    with ExitStack() as stack:
        registry[_NAME] = attention
        stack.callback(registry.__delitem__, _NAME)
        for layer in targets:
            local = copy(layer.config)
            local._attn_implementation = _NAME
            stack.callback(setattr, layer, "config", layer.config)
            layer.config = local
        yield hits
