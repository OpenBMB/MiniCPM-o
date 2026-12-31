"""Offline CPU checks with a small non-persistent scratch buffer."""

import unittest
from types import SimpleNamespace
from unittest.mock import patch

import torch

import cfm_cache


SHAPE = (16, 16, 2, 2, 7, 4)


class Decoder(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.estimator = SimpleNamespace(use_cuda_graph=False)
        self.register_buffer("att_cache_buffer", torch.randn(SHAPE), persistent=False)
        self.register_buffer("cnn_cache_buffer", torch.zeros(16), persistent=False)

    def solve_euler_chunk(self, x, t_span, start=0):
        end = start + x.size(-2)
        for step in range(len(t_span) - 1):
            self.att_cache_buffer[step, ..., start:end, :] = x + step
        return x, self.cnn_cache_buffer, self.att_cache_buffer[..., :end, :]


def make_tokenizer():
    return SimpleNamespace(n_timesteps=10, stream_cache=None, flow=SimpleNamespace(decoder=Decoder().eval()))


@patch.object(cfm_cache, "_LAYOUT", SHAPE)
class CacheTest(unittest.TestCase):
    def test_stream(self):
        tok = make_tokenizer()
        decoder = tok.flow.decoder
        reference = Decoder()
        original = decoder.att_cache_buffer.clone()
        cnn = decoder.cnn_cache_buffer
        with torch.inference_mode():
            saved = cfm_cache.compact_cfm_cache(tok)
        cache = decoder.att_cache_buffer
        self.assertEqual(saved, original[10:].nbytes)
        self.assertEqual(cache.untyped_storage().nbytes(), original[:10].nbytes)
        self.assertEqual(cache.stride(), original.stride())
        self.assertTrue(torch.equal(cache, original[:10]))
        self.assertNotIn("att_cache_buffer", decoder.state_dict())
        for start, length in [(0, 2), (2, 5)]:
            x = torch.randn(length, 4)
            times = torch.linspace(0, 1, 11)
            expected = reference.solve_euler_chunk(x, times, start)[2][:10]
            _, actual_cnn, actual = decoder.solve_euler_chunk(x, t_span=times, start=start)
            self.assertTrue(torch.equal(actual, expected))
            self.assertIs(actual_cnn, cnn)
            self.assertEqual(actual.data_ptr(), cache.data_ptr())

    def test_wrong_schedule_fails_before_write(self):
        tok = make_tokenizer()
        decoder = tok.flow.decoder
        cfm_cache.compact_cfm_cache(tok)
        before = decoder.att_cache_buffer.clone()
        for points in (10, 12):
            with self.assertRaises(RuntimeError):
                decoder.solve_euler_chunk(torch.zeros(1, 4), torch.arange(points))
        self.assertTrue(torch.equal(before, decoder.att_cache_buffer))

    def test_rejects_live_or_incompatible_cache(self):
        for change in ("stream", "steps", "graph", "training", "layout", "alias"):
            with self.subTest(change=change):
                tok = make_tokenizer()
                decoder = tok.flow.decoder
                if change == "stream":
                    tok.stream_cache = {}
                elif change == "steps":
                    tok.n_timesteps = 12
                elif change == "graph":
                    decoder.estimator.use_cuda_graph = True
                elif change == "training":
                    decoder.train()
                elif change == "layout":
                    decoder.att_cache_buffer = torch.zeros(16, 2, 8, 1000, 128)
                else:
                    alias = decoder.att_cache_buffer.detach()
                    self.assertEqual(alias.shape, SHAPE)
                with self.assertRaises(RuntimeError):
                    cfm_cache.compact_cfm_cache(tok)


if __name__ == "__main__":
    unittest.main()
