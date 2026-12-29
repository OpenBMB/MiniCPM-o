[← MiniCPM-o 5.5 Quick start](../minicpm_o5dot5_en.md#quick-start)

# Deploy MiniCPM-o 5.5 with vLLM and vLLM-Omni

**English** · [简体中文](./vllm_zh.md)

| Use case | Server | API | Example hardware |
| --- | --- | --- | --- |
| [Image, audio, and video chat](#2-vllm-multimodal-chat) | vLLM | `POST /v1/chat/completions` | 1 × H100 80 GB |
| [Realtime chat](#3-vllm-omni-realtime-chat), [tool calls](#33-tool-calling), [voice chat example](#34-voice-chat-example-with-barge-in) | vLLM-Omni | `/v1/realtime?duplex=1` (WebSocket) | 2 × H100 80 GB |

Both servers can read the same checkpoint. Each loads its own copy into GPU memory. Press Ctrl+C before switching servers on the same GPUs.

## 1. Installation

Use Linux, Python 3.12, an NVIDIA GPU with CUDA support, and FFmpeg for audio and video. In a fresh virtual environment, choose one installation command.

```bash
# HTTP chat only
pip install -U 'vllm[audio]'

# Realtime chat
pip install -U 'vllm[audio]' vllm-omni
```

If the import fails or the YAML files are missing, check that your releases include [vLLM #76852](https://github.com/vllm-project/vllm/pull/76852) and, for realtime chat, [vLLM-Omni #12930](https://github.com/vllm-project/vllm-omni/pull/12930).

Open two terminals for the server and client. Activate the same environment and set the same model path in both. The examples enable `--trust-remote-code`, so use a trusted [MiniCPM-o 5.5 checkpoint](https://huggingface.co/openbmb/MiniCPM-o-5_5).

```bash
export MODEL_PATH="$HOME/models/MiniCPM-o-5_5"
# Uncomment to download the checkpoint
# hf download openbmb/MiniCPM-o-5_5 --local-dir "$MODEL_PATH"
python -c 'from vllm.model_executor.models.minicpmo5_5 import MiniCPMO5_5'
```

## 2. vLLM multimodal chat

**Server**

```bash
CUDA_VISIBLE_DEVICES=0 vllm serve "$MODEL_PATH" \
  --host 127.0.0.1 --port 8000 \
  --served-model-name MiniCPM-o-5_5 --trust-remote-code \
  --tensor-parallel-size 1 --gpu-memory-utilization 0.94 \
  --max-model-len 4096 --max-num-batched-tokens 4096 --max-num-seqs 1 \
  --attention-backend FLASH_ATTN --mm-encoder-attn-backend FLASH_ATTN \
  --moe-backend triton --enforce-eager \
  --mm-processor-kwargs '{"downsample_mode":"4x"}' \
  --limit-mm-per-prompt '{"image":2,"audio":1,"video":1}' \
  --compilation-config '{"pass_config":{"fuse_allreduce_rms":false}}' \
  --default-chat-template-kwargs '{"enable_thinking":false}'
```

**Client**

Send a test request. Look for 1 through 10 in `choices[0].message.content`.

```bash
curl -fsS http://127.0.0.1:8000/health && echo "ready"
curl -fsS http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "MiniCPM-o-5_5",
    "messages": [{"role": "user", "content": "Count from 1 to 10. Return only the numbers, separated by spaces."}],
    "temperature": 0,
    "max_tokens": 64
  }'
```

<details>
<summary>Image, audio, and video examples (save as chat.py)</summary>

```python
import base64
import io
import sys
from pathlib import Path

from openai import OpenAI
from PIL import Image

if len(sys.argv) == 1:
    buf = io.BytesIO()
    Image.new("RGB", (336, 336), "red").save(buf, "PNG")
    data, suffix = buf.getvalue(), ".png"
    question = "What color is this image? Answer with just the color."
else:
    path = Path(sys.argv[1])
    data, suffix = path.read_bytes(), path.suffix.lower()
    question = sys.argv[2] if len(sys.argv) > 2 else "Briefly describe this content."

kind, mime = {
    ".png": ("image_url", "image/png"),
    ".jpg": ("image_url", "image/jpeg"),
    ".jpeg": ("image_url", "image/jpeg"),
    ".wav": ("audio_url", "audio/wav"),
    ".mp4": ("video_url", "video/mp4"),
}[suffix]
url = f"data:{mime};base64," + base64.b64encode(data).decode("ascii")
client = OpenAI(base_url="http://127.0.0.1:8000/v1", api_key="EMPTY")
reply = client.chat.completions.create(
    model="MiniCPM-o-5_5",
    messages=[{"role": "user", "content": [
        {"type": kind, kind: {"url": url}},
        {"type": "text", "text": question},
    ]}],
    temperature=0,
    max_tokens=128,
)
print(reply.choices[0].message.content)
```

```bash
python chat.py  # Generates a red image. Expect “Red.”
python chat.py question.wav "Transcribe this recording."
python chat.py clip.mp4 "What is the person doing?"
```

</details>

## 3. vLLM-Omni realtime chat

### 3.1 Start the server

Both [duplex profiles](https://github.com/vllm-project/vllm-omni/blob/main/recipes/OpenBMB/MiniCPM-o-5_5-H100.md) use two GPUs and the checkpoint’s default 16x downsampling.

**Text replies (Sections 3.2 and 3.3)**

```bash
export DEPLOY="$(python -c 'from importlib.metadata import distribution; print(distribution("vllm-omni").locate_file("vllm_omni/deploy"))')"
CUDA_VISIBLE_DEVICES=0,1 vllm serve "$MODEL_PATH" --omni \
  --host 127.0.0.1 --port 8099 --trust-remote-code \
  --stage-init-timeout 1800 --init-timeout 1800 \
  --deploy-config "$DEPLOY/minicpmo_5_5.yaml"
```

<details>
<summary>Speech output for the barge-in example (Section 3.4)</summary>

Stop any server using the same GPUs. Install the speech module separately to preserve the inference dependencies. Check that the model includes `assets/token2wav_causal_vocoder/` and a reference WAV.

```bash
pip install hyperpyyaml 'librosa>=0.10' xxhash
pip install --target "$PWD/.tts" --no-deps 'minicpmo-utils==2.0.2'
export PYTHONPATH="$PWD/.tts${PYTHONPATH:+:$PYTHONPATH}"

export DEPLOY="$(python -c 'from importlib.metadata import distribution; print(distribution("vllm-omni").locate_file("vllm_omni/deploy"))')"
CUDA_VISIBLE_DEVICES=0,1 vllm serve "$MODEL_PATH" --omni \
  --host 127.0.0.1 --port 8099 --trust-remote-code \
  --stage-init-timeout 1800 --init-timeout 1800 \
  --deploy-config "$DEPLOY/minicpmo_5_5_audio.yaml"
```

</details>

### 3.2 Send audio

In the client terminal, convert a spoken question to a 16 kHz mono PCM16 WAV file. Save the code below as `duplex.py`.

<details>
<summary>Full client for audio, video, and tool calls</summary>

```python
import asyncio
import base64
import json
import os
import sys
from pathlib import Path

from vllm_omni.clients.duplex import DuplexClient, read_pcm16_wav
from vllm_omni.clients.minicpmo_4_5 import create_duplex_session_config

USE_TOOL = "--tool" in sys.argv[2:]
WITH_VIDEO = "--video" in sys.argv[2:]
extra = {"clock": "input", "silence_continuation": False}
prompt = "Give a brief answer in English."
if USE_TOOL:
    prompt += " When asked about opening hours, call get_hours first and use the result to answer."
    extra["realtime_tools"] = [{
        "type": "function",
        "name": "get_hours",
        "description": "Look up today's opening hours for this store.",
        "parameters": {"type": "object", "properties": {}},
    }]

def get_hours():
    return {"hours": "09:00-18:00"}


async def main():
    pcm = read_pcm16_wav(Path(sys.argv[1]))
    if not pcm:
        raise ValueError("The recording is empty")
    size = 16000 * 2  # 16 kHz mono PCM16 uses 32,000 bytes per second
    n = (len(pcm) + size - 1) // size
    config = create_duplex_session_config(
        modalities=("text",), instructions=prompt, extra_body=extra,
    )
    async with DuplexClient(
        "ws://127.0.0.1:8099/v1/realtime?duplex=1",
        model=os.environ["MODEL_PATH"], config=config,
        reconnect=None, heartbeat_interval_s=None, handshake_timeout_s=180,
    ) as client:
        events = client.events()
        for i in range(n + 12):
            chunk = pcm[i * size:(i + 1) * size].ljust(size, b"\0")
            frames = []
            if WITH_VIDEO and i < n:
                frame = Path(f"frames/{i:06d}.jpg")
                if frame.exists():
                    frames.append(base64.b64encode(frame.read_bytes()).decode("ascii"))
            await client.append_audio(chunk, is_speech=i < n, video_frames=frames)
            pending = []
            answered = False
            async with asyncio.timeout(120):
                while True:
                    event = (await anext(events)).raw
                    kind = event["type"]
                    if "error" in kind:
                        raise RuntimeError(event)
                    if kind in ("response.text.delta", "response.output_text.delta"):
                        print(event["delta"], end="", flush=True)
                    if kind == "response.output_item.done":
                        item = event["item"]
                        if item["type"] == "function_call":
                            if not USE_TOOL or item["name"] != "get_hours":
                                raise ValueError("Unregistered tool")
                            if json.loads(item["arguments"]) != {}:
                                raise ValueError("get_hours takes no arguments")
                            pending.append(item["call_id"])
                    if kind == "response.done":
                        output = event["response"].get("output", [])
                        answered |= any(x["type"] == "message" for x in output)
                    if kind == "input_audio_buffer.processed":
                        decisions = [u["decision"] for u in event["units"]]
                        print(f"\nSecond {i + 1} {decisions}", file=sys.stderr)
                        if set(decisions) & {"aborted", "cancelled", "timed_out"}:
                            raise RuntimeError(event)
                        break
            for call_id in pending:
                result = json.dumps(get_hours())
                print("get_hours", call_id, result, file=sys.stderr)
                await client.send_function_call_output(call_id, result)
            if i >= n - 1 and answered and not pending:
                break
    print()

asyncio.run(main())
```

</details>

```bash
curl -fsS http://127.0.0.1:8099/health && echo "ready"
ffmpeg -i recording.m4a -ac 1 -ar 16000 -c:a pcm_s16le question.wav
python duplex.py question.wav
```

The model keeps listening on `listen` and starts returning text on `speak`. The client reuses the `minicpmo_4_5` preset while the server runs 5.5.

<details>
<summary>Ask about a video (one frame per second)</summary>

```bash
mkdir -p frames
ffmpeg -i scene.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le scene.wav
ffmpeg -i scene.mp4 -vf fps=1 -start_number 0 frames/%06d.jpg
python duplex.py scene.wav --video
```

</details>

### 3.3 Tool calling

Use [`duplex.py` from Section 3.2](#32-send-audio). Record “What time do you open and close today?” as `hours.wav` in the same format. The checkpoint must include `fc_protocol.py`.

```bash
python duplex.py hours.wav --tool
```

The client registers `get_hours` in `extra_body.realtime_tools`. On a `function_call`, it validates the arguments, runs the function, and returns the result with the original `call_id` before sending more audio.

Look for `get_hours` and `09:00-18:00` in the log, then check the reply. Replace the body of `get_hours()` with your own lookup. See the [duplex API](https://github.com/vllm-project/vllm-omni/blob/main/docs/serving/realtime_duplex_api.md#minicpm-o-55) for details.

### 3.4 Voice chat example with barge-in

Use the [speech profile in Section 3.1](#31-start-the-server). The client sends a second recording while the assistant is speaking.

Prepare two 16 kHz mono PCM16 WAV files. Ask “Tell me about three places to visit in Beijing” in `first_turn.wav` and interrupt with “Just tell me about the Forbidden City” in `follow_up.wav`. Download and run the [official client](https://github.com/vllm-project/vllm-omni/blob/main/examples/online_serving/barge_in_client.py).

```bash
curl -fsSLO https://raw.githubusercontent.com/vllm-project/vllm-omni/main/examples/online_serving/barge_in_client.py
curl -fsS http://127.0.0.1:8099/health && echo "ready"
python barge_in_client.py \
  --url 'ws://127.0.0.1:8099/v1/realtime?duplex=1' \
  --model "$MODEL_PATH" --preset minicpmo_4_5 \
  --question-wav first_turn.wav --interrupt-wav follow_up.wav \
  --output-dir ./duplex_out
```

Play the 24 kHz files in `duplex_out/response_*.wav` and check that the second reply focuses on the Forbidden City.
