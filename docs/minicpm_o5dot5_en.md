[← Home](../README.md) · [中文](./minicpm_o5dot5_zh.md)

<a name="minicpm-o-55-developer-guide"></a>

# MiniCPM-o 5.5

<p align="center">
  <img src="../assets/minicpmo5dot5/minicpm-o-5_5.png" alt="MiniCPM-o 5.5 · Native full-duplex omni-modal agent model, 35B-A3B MoE" width="100%">
</p>

[Highlights](#highlights) · [Evaluation](#evaluation) · [Model weights](#model-weights) · [Quick start](#quick-start)

MiniCPM-o 5.5 is the world's first **native full-duplex omni-modal agent model**. Built on a **35B-A3B MoE** architecture, it extends full-duplex interaction from conversation to autonomous action. It continuously processes live video and audio while speaking, reasoning, and calling tools.

## Highlights

- **🛠️ Native full-duplex omni-modal tool calling:** With **OmniAgent-Flow**, MiniCPM-o 5.5 uses time-division multiplexing (TDM) to interleave live video, audio, speech, reasoning, and tool calls on one timeline. It **keeps watching and conversing while tools run**, adapting immediately to user barge-in or intent changes.

- **🏆 Open-source full-duplex omni-modal SOTA:** MiniCPM-o 5.5 achieves **SOTA among sub-100B omni-modal models**. It scores **76.6** on **Omni-StreamingEval**, **86.4** on **FDB v1.5**, and **60.0** on **FDB v3**, surpassing Doubao-Seed-Realtime-1.0 (61.5), GPT-Live-1 (80.1), and Gemini 4 Live (59.0). It also delivers the strongest sub-100B audio and omni-modal understanding while keeping general vision-language and reasoning capabilities intact.

- **🧩 Customizable full-duplex interaction:** MiniCPM-o 5.5 natively supports **[DuFlex](./DuFlex_en.md)**, enabling flexible customization of full-duplex interactions through **lightweight harness adjustments**. With simple configurations to multimodal context, prompts, and tools, the model adapts what it monitors, when it speaks or acts silently, and whether it outputs **speech or structured UI**.

- **🖥️ Parallel foreground and background execution:** MiniCPM-o 5.5 acts as a real-time full-duplex front-end while delegating **computer use (CUA)** and long-horizon tasks to **background models and agents**. Through **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** and **AgentBus**, it coordinates background models and external agents (e.g., Codex, Claude Code) over shared memory to dispatch, update, or cancel tasks during live conversation.

- **⚡ Low-latency on-device inference:** MiniCPM-o 5.5 runs in real time locally on **M4 iPad**, accelerated by **Lookahead Expert Scheduling 2.0 (LES 2.0)** across both prefill and decoding. Combined with on-device memory and quantization optimizations, it cuts memory use by **82%** (42.4 → 7.58 GiB) and P95 decision latency from 2.28 s to **0.88 s**.

- **🔌 Broad hardware and serving ecosystem:** MiniCPM-o 5.5 supports **Huawei Ascend, Intel, AMD, MetaX, Houmo AI, and Calculet** on Day 0, with wider chip coverage via FlagOS (FlagRelease). It runs out of the box on **vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, and llama.cpp-omni**.

## Evaluation

We evaluate MiniCPM-o 5.5 along two dimensions: full-duplex interaction and foundational capabilities across modalities.

### Full-duplex omni-modal interaction and agent benchmarks

<p align="center">
  <a href="../assets/minicpmo5dot5/duplex_radar.png"><img src="../assets/minicpmo5dot5/radar-spacer.svg" alt="" width="15.5%" height="1"><img src="../assets/minicpmo5dot5/duplex_radar.png" alt="MiniCPM-o 5.5 · Full-duplex benchmark radar chart" width="84%"></a>
</p>

**Full-duplex audiovisual, speech and agent results**

[![MiniCPM-o 5.5 · Full-duplex audiovisual, speech and agent benchmark results](../assets/minicpmo5dot5/duplex_table.png)](../assets/minicpmo5dot5/duplex_table.png)

### Foundational capabilities across different modalities

<p align="center">
  <a href="../assets/minicpmo5dot5/simplex_radar.png"><img src="../assets/minicpmo5dot5/radar-spacer.svg" alt="" width="10.1%" height="1"><img src="../assets/minicpmo5dot5/simplex_radar.png" alt="MiniCPM-o 5.5 · Simplex benchmark radar chart" width="84%"></a>
</p>

**Vision-language understanding**

[![MiniCPM-o 5.5 · Simplex benchmark table 1](../assets/minicpmo5dot5/simplex_table_1.png)](../assets/minicpmo5dot5/simplex_table_1.png)

**Language capabilities**

[![MiniCPM-o 5.5 · Simplex benchmark table 2](../assets/minicpmo5dot5/simplex_table_2.png)](../assets/minicpmo5dot5/simplex_table_2.png)

**Omni-modal understanding**

[![MiniCPM-o 5.5 · Simplex benchmark table 3](../assets/minicpmo5dot5/simplex_table_3.png)](../assets/minicpmo5dot5/simplex_table_3.png)

**Audio understanding and speech generation**

[![MiniCPM-o 5.5 · Audio understanding and speech generation benchmark table](../assets/minicpmo5dot5/simplex_table_4.png)](../assets/minicpmo5dot5/simplex_table_4.png)

<a name="weights"></a>

## Model Weights

Official BF16 and quantized checkpoints for MiniCPM-o 5.5:

| Model | Variant | Downloads |
| --- | --- | --- |
| MiniCPM-o 5.5 | <a name="bf16"></a>**BF16** | <a name="hugging-face"></a>[Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5) · <a name="modelscope"></a>[ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5) |
| MiniCPM-o 5.5 | <a name="gguf"></a>**GGUF** | [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf) · [ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5-gguf) |
| MiniCPM-o 5.5 | <a name="awq"></a>**AWQ** | [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ) · [ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5-AWQ) |
| MiniCPM-o 5.5 | <a name="gptq"></a>**GPTQ** | [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5-GPTQ) · [ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5-GPTQ) |

<a name="usages"></a>

## Quick start

<a name="inference"></a>
<a name="local-inference"></a>

### Inference and deployment

<a name="inference-code"></a>

#### Inference with Transformers

Use Hugging Face Transformers to load MiniCPM-o 5.5 in Python and run offline inference on text, images, audio, and video.

To get started, follow our [**Transformers Guide**](./minicpm_o5dot5/transformers.md) for setup instructions and inference examples.

#### Inference with high-performance serving engines

To interact with MiniCPM-o 5.5 in real time, choose an inference engine based on your hardware, workload, and latency requirements.

- [**llama.cpp-omni**](https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md)
- [**SGLang-Omni**](https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/minicpm_o_5_5.md)
- [**vLLM / vLLM-Omni**](./minicpm_o5dot5/vllm.md)

#### On-Device Deployment

Use this [**SKILL**](https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md) to run MiniCPM-o 5.5 locally on a Mac with Apple silicon. It guides your coding agent through downloading the GGUF weights, building the inference engine, starting the services, and verifying the deployment.

#### Desktop and Computer Use (CUA)

MiniCPM-o 5.5 does not yet support end-to-end **computer use (CUA)** on its own. For a smooth CUA experience, pair it with a background model or agent in [**CPM-o Desktop**](https://github.com/OpenBMB/CPM-o-Desktop) ([Desktop App](https://openbmb.cn/en/application/cpm-o-desktop)).

#### WebUI Demo and Customization

[**WebUI Gallery**](https://github.com/OpenBMB/MiniCPM-o-Demo) is a ready-to-use interface for full-duplex conversations. You can try MiniCPM-o 5.5 directly in your browser or use the interface as a starting point for your own application. [**DuFlex SKILL**](https://github.com/OpenBMB/MiniCPM-o-Demo/blob/main/hub/.agents/skills/create-scene/SKILL.md) makes it easy to customize how the agent interacts with you.

<a name="license"></a>

### Model and code licenses

Code and model weights are released under the [Apache-2.0 License](../LICENSE).
