[← 返回首页](../README_zh.md) · [English](./minicpm_o5dot5_en.md)

<a name="minicpm-o-55-使用指南"></a>

# MiniCPM-o 5.5

<p align="center">
  <img src="../assets/minicpmo5dot5/minicpm-o-5_5_zh.png" alt="MiniCPM-o 5.5 · 原生全双工全模态智能体模型，35B-A3B MoE" width="100%">
</p>

[模型亮点](#highlights) · [性能评估](#evaluation) · [模型权重](#model-weights) · [快速开始](#quick-start)

MiniCPM-o 5.5 是全球首个**原生全双工全模态智能体模型**。模型采用 **35B-A3B MoE** 架构，将全双工对话推进到全双工行动——能够**边听、边看、边说，同时思考和调用工具**，甚至可在 **M4 iPad** 等移动设备上本地实时运行。

<a name="highlights"></a>

## 模型亮点

- **🛠️ 全双工全模态原生工具调用：** MiniCPM-o 5.5 让全双工对话成为人与智能体实时协作的新方式。我们将 Omni-Flow 扩展为 **OmniAgent-Flow**，通过时分复用让实时视频、音频、语音输出与不同时长的思考推理和工具调用共享同一时间线——用户还在表达时智能体即可开始行动，工具执行期间仍能持续观察画面与对话，并随时响应打断或意图变化。

- **🏆 无损全能的开源全双工 SOTA：** MiniCPM-o 5.5 在 **100B 参数以下全模态模型中达到 SOTA**，在 **Omni-StreamingEval**、**FDB v1.5** 和全双工智能体评测 **FDB v3** 上分别取得 **76.6**、**86.4** 和 **60.0** 分，分别超越 **Doubao-Seed-Realtime-1.0**（61.5）、**GPT-Live-1**（80.1）和 **Gemini 4 Live**（59.0）。模型斩获 100B 以下最强的音频与全模态理解能力，同时无损保持了 **MiniCPM-V 4.7** 的图文理解与语言推理水平。

- **🧩 高度可定制的全双工交互：** **[DuFlex](./DuFlex.md)** 让开发者无需繁琐脚手架，即可灵活定义智能体关注什么画面、何时开口或静默执行、调用哪些工具，以及以语音还是智能 UI 呈现结果；配合 **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)**，还可接入 **Codex**、**Claude Code** 在后台处理复杂任务并保持前台实时交互。

- **⚡ M4 iPad 本地实时交互：** 基于最新的 **Lookahead Expert Scheduling 2.0（LES 2.0）** 推理加速技术（将前瞻专家调度从解码扩展至预填充阶段），端侧优化使内存占用降低 **82%**（**42.4 → 7.58 GiB**），P95 帧级决策延迟从 **2.28 秒降至 0.88 秒**，在 **M4 iPad** 上实现流畅的本地全双工交互。

- **🔌 广泛的硬件与推理生态：** 已完成对**华为昇腾、Intel、沐曦（MetaX）、后摩智能（Houmo AI）**的 Day-0 适配，并通过 **FlagOS（FlagRelease）** 原生覆盖更多硬件平台，开箱支持 **vLLM、vLLM-Omni、SGLang-Omni、llama.cpp 和 llama.cpp-omni** 推理部署。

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
