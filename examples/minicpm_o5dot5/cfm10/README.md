# A smaller streaming flow cache for MiniCPM-o 5.5

The StepAudio2 Token2wav streaming solver reserves space for 16 Euler steps.
With the default ten-step schedule, `solve_euler_chunk` writes indices 0 through 9
and returns a history view over **all** reserved steps. Copying the first ten
steps into independent storage also makes subsequent history copies smaller.
The solver, all 16 DiT layers, 1,000 frames of history, CNN cache and estimator
buffers stay unchanged.

## Try it

Use the [Transformers guide](../../../docs/minicpm_o5dot5/transformers.md)
with `minicpmo-utils[all]==2.0.5` and Transformers 5.27.0. Start with a fresh
model in eval mode and its processor. Skip the standalone `init_tts()` call.
The duplex constructor initializes Token2wav. With this directory on the Python
import path, replace the conversion in the full-duplex example without tool
calling with the following lines, before `prepare()`.

```python
from cfm_cache import compact_cfm_cache

model = model.as_duplex(generate_audio=True, n_timesteps=10)
saved = compact_cfm_cache(model.model.tts.audio_tokenizer)
print(f"CFM buffer reduction: {saved / 2**20:.1f} MiB")
```

Continue with the guide's normal prompt and streaming loop. Use a single idle
instance with no live prompt, external cache references, compilation or CUDA
graphs. Do not switch schedules or reuse a prompt from another decoder.
The helper guards the time grid on every chunk. If setup or a guard fails,
discard the instance. Restart without the helper to restore the default path.

The FP32 buffer goes from 2,000 to 1,250 MiB. Allow **1,250 MiB extra** during
the copy. A contiguous slice alone would retain the entire allocation. The
reported difference counts tensor storage only. CUDA allocator reservations,
free device memory and latency can change independently.

## Offline check

Run `python -B test_cfm_cache.py` here with PyTorch. The test scales down the
buffer, compares prompt and continuation writes, and checks ownership and
schedule errors. It needs no weights. For a device comparison, run two fresh
processes with identical inputs and seeds, then compare generated codes and
audio and record peak and steady-state allocated memory separately.
