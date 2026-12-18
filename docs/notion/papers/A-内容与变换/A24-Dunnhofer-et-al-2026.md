# A24｜Dunnhofer et al. 2026｜Primate vision reveals a missing principle for robust dynamic AI｜灵长类视觉揭示鲁棒动态 AI 缺失的计算原理

> Notion 原页：https://www.notion.so/43a51f3253a98153bebbf7d5a4b86fcc

> 🧭 **核心问题**：视觉系统如何将「物体长什么样（外观）」与「物体怎么动（运动）」结合起来，并在外观被破坏时依然保持鲁棒的运动表征？当前视频神经网络（识别、分割、光流、预测世界模型）与灵长类下颞叶皮层（IT）的动态计算究竟差在哪里？
> *Core Question*: How does a visual system combine object appearance with object motion while remaining robust when appearance is disrupted, and what dynamical computation in primate inferior temporal (IT) cortex is still missing from current video ANNs?
>

### 基本信息

- **英文标题**：Primate vision reveals a missing principle for robust dynamic AI
- **中文标题**：灵长类视觉揭示鲁棒动态 AI 缺失的计算原理
- **作者**：Matteo Dunnhofer, Christian Micheloni, Kohitij Kar（York University / University of Udine）
- **年份**：2026（2026 年 8 月发布）
- **会议或期刊**：arXiv preprint
- **发表状态**：Preprint（arXiv v1，45 页）
- **DOI / arXiv**：`arXiv:2608.23790`
- **原文链接**：[https://arxiv.org/abs/2608.23790](https://arxiv.org/abs/2608.23790)
- **代码仓库**：[https://github.com/vital-kolab/dyn-align/](https://github.com/vital-kolab/dyn-align/)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF（45 页全文与附录 Fig. S1–S5）生成；含双语精读 PDF 与英文原文 PDF。
> 📎 *pdf: `A24-dunnhofer-2026-primate-vision-dynamic-ai-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A24-dunnhofer-2026-primate-vision-dynamic-ai.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Abstract, Intro, pp. 2–4)*

自然视觉本质上是动态的：物体在移动、视角在变化，观测者必须在时间流中同时保持稳定的物体身份表征，并提取其运动方向与速度。视频神经网络（video ANNs）通过跨帧时空整合，在常规视频基准上显著优于单帧图像网络。然而，作者指出一个常被混淆的关键区分：**整合时间信息（temporal integration）**并不等于**构建外观鲁棒的动态表征（appearance-robust dynamic representation）**。自然视频中「外观」与「运动」高度共变，模型完全可以靠跨帧累积外观线索来提升基准分数，一旦外观被破坏，运动读出便可能崩溃。论文由此追问：灵长类高级腹侧视觉皮层（猕猴 IT）如何组织动态物体表征？不同计算路线的视频 AI（常规视频识别、目标分割 SAM2、显式光流、预测世界模型 V-JEPA2）谁最接近生物解，又缺失了什么核心原理？

Natural vision is fundamentally dynamic: objects move and viewpoints change, yet observers maintain stable object identity while extracting motion direction and speed. Video ANNs outperform static image models on dynamic benchmarks by integrating information across frames. The authors draw a sharp distinction between *temporal integration* and *building an appearance-robust dynamic representation*. Because appearance and motion covary in natural videos, models can boost benchmark scores merely by accumulating appearance cues over time without encoding motion in a form that survives appearance disruption. The paper asks how primate inferior temporal (IT) cortex organizes dynamic object representations, which AI paradigm—video recognition, segmentation (SAM2), explicit optic flow, or predictive world modeling (V-JEPA2)—best matches the biological solution, and what principle remains missing.

#### 02. 核心方法 / Method *(Results & Methods, pp. 5–15, 24–33)*

研究构建了统一的行为—神经—模型受控评测框架：刺激为 300 ms、60 Hz（18 帧，256×256 灰度，8° 视角）的 POV-Ray 合成 3D 物体运动视频，涵盖 10 个物体类别、8 个运动方向与 40 种速度。除自然外观视频（400 段身份/方向、320 段速度、200 段神经对齐）外，作者引入两类关键对照（各 100 段配对视频）：（1）**无外观视频（appearance-free）**，用原视频光流场驱移随机噪声像素，保留精确运动轨迹但彻底消除物体外观；（2）**非连贯运动视频（incoherent-motion）**，随机打乱 18 帧顺序，保留全部单帧外观但破坏连贯运动。评测涵盖 107 名人类被试（2AFC 任务，$I_1$ 辨别率，随机水平 0.5）、5 只猕猴 IT 微电极阵列记录（跨外观与因子解耦 122 位点，M1/M2；CKA 对齐 404 位点与时间演变 393 位点，M3–M5），以及 14 个图像 ANN 与 15 个预训练视频 ANN。所有模型特征经稀疏随机投影降至 1000 维（10 次重复），开展自然解码、同架构帧重复消融、跨外观零重训迁移、早/晚窗噪声归一化 CKA，以及单神经元时间变化率与外观/运动选择性分析。

The study places human psychophysics, macaque IT electrophysiology, and 29 pretrained ANNs inside a unified benchmark using 300 ms, 60 Hz (18-frame, 256×256 achromatic, 8° visual angle) POV-Ray videos of 10 3D object categories across 8 directions and 40 speeds. Alongside naturalistic clips, two paired 100-video controls isolate motion and appearance: (1) *appearance-free* clips created by advecting random noise pixels with each video's optic flow field; and (2) *incoherent-motion* clips created by shuffling the 18 frames. The authors evaluate 107 human observers (2AFC $I_1$ metric, chance = 0.5), macaque IT recordings from 5 monkeys (122, 404, and 393 sites across analyses), 14 image ANNs, and 15 video ANNs (10 recognition models, optic-flow MatNet/FusionSeg, SAM2, and V-JEPA2l/g). Features are compressed to 1000 dimensions via 10 Sparse Random Projections and analyzed via linear decoding (LDA/PLS), matched frame-repeat ablations, cross-appearance transfer without refitting, noise-normalized linear CKA in early (90–180 ms) and late (300–390 ms) windows, and unit-level temporal change and appearance-vs.-motion selectivity.

#### 03. 关键证据 / Key Evidence *(Results Figs. 1–5, S1–S3, pp. 7–15, 41–43)*

第一，时间整合确实提升了自然条件下的解码表现。人类在身份（$0.94 \pm 0.02$）、方向（$0.91 \pm 0.07$）与速度（$0.82 \pm 0.06$）上均近乎饱和；视频识别 ANN 在三项任务上均显著优于图像 ANN（身份 $0.73$ vs $0.66$，$p=0.04$；方向 $0.65$ vs $0.58$，$p=0.001$；速度 $0.67$ vs $0.63$，$p=0.02$），且同架构帧重复消融证实移除时间变化会显著拉低全 15 个视频模型的解码（$\Delta = 0.09, 0.15, 0.08$，均 $p<0.001$）。第二，**跨外观迁移暴露了常规视频模型的脆弱性**：面对无外观视频，人类（$0.90 \pm 0.06$ vs $0.92 \pm 0.04$）与猕猴 IT（$0.58 \pm 0.02$ SE vs $0.61 \pm 0.02$ SE，$p=0.27$）均保持稳健；而图像 ANN 跌至随机（$0.71 \to 0.47$），视频识别 ANN 骤降（$0.78 \to 0.53$），SAM2 从 $0.88$ 崩溃至 $0.28$；唯有显式光流（$0.91 \to 0.79$）与预测世界模型 V-JEPA2（$0.92 \to 0.85$）逼近人类。第三，神经对齐（404 位点 CKA）进一步区分了二者：早窗 IT（90–180 ms）无时空增益（$0.34$ vs $0.35$，$p=0.77$）；晚窗 IT（300–390 ms）时空整合显著优于纯空间版（$0.30$ vs $0.28$，$p=0.007$），但光流模型对齐反而偏弱（$0.28$ vs $0.30$），而 **V-JEPA2 取得最高晚窗 IT 对齐（**$0.36$ **vs** $0.30$**）**并在无外观 IT 响应对齐上居首（Fig. S3D）。

First, temporal integration improves naturalistic decoding. Humans achieve near-ceiling $I_1$ on identity ($0.94 \pm 0.02$), direction ($0.91 \pm 0.07$), and speed ($0.82 \pm 0.06$). Video recognition ANNs outperform image ANNs on all three tasks, and matched frame-repeat ablations confirm direct temporal gains across all 15 video models ($\Delta = 0.09, 0.15, 0.08$; all $p < 0.001$). Second, *cross-appearance transfer* exposes a sharp failure in conventional models: humans ($0.90 \pm 0.06$) and macaque IT ($0.58$ vs. $0.61$ SE, $p=0.27$) remain robust, whereas image ANNs fall to chance ($0.47$), video recognition ANNs drop steeply ($0.53$), and SAM2 collapses ($0.28$). Only optic-flow models ($0.79$) and predictive world models V-JEPA2 ($0.85$) approach human robustness. Third, late-IT CKA (404 sites, 300–390 ms) separates optic flow from predictive learning: optic-flow models align poorly ($0.28$ spatiotemporal vs. $0.30$ spatial), whereas *V-JEPA2 achieves the highest late-IT correspondence (*$0.36$ *vs.* $0.30$*)* and leads on appearance-free IT alignment (Fig. S3D).

#### 04. 进一步发现 / Further Findings *(Results Figs. 6–8, S4, pp. 16–20, 43–44)*

尽管 V-JEPA2 在行为泛化与群体 CKA 上表现最佳，但单单元动力学分析揭示了所有现有模型都未能复现的**灵长类皮层核心计算原理**。其一，**时间演化重组（Fig. 6–7）**：以 $\mathrm{corr}(t, t+30\text{ ms}) - \mathrm{corr}(t, t+60\text{ ms})$ 衡量单单元变化率，393 个 IT 神经元在早期（~120 ms）剧烈重组（中位数 $0.27 \pm 0.006$ SE），到晚期（~330 ms）趋于稳定（中位数 $0.11 \pm 0.007$ SE，$\Delta=0.16$，$p<0.001$）；而视频 ANN 单元过早稳定，早期变化率仅 $0.06 \pm 0.01$ SE（$p<0.001$ vs IT），晚期为 $0.04$。其二，**从外观主导到外观不变运动编码的渐进重加权（Fig. 8, S4）**：定义外观选择性（连贯 vs 非连贯）与运动选择性（连贯 vs 无外观）的 Spearman 相关差值 $\Delta$。早期（~120 ms）IT（$\Delta = 0.85 \pm 0.06$ MAD）与空间视频 ANN（$0.86 \pm 0.06$ SD，$p=0.15$）高度一致，均由外观主导；但晚期（~300 ms）IT 显著涌现外观不变运动调谐（$p=0.02$，$t(81)=2.39$），$\Delta$ 骤降至 $0.34 \pm 0.05$ **MAD**，而视频 ANN 仍停留在外观主导区（$\Delta = 0.70 \pm 0.16$ **SD**）。

Even though V-JEPA2 leads in robustness and population CKA, unit-level dynamics reveal a *missing cortical computation* that no tested model reproduces. First, *temporal reorganization (Figs. 6–7)*: measuring evolution via $\mathrm{corr}(t, t+30\text{ ms}) - \mathrm{corr}(t, t+60\text{ ms})$, 393 IT neurons show high early change (~120 ms, median $0.27 \pm 0.006$ SE) before settling into a stable late regime (~330 ms, median $0.11 \pm 0.007$ SE; $\Delta=0.16, p<0.001$), whereas video ANN units stabilize prematurely (early median $0.06 \pm 0.01$ SE, $p<0.001$ vs. IT; late $0.04$). Second, *progressive appearance-to-motion reweighting (Figs. 8, S4)*: early IT (~120 ms, $\Delta = 0.85 \pm 0.06$ MAD) matches spatial video ANNs ($0.86 \pm 0.06$ SD, $p=0.15$), but by ~300 ms IT develops significant appearance-invariant motion coding ($p=0.02, t(81)=2.39$), dropping $\Delta$ to $0.34 \pm 0.05$ *MAD*, whereas video ANNs remain strongly appearance-dominated ($\Delta = 0.70 \pm 0.16$ *SD*).

#### 05. 假设与局限 / Assumptions and Limitations *(Discussion & Methods, pp. 22–23, 25–33)*

第一，V-JEPA2 与其他视频模型在参数规模、预训练数据量和架构上均不同，现有对比不能因果证明「仅预测目标」驱动了更强的生物对齐。第二，刺激限于 300 ms、单刚体平移、灰度、静止背景与被动注视（±2°），未涉及形变、遮挡、多物体交互或主动眼动。第三，电生理记录仅覆盖腹侧 IT，未同步记录背侧通路（MT、顶叶），无法区分 IT 晚期运动信号是本地循环计算还是背—腹侧投射；且模型仅在基于静态 HVM640 图像选出的单一「类 IT 层」上经 1000 维 SRP 评测，未考察跨层深度演化。

First, V-JEPA2 differs from other models in scale, training data, and architecture, so predictive learning is not causally isolated. Second, stimuli are restricted to 300 ms achromatic clips of single rigidly translating objects on static backgrounds under passive fixation (±2°), omitting deformation, occlusion, multi-object interactions, and active gaze. Third, recordings sample only ventral IT without dorsal areas (MT, parietal cortex), leaving local recurrence versus dorsal-to-ventral feedback unresolved; ANNs are evaluated at a single static-HVM640-selected 'IT-like' layer after 1000-D SRP rather than across depth.

#### 06. 延伸解读 / Research Commentary *(Synthesis & Research Connection)*

这篇论文为「关系何时成为表征」提供了锋利的实证判据：自然视频中的运动线性可读出，可能只是外观共变的副产品；唯有把外观置换成随机噪声后，同一线性解码器仍能零重训迁移，运动关系才真正成为**跨载体可复用的表征**。显式光流（MatNet/FusionSeg）虽通过行为迁移却与晚窗 IT 几何失配，预测世界模型（V-JEPA2）在潜空间预测中同时逼近了行为鲁棒性与 IT 几何，但仍缺失 IT 在同一群体上随时间（120 ms → 300 ms）从外观主导渐进转向外观不变运动编码的循环动力学重组。

This paper sharpens the empirical criterion for 'When Does a Relation Become a Representation?': naturalistic decodability can ride on appearance confounds, whereas zero-refit transfer to advected-noise clips tests whether motion is truly a *carrier-invariant reusable representation*. Explicit optic-flow models pass transfer without matching late IT geometry, while latent predictive world models (V-JEPA2) align best with both—yet still lack IT's progressive temporal reorganization (120 ms → 300 ms) from appearance-dominated to appearance-robust motion coding.

</details>

---

### 一句话结论

本文在同一动态物体范式下对比人类行为、猕猴 IT 神经元与 29 个图像/视频网络，发现常规视频识别模型虽受益于时间整合却难以跨外观泛化运动；预测世界模型（V-JEPA2）在跨外观迁移与晚窗 IT 对齐上最佳，但仍未复现 IT 从早期外观主导渐进转向晚期外观不变运动编码的动态重组。

### 这篇论文在回答什么问题

静态图像识别网络曾成功解释灵长类腹侧视觉通路（尤其是 IT 皮层）的核心物体识别表征，但自然视觉本质上是动态的。近年来的视频神经网络通过 3D 卷积、时空注意力或状态空间模型整合多帧输入，在动作识别和视频分割基准上取得了高分。然而，作者敏锐地指出：**在自然视频上把运动解码出来，并不代表模型学到了独立于外观的运动表征**（pp. 3–4, 9）。因为自然视频中物体外貌与运动高度共变，模型完全可以靠跨帧累积外观特征来「抄近路」。

由此，论文提出三个层层递进的问题：

1. **行为鲁棒性**：当保留物体运动轨迹、彻底移除可识别外观时，人类与不同计算范式的视频 AI（视频识别、目标分割、显式光流、预测世界模型）谁能保持运动感知？
2. **群体神经对齐**：猕猴高级腹侧皮层 IT 本身是否包含跨外观的运动表征？哪类视频 AI 的表征几何最贴近早期与晚期 IT 活动？
3. **单单元动力学原理**：即使最好的预测世界模型（V-JEPA2）与 IT 仍有差距，这个差距的本质是「信息量不够」还是「随时间演化的表征重组机制缺失」？
### 核心想法与数学方法

#### 1. 受控双解耦刺激设计（pp. 10, 19, 25）

以 POV-Ray 渲染 300 ms、60 Hz（18 帧，256×256 灰度，8° 视角）的 3D 单物体平移视频（10 类物体、8 方向、40 速度）为基准，构造两类配对干预（各 100 段）：

- **无外观视频（Appearance-free）**：从自然视频估计像素级光流场 $v(p, t)$，将其作用于随机像素噪声场并经最近邻重采样回到像素格点（沿用 Ilic et al., ECCV 2022），从而保留完整运动场而彻底抹除物体外观。
- **非连贯运动视频（Incoherent-motion）**：将自然视频的 18 帧随机置换时间顺序，完整保留所有单帧外观统计与背景，但破坏平滑轨迹。
#### 2. 跨外观零重训解码迁移与 $I_1$ 辨别指标（pp. 26, 28, 30–31）

对人类 2AFC 任务及神经/模型 LDA（10 折交叉验证，每帧/每 30 ms 时间窗独立拟合）统一采用视频级 $I_1$ 指标（随机水平 0.5）：对每个视频，将正确类概率与每个干扰类概率做二元归一化比值并对所有干扰类求平均。速度任务采用 PLS 回归并转为成对排序准确率（随机水平 0.5）。
核心鲁棒性检验是**跨条件解码迁移**：仅在自然视频训练 LDA 方向解码器，不经任何重训，直接测试配对的无外观视频（且同一视频的自然版与无外观版严格分入同一交叉验证折，杜绝数据泄漏）。

#### 3. 早/晚窗噪声归一化线性 CKA（pp. 14, 31–32）

将每模型的类 IT 层（基于静态 HVM640 图像 %EV 选出）特征经 10 次稀疏随机投影（SRP）降至 1000 维，并与 404 个 IT 神经元的响应做中心化线性 CKA：

- **早窗对齐**：IT $90\text{–}180\text{ ms}$ vs 模型前 5 帧均值；
- **晚窗对齐**：IT $300\text{–}390\text{ ms}$ vs 模型后 5 帧均值。
对神经端通过 100 次随机分半 + Spearman–Brown 校正估计信度 $\rho_{\text{IT}}$，以 $\mathrm{CKA}_{\text{raw}} / \sqrt{\rho_{\text{IT}}}$ 归一化。同时构造每个视频模型的**纯空间对照版**（重复当前帧填满时间缓冲，或对同一帧算零光流，或逐帧独立初始化 SAM2），在严格控制架构与参数的前提下剥离时间整合的净贡献。
#### 4. 单单元时间变化率与外观/运动因子解耦（pp. 16–20, 28–29, 32）

- **时间变化率（Temporal Change）**：对每个神经元（393 个，信度 $>0.4$）在时刻 $t$ 计算其跨刺激响应向量与 $t+30\text{ ms}$ 及 $t+60\text{ ms}$ 的噪声校正 Pearson 相关，定义变化速率为二者的差值：
$$
\Delta_{\text{temp}}(t) = r_{\text{corr}}(t, t+30\text{ ms}) - r_{\text{corr}}(t, t+60\text{ ms})
$$

该值越大表示响应剖面演化越剧烈，越小表示进入稳定态（对 ANN 采用帧偏移 $t+2$ 与 $t+4$，对应约 30 ms 与 60 ms，不做噪声校正）。

- **外观 vs 运动选择性**：对每个神经元/单元计算跨 100 段刺激的噪声校正 Spearman 相关：
  - 外观敏感度 $S_{\text{app}} = \rho_{\text{corr}}(\text{连贯自然}, \text{非连贯自然})$；
  - 运动敏感度 $S_{\text{mot}} = \rho_{\text{corr}}(\text{连贯自然}, \text{无外观})$；
  - 外观—运动偏向差值 $\Delta_{\text{am}} = S_{\text{app}} - S_{\text{mot}}$。
### 实验设计与关键结果

#### 1. 自然视频解码与同架构时间消融（pp. 7–8, Fig. 1–2, S1）

- **人类基线（**$N=107$**）**：物体身份 $0.94 \pm 0.02$ SD，运动方向 $0.91 \pm 0.07$ SD，速度 $0.82 \pm 0.06$ SD。
- **视频识别 ANN（**$N=10$**）vs 图像 ANN（**$N=14$**）**：视频模型三项均显著更高——身份 $0.73 \pm 0.07$（最高 0.88）vs $0.66 \pm 0.07$（最高 0.75），$p=0.04, t(22)=-2.16$；方向 $0.65 \pm 0.06$（最高 0.81）vs $0.58 \pm 0.02$（最高 0.62），$p=0.001, t(22)=-3.66$；速度 $0.67 \pm 0.04$（最高 0.76）vs $0.63 \pm 0.02$（最高 0.66），$p=0.02, t(22)=-2.49$。
- **帧重复消融**：在 10 个视频识别模型内移除时间变化，准确率均显著下降（身份 $\Delta=0.11, p<0.001$；方向 $\Delta=0.10, p=0.002$；速度 $\Delta=0.06, p=0.003$）；扩展到全部 15 个视频模型（Fig. S1, p. 41），身份 $0.72 \text{ vs } 0.63$（$\Delta=0.09$）、方向 $0.71 \text{ vs } 0.56$（$\Delta=0.15$）、速度 $0.70 \text{ vs } 0.62$（$\Delta=0.08$），均 $p<0.001$。
#### 2. 跨外观运动泛化：常规模型崩溃，预测世界模型与光流胜出（pp. 10–13, Fig. 3–4, S2）

| 系统 / 模型类别 | 自然视频方向 $I_1$ | 无外观视频方向 $I_1$（零重训迁移） | 核心表现 |
|---|---|---|---|
| 人类被试（$N=107$） | $0.92 \pm 0.04$ | $0.90 \pm 0.06$ | 几乎无衰减 |
| 猕猴 IT（122 位点，M1/M2） | $0.61 \pm 0.02$ SE | $0.58 \pm 0.02$ SE | 显著高于随机（$p<0.001$），无显著衰减（$p=0.27$） |
| 图像 ANN（$N=14$） | $0.71 \pm 0.05$ | $0.47 \pm 0.02$ | 跌至随机水平 |
| 视频识别 ANN（$N=10$） | $0.78 \pm 0.09$ | $0.53 \pm 0.05$ | 大幅崩溃 |
| 外观分割 SAM2 | $0.88 \pm 0.03$ | $0.28 \pm 0.03$ | 彻底失效（低于随机） |
| 显式光流（MatNet, FusionSeg） | $0.91 \pm 0.01$ | $0.79 \pm 0.01$ | 强迁移（依赖光流分支，Fig. S3B） |
| 预测世界模型（V-JEPA2l/g） | $0.92 \pm 0.02$ | $0.85 \pm 0.04$ | 最接近人类跨外观鲁棒性 |

#### 3. 群体神经对齐（CKA）：预测世界模型击败显式光流（p. 14, Fig. 5, S3C–D）

在 404 个 IT 神经元（3 只猕猴 M3–M5，200 段视频）上：

- **早窗 IT（90–180 ms）**：空间版（$0.35 \pm 0.06$）与时空版（$0.34 \pm 0.06$）无显著差异（$p=0.77, t(14)=0.30$）。
- **晚窗 IT（300–390 ms）**：时空版（$0.30 \pm 0.05$）显著高于空间版（$0.28 \pm 0.04$，$p=0.007, t(14)=-3.14$），但绝对值仍低于早窗。
- **分模型对比晚窗 IT**：显式光流模型尽管跨外观解码很强，对晚窗 IT 的对齐却较差（时空 $0.28 \pm 0.02$ vs 空间 $0.30 \pm 0.01$），在无外观神经对齐上更弱（Fig. S3D）；视频识别模型仅微弱提升（$0.27 \to 0.29$）；**V-JEPA2 达到最高晚窗 IT 对齐（时空** $0.36 \pm 0.0$ **vs 空间** $0.30 \pm 0.02$**）**，且在无外观 IT 对齐上领先。
#### 4. 缺失的原理：IT 的渐进时间重组与外观→运动重加权（pp. 16–20, Fig. 6–8, S4）

- **时间变化率**：393 个 IT 神经元从早期（~120 ms，中位数 $0.27 \pm 0.006$ SE）大幅下降至晚期（~330 ms，中位数 $0.11 \pm 0.007$ SE，$\Delta=0.16, p<0.001, t(392)=16.83$），表明早期剧烈重塑后进入稳定的动态读出态。而视频 ANN 单元早期变化率仅 $0.06 \pm 0.01$ SE（$p<0.001$ vs IT），晚期 $0.04 \pm 0.01$（对比空间版 $0.02$，$p<0.001$），过早固化。
- **外观—运动选择性差值** $\Delta_{\text{am}}$：
  - **早期（~120 ms / 第 2 帧）**：IT（中位数 $0.85 \pm 0.06$ MAD）与空间视频 ANN（$0.86 \pm 0.06$ SD，$p=0.15$）及图像 ANN（$0.84$，Fig. S4B）几乎一致，均高度外观主导。
  - **晚期（~300 ms / 倒数第 2 帧）**：IT 显著涌现跨外观运动相关性（$p=0.02, t(81)=2.39$），差值 $\Delta_{\text{am}}$ 骤降至 $0.34 \pm 0.05$ **MAD**；而视频 ANN 虽较其空间版略降（$p<0.001, t(14)=-4.89$），仍高悬于 $0.70 \pm 0.16$ **SD**（图像 ANN 为 $0.86$），远未完成向外观不变运动编码的转化。
### 假设与局限性

1. **预训练目标与规模/数据混杂（pp. 22–23）**：V-JEPA2 与其他 13 个视频模型在参数量、架构和数据规模（如 YT-Temporal-1B、HowTo100M）上并不对齐，因此本文只能「指向」预测学习是希望路线，尚未严格因果证明「预测目标本身」充分或必要。
2. **刺激复杂度有限（p. 23, 25）**：300 ms、单一刚体平移、静止背景、灰度、被动注视（±2° 窗口），尚未测试非刚体形变、遮挡、多物体因果碰撞及主动追踪眼动。
3. **背侧通路与跨区交互缺席（p. 23）**：仅记录腹侧 IT，未同步记录 MT 或顶叶皮层，无法区分 IT 在 120→300 ms 间的运动涌现究竟来自腹侧局部循环连接还是背—腹侧反馈投射。
4. **单层静态选层与空间采样限制（p. 30）**：每个视频 ANN 仅按静态图像集 HVM640 的 %EV 选取单一「类 IT 层」，未检验外观→运动转化是否发生在网络不同深度层而非单层的不同帧间；且 1000 维 SRP 可能稀释部分稀疏运动子空间。
### 和我的研究有什么关系

- **直接回应「When Does a Relation Become a Representation?」的操作性判据**：本文的跨外观零重训迁移实验（Fig. 3–4）正是检验「关系是否脱离载体成为表征」的经典范式。视频识别模型在自然视频上运动解码达 0.78，看似学到了运动关系，但一换掉外观载体（随机噪声驱移）就跌到 0.53——说明那只是与特定外观绑定的统计副产品；而 IT（$0.61 \to 0.58$）与 V-JEPA2（$0.92 \to 0.85$）通过了跨载体复用检验，证明其内部形成了可迁移的关系表征。
- **与 A01（Cadieu & Olshausen 2012）及讨论 01 第 13 节（纯视觉像素预测与运动复用）的深层对照**：A01 通过复数稀疏编码显式分离振幅（外观）与相位导数（运动），并展示将同一位移码施加到不同纹理上的跨外观复用；而 A24 展示了大规模无监督潜空间预测（V-JEPA2）在没有显式光流或复数配对硬编码的前提下，也能自发学出跨外观复用的运动表征，且比显式光流模型更贴合灵长类 IT 几何。这为我们在纯视觉预测框架（联系 A18、C11–C13）中主张「预测压力驱动关系几何涌现，而非依赖硬编码位移算子」提供了强有力的神经科学背书。
- **与 B01/B02（慢特征/预测学习与皮层动力学）及 G01/G06/G10（表征几何与因果态）的衔接**：A24 发现 IT 并非把外观和运动切进两条互不往来的静态通道，而是在**同一神经群体上随时间（120 ms → 300 ms）发生循环重加权**——早期读出静态外观，晚期稳定并融入外观不变的运动状态。这提示我们在设计表征度量和模型架构时，不仅要看静态潜空间的线性可分性，还要关注**时间演化算子（recurrence / state transition）**如何把瞬时观测渐进压缩为跨外观不变的动态因果态（联系 G01）。
### 延伸思考

- **原论文结论**：时间整合不足以产生外观鲁棒的运动表征；显式光流能解行为迁移但神经对齐弱，预测世界模型（V-JEPA2）同时在跨外观泛化与晚窗 IT CKA 上最优，但所有当前视频 ANN 均缺乏 IT 从早期外观主导（$\Delta=0.85$）渐进演化到晚期外观不变运动编码（$\Delta=0.34$）的时间重组机制。
- **我们的推测（非原论文直接证明）**：
  1. *为什么 V-JEPA2 仍缺少 120→300 ms 的时间重加权？* V-JEPA2 本质上是滑动窗口（FIFO buffer）的时空 Transformer，每一帧特征都由固定窗口的前馈注意力一次性算出，缺乏跨时间步迭代精炼同一对象槽位的循环动力学（recurrence）。如果在潜空间预测模型中加入显式循环状态更新或测试时迭代推断（如能量最小化/预测编码），可能会复现 Fig. 6–8 的单单元渐进重组。
  2. *受控消融实验设计*：在完全相同的架构与数据量下，对比「动作分类损失」「像素级预测损失（如 VideoMAE）」「潜空间预测损失（JEPA）」与「显式光流融合」，用本文的 $\Delta_{\text{am}}$ 与跨外观迁移率作为双指标，即可严格剥离预测目标本身对关系表征涌现的因果贡献。
### 阅读指引

- **速读路线（15 分钟）**：Abstract (p. 2) → Fig. 3 & Fig. 4 (pp. 11–13，看跨外观迁移的戏剧性分化) → Fig. 5 (pp. 14–15，看光流 vs V-JEPA2 的 IT CKA 分离) → Fig. 8 (pp. 19–20，看全篇最核心的 120 ms → 300 ms 外观/运动重加权差距)。
- **方法精读**：重点看 Methods 中无外观视频生成（p. 25）、$I_1$ 指标与跨条件零重训折划分（pp. 26, 28, 31）、单神经元时间变化率（p. 28）与外观/运动 Spearman 相关噪声校正（p. 29），以及 Supp. Fig. S3（pp. 42–43）中光流双分支拆解与无外观 CKA。
### 中英术语表

| 英文术语 | 中文译名 | 本文含义 |
|---|---|---|
| Inferior Temporal (IT) cortex | 下颞叶皮层 | 灵长类腹侧视觉通路高级脑区，既编码物体身份也整合晚期运动信息 |
| Appearance-free stimulus | 无外观刺激 | 用原视频光流驱移随机像素噪声生成、保留运动而抹除物体外观的视频 |
| Incoherent-motion stimulus | 非连贯运动刺激 | 随机打乱原视频 18 帧顺序、保留单帧外观而破坏平滑轨迹的视频 |
| Cross-condition decoder transfer | 跨条件解码迁移 | 仅在自然视频特征上训练线性解码器，零重训直接测试无外观视频 |
| Noise-normalized linear CKA | 噪声归一化线性 CKA | 除以神经分半信度平方根后的中心化核对齐，衡量群体表征几何相似度 |
| Temporal change metric | 时间变化率指标 | $\mathrm{corr}(t, t+30\text{ ms}) - \mathrm{corr}(t, t+60\text{ ms})$，刻画单单元响应剖面演化速率 |
| Predictive world model | 预测世界模型 | 通过预测视频掩码或未来潜状态自监督学习的视频模型（本文以 V-JEPA2 为代表） |
| Sparse Random Projection (SRP) | 稀疏随机投影 | 将不同维度模型特征统一降至 1000 维以公平比较解码与 CKA 的降维方法 |
