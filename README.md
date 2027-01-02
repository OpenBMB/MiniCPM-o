<div align="center">

<a href="#minicpm-o-55"><img src="./assets/minicpmo5dot5/minicpm-o-5_5.png" alt="MiniCPM-o 5.5 · Native full-duplex omni-modal agent model, 35B-A3B MoE" width="100%"></a>

<p align="center">
  <a href="./docs/minicpm_o5dot5_en.md"><strong>MiniCPM-o 5.5</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5" title="MiniCPM-o 5.5 on Hugging Face"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5" title="MiniCPM-o 5.5 on ModelScope"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
  &emsp;
  <a href="./docs/minicpm_v4dot7_en.md"><strong>MiniCPM-V 4.7</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B on Hugging Face"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B on ModelScope"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
</p>
<p align="center">
  <a href="https://openbmb.cn/en/model/minicpm-o-5-5" title="MiniCPM-o 5.5 blog">Blog</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.ai/playground/duplex">Try It Live</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.ai/console/docs/api/o5_5">API</a> &ensp;·&ensp;
  <a href="https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md" title="Deploy MiniCPM-o 5.5 with llama.cpp-omni on Apple Silicon">SKILL</a> &ensp;·&ensp;
  <a href="https://openbmb.cn/en/application/cpm-o-desktop" title="CPM-o Desktop">Desktop APP</a> &ensp;|&ensp; <a href="./README_zh.md">中文</a>
</p>

</div>

## News
- **2026-12-29** 🔥🔥🔥 We open source **MiniCPM-o 5.5**. The blog, model weights, and deployment guides are now available! [See released resources](#quick-start).
- **2026-12-23** 📢📢📢 We release **MiniCPM-o 5.5 API**, the world's first native full-duplex omni-modal agent model that can listen, watch and speak while thinking and acting. Try MiniCPM-o 5.5 on the **[Official Platform](https://platform.modelbest.ai/playground/duplex)** or follow the **[API Guide](https://platform.modelbest.ai/console/docs/api/o5_5)** to integrate it into your application.

## MiniCPM-o 5.5

MiniCPM-o 5.5 is the world's first **native full-duplex omni-modal agent model**. Built on a **35B-A3B MoE** architecture, it extends full-duplex interaction from conversation to autonomous action. It continuously processes live video and audio while speaking, reasoning, and calling tools.

### Highlights

- **🛠️ Native full-duplex omni-modal tool calling:** With **OmniAgent-Flow**, MiniCPM-o 5.5 uses time-division multiplexing (TDM) to interleave live video, audio, speech, reasoning, and tool calls on one timeline. It **keeps watching and conversing while tools run**, adapting immediately to user barge-in or intent changes.

- **🏆 Open-source full-duplex omni-modal SOTA:** MiniCPM-o 5.5 achieves **SOTA among sub-100B omni-modal models**. It scores **76.6** on **Omni-StreamingEval**, **86.4** on **FDB v1.5**, and **60.0** on **FDB v3**, surpassing Doubao-Seed-Realtime-1.0 (61.5), GPT-Live-1 (80.1), and Gemini 4 Live (59.0). It also delivers the strongest sub-100B audio and omni-modal understanding while keeping general vision-language and reasoning capabilities intact.

- **🧩 Customizable full-duplex interaction:** MiniCPM-o 5.5 natively supports **[DuFlex](./docs/DuFlex_en.md)**, enabling flexible customization of full-duplex interactions through **lightweight harness adjustments**. With simple configurations to multimodal context, prompts, and tools, the model adapts what it monitors, when it speaks or acts silently, and whether it outputs **speech or structured UI**.

- **🖥️ Parallel foreground and background execution:** MiniCPM-o 5.5 acts as a real-time full-duplex front-end while **delegating computer use (CUA)** and long-horizon tasks to **background models and agents**. Through **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** and **AgentBus**, it coordinates background models and external agents (e.g., Codex, Claude Code) over shared memory to dispatch, update, or cancel tasks during live conversation.

- **⚡ Low-latency on-device inference:** MiniCPM-o 5.5 runs in real time locally on **M4 iPad**, accelerated by **Lookahead Expert Scheduling 2.0 (LES 2.0)** across both prefill and decoding. Combined with on-device memory and quantization optimizations, it cuts memory use by **82%** (42.4 → 7.58 GiB) and P95 decision latency from 2.28 s to **0.88 s**.

- **🔌 Broad hardware and serving ecosystem:** MiniCPM-o 5.5 supports **Huawei Ascend, Intel, AMD, MetaX, Houmo AI, and Calculet** on Day 0, with wider chip coverage via FlagOS (FlagRelease). It runs out of the box on **vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, and llama.cpp-omni**.

### Quick start

<table>
  <thead>
    <tr>
      <th align="left">Section</th>
      <th align="left">Resources</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2"><strong>Platform and API</strong></td>
      <td><a href="https://platform.modelbest.ai/playground/duplex">Official Platform</a>&nbsp;<sub>(<a href="https://platform.modelbest.ai/playground/duplex" title="Official Platform (Global)">Global</a>&nbsp;/&nbsp;<a href="https://platform.modelbest.cn/playground/duplex" title="Official Platform (Mainland China)">CN</a>)</sub></td>
    </tr>
    <tr>
      <td><a href="https://platform.modelbest.ai/console/docs/api/o5_5">API Guide</a>&nbsp;<sub>(<a href="https://platform.modelbest.ai/console/docs/api/o5_5" title="API Guide (Global)">Global</a>&nbsp;/&nbsp;<a href="https://platform.modelbest.cn/console/docs/api/o5_5" title="API Guide (Mainland China)">CN</a>)</sub></td>
    </tr>
    <tr>
      <td rowspan="2"><strong>Model Weights</strong></td>
      <td>BF16&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5">Hugging Face</a> · <a href="https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5">ModelScope</a></td>
    </tr>
    <tr>
      <td>Quantized&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf">GGUF</a> · <a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ">AWQ</a> · <a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-GPTQ">GPTQ</a></td>
    </tr>
    <tr>
      <td rowspan="2"><strong>Inference</strong></td>
      <td><a href="./docs/minicpm_o5dot5/transformers.md">Transformers</a></td>
    </tr>
    <tr>
      <td><a href="https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md">llama.cpp-omni</a> · <a href="https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/minicpm_o_5_5.md">SGLang-Omni</a> · <a href="./docs/minicpm_o5dot5/vllm.md">vLLM / vLLM-Omni</a></td>
    </tr>
    <tr>
      <td><strong>On-device Deployment</strong></td>
      <td><a href="https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md" title="MiniCPM-o 5.5 deployment skill for Apple Silicon Macs">Local demo SKILL</a></td>
    </tr>
    <tr>
      <td><strong>Desktop and Computer Use</strong></td>
      <td><a href="https://github.com/OpenBMB/CPM-o-Desktop">CPM-o Desktop</a> · <a href="https://openbmb.cn/en/application/cpm-o-desktop">Desktop App</a></td>
    </tr>
    <tr>
      <td><strong>WebUI Demo and Customization</strong></td>
      <td><a href="https://github.com/OpenBMB/MiniCPM-o-Demo">WebUI Gallery</a> · <a href="https://github.com/OpenBMB/MiniCPM-o-Demo/blob/main/hub/.agents/skills/create-scene/SKILL.md">DuFlex SKILL</a></td>
    </tr>
  </tbody>
</table>

> **Note on Computer Use (CUA):** MiniCPM-o 5.5 does not yet support end-to-end CUA on its own. For a smooth CUA experience, pair it with a background model or agent in **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)**.

