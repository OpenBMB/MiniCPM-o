[← MiniCPM-o 5.5 快速开始](../minicpm_o5dot5_zh.md#quick-start)

# 用 vLLM 和 vLLM-Omni 部署 MiniCPM-o 5.5

**简体中文** · [English](./vllm.md)

| 场景 | 服务 | 接口 | 示例硬件 |
| --- | --- | --- | --- |
| [图片、录音和视频问答](#2-vllm-多模态问答) | vLLM | `POST /v1/chat/completions` | 1 × H100 80 GB |
| [实时对话](#3-vllm-omni-实时对话)、[工具调用](#33-工具调用)、[插话示例](#34-语音对话与插话示例) | vLLM-Omni | `/v1/realtime?duplex=1` (WebSocket) | 2 × H100 80 GB |

两个服务可读取同一份权重，各自占用显存。在同一组 GPU 上切换服务前，先按 Ctrl+C 停止当前服务。

## 1. 安装

使用 Linux、Python 3.12 和支持 CUDA 的 NVIDIA GPU。音视频处理需要 FFmpeg。新建虚拟环境，按使用场景选择一条安装命令。

```bash
# 仅 HTTP 问答
pip install -U 'vllm[audio]'

# 实时对话
pip install -U 'vllm[audio]' vllm-omni
```

若导入失败或找不到 YAML，请确认安装的发行版已包含 [vLLM #76852](https://github.com/vllm-project/vllm/pull/76852) 和双工所需的 [vLLM-Omni #12930](https://github.com/vllm-project/vllm-omni/pull/12930)。

打开服务端和客户端两个终端，激活同一环境并设置相同的模型路径。示例启用 `--trust-remote-code`，请使用可信的 [MiniCPM-o 5.5 快照](https://huggingface.co/openbmb/MiniCPM-o-5_5)。

```bash
export MODEL_PATH="$HOME/models/MiniCPM-o-5_5"
# 如需下载，取消下一行的注释
# hf download openbmb/MiniCPM-o-5_5 --local-dir "$MODEL_PATH"
python -c 'from vllm.model_executor.models.minicpmo5_5 import MiniCPMO5_5'
```

## 2. vLLM 多模态问答

**服务端**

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

**客户端**

等待服务就绪后发送请求，检查 `choices[0].message.content` 是否包含 1 到 10。

```bash
curl -fsS http://127.0.0.1:8000/health && echo "ready"
curl -fsS http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "MiniCPM-o-5_5",
    "messages": [{"role": "user", "content": "请从 1 数到 10，只输出数字。"}],
    "temperature": 0,
    "max_tokens": 64
  }'
```

<details>
<summary>图片、音频和视频示例（保存为 chat.py）</summary>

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
    question = "这张图是什么颜色？只回答颜色。"
else:
    path = Path(sys.argv[1])
    data, suffix = path.read_bytes(), path.suffix.lower()
    question = sys.argv[2] if len(sys.argv) > 2 else "请简述这段内容。"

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
python chat.py  # 生成红色图片，预期回答“红色”
python chat.py question.wav "请转写这段录音。"
python chat.py clip.mp4 "视频中的人在做什么？"
```

</details>

## 3. vLLM-Omni 实时对话

### 3.1 启动服务

两个[双工配置](https://github.com/vllm-project/vllm-omni/blob/main/recipes/OpenBMB/MiniCPM-o-5_5-H100.md)都用两张 GPU，保留模型默认的 16x 下采样。

**文本输出（第 3.2、3.3 节）**

```bash
export DEPLOY="$(python -c 'from importlib.metadata import distribution; print(distribution("vllm-omni").locate_file("vllm_omni/deploy"))')"
CUDA_VISIBLE_DEVICES=0,1 vllm serve "$MODEL_PATH" --omni \
  --host 127.0.0.1 --port 8099 --trust-remote-code \
  --stage-init-timeout 1800 --init-timeout 1800 \
  --deploy-config "$DEPLOY/minicpmo_5_5.yaml"
```

<details>
<summary>语音输出配置（第 3.4 节插话示例）</summary>

先停止占用同一组 GPU 的服务。单独安装语音模块，保留推理环境的依赖版本。确认模型包含 `assets/token2wav_causal_vocoder/` 和参考音频。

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

### 3.2 发送语音

在客户端将一段语音提问转为 16 kHz 单声道 PCM16 WAV。展开下方代码并保存为 `duplex.py`。

<details>
<summary>完整客户端（支持音频、视频和工具调用）</summary>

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
prompt = "请用中文简短回答。"
if USE_TOOL:
    prompt += "用户询问营业时间时，请先调用 get_hours，再按结果回答。"
    extra["realtime_tools"] = [{
        "type": "function",
        "name": "get_hours",
        "description": "查询本店今天的营业时间。",
        "parameters": {"type": "object", "properties": {}},
    }]

def get_hours():
    return {"hours": "09:00-18:00"}


async def main():
    pcm = read_pcm16_wav(Path(sys.argv[1]))
    if not pcm:
        raise ValueError("录音为空")
    size = 16000 * 2  # 单声道 PCM16 每秒 32000 字节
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
                                raise ValueError("未注册的工具")
                            if json.loads(item["arguments"]) != {}:
                                raise ValueError("get_hours 不接受参数")
                            pending.append(item["call_id"])
                    if kind == "response.done":
                        output = event["response"].get("output", [])
                        answered |= any(x["type"] == "message" for x in output)
                    if kind == "input_audio_buffer.processed":
                        decisions = [u["decision"] for u in event["units"]]
                        print(f"\n第 {i + 1} 秒 {decisions}", file=sys.stderr)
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

`listen` 表示继续听，`speak` 时开始返回文本。客户端复用 `minicpmo_4_5` 预设，服务端运行 5.5。

<details>
<summary>视频提问（每秒一帧）</summary>

```bash
mkdir -p frames
ffmpeg -i scene.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le scene.wav
ffmpeg -i scene.mp4 -vf fps=1 -start_number 0 frames/%06d.jpg
python duplex.py scene.wav --video
```

</details>

### 3.3 工具调用

使用[第 3.2 节的 `duplex.py`](#32-发送语音)。录制“今天几点开门、几点关门？”，按相同格式保存为 `hours.wav`。模型目录需要包含 `fc_protocol.py`。

```bash
python duplex.py hours.wav --tool
```

客户端通过 `extra_body.realtime_tools` 注册 `get_hours`。收到 `function_call` 后，客户端校验参数、执行函数，并在下一段音频前用原始 `call_id` 回传结果。

检查日志中是否出现 `get_hours` 和 `09:00-18:00`，再核对模型回答。接入自己的业务时，替换 `get_hours()` 的函数体即可。[双工 API 文档](https://github.com/vllm-project/vllm-omni/blob/main/docs/serving/realtime_duplex_api.md#minicpm-o-55)

### 3.4 语音对话与插话示例

使用[第 3.1 节的语音输出配置](#31-启动服务)。客户端在模型回答时发送第二段录音，模拟用户插话。

准备两段 16 kHz 单声道 PCM16 WAV。`first_turn.wav` 问“请介绍北京的三个景点”，`follow_up.wav` 插话“只讲故宫就好”。下载并运行[官方示例](https://github.com/vllm-project/vllm-omni/blob/main/examples/online_serving/barge_in_client.py)。

```bash
curl -fsSLO https://raw.githubusercontent.com/vllm-project/vllm-omni/main/examples/online_serving/barge_in_client.py
curl -fsS http://127.0.0.1:8099/health && echo "ready"
python barge_in_client.py \
  --url 'ws://127.0.0.1:8099/v1/realtime?duplex=1' \
  --model "$MODEL_PATH" --preset minicpmo_4_5 \
  --question-wav first_turn.wav --interrupt-wav follow_up.wav \
  --output-dir ./duplex_out
```

播放 `duplex_out/response_*.wav`（24 kHz），检查第二次回答是否按要求只介绍故宫。
