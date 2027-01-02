<div align="center">

<a href="#minicpm-o-55"><img src="./assets/minicpmo5dot5/minicpm-o-5_5_zh.png" alt="MiniCPM-o 5.5 · 原生全双工全模态智能体模型，35B-A3B MoE" width="100%"></a>

<p align="center">
  <a href="./docs/minicpm_o5dot5_zh.md"><strong>MiniCPM-o 5.5</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5" title="MiniCPM-o 5.5 · Hugging Face"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5" title="MiniCPM-o 5.5 · ModelScope"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
  &emsp;
  <a href="./docs/minicpm_v4dot7_zh.md"><strong>MiniCPM-V 4.7</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B · Hugging Face"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B · ModelScope"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
</p>
<p align="center">
  <a href="https://openbmb.cn/model/minicpm-o-5-5" title="MiniCPM-o 5.5 博客">博客</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.cn/playground/duplex">在线体验</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.cn/console/docs/api/o5_5">API</a> &ensp;·&ensp;
  <a href="https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md" title="在 Apple 芯片 Mac 上使用 llama.cpp-omni 部署 MiniCPM-o 5.5">SKILL</a> &ensp;·&ensp;
  <a href="https://openbmb.cn/application/cpm-o-desktop" title="CPM-o Desktop">桌面应用</a> &ensp;|&ensp; <a href="./README.md">English</a>
</p>

</div>

