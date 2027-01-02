[← 返回首页](../README_zh.md) · [English](./minicpm_o5dot5_en.md)

<a name="minicpm-o-55-使用指南"></a>

# MiniCPM-o 5.5

<p align="center">
  <img src="../assets/minicpmo5dot5/minicpm-o-5_5_zh.png" alt="MiniCPM-o 5.5 · 原生全双工全模态智能体模型，35B-A3B MoE" width="100%">
</p>

[模型亮点](#highlights) · [性能评估](#evaluation) · [模型权重](#model-weights) · [快速开始](#quick-start)

MiniCPM-o 5.5 是全球首个**原生全双工全模态智能体模型**，采用 **35B-A3B MoE** 架构，将实时全双工交互从对话推进至自主行动。模型可在持续接收实时音视频流的同时，并行完成语音对话、思考推理与工具调用。

<a name="highlights"></a>

## 模型亮点

- **🛠️ 全双工全模态原生工具调用：** 基于 **OmniAgent-Flow** 架构，MiniCPM-o 5.5 采用时分复用（TDM）机制，在同一时间线上交错执行实时音视频感知、语音生成、思考推理与工具调用。工具运行期间，模型仍能**持续观察画面并保持对话**，实时响应用户的打断与意图变更。

- **🏆 开源全双工全模态 SOTA：** MiniCPM-o 5.5 在 **100B 参数以下全模态模型中取得 SOTA**。它在 **Omni-StreamingEval**、**FDB v1.5** 和 **FDB v3** 上分别取得 **76.6**、**86.4** 和 **60.0** 分，超越 Doubao-Seed-Realtime-1.0（61.5）、GPT-Live-1（80.1）和 Gemini 4 Live（59.0）。模型同时具备 100B 以下最强的音频与全模态理解能力，并无损保持了通用图文理解与推理性能。

- **🧩 可定制的全双工交互：** MiniCPM-o 5.5 原生支持 **[DuFlex](./DuFlex.md)**，让开发者能够通过**轻量级的 Harness 调整**来灵活定制全双工交互。只需对多模态上下文、提示词与工具做简单配置，模型即可按需调整监测的画面内容、开口或静默执行的时机，以及**语音或结构化 UI** 的输出形式。

- **🖥️ 前后台并行的长程任务执行：** MiniCPM-o 5.5 作为前台实时全双工交互中枢，可将<strong>电脑操作（CUA）</strong>与复杂长程任务委派至**后台模型与智能体异步执行**。配合 **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** 与 **AgentBus**，模型通过共享记忆协同后台模型及 Codex、Claude Code 等智能体，在实时对话中随时派发、更新或取消任务。

- **⚡ 低延迟端侧实时推理：** MiniCPM-o 5.5 可在 **M4 iPad** 上本地实时运行，通过 **Lookahead Expert Scheduling 2.0（LES 2.0）** 将前瞻专家调度覆盖至预填充与解码全阶段。结合端侧内存与量化优化，模型内存占用降低 **82%**（42.4 → 7.58 GiB），P95 决策延迟从 2.28 秒降至 **0.88 秒**。

- **🔌 广泛的硬件与推理服务生态：** MiniCPM-o 5.5 已完成<strong>华为昇腾、Intel、AMD、沐曦（MetaX）、后摩智能（Houmo AI）、原粒半导体（Calculet）</strong>的 Day-0 适配，并通过 FlagOS（FlagRelease）拓展更多芯片平台。模型同时开箱支持 **vLLM、vLLM-Omni、SGLang-Omni、llama.cpp 和 llama.cpp-omni** 推理部署。

<a name="evaluation"></a>

## 性能评估

我们从全双工交互能力和各模态基础能力两个维度对 MiniCPM-o 5.5 进行系统评估。

### 全双工全模态交互与智能体评测

<p align="center">
  <a href="../assets/minicpmo5dot5/duplex_radar_zh.png"><img src="../assets/minicpmo5dot5/radar-spacer.svg" alt="" width="15.5%" height="1"><img src="../assets/minicpmo5dot5/duplex_radar_zh.png" alt="MiniCPM-o 5.5 · 全双工评测雷达图" width="84%"></a>
</p>

**全双工视听、语音与智能体评测结果**

[![MiniCPM-o 5.5 · 全双工视听、语音与智能体评测对比](../assets/minicpmo5dot5/duplex_table_zh.png)](../assets/minicpmo5dot5/duplex_table_zh.png)

### 基础能力评测

<p align="center">
  <a href="../assets/minicpmo5dot5/simplex_radar.png"><img src="../assets/minicpmo5dot5/radar-spacer.svg" alt="" width="10.1%" height="1"><img src="../assets/minicpmo5dot5/simplex_radar.png" alt="MiniCPM-o 5.5 · 单工评测雷达图" width="84%"></a>
</p>

**图文理解**

[![MiniCPM-o 5.5 · 单工评测表 1](../assets/minicpmo5dot5/simplex_table_1.png)](../assets/minicpmo5dot5/simplex_table_1.png)

**文本能力**

[![MiniCPM-o 5.5 · 单工评测表 2](../assets/minicpmo5dot5/simplex_table_2.png)](../assets/minicpmo5dot5/simplex_table_2.png)

**全模态理解**

[![MiniCPM-o 5.5 · 单工评测表 3](../assets/minicpmo5dot5/simplex_table_3.png)](../assets/minicpmo5dot5/simplex_table_3.png)

**音频理解与语音生成**

[![MiniCPM-o 5.5 · 音频理解与语音生成评测表](../assets/minicpmo5dot5/simplex_table_4.png)](../assets/minicpmo5dot5/simplex_table_4.png)

<a name="weights"></a>
<a name="model-weights"></a>

## 模型权重

MiniCPM-o 5.5 官方 BF16 与量化权重下载：

| 模型 | 权重版本 | 下载 |
| --- | --- | --- |
| MiniCPM-o 5.5 | <a name="bf16"></a>**BF16** | <a name="hugging-face"></a>[Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5) · <a name="modelscope"></a>[ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5) |
| MiniCPM-o 5.5 | <a name="gguf"></a>**GGUF** | [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf) · [ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5-gguf) |
| MiniCPM-o 5.5 | <a name="awq"></a>**AWQ** | [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ) · [ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5-AWQ) |
| MiniCPM-o 5.5 | <a name="gptq"></a>**GPTQ** | [Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5-GPTQ) · [ModelScope](https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5-GPTQ) |

<a name="usages"></a>
<a name="quick-start"></a>

## 快速开始

<a name="inference"></a>
<a name="本地推理"></a>

### 推理与部署

<a name="inference-code"></a>
<a name="推理代码"></a>

#### 基于 Transformers 推理

在 Python 中使用 Hugging Face Transformers 加载 MiniCPM-o 5.5，对文本、图像、音频和视频进行离线推理。

参照 [**Transformers 指南**](./minicpm_o5dot5/transformers.md) 配置环境并运行推理示例。

#### 使用高性能推理服务引擎

根据你的硬件配置、工作负载和延迟要求，选择合适的推理引擎，与 MiniCPM-o 5.5 进行实时交互。

- [**llama.cpp-omni**](https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md)
- [**SGLang-Omni**](https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/minicpm_o_5_5.md)
- [**vLLM / vLLM-Omni**](./minicpm_o5dot5/vllm_zh.md)

#### 端侧部署

借助这个 [**SKILL**](https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md)，你可以在搭载 Apple 芯片的 Mac 上本地运行 MiniCPM-o 5.5。它会引导 Agent 下载 GGUF 权重、编译推理引擎、启动服务，并验证部署是否成功。

#### 桌面应用与电脑操作（CUA）

MiniCPM-o 5.5 暂不具备端到端<strong>电脑操作（CUA）</strong>能力，可结合 [**CPM-o Desktop**](https://github.com/OpenBMB/CPM-o-Desktop)（[桌面客户端](https://openbmb.cn/application/cpm-o-desktop)）搭配后台模型或智能体使用，获得流畅的 CUA 体验。

#### WebUI 界面与 Harness 定制

[**WebUI Gallery**](https://github.com/OpenBMB/MiniCPM-o-Demo) 提供开箱即用的全双工交互界面。你可以在浏览器中直接体验 MiniCPM-o 5.5，也可以在此基础上开发自己的应用。借助 [**DuFlex SKILL**](https://github.com/OpenBMB/MiniCPM-o-Demo/blob/main/hub/.agents/skills/create-scene/SKILL.md)，你可以轻松定制智能体与你的交互方式。

<a name="license"></a>

### 模型与代码许可

本仓库代码与模型权重均采用 [Apache-2.0 协议](../LICENSE) 开源。
