"""Offline CPU or Volta regression using a random single-layer Transformers backbone."""

import os
import unittest
from unittest.mock import patch
from contextlib import nullcontext

import torch
from torch.nn.attention import SDPBackend, sdpa_kernel
from transformers import AutoConfig, AutoModelForCausalLM, DynamicCache

from grouped_sdpa import ALL_ATTENTION_FUNCTIONS, _eligible, _NAME, grouped_sdpa


def tiny_model():
    config = AutoConfig.for_model(
        "qwen3_5_moe_text",
        hidden_size=32,
        num_hidden_layers=1,
        num_experts=4,
        num_experts_per_tok=2,
        moe_intermediate_size=16,
        shared_expert_intermediate_size=32,
        num_attention_heads=16,
        head_dim=256,
        num_key_value_heads=2,
        vocab_size=64,
        layer_types=["full_attention"],
        rope_parameters={
            "rope_type": "default",
            "rope_theta": 10000.0,
            "mrope_section": [8, 12, 12],
            "partial_rotary_factor": 0.25,
        },
    )
    return AutoModelForCausalLM.from_config(config, attn_implementation="sdpa").half().eval()


class GroupedTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.manual_seed(17)
        cls.device = torch.device(os.getenv("MINICPM_SDPA_TEST_DEVICE", "cpu"))
        cls.llm = tiny_model().to(cls.device)
        cls.layer = cls.llm.model.layers[0].self_attn

    @torch.no_grad()
    def test_cached_forward(self):
        history = torch.randn(2, 1, 2, 3071, 256).half().to(self.device)
        inputs = [torch.randn(1, n, 32).half().to(self.device) for n in (1, 10, 65, 2)]

        def run():
            cache = DynamicCache(config=self.llm.config)
            cache.update(*history.clone(), 0)
            outputs = []
            for x in inputs:
                start = cache.get_seq_length()
                pos = torch.arange(start, start + x.size(1), device=x.device)[None]
                # Exercise the math-only split even on CPUs with fused decode.
                force_math = x.size(1) == 1 and x.device.type == "cpu"
                backend = sdpa_kernel(SDPBackend.MATH) if force_math else nullcontext()
                with backend:
                    out = self.llm(
                        inputs_embeds=x, position_ids=pos, cache=cache,
                        return_dict=True, output_hidden_states=True,
                    )
                outputs.extend([out.logits, out.hidden_states[-1]])
            return outputs + [cache.layers[0].keys, cache.layers[0].values]

        expected = run()
        with grouped_sdpa(self.llm) as hits:
            actual = run()
            self.assertEqual(hits, {1: 1, 10: 1, 65: 1})
        for a, b in zip(expected, actual, strict=True):
            torch.testing.assert_close(a, b, rtol=0, atol=0)

    @torch.no_grad()
    def test_head_order_and_mask(self):
        for width in (10, 65):
            q = torch.randn(1, width, 16, 256).half().to(self.device).transpose(1, 2)
            k, v = torch.randn(2, 1, 2, 2048, 256).half().to(self.device)
            mask = torch.ones(1, 1, width, 2048, dtype=torch.bool, device=self.device).tril_(2048 - width)
            mask[..., -1, ::3] = False
            args = (self.layer, q, k, v, mask)
            opts = dict(dropout=0.0, scaling=1 / 16)
            expected, _ = ALL_ATTENTION_FUNCTIONS["sdpa"](*args, **opts)
            with grouped_sdpa(self.llm) as hits:
                call = ALL_ATTENTION_FUNCTIONS[self.layer.config._attn_implementation]
                actual, weights = call(*args, **opts)
                self.assertIsNone(weights)
                self.assertTrue(actual.is_contiguous())
                self.assertEqual(hits, {width: 1})
                torch.testing.assert_close(actual, expected, rtol=0, atol=0)
                with patch.object(torch, "_fused_sdp_choice", None):
                    fallback, _ = call(*args, **opts)
                torch.testing.assert_close(fallback, expected, rtol=0, atol=0)
                # Extra attention semantics must go through Transformers.
                with self.assertRaises(ValueError):
                    call(*args, softcap=1.0, **opts)
                self.assertEqual(hits, {width: 1})

    @torch.no_grad()
    def test_limits(self):
        k, v = torch.empty(2, 1, 2, 7681, 256, dtype=torch.float16)
        for width, minimum in [(1, 3072), (10, 2048), (65, 2048)]:
            q = torch.empty(1, 16, width, 256, dtype=torch.float16)
            for length in (minimum - 1, minimum, 7680, 7681):
                mask = torch.ones(1, 1, width, length, dtype=torch.bool) if width > 1 else None
                args = (k[:, :, :length], v[:, :, :length], mask)
                self.assertEqual(_eligible(q, *args), minimum <= length <= 7680)
                self.assertFalse(_eligible(q.float(), *args))
                with torch.enable_grad():
                    self.assertFalse(_eligible(q, *args))
                if mask is not None:
                    self.assertFalse(_eligible(q, *args[:2], mask.float()))
                    self.assertFalse(_eligible(q, *args[:2], None))

    @torch.no_grad()
    def test_zero_head_stride(self):
        q = torch.empty(1, 16, 65, 256, dtype=torch.float16)
        k, v = torch.empty(2, 1, 2, 2048, 256, dtype=torch.float16)
        mask = torch.ones(1, 1, 65, 2048, dtype=torch.bool)
        self.assertFalse(_eligible(q, k[:, :1].expand_as(k), v, mask))
        self.assertFalse(_eligible(q, k, v[:, :1].expand_as(v), mask))

    def test_cleanup_after_exception(self):
        config = self.layer.config
        native = ALL_ATTENTION_FUNCTIONS["sdpa"]
        with self.assertRaises(InterruptedError):
            with grouped_sdpa(self.llm):
                self.assertIs(self.llm.model.config, config)
                raise InterruptedError
        self.assertIs(self.layer.config, config)
        self.assertIs(ALL_ATTENTION_FUNCTIONS["sdpa"], native)
        self.assertNotIn(_NAME, ALL_ATTENTION_FUNCTIONS)


if __name__ == "__main__":
    unittest.main()
