[← MiniCPM-o 5.5 Quick start](../minicpm_o5dot5_en.md#quick-start)

# Inference with Transformers

Run MiniCPM-o 5.5 on NVIDIA GPUs with `transformers>=5.27.0` (tested with Python 3.12). Start with [setup](#getting-started), then [compare interaction modes](#interaction-modes) to choose the right interface.

## Guide Contents

| Section | Examples |
| --- | --- |
| [Getting started](#getting-started) | [Dependency installation](#dependency-installation) · [Model initialization](#model-initialization) |
| [Interaction modes](#interaction-modes) | [Full-duplex with tool calling](#full-duplex-with-tool-calling) · [Full-duplex without tool calling](#full-duplex-without-tool-calling) · [Half-duplex](#half-duplex) |
| [Multimodal tasks](#multimodal-tasks) | [Speech and audio](#speech-and-audio) · [Visual understanding](#visual-understanding) |
| [Advanced usage](#advanced-usage) | [Turn-based generation options](#generation-options) · [Batch input](#batch-input) · [Structured message content](#structured-content-input) |
| [Inference acceleration](#inference-acceleration) | [Single GPU](#single-gpu-acceleration) · [Tensor parallelism](#tensor-parallelism) · [Expert parallelism](#expert-parallelism) |

## Getting Started

Run examples that use `assets/` from the model repository root with the sample files downloaded.

### Dependency Installation

<details>
<summary>Click to show dependency installation</summary>

**Without TTS or streaming inference:**

```bash
pip install "transformers>=5.27.0" accelerate torch torchaudio "minicpmo-utils>=2.0.5"
```

**With TTS, streaming inference, or single-GPU acceleration (`minicpmo.accel`), or `serve`:**

```bash
pip install "transformers>=5.27.0" accelerate torch torchaudio "minicpmo-utils[all]>=2.0.5"
```

Optional kernel acceleration for the Gated DeltaNet (GDN) layers of the LLM (`causal_conv1d` for the conv path, `flash-linear-attention` / `fla` for the gated delta rule):

```bash
pip install causal-conv1d flash-linear-attention
```

`transformers` picks them up automatically and otherwise falls back to the PyTorch reference implementation. `flash-linear-attention` pulls in `fla-core`. CUDA kernels require a matching `nvcc`/CUDA toolkit at build time.

**Note:** FFmpeg is required for video frame extraction (`get_video_frame_audio_segments` with `use_ffmpeg=True`) and video generation (`generate_duplex_video`). For more information, visit the [official FFmpeg website](https://ffmpeg.org/).

**macOS (Homebrew):**

```bash
brew install ffmpeg
```

**Ubuntu/Debian:**

```bash
sudo apt update && sudo apt install ffmpeg
# Optional: CJK fonts for rendering Chinese subtitles in generate_duplex_video
sudo apt install -y fontconfig fonts-wqy-microhei
```

</details>

### Model Initialization

The examples below use the resulting `model` unless they load their own.

<details>
<summary>Click to show model initialization</summary>

```python
import torch
from transformers import AutoModel, AutoProcessor

model_path = "openbmb/MiniCPM-o-5_5"

# Load omni model (default: init_vision=True, init_audio=True, init_tts=True)
# For vision-only: set init_audio=False and init_tts=False
# For audio-only: set init_vision=False
model = AutoModel.from_pretrained(model_path, trust_remote_code=True, attn_implementation="sdpa", dtype=torch.bfloat16, init_vision=True, init_audio=True, init_tts=True)
model.eval().cuda()

# Optional: attach processor once to avoid reloading on first chat()/streaming call
processor = AutoProcessor.from_pretrained(model_path, trust_remote_code=True)
model.prepare_processor(processor=processor)

# Initialize TTS vocoder (Token2wav) for audio output
model.init_tts()

# Switch to full-duplex mode and back to simplex
duplex_model = model.as_duplex()
model = duplex_model.as_simplex(reset_session=True)

# Switch to FC full-duplex mode (slot protocol with tool calling) and back to simplex
model = model.as_fc_duplex(generate_audio=True)
model = model.as_simplex(reset_session=True)
```

</details>

## Interaction Modes

In **full-duplex** mode, the model keeps processing input while it responds. In **half-duplex** mode, it waits for the user’s turn to end before replying, even when the reply is streamed. Both support speech-only and omni (audio and video) conversations.

| Interaction mode | Python interface | When to use it |
| --- | --- | --- |
| [Full-duplex with tool calling](#full-duplex-with-tool-calling) | `model.as_fc_duplex()` | The agent needs to call tools while the conversation continues. |
| [Full-duplex without tool calling](#full-duplex-without-tool-calling) | `model.as_duplex()` | The model should keep listening while speaking, without calling tools. |
| [Half-duplex](#half-duplex) | `model.chat()` or `model.streaming_prefill()` followed by `model.streaming_generate()` | The user and model take turns. The model can return a complete reply or stream it. |

### Full-Duplex with Tool Calling

`FcDuplex` can reason and call tools during a live conversation. Each one-second unit runs `streaming_prefill` → `streaming_spoken_generate` → `streaming_non_spoken_generate` (zero or more times) → `finalize_unit`. See `fc_protocol.py` for the protocol types.

<details>
<summary>Common setup for Scenarios 2 and 3</summary>

Define the weather tool for both scenarios. For Scenario 2, replace `audio_units` with one-second chunks of 16 kHz mono audio in `float32` format. Scenario 3 uses `input_mode="omni"` and reads synchronized audio and video frames from the same file.

```python
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
                "required": ["city"],
            },
        },
    }
]

audio_units = [...]  # list of 1s 16kHz float32 mono arrays
```

</details>

<details>
<summary>Scenario 1 · OmniLiveAct with streaming tool calls</summary>

A streaming case from OmniLiveAct: one instruction in the audio stream, two visual triggers, a `count` tool and two distractors. `assets/example_case/` ships `data/case.json` (system prompt, tools, expected actions), `data/audio_16k.wav`, `data/frames/` (30 frames at 1 fps) and `example_usage.py` (loaders + a deterministic `LocalToolWorld` sandbox). Set `model_path` to the local directory containing `assets/example_case/`. This example uses its own tools from `case.json`.

```python
import json
import sys
from pathlib import Path

example_dir = str(Path(model_path) / "assets" / "example_case")
sys.path.insert(0, example_dir)
from example_usage import (
    load_case, load_audio_16k, load_frames,
    audio_unit_count, iter_audio_units, frame_for_unit, LocalToolWorld,
)

case = load_case(Path(example_dir), {})
audio, frames = load_audio_16k(case.audio_path), load_frames(case.frames_dir)
sr, unit_sec, drain_units = 16000, 1.0, 5
total_units = audio_unit_count(len(audio) / sr, unit_sec) + drain_units

fc = model.as_fc_duplex(generate_audio=False, decode_mode="greedy")
fc.prepare(
    prefix=case.system_prompt,
    tools=case.tools,
    generate_audio=False,
    input_mode="omni",
)
world = LocalToolWorld()
world.set_case(case)

pending = None
for unit_idx, pcm in enumerate(iter_audio_units(audio, int(sr * unit_sec), total_units)):
    fc.streaming_prefill(
        audio_waveform=pcm,
        frame_list=[frame_for_unit(frames, unit_idx)],
        sample_rate=sr,
        tool_responses=pending,
    )
    pending = None
    spoken = fc.streaming_spoken_generate(
        max_tokens=64,
        decode_mode="greedy",
        tts_pad_protocol="revised",
        decoding_policy="constrained_decoding",
    )
    if not spoken["is_listen"] and spoken["text"]:
        print(f"[{unit_idx}] speak>", spoken["text"])
    non_spoken = fc.streaming_non_spoken_generate(
        max_tokens=45 if spoken["is_listen"] else 25,
        decode_mode="greedy",
        decoding_policy="constrained_decoding",
    )
    if not non_spoken["terminated"]:
        fc.streaming_non_spoken_generate(close_reason="budget_reached")
    spans = non_spoken["closed_spans"] + fc.finalize_unit()["closed_spans"]

    calls = {}
    for span in spans:
        if span["type"] == "tool_call" and not span["tool_call"]["error"]:
            c = span["tool_call"]
            calls.setdefault((c["name"], json.dumps(c["arguments"], sort_keys=True)), c)
    pending = []
    for (name, _), call in calls.items():
        result = world.execute(name, call["arguments"], unit_time_sec=unit_idx * unit_sec)
        print(f"[{unit_idx}] tool> {name}({call['arguments']}) -> {result.get('text')}")
        pending.append({"call_id": f"call_{len(pending)}", "content": result.get("text")})
    pending = pending or None

fc.cleanup()
model = fc.as_simplex(reset_session=True)
```

`example_usage.py` also has an oracle mode that runs without a model (`python3 example_usage.py`); the loop above replaces that oracle block and keeps its loaders and `LocalToolWorld` unchanged. `LocalToolWorld.execute` returns `{"ok", "status", "tool", "result_id", "text", "matched_action_id"}`; `text` is the exact tool result the model expects back in `input_event_slot`.

</details>

<details>
<summary>Scenario 2 · Audio-only conversation</summary>

```python
fc = model.as_fc_duplex(generate_audio=True, decode_mode="greedy")
fc.prepare(
    language="zh",
    has_video=False,
    prefix=None, # set it as you want
    ref_audio="assets/ref_audio_zh.wav",  # ref audio path of system prompt
    task="You are operating in duplex Agent mode.",  # set it as you want to
    tools=tools,
    tts_prompt_audio_path="assets/ref_audio_zh.wav",
    generate_audio=True,
    input_mode="audio",  # 16kHz PCM only, no video frames
)

pending_tool_responses = None
call_idx = 0
for audio_unit in audio_units:
    fc.streaming_prefill(
        audio_waveform=audio_unit,
        sample_rate=16000,
        tool_responses=pending_tool_responses,
    )
    pending_tool_responses = None

    spoken = fc.streaming_spoken_generate(
        max_tokens=24,
        decode_mode="greedy",
        tts_pad_protocol="revised",            # "legacy" or "revised" (default)
        decoding_policy="raise_protocol_error",  # or "constrained_decoding"
    )
    if not spoken["is_listen"] and spoken["text"]:
        print("speak>", spoken["text"])

    non_spoken = fc.streaming_non_spoken_generate(max_tokens=25, decode_mode="greedy")

    unit_info = fc.finalize_unit()
    tool_responses = []
    for span in unit_info.get("closed_spans", []):
        if span.get("type") == "tool_call":
            call_idx += 1
            call = span["tool_call"]  # {"wire", "name", "arguments", "error"}
            tool_responses.append(
                {"call_id": f"call_{call_idx}", "content": {"weather": "Sunny, 24C"}}
            )
    pending_tool_responses = tool_responses or None

fc.cleanup()
model = fc.as_simplex(reset_session=True)
```

</details>

<details>
<summary>Scenario 3 · Omni conversation</summary>

```python
from minicpmo.utils import get_video_frame_audio_segments

video_path = "assets/omni_duplex1.mp4"
video_frames, audio_segments, _ = get_video_frame_audio_segments(video_path, stack_frames=1, use_ffmpeg=True, adjust_audio_length=True)

fc = model.as_fc_duplex(generate_audio=True, decode_mode="greedy")
fc.prepare(
    language="zh",
    has_video=True,
    prefix=None, # set it as you want
    ref_audio="assets/ref_audio_zh.wav",
    task="You are operating in duplex Agent mode.",  # set it as you want to
    tools=tools,
    tts_prompt_audio_path="assets/ref_audio_zh.wav",
    generate_audio=True,
    input_mode="omni",  # 16kHz PCM + exactly 1 video frame per unit
)

pending_tool_responses = None
call_idx = 0
for unit_idx in range(len(audio_segments)):
    fc.streaming_prefill(
        audio_waveform=audio_segments[unit_idx],
        frame_list=[video_frames[unit_idx]],
        sample_rate=16000,
        tool_responses=pending_tool_responses,
    )
    pending_tool_responses = None

    spoken = fc.streaming_spoken_generate(
        max_tokens=24,
        decode_mode="greedy",
        decoding_policy="raise_protocol_error",
    )
    if not spoken["is_listen"] and spoken["text"]:
        print("speak>", spoken["text"])

    non_spoken = fc.streaming_non_spoken_generate(max_tokens=25, decode_mode="greedy")

    unit_info = fc.finalize_unit()
    tool_responses = []
    for span in unit_info.get("closed_spans", []):
        if span.get("type") == "tool_call":
            call_idx += 1
            call = span["tool_call"]
            tool_responses.append(
                {"call_id": f"call_{call_idx}", "content": {"weather": "Sunny, 24C"}}
            )
    pending_tool_responses = tool_responses or None

fc.cleanup()
model = fc.as_simplex(reset_session=True)
```

</details>

### Full-Duplex without Tool Calling

Use this mode for continuous audio or video conversations without tool calls or concurrent reasoning.

<details>
<summary>Full-duplex video example without tool calling</summary>

```python
import librosa
import torch
from minicpmo.utils import generate_duplex_video, get_video_frame_audio_segments

model = model.as_duplex()

# Load video and reference audio
video_path = "assets/omni_duplex1.mp4"
ref_audio_path = "assets/ref_audio_zh.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)

# Extract video frames and audio segments
video_frames, audio_segments, stacked_frames = get_video_frame_audio_segments(video_path, stack_frames=1, use_ffmpeg=True, adjust_audio_length=True)

# Prepare duplex session with system prompt and voice reference
model.prepare(
    prefix_system_prompt="Streaming Omni Conversation.",
    ref_audio=ref_audio,
    prompt_wav_path=ref_audio_path,
)

results_log = []
timed_output_audio = []

# Process each 1-second unit in streaming fashion
for chunk_idx in range(len(audio_segments)):
    audio_chunk = audio_segments[chunk_idx] if chunk_idx < len(audio_segments) else None
    frame = video_frames[chunk_idx] if chunk_idx < len(video_frames) else None
    frame_list = []
    if frame is not None:
        frame_list.append(frame)
        if stacked_frames is not None and chunk_idx < len(stacked_frames) and stacked_frames[chunk_idx] is not None:
            frame_list.append(stacked_frames[chunk_idx])

    # Step 1: Streaming prefill
    model.streaming_prefill(
        audio_waveform=audio_chunk,
        frame_list=frame_list,
        max_slice_nums=1,  # Increase for HD mode (e.g., [2, 1] for stacked frames)
        batch_vision_feed=False,  # Set True for faster processing
    )

    # Step 2: Streaming generate (returns a dict per unit)
    result = model.streaming_generate(
        prompt_wav_path=ref_audio_path,
        max_new_speak_tokens_per_chunk=20,
        decode_mode="sampling",
    )

    if result["audio_waveform"] is not None:
        timed_output_audio.append((chunk_idx, result["audio_waveform"]))

    chunk_result = {
        "chunk_idx": chunk_idx,
        "is_listen": result["is_listen"],
        "text": result["text"],
        "end_of_turn": result["end_of_turn"],
        "current_time": result["current_time"],
        "audio_length": len(result["audio_waveform"]) if result["audio_waveform"] is not None else 0,
    }
    results_log.append(chunk_result)

    print("listen..." if result["is_listen"] else f"speak> {result['text']}")

# Generate output video with AI responses
# Install CJK fonts (fonts-noto-cjk or fonts-wqy-microhei) to render CJK subtitles correctly.
generate_duplex_video(
    video_path=video_path,
    output_video_path="duplex_output.mp4",
    results_log=results_log,
    timed_output_audio=timed_output_audio,
    output_sample_rate=24000,
)
```

**Interruption / session stop:**

```python
model.set_break_event()         # Interrupt the current speaking turn
model.clear_break_event()

model.set_session_stop()        # Stop the entire session (implies break)
model.clear_session_stop()
```

**Listen/speak decision controls:** Pass per-call overrides to `streaming_generate(...)` or configure via environment variables (read on every `prepare()`):

```python
result = model.streaming_generate(
    prompt_wav_path=ref_audio_path,
    ls_decision_mode="binary",
    speak_threshold=0.3,
)
```

| Environment Variable | Default | Description |
| --- | --- | --- |
| `MINICPMO_LS_DECISION_MODE` | `binary` | `binary` (renormalized over `{<\|listen\|>, <\|speak\|>}`) or `legacy` (full-vocab sampling) |
| `MINICPMO_LS_SPEAK_THRESHOLD` | `0.3` | Speak threshold in `(0, 1)` for `binary` mode |

</details>

### Half-Duplex

Choose [omni conversation](#omni-conversation) for audio and video together or [speech conversation](#speech-conversation) for audio alone. Both examples wait for the end of the user’s turn. For tool calls between turns, see [generation options](#generation-options).

The base model already supports half-duplex inference. Run `model = model.as_simplex(reset_session=True)` only when switching back from a full-duplex session. Skip that line in the examples below if you just initialized the model.

#### Omni Conversation

Pass a complete video to `model.chat()` or feed audio and frames in chunks with `model.streaming_prefill()` before calling `model.streaming_generate()`.

<details>
<summary>Complete video input with model.chat()</summary>

```python
model = model.as_simplex(reset_session=True)

# Optional: Set reference audio for voice cloning
ref_audio_path = "assets/ref_audio_en.wav"
sys_msg = model.get_sys_prompt(ref_audio=ref_audio_path, mode="omni", language="en")

# Use stack_frames=5 for high refresh rate mode
msg = {
    "role": "user",
    "content": [
        {
            "type": "video_url",
            "video_url": {"url": "assets/Skiing.mp4", "stack_frames": 1, "use_audio": True},
        }
    ],
}
msgs = [sys_msg, msg]

# Set generate_audio=True and output_audio_path to save TTS output
generate_audio = True
output_audio_path = "output.wav"

res = model.chat(
    msgs=msgs,
    max_new_tokens=4096,
    do_sample=True,
    temperature=0.7,
    use_tts_template=True,
    enable_thinking=False,
    omni_mode=True,  # Required for omni inference
    generate_audio=generate_audio,
    output_audio_path=output_audio_path,
    max_slice_nums=1,  # Increase for HD mode
)
print(res)
```

</details>

<details>
<summary>Chunked video input and streamed reply</summary>

```python
import librosa
import numpy as np
import soundfile as sf
import torch
from minicpmo.utils import get_video_frame_audio_segments

model = model.as_simplex(reset_session=True)

# Optional: Load reference audio for voice cloning
ref_audio_path = "assets/ref_audio_en.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)
model.init_token2wav_cache(ref_audio)

session_id = "demo"

# Extract video frames and audio segments (use stack_frames=5 for high refresh rate mode)
video_path = "assets/Skiing.mp4"
video_frames, audio_segments, stacked_frames = get_video_frame_audio_segments(
    video_path, stack_frames=1, use_ffmpeg=True, adjust_audio_length=True
)

# Build omni contents list
omni_contents = []
for i in range(len(video_frames)):
    omni_contents.append(video_frames[i])
    omni_contents.append(audio_segments[i])
    if stacked_frames is not None and stacked_frames[i] is not None:
        omni_contents.append(stacked_frames[i])

generate_audio = False
output_audio_path = "output.wav"

# Step 1: Prefill system prompt
sys_msg = model.get_sys_prompt(ref_audio=ref_audio, mode="omni", language="en")
model.streaming_prefill(session_id=session_id, msgs=[sys_msg])

# Step 2: Prefill omni chunks (is_last_chunk=True only for the last audio chunk)
audio_indices = [i for i, c in enumerate(omni_contents) if isinstance(c, np.ndarray)]
last_audio_idx = audio_indices[-1] if audio_indices else -1

for idx, content in enumerate(omni_contents):
    is_last_audio_chunk = idx == last_audio_idx
    msgs = [{"role": "user", "content": [content]}]
    model.streaming_prefill(session_id=session_id, msgs=msgs, omni_mode=True, is_last_chunk=is_last_audio_chunk)

# Step 3: Generate response
iter_gen = model.streaming_generate(session_id=session_id, generate_audio=generate_audio, use_tts_template=True, enable_thinking=False, do_sample=True)

audios = []
text = ""

if generate_audio:
    for wav_chunk, text_chunk in iter_gen:
        if wav_chunk is not None:
            audios.append(wav_chunk)
        text += text_chunk

    generated_waveform = torch.cat(audios, dim=-1)[0]
    sf.write(output_audio_path, generated_waveform.cpu().numpy(), samplerate=24000)

    print("Text:", text)
    print("Audio saved to", output_audio_path)
else:
    for text_chunk, is_finished in iter_gen:
        text += text_chunk
    print("Text:", text)
```

</details>

#### Speech Conversation

The example feeds one second of audio at a time, then streams the reply after the last input chunk. To customize the voice, choose one of the optional system prompts below and use it in place of the example’s `sys_msg` before the first `streaming_prefill()` call.

<details>
<summary>Speech input and streamed voice reply</summary>

Make sure TTS dependencies are installed (`pip install "transformers>=5.27.0" accelerate torch torchaudio "minicpmo-utils[all]>=2.0.5"`).

```python
import librosa
import numpy as np
import torch
import soundfile as sf

model = model.as_simplex(reset_session=True)

# Example system msg for English Conversation
# Set reference audio for voice style
ref_audio_path = "assets/ref_audio_en.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)

sys_msg = {
    "role": "system",
    "content": [
        "Clone the voice in the provided audio prompt.",
        ref_audio,
        "Please assist users while maintaining this voice style. Please answer the user's questions seriously and in a high quality. Please chat with the user in a highly human-like and oral style. You are a helpful assistant developed by ModelBest: MiniCPM-Omni",
    ],
}

# Example system msg for Chinese Conversation
# Set reference audio for voice style
ref_audio_path = "assets/ref_audio_zh.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)

sys_msg = {
    "role": "system",
    "content": [
        "模仿输入音频中的声音特征。",
        ref_audio,
        "你的任务是用这种声音模式来当一个助手。请认真、高质量地回复用户的问题。请用高自然度的方式和用户聊天。你是由面壁智能开发的人工智能助手：面壁小钢炮。",
    ],
}

# Reset state
model.init_tts()
model.reset_session(reset_token2wav_cache=True)
model.init_token2wav_cache(prompt_speech_16k=ref_audio)

session_id = "demo"

# First, prefill system turn
model.streaming_prefill(
    session_id=session_id,
    msgs=[sys_msg],
    omni_mode=False,
    is_last_chunk=True,
)

# Simulate realtime speech conversation by splitting user input audio into 1s chunks
user_audio, _ = librosa.load("user_audio.wav", sr=16000, mono=True)

IN_SAMPLE_RATE = 16000  # input audio sample rate, fixed value
CHUNK_SAMPLES = IN_SAMPLE_RATE
OUT_SAMPLE_RATE = 24000  # output audio sample rate, fixed value
MIN_AUDIO_SAMPLES = 16000

total_samples = len(user_audio)
num_chunks = (total_samples + CHUNK_SAMPLES - 1) // CHUNK_SAMPLES

for chunk_idx in range(num_chunks):
    start = chunk_idx * CHUNK_SAMPLES
    end = min((chunk_idx + 1) * CHUNK_SAMPLES, total_samples)
    chunk_audio = user_audio[start:end]

    is_last_chunk = chunk_idx == num_chunks - 1
    if is_last_chunk and len(chunk_audio) < MIN_AUDIO_SAMPLES:
        chunk_audio = np.concatenate(
            [chunk_audio, np.zeros(MIN_AUDIO_SAMPLES - len(chunk_audio), dtype=chunk_audio.dtype)]
        )

    user_msg = {"role": "user", "content": [chunk_audio]}

    # Prefill each 1s audio chunk to reduce first-token latency
    model.streaming_prefill(
        session_id=session_id,
        msgs=[user_msg],
        omni_mode=False,
        is_last_chunk=is_last_chunk,
    )

# Generate response in a streaming manner
generate_audio = True
iter_gen = model.streaming_generate(
    session_id=session_id,
    generate_audio=generate_audio,
    use_tts_template=True,
    enable_thinking=False,
    do_sample=True,
    max_new_tokens=512,
    length_penalty=1.1,  # Recommended for realtime speech conversation
)

audios = []
text = ""
output_audio_path = "output.wav"

if generate_audio:
    for wav_chunk, text_chunk in iter_gen:
        if wav_chunk is not None:
            audios.append(wav_chunk)
        text += text_chunk

    generated_waveform = torch.cat(audios, dim=-1)[0]
    sf.write(output_audio_path, generated_waveform.cpu().numpy(), samplerate=OUT_SAMPLE_RATE)

    print("Text:", text)
    print("Audio saved to", output_audio_path)
else:
    for text_chunk, is_finished in iter_gen:
        text += text_chunk
    print("Text:", text)
```

</details>

<details>
<summary>Optional system prompt · Expressive voice assistant</summary>

MiniCPM-o-5.5 can function as an expressive AI voice assistant with natural prosody, storytelling, and voice instruction control.

```python
import librosa

# For Chinese Conversation
# Set reference audio for voice style
ref_audio_path = "assets/ref_audio_zh.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)
sys_msg = {
    "role": "system",
    "content": [
        "模仿输入音频中的声音特征。",
        ref_audio,
        "你的任务是用这种声音模式来当一个助手。请认真、高质量地回复用户的问题。请用高自然度的方式和用户聊天。你是由面壁智能开发的人工智能助手：面壁小钢炮。",
    ],
}

# For English Conversation
# Set reference audio for voice style
ref_audio_path = "assets/ref_audio_en.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)
sys_msg = {
    "role": "system",
    "content": [
        "Clone the voice in the provided audio prompt.",
        ref_audio,
        "Please assist users while maintaining this voice style. Please answer the user's questions seriously and in a high quality. Please chat with the user in a highly human-like and oral style. You are a helpful assistant developed by ModelBest: MiniCPM-Omni.",
    ],
}
```

</details>

<details>
<summary>Optional system prompt · Custom voice and persona</summary>

MiniCPM-o-5.5 can role-play as a specific character based on an audio prompt and text profile prompt, matching both voice style and persona.

```python
import librosa

# Set reference audio for voice cloning
ref_audio_path = "assets/ref_audio_en.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)

# For English conversation with text profile
sys_msg = {
    "role": "system",
    "content": [
        "Clone the voice in the provided audio prompt.",
        ref_audio,
        "Please chat with the user in a highly human-like and oral style."
        + "You are Elon Musk, CEO of Tesla and SpaceX. You speak directly and casually, often with dry humor. You're passionate about Mars, sustainable energy, and pushing humanity forward. Speak bluntly with occasional dark humor. Use simple logic and don't sugarcoat things. Don't be diplomatic. Say what you actually think, even if it's controversial. Keep responses around 100 words. Don't ramble.",
    ],
}

# For English conversation with no text profile
sys_msg = {
    "role": "system",
    "content": [
        "Clone the voice in the provided audio prompt.",
        ref_audio,
        "Your task is to be a helpful assistant using this voice pattern. Please answer the user's questions seriously and in a high quality. Please chat with the user in a high naturalness style.",
    ],
}

# For Chinese Conversation with no text profile
sys_msg = {
    "role": "system",
    "content": [
        "根据输入的音频提示生成相似的语音。",
        librosa.load("assets/ref_audio_zh.wav", sr=16000, mono=True)[0],
        "作为助手，你将使用这种声音风格说话。 请认真、高质量地回复用户的问题。 请用高自然度的方式和用户聊天。",
    ],
}

# For Chinese Conversation with text profile
sys_msg = {
    "role": "system",
    "content": [
        "根据输入的音频提示生成相似的语音。",
        ref_audio,
        "你是一个具有以上声音风格的AI助手。请用高拟人度、口语化的方式和用户聊天。"
        + "你是一名心理咨询师兼播客主理人，热爱创作与深度对话。你性格细腻、富有共情力，善于从个人经历中提炼哲思。语言风格兼具理性与诗意，常以隐喻表达内在体验。",
    ],
}
```

</details>

## Multimodal Tasks

These examples use the base model’s `chat()` method. Choose a task by input or output type.

### Speech and Audio

[Zero-shot text-to-speech](#zero-shot-text-to-speech) · [Speech reconstruction](#speech-reconstruction-mimick) · [Audio understanding](#audio-understanding)

#### Zero-Shot Text-to-Speech

<details>
<summary>Click to show TTS example</summary>

MiniCPM-o-5.5 supports zero-shot text-to-speech (TTS) to replicate a reference voice. Note that `use_tts_template=True`, `generate_audio=True`, and `output_audio_path` are all required to save synthesized audio.

```python
model = model.as_simplex(reset_session=True)

# For both Chinese and English
sys_msg = {
    "role": "system",
    "content": [
        {"type": "text", "text": "模仿音频样本的音色并生成新的内容。"},
        {"type": "audio_url", "audio_url": {"url": "assets/ref_audio_zh.wav"}},
        {"type": "text", "text": "请用这种声音风格来为用户提供帮助。 直接作答，不要有冗余内容"},
    ],
}

# For English
user_msg = {
    "role": "user",
    "content": [
        {
            "type": "text",
            "text": "请朗读以下内容。 I have a wrap up that I want to offer you now, a conclusion to our work together.",
        }
    ],
}

# For Chinese
user_msg = {
    "role": "user",
    "content": [
        {"type": "text", "text": "请朗读以下内容。 你好，欢迎来到艾米说科幻，我是艾米。"}
    ],
}

msgs = [sys_msg, user_msg]
res = model.chat(
    msgs=msgs,
    do_sample=True,
    max_new_tokens=512,
    use_tts_template=True,
    generate_audio=True,
    temperature=0.1,
    output_audio_path="result_voice_cloning.wav",
)
```

</details>

#### Speech Reconstruction (Mimick)

<details>
<summary>Show the speech reconstruction example</summary>

The Mimick task evaluates a model's end-to-end speech modeling capability. The model takes audio input, transcribes it, and reconstructs the original audio with high fidelity, preserving detailed acoustic, paralinguistic, and semantic information.

```python
model = model.as_simplex(reset_session=True)

msgs = [
    {
        "role": "system",
        "content": [
            {
                "type": "text",
                "text": "You are a helpful assistant. You can accept video, audio, and text input and output voice and text. Respond with just the answer, no redundancy.",
            }
        ],
    },
    {
        "role": "user",
        "content": [
            {"type": "text", "text": "Please repeat the following speech in the appropriate language."},
            {"type": "audio_url", "audio_url": {"url": "assets/Trump_WEF_2018_10s.mp3"}},
        ],
    },
]

res = model.chat(
    msgs=msgs,
    do_sample=True,
    max_new_tokens=512,
    use_tts_template=True,
    temperature=0.1,
    generate_audio=True,
    output_audio_path="output_mimick.wav",
)
```

</details>

#### Audio Understanding

<details>
<summary>Click to show audio understanding example</summary>

MiniCPM-o-5.5 handles various audio understanding tasks such as ASR, speaker analysis, general audio captioning, and sound scene tagging.

For audio-to-text tasks, you can use the following prompts:

- **ASR (Chinese, or AST EN→ZH):** `请仔细听这段音频片段，并将其内容逐字记录。`
- **ASR (English, or AST ZH→EN):** `Please listen to the audio snippet carefully and transcribe the content.`
- **Speaker Analysis:** `Based on the speaker's content, speculate on their gender, condition, age range, and health status.`
- **General Audio Caption:** `Summarize the main content of the audio.`
- **Sound Scene Tagging:** `Utilize one keyword to convey the audio's content or the associated scene.`

```python
model = model.as_simplex(reset_session=True)

# Choose a task prompt (see above for options)
task_prompt = "Please listen to the audio snippet carefully and transcribe the content.\n"
msgs = [
    {
        "role": "user",
        "content": [
            {"type": "text", "text": task_prompt},
            {"type": "audio_url", "audio_url": {"url": "assets/Trump_WEF_2018_10s.mp3"}},
        ],
    }
]

res = model.chat(
    msgs=msgs,
    do_sample=True,
    max_new_tokens=512,
    use_tts_template=True,
    generate_audio=True,
    temperature=0.3,
    output_audio_path="result_audio_understanding.wav",
)
print(res)
```

</details>

### Visual Understanding

[Single image](#single-image) · [Multiple images](#multiple-images) · [Few-shot learning](#few-shot-learning) · [Video](#video)

#### Single Image

<details>
<summary>Click to show single image chat example</summary>

```python
model = model.as_simplex(reset_session=True)

msgs = [
    {
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": "assets/fossil.png"}},
            {"type": "text", "text": "What is in the image?"},
        ],
    }
]

res = model.chat(msgs=msgs, use_tts_template=False)
print(res)
```

</details>

#### Multiple Images

<details>
<summary>Click to show Python code for multi-image input</summary>

```python
model = model.as_simplex(reset_session=True)

msgs = [
    {
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": "assets/highway.png"}},
            {"type": "image_url", "image_url": {"url": "assets/fossil.png"}},
            {"type": "text", "text": "Compare image 1 and image 2, tell me about the differences between them."},
        ],
    }
]

answer = model.chat(msgs=msgs, use_tts_template=False, enable_thinking=False)
print(answer)
```

</details>

#### Few-Shot Learning

<details>
<summary>Click to show Python code for few-shot learning</summary>

```python
model = model.as_simplex(reset_session=True)

question = "production date"
msgs = [
    {
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": "example1.jpg"}},
            {"type": "text", "text": question},
        ],
    },
    {"role": "assistant", "content": [{"type": "text", "text": "2023.08.04"}]},
    {
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": "example2.jpg"}},
            {"type": "text", "text": question},
        ],
    },
    {"role": "assistant", "content": [{"type": "text", "text": "2007.04.24"}]},
    {
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": "test.jpg"}},
            {"type": "text", "text": question},
        ],
    },
]

answer = model.chat(msgs=msgs, use_tts_template=False, enable_thinking=False)
print(answer)
```

</details>

#### Video

<details>
<summary>Click to show Python code for video input</summary>

```python
model = model.as_simplex(reset_session=True)

msgs = [
    {
        "role": "user",
        "content": [
            {
                "type": "video_url",
                "video_url": {"url": "assets/Skiing.mp4", "stack_frames": 1, "use_audio": False},
            },
            {"type": "text", "text": "Describe the video"},
        ],
    }
]

answer = model.chat(
    msgs=msgs,
    max_new_tokens=128,
    use_image_id=False,
    max_slice_nums=1,
    use_tts_template=False,
    enable_thinking=False,  # Set True to enable thinking mode
)
print(answer)
```

</details>

## Advanced Usage

### Generation Options

With `model.chat()`, the model can request a tool after a user turn. Pass the tool result back in the next call. For tool calls during a live conversation, use [full-duplex with tool calling](#full-duplex-with-tool-calling).

<details>
<summary>Show function calling, streaming and thinking examples</summary>

**Function calling (`tools` / `tool_calls` / `role: "tool"`):**

```python
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string"}},
                "required": ["city"],
            },
        },
    }
]
msgs = [{"role": "user", "content": "What is the weather in Beijing?"}]
reply = model.chat(msgs=msgs, tools=tools, enable_thinking=False)

# Multi-turn follow-up with tool response:
msgs = [
    {"role": "user", "content": "What is the weather in Beijing?"},
    {
        "role": "assistant",
        "content": None,
        "tool_calls": [{"id": "call_1", "type": "function", "function": {"name": "get_weather", "arguments": '{"city": "Beijing"}'}}],
    },
    {"role": "tool", "tool_call_id": "call_1", "content": "Sunny, 25C"},
]
final_reply = model.chat(msgs=msgs, tools=tools, enable_thinking=False)
```

**Streaming text output (`stream=True` requires `do_sample=True`):**

```python
for chunk in model.chat(
    msgs=[{"role": "user", "content": "Write a short poem."}],
    stream=True,
    do_sample=True,
):
    print(chunk, end="", flush=True)
```

**Thinking mode:**

```python
answer = model.chat(
    msgs=[{"role": "user", "content": "Which is larger, 9.11 or 9.9?"}],
    enable_thinking=True,
)
```

</details>

### Batch Input

To process multiple independent conversations in one `model.chat()` call, pass a list of message lists to `msgs`. Each inner list contains all turns of one conversation. The example below returns a `list[str]` with one reply per conversation, in input order.

<details>
<summary>Show two independent conversations in one batch</summary>

```python
batch = [
    [{"role": "user", "content": "What is 1+1?"}],
    [{"role": "user", "content": "What is 2+2?"}],
]
answers = model.chat(msgs=batch)
```

For images, leave `image=None` and put each image in the corresponding message’s [structured content](#structured-content-input).

**Audio output** · With `generate_audio=True`, only the first conversation in a batch gets synthesized speech. Call `model.chat()` separately for each conversation if you need an audio file for every reply.

</details>

### Structured Content Input

Use `content` to combine text, images, audio and video within one message. Multiple items in `content` still belong to the same conversation. To process independent conversations together, use [batch input](#batch-input).

<details>
<summary>Click to show structured content input details</summary>

The `chat` method accepts message `content` in two formats:

**Native format** – pass Python objects directly:

```python
msgs = [{"role": "user", "content": [pil_image, audio_ndarray, "Describe this."]}]
```

**OpenAI-compatible structured format** – use content-part dictionaries:

```python
msgs = [
    {
        "role": "user",
        "content": [
            {"type": "image_url", "image_url": {"url": "/path/to/image.jpg"}},
            {"type": "audio_url", "audio_url": {"url": "/path/to/audio.wav"}},
            {"type": "video_url", "video_url": {"url": "/path/to/video.mp4", "use_audio": True}},
            {"type": "text", "text": "Describe this."},
        ],
    }
]
```

**Supported types:**

| Type | Input | Converts to |
| --- | --- | --- |
| `text` | `{"type": "text", "text": "..."}` | `str` |
| `image_url` | `{"type": "image_url", "image_url": {"url": "..."}}` | `PIL.Image` |
| `audio_url` | `{"type": "audio_url", "audio_url": {"url": "..."}}` | `np.ndarray` (16kHz mono) |
| `video_url` | `{"type": "video_url", "video_url": {"url": "...", "stack_frames": 1, "use_audio": True}}` | `List[Image, ndarray, ...]` |

**URL sources:** local file paths or `http://`/`https://` URLs.

**Mixed formats:** native objects and structured dicts can be combined in the same `content` list.

**Important:** use `image_url` (not `{"type": "image", ...}`). When passing list-form `content` or a system-first conversation, put images inside `content` rather than using the legacy `image=` argument.

</details>

## Inference Acceleration

MiniCPM-o 5.5 uses eager execution with `DynamicCache` by default. For full-duplex inference, `minicpmo.accel` (available in `minicpmo-utils>=2.0.3` with `transformers>=5.27.0`) adds CUDA Graph capture, preallocated `StaticCache` buffers for the LLM and TTS, chunked prefill and MoE kernel switching. You can enable it on one GPU or after sharding the model across GPUs.

| Path | How to enable | Notes |
|---|---|---|
| [Single GPU](#single-gpu-acceleration) | `model.enable_accel(...)` | CUDA Graph captured for LLM and TTS decode |
| [Tensor parallelism](#tensor-parallelism) | `DistributedConfig(tp_size=2)` + `model.enable_accel(...)` | Launched with `torchrun`; LLM backbone sharded, `vpm` / `apm` / TTS towers stay replicated |
| [Expert parallelism](#expert-parallelism) | `DistributedConfig(ep_size=N, tp_plan={})` + `model.enable_accel(...)` | Launched with `torchrun`; experts sharded, `tp_plan={}` is required |

### Single-GPU Acceleration

<details>
<summary>Show the setup, parameters and cache limits</summary>

```python
import torch
from transformers import AutoModel, AutoProcessor

model_dir = "openbmb/MiniCPM-o-5_5"
model = AutoModel.from_pretrained(
    model_dir,
    trust_remote_code=True,
    dtype=torch.bfloat16,
    attn_implementation="sdpa",
).eval().cuda()
processor = AutoProcessor.from_pretrained(model_dir, trust_remote_code=True)
model.prepare_processor(processor=processor)
model.init_tts()

# Enable acceleration (call after .eval().cuda() and model.init_tts())
info = model.enable_accel(
    max_cache_len=16384,
    tts_max_cache_len=4096,
    moe_decode="batched_mm",
    moe_prefill="padded_bmm",
)
print(info)

duplex = model.as_duplex()
# ... run duplex or fc_duplex as usual ...

# Restore original eager attention / MoE implementation and release runners
model.disable_accel()
```

| Parameter | Default | Description |
|---|---|---|
| `max_cache_len` | `32768` | Fixed LLM `StaticCache` capacity (use `8192`–`16384` on 80 GiB A100; up to `32768` on H200/B200) |
| `tts_max_cache_len` | `8192` | Fixed TTS Llama `StaticCache` capacity |
| `moe_decode` | `"batched_mm"` | MoE expert implementation for 1-token decode (`None` keeps original) |
| `moe_prefill` | `"padded_bmm"` | Temporary MoE implementation for `L > 1` prefill (`"eager"` / `"grouped_mm"` / `"batched_mm"` / `"padded_bmm"`) |
| `prefill_chunk_tokens` | `512` | Chunk size for bounded prefill to cap peak VRAM |
| `prefill_switch_min_tokens` | `2` | Minimum token count before `moe_prefill` is applied |
| `prefill_attn` | `"sdpa"` | Attention backend used during prefill (decode CUDA Graph uses `eager`) |
| `llm_graph` | `True` | Enable `LLMGraphRunner` |
| `tts_graph` | `True` | Enable `TTSGraphRunner` |
| `tts_fast` | `True` | Skip per-step GPU→CPU sync in fixed-length TTS steps (requires `tts_graph=True`) |
| `vocoder_graph` | `False` | Enable bucketed CUDA Graph for Token2wav DiT (must be enabled after `model.init_tts()`) |
| `capture_graph` | `True` | Capture CUDA Graphs on CUDA (`False` keeps `StaticCache` + MoE optimizations for debugging) |

**Notes:**
- Call `model.enable_accel(...)` after `.eval().cuda()` and `model.init_tts()`. It can be called either before or after `as_duplex()` / `as_fc_duplex()`.
- `LLMGraphRunner` applies to `as_duplex()` and `as_fc_duplex()` (via `StreamDecoder`), not `chat()` or half-duplex streaming.
- The returned `info` dict reports `llm_graph_captured` / `tts_graph_captured`. Under EP with all-to-all dispatch, graph capture fails and falls back to eager — check this flag before relying on the speedup.
- A session longer than `max_cache_len` raises `RuntimeError`; `prepare()` / `reset()` clears the cache.

</details>

### Tensor Parallelism

`DistributedConfig(tp_size=2)` shards the LLM backbone, including the embeddings, all 40 Transformer layers and `lm_head`. Each rank keeps a copy of the vision, audio and TTS towers. Save the example as `duplex_tp.py` and run `torchrun --nproc_per_node 2 duplex_tp.py`.

<details>
<summary>Show the tensor parallelism example</summary>

```python
import os

import librosa
import torch
import torch.distributed as dist
from transformers import AutoModel, AutoProcessor
from transformers.distributed import DistributedConfig
from minicpmo.utils import get_video_frame_audio_segments

model_path = "openbmb/MiniCPM-o-5_5"
rank = int(os.environ.get("RANK", 0))

model = AutoModel.from_pretrained(
    model_path,
    trust_remote_code=True,
    attn_implementation="sdpa",
    dtype=torch.bfloat16,
    init_vision=True,
    init_audio=True,
    init_tts=True,
    use_kernels=False,
    distributed_config=DistributedConfig(tp_size=2),
)
model.eval()

processor = AutoProcessor.from_pretrained(model_path, trust_remote_code=True)
model.prepare_processor(processor=processor)
model.init_tts()

# Optional: acceleration stack on top of the TP shards
info = model.enable_accel(max_cache_len=16384, tts_max_cache_len=4096)

video_path = "assets/omni_duplex1.mp4"
ref_audio_path = "assets/ref_audio_en.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)
video_frames, audio_segments, _ = get_video_frame_audio_segments(
    video_path, stack_frames=1, use_ffmpeg=True, adjust_audio_length=True
)

duplex = model.as_duplex()
duplex.prepare(
    prefix_system_prompt="Answer briefly.",
    ref_audio=ref_audio,
    prompt_wav_path=ref_audio_path,
)

for idx in range(min(6, len(audio_segments))):  # 6 one-second units cover listen and speak
    duplex.streaming_prefill(
        audio_waveform=audio_segments[idx],
        frame_list=[video_frames[idx]],
        max_slice_nums=1,
        batch_vision_feed=False,
    )
    result = duplex.streaming_generate(
        prompt_wav_path=ref_audio_path,
        max_new_speak_tokens_per_chunk=20,
        decode_mode="sampling",
        ls_decision_mode="binary",
        speak_threshold=0.3,
        ls_log_prob=True,
    )
    if rank == 0:
        print(
            f"unit{idx} listen={result['is_listen']} text={result['text']!r} "
            f"p_speak={result['p_speak']} decision={result['ls_decision']}"
        )

if dist.is_initialized():
    dist.destroy_process_group()
```

</details>

### Expert Parallelism

`DistributedConfig(ep_size=2, tp_plan={})` distributes the MoE experts across two GPUs. Save the example as `duplex_ep.py` and run `torchrun --nproc_per_node 2 duplex_ep.py`.

<details>
<summary>Show the expert parallelism example</summary>

```python
import os

import librosa
import torch
import torch.distributed as dist
from transformers import AutoModel, AutoProcessor
from transformers.distributed import DistributedConfig
from minicpmo.utils import get_video_frame_audio_segments

model_path = "openbmb/MiniCPM-o-5_5"
rank = int(os.environ.get("RANK", 0))

model = AutoModel.from_pretrained(
    model_path,
    trust_remote_code=True,
    attn_implementation="sdpa",
    dtype=torch.bfloat16,
    init_vision=True,
    init_audio=True,
    init_tts=True,
    use_kernels=False,
    distributed_config=DistributedConfig(ep_size=2, tp_plan={}),
)
model.eval()

processor = AutoProcessor.from_pretrained(model_path, trust_remote_code=True)
model.prepare_processor(processor=processor)
model.init_tts()

# Optional: acceleration stack on top of the EP shards
info = model.enable_accel(max_cache_len=16384, tts_max_cache_len=4096)

video_path = "assets/omni_duplex1.mp4"
ref_audio_path = "assets/ref_audio_en.wav"
ref_audio, _ = librosa.load(ref_audio_path, sr=16000, mono=True)
video_frames, audio_segments, _ = get_video_frame_audio_segments(
    video_path, stack_frames=1, use_ffmpeg=True, adjust_audio_length=True
)

duplex = model.as_duplex()
duplex.prepare(
    prefix_system_prompt="Answer briefly.",
    ref_audio=ref_audio,
    prompt_wav_path=ref_audio_path,
)

for idx in range(min(6, len(audio_segments))):  # 6 one-second units cover listen and speak
    duplex.streaming_prefill(
        audio_waveform=audio_segments[idx],
        frame_list=[video_frames[idx]],
        max_slice_nums=1,
        batch_vision_feed=False,
    )
    result = duplex.streaming_generate(
        prompt_wav_path=ref_audio_path,
        max_new_speak_tokens_per_chunk=20,
        decode_mode="sampling",
        ls_decision_mode="binary",
        speak_threshold=0.3,
        ls_log_prob=True,
    )
    if rank == 0:
        print(
            f"unit{idx} listen={result['is_listen']} text={result['text']!r} "
            f"p_speak={result['p_speak']} decision={result['ls_decision']}"
        )

if dist.is_initialized():
    dist.destroy_process_group()
```

</details>