### Examples

<p align="center">
  <a href="https://youtu.be/VZRT1rIzvOo"><img src="./assets/minicpmo5dot5/video_cover.png" alt="MiniCPM-o 5.5 demo video cover" width="800"></a>
</p>

### Evaluation

We evaluate MiniCPM-o 5.5 along two dimensions: full-duplex interaction and foundational capabilities across modalities.

#### Full-duplex omni-modal interaction and agent capabilities

<p align="center">
  <a href="./assets/minicpmo5dot5/duplex_radar.png"><img src="./assets/minicpmo5dot5/radar-spacer.svg" alt="" width="13%" height="1"><img src="./assets/minicpmo5dot5/duplex_radar.png" alt="MiniCPM-o 5.5 · Full-duplex benchmark radar chart" width="70%"></a>
</p>

<details>
<summary><strong>Full-duplex audiovisual, speech, and agent benchmarks</strong></summary>

[![MiniCPM-o 5.5 · Full-duplex audiovisual, speech and agent benchmark results](./assets/minicpmo5dot5/duplex_table.png)](./assets/minicpmo5dot5/duplex_table.png)

</details>

#### Foundational capabilities across different modalities

<p align="center">
  <a href="./assets/minicpmo5dot5/simplex_radar.png"><img src="./assets/minicpmo5dot5/radar-spacer.svg" alt="" width="8.5%" height="1"><img src="./assets/minicpmo5dot5/simplex_radar.png" alt="MiniCPM-o 5.5 · Simplex benchmark radar chart" width="70%"></a>
</p>

<details>
<summary><strong>Vision-language understanding</strong></summary>

[![MiniCPM-o 5.5 · Simplex benchmark table 1](./assets/minicpmo5dot5/simplex_table_1.png)](./assets/minicpmo5dot5/simplex_table_1.png)

