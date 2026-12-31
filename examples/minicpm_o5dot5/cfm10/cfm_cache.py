"""Compact the ten-step streaming flow cache before the first duplex prompt."""

import torch
from torch.multiprocessing.reductions import StorageWeakRef


# Euler steps, DiT layers, CFG batch, heads, frames, packed K/V.
_LAYOUT = (16, 16, 2, 8, 1000, 128)
_STEPS = 10


@torch.no_grad()
def compact_cfm_cache(tokenizer):
    """Install once on a fresh Token2wav instance. Return released storage bytes."""
    decoder = tokenizer.flow.decoder
    old = decoder.att_cache_buffer
    if (
        tokenizer.n_timesteps != _STEPS
        or tokenizer.stream_cache is not None
        or decoder.training
        or decoder.estimator.use_cuda_graph
        or "solve_euler_chunk" in vars(decoder)
        or decoder._buffers.get("att_cache_buffer") is not old
        or "att_cache_buffer" not in decoder._non_persistent_buffers_set
        or old.shape != _LAYOUT
        or old.dtype not in (torch.float32, torch.float16, torch.bfloat16)
        or old.device.type not in ("cpu", "cuda")
        or old.requires_grad
        or not old.is_contiguous()
        or old._base is not None
        or old.storage_offset() != 0
        or old.untyped_storage().nbytes() != old.nbytes
    ):
        raise RuntimeError("Expected a fresh ten-step Token2wav decoder with the original cache")
    if old.is_cuda:
        with torch.cuda.device(old.device):
            if torch.cuda.is_current_stream_capturing():
                raise RuntimeError("Compact the cache before CUDA graph capture")
            torch.cuda.synchronize(old.device)

    solve = decoder.solve_euler_chunk
    storage = StorageWeakRef(old.untyped_storage())
    # The prefix is already contiguous. Only a copy releases the unused steps.
    with torch.inference_mode(False), torch.no_grad():
        cache = old[:_STEPS].clone(memory_format=torch.contiguous_format)
    saved = old.nbytes - cache.nbytes
    if cache.stride() != old.stride():
        raise RuntimeError("Unexpected cache strides")
    decoder.att_cache_buffer = cache
    del old
    if not storage.expired():
        raise RuntimeError("Original cache still in use. Discard this decoder")

    def solve_chunk(x, t_span, *args, **kwargs):
        if tokenizer.n_timesteps != _STEPS or t_span.shape != (_STEPS + 1,):
            raise RuntimeError("Compact cache requires exactly ten Euler steps")
        if decoder.att_cache_buffer is not cache or decoder.training or decoder.estimator.use_cuda_graph:
            raise RuntimeError("Decoder changed after cache compaction")
        result = solve(x, t_span, *args, **kwargs)
        history = result[2]
        if (
            history.data_ptr() != cache.data_ptr()
            or history.stride() != cache.stride()
            or history.shape[:4] != cache.shape[:4]
            or history.shape[5:] != cache.shape[5:]
            or history.dtype != cache.dtype
        ):
            raise RuntimeError("Unexpected streaming attention history")
        return result

    decoder.solve_euler_chunk = solve_chunk
    return saved