## 最新动态
- **2026-12-29** 🔥🔥🔥 我们正式开源 **MiniCPM-o 5.5**。技术博客、模型权重和部署指南现已发布！[查看已发布的资源](#quick-start)。
- **2026-12-23** 📢📢📢 我们发布了 **MiniCPM-o 5.5 API**。MiniCPM-o 5.5 是全球首个原生全双工全模态智能体模型，能够边听边看边说，边思考边行动。欢迎在 **[官方体验平台](https://platform.modelbest.cn/playground/duplex)** 试用，或参照 **[API 指南](https://platform.modelbest.cn/console/docs/api/o5_5)** 将模型接入你的应用。

## MiniCPM-o 5.5

MiniCPM-o 5.5 是全球首个**原生全双工全模态智能体模型**，采用 **35B-A3B MoE** 架构，将实时全双工交互从对话推进至自主行动。模型可在持续接收实时音视频流的同时，并行完成语音对话、思考推理与工具调用。

### 模型亮点

- **🛠️ 全双工全模态原生工具调用：** 基于 **OmniAgent-Flow** 架构，MiniCPM-o 5.5 采用时分复用（TDM）机制，在同一时间线上交错执行实时音视频感知、语音生成、思考推理与工具调用。工具运行期间，模型仍能**持续观察画面并保持对话**，实时响应用户的打断与意图变更。

- **🏆 开源全双工全模态 SOTA：** MiniCPM-o 5.5 在 **100B 参数以下全模态模型中取得 SOTA**。它在 **Omni-StreamingEval**、**FDB v1.5** 和 **FDB v3** 上分别取得 **76.6**、**86.4** 和 **60.0** 分，超越 Doubao-Seed-Realtime-1.0（61.5）、GPT-Live-1（80.1）和 Gemini 4 Live（59.0）。模型同时具备 100B 以下最强的音频与全模态理解能力，并无损保持了通用图文理解与推理性能。

- **🧩 可定制的全双工交互：** MiniCPM-o 5.5 原生支持 **[DuFlex](./docs/DuFlex.md)**，让开发者能够通过**轻量级的 Harness 调整**来灵活定制全双工交互。只需对多模态上下文、提示词与工具做简单配置，模型即可按需调整监测的画面内容、开口或静默执行的时机，以及**语音或结构化 UI** 的输出形式。

- **🖥️ 前后台并行的长程任务执行：** MiniCPM-o 5.5 作为前台实时全双工交互中枢，可将<strong>电脑操作（CUA）</strong>与复杂长程任务委派至**后台模型与智能体异步执行**。配合 **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** 与 **AgentBus**，模型通过共享记忆协同后台模型及 Codex、Claude Code 等智能体，在实时对话中随时派发、更新或取消任务。

- **⚡ 低延迟端侧实时推理：** MiniCPM-o 5.5 可在 **M4 iPad** 上本地实时运行，通过 **Lookahead Expert Scheduling 2.0（LES 2.0）** 将前瞻专家调度覆盖至预填充与解码全阶段。结合端侧内存与量化优化，模型内存占用降低 **82%**（42.4 → 7.58 GiB），P95 决策延迟从 2.28 秒降至 **0.88 秒**。

- **🔌 广泛的硬件与推理服务生态：** MiniCPM-o 5.5 已完成<strong>华为昇腾、Intel、AMD、沐曦（MetaX）、后摩智能（Houmo AI）、原粒半导体（Calculet）</strong>的 Day-0 适配，并通过 FlagOS（FlagRelease）拓展更多芯片平台。模型同时开箱支持 **vLLM、vLLM-Omni、SGLang-Omni、llama.cpp 和 llama.cpp-omni** 推理部署。

<a name="quick-start"></a>

### 快速开始

<table>
  <thead>
    <tr>
      <th align="left">模块</th>
      <th align="left">相关资源</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2"><strong>平台与 API</strong></td>
      <td><a href="https://platform.modelbest.cn/playground/duplex">官方体验平台</a>&nbsp;<sub>(<a href="https://platform.modelbest.ai/playground/duplex" title="官方体验平台（全球）">Global</a>&nbsp;/&nbsp;<a href="https://platform.modelbest.cn/playground/duplex" title="官方体验平台（中国大陆）">CN</a>)</sub></td>
    </tr>
    <tr>
      <td><a href="https://platform.modelbest.cn/console/docs/api/o5_5">API 指南</a>&nbsp;<sub>(<a href="https://platform.modelbest.ai/console/docs/api/o5_5" title="API 指南（全球）">Global</a>&nbsp;/&nbsp;<a href="https://platform.modelbest.cn/console/docs/api/o5_5" title="API 指南（中国大陆）">CN</a>)</sub></td>
    </tr>
    <tr>
      <td rowspan="2"><strong>模型权重</strong></td>
      <td>BF16&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5">Hugging Face</a> · <a href="https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5">ModelScope</a></td>
    </tr>
    <tr>
      <td>量化&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf">GGUF</a> · <a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ">AWQ</a> · <a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-GPTQ">GPTQ</a></td>
    </tr>
    <tr>
      <td rowspan="2"><strong>推理</strong></td>
      <td><a href="./docs/minicpm_o5dot5/transformers.md">Transformers</a></td>
    </tr>
    <tr>
      <td><a href="https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md">llama.cpp-omni</a> · <a href="https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/minicpm_o_5_5.md">SGLang-Omni</a> · <a href="./docs/minicpm_o5dot5/vllm_zh.md">vLLM / vLLM-Omni</a></td>
    </tr>
    <tr>
      <td><strong>端侧部署</strong></td>
      <td><a href="https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md" title="在 Apple 芯片 Mac 上使用 llama.cpp-omni 部署 MiniCPM-o 5.5">本地 Demo SKILL</a></td>
    </tr>
    <tr>
      <td><strong>桌面应用与电脑操作</strong></td>
      <td><a href="https://github.com/OpenBMB/CPM-o-Desktop">CPM-o Desktop</a> · <a href="https://openbmb.cn/application/cpm-o-desktop">桌面客户端</a></td>
    </tr>
    <tr>
      <td><strong>WebUI 界面与 Harness 定制</strong></td>
      <td><a href="https://github.com/OpenBMB/MiniCPM-o-Demo">WebUI Gallery</a> · <a href="https://github.com/OpenBMB/MiniCPM-o-Demo/blob/main/hub/.agents/skills/create-scene/SKILL.md">DuFlex SKILL</a></td>
    </tr>
  </tbody>
</table>

> **电脑操作（CUA）说明：** MiniCPM-o 5.5 暂不具备端到端 CUA 能力，可结合 **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** 搭配后台模型或智能体使用，获得流畅的 CUA 体验。

<a name="examples"></a>

### 示例

<p align="center">
  <a href="https://youtu.be/VZRT1rIzvOo"><img src="./assets/minicpmo5dot5/video_cover.png" alt="MiniCPM-o 5.5 演示视频封面" width="800"></a>
</p>

### 性能评估

我们从全双工交互能力和各模态基础能力两个维度对 MiniCPM-o 5.5 进行系统评估。

<a name="全双工全模态交互与智能体评测"></a>

#### 全双工全模态交互与智能体能力

<p align="center">
  <a href="./assets/minicpmo5dot5/duplex_radar_zh.png"><img src="./assets/minicpmo5dot5/radar-spacer.svg" alt="" width="13%" height="1"><img src="./assets/minicpmo5dot5/duplex_radar_zh.png" alt="MiniCPM-o 5.5 · 全双工评测雷达图" width="70%"></a>
</p>

<details>
<summary><strong>全双工视听、语音与智能体评测详情</strong></summary>

[![MiniCPM-o 5.5 · 全双工视听、语音与智能体评测对比](./assets/minicpmo5dot5/duplex_table_zh.png)](./assets/minicpmo5dot5/duplex_table_zh.png)

</details>

<a name="基础能力评测"></a>

#### 各模态基础能力

<p align="center">
  <a href="./assets/minicpmo5dot5/simplex_radar.png"><img src="./assets/minicpmo5dot5/radar-spacer.svg" alt="" width="8.5%" height="1"><img src="./assets/minicpmo5dot5/simplex_radar.png" alt="MiniCPM-o 5.5 · 单工评测雷达图" width="70%"></a>
</p>

<details>
<summary><strong>图文理解</strong></summary>

[![MiniCPM-o 5.5 · 单工评测表 1](./assets/minicpmo5dot5/simplex_table_1.png)](./assets/minicpmo5dot5/simplex_table_1.png)

</details>

<details>
<summary><strong>语言能力</strong></summary>

[![MiniCPM-o 5.5 · 单工评测表 2](./assets/minicpmo5dot5/simplex_table_2.png)](./assets/minicpmo5dot5/simplex_table_2.png)

</details>

<details>
<summary><strong>全模态理解</strong></summary>

[![MiniCPM-o 5.5 · 单工评测表 3](./assets/minicpmo5dot5/simplex_table_3.png)](./assets/minicpmo5dot5/simplex_table_3.png)

</details>

<details>
<summary><strong>音频理解与语音生成</strong></summary>

[![MiniCPM-o 5.5 · 音频理解与语音生成评测表](./assets/minicpmo5dot5/simplex_table_4.png)](./assets/minicpmo5dot5/simplex_table_4.png)

</details>

## MiniCPM-V 4.7

MiniCPM-V 4.7 是 MiniCPM-V 系列的最新模型，提供 **35B-A3B 和 1B 两种规格**，其中 35B-A3B 是 MiniCPM-V 系列首个 MoE 模型。主要特点包括：

- **🚀 性能与效率的新帕累托前沿。** MiniCPM-V 4.7 以 35B-A3B 与 1B 分别刷新了多模态大模型的性能—效率帕累托前沿。在 Instruct 模式下，35B-A3B **以更短的推理时间取得比 Qwen3.6 35B-A3B 更高的综合得分**；1B 版本相比 MiniCPM-V 4.6 持续提升基础能力，并在**综合得分和推理效率上均显著领先 Qwen3.5 0.8B**。
- **📱 首个端侧无损流畅的开源 MoE**。基于最新的 [LES（前瞻专家调度）](https://github.com/OpenBMB/llama.cpp-omni/blob/main/docs/les/lookahead-expert-scheduling.zh.md) 推理加速技术，MiniCPM-V 4.7 35B-A3B 成为首个支持端侧无损流畅运行的开源 MoE 模型，在 iPhone 17 Pro Max 上**仅需 3 GB 内存即可达到 13+ token/s 的解码速度**。我们也适配了 **DSpark 投机采样**，并提供 **1B**（[**DSpark-BF16**](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark)、[**DSpark-GGUF**](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark-gguf)）和 **35B-A3B**（[**DSpark-BF16**](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark)、[**DSpark-GGUF**](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf)）的投机采样头。
- **🛠️ 多平台支持，开发者友好。** MiniCPM-V 4.7 同时支持 **iOS、安卓和鸿蒙**，并**适配 Intel、AMD、Arm、瑞芯微、后摩等芯片平台**，覆盖更多移动设备与本地计算场景。同步开源 [Self-Replay Fine-Tuning (SRFT)](https://openbmb.cn/blog/self-replay-fine-tuning) 微调方案，帮助开发者**低成本扩展模型能力，减少对已有能力的遗忘**。

<a name="capability-alongside-inference-cost"></a>

### 刷新性能与推理效率的帕累托前沿

<p align="center">
  <a href="./assets/minicpmv4.7/performance_efficiency_frontier_zh.png"><img src="./assets/minicpmv4.7/performance_efficiency_frontier_zh.png" alt="MiniCPM-V 4.7 35B-A3B 和 1B 的平均评测得分与推理时间对比；星形和圆形为非思考模式，菱形为思考模式。" width="760"></a>
</p>

<a name="无损且流畅的-moe-端侧推理"></a>
<a name="see-it-in-action"></a>

<p align="center">
  <a href="./assets/minicpmv4.7/moe_speed_comparison_zh.gif"><img src="./assets/minicpmv4.7/moe_speed_comparison_zh.gif" alt="MiniCPM-V 4.7 35B-A3B 端侧推理效率对比：左侧为优化后，右侧为优化前。" width="420"></a>
</p>

<a name="模型权重"></a>
[模型指南](./docs/minicpm_v4dot7_zh.md) · [模型权重与 DSpark 采样头](./docs/minicpm_v4dot7_zh.md#模型权重) · [性能评估](./docs/minicpm_v4dot7_zh.md#性能评估) · [端侧推理](./docs/minicpm_v4dot7_zh.md#端侧能力与效率) · [典型示例](./docs/minicpm_v4dot7_zh.md#典型示例) · [使用说明](./docs/minicpm_v4dot7_zh.md#使用说明)

<a name="模型库"></a>
<a name="选择模型"></a>

## 模型概览

<table>
  <thead>
    <tr>
      <th align="left" width="180" nowrap="nowrap"></th>
      <th align="left"><b>MiniCPM-o 5.5</b></th>
      <th align="left"><b>MiniCPM-V 4.7</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td nowrap="nowrap"><b>模型规格</b></td>
      <td>35B-A3B MoE</td>
      <td>35B-A3B MoE · 1B</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>核心能力</b></td>
      <td>实时全双工语音与视频对话，支持原生工具调用</td>
      <td>单图、多图、文档与视频理解</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>技术特性</b></td>
      <td>OmniAgent-Flow 时分复用全双工工具调用 · DuFlex 轻量 Harness 双工交互定制 · LES 2.0 端侧推理加速</td>
      <td>4×/16× 混合视觉 token 压缩，端侧无损流畅推理</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>模型指南</b></td>
      <td><a href="./docs/minicpm_o5dot5_zh.md">MiniCPM-o 5.5 模型指南</a></td>
      <td><a href="./docs/minicpm_v4dot7_zh.md">MiniCPM-V 4.7 模型指南</a></td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>示例</b></td>
      <td><a href="#examples">示例</a></td>
      <td><a href="./docs/minicpm_v4dot7_zh.md#典型示例">示例</a></td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>性能评估</b></td>
      <td><a href="./docs/minicpm_o5dot5_zh.md#evaluation">性能评估</a></td>
      <td><a href="./docs/minicpm_v4dot7_zh.md#性能评估">性能评估</a></td>
    </tr>
  </tbody>
</table>

## 历史更新

- **2026-10-28** · 我们开源了 [MiniCPM-OCR 套件](https://github.com/OpenBMB/MiniCPM-OCR)。两个模型配合完成快速、准确的文档解析与结果校验。MiniCPM-OCR 1.0 基于 MiniCPM-V 4.6，在 Real5-OmniDocBench 和 OCRBench v2 上取得最佳成绩。MiniCPM-OCR Jev 负责检查解析结果是否正确。
- **2026-10-15** · 我们为 MiniCPM-V 4.7 的两种规格发布了 BF16 和 GGUF 格式的 DSpark 投机采样头。1B 版本提供 [DSpark-BF16](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark) 和 [DSpark-GGUF](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark-gguf)，35B-A3B 版本提供 [DSpark-BF16](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark) 和 [DSpark-GGUF](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf)。
- **2026-10-12** · MiniCPM-V 4.7 发布，成为首个能在端侧无损流畅运行的开源 MoE 模型，刷新了多模态模型的性能—效率帕累托前沿。[查看新特性](./docs/minicpm_v4dot7_zh.md)。
- **2026-06-25** · MiniCPM-V 4.6 加入 [Ollama 官方模型库](https://ollama.com/library/minicpm-v4.6)。
- **2026-05-17** · 发布 MiniCPM-V 4.6 的 [API 服务](./docs/api.md)。
- **2026-05-11** · 发布 [MiniCPM-V 4.6](./docs/minicpm_v4dot6_zh.md)，支持 4 倍/16 倍混合视觉 token 压缩与移动端部署。

### 社区里程碑

- **2025-01-19** · MiniCPM-o 登顶 GitHub Trending，并位列 Hugging Face Trending 第二。
- **2024-05-23** · MiniCPM-V 登顶 GitHub Trending 和 Hugging Face Trending。

<a name="用-minicpm-做些什么"></a>

## 基于 MiniCPM 构建的应用

| 社区项目 | 可以探索的用法 |
|:---|:---|
| [OpenAvatarChat](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) | 在单台 PC 上实现交互式数字人对话 |
| [Ollama-OCR](https://github.com/imanoop7/Ollama-OCR) | 通过本地视觉语言模型提取图像和 PDF 中的文字 |
| [comfyui_LLM_party](https://github.com/heshengtao/comfyui_LLM_party) | 把语言与视觉模型接入 ComfyUI 工作流 |

社区项目支持的模型代际可能不同，请查看各自的模型列表。[更多社区作品](./docs/project_zh.md#基于-minicpm-v--o-的更多项目)

<a name="文档与研究"></a>

## 项目资源

| 类别 | 链接 |
|:---|:---|
| **模型文档** | [MiniCPM-o 5.5](./docs/minicpm_o5dot5_zh.md) · [MiniCPM-V 4.7](./docs/minicpm_v4dot7_zh.md) |
| **部署与开发** | [部署与训练](./docs/deployment_zh.md) · [Cookbook](https://github.com/OpenSQZ/MiniCPM-V-CookBook) · [文档网站](https://minicpm-o.readthedocs.io/en/latest/index.html) |
| **论文资料** | [技术报告与相关论文](./docs/project_zh.md#技术报告和支撑技术论文) |
| **版本与更新** | [历史模型](./docs/project_zh.md#历史版本模型) · [完整更新记录](./docs/changelog_zh.md) |
| **社区交流** | [Discord](https://discord.com/invite/7q3ry8Ny8K) · [微信](./docs/wechat.md) · [飞书 / Lark](./assets/feishu_qrcode.png) · [MiniCPM 知识库](https://openbmb.cn/docs/) |
| **协议与声明** | [Apache-2.0](./LICENSE) · [模型协议](./docs/project_zh.md#模型协议) · [使用声明](./docs/project_zh.md#声明) |

本项目由 [清华大学自然语言处理实验室（THUNLP）](https://nlp.csai.tsinghua.edu.cn/)和[面壁智能](https://modelbest.cn/)共同开发，代码与模型权重采用 Apache-2.0 协议。

## 引用

如果我们的模型、代码或论文对你有帮助，欢迎引用相关论文 📝，也欢迎给本项目点个 Star ⭐️！

```bibtex
@misc{cui2026minicpmo45realtimefullduplex,
      title={MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction},
      author={Junbo Cui and Bokai Xu and Chongyi Wang and Tianyu Yu and Weiyue Sun and Yingjing Xu and Tianran Wang and Zhihui He and Wenshuo Ma and Tianchi Cai and others},
      year={2026},
      url={https://arxiv.org/abs/2604.27393},
}

@proceedings{yu2025minicpmv45cookingefficient,
      title={MiniCPM-V 4.5: Cooking Efficient MLLMs via Architecture, Data, and Training Recipe},
      author={Tianyu Yu and Zefan Wang and Chongyi Wang and Fuwei Huang and Wenshuo Ma and Zhihui He and Tianchi Cai and Weize Chen and Yuxiang Huang and Yuanqian Zhao and others},
      year={2025},
      url={https://arxiv.org/abs/2509.18154},
}

@article{yao2024minicpm,
  title={MiniCPM-V: A GPT-4V Level MLLM on Your Phone},
  author={Yao, Yuan and Yu, Tianyu and Zhang, Ao and Wang, Chongyi and Cui, Junbo and Zhu, Hongji and Cai, Tianchi and Li, Haoyu and Zhao, Weilin and He, Zhihui and others},
  journal={arXiv preprint arXiv:2408.01800},
  year={2024}
}

@misc{nang2026macci,
  title={Myanmar AI Cultural Contribution Initiative (MACCI) Dataset},
  author={Nang Htike Aung},
  year={2026},
  doi={10.5281/zenodo.25788222},
  url={https://doi.org/10.5281/zenodo.25788222},
}
```
