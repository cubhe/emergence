# G26｜Mircea et al. 2026｜Shared Gradient Discovery and Superposition: Learning Dynamics of Generalization in LLMs｜共享梯度发现与叠加：大语言模型泛化的学习动力学

> Notion 原页：https://www.notion.so/43a51f3253a981c6a1cffa87e415058f

> 🧭 **核心问题：**大语言模型在预训练中为何会突然从“死记硬背的独立解”相变为“可泛化的共享电路”？样本间的梯度对齐突变（Shared Gradient Discovery）及其线性叠加组合（Shared Gradient Superposition）能否统一解释泛化与电路的分阶段涌现？
> *Core Question: Why do LLMs abruptly transition from independent non-generalizing solutions to generalizing shared circuits during training? Can the sudden emergence of cross-example gradient alignment (Shared Gradient Discovery) and its linear composition (Shared Gradient Superposition) explain both generalization and staged circuit emergence?*

### 基本信息

- **英文标题**：Shared Gradient Discovery and Superposition: Learning Dynamics of Generalization in LLMs
- **中文标题**：共享梯度发现与叠加：大语言模型泛化的学习动力学
- **作者**：Andrei Mircea, Ildus Sadrtdinov, Irina Rish, Ekaterina Lobacheva（Mila – Quebec AI Institute, University of Montreal, Constructor University）
- **年份**：2026
- **会议或期刊**：ICLR 2026 Workshop on Scientific Methods for Understanding Deep Learning (Sci4DL)
- **发表状态**：Workshop 接收论文（ICLR 2026 Sci4DL）
- **DOI / arXiv**：`OpenReview: c1pEF21dsY`（暂无公开 arXiv 编号）
- **原文链接**：[OpenReview Forum](https://openreview.net/forum?id=c1pEF21dsY) ｜ [OpenReview PDF（待手动补抓，自动抓取返回 403）](https://openreview.net/pdf?id=c1pEF21dsY)
- **代码 / 项目主页**：[官方项目主页](https://mirandrom.github.io/sgdisco/) ｜ [GitHub 代码仓库](https://github.com/mirandrom/sgdisco)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始资料生成。**重要说明**：当前解读基于作者官方主页与 ICLR 2026 Sci4DL Workshop 官方 Poster，未获取 OpenReview 完整正文 PDF（`https://openreview.net/pdf?id=c1pEF21dsY` 返回 HTTP 403 Forbidden），保留官方 PDF 链接待补；已附双语精读 PDF，本页不附原版 PDF。
> 📎 *pdf: `G26-mircea-2026-shared-gradient-discovery-bilingual.pdf`* （Notion 附件，未随仓库导出）

> **原版 PDF 缺失说明**：OpenReview PDF 链接 [https://openreview.net/pdf?id=c1pEF21dsY](https://openreview.net/pdf?id=c1pEF21dsY) 在批量抓取时返回 `HTTP 403 Forbidden`，因此暂未上传原版 PDF，待人工下载后补录。本页全部内容严格依据作者官方主页与 ICLR 2026 Sci4DL Workshop 官方高清 Poster 整理，未编造任何未见页码、表号或正文数值。

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question (Homepage & Poster Top Banner)

**中文：**
【资料来源说明】由于 OpenReview 正文 PDF 返回 HTTP 403 无法自动获取，本精读严格基于作者官方项目主页（`mirandrom.github.io/sgdisco/`）与 ICLR 2026 Sci4DL Workshop 官方高清 Poster 整理，未编造任何正文未见的页码、表号或精确数值。

本文聚焦大语言模型（LLMs）泛化的学习动力学：为什么神经网络在训练早期往往停留在高测试损失、彼此独立的“非泛化解”中，随后却会在某个节点突然涌现出可泛化的内部电路（如间接宾语识别 IOI、字符串拷贝 String Copy、联想召回 AssocRecall）？作者提出核心假说：泛化与电路涌现的底层训练动力学机制是**共享梯度发现（Shared Gradient Discovery, SGDisco）**与**共享梯度叠加（Shared Gradient Superposition）**——当不同训练/测试样本的梯度在参数空间中突然对齐并保持对齐时，单步更新就能同时降低多样本损失并习得可组合的共享解。

**English:**
[Source Note] Because the OpenReview PDF returns HTTP 403 and could not be automatically fetched, this guide is strictly grounded in the authors' official project homepage (`mirandrom.github.io/sgdisco/`) and the official ICLR 2026 Sci4DL Workshop Poster, without fabricating any unseen page numbers, table numbers, or exact statistics.

This work investigates the learning dynamics of generalization in LLMs: why do models initially dwell in independent, non-generalizing solutions with high test loss, and then abruptly develop generalizing internal circuits (such as Indirect Object Identification [IOI], String Copy, and Associative Recall)? The authors propose **Shared Gradient Discovery (SGDisco)** and **Shared Gradient Superposition**: when gradients across examples suddenly align and remain aligned during training, updates simultaneously improve train/test loss and learn composable shared solutions.

#### 02. 核心方法 / Method (Poster Part 1 & Part 2 Conceptual Diagrams)

**中文：**
基于官方 Poster 展示的分析框架，作者从两条相互关联的视角刻画训练动力学：

1. **共享梯度发现（SGDisco）**：在训练步上同步追踪任务测试损失 $\mathbb{E}[\ell_i]$（或准确率）与样本对之间的梯度余弦对齐度 $\mathbb{E}[\cos(g_i, g_{j \neq i})]$（在合成任务中还同时追踪 `token-token` 与 `token-batch` 两种对齐及梯度范数）。Poster 用双路径因果链将“共享梯度”直接连向泛化：（a）外在/经验泛化路径：共享梯度 $\to$ 共享的训练/测试损失下降 $\to$ 更低的共享最终损失；（b）内在/结构泛化路径：共享梯度 $\to$ 共享解学习 $\to$ 习得共享机制。
2. **共享梯度叠加（Shared Gradient Superposition）**：将单个样本的梯度建模为若干“共享梯度特征（shared gradient features）”的线性叠加，这些特征可在不同样本子集和参数子空间上组合。为了检验电路的分阶段涌现，作者在 IOI 任务（如 `x = [Frodo] and [Samwise] went to Mordor. [Samwise] cooked potatoes for...`）上不只计算真实标签 `[Frodo]` 的损失与梯度，而是分别以三种嵌套的“候选正确标签”计算损失与梯度对齐，以此探测三个递增的共享解：
  - **共享解 A（**`[Predict Any Name]`**）**：对应共享梯度特征 $F_A$；
  - **共享解 B（**`[Copy Prev. Names]`**）**：在 $F_A$ 基础上叠加 $F_B$，形成 $F_A + F_B$；
  - **共享解 C（**`[Correct IOI Pred]`**）**：继续叠加 $F_C$，形成 $F_A + F_B + F_C$。
通过同时观测“同解内部对齐（Within Solutions）”与“跨解之间对齐（Between Solutions）”，即可还原复杂电路如何从更简单的共享解逐步生长出来。
**English:**
From the official Poster, the analytical framework characterizes training dynamics along two linked axes:

1. **Shared Gradient Discovery (SGDisco)**: Across training steps, the authors jointly track test loss $\mathbb{E}[\ell_i]$ (and accuracy) alongside pairwise example gradient cosine alignment $\mathbb{E}[\cos(g_i, g_{j \neq i})]$ (plus `token-token` / `token-batch` alignment and gradient norms in synthetic tasks). A dual causal diagram links shared gradients to generalization: (a) empirical/extrinsic generalization via shared train/test loss improvements leading to shared final loss, and (b) structural/intrinsic generalization via shared solution learning leading to shared mechanisms.
2. **Shared Gradient Superposition**: Example gradients are modeled as linear combinations of shared gradient features in superposition, composable across example subsets and parameter subspaces. To dissect how IOI emerges (e.g., `x = [Frodo] and [Samwise] went to Mordor. [Samwise] cooked potatoes for...`), the authors evaluate NLL and gradient alignment using three nested candidate gold-label tokens corresponding to three shared solutions:
  - **Shared Solution A (**`[Predict Any Name]`**)**: feature $F_A$;
  - **Shared Solution B (**`[Copy Prev. Names]`**)**: features $F_A + F_B$;
  - **Shared Solution C (**`[Correct IOI Pred]`**)**: features $F_A + F_B + F_C$.
Tracking both within-solution and between-solution gradient alignment reveals how complex circuits build incrementally on simpler shared solutions.
#### 03. 关键证据 / Key Evidence (Poster Top-Right & Bottom-Left Panels)

**中文：**
官方 Poster 展示了三类任务上的实证曲线：

1. **OLMo 预训练中的 IOI 电路涌现（6 个模型尺度：**`14M, 37M, 78M, 144M, 285M, 472M`**）**：所有尺度在约 $10^2$ 步之前梯度对齐均接近 $0$，测试损失 $\mathbb{E}[\ell_i]$ 停留在高平台（约 11–12）；随后在 $10^{2.5}\text{--}10^3$ 步之间，样本间梯度余弦对齐 $\mathbb{E}[\cos(g_i, g_{j \neq i})]$ 突然跃升并持续保持在正值区间（14M 约 0.4–0.5，较大模型 144M–472M 约 0.2–0.3），与此同时测试损失开始陡降并随模型规模增大降得更低。
2. **合成任务 String Copy 与 AssocRecall**：在 String Copy（0–2000 步，转变点约 700 步）和 AssocRecall（0–2500 步，转变区间约 1300–1700 步）中，测试损失骤降与准确率从接近 0 跃升至 1.0 的临界窗口，精确伴随 `token-token` 和 `token-batch` 梯度对齐的突然抬升，且梯度范数恰在相变起点出现尖锐峰值。
3. **144M OLMo 的 IOI 三阶段解涌现（Poster 左下）**：测试损失与梯度对齐曲线清晰分离出 A、B、C 三个阶段——模型先学 `[Predict Any Name]`（阶段 A，三类 token 的梯度对齐同步上升，因为共享 $F_A$）；当仅预测任意人名不再降低损失时进入阶段 B 学习 `[Copy Prev. Names]`（叠加 $F_B$）；当拷贝不再降低损失时进入阶段 C 学习真正的 `[Correct IOI Pred]`（叠加 $F_C$）。
**English:**
The official Poster presents empirical curves across three settings:

1. **IOI Circuit Emergence in OLMo Pretraining (6 scales:** `14M, 37M, 78M, 144M, 285M, 472M`**)**: Before $\sim 10^2$ steps, pairwise gradient cosine alignment sits near $0$ and test loss $\mathbb{E}[\ell_i]$ remains flat (~11–12). Around $10^{2.5}\text{--}10^3$ steps, $\mathbb{E}[\cos(g_i, g_{j \neq i})]$ surges abruptly and remains elevated through $10^5+$ steps (~0.4–0.5 for 14M; ~0.2–0.3 for 144M–472M), coinciding with the onset of steep test-loss decline that deepens with scale.
2. **Synthetic String Copy and AssocRecall**: In String Copy (0–2000 steps; transition near step ~700) and AssocRecall (0–2500 steps; transition window ~1300–1700), the sharp drop in test loss and jump in accuracy to 1.0 align precisely with a surge in `token-token` and `token-batch` gradient alignment and a sharp peak in gradient norms.
3. **Three-Stage IOI Emergence in 144M OLMo (Poster Bottom-Left)**: NLL and gradient alignment curves separate stages A, B, and C: the model first learns `[Predict Any Name]` (Stage A, raising alignment across all three targets via shared $F_A$), then `[Copy Prev. Names]` once Stage A saturates (adding $F_B$), and finally `[Correct IOI Pred]` once copying saturates (adding $F_C$).
#### 04. 进一步发现 / Further Findings (Poster Bottom-Right 3×2 Grid)

**中文：**
Poster 右下角的 3×2 详细网格对比了全部 6 个 OLMo 尺度（14M–472M）在 IOI 上的“解内对齐（Within Solutions）”与“解间对齐（Between Solutions）”，揭示了极具启发性的尺度分化动力学：

1. **解内对齐的保持与衰减**：在 `[Any Name] vs [Any Name]` 与 `[Copy Prev.] vs [Copy Prev.]` 中，所有模型都在约 $10^3$ 步出现峰值，随后较大模型（78M–472M）的对齐度回落，而在 `[IOI Pred.] vs [IOI Pred.]` 上则持久保持高位。
2. **解间对齐的先正后负反转**：观察 `[Copy Prev.] vs [IOI Pred.]` 以及 `[IOI Pred.] vs [Any Name]` 的跨解梯度余弦对齐，所有尺度在约 $10^3$ 步都先共同上升为明显正值（约 0.25–0.5，印证早期共享 $F_A$ 与 $F_B$ 特征）；但在训练中后期（$10^4\text{--}10^5$ 步），较大模型（尤其是 78M、144M、285M、472M）的跨解对齐从正值一路**反转为负值**（说明后期模型必须压制“随便预测人名”或“盲目拷贝前文人名”的梯度分量，以分化出真正的 IOI 解）。相比之下，最小的 14M 模型跨解对齐始终保持正值而未发生反转，与它无法充分学会完整 IOI 电路的较高测试损失一致。
**English:**
The bottom-right 3×2 grid on the Poster compares within-solution and between-solution gradient alignment across all 6 OLMo scales (14M–472M), revealing striking scale-dependent dynamics:

1. **Selective Preservation of Within-Solution Alignment**: `[Any Name]` and `[Copy Prev.]` within-solution alignment peaks near $10^3$ steps and then decays in larger models (78M–472M), whereas `[IOI Pred.]` within-solution alignment remains preserved.
2. **Positive-to-Negative Reversal in Between-Solution Alignment**: For `[Copy Prev.] vs [IOI Pred.]` and `[IOI Pred.] vs [Any Name]`, all scales initially rise together to positive alignment (~0.25–0.5 around $10^3$ steps, reflecting shared $F_A$ and $F_B$). In later pretraining ($10^4\text{--}10^5$ steps), however, larger models (78M–472M) **reverse from positive to negative** between-solution alignment—reflecting differentiation that suppresses generic name prediction and naive copying in favor of exact IOI. The smallest 14M model remains positive throughout, matching its weaker IOI loss reduction.
#### 05. 假设与局限 / Assumptions and Limitations

**中文：**

1. **完整正文缺失导致的核验边界**：当前仅能审阅官方主页摘要与 ICLR 2026 Sci4DL Workshop Poster，尚未获取 OpenReview 正文 PDF；因此关于具体梯度计算层位/参数子空间选择、是否使用完整参数或特定块、训练超参数、种子数量、理论证明细节以及更多任务消融，均须待获取完整 PDF 后补充核验。
2. **相关性与因果干预的界限**：Poster 中作者以带问号的谨慎措辞提出“Could(?) underlie and become a new lever for improving training and generalization”，现有 Poster 展示的主要是训练轨迹上的共现观测证据（梯度对齐突变与测试损失下降、电路涌现同步），尚未在 Poster 中看到直接操控梯度对齐以因果改变泛化的干预实验。
3. **规模与梯度余弦的维数稀释效应**：Poster 右上与右下曲线均显示，随着模型参数量从 14M 增至 472M，样本间平均梯度余弦对齐度绝对值反而更低（例如 14M 约 0.45，472M 约 0.22），这可能受高维参数空间正交化或并行多任务梯度叠加的影响，如何跨尺度归一化“共享梯度强度”仍是待检验的理论问题。
**English:**

1. **Missing Full Paper PDF**: Because OpenReview returned HTTP 403, this analysis relies solely on the official homepage and ICLR 2026 Sci4DL Workshop Poster. Exact details on parameter subsets used for gradient alignment, training hyperparameters, seed counts, formal proofs, and additional ablations await the full PDF.
2. **Observational vs. Interventional Evidence**: The Poster cautiously frames the claim as "Could(?) underlie and become a new lever for improving training and generalization." The evidence shown on the Poster is primarily observational co-occurrence along training trajectories rather than causal gradient-alignment interventions.
3. **Scale-Dependent Dilution of Raw Cosine Alignment**: Across the Poster plots, larger models (e.g., 472M) exhibit lower absolute pairwise cosine alignment (~0.22) than smaller models (14M, ~0.45), likely due to higher-dimensional parameter spaces or concurrent multi-circuit superposition; normalizing shared-gradient strength across scale remains an open question.
#### 06. 延伸解读 / Research Commentary

**中文：**
G26 是目前与我们核心梯度迁移公式 $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ 契合度最高的直系文献之一：它把一阶梯度内积/余弦对齐直接提升为解释 LLM 泛化与电路涌现的一级物理量（Shared Gradient Discovery），并进一步提出梯度空间中的**线性叠加与分阶段组合**（Shared Gradient Superposition）。

对“When Does a Relation Become a Representation?”这一核心问题，G26 的 IOI 三阶段发现提供了极其具体的动力学画像：一个复杂的关系表征（如 IOI 中的“排除重复人名并召回另一人名”）并不是一步成型的，而是沿着梯度共享度从粗到细的层级逐步叠加——先利用最广泛的共享梯度特征 $F_A$（预测任意人名），再叠加次级共享特征 $F_B$（拷贝前文人名），最后当简单共享解饱和、梯度对齐出现正转负分化时，才长出精细关系特征 $F_C$（正确 IOI）。同时，将 G26 与同批的 G25（MDA）对照阅读：G25 从样本端证明高影响力数据持续存在，G26 从优化端揭示样本间梯度对齐在临界步突然“点燃”并保持——这提示“关系变成表征”的相变点，恰恰对应优化轨迹进入**共享梯度吸引盆**的瞬间。

**English:**
G26 is one of the closest direct matches to our core gradient-transfer lens $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$: it elevates pairwise gradient alignment to a first-class explanatory mechanism for LLM generalization and circuit emergence (Shared Gradient Discovery), and introduces **linear superposition and staged composition** in gradient space (Shared Gradient Superposition).

For "When Does a Relation Become a Representation?", G26's three-stage IOI dissection offers a vivid dynamical picture: a complex relational representation does not appear all at once, but composes hierarchically from broadest to finest shared-gradient features ($F_A \to F_A + F_B \to F_A + F_B + F_C$), culminating in a positive-to-negative reversal of between-solution alignment as the fine relation differentiates from coarser shortcuts. Paired with G25 (MDA)—which shows catalytic data are uniformly present throughout training—G26 reveals the optimization-side ignition point: a relation crystallizes into a representation precisely when the trajectory enters a **shared-gradient attractor**.

</details>

### 一句话结论

本文提出“共享梯度发现（SGDisco）”与“共享梯度叠加”两项假说，指出训练中样本间梯度余弦对齐的突然涌现与保持与泛化及电路形成同步发生，并以 OLMo 预训练中的 IOI 电路为例揭示复杂机制是沿共享梯度特征 $F_A \to F_A + F_B \to F_A + F_B + F_C$ 分阶段叠加习得的。（注：基于官方主页与 ICLR 2026 Sci4DL Workshop Poster，OpenReview 正文 PDF 403 待补。）

### 这篇论文在回答什么问题

神经网络泛化与机制涌现（circuit emergence）往往表现为训练过程中的“平台期 $\to$ 突然相变”：在很长一段时间里，模型对不同样本各自为战、测试损失居高不下，随后却在极短的训练步内突然学会可泛化的内部电路。本文试图从**训练动力学（梯度空间）**直接回答两个问题：

1. **泛化的动力学开关是什么？** 为什么模型会突然从“独立非泛化解”切换为“共享泛化解”？
2. **复杂电路如何从简单能力生长出来？** 像间接宾语识别（IOI）这样的多步组合电路，在梯度空间中是一次性涌现，还是由若干更简单的共享解逐层叠加组合而成？
### 核心想法与数学方法

#### 1. 共享梯度发现（Shared Gradient Discovery, SGDisco）

作者用样本对之间的期望梯度余弦相似度度量梯度对齐：

$$
\text{Grad. Alignment}(t) = \mathbb{E}_{i \neq j}\left[\cos(g_i(\theta_t), g_j(\theta_t))\right]
$$

其中 $g_i = \nabla_\theta \ell_i$ 为样本 $i$ 的损失梯度（在合成任务中也同时计算 `token-token` 与 `token-batch` 对齐）。Poster 给出了清晰的逻辑闭环：

- **独立解阶段**：训练/测试样本的梯度方向杂乱无章（对齐度 $\approx 0$），降低某个训练样本损失不会帮助其他样本，测试损失维持高位。
- **共享梯度发现相变**：在临界步，不同样本的梯度突然对齐并在后续训练中保持正对齐。
- **双路径泛化**：一方面带来**外在经验泛化**（共享的训练/测试损失同步下降 $\to$ 更低的最终测试损失）；另一方面带来**内在结构泛化**（共享梯度驱动共享解学习 $\to$ 习得可复用的内部电路）。
#### 2. 共享梯度叠加（Shared Gradient Superposition）

作者进一步提出：单个样本的梯度 $g_i$ 可以看作一组处于叠加态的“共享梯度特征”的线性组合，这些特征可以跨样本子集与参数子空间组合。

为了观测这种组合性，作者对 IOI 提示（如 `x = [Frodo] and [Samwise] went to Mordor. [Samwise] cooked potatoes for...`，真实答案 `y = [Frodo]`）构造了三个嵌套的“探测标签”，分别追踪三个共享解的损失与梯度对齐：

- **阶段 A —** `[Predict Any Name]`：仅需共享梯度特征 $F_A$；
- **阶段 B —** `[Copy Prev. Names]`：在 $F_A$ 基础上叠加 $F_B$，梯度近似指向 $F_A + F_B$；
- **阶段 C —** `[Correct IOI Pred]`：在 $F_A + F_B$ 基础上继续叠加 $F_C$，梯度近似指向 $F_A + F_B + F_C$。
### 实验设计与关键结果

（以下全部结果直接取自 ICLR 2026 Sci4DL Workshop 官方 Poster 曲线图，不包含未见正文数值。）

1. **OLMo 多尺度预训练中的 IOI 电路涌现（Poster 右上）**：
  - 涵盖 6 个 OLMo 规模：`14M, 37M, 78M, 144M, 285M, 472M`，横轴为预训练步数（对数尺度 $10^1 \text{--} 10^5+$）。
  - 所有模型在前约 $10^2$ 步梯度对齐接近 0、测试损失 $\mathbb{E}[\ell_i]$ 维持在约 11–12；约在 $10^{2.5}\text{--}10^3$ 步，梯度对齐突然跃升并持续保持正值（14M 约 0.4–0.5，472M 约 0.2–0.25），测试损失同步开始陡降（模型越大最终损失越低，472M/285M/144M 降至约 1 左右，14M 停留在约 6）。
2. **合成任务 String Copy 与 AssocRecall（Poster 右上底部）**：
  - **String Copy**（0–2000 步）：约第 700 步测试损失骤降、准确率由 0 跃升至 1，同时 `token-token` 与 `token-batch` 梯度对齐显著抬升，梯度范数（Grad Norms）在相变瞬间出现尖锐峰值。
  - **AssocRecall**（0–2500 步）：约第 1300–1700 步测试损失骤降、准确率跃升至 1，同样精确对应梯度对齐上升与梯度范数峰值。
3. **144M OLMo 的 IOI 分阶段涌现（Poster 左下）**：
  - 阶段 A（约 $10^{2.5}\text{--}10^3$ 步）：模型先学会 `[Predict Any Name]`，三种标签的损失同步下降、梯度对齐同步跃升（共享 $F_A$）。
  - 阶段 B（约 $10^3\text{--}10^4$ 步）：`[Predict Any Name]` 损失停止下降，模型转向 `[Copy Prev. Names]`（叠加 $F_B$）。
  - 阶段 C（约 $10^4\text{--}10^5$ 步）：拷贝停止降损，模型分化出 `[Correct IOI Pred]`（叠加 $F_C$）。
4. **解内 vs 解间梯度对齐的尺度分化（Poster 右下 3×2 网格）**：
  - **解内对齐**：`[Any Name]` 和 `[Copy Prev.]` 在较大模型中经历约 $10^3$ 步峰值后回落，而 `[IOI Pred.]` 保持较高正对齐。
  - **解间对齐的正转负反转**：`[Copy Prev.] vs [IOI Pred.]` 与 `[IOI Pred.] vs [Any Name]` 在所有尺度上先于约 $10^3$ 步共同上升为正（共享 $F_A/F_B$），但随后在较大模型（78M–472M）中**从正值反转为负值**（后期为了做对 IOI 必须抑制泛化人名与盲目拷贝），而最小的 14M 模型始终保持正值未反转。
### 假设与局限性

1. **资料完整性局限（待补正文）**：OpenReview PDF 返回 403 导致当前无法核实论文正文的实验细节（例如梯度是全参数还是特定层、batch/样本抽样规模、随机种子数、是否有理论定理或干预实验）。
2. **观测共现 vs 因果杠杆**：Poster 自身用 `Could(?)` 标注了“能否成为改进训练与泛化的新杠杆”，目前 Poster 展示的是强一致的轨迹共现证据，尚未展示“人为增强共享梯度对齐 $\to$ 加速泛化”的反事实干预。
3. **高维尺度的余弦衰减**：更大模型（如 472M）的原始梯度余弦均值低于 14M，但测试损失反而显著更低；说明绝对余弦值会受参数维度与多电路并发叠加的稀释，不能直接跨尺度比较绝对数值。
### 和我的研究有什么关系

G26 与我们的核心研究问题**「When Does a Relation Become a Representation?」**以及核心一阶梯度内积机制 $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ 几乎是**一脉相承的直接呼应**：

1. **梯度内积公式的直接实证化**：我们的理论出发点正是：若样本 $A$ 与样本 $B$ 的梯度内积 $\langle\nabla L_A, \nabla L_B\rangle > 0$，则学习 $A$ 会自动降低 $B$ 的损失（关系发生迁移）。G26 把这写成了跨样本期望余弦对齐 $\mathbb{E}[\cos(g_i, g_{j\neq i})]$，并在 OLMo 预训练与 String Copy / AssocRecall 上实证观察到：**泛化与关系电路涌现的精确时刻，正是梯度对齐从 0 跃升为正的相变时刻**。
2. **与 G08 脉络、G25（MDA）及 G01/G06/G10/G11 的拼图互补**：同在 G08 锚点下，**G25** 证明高影响力样本在时间上均匀分布、靠累积净正梯度推过相变；**G26** 则从优化几何角度补上了“相变瞬间发生了什么”——样本间梯度原本相互抵消（独立解），直到某临界点发生共享梯度发现（SGDisco）并伴随梯度范数尖峰。而 G26 提出的**共享梯度叠加**（$F_A \to F_A+F_B \to F_A+F_B+F_C$）与 **D18/D19**（叠加态的涌现相变与标度律）遥相呼应：只不过 D18/D19 研究的是**激活/特征空间**中的叠加，而 G26 把叠加视角推广到了**梯度/动力学空间**！
3. **对“关系如何分化成精细表征”的关键洞察（联系 D03/D23/D24）**：IOI 中 `[Copy Prev.] vs [IOI Pred.]` 跨解梯度对齐“先正后负”的反转极其重要——它说明关系表征的涌现并非单调对齐，而是**先靠粗粒度共享梯度把多个子任务拉进同一表征盆地（正对齐），再在粗解饱和后通过负梯度对齐把精细关系从启发式捷径中劈裂出来**。这与 D23 发现的“模型先塌缩到低维近似因子解、再在损失梯度持续压力下逐步展开精细维度”在动力学上异曲同工。
### 延伸思考

- **[原 Poster 结论]** 在 OLMo 的 IOI 涌现中，大模型（78M–472M）的 `[Copy Prev.] vs [IOI Pred.]` 跨解梯度对齐会经历“约 $10^3$ 步正峰 $\to$ $10^4\text{--}10^5$ 步转负”的反转，而 14M 模型始终停留在正值。
- **[我们的推测]** 这种“先正后负”的跨解梯度反转，或许可以作为判断一个模型是否真正突破“表面启发式捷径”、把目标关系内化为独立表征的**无监督动力学判据**：若某关系任务与它的捷径基线之间的梯度对齐从未转负，说明模型仍困在粗粒度共享特征（$F_A + F_B$）的局部极小值里；只有容量与数据足够大、触发负对齐分化后，精细关系特征 $F_C$ 才真正独立成表征。
- **[我们的推测]** 如果把 G25 的子空间白化（EK-FAC Fisher 度量）引入 G26 的样本间梯度余弦计算，或许能消除 Poster 中“472M 原始余弦值低于 14M”的维数稀释伪影，从而得到尺度不变的共享梯度相变指标。
### 阅读指引

- **当前可用资料阅读顺序**：直接细读官方高清 Poster（`g26_poster.png`）的四个核心区块——（1）上半部分左图的 SGDisco 相变示意图与双路径泛化因果链；（2）右上角的 OLMo 6 尺度 IOI + String Copy + AssocRecall 曲线；（3）左下角的 144M OLMo 三阶段 IOI 向量叠加图（$F_A, F_A+F_B, F_A+F_B+F_C$）；（4）右下角的 3×2 解内/解间梯度对齐网格（重点看右侧中下两图的正转负反转）。
- **待补事项**：人工从浏览器打开 [OpenReview PDF](https://openreview.net/pdf?id=c1pEF21dsY) 下载全文后，重点核对正文对梯度子空间的定义、叠加分解的数学形式以及代码仓库 [sgdisco](https://github.com/mirandrom/sgdisco) 的实现细节。
### 中英术语表

| English | 中文 | 说明 |
|---|---|---|
| Shared Gradient Discovery (SGDisco) | 共享梯度发现 | 训练中样本间梯度对齐突然涌现并保持的现象 |
| Shared Gradient Superposition | 共享梯度叠加 | 样本梯度表示为处于叠加态的共享梯度特征的线性组合 |
| Gradient Alignment | 梯度对齐 | 样本对梯度之间的期望余弦相似度 $\mathbb{E}[\cos(g_i, g_{j \neq i})]$ |
| Shared Solution vs. Independent Solution | 共享解 vs 独立解 | 能跨样本泛化的统一机制 vs 各自为战的非泛化记忆解 |
| Empirical / Extrinsic Generalization | 经验/外在泛化 | 通过共享训练/测试损失同步下降体现的泛化 |
| Structural / Intrinsic Generalization | 结构/内在泛化 | 通过学习可复用共享内部电路体现的泛化 |
| Indirect Object Identification (IOI) | 间接宾语识别 | 经典的 LLM 电路基准任务，用于追踪三阶段解涌现 |
| Within- / Between-Solution Alignment | 解内 / 解间梯度对齐 | 同一候选解内部样本间、以及不同候选解之间的梯度余弦对齐 |
| String Copy / AssocRecall | 字符串拷贝 / 联想召回 | Poster 中验证 SGDisco 与梯度范数尖峰的两项合成基准任务 |
