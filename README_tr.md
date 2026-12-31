<div align="center">

<a href="#minicpm-o-55"><img src="./assets/minicpmo5dot5/minicpm-o-5_5.png" alt="MiniCPM-o 5.5 · Yerel tam çift yönlü omni-modal ajan modeli, 35B-A3B MoE" width="100%"></a>

<p align="center">
  <a href="./docs/minicpm_o5dot5_en.md"><strong>MiniCPM-o 5.5</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5" title="MiniCPM-o 5.5, Hugging Face üzerinde"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5" title="MiniCPM-o 5.5, ModelScope üzerinde"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
  &emsp;
  <a href="./docs/minicpm_v4dot7_en.md"><strong>MiniCPM-V 4.7</strong></a>&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B, Hugging Face üzerinde"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/huggingface_logo-noborder.svg" width="19" height="18" alt="Hugging Face"></sub></a>&ensp;<a href="https://modelscope.cn/models/OpenBMB/MiniCPM-V-4.7-35B-A3B" title="MiniCPM-V 4.7 35B-A3B, ModelScope üzerinde"><sub><img src="https://cdn.jsdelivr.net/gh/OpenBMB/MiniCPM-OCR@f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/assets/minicpm-ocr/modelscope_logo_padded.svg" width="25" height="18" alt="ModelScope"></sub></a>
</p>
<p align="center">
  <a href="https://openbmb.cn/en/model/minicpm-o-5-5" title="MiniCPM-o 5.5 blogu">Blog</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.ai/playground/duplex">Canlı Deneyin</a> &ensp;·&ensp;
  <a href="https://platform.modelbest.ai/console/docs/api/o5_5">API</a> &ensp;·&ensp;
  <a href="https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md" title="Apple Silicon üzerinde llama.cpp-omni ile MiniCPM-o 5.5 dağıtımı">SKILL</a> &ensp;·&ensp;
  <a href="https://openbmb.cn/en/application/cpm-o-desktop" title="CPM-o Desktop">Masaüstü Uygulaması</a> &ensp;|&ensp; <a href="./README.md">English</a> &ensp;|&ensp; <a href="./README_zh.md">中文</a>
</p>

</div>