</details>

<details>
<summary><strong>Language capabilities</strong></summary>

[![MiniCPM-o 5.5 · Simplex benchmark table 2](./assets/minicpmo5dot5/simplex_table_2.png)](./assets/minicpmo5dot5/simplex_table_2.png)

</details>

<details>
<summary><strong>Omni-modal understanding</strong></summary>

[![MiniCPM-o 5.5 · Simplex benchmark table 3](./assets/minicpmo5dot5/simplex_table_3.png)](./assets/minicpmo5dot5/simplex_table_3.png)

</details>

<details>
<summary><strong>Audio understanding and speech generation</strong></summary>

[![MiniCPM-o 5.5 · Audio understanding and speech generation benchmark table](./assets/minicpmo5dot5/simplex_table_4.png)](./assets/minicpmo5dot5/simplex_table_4.png)

</details>

## MiniCPM-V 4.7

MiniCPM-V 4.7 is the latest model in the MiniCPM-V series, available in **35B-A3B and 1B variants**. The 35B-A3B variant is the series' first MoE model. Its main features include:

- **🚀 A new performance–efficiency Pareto frontier.** The 35B-A3B and 1B variants each advance the performance–efficiency Pareto frontier for multimodal large language models. In Instruct mode, 35B-A3B **achieves a higher overall score in less inference time than Qwen3.6 35B-A3B**; the 1B variant further improves on MiniCPM-V 4.6's core capabilities and **substantially outperforms Qwen3.5 0.8B in both overall score and inference efficiency**.
- **📱 The first open-source MoE to run smoothly on-device without compromising performance.** Powered by the latest [Lookahead Expert Scheduling (LES)](https://github.com/OpenBMB/llama.cpp-omni/blob/main/docs/les/lookahead-expert-scheduling.md) inference acceleration technique, MiniCPM-V 4.7 35B-A3B becomes the first open-source MoE model to run smoothly on-device without compromising performance, achieving a **decoding speed of 13+ tokens/s with just 3 GB of memory** on iPhone 17 Pro Max. We also support **DSpark speculative decoding**, with dedicated heads available for **1B** ([**DSpark-BF16**](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark), [**DSpark-GGUF**](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark-gguf)) and **35B-A3B** ([**DSpark-BF16**](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark), [**DSpark-GGUF**](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf)).
- **🛠️ Broad platform support and easy customization.** MiniCPM-V 4.7 supports **iOS, Android, and HarmonyOS**, and **supports chip platforms from Intel, AMD, Arm, Rockchip, and Houmo**, covering a diverse range of mobile devices and local computing scenarios. We also open-source [Self-Replay Fine-Tuning (SRFT)](https://openbmb.cn/en/blog/self-replay-fine-tuning), helping developers **extend model capabilities at low cost while reducing forgetting of existing capabilities**.

<a name="capability-alongside-inference-cost"></a>

### Significantly Advancing the Performance–Efficiency Pareto Frontier

<p align="center">
  <a href="./assets/minicpmv4.7/performance_efficiency_frontier.png"><img src="./assets/minicpmv4.7/performance_efficiency_frontier.png" alt="MiniCPM-V 4.7 35B-A3B and 1B: average evaluation score versus inference time. Stars and circles denote non-reasoning mode; diamonds denote reasoning mode." width="760"></a>
</p>

<a name="smooth-on-device-moe-inference-without-compromising-performance"></a>
<a name="see-it-in-action"></a>

<p align="center">
  <a href="./assets/minicpmv4.7/moe_speed_comparison_en.gif"><img src="./assets/minicpmv4.7/moe_speed_comparison_en.gif" alt="MiniCPM-V 4.7 35B-A3B on-device inference efficiency: after optimization on the left, before optimization on the right." width="420"></a>
</p>

<a name="model-weights"></a>
[Model guide](./docs/minicpm_v4dot7_en.md) · [Weights & DSpark heads](./docs/minicpm_v4dot7_en.md#model-weights) · [Evaluation](./docs/minicpm_v4dot7_en.md#evaluation) · [On-device inference](./docs/minicpm_v4dot7_en.md#on-device-capability-and-efficiency) · [Examples](./docs/minicpm_v4dot7_en.md#examples) · [Usage](./docs/minicpm_v4dot7_en.md#usages)

<a name="model-zoo"></a>
<a name="choose-your-model"></a>

## Model overview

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
      <td nowrap="nowrap"><b>Models</b></td>
      <td>35B-A3B MoE</td>
      <td>35B-A3B MoE · 1B</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Core capabilities</b></td>
      <td>Real-time, full-duplex voice and video conversations with native tool calling</td>
      <td>Image, multi-image, document and video understanding</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Technical features</b></td>
      <td>OmniAgent-Flow TDM full-duplex tool calling · DuFlex customizable duplex interaction · LES 2.0 on-device acceleration</td>
      <td>Mixed 4×/16× visual token compression; smooth on-device inference without compromising performance</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Model guides</b></td>
      <td><a href="./docs/minicpm_o5dot5_en.md">MiniCPM-o 5.5 model guide</a></td>
      <td><a href="./docs/minicpm_v4dot7_en.md">MiniCPM-V 4.7 model guide</a></td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Examples</b></td>
      <td><a href="#examples">Examples</a></td>
      <td><a href="./docs/minicpm_v4dot7_en.md#examples">Examples</a></td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Evaluation</b></td>
      <td><a href="./docs/minicpm_o5dot5_en.md#evaluation">Evaluation</a></td>
      <td><a href="./docs/minicpm_v4dot7_en.md#evaluation">Evaluation</a></td>
    </tr>
  </tbody>
</table>

## Earlier updates

- **2026-10-28** · We open-source the [MiniCPM-OCR suite](https://github.com/OpenBMB/MiniCPM-OCR), pairing two models for fast, accurate parsing and result verification: MiniCPM-OCR 1.0 (based on MiniCPM-V 4.6, SOTA on Real5-OmniDocBench and OCRBench v2) and MiniCPM-OCR Jev for result correctness checks.
- **2026-10-15** · We release DSpark speculative decoding heads in BF16 and GGUF for both MiniCPM-V 4.7 variants: 1B ([DSpark-BF16](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark), [DSpark-GGUF](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark-gguf)) and 35B-A3B ([DSpark-BF16](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark), [DSpark-GGUF](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf)).
- **2026-10-12** · MiniCPM-V 4.7 released — the first open-source MoE model to run smoothly on-device without compromising performance, setting a new multimodal performance–efficiency Pareto frontier. [See what's new](./docs/minicpm_v4dot7_en.md).
- **2026-06-25** · MiniCPM-V 4.6 joined the [official Ollama model library](https://ollama.com/library/minicpm-v4.6).
- **2026-05-17** · Released [API access](./docs/api.md) for MiniCPM-V 4.6.
- **2026-05-11** · Released [MiniCPM-V 4.6](./docs/minicpm_v4dot6_en.md), with mixed 4×/16× visual token compression and mobile deployment support.

### Community milestones

- **2025-01-19** · MiniCPM-o reached No. 1 on GitHub Trending and No. 2 on Hugging Face Trending.
- **2024-05-23** · MiniCPM-V reached No. 1 on both GitHub Trending and Hugging Face Trending.

## Built with MiniCPM

| Project | What you can explore |
|:---|:---|
| [OpenAvatarChat](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) | Interactive digital-human conversations on a single PC |
| [Ollama-OCR](https://github.com/imanoop7/Ollama-OCR) | Extract text from images and PDFs with local vision-language models |
| [comfyui_LLM_party](https://github.com/heshengtao/comfyui_LLM_party) | Connect language and vision models to ComfyUI workflows |

Community projects may support different model generations. Check each project's model list. [More community projects](./docs/project_en.md#awesome-work-using-minicpm-v--o)

<a name="docs--research"></a>

## Project resources

| Category | Links |
|:---|:---|
| **Model documentation** | [MiniCPM-o 5.5](./docs/minicpm_o5dot5_en.md) · [MiniCPM-V 4.7](./docs/minicpm_v4dot7_en.md) |
| **Deployment & development** | [Deployment & training](./docs/deployment_en.md) · [Cookbook](https://github.com/OpenSQZ/MiniCPM-V-CookBook) · [Documentation site](https://minicpm-o.readthedocs.io/en/latest/index.html) |
| **Papers** | [Technical reports & related papers](./docs/project_en.md#technical-reports-and-key-techniques-papers) |
| **Versions & updates** | [Earlier models](./docs/project_en.md#legacy-models) · [Full release history](./docs/changelog_en.md) |
| **Community** | [Discord](https://discord.com/invite/7q3ry8Ny8K) · [WeChat](./docs/wechat.md) · [Feishu / Lark](./assets/feishu_qrcode.png) · [MiniCPM Wiki](https://openbmb.cn/docs/) |
| **License & usage** | [Apache-2.0](./LICENSE) · [Model license](./docs/project_en.md#model-license) · [Usage statement](./docs/project_en.md#statement) |

Developed by [THUNLP](https://nlp.csai.tsinghua.edu.cn/) and [ModelBest](https://modelbest.cn/). Code and model weights are released under Apache-2.0.

## Citation

If you find our model/code/paper helpful, please consider citing our papers 📝 and staring us ⭐️！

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
