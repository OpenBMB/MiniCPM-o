---
name: llama-cpp-omni-minicpmo-5-5-deploy
description: 在 Apple Silicon Mac 上部署 llama.cpp-omni 公开版推理引擎并跑通 MiniCPM-o 5.5 全栈:下载与校验 GGUF 权重、编译引擎、启动引擎/网关/前端三层服务,以及 FC 模式选择、健康检查与常见问题排错。
repository: https://github.com/OpenBMB/llama.cpp-omni
---

# llama.cpp-omni 公开版部署与运行 MiniCPM-o 5.5

[English](./SKILL_en.md) · [返回首页](../../README_zh.md)

推理链路三层,**按顺序部署**:

```
浏览器 → MiniCPM-o 5.5 前端(页面+代理) → 网关/worker(调度) → llama-omni-server(引擎)
```

| 层 | 来源 | 默认端口 |
|---|---|---|
| 引擎 | [llama.cpp-omni](https://github.com/OpenBMB/llama.cpp-omni)，编译生成 `llama-omni-server` | 19095 |
| 网关+worker | MiniCPM-o 5.5 web 栈(`gateway.py` + `worker.py`,见第 5 节) | 8066/8067, 22465 |
| 前端 | `OpenBMB/MiniCPM-o-Demo` 的 `o5.5` 分支,`app/start.sh` | 9529(可指定) |

推理引擎基于 [llama.cpp-omni](https://github.com/OpenBMB/llama.cpp-omni)，请在该仓库的根目录下执行第 3、4 节中的编译和启动命令。

示例命令以 `<work>` 为部署工作目录。三层服务的端口可以调整，请确保各层配置一致。

## 1. 前置条件

- Apple Silicon Mac(实测 M5 32GB;Q4_K_M 权重约 20GB,内存建议 ≥32GB,**同时只能跑一个引擎实例**)。
- Xcode Command Line Tools、CMake+Ninja、Node.js ≥24。
- 磁盘 ≥35GB(权重 + 构建)。
- Python 3.12 venv(网关/worker 与前端场景服务共用一个即可)。

部署前请核对各组件的版本，以各自仓库中的版本要求为准。

| 组件 | 当前来源 / 版本 |
|---|---|
| 引擎 | llama.cpp-omni（含 decode 专家缓存跨帧复用、duplex 语音优先与 KV surgery token 阈值补丁） |
| 前端 | `MiniCPM-o-Demo` `o5.5` 分支 `37bbb9c`(含 `--disable-fc` 启动项) |
| 权重 | MiniCPM-o 5.5 GGUF 权重(ModelScope / HuggingFace 官方发布页),布局见第 2 节 |

## 2. 权重:下载、校验与目录布局

从 ModelScope / HuggingFace 的官方发布页下载 MiniCPM-o 5.5 GGUF 权重,按下述布局放到 `<work>/models/`。**目录名必须是 `token2wav-gguf/`**;`prompt_cache.gguf` 必须与 5-step DiT 配置匹配(10-step 缓存会报 `incompatible prompt cache for 5 DiT steps`):

```
<work>/models/
├── MiniCPM-o-5_5-Q4_K_M.gguf           # LLM 权重(约 20GB;另有 Q8_0 / BF16)
├── audio/MiniCPM-o-5_5-audio-F16.gguf
├── vision/MiniCPM-o-5_5-vision-F16.gguf
├── tts/MiniCPM-o-5_5-tts-F16.gguf
├── tts/MiniCPM-o-5_5-projector-F16.gguf
└── token2wav-gguf/
    ├── encoder.gguf
    ├── flow_matching.gguf
    ├── flow_extra.gguf
    ├── causal_hift.gguf
    └── prompt_cache.gguf               # 5-step 默认音色缓存
```

视觉直接用 GGUF + Metal;ModelScope 的 CoreML/ANE 包在本机实测更慢且 ANE 编译失败,不必使用。

使用与 5-step DiT 模型匹配的 5-step `prompt_cache.gguf`;10-step 缓存会在初始化时报 `incompatible prompt cache for 5 DiT steps`。

## 3. 编译引擎

```bash
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build          # 产物: build/bin/llama-omni-server, libomni.dylib 等
```

## 4. 启动引擎(19095)

```bash
./build/bin/llama-omni-server -m <work>/models/MiniCPM-o-5_5-Q4_K_M.gguf \
  --moe-slot-bank 256 --moe-decode-window 48 -ngl 99 -c 16384 -b 2048 -ub 512 \
  -t 4 --seed 123 --host 127.0.0.1 --port 19095
```

关键环境变量(实测调优,缺一会影响流畅度):

| 变量 | 值 | 作用 |
|---|---|---|
| `OMNI_TTS_RETRY_FIRST` | 1 | 首音优化:首个语音单元 token 不足时在第二单元边界提前开窗,首音 2.1s→0.9s,**勿关** |
| `LLAMA_MOE_KEEP_DECODE` | 1 | decode 专家跨帧缓存复用(命中率 77%→93%) |
| `LLAMA_MOE_LOOKAHEAD_PREFETCH` / `LLAMA_MOE_LOOKAHEAD_PREFETCH_DEPTH` | 1 / 8 | 专家跨层预测预取(深度变量名带 `_PREFETCH_`) |
| `LLAMA_MOE_IO_THREADS` | 8 | 专家读取线程 |
| `LLAMA_MOE_F_NOCACHE` | 0 | 配合缓存复用 |
| `OMNI_O5_WINDOW_MODE` | capacity | 滑窗模式;需要按 token 阈值触发时设 `kv_surgery` 并配合下面两个变量(跨会话残留已修复) |
| `OMNI_O5_CONTEXT_MAX_TOKENS` / `OMNI_O5_CONTEXT_LOW_TOKENS` | 均默认 0(= 用 unit 计数) | `kv_surgery` 的 token 触发阈值:存活 KV cells 超过 MAX 时触发滑动并降到 LOW,按 `n_ctx` 留足余量 |
| `OMNI_O5_EAGER_PCM` | 1 | 整秒 PCM 提前发送 |
| `OMNI_O5_AUDIO_GRACE_MS` | 120 | 音频宽限期 |
| `OMNI_O5_REQUIRE_PROMPT_CACHE` | 1 | 强制使用 5-step 音色缓存 |

服务起来后**必须显式发一次 omni_init**,否则引擎不会创建推理上下文(模型加载约 1-2 分钟,返回 `"success": true`):

```bash
curl -fsS --max-time 300 -H 'Content-Type: application/json' \
  -d '{"media_type":2,"duplex_mode":true,"use_tts":true,"fc_mode":false,"vision_backend":"metal","vision_coreml_model_path":"","output_dir":"<work>/output"}' \
  http://127.0.0.1:19095/v1/stream/omni_init
# 成功标志: 日志出现 "=== omni_init success"
```

## 5. 启动网关/worker(8066/8067 + 22465)

使用 MiniCPM-o 5.5 web 栈(`gateway.py` + `worker.py`,Python 3.12 venv):

```bash
export O5_DEMO_CONFIG_PATH=<web-stack>/config.json
python gateway.py --host 127.0.0.1 --port 8066 --internal-host 127.0.0.1 --internal-port 8067 --http &
python worker.py  --host 127.0.0.1 --port 22465 --backend-server-url http://127.0.0.1:19095 &
```

然后把 worker 注册到网关内部口。注册要点:

- **`model_id` 用 `MiniCPM-o-5.5`**——前端写死这个模型名,网关目录里的名字必须一致,否则 WS 被拒。
- **`capabilities` 显式声明**(本机无 FC 时不含 `omni_fc`),前端据此隐藏工具场景;能跑 FC 的设备加上 `omni_fc` 即可,前端零改动。

```bash
# 注册示例(worker 起在 127.0.0.1:22465,引擎 19095)
curl -fsS -X PUT -H 'Content-Type: application/json' -d '{
  "endpoint":"127.0.0.1:22465","gpu_group":"metal",
  "labels":{"model":"MiniCPM-o-5.5","runtime":"cpp"},
  "model_id":"MiniCPM-o-5.5",
  "model_info":{"model_id":"MiniCPM-o-5.5","runtime":"cpp","precision":"Q4_K_M"},
  "capabilities":["chat","streaming","half_duplex_audio","audio_duplex","omni_duplex"]
}' http://127.0.0.1:8067/internal/workers/<worker名>
```

worker 是单会话:同一时刻只服务一路通话;浏览器标签页不关会一直占用。

## 6. 启动前端(MiniCPM-o 5.5,FC 选择在这里)

```bash
git clone -b o5.5 https://github.com/OpenBMB/MiniCPM-o-Demo.git
cd MiniCPM-o-Demo/app
bash scripts/prepare-gallery.sh        # 场景服务依赖(建 .venv)
cd playground && npm ci && cd ..
./start.sh local 9529 ws://127.0.0.1:8066/v1/realtime            # 完整模式
./start.sh local 9529 ws://127.0.0.1:8066/v1/realtime --disable-fc   # 无 FC 模式
```

- `--disable-fc` 是**命令行参数**(构建时注入 `VITE_PLAYGROUND_ALLOW_FC=0`):工具开关和 Gallery 的 FC 场景不显示,只保留自然对话/视频双工。
- **本机 Mac 必须用 `--disable-fc`**:FC 会话每秒计算约 1.25s,超实时预算 25%,语音必卡;普通 duplex 路径约 0.8s/秒,流畅。
- 不传网关地址时可在页面"连接设置"里填;传了则页面代理到该网关(页面可以 https,网关是 ws 也行)。
- 启动器会自动:选端口(占用时递增)、起场景服务(默认 10032)、`vite build`、`vite preview`。

## 7. 验证

```bash
curl -s http://127.0.0.1:19095/health    # {"engine":"comni","status":"ok"}
curl -s http://127.0.0.1:22465/health   # "worker_status":"idle"
curl -s http://127.0.0.1:8066/v1/models # id=MiniCPM-o-5.5, capabilities.request_types
curl -s http://127.0.0.1:9529/          # 页面可打开
```

浏览器打开前端,开始对话后引擎日志应显示 `create_session_octx: ... duplex=1, fc=0`;模型回复带音频(`response.output.delta` kind=audio)。

## 8. 常见问题

| 现象 | 原因与处理 |
|---|---|
| `incompatible prompt cache for 5 DiT steps` | 用了 10-step 缓存;换 5-step 版(见第 2 节) |
| 前端报"当前只支持 MiniCPM-o-5.5" | 网关注册的 `model_id` 不是 `MiniCPM-o-5.5`;改注册(第 5 节) |
| 语音卡顿 | ①会话是否走了 FC(引擎日志 `fc=1`→用 `--disable-fc` 前端)②引擎环境变量缺项(第 4 节)③prompt cache 是否 5-step |
| 新会话一直排队 | worker 被占用:`curl :22465/health` 看 `duplex_active`;让占用方关页,或重启网关栈 |
| `ps eww` 看不到引擎环境变量 | macOS 会截断显示;以启动脚本/plist 为准 |
| 内存不够起第二个引擎 | 32GB 只能跑一个引擎实例 |