## Haberler
- **2026-12-29** 🔥🔥🔥 **MiniCPM-o 5.5**'i açık kaynak olarak yayımlıyoruz. Blog, model ağırlıkları ve dağıtım kılavuzları artık yayında! [Yayımlanan kaynaklara bakın](#hızlı-başlangıç).
- **2026-12-23** 📢📢📢 **MiniCPM-o 5.5 API**'yi yayımlıyoruz: dinlerken, izlerken ve konuşurken aynı anda düşünebilen ve eyleme geçebilen, dünyanın ilk yerel tam çift yönlü omni-modal ajan modeli. MiniCPM-o 5.5'i **[Resmî Platform](https://platform.modelbest.ai/playground/duplex)** üzerinde deneyin veya uygulamanıza entegre etmek için **[API Kılavuzu](https://platform.modelbest.ai/console/docs/api/o5_5)**'nu izleyin.

## MiniCPM-o 5.5

MiniCPM-o 5.5, dünyanın ilk **yerel tam çift yönlü omni-modal ajan modelidir**. **35B-A3B MoE** mimarisi üzerine kurulu olan model, tam çift yönlü etkileşimi sohbetten özerk eyleme taşır. Konuşurken, akıl yürütürken ve araç çağırırken canlı video ve sesi kesintisiz işler.

### Öne çıkanlar

- **🛠️ Yerel tam çift yönlü omni-modal araç çağrısı:** **OmniAgent-Flow** ile MiniCPM-o 5.5, canlı video, ses, konuşma, akıl yürütme ve araç çağrılarını tek bir zaman çizelgesinde iç içe geçirmek için zaman bölmeli çoğullama (TDM) kullanır. Araçlar çalışırken izlemeye ve sohbete devam eder; kullanıcının araya girmesine veya niyet değişikliğine anında uyum sağlar.

- **🏆 Açık kaynak tam çift yönlü omni-modal SOTA:** MiniCPM-o 5.5, **100B altı omni-modal modeller arasında SOTA** elde eder. **Omni-StreamingEval** üzerinde **76.6**, **FDB v1.5** üzerinde **86.4** ve **FDB v3** üzerinde **60.0** puan alarak **Doubao-Seed-Realtime-1.0** (61.5), **GPT-Live-1** (80.1) ve **Gemini 4 Live** (59.0) modellerini geride bırakır. Genel görüntü-dil ve akıl yürütme yeteneklerini korurken 100B altı ses ve omni-modal anlamada da öne geçer.

- **🧩 Özelleştirilebilir tam çift yönlü etkileşim:** MiniCPM-o 5.5, **[DuFlex](./docs/DuFlex_en.md)** desteğini yerel olarak sunar; hafif harness ayarlarıyla tam çift yönlü etkileşimlerin esnek biçimde özelleştirilmesini sağlar. Bağlam akışları, istemler ve araçlara yönelik basit yapılandırmalarla model; neyi izlediğini, ne zaman konuştuğunu veya sessizce eyleme geçtiğini ve çıktının konuşma mı yoksa yapılandırılmış arayüz mü olacağını uyarlar.

- **🖥️ Ön plan ve arka planın paralel yürütülmesi:** MiniCPM-o 5.5, gerçek zamanlı tam çift yönlü bir ön yüz olarak çalışırken uzun ufuklu görevleri eşzamansız arka plan ajanlarına devreder. **[CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop)** ve **AgentBus** aracılığıyla **Codex** ve **Claude Code** gibi ajanları paylaşılan bellek üzerinden koordine eder; canlı konuşma sırasında görevleri dağıtır, günceller veya iptal eder.

- **⚡ Düşük gecikmeli cihaz üzerinde çıkarım:** MiniCPM-o 5.5, **M4 iPad** üzerinde yerel olarak gerçek zamanlı çalışır; hem prefill hem de kod çözme aşamalarında **Lookahead Expert Scheduling 2.0 (LES 2.0)** ile hızlandırılır. Cihaz üzerindeki bellek ve kuantizasyon iyileştirmeleriyle birlikte bellek kullanımını **%82** azaltır (**42.4 → 7.58 GiB**) ve P95 karar gecikmesini **2.28 s** değerinden **0.88 s** değerine indirir.

- **🔌 Geniş donanım ve sunum ekosistemi:** MiniCPM-o 5.5, Day 0'da **Huawei Ascend, Intel, AMD, MetaX, Houmo AI ve Calculet** desteği sunar; **FlagOS (FlagRelease)** ile daha geniş çip kapsamına ulaşır. **vLLM, vLLM-Omni, SGLang-Omni, llama.cpp ve llama.cpp-omni** üzerinde kutudan çıktığı gibi çalışır.

### Hızlı başlangıç

<table>
  <thead>
    <tr>
      <th align="left">Bölüm</th>
      <th align="left">Kaynaklar</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2"><strong>Platform ve API</strong></td>
      <td><a href="https://platform.modelbest.ai/playground/duplex">Resmî Platform</a>&nbsp;<sub>(<a href="https://platform.modelbest.ai/playground/duplex" title="Resmî Platform (Global)">Global</a>&nbsp;/&nbsp;<a href="https://platform.modelbest.cn/playground/duplex" title="Resmî Platform (Çin Ana Karası)">CN</a>)</sub></td>
    </tr>
    <tr>
      <td><a href="https://platform.modelbest.ai/console/docs/api/o5_5">API Kılavuzu</a>&nbsp;<sub>(<a href="https://platform.modelbest.ai/console/docs/api/o5_5" title="API Kılavuzu (Global)">Global</a>&nbsp;/&nbsp;<a href="https://platform.modelbest.cn/console/docs/api/o5_5" title="API Kılavuzu (Çin Ana Karası)">CN</a>)</sub></td>
    </tr>
    <tr>
      <td rowspan="2"><strong>Model Ağırlıkları</strong></td>
      <td>BF16&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5">Hugging Face</a> · <a href="https://modelscope.cn/models/OpenBMB/MiniCPM-o-5_5">ModelScope</a></td>
    </tr>
    <tr>
      <td>Kuantize&ensp;<a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf">GGUF</a> · <a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-AWQ">AWQ</a> · <a href="https://huggingface.co/openbmb/MiniCPM-o-5_5-GPTQ">GPTQ</a></td>
    </tr>
    <tr>
      <td rowspan="2"><strong>Çıkarım</strong></td>
      <td><a href="./docs/minicpm_o5dot5/transformers.md">Transformers</a></td>
    </tr>
    <tr>
      <td><a href="https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md">llama.cpp-omni</a> · <a href="https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/minicpm_o_5_5.md">SGLang-Omni</a> · <a href="./docs/minicpm_o5dot5/vllm.md">vLLM / vLLM-Omni</a></td>
    </tr>
    <tr>
      <td><strong>Cihaz Üzerinde Dağıtım</strong></td>
      <td><a href="https://github.com/openbmb/llama.cpp-omni/blob/main/docs/SKILL.md" title="Apple Silicon Mac'ler için MiniCPM-o 5.5 dağıtım skill belgesi">Yerel demo SKILL</a></td>
    </tr>
  </tbody>
</table>

### Örnekler

<p align="center">
  <a href="https://youtu.be/VZRT1rIzvOo"><img src="./assets/minicpmo5dot5/video_cover.png" alt="MiniCPM-o 5.5 demo videosu kapağı" width="800"></a>
</p>

### Değerlendirme

MiniCPM-o 5.5'i iki boyutta değerlendiriyoruz: tam çift yönlü etkileşim ve kipler genelinde temel yetenekler.

#### Tam çift yönlü omni-modal etkileşim ve ajan yetenekleri

<p align="center">
  <a href="./assets/minicpmo5dot5/duplex_radar.png"><img src="./assets/minicpmo5dot5/radar-spacer.svg" alt="" width="13%" height="1"><img src="./assets/minicpmo5dot5/duplex_radar.png" alt="MiniCPM-o 5.5 · Tam çift yönlü kıyaslama radar grafiği" width="70%"></a>
</p>

<details>
<summary><strong>Tam çift yönlü görsel-işitsel, konuşma ve ajan kıyaslamaları</strong></summary>

[![MiniCPM-o 5.5 · Tam çift yönlü görsel-işitsel, konuşma ve ajan kıyaslama sonuçları](./assets/minicpmo5dot5/duplex_table.png)](./assets/minicpmo5dot5/duplex_table.png)

</details>

#### Farklı modalitelerde temel yetenekler

<p align="center">
  <a href="./assets/minicpmo5dot5/simplex_radar.png"><img src="./assets/minicpmo5dot5/radar-spacer.svg" alt="" width="8.5%" height="1"><img src="./assets/minicpmo5dot5/simplex_radar.png" alt="MiniCPM-o 5.5 · Simplex kıyaslama radar grafiği" width="70%"></a>
</p>

<details>
<summary><strong>Görüntü-dil anlama</strong></summary>

[![MiniCPM-o 5.5 · Simplex kıyaslama tablosu 1](./assets/minicpmo5dot5/simplex_table_1.png)](./assets/minicpmo5dot5/simplex_table_1.png)

</details>

<details>
<summary><strong>Dil yetenekleri</strong></summary>

[![MiniCPM-o 5.5 · Simplex kıyaslama tablosu 2](./assets/minicpmo5dot5/simplex_table_2.png)](./assets/minicpmo5dot5/simplex_table_2.png)

</details>

<details>
<summary><strong>Omni-modal anlama</strong></summary>

[![MiniCPM-o 5.5 · Simplex kıyaslama tablosu 3](./assets/minicpmo5dot5/simplex_table_3.png)](./assets/minicpmo5dot5/simplex_table_3.png)

</details>

<details>
<summary><strong>Ses anlama ve konuşma üretimi</strong></summary>

[![MiniCPM-o 5.5 · Ses anlama ve konuşma üretimi kıyaslama tablosu](./assets/minicpmo5dot5/simplex_table_4.png)](./assets/minicpmo5dot5/simplex_table_4.png)

</details>

## MiniCPM-V 4.7

MiniCPM-V 4.7, MiniCPM-V serisinin en yeni modelidir ve **35B-A3B ile 1B varyantları** halinde sunulur. 35B-A3B varyantı, serinin ilk MoE modelidir. Başlıca özellikleri şunlardır:

- **🚀 Performans ile verimlilikte yeni bir Pareto cephesi.** 35B-A3B ve 1B varyantları, çok kipli büyük dil modelleri için performans–verimlilik Pareto cephesini ayrı ayrı ilerletir. Instruct kipinde 35B-A3B, **Qwen3.6 35B-A3B'ye göre daha kısa çıkarım süresinde daha yüksek genel puan elde eder**; 1B varyantı MiniCPM-V 4.6'nın temel yeteneklerini daha da geliştirir ve **hem genel puanda hem de çıkarım verimliliğinde Qwen3.5 0.8B'yi belirgin biçimde geride bırakır**.
- **📱 Performanstan ödün vermeden cihaz üzerinde akıcı çalışan ilk açık kaynak MoE.** En yeni [Lookahead Expert Scheduling (LES)](https://github.com/OpenBMB/llama.cpp-omni/blob/main/docs/les/lookahead-expert-scheduling.md) çıkarım hızlandırma tekniğiyle MiniCPM-V 4.7 35B-A3B, performanstan ödün vermeden cihaz üzerinde akıcı çalışan ilk açık kaynak MoE modeli olur; iPhone 17 Pro Max üzerinde **yalnızca 3 GB bellekle 13+ token/s kod çözme hızına** ulaşır. Ayrıca **DSpark spekülatif kod çözmeyi** destekliyoruz; **1B** ([**DSpark-BF16**](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark), [**DSpark-GGUF**](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark-gguf)) ve **35B-A3B** ([**DSpark-BF16**](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark), [**DSpark-GGUF**](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf)) için özel başlıklar sunulur.
- **🛠️ Geniş platform desteği ve kolay özelleştirme.** MiniCPM-V 4.7; **iOS, Android ve HarmonyOS** destekler ve **Intel, AMD, Arm, Rockchip ile Houmo çip platformlarını** destekleyerek çeşitli mobil cihazları ve yerel hesaplama senaryolarını kapsar. Ayrıca [Self-Replay Fine-Tuning (SRFT)](https://openbmb.cn/en/blog/self-replay-fine-tuning) yöntemini açık kaynak olarak yayımlıyoruz; bu, geliştiricilerin **mevcut yeteneklerin unutulmasını azaltırken model yeteneklerini düşük maliyetle genişletmesine** yardımcı olur.

<a name="capability-alongside-inference-cost"></a>

### Performans ve verimlilik Pareto cephesinde belirgin ilerleme

<p align="center">
  <a href="./assets/minicpmv4.7/performance_efficiency_frontier.png"><img src="./assets/minicpmv4.7/performance_efficiency_frontier.png" alt="MiniCPM-V 4.7 35B-A3B ve 1B: ortalama değerlendirme puanına karşı çıkarım süresi. Yıldızlar ve daireler akıl yürütmesiz kipi; baklavalar akıl yürütme kipini gösterir." width="760"></a>
</p>

<a name="smooth-on-device-moe-inference-without-compromising-performance"></a>
<a name="see-it-in-action"></a>

<p align="center">
  <a href="./assets/minicpmv4.7/moe_speed_comparison_en.gif"><img src="./assets/minicpmv4.7/moe_speed_comparison_en.gif" alt="MiniCPM-V 4.7 35B-A3B cihaz üzerinde çıkarım verimliliği: solda iyileştirme sonrası, sağda iyileştirme öncesi." width="420"></a>
</p>

<a name="model-weights"></a>
[Model kılavuzu](./docs/minicpm_v4dot7_en.md) · [Ağırlıklar ve DSpark başlıkları](./docs/minicpm_v4dot7_en.md#model-weights) · [Değerlendirme](./docs/minicpm_v4dot7_en.md#evaluation) · [Cihaz üzerinde çıkarım](./docs/minicpm_v4dot7_en.md#on-device-capability-and-efficiency) · [Örnekler](./docs/minicpm_v4dot7_en.md#examples) · [Kullanım](./docs/minicpm_v4dot7_en.md#usages)

<a name="model-zoo"></a>
<a name="choose-your-model"></a>

## Modele genel bakış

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
      <td nowrap="nowrap"><b>Modeller</b></td>
      <td>35B-A3B MoE</td>
      <td>35B-A3B MoE · 1B</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Temel yetenekler</b></td>
      <td>Yerel araç çağrısıyla gerçek zamanlı, tam çift yönlü ses ve video konuşmaları</td>
      <td>Görüntü, çoklu görüntü, belge ve video anlama</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Teknik özellikler</b></td>
      <td>OmniAgent-Flow TDM tam çift yönlü araç çağrısı · DuFlex ile özelleştirilebilir çift yönlü etkileşim · LES 2.0 cihaz üzerinde hızlandırma</td>
      <td>Karışık 4×/16× görsel token sıkıştırması; performanstan ödün vermeden akıcı cihaz üzerinde çıkarım</td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Model kılavuzları</b></td>
      <td><a href="./docs/minicpm_o5dot5_en.md">MiniCPM-o 5.5 model kılavuzu</a></td>
      <td><a href="./docs/minicpm_v4dot7_en.md">MiniCPM-V 4.7 model kılavuzu</a></td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Örnekler</b></td>
      <td><a href="#örnekler">Örnekler</a></td>
      <td><a href="./docs/minicpm_v4dot7_en.md#examples">Örnekler</a></td>
    </tr>
    <tr>
      <td nowrap="nowrap"><b>Değerlendirme</b></td>
      <td><a href="./docs/minicpm_o5dot5_en.md#evaluation">Değerlendirme</a></td>
      <td><a href="./docs/minicpm_v4dot7_en.md#evaluation">Değerlendirme</a></td>
    </tr>
  </tbody>
</table>

## Önceki güncellemeler

- **2026-10-28** · Hızlı ve doğru ayrıştırma ile sonuç doğrulaması için iki modeli bir araya getiren [MiniCPM-OCR paketini](https://github.com/OpenBMB/MiniCPM-OCR) açık kaynak olarak yayımlıyoruz: MiniCPM-OCR 1.0 (MiniCPM-V 4.6 tabanlı, Real5-OmniDocBench ve OCRBench v2 üzerinde SOTA) ve sonuç doğruluğu denetimi için MiniCPM-OCR Jev.
- **2026-10-15** · MiniCPM-V 4.7'nin her iki varyantı için BF16 ve GGUF biçiminde DSpark spekülatif kod çözme başlıklarını yayımlıyoruz: 1B ([DSpark-BF16](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark), [DSpark-GGUF](https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark-gguf)) ve 35B-A3B ([DSpark-BF16](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark), [DSpark-GGUF](https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf)).
- **2026-10-12** · MiniCPM-V 4.7 yayımlandı — performanstan ödün vermeden cihaz üzerinde akıcı çalışan ilk açık kaynak MoE modeli; çok kipli performans–verimlilik Pareto cephesinde yeni bir çıta belirliyor. [Yeniliklere bakın](./docs/minicpm_v4dot7_en.md).
- **2026-06-25** · MiniCPM-V 4.6, [resmî Ollama model kütüphanesine](https://ollama.com/library/minicpm-v4.6) katıldı.
- **2026-05-17** · MiniCPM-V 4.6 için [API erişimi](./docs/api.md) yayımlandı.
- **2026-05-11** · Karışık 4×/16× görsel token sıkıştırması ve mobil dağıtım desteğiyle [MiniCPM-V 4.6](./docs/minicpm_v4dot6_en.md) yayımlandı.

### Topluluk kilometre taşları

- **2025-01-19** · MiniCPM-o, GitHub Trending'de 1., Hugging Face Trending'de 2. sıraya yükseldi.
- **2024-05-23** · MiniCPM-V, hem GitHub Trending'de hem de Hugging Face Trending'de 1. sıraya yükseldi.

## MiniCPM ile geliştirilenler

| Proje | Keşfedebilecekleriniz |
|:---|:---|
| [OpenAvatarChat](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) | Tek bir PC üzerinde etkileşimli dijital insan konuşmaları |
| [Ollama-OCR](https://github.com/imanoop7/Ollama-OCR) | Yerel görüntü-dil modelleriyle görsellerden ve PDF'lerden metin çıkarma |
| [comfyui_LLM_party](https://github.com/heshengtao/comfyui_LLM_party) | Dil ve görüntü modellerini ComfyUI iş akışlarına bağlama |

Topluluk projeleri farklı model nesillerini destekleyebilir. Her projenin model listesini kontrol edin. [Daha fazla topluluk projesi](./docs/project_en.md#awesome-work-using-minicpm-v--o)

<a name="docs--research"></a>

## Proje kaynakları

| Kategori | Bağlantılar |
|:---|:---|
| **Model belgeleri** | [MiniCPM-o 5.5](./docs/minicpm_o5dot5_en.md) · [MiniCPM-V 4.7](./docs/minicpm_v4dot7_en.md) |
| **Dağıtım ve geliştirme** | [Dağıtım ve eğitim](./docs/deployment_en.md) · [Cookbook](https://github.com/OpenSQZ/MiniCPM-V-CookBook) · [Belge sitesi](https://minicpm-o.readthedocs.io/en/latest/index.html) |
| **Makaleler** | [Teknik raporlar ve ilgili makaleler](./docs/project_en.md#technical-reports-and-key-techniques-papers) |
| **Sürümler ve güncellemeler** | [Önceki modeller](./docs/project_en.md#legacy-models) · [Tam sürüm geçmişi](./docs/changelog_en.md) |
| **Topluluk** | [Discord](https://discord.com/invite/7q3ry8Ny8K) · [WeChat](./docs/wechat.md) · [Feishu / Lark](./assets/feishu_qrcode.png) · [MiniCPM Wiki](https://openbmb.cn/docs/) |
| **Lisans ve kullanım** | [Apache-2.0](./LICENSE) · [Model lisansı](./docs/project_en.md#model-license) · [Kullanım bildirimi](./docs/project_en.md#statement) |

[THUNLP](https://nlp.csai.tsinghua.edu.cn/) ve [ModelBest](https://modelbest.cn/) tarafından geliştirilmiştir. Kod ve model ağırlıkları Apache-2.0 lisansı altında yayımlanır.

## Atıf

Modelimizi, kodumuzu veya makalemizi yararlı bulursanız lütfen makalelerimize atıf yapmayı 📝 ve bize yıldız vermeyi ⭐️ düşünün！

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
```
