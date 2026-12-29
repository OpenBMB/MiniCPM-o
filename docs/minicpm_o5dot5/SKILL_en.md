---
name: llama-cpp-omni-minicpmo-5-5-deploy
description: Deploy the public llama.cpp-omni inference engine on Apple Silicon Macs and run the full MiniCPM-o 5.5 stack — download and verify GGUF weights, build the engine, start the engine/gateway/frontend layers, choose the FC mode, run health checks and troubleshoot common issues.
repository: https://github.com/OpenBMB/llama.cpp-omni
---

# llama.cpp-omni public deployment — running MiniCPM-o 5.5

[中文](./SKILL_zh.md) · [Back to README](../../README.md)

The inference path has three layers, **deployed in order**:

```
Browser → MiniCPM-o 5.5 frontend (page + proxy) → gateway/worker (scheduling) → llama-omni-server (engine)
```

| Layer | Source | Default port |
|---|---|---|
| Engine | [llama.cpp-omni](https://github.com/OpenBMB/llama.cpp-omni), built into `llama-omni-server` | 19095 |
| Gateway + worker | MiniCPM-o 5.5 web stack (`gateway.py` + `worker.py`, see section 5) | 8066/8067, 22465 |
| Frontend | `OpenBMB/MiniCPM-o-Demo`, `o5.5` branch, `app/start.sh` | 9529 (configurable) |

The inference engine is built from [llama.cpp-omni](https://github.com/OpenBMB/llama.cpp-omni). Run the build and startup commands in sections 3 and 4 from the root of that repository.

The examples use `<work>` as the deployment working directory. Ports can be changed, but keep the three layers consistent.

## 1. Prerequisites

- Apple Silicon Mac (tested on M5 32GB; the Q4_K_M weights are ~20GB, ≥32GB RAM recommended, **one engine instance at a time**).
- Xcode Command Line Tools, CMake + Ninja, Node.js ≥24.
- ≥35GB disk (weights + build).
- A Python 3.12 venv (shared by gateway/worker and the frontend scene service).

Verify component versions before deployment. Follow the version requirements in each component’s repository.

| Component | Current source / version |
|---|---|
| Engine | llama.cpp-omni (includes decode expert-cache reuse, duplex speech priority and KV surgery token thresholds) |
| Frontend | `MiniCPM-o-Demo` `o5.5` branch `37bbb9c` (includes the `--disable-fc` startup option) |
| Weights | MiniCPM-o 5.5 GGUF release (ModelScope / HuggingFace), layout in section 2 |

## 2. Weights: download, verify and layout

Download the MiniCPM-o 5.5 GGUF weights from the official ModelScope / HuggingFace release page into `<work>/models/` with the layout below. **The directory must be named `token2wav-gguf/`**; `prompt_cache.gguf` must match the 5-step DiT configuration (a 10-step cache fails with `incompatible prompt cache for 5 DiT steps`):

```
<work>/models/
├── MiniCPM-o-5_5-Q4_K_M.gguf           # LLM weights (~20GB; Q8_0 / BF16 also available)
├── audio/MiniCPM-o-5_5-audio-F16.gguf
├── vision/MiniCPM-o-5_5-vision-F16.gguf
├── tts/MiniCPM-o-5_5-tts-F16.gguf
├── tts/MiniCPM-o-5_5-projector-F16.gguf
└── token2wav-gguf/
    ├── encoder.gguf
    ├── flow_matching.gguf
    ├── flow_extra.gguf
    ├── causal_hift.gguf
    └── prompt_cache.gguf               # 5-step default voice cache
```

Use GGUF + Metal for vision. The CoreML/ANE packages on ModelScope measured slower on this machine and ANE compilation fails — not needed.

Use the 5-step `prompt_cache.gguf` that matches the 5-step DiT model. A 10-step cache fails at initialization with `incompatible prompt cache for 5 DiT steps`.

## 3. Build the engine

```bash
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build          # artifacts: build/bin/llama-omni-server, libomni.dylib, ...
```

## 4. Start the engine (19095)

```bash
./build/bin/llama-omni-server -m <work>/models/MiniCPM-o-5_5-Q4_K_M.gguf \
  --moe-slot-bank 256 --moe-decode-window 48 -ngl 99 -c 16384 -b 2048 -ub 512 \
  -t 4 --seed 123 --host 127.0.0.1 --port 19095
```

Key environment variables (measured tuning; missing any of them hurts fluency):

| Variable | Value | Purpose |
|---|---|---|
| `OMNI_TTS_RETRY_FIRST` | 1 | First-voice optimization: flush a short first window at the second unit boundary; first voice 2.1s→0.9s, **do not disable** |
| `LLAMA_MOE_KEEP_DECODE` | 1 | Decode-expert cross-frame cache reuse (hit rate 77%→93%) |
| `LLAMA_MOE_LOOKAHEAD_PREFETCH` / `LLAMA_MOE_LOOKAHEAD_PREFETCH_DEPTH` | 1 / 8 | Cross-layer expert prediction and prefetch (the depth variable keeps `_PREFETCH_` in its name) |
| `LLAMA_MOE_IO_THREADS` | 8 | Expert read threads |
| `LLAMA_MOE_F_NOCACHE` | 0 | Pairs with the cache reuse above |
| `OMNI_O5_WINDOW_MODE` | capacity | Sliding-window mode; set `kv_surgery` with the two variables below for token-threshold triggering (the cross-session residue is fixed) |
| `OMNI_O5_CONTEXT_MAX_TOKENS` / `OMNI_O5_CONTEXT_LOW_TOKENS` | both default 0 (= unit-count trigger) | Token thresholds for `kv_surgery`: slide when live KV cells exceed MAX and drop down to LOW; leave room in `n_ctx` |
| `OMNI_O5_EAGER_PCM` | 1 | Send full-second PCM early |
| `OMNI_O5_AUDIO_GRACE_MS` | 120 | Audio grace period |
| `OMNI_O5_REQUIRE_PROMPT_CACHE` | 1 | Require the 5-step voice cache |

Once the server is up you **must POST omni_init once** — the engine does not create its inference context otherwise (model loading takes 1-2 minutes; the call returns `"success": true`):

```bash
curl -fsS --max-time 300 -H 'Content-Type: application/json' \
  -d '{"media_type":2,"duplex_mode":true,"use_tts":true,"fc_mode":false,"vision_backend":"metal","vision_coreml_model_path":"","output_dir":"<work>/output"}' \
  http://127.0.0.1:19095/v1/stream/omni_init
# success marker: "=== omni_init success" in the log
```

## 5. Start the gateway/worker (8066/8067 + 22465)

Use the MiniCPM-o 5.5 web stack (`gateway.py` + `worker.py`, Python 3.12 venv):

```bash
export O5_DEMO_CONFIG_PATH=<web-stack>/config.json
python gateway.py --host 127.0.0.1 --port 8066 --internal-host 127.0.0.1 --internal-port 8067 --http &
python worker.py  --host 127.0.0.1 --port 22465 --backend-server-url http://127.0.0.1:19095 &
```

Then register the worker with the gateway's internal port. Registration essentials:

- **Use `MiniCPM-o-5.5` as the `model_id`** — the frontend hard-codes this model name; the gateway catalog must match or the WS is rejected.
- **Declare `capabilities` explicitly** (no `omni_fc` on machines that cannot run FC); the frontend hides tool scenes accordingly. FC-capable deployments just add `omni_fc` — no frontend change needed.

```bash
# registration example (worker on 127.0.0.1:22465, engine on 19095)
curl -fsS -X PUT -H 'Content-Type: application/json' -d '{
  "endpoint":"127.0.0.1:22465","gpu_group":"metal",
  "labels":{"model":"MiniCPM-o-5.5","runtime":"cpp"},
  "model_id":"MiniCPM-o-5.5",
  "model_info":{"model_id":"MiniCPM-o-5.5","runtime":"cpp","precision":"Q4_K_M"},
  "capabilities":["chat","streaming","half_duplex_audio","audio_duplex","omni_duplex"]
}' http://127.0.0.1:8067/internal/workers/<worker-name>
```

The worker is single-session: it serves one call at a time; an open browser tab keeps it occupied.

## 6. Start the frontend (MiniCPM-o 5.5; the FC choice lives here)

```bash
git clone -b o5.5 https://github.com/OpenBMB/MiniCPM-o-Demo.git
cd MiniCPM-o-Demo/app
bash scripts/prepare-gallery.sh        # scene-service deps (creates .venv)
cd playground && npm ci && cd ..
./start.sh local 9529 ws://127.0.0.1:8066/v1/realtime              # full mode
./start.sh local 9529 ws://127.0.0.1:8066/v1/realtime --disable-fc  # no-FC mode
```

- `--disable-fc` is a **command-line option** (injected at build time as `VITE_PLAYGROUND_ALLOW_FC=0`): the tools toggle and the FC gallery scenes are hidden; only natural conversation / video duplex remain.
- **On this Mac you must use `--disable-fc`**: an FC session needs ~1.25s of compute per second — 25% over the realtime budget, speech stutters; the plain duplex path costs ~0.8s/s and stays smooth.
- Without a gateway URL, fill it in the page's connection settings; with one, the page proxies to that gateway (the page can be https even if the gateway is ws).
- The launcher handles: port selection (increments when busy), the scene service (default 10032), `vite build`, `vite preview`.

## 7. Verification

```bash
curl -s http://127.0.0.1:19095/health    # {"engine":"comni","status":"ok"}
curl -s http://127.0.0.1:22465/health   # "worker_status":"idle"
curl -s http://127.0.0.1:8066/v1/models # id=MiniCPM-o-5.5, capabilities.request_types
curl -s http://127.0.0.1:9529/          # page loads
```

After starting a conversation in the browser, the engine log should show `create_session_octx: ... duplex=1, fc=0`; model replies carry audio (`response.output.delta` kind=audio).

## 8. Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `incompatible prompt cache for 5 DiT steps` | 10-step cache; use the 5-step version (section 2) |
| Frontend: "当前只支持 MiniCPM-o-5.5" (only MiniCPM-o-5.5 supported) | The gateway's registered `model_id` is not `MiniCPM-o-5.5`; fix the registration (section 5) |
| Speech stutters | ① Is the session on FC? (engine log `fc=1` → use the `--disable-fc` frontend) ② Missing engine env vars (section 4) ③ Is the prompt cache 5-step? |
| New sessions queue forever | Worker occupied: `curl :22465/health` shows `duplex_active`; have the occupant close the tab, or restart the gateway stack |
| Engine env vars invisible in `ps eww` | macOS truncates the display; trust the launch script/plist |
| Not enough memory for a second engine | A 32GB machine runs one engine instance |