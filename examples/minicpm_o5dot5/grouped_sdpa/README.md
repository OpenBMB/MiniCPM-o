# Grouped SDPA for MiniCPM-o 5.5 streaming

This experiment uses PyTorch views to share two KV heads across 16 query
heads. It targets long single-stream contexts on Volta (SM 7.0) with FP16
attention. The text model still builds its usual masks and updates its own
dynamic cache. Linear attention, vision and speech modules are unchanged.

| Query tokens | Total KV length | Required mask | Layout |
| --- | --- | --- | --- |
| 1 | 3,072-7,680 | None | Two math SDPA calls with eight query heads each |
| 10 | 2,048-7,680 | Shared boolean | Group by KV head and broadcast over eight heads |
| 65 | 2,048-7,680 | Shared boolean | Broadcast over the batch axis to keep the KV head stride nonzero |

The 65-token layout is deliberate. A zero head stride can give the last row
of a partial tile the wrong mask on Volta. The regression changes just the last
row to make that error visible. The 65-row path also declines already broadcast KV heads.
Both prefill layouts restore the original
query-head order before the output projection.

## Use with Transformers

Follow the [full-duplex example without tool calling](../../../docs/minicpm_o5dot5/transformers.md#full-duplex-without-tool-calling).
Use Transformers 5.27.0, PyTorch 2.10 and an eval-mode model with
`attn_implementation="sdpa"` and FP16 attention activations. The guide's BF16
default will fall back. Keep `enable_accel`, graph capture and compilation off.
Place this directory on the Python import path. After `model = model.as_duplex()`
and the guide's video and reference audio setup, run the session inside the context.

```python
from grouped_sdpa import grouped_sdpa

with torch.no_grad(), grouped_sdpa(model.model.llm) as hits:
    model.prepare(
        prefix_system_prompt="Streaming Omni Conversation.",
        ref_audio=ref_audio,
        prompt_wav_path=ref_audio_path,
    )
    for index, audio in enumerate(audio_segments):
        frame = video_frames[index] if index < len(video_frames) else None
        model.streaming_prefill(
            audio_waveform=audio, frame_list=[frame] if frame is not None else [],
            max_slice_nums=1, batch_vision_feed=False,
        )
        result = model.streaming_generate(
            prompt_wav_path=ref_audio_path, max_new_speak_tokens_per_chunk=20,
            decode_mode="sampling",
        )
        print(result["text"])
print(dict(hits))
```

The counts are optimized layer calls by query length. Short sessions can
produce an empty dictionary. Unsupported shapes, masks, backend choices or
extra attention options use Transformers SDPA. The backend guard uses
PyTorch's private selector and probes the repeated KV shape with a view.
Recheck outputs and actual kernel selection when changing library versions.

Use one idle model in a single process with no concurrent sessions or other
attention overrides. The context installs a temporary Transformers registry
key and gives only the target layers a copy of their configuration. Exit
restores the original objects, including on exceptions. Omit the context
for a baseline and start a fresh session with the same seed and inputs.
Compare outputs, hit counts, allocated memory and synchronized timings
before drawing device-specific conclusions.

## Offline regression

Run from this directory with PyTorch 2.10 and Transformers 5.27.0 on an x86
CPU with the default SDPA settings and CPU flash attention available.

```sh
OMP_NUM_THREADS=2 python -B test_grouped_sdpa.py
```

The test builds a random one-layer text model with the original head geometry.
It compares hidden states, logits and KV entries, checks the length limits,
and exercises exception cleanup. It selects math SDPA for the decode check.
No checkpoint, audio dependencies or GPU are required. CPU equality does
not establish CUDA equality or a speedup.

To repeat the cached forward and last-row mask checks on a Volta GPU, use
the same dependencies and run the command below. This uses the device's
default backend selection. The shape boundary tests still run on CPU.

```sh
MINICPM_SDPA_TEST_DEVICE=cuda python -B test_grouped_sdpa.py
```
