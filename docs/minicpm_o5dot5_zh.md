[← 返回首页](../README_zh.md) · [English](./minicpm_o5dot5_en.md)

<a name="minicpm-o-55-使用指南"></a>

# MiniCPM-o 5.5

<p align="center">
  <img src="../assets/minicpmo5dot5/minicpm-o-5_5_zh.png" alt="MiniCPM-o 5.5 · 原生全双工全模态智能体模型，35B-A3B MoE" width="100%">
</p>

[模型亮点](#highlights) · [性能评估](#evaluation) · [模型权重](#model-weights) · [快速开始](#quick-start)

MiniCPM-o 5.5 是全球首个**原生全双工全模态智能体模型**。模型基于 **35B-A3B MoE** 架构，将实时全双工交互从对话推进至自主行动，在持续接收实时视频与音频流的同时，并行完成语音对话、思考推理与工具调用。

<a name="highlights"></a>

## 模型亮点

- **🛠️ 全双工全模态原生工具调用：** 我们将 Omni-Flow 扩展为 **OmniAgent-Flow**，基于时分复用（TDM）机制将连续音视频感知、语音生成与不定长的思考推理、工具调用统一在同一时间线上交错执行。工具运行期间模型仍能持续感知画面与语音交互，并实时响应用户的插话打断与意图变更。

- **🏆 开源全双工全模态 SOTA：** MiniCPM-o 5.5 在 **100B 参数以下全模态模型中取得 SOTA**，在全双工视听评测 **Omni-StreamingEval**、音频双工评测 **FDB v1.5** 与全双工智能体评测 **FDB v3** 上分别达到 **76.6**、**86.4** 和 **60.0** 分，超越 **Doubao-Seed-Realtime-1.0**（61.5）、**GPT-Live-1**（80.1）和 **Gemini 4 Live**（59.0）。模型在实现 100B 以下最强音频与全模态理解能力的同时，无损保持了通用图文理解与语言推理性能。

- **🧩 可定制的全双工交互：** **[DuFlex](./DuFlex.md)** 是面向全双工模型的原生交互定制范式，使模型在连续视听流中的实时感知、话轮时机与行动策略可通过轻量级 Harness 直接调控。开发者无需搭建复杂的外部状态机或编排脚手架，只需配置多模态上下文流、行为准则提示词与工具接口，即可定义模型持续监测的画面信息、主动开口或静默执行的时机，以及以语音还是结构化 UI 呈现结果。

- **🖥️ 前后台并行的长程任务执行：** 全双工智能体运行时 **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** 将低延迟的前台实时全双工交互与后台异步长程执行解耦，支持接入 **Codex**、**Claude Code** 等外部智能体；通过 **AgentBus** 与共享记忆机制，MiniCPM-o 5.5 可在不阻塞实时对话的前提下派发、更新或取消后台任务。

- **⚡ 低延迟端侧 MoE 实时推理：** **Lookahead Expert Scheduling 2.0（LES 2.0）** 将跨层前瞻专家调度从解码阶段扩展至预填充阶段；结合端侧内存与量化布局优化，内存占用降低 **82%**（**42.4 → 7.58 GiB**），P95 帧级决策延迟从 **2.28 秒降至 0.88 秒**，在 **M4 iPad** 上实现本地实时全双工交互。

- **🔌 广泛的硬件与推理服务生态：** 已完成对**华为昇腾、Intel、沐曦（MetaX）、后摩智能（Houmo AI）**的 Day-0 硬件适配，通过 **FlagOS（FlagRelease）** 原生拓展更多芯片平台，并开箱支持 **vLLM、vLLM-Omni、SGLang-Omni、llama.cpp 和 llama.cpp-omni** 推理部署。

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

<a name="license"></a>

### 模型与代码许可

本仓库代码与模型权重均采用 [Apache-2.0 协议](../LICENSE) 开源。
