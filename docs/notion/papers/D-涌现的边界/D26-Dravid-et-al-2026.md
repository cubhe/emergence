# D26｜Dravid et al. 2026｜Neuron Populations Exhibit Divergent Selectivity with Scale｜神经元群体随规模呈现分化的选择性

> Notion 原页：https://www.notion.so/43a51f3253a98126bfadca8192f3d53e

> 🧭 **核心问题**：除宏观损失外，神经网络内部单个神经元群体的通用性、选择性与专业化是否也遵循可预测的缩放律？随着模型从亿级扩展到 300 亿参数，跨模型共享的 Rosetta 神经元与非共享神经元如何分化？
> **Core Question**: Beyond macroscopic loss, do neuron-level universality, selectivity, and specialization obey predictable scaling laws? As models scale up to 30B parameters, how do cross-model shared Rosetta Neurons diverge from the non-Rosetta neuron population?

**延伸讨论**　[🧠 讨论 01 · 15　当神经元翻倍，冗余去了哪里？](../../discussions/讨论01-隐式表征如何涌现/讨论-01-15-当神经元翻倍，冗余去了哪里.md)

为什么 Pythia-410M 早期有 9,770 对匹配，后来却只剩 3,787 对？这篇笔记从配对更替推到保函数扩容，讨论怎样判断一个神经元的变化是否带来了新功能。

### 基本信息

- **英文标题**：Neuron Populations Exhibit Divergent Selectivity with Scale
- **中文标题**：神经元群体随规模呈现分化的选择性
- **作者**：Amil Dravid, Yasaman Bahri, Alexei A. Efros, Yossi Gandelsman（UC Berkeley；Yossi Gandelsman 署 Reve；Yasaman Bahri、Alexei A. Efros、Yossi Gandelsman 共同指导）
- **年份**：2026（arXiv 首版 2026-06-02，v2 修订版 2026-12-02）
- **会议或期刊**：40th Conference on Neural Information Processing Systems (NeurIPS 2026)
- **发表状态**：NeurIPS 2026 正式接收（全文 53 页：正文 pp. 1–11、参考文献 pp. 11–15、附录目录 p. 16、附录 A–J pp. 17–53）
- **DOI / arXiv**：arXiv:2606.03990v2 ｜ DOI: 10.48550/arxiv.2606.03990
- **原文链接**：[arXiv 摘要页](https://arxiv.org/abs/2606.03990) ｜ [arXiv PDF](https://arxiv.org/pdf/2606.03990.pdf)
- **代码 / 项目主页**：[项目主页](https://avdravid.github.io/rosetta-neuron-scaling/) ｜ [GitHub 代码库](https://github.com/avdravid/rosetta-neuron-scaling)（原文首页脚注 1 及 App. B.5, p. 26）
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读 PDF、原文 PDF 折叠附件与完整中文深度解读。
- **专题导航**：[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) ｜ [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
> 📎 *pdf: `D26-divergent-selectivity-scale-2026-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D26-divergent-selectivity-scale-2026.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(§1–§2, Fig. 1, pp. 1–3)*

**中文**：神经缩放律（neural scaling laws）揭示了损失等外部宏观可观测量随模型规模、数据量与算力的精准幂律关系，却几乎未回答模型**内部表征结构**如何随规模系统性演化。另一方面，机制可解释性与叠加假说（superposition, Elhage et al., 2022 [D04]）指出，神经网络中既有响应单一清晰概念的单义神经元（monosemantic），也有因特征数超过神经元维度而被迫混叠多个无关特征的多义神经元（polysemantic）。本文把 Dravid et al. (2023) 提出的 **Rosetta 神经元（Rosetta Neurons）**——即在不同独立训练模型之间呈现相似激活模式的共享 MLP 神经元——作为微观可观测量，在横跨 80M 至 30B 参数的语言与视觉模型上系统回答三个问题（Fig. 1）：（1）**通用性（Universality）**：跨模型复现的 Rosetta 神经元数量如何随模型规模缩放？（2）**选择性（Selectivity）**：随着规模增大，共享神经元与非共享神经元的选择性（单义 vs. 多义）如何演变？（3）**专业化（Specialization）**：新涌现的 Rosetta 神经元编码哪类数据分布特征，单神经元是否具备足够强的选择性来支持实际下游任务？

**English**: Neural scaling laws predict macroscopic observables such as loss from scale, data, and compute, yet reveal little about how **internal representations** systematically reorganize with scale. Meanwhile, mechanistic interpretability and the superposition hypothesis (Elhage et al., 2022 [D04]) distinguish relatively monosemantic units from polysemantic units that mix unrelated features when features outnumber neurons. Treating **Rosetta Neurons** (Dravid et al., 2023)—MLP neurons with matching activation patterns across independently trained models—as a microscopic scaling observable across language models up to 30B and vision models up to 5B parameters, this paper asks three questions (Fig. 1): (1) **Universality**: How does the Rosetta Neuron population scale with model size? (2) **Selectivity**: Do Rosetta and non-Rosetta neurons diverge in selectivity (monosemanticity vs. polysemanticity) with scale? (3) **Specialization**: Which data-distribution features enter the Rosetta population as models grow, and can a single Rosetta Neuron support practical downstream filtering?

#### 02. 核心方法 / Method *(§3, §4.1, §4.3, App. B, C.1, D, pp. 3–7, 24–38)*

**中文**：（1）**跨模型 MLP 神经元匹配流水线（§3, App. B）**：聚焦 Transformer MLP 非线性后单通道激活 $m_t^{(\ell,c)}$。为跨不同分词器与空间分辨率直接对齐输入位置（App. B.4, Figs. 23–24）：语言模型在 UTF-8 字节空间取两分词器的**共享字节边界**构成规范跨度并对重叠 token 激活均值池化（在 The Pile 上评估 $\sim 10\text{M}$ tokens）；视觉模型移除 class/register 前缀 token 后将补丁激活图双线性插值至两者的较大空间网格（由一步扩散 Transformer 生成 50,000 张 ImageNet-1k 类别平衡图像）。随后分块流式计算全部跨模型神经元对的 Pearson 相关系数 $\text{sim}(u, v)$（Eq. 1），保留**互为 Top-**$k$ **最近邻**（默认 $k = 1$，App. C.2 消融 $k \in \{1,2,5,10\}$）的神经元对作为 $R(A, B)$。覆盖 4 个预训练语言家族（Pythia、GPT-2、OPT、Qwen-2.5，$\sim 100\text{M}\text{--}30\text{B}$，$\sim 40\text{K}\text{--}2\text{M}$ 神经元，Table 2）与视觉生成-判别配对（pMF/Sana/Flux 一步 DiT $\times$ OpenCLIP/DINOv2/Pixio，$\sim 80\text{M}\text{--}5\text{B}$，$\sim 40\text{K}\text{--}600\text{K}$ 神经元，Table 3），并通过跨共享模型取交集构造三家族折叠曲线。（2）**容量分配与信噪比叠加解析模型（§4.3, App. D）**：假设模型处于永续叠加区（$A(N) = \Omega(N) > N$），特征重要性服从幂律 $w_r = C r^{-\beta}$（$\beta > 1$）。在中心化线性叠加 $h(x) = \sum_r g_r z_r(x) v_r$ 中，定义特征 $r$ 在最专用坐标 $c(r)$ 上的**隔离度（信号干扰比）** $s_r = W_{c(r),r}^2 / (\sigma_\infty^2 + \sum_{k\neq r} W_{c(r),k}^2)$（Eq. 47）。由标量高斯信道互信息推出对数效用 $\frac{1}{2}\log(1 + s_r)$（Eq. 52），由激活能量有界 $\sum_j \text{Var}(h_j) \le C_h N$ 与噪声底 $\sigma_\infty^2$ 推出线性隔离预算 $\sum_r s_r \le \kappa N$（$\kappa = C_h / \sigma_\infty^2$，Eq. 55）。连续近似求解 $\max \sum_r w_r \log(1 + s_r)$，并在 App. D.6 证明随机各向同性尾特征打包下跨模型激活相关为 $\text{Corr} = [(1 + 1/s_r^M)(1 + 1/s_r^{M'})]^{-1/2}$（Eq. 63），阈值 $\tau > 1$ 天然保证一对一特征-神经元映射。

**English**: (1) **Cross-Model MLP Neuron Matching Pipeline (§3, App. B)**: Comparing post-nonlinearity MLP activations $m_t^{(\ell,c)}$, the authors align heterogeneous tokenizers via **shared UTF-8 byte boundaries** with mean pooling over $\sim 10\text{M}$ Pile tokens for LLMs, and align vision grids via bilinear interpolation to the larger patch grid (after dropping class/register tokens) over 50,000 ImageNet-1k class-balanced images generated by one-step Diffusion Transformers (App. B.4, Figs. 23–24). Blockwise Pearson correlations $\text{sim}(u, v)$ (Eq. 1) are filtered by **mutual top-**$k$ **nearest neighbors** (default $k = 1$, ablated over $\{1,2,5,10\}$ in App. C.2) to form $R(A, B)$. Experiments span four pretrained LLM families (Pythia, GPT-2, OPT, Qwen-2.5; $\sim 100\text{M}\text{--}30\text{B}$, $\sim 40\text{K}\text{--}2\text{M}$ neurons; Table 2) and generative–discriminative vision pairs (pMF/Sana/Flux DiTs $\times$ OpenCLIP/DINOv2/Pixio; $\sim 80\text{M}\text{--}5\text{B}$, $\sim 40\text{K}\text{--}600\text{K}$ neurons; Table 3), plus stricter 3-family intersections. (2) **Analytical Capacity-Allocation & Superposition Model (§4.3, App. D)**: Assuming persistent superposition ($A(N) = \Omega(N) > N$) and a power-law feature-importance spectrum $w_r = C r^{-\beta}$ ($\beta > 1$), each feature's **isolation score** is derived as the maximal single-neuron signal-to-interference ratio $s_r = W_{c(r),r}^2 / (\sigma_\infty^2 + \sum_{k\neq r} W_{c(r),k}^2)$ (Eq. 47). A scalar Gaussian channel yields logarithmic utility $\frac{1}{2}\log(1 + s_r)$ (Eq. 52), while bounded activation energy $\sum_j \text{Var}(h_j) \le C_h N$ and noise floor $\sigma_\infty^2$ yield a linear budget $\sum_r s_r \le \kappa N$ ($\kappa = C_h / \sigma_\infty^2$, Eq. 55). Solving the variational problem predicts sublinear Rosetta scaling and polarization; App. D.6 links $s_r$ to cross-model correlation $[(1 + 1/s_r^M)(1 + 1/s_r^{M'})]^{-1/2}$ (Eq. 63) under random isotropic tail packing, with $\tau > 1$ guaranteeing one-to-one matching.

#### 03. 关键证据 / Key Evidence *(§4.2–§5.3, Figs. 3–7, Table 1, App. C–F, H, pp. 5–10, 28–52)*

**中文**：（1）**跨模态、跨家族的亚线性幂律缩放（§4.2, Fig. 3, App. C）**：以匹配模型对的平均总神经元数 $x$ 拟合 $|R| = c x^\alpha$，所有语言与视觉配对均高度服从幂律（$R^2 \approx 0.99$），指数稳定落在狭窄亚线性区间 $\alpha \approx 0.5\text{--}0.7$：语言模型含 OPT–Qwen2.5（$\alpha = 0.57$）、Pythia–OPT（$\alpha = 0.68$）、Pythia–GPT2（$\alpha = 0.54$）及三家族交集（$\alpha = 0.59, 0.60$）；视觉模型跨对比学习、自蒸馏、掩码自编码与一步扩散/流匹配，指数落在 $0.49\text{--}0.69$（如 Diffusion–OpenCLIP $\alpha = 0.63$，三家族交集 $\alpha = 0.68\text{--}0.69$）。Rosetta 神经元绝对数增长而占比收缩。随机初始化未训练网络（Fig. 4，0–40 个）与输入位置打乱的已训练网络（App. C.3, Fig. 26，$\sim 20\text{--}100$ 个）均无缩放趋势；更改 $k \in \{1,2,5,10\}$ 仅改变系数不改亚线性指数（Fig. 25）。Pythia 14M–410M 同 token 暴露控制实验（App. C.4, Table 4）证实约 25K 步（$\sim 50\text{B}$ tokens）后稳定呈现 $\alpha \approx 0.68\text{--}0.69$（$R^2 = 0.99$）。（2）**解析预言与实证验证的「神经元极化效应」（§4.3, §5.1, Figs. 5–6, App. D.7, E, H）**：闭式最优分配 $s^\star(r; N) = [(r_0(N)/r)^\beta - 1]_+$（$r_0, r_\tau = \Theta(N^{1/\beta})$）给出 $R_\tau(N) = \Theta(N^{1/\beta})$，并预言 $\bar{s}_{\text{Rosetta}}(N) = \Theta(N^{(\beta-1)/\beta}) \to \infty$ 而 $\bar{s}_{\text{tail}}(N) = O(N^{1/\beta}/A(N)) \to 0$（每非 Rosetta 神经元为 $O(N^{(1-\beta)/\beta}) \to 0$；合成模拟 Fig. 27 误差 $< 0.05$ 复现三条斜率）。实证上：语言模型（Pythia、OPT、Qwen-2.5）输出权重词表投影均值超额峰度在 Rosetta 群体随规模持续飙升，非 Rosetta 贴近 0（Fig. 6a, Fig. 28）；视觉模型（OpenCLIP、DINOv2、Diffusion）经 GPT-5.4 VLM-as-a-Judge 评估（top-20 图像，5 组互斥 100 神经元；留出预测验证准确率 $0.792 \pm 0.032$、F1 $0.764 \pm 0.037$ vs. 随机 $0.487$，Table 7），Rosetta 单义率上升而非 Rosetta 下降（Fig. 6b, Fig. 39）；跨模态统一指标**前激活超额峰度**（Fig. 29）在 Pythia 与 OpenCLIP 上同步复现极化。（3）**领域专业化与单神经元近 Oracle 数据筛选（§5.2–§5.3, Fig. 7, Tables 1, 5–6）**：在固定训练配比的 Pythia（160M–12B）与 Qwen-2.5（1.5B–32B）上，Rosetta 神经元 top-20 激活按语料占比归一化后，随规模系统性向 **Code** 与 **Math** 富集，General Prose 与 Conversational 下降，而随机非 Rosetta 神经元无此规律（Fig. 7, Figs. 31–32）。在多语言 CodeSearchNet（JavaScript 占 $\sim 6\%$，16M tokens）上，仅凭 Pythia-6.9B 单个无监督 Rosetta 神经元（L16/U11168）筛选 16M tokens，回收 **F1 = 0.98**，继续预训练 GPT2-1.5B（rank-1 LoRA）将测试 PPL 从 6.73 降至 $3.02 \pm 0.05$（几乎追平 Oracle $3.01 \pm 0.04$），远超同层非 Rosetta JS 神经元（L16/U12873，F1 = 0.09，PPL $3.23 \pm 0.07$）、随机采样（F1 = 0.06，PPL $3.59 \pm 0.07$）与 DSIR（F1 = 0.83），并追平 6.9B 零样本提示（F1 = 0.98）且因仅前向至第 16/32 层提速 **2.01×**（178.8 vs. 89.0 doc/s，Table 6）。

**English**: (1) **Cross-Modal Sublinear Power-Law Scaling (§4.2, Fig. 3, App. C)**: Fitting $|R| = c x^\alpha$ against average neuron count $x$ yields tight power laws ($R^2 \approx 0.99$) with sublinear exponents $\alpha \approx 0.5\text{--}0.7$ across all language pairs (OPT–Qwen2.5 $0.57$, Pythia–OPT $0.68$, Pythia–GPT2 $0.54$, 3-family intersections $0.59\text{--}0.60$) and vision pairs ($0.49\text{--}0.69$, e.g., Diffusion–OpenCLIP $0.63$, 3-family $0.68\text{--}0.69$). Absolute Rosetta counts grow while their fraction shrinks. Both untrained networks (Fig. 4, 0–40 matches) and input-permuted trained models (App. C.3, Fig. 26, $\sim 20\text{--}100$ matches) lack scaling; varying $k \in \{1,2,5,10\}$ shifts only prefactors (Fig. 25). Controlling token exposure across Pythia 14M–410M checkpoints (App. C.4, Table 4) confirms a stable $\alpha \approx 0.68\text{--}0.69$ ($R^2 = 0.99$) from $\sim 25\text{K}$ steps ($\sim 50\text{B}$ tokens) onward. (2) **Analytical & Empirical Neuron Polarization Effect (§4.3, §5.1, Figs. 5–6, App. D.7, E, H)**: The optimal allocation $s^\star(r; N) = [(r_0(N)/r)^\beta - 1]_+$ ($r_0, r_\tau = \Theta(N^{1/\beta})$) predicts $R_\tau(N) = \Theta(N^{1/\beta})$, **purifying Rosetta isolation** $\bar{s}_{\text{Rosetta}}(N) = \Theta(N^{(\beta-1)/\beta}) \to \infty$, and **crowding non-Rosetta isolation** $\bar{s}_{\text{tail}}(N) = O(N^{1/\beta}/A(N)) \to 0$ (per non-Rosetta neuron $O(N^{(1-\beta)/\beta}) \to 0$; synthetic simulations in Fig. 27 match all three slopes within $\epsilon \approx 0.05$). Empirically: vocabulary-space excess kurtosis rises steeply for Rosetta Neurons in Pythia, OPT, and Qwen-2.5 while remaining near zero for non-Rosetta units (Fig. 6a, Fig. 28); GPT-5.4 VLM-as-a-judge monosemanticity (validated at $0.792 \pm 0.032$ accuracy / $0.764 \pm 0.037$ F1 vs. $0.487$ chance, Table 7) increases with scale for Rosetta Neurons and decreases for non-Rosetta neurons in OpenCLIP, DINOv2, and Diffusion (Fig. 6b, Fig. 39); pre-activation excess kurtosis replicates polarization across both modalities (Fig. 29). (3) **Domain Specialization & Near-Oracle Single-Neuron Filtering (§5.2–§5.3, Fig. 7, Tables 1, 5–6)**: Normalized by corpus share, Rosetta top-20 activations in Pythia (160M–12B) and Qwen-2.5 (1.5B–32B) shift systematically toward Code and Math while General Prose and Conversational decline, unlike random non-Rosetta neurons (Fig. 7, Figs. 31–32). On multilingual CodeSearchNet (16M-token budget, JavaScript $\approx 6\%$), a single unsupervised Rosetta Neuron from Pythia-6.9B (L16/U11168) achieves **0.98 F1** and cuts GPT2-1.5B continued-pretraining PPL from 6.73 to $3.02 \pm 0.05$ (nearly matching Oracle $3.01 \pm 0.04$), vastly outperforming a same-layer non-Rosetta JS neuron (L16/U12873, F1 0.09, PPL $3.23 \pm 0.07$), random (F1 0.06, PPL $3.59 \pm 0.07$), and supervised DSIR (F1 0.83), while matching zero-shot prompting (F1 0.98) at a **2.01×** speedup (178.8 vs. 89.0 doc/s, Table 6).

#### 04. 进一步发现 / Further Findings *(App. E.3, E.5, G, I.1, pp. 40–43, 48–49, 52)*

**中文**：（1）**Rosetta 群体的不成比例因果重要性（App. E.3, Fig. 30）**：在 Pythia-160M 中，通过 Pythia–GPT2 匹配识别出的 2,672 个 Rosetta 神经元仅占全部 36,864 个 MLP 神经元的 7.25%。前向推理时将其置零，The Pile 验证集 PPL 从 **12.47 暴涨至 103.80**；而按相同层分布随机置零等量非 Rosetta 神经元（5 次重复），PPL 仅微升至 $15.75 \pm 0.12$。（2）**非退化的跨深度分布（App. E.5, Figs. 33–34）**：按 12 个归一化深度桶 $\ell/(L - 1) \in [0, 1]$ 统计，Pythia 与 OpenCLIP 的 Rosetta 神经元分布于多个深度区段而非局限于单一浅层或深层（尽管部分尺度在浅层更密集，如 Pythia-6.9B 首桶 0.31、OpenCLIP 300M/986M 首桶 0.44/0.46，而 OpenCLIP 1.8B 在深层 0.75–0.92 出现高峰），排除单层退化假说。（3）**数据规模与分布稳健性（App. G, Figs. 35–37）**：语言匹配在 $10^3\text{--}10^8$ tokens 扫描中持续趋稳（主实验选 10M）；视觉匹配在 50,000 张生成图处进入平台且相邻尺度 Jaccard 重叠趋近 1；对比真实 ImageNet 验证集与扩散生成图像匹配 OpenCLIP–DINOv2，在 25K–50K 规模下生成图像回收约 **93%** 的 Rosetta 数量，Jaccard 重叠约 **0.8**。（4）**极具启发性的反例：DINOv3 破坏 Rosetta 缩放律（App. I.1, Fig. 40）**：DINOv3（Siméoni et al., 2025）接入相同判别-扩散匹配流程后不再呈单调幂律缩放。作者推测，DINOv3 对中间表征施加的额外约束（使其匹配训练早期统计量）直接改变了单神经元特征隔离组织方式，表明 Rosetta 缩放律并非无条件几何必然，而是数据、架构、优化与目标共同作用的产物。

**English**: (1) **Disproportionate Causal Importance (App. E.3, Fig. 30)**: Zero-ablating the 2,672 Rosetta Neurons (7.25% of 36,864 MLP units) found via Pythia–GPT2 matching in Pythia-160M explodes Pile validation perplexity from **12.47 to 103.80**, whereas ablating 2,672 layer-matched random non-Rosetta neurons (5 trials) raises PPL only to $15.75 \pm 0.12$. (2) **Non-Degenerate Depth Distribution (App. E.5, Figs. 33–34)**: Across 12 normalized depth bins $\ell/(L - 1)$, Rosetta Neurons span multiple depth ranges in both Pythia and OpenCLIP rather than collapsing into a single fixed layer region (despite early-layer peaks at some scales, e.g., 0.31 for Pythia-6.9B and 0.44–0.46 for OpenCLIP 300M/986M, vs. late-layer concentration in OpenCLIP 1.8B). (3) **Data-Scale & Distribution Robustness (App. G, Figs. 35–37)**: Matching stabilizes smoothly with token budget (10M chosen from $10^3\text{--}10^8$ sweep) and plateaus by 50,000 images (Jaccard overlap $\to 1$); diffusion-generated vs. real ImageNet images on OpenCLIP–DINOv2 recover $\sim 93\%$ of Rosetta counts with $\sim 0.8$ Jaccard overlap at 25K–50K images. (4) **Informative Failure Case: DINOv3 (App. I.1, Fig. 40)**: Unlike DINOv2, DINOv3 (Siméoni et al., 2025) exhibits no monotonic Rosetta scaling law, likely because its extra constraints forcing intermediate representations to match early-training statistics reshape neuron-level feature isolation—showing Rosetta scaling hinges on data, architecture, optimization, and objective.

#### 05. 假设与局限 / Assumptions and Limitations *(§6, App. D, E.3, I.1–I.2, pp. 10, 30–37, 40, 52–53)*

**中文**：（1）**单神经元可观测量的固有盲区**：Rosetta 匹配仅捕捉坐标轴对齐的单个 MLP 神经元对应关系，无法探测旋转不变的子空间表征、多神经元分布电路或注意力头，因此 $|R|$ 只是共享结构的局部下界而非全貌（§6）。（2）**唯象容量模型缺少梯度动力学推导且含强简化假设**：解析模型假设特征互不相关（Eq. 36）、高斯信道近似（Eq. 49）、各向同性随机尾特征打包（Eq. 61）以及静态最优分配，尚未从梯度下降动力学推导出为何训练会收敛到该分配前沿，也无法定量预测 DINOv3 这类额外约束导致的偏离（§6, App. D, I.1）。（3）**选择性代理指标与单义性定义依赖粒度**：App. I.2 坦承单义性与多义性尚无统一形式化定义，高度依赖语义粒度（如「哺乳动物」vs.「猫/狗物种」）；词表峰度、前激活峰度与 GPT-5.4 VLM 判定（留出预测误差 $\sim 20\%$，Table 7）均为群体级相对趋势代理。（4）**消融、筛选与后训练范围受限**：因果零消融仅做在 Pythia-160M 上（App. E.3），数据筛选仅以单 JavaScript 神经元为案例，且语言模型全为未做后训练的基座权重（App. C.1），SFT/RLHF 对神经元极化的重塑尚未检验。

**English**: (1) **Basis-Aligned Single-Neuron Scope**: Rosetta matching captures only axis-aligned single MLP neurons and misses rotated subspaces, multi-neuron circuits, and attention heads; $|R|$ is a tractable subset rather than a complete map of shared computation (§6). (2) **Phenomenological Model Without Gradient Dynamics**: The derivation relies on uncorrelated features (Eq. 36), Gaussian channel approximations (Eq. 49), isotropic random tail packing (Eq. 61), and static optimality rather than SGD/Adam dynamics, leaving open why optimization reaches this frontier or why DINOv3's constraints break it (§6, App. D, I.1). (3) **Proxy Metrics & Granularity-Dependent Monosemanticity**: App. I.2 notes monosemanticity lacks a formal operational definition and depends on semantic granularity ('mammals' vs. 'species'); kurtosis and GPT-5.4 VLM judgments ($\sim 20\%$ held-out error, Table 7) serve only as relative population proxies. (4) **Limited Scope of Ablations, Filtering, & Post-Training**: Causal ablation is restricted to Pythia-160M (App. E.3), filtering is a single-neuron JavaScript case study, and all LLMs are pretrained base checkpoints without post-training (App. C.1).

#### 06. 延伸解读 / Research Commentary *(Synthesis · D04, D17–D19, F01, D05–D06, G28)*

**中文**：【原论文结论】在最大 30B 语言模型与 5B 视觉模型中，跨模型共享的 Rosetta 神经元按亚线性幂律 $|R| \propto N^{\alpha}$（$\alpha \approx 0.5\text{--}0.7$）增长而占比持续收缩，同时发生**神经元极化效应**（Rosetta 群体越发单义与专业化，非 Rosetta 群体停留在低选择性叠加背景），并由幂律特征重要性下的容量分配模型给出闭式解释。【延伸解读】本文与专题页「From Redundancy to Emergence」及论文库中多条主线直接对话：（1）**承接 D04、D18 与 D19**：以 D18（Liu et al., 2025）的永续叠加（$A(N) > N$）为前提，将 D04 的叠加权衡与 D19 的叠加相变推进至 30B 真实大模型，导出可检验的微观二元分化律 $\bar{s}_{\text{Rosetta}} \propto N^{(\beta-1)/\beta}$ vs. $\bar{s}_{\text{tail}} \propto N^{1/\beta}/A(N)$；（2）**统一解释 D17（Gurnee et al., 2023）**：Rosetta 前沿 $r_\tau(N) \propto N^{1/\beta}$ 向长尾推进，自然解释了 Pythia 随规模扩大为何在稀疏探针下不断涌现更细粒度的专业上下文神经元与特征分裂；（3）**锋利修正 F01（柏拉图表征假说, Huh et al., 2024）**：在单神经元粒度上呈现「**头部纯化收敛 + 主体发散叠加**」——跨模型一致的「柏拉图神经元」占比其实以 $N^{1/\beta - 1} \to 0$ 萎缩；（4）**呼应 D05/D06（J-space）并与 G28 闭合相图**：提示坐标轴对齐的 Rosetta 精英仅占少数，更广泛的跨模型几何同构（J-space 意义下）隐藏在非坐标对齐的 $N - R_\tau(N)$ 多义叠加子空间中；与 G28（插值克隆冗余）合观，完整刻画了从「特征饱和时的克隆冗余」到「永续叠加时的极化涌现」的相变全貌。

**English**: [Paper Conclusion] Across language models up to 30B and vision models up to 5B parameters, cross-model shared Rosetta Neurons scale sublinearly as $|R| \propto N^{\alpha}$ ($\alpha \approx 0.5\text{--}0.7$)—growing in absolute count while shrinking in fraction—and exhibit a **Neuron Polarization Effect** (Rosetta units grow increasingly monosemantic and domain-specialized while non-Rosetta units remain polysemantic), quantitatively accounted for by a capacity-allocation model over a power-law feature spectrum. [Research Commentary] D26 connects directly to every major pillar of 'From Redundancy to Emergence': (1) **Extending D04, D18, & D19**, it takes D18's persistent superposition ($A(N) > N$) to 30B production models and predicts the microscopic bifurcation $\bar{s}_{\text{Rosetta}} \propto N^{(\beta-1)/\beta}$ vs. $\bar{s}_{\text{tail}} \propto N^{1/\beta}/A(N)$; (2) **Explaining D17 (Gurnee et al., 2023)**, the expanding frontier $r_\tau(N) \propto N^{1/\beta}$ accounts for feature splitting and specialized context neurons emerging with scale; (3) **Refining F01 (Platonic Representation Hypothesis, Huh et al., 2024)**, single-neuron universality displays **head convergence with bulk divergence**, as the shared fraction shrinks as $N^{1/\beta - 1} \to 0$; and (4) **Dialoguing with D05/D06 (J-space) & G28**, it separates axis-aligned Rosetta units from rotation-invariant geometric convergence in the superposed bulk, while contrasting G28's saturated-regime clones with D26's persistent-superposition polarization.

</details>

---

### 一句话结论

Dravid 等人（NeurIPS 2026）在最大 30B 参数语言模型与 5B 参数视觉模型上发现，跨模型共享的 **Rosetta 神经元**数量随模型总神经元数 $N$ 服从亚线性幂律 $|R| \propto N^\alpha$（$\alpha \approx 0.5\text{--}0.7$，绝对数增长但占比收缩），并发生**神经元极化效应**——Rosetta 群体愈发单义且向代码/数学等专业领域分化，而非 Rosetta 主体停留在低选择性叠加背景中；一个融合高斯信道效用与线性隔离预算的容量分配解析模型精准推导出了这两大规律。

### 这篇论文在回答什么问题

神经缩放律（Kaplan et al., 2020; Hoffmann et al., 2022）早已表明，验证损失等**外部宏观量**随参数规模、数据量与算力呈现惊人精准的幂律关系；但大模型内部数以百万计的神经元究竟如何随规模重新组织，却一直缺乏定量的**微观缩放律**。与此同时，机制可解释性面临两大彼此交织的谜题：

1. **单义性与叠加的规模演化**：Elhage et al. (2022, D04) 提出叠加假说解释为何单神经元呈现多义性，但当模型从 100M 扩展到 30B 时，网络是把更多神经元「解耦」为单义单元，还是反而让绝大多数神经元陷入更密集的多义叠加？
2. **跨模型通用性（Universality）的微观形态**：不同架构、不同训练目标甚至生成模型与判别模型之间，是否存在可在单神经元层面一一对应的共享特征？这类共享神经元（即 Dravid et al. 2023 定义的 **Rosetta Neurons**）在更大模型中占比是越来越高，还是越来越低？它们编码的语义概念又如何随规模迁移？
### 核心想法与数学方法

#### 1. 跨模型、跨分词器/分辨率的 Rosetta 神经元匹配流水线（§3, App. B, Eqs. 1, 7–8, Figs. 23–24）

作者聚焦 Transformer 各层 MLP 非线性激活后的单通道输出 $m_t^{(\ell)} = \phi(W_{\text{in}}^{(\ell)} h_t^{(\ell)} + b_{\text{in}}^{(\ell)}) \in \mathbb{R}^{d_{\text{mlp}}}$，以 $u = (\ell_A, c_A)$ 索引模型 $A$ 的单个神经元。为实现异构模型间的精确逐位置比较：

- **语言模型对齐（App. B.4, Fig. 23）**：不同家族（Pythia、GPT-2、OPT、Qwen-2.5）使用不同分词器。作者将输入文本映射到 **UTF-8 字节空间**，取两套分词方案的**共享字节边界**定义规范文本跨度 $t = 1, \dots, T^*$，对每个跨度内重叠的 token 激活取均值池化得到 $m_t^u(x_i)$。评估语料为 The Pile 独立同分布采样的约 **10M tokens**。
- **视觉模型对齐（App. B.4, Fig. 24）**：移除 class/register 等非空间前缀 token 后，取两模型空间网格分辨率的较大者作为规范网格 $H^* \times W^*$，通过双线性插值重采样较低分辨率特征图并展平为 $t = 1, \dots, H^* W^*$。评估数据遵循 Dravid et al. (2023) 的生成-判别配对范式，由一步扩散 Transformer（pMF / Sana / Flux DiT）按 ImageNet-1k 类别均匀生成 **50,000 张图像**。
- **相关性计算与互最近邻筛选（Eq. 1 / Eq. 8, App. B.5）**：在全部 $N$ 个对齐位置上计算任意神经元对 $(u, v)$ 的 Pearson 相关系数：
$$
\text{sim}(u, v) = \frac{1}{N} \sum_{i, t} \frac{m_t^u(x_i) - \mu_u}{\sigma_u} \cdot \frac{m_t^v(x_i) - \mu_v}{\sigma_v}
$$

为避免显式构造巨大的 $N_A \times N_B$ 矩阵，实现采用单遍流式标准化 $O(T(N_A + N_B))$ 与分块相关计算 $O(T N_A N_B)$，每块即时合并全局 Top-$k$ 候选。仅当 $v \in \text{NN}_k(u; B)$ 且 $u \in \text{NN}_k(v; A)$ 时才保留为 Rosetta 神经元对 $(u, v) \in R(A, B)$（默认 $k = 1$，保证一对一严格匹配）。若多个模型对共享同一中间模型，则对共享模型中匹配到的 Rosetta 集合取交集，形成更严格的**三家族折叠曲线**。

#### 2. 永续叠加下的容量分配解析模型（§4.3, App. D.1–D.6, Eqs. 2–6, 9–64）

这是本文最核心的理论贡献：用极其精炼的第一性原理推导，同时解释**亚线性缩放律**与**神经元极化效应**。

##### （1）线性叠加与信号干扰比隔离度（App. D.4, Eqs. 34–47）

设模型共有 $N$ 个 MLP 神经元坐标，在**永续叠加态（persistent superposition regime）**下活跃潜特征数 $A(N)$ 满足 $A(N) = \Omega(N)$ 且 $A(N) > N$（引述 Liu et al., 2025 [D18]），特征按重要性递减排序服从幂律谱：

$$
w_r = C r^{-\beta}, \qquad \beta > 1, \quad C > 0
$$

中心化激活向量 $h(x) \in \mathbb{R}^N$ 写作潜特征响应的线性叠加（采用对角二阶矩近似 $\mathbb{E}[z_r] = 0, \mathbb{E}[z_r^2] = 1, \mathbb{E}[z_r z_s] = 0$，且 $\|v_r\|_2^2 = 1$）：

$$
h(x) = \sum_{r=1}^{A(N)} g_r z_r(x) v_r, \qquad h_j(x) = \sum_{r=1}^{A(N)} W_{jr} z_r(x), \qquad W_{jr} := g_r e_j^\top v_r
$$

受尺度保持初始化与 LayerNorm 约束，总激活方差按坐标数线性有界（Eq. 42）：

$$
\sum_{j=1}^N \text{Var}_x(h_j) = \sum_{j=1}^N \sum_{r=1}^{A(N)} W_{jr}^2 = \sum_{r=1}^{A(N)} g_r^2 \le C_h N
$$

当从神经元坐标 $j$ 读出特征 $r$ 时，$y_j = W_{jr} z_r + \eta_{jr}$，其中残差方差由其他特征干扰与有限分辨率噪声底 $\sigma_\infty^2 > 0$ 共同决定：$\nu_{jr} = \sigma_\infty^2 + \sum_{k \neq r} W_{jk}^2$。由此定义特征 $r$ 在最专用坐标 $c(r) = \arg\max_j s_{jr}$ 上的**隔离度（isolation score）**，即信号干扰比（SNR, Eq. 47）：

$$
s_r := s_{c(r), r} = \frac{W_{c(r), r}^2}{\sigma_\infty^2 + \sum_{k \neq r} W_{c(r), k}^2}
$$

**关键引理（**$\tau > 1$ **保证一对一映射）**：若两不同特征 $r \neq r'$ 均满足 $s_r > 1, s_{r'} > 1$ 且共享同一最专用坐标 $j$，则 $W_{jr}^2 > \sigma_\infty^2 + \sum_{k\neq r} W_{jk}^2 \ge W_{jr'}^2$ 且反之亦然，矛盾！因此任何阈值 $\tau > 1$ 都严格保证每个 Rosetta 可检测特征独占一个专用神经元坐标。

##### （2）高斯信道对数效用与线性隔离预算（App. D.5, Eqs. 48–55）

将最专用坐标读出除以 $W_{c(r),r}$ 标准化为标量高斯观测信道 $\tilde{y}_r = z_r + \epsilon_r$，其中 $z_r \sim \mathcal{N}(0,1)$、$\epsilon_r \sim \mathcal{N}(0, 1/s_r)$。后验方差为 $\text{Var}(z_r \mid \tilde{y}_r) = \frac{1}{1+s_r}$，由 Shannon–Hartley 互信息给出条件熵（最优负对数似然）的精确降幅：

$$
H(z_r) - H(z_r \mid \tilde{y}_r) = \frac{1}{2} \log(1 + s_r)
$$

另一方面，由 Eq. 47 得 $s_r \le W_{c(r),r}^2 / \sigma_\infty^2$，对全部特征求和并结合能量上界 Eq. 42 即得**线性隔离总预算（Eq. 55）**：

$$
\sum_{r=1}^{A(N)} s_r \le \sigma_\infty^{-2} \sum_{r=1}^{A(N)} W_{c(r),r}^2 \le \sigma_\infty^{-2} \sum_{j=1}^N \sum_{r=1}^{A(N)} W_{jr}^2 \le \kappa N, \qquad \kappa := \frac{C_h}{\sigma_\infty^2}
$$

##### （3）变分求解：亚线性缩放律与神经元极化定理（Proposition 1 & App. D.2–D.3, Eqs. 13–33）

在连续谱 $r \in [1, A(N)]$ 上求解带预算约束的最大化问题：

$$
\max_{s(r) \ge 0} \int_1^{A(N)} C r^{-\beta} \log(1 + s(r)) \, dr \quad \text{s.t.} \quad \int_1^{A(N)} s(r) \, dr \le \kappa N
$$

引入拉格朗日乘子 $\lambda$，正支撑区一阶条件 $\frac{C r^{-\beta}}{1 + s(r)} = \lambda$ 结合边界 $s(r_0(N)) = 0$（$\lambda = C r_0(N)^{-\beta}$）给出简洁的**前沿隔离剖面（Eq. 15）**：

$$
s^\star(r; N) = \left[ \left(\frac{r_0(N)}{r}\right)^\beta - 1 \right]_+
$$

代回紧预算约束积分：

$$
\kappa N = \int_1^{r_0(N)} \left[\left(\frac{r_0(N)}{r}\right)^\beta - 1\right] dr = \frac{r_0(N)^\beta}{\beta - 1} - \frac{\beta r_0(N)}{\beta - 1} + 1 = \Theta\left(r_0(N)^\beta\right) \implies r_0(N) = \Theta\left(N^{1/\beta}\right)
$$

由 $s^\star(r_\tau; N) = \tau$ 解出 **Rosetta 可检测前沿**：

$$
r_\tau(N) = r_0(N) (1 + \tau)^{-1/\beta} = \Theta\left(N^{1/\beta}\right), \qquad R_\tau(N) = \Theta\left(N^{1/\beta}\right)
$$

因为 $\beta > 1$，**Rosetta 神经元数量必然随总神经元数** $N$ **呈亚线性幂律增长（指数** $\alpha = 1/\beta \in (0, 1)$**）**，其占总神经元数的比例则按 $N^{1/\beta - 1} \to 0$ 持续收缩！

更令人震撼的是同一闭式解直接推导出**神经元极化效应（Neuron Polarization Effect, Eqs. 25–33）**：

1. **Rosetta 群体持续纯化**：对任意固定头部特征 $r^\star$，其隔离度线性发散 $s^\star(r^\star; N) = \Theta(N / {r^\star}^\beta) \to \infty$；整个 Rosetta 群体（$1 \le r \le r_\tau(N)$）的平均隔离度按正幂律发散：
$$
\bar{s}_{\text{Rosetta}}(N) := \frac{1}{r_\tau(N)} \int_1^{r_\tau(N)} s^\star(r; N) \, dr = \Theta\left(\frac{r_0(N)^\beta}{r_\tau(N)}\right) = \Theta\left(N^{(\beta - 1)/\beta}\right) \to \infty
$$

1. **非 Rosetta 群体愈发拥挤（多义化）**：落在部分隔离区 $r \in [r_\tau(N), r_0(N)]$ 的总隔离质量仅为 $\int_{r_\tau}^{r_0} s^\star(r; N) dr = \Theta(r_0(N)) = \Theta(N^{1/\beta})$，而超出 $r_0(N)$ 的尾特征隔离度在首阶近似下为 0。将其分摊到全部非 Rosetta 尾特征 $A(N) - R_\tau(N) = \Omega(N)$ 或剩余非 Rosetta 神经元 $N - R_\tau(N) = \Theta(N)$ 上，平均隔离度均按负幂律坍缩至零：
$$
\bar{s}_{\text{tail}}(N) = O\left(\frac{N^{1/\beta}}{A(N)}\right) \to 0, \qquad \bar{s}_{\text{non-Rosetta neuron}}(N) = O\left(N^{(1-\beta)/\beta}\right) \to 0
$$

##### （4）从单模型隔离度到跨模型 Pearson 匹配（App. D.6, Eqs. 56–64）

对两个独立训练的同尺度模型 $M, M'$，将其对特征 $r$ 最专用神经元的标准化读出写为 $\tilde{y}^M = z_r + \epsilon_M$ 与 $\tilde{y}^{M'} = z_r + \epsilon_{M'}$，其中 $\text{Var}(\epsilon_M) = 1/s_r^M$。在维度为 $L_r$ 的未解析尾特征空间中，若两模型近似独立、各向同性地混合尾特征（随机尾打包），则跨模型干扰协方差期望为 0 且方差为 $O\left((s_r^M s_r^{M'} L_r)^{-1}\right) \to 0$，直接得到跨模型 Pearson 相关公式（Eq. 63）：

$$
\text{Corr}\left(\tilde{y}_{c_M(r)}^M, \tilde{y}_{c_{M'}(r)}^{M'}\right) = \frac{1}{\sqrt{\left(1 + 1/s_r^M\right)\left(1 + 1/s_r^{M'}\right)}}
$$

可见跨模型相关性严格单调递增于双侧隔离度，因此经验上的互最近邻 Pearson 匹配本质上正是理论阈值 $\min(s_r^M, s_r^{M'}) \ge \tau$ 的实证探测器。

### 实验设计与关键结果

#### 1. 跨模态亚线性幂律缩放律与严密零对照（§4.2, Figs. 3–4, App. C, Tables 2–4）

- **语言模型（100M–30B，40K–2M 神经元，Fig. 3a）**：在 Pythia、GPT-2、OPT、Qwen-2.5 之间配对（21 组运行，Table 2），拟合 $|R| = c x^\alpha$ 全部取得 $R^2 \approx 0.99$，指数高度集中于 $\alpha \in [0.54, 0.68]$：OPT–Qwen2.5 为 $12.43 x^{0.57}$，Pythia–OPT 为 $2.20 x^{0.68}$，Pythia–GPT2 为 $7.98 x^{0.54}$；更严格的三家族交集曲线 OPT–Pythia–GPT2（$2.43 x^{0.59}$）与 Pythia–OPT–Qwen2.5（$1.99 x^{0.60}$）完全保持相同的亚线性标度。
- **视觉模型（80M–5B，40K–600K 神经元，Fig. 3b）**：横跨对比学习（OpenCLIP）、自蒸馏（DINOv2）、掩码自编码（Pixio）与一步扩散/流匹配（pMF / Sana / Flux DiT）（21 组运行，Table 3），所有曲线同样达到 $R^2 \approx 0.99$，指数稳定落在 $\alpha \in [0.49, 0.69]$（含 Diffusion–DINOv2 $5.25 x^{0.55}$、Diffusion–Pixio $8.16 x^{0.49}$、Diffusion–OpenCLIP $1.13 x^{0.63}$ 以及三家族交集 $0.23 x^{0.69}$ 与 $0.17 x^{0.68}$）。
- **三重稳健性与零对照检验**：
  1. **未训练随机网络零对照（Fig. 4）**：3 个随机种子下语言与视觉均仅产生 0–40 个随机匹配，完全没有随规模增长的趋势。
  2. **输入位置打乱零对照（App. C.3, Fig. 26）**：保留已训练模型各神经元的真实边际激活分布但随机打乱一个模型的对齐位置，匹配数坍缩至 ~20–100 且彻底丧失幂律趋势。
  3. **互 Top-**$k$ **消融（App. C.2, Fig. 25）**：令 $k \in \{1, 2, 5, 10\}$，Pythia–OPT 的指数维持在 $0.68, 0.75, 0.78, 0.71$，Diffusion–OpenCLIP 维持在 $0.63, 0.61, 0.64, 0.56$——正如理论预言，放松阈值 $\tau$ 仅增大前因子 $c$，不改亚线性标度指数 $1/\beta$。
- **剥离训练 Token 暴露混淆（App. C.4, Table 4）**：在 Pythia 两个独立随机种子（14M、31M、70M、160M、410M，神经元数 3,072 至 98,304）的 7 个相同训练步检查点（0 至 143K 步，即 0 至 300B tokens）上固定 token 暴露拟合规模幂律：0 步（$\alpha=0.14, R^2=0.26$）无标度；1K 步（2B tokens）短暂过冲至 $\alpha=1.11$；自 **25K 步（~50B tokens）起直至 143K 步（300B tokens）**，幂律指数精准锁定在 $\alpha = 0.69 \to 0.69 \to 0.69 \to 0.68$**（**$R^2 = 0.99$**）**，而在固定模型规模下继续增加训练步数并不产生类似幂律——确证这是真正的**模型规模标度律**。
#### 2. 合成仿真与多模态实证全面验证「神经元极化效应」（§5.1, Fig. 6, App. D.7, E.1–E.2, H）

- **合成特征打包仿真（App. D.7, Fig. 27）**：在 $N \in \{2^{10}, \dots, 2^{17}\}$ 与 $\beta \in \{1.5, 1.75, 2, 2.25, 2.5, 3\}$ 上按最优隔离剖面生成两独立合成网络并直接跑真实的 Pearson 互最近邻匹配，经验斜率与理论预言的 $N^{1/\beta}$（Rosetta 计数）、$N^{(\beta-1)/\beta}$（Rosetta 均值隔离度）和 $N^{(1-\beta)/\beta}$（非 Rosetta 均值隔离度）全部吻合，且在超参数大范围扫描（$\kappa \in [2^{-1}, 2^5], \gamma \in [4, 32], M \in [10^3, 10^5]$）中斜率偏差均在 $\epsilon \approx 0.05$ 以内。
- **语言模型词表空间选择性（§5.1 Fig. 6a, App. E.1 Fig. 28）**：计算每个 MLP 神经元输出权重 $W_{\text{out}}^u$ 与词表反嵌入 $W_U[v]$ 余弦相似度的超额峰度（excess kurtosis，高值代表能量高度集中于少数词元）。在 Pythia、OPT 与 Qwen-2.5 三个家族中，Rosetta 群体的均值超额峰度均随规模显著攀升（如 Pythia 与 OPT 升至 ~15–20，Qwen-2.5 升至 ~12），而非 Rosetta 群体始终停留在接近 0 的底部。
- **视觉模型 VLM-as-a-Judge 单义率（§5.1 Fig. 6b, App. H Figs. 38–39, Table 7）**：向 GPT-5.4 展示每个神经元的 top-20 激活图像、激活热图与叠加图，在 5 组互斥的 100 神经元子集上判定单义性。先通过留出预测任务（从 5 正 5 负共 10 张未见原图中预测激活图像）验证裁判可靠性，GPT-5.4 取得 **Accuracy** $0.792 \pm 0.032$**、Precision** $0.865 \pm 0.042$**、Recall** $0.698 \pm 0.038$**、F1** $0.764 \pm 0.037$（远超随机基线 F1 $0.487$，Table 7）；敏感性检验显示 $k \in \{2..50\}$ 中 Rosetta 与非 Rosetta 差距稳定且在 $k=20$ 收敛（Fig. 38）。跨 OpenCLIP、DINOv2 与 Diffusion 三个家族，**Rosetta 单义率随规模单调上升（如 OpenCLIP 从 ~0.35 升至 ~0.55+），而非 Rosetta 单义率反而随规模下降（向 ~0.15 以下走低）**。
- **跨模态统一代理：前激活超额峰度（App. E.2, Fig. 29）**：采用 Gurnee et al. (2024) 提出的前激活超额峰度同时评测 Pythia 与 OpenCLIP，两者均呈现 Rosetta 峰度随规模爬升、非 Rosetta 持平近零或微降的极化剪刀差。
#### 3. 因果重要性、领域专业化与单神经元近 Oracle 数据筛选（§5.2–§5.3, Fig. 7, Tables 1, 5–6, App. E.3–E.5, F）

- **零消融验证头部因果重要性（App. E.3, Fig. 30）**：在 Pythia-160M 上将 2,672 个 Rosetta 神经元（仅占 36,864 个 MLP 神经元的 **7.25%**）激活置零，The Pile 验证集 PPL 从 **12.47 飙升至 103.80**；而按相同层分布随机置零等量非 Rosetta 神经元，PPL 仅小幅升至 $15.75 \pm 0.12$。
- **领域专业化迁移（§5.2 Fig. 7, App. E.4 Figs. 31–32, Table 5）**：将 The Pile 22 个子集归为 5 类（Code 11.95%、Math 3.17%、Formal/scientific 46.44%、General prose 34.30%、Conversational 4.15%），计算各规模 Rosetta 神经元 top-20 激活相对语料占比的归一化激发率。在训练数据配比完全一致的 Pythia（160M–12B）与 Qwen-2.5（1.5B–32B）中，Rosetta 神经元随规模持续向 **Code 与 Math** 富集（归一化激发率突破 $1.5\times\text{--}2.0\times$ 语料基线），而 General Prose 与 Conversational 持续回落；相比之下，随机采样的 1,000 个非 Rosetta 神经元（3 次重复）毫无系统性专业化迁移。这与定性观察（Fig. 1D：OPT-125M 复数代词 $\to$ OPT-6.7B 历史时期 $\to$ OPT-30B 有机化学）及前沿 $r_\tau(N)$ 向稀有专业特征扩张的理论预言完全一致。
- **单神经元数据筛选实战（§5.3 Table 1, App. F Table 6）**：在包含 6 种编程语言的 CodeSearchNet 上以 JavaScript（58,025 函数，16M GPT-2 tokens，占池子约 6%）为目标领域，提前仅用 The Pile 标注从 Pythia-6.9B 第 16 层各选 1 个 JavaScript 相关的 Rosetta 神经元（**L16/U11168**）与同层非 Rosetta 神经元（**L16/U12873**），按函数平均激活选出 16M tokens 后对 GPT2-1.5B 做 rank-1 LoRA 继续预训练（1 epoch，3 次独立运行）：
  - **Base Model（无继续预训练）**：JS 测试集 PPL = **6.73**；
  - **Random**：F1 = 0.06，PPL = $3.59 \pm 0.07$；
  - **Non-Rosetta（L16/U12873）**：F1 = 0.09，PPL = $3.23 \pm 0.07$（定性检查发现其混杂触发 PHP 等其他 Web 语言）；
  - **DSIR（有监督 n-gram 重要性重加权，Table 6）**：F1 = 0.83；
  - **Zero-shot Prompting（Pythia-6.9B 全 32 层）**：F1 = 0.98，吞吐 89.0 doc/s；
  - **单 Rosetta 神经元（L16/U11168，无目标域样本）**：**F1 = 0.98**，PPL = $3.02 \pm 0.05$（几乎追平 Oracle F1 = 1.00 的 $3.01 \pm 0.04$），且因只需前向计算到第 16/32 层，吞吐达 **178.8 doc/s（提速 2.01×）**！
#### 4. 跨深度非退化、数据分布稳健性与 DINOv3 反例（App. E.5, G, I.1）

- **深度分布（Figs. 33–34）**：Rosetta 神经元遍布全部 12 个归一化深度桶，不同规模间无单一固定层位退化。
- **数据稳健性（Figs. 35–37）**：视觉匹配在 50,000 张图处完全收敛；用扩散生成图替代真实 ImageNet 验证集匹配 OpenCLIP–DINOv2，回收约 **93%** 的 Rosetta 数量且 Jaccard 重叠约 **0.8**。
- **DINOv3 反例（App. I.1, Fig. 40）**：DINOv3 在相同判别-扩散匹配中不再呈现单调 Rosetta 缩放律。作者指出 DINOv3 加入了迫使中间表征对齐早期训练统计量的额外正则约束，直接改变了单神经元特征隔离格局——这一「信息量极高的失败案例」说明 Rosetta 缩放律依赖训练目标与表征正则化条件。
### 假设与局限性

1. **仅覆盖坐标轴对齐的单神经元结构**：Rosetta 匹配天然受限于标准基（MLP 通道）上的单神经元对应，无法捕捉旋转不变子空间、多神经元协同电路（circuits）或注意力头（attention heads）。因此 $|R|$ 只是跨模型共享计算的「可追踪子集」而非全部（§6）。
2. **静态最优容量分配模型缺少优化动力学与特征相关性**：Appendix D 的解析推导依赖若干强理想化假设——特征二阶矩对角无相关（Eq. 36）、高斯信号与噪声信道（Eq. 49）、尾特征各向同性随机打包（Eq. 61），以及直接求解静态最优分配而非从 SGD/Adam 梯度动力学推导。它也尚无法定量刻画为何 DINOv3 的中间表征统计约束会破坏该分配前沿。
3. **单义性度量受代理指标与语义粒度制约**：正如 App. I.2 坦承，真实网络中没有 ground-truth 特征基，单义性判断高度依赖所选语义粒度（如「哺乳动物」vs.「猫/狗」），词表峰度、前激活峰度与 GPT-5.4 VLM 判定（留出预测误差约 20%，Table 7）只能提供群体级相对趋势的代理证据。
4. **因果消融、下游应用与后训练覆盖面尚有限**：因果零消融仅在 Pythia-160M 上验证（App. E.3），未追踪 1B–30B 大模型上随着 Rosetta 占比按 $N^{1/\beta-1}$ 萎缩，消融全部 Rosetta 神经元的边际 PPL 冲击是增强还是减弱；单神经元数据筛选仅展示了 JavaScript 单个案例；语言实验全部采用未经过 SFT/RLHF 后训练的基座模型（App. C.1），后训练对极化结构的重塑仍是空白。
### 和我的研究有什么关系

D26 几乎直击专题页 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) 的心脏，并与论文库中多篇锚点与核心文献形成极高密度的精确对话：

1. **与 D04（Elhage et al. 2022）、D18（Liu, Liu & Gore 2025）及 D19（Guo, Liu & Gore 2026）的直接接力**：
  - **D04** 用玩具模型揭示了有限维度下「隔离单义 vs. 叠加多义 vs. 忽略特征」的三相权衡；**D18** 在更广的理论与缩放框架中证明，在持续叠加态下表征干扰按 $1/m$ 缩放并直接支配损失缩放律（D26 在 §4.3 与 App. D.1 明确援引 Liu et al. 2025 作为永续叠加 $A(N) = \Omega(N) > N$ 的理论前提）；**D19** 进一步刻画了叠加态随容量与特征稀疏度演化的涌现相变。
  - **D26 的决定性跃迁**：将上述玩具模型与理论预言首次在 **30B 真实预训练大模型与 5B 视觉模型**上用跨模型可观测量（Rosetta Neurons）落地，并用极为优雅的 Shannon–Hartley 容量分配模型推导出可定量检验的**微观分化律**：头部特征进入纯化通道（$\bar{s}_{\text{Rosetta}} \propto N^{(\beta-1)/\beta}$），长尾特征反而陷入更拥挤的多义背景（$\bar{s}_{\text{tail}} \propto N^{1/\beta}/A(N) \to 0$）。这把 D18/D19 的「全局叠加干扰」细化为了「**头部去叠加纯化 + 尾部深化叠加**」的双种群结构！
2. **与 D17（Gurnee et al. 2023）的实证与机理互证**：
  - **D17（Finding Neurons in a Haystack）**利用稀疏探针在 Pythia 家族（70M–6.9B）上发现了「特征分裂（feature splitting）」、上下文专一神经元以及随规模涌现的细粒度概念单元。
  - **D26** 从完全无监督的跨模型匹配出发，不仅复现了 Pythia 随规模从泛化词法向 Code/Math 等专业领域迁移的规律（Fig. 7），而且其前沿公式 $r_\tau(N) \propto N^{1/\beta}$ 给出了 D17 特征分裂与专业化涌现的精确标度解释：每个特征在特征重要性谱中处于固定排序 $r$，唯有当模型神经元数 $N$ 足够大、使前沿 $r_\tau(N)$ 扫过 $r$ 时，该专业特征才从多义叠加雾霭中「凝结」为可被单神经元（或稀疏探针）清晰捕获的单义单元。
3. **对 F01（柏拉图表征假说, Huh et al. 2024）的锋利分层修正**：
  - **F01** 提出随着规模增大，不同架构、甚至跨模态的神经网络表征在整体相似度（如 CKA / 互最近邻核对齐）上趋同于同一统计现实。
  - **D26 在单神经元粒度上给出了惊人的反直觉修正**：跨模型对齐的「柏拉图单神经元」（Rosetta Neurons）在绝对数量上虽以 $N^{1/\beta}$ 增长，但**在总神经元中的占比却以** $N^{1/\beta - 1} \to 0$ **持续萎缩**！换言之，单神经元层面的柏拉图收敛只发生在越来越纯净、越来越专精的**头部少数精英群体**，而占绝对多数的 $N - R_\tau(N)$ 神经元反而越来越陷入模型特异的随机尾打包叠加中。
4. **与 D05/D06（J-space）及 G28（Doimo et al. 2022）的架构性整合**：
  - **与 D05/D06（J-space）的对话**：如何调和 F01「表征空间整体越来越像」与 D26「单神经元匹配占比越来越小」的表观张力？答案正在于 **J-space（D05/D06）所强调的旋转不变表征几何 vs. 坐标轴对齐基**之别！D26 的 App. D.6 明确指出，尾特征 $r > r_\tau(N)$ 并非没有被不同模型共同学到，而是被以不同随机正交方向打包进了 $N - R_\tau(N)$ 个多义神经元中——因此在单神经元坐标轴上互不匹配，但在高维线性子空间或 J-space 几何度量下仍可能高度同构！
  - **与 G28（Doimo et al. 2022）构成专题页的完整两极相图**：
    - 当数据有效特征维度有限且网络足够宽以至于跨过零误差插值门槛（**G28，CIFAR-10/100 宽 CNN**）：多余宽度无新特征可学，在权重衰减下用来**复制已有特征（克隆冗余）**，通过隐式集成以 $W^{-1/2}$ 降方差；
    - 当数据特征谱长尾无穷、网络始终处于永续叠加区 $A(N) > N$（**D26，30B LLM & 5B ViT；以及 G28 自己发现的 ImageNet ResNet50-4 负例**）：多余宽度几乎全部用于吸收新的长尾叠加特征，只把极少比例的头部特征以亚线性 $N^{1/\beta}$ 提纯为跨模型共享的单义 Rosetta 神经元并引发**神经元极化效应**！
### 延伸思考

- **【原论文结论】**在最大 30B 语言与 5B 视觉模型上，跨模型共享 Rosetta 神经元数量遵循亚线性幂律 $|R| \propto N^\alpha$（$\alpha \approx 0.5\text{--}0.7, R^2 \approx 0.99$），绝对数增长而占比下降；Rosetta 群体随规模变得更单义、更偏向 Code/Math 等专业领域且在 Pythia-160M 上具备不成比例的因果重要性（7.25% 置零致 PPL $12.47 \to 103.80$），而非 Rosetta 主体停留在低选择性叠加背景；幂律特征谱与线性隔离预算解析推导出 $\alpha = 1/\beta$ 与极化分化；DINOv3 的中间表征约束会破坏该标度律。
- **【我们的推测 1】用「有效指数** $\beta_{\text{eff}} = 1/\alpha$**」反演不同模态与语料的内禀特征谱陡峭度**：根据 Proposition 1，实测 Rosetta 标度指数 $\alpha \approx 0.5\text{--}0.7$ 直接对应特征重要性谱指数 $\beta = 1/\alpha \approx 1.43\text{--}2.0$（例如 Pythia–OPT $\alpha = 0.68 \implies \beta \approx 1.47$，Diffusion–Pixio $\alpha = 0.49 \implies \beta \approx 2.04$）！这一数值区间惊人地落在语言/视觉数据谱缩放律（Michaud et al. 2023; Bahri et al. 2024）的典型幂律区间内。一个极具检验价值的预测是：若用同一个模型家族在两个不同幂律谱指数 $\beta_1 < \beta_2$ 的合成语料（或不同任务熵的 HMM 混合）上从零预训练两个独立种子，其 Rosetta 标度指数 $\alpha$ 是否精确按 $1/\beta$ 移动？
- **【我们的推测 2】在 SAE 潜特征空间重做 Rosetta 匹配：能否从亚线性** $N^{1/\beta}$ **恢复到线性/超线性「柏拉图收敛」？**：D26 仅在 MLP 原生神经元坐标上做互最近邻匹配，因此受限于叠加瓶颈而呈 $N^{1/\beta}$ 收缩。如果在匹配尺度的两个大模型同一深度上各自训练过完备稀疏自编码器（SAE，字典大小 $M \gg N$），再对 SAE 潜特征做跨模型互最近邻匹配，按照 D26 的随机尾打包机制（App. D.6），一旦 SAE 把多义叠加背景解开到无干扰的过完备基上，「Rosetta SAE 特征」的标度指数理应显著高于单神经元的 $1/\beta$、逼近 $A(N)$ 的增长率——这将直接把 D26、F01（柏拉图表征假说）与 D05/D06（J-space 子空间收敛）在实验上彻底贯通！
- **【我们的推测 3】DINOv3 反例与「过拟合冗余（G28）vs. 极化涌现（D26）」的正则化调控旋钮**：DINOv3 通过约束中间表征匹配早期训练统计量破坏了 Rosetta 幂律（App. I.1），而 G28 证明去掉权重衰减会破坏克隆去相关（Fig. 6）。两者的共同启示是：**显式正则化与训练目标直接决定了容量分配的几何形态**——权重衰减（G28）在饱和区推动等权去相关克隆，而在永续叠加区（D26）标准预训练推动特权基上的单义极化，强制统计锚定（DINOv3）则阻断了特征沿特权坐标轴的自由纯化。
### 阅读指引

- **快速抓核心（15 分钟）**：先读 Abstract、Fig. 1（总览通用性、选择性、专业化三轴）、§4.2 Fig. 3（语言与视觉亚线性幂律）、§4.3 Fig. 5（前沿分区与极化直觉）与 §5.1 Fig. 6（极化实证）。
- **深度抠理论与严谨性（45 分钟）**：完整精读 **Appendix D（pp. 29–39）**——这是全篇含金量最高的数学部分，从线性叠加信噪比（Eq. 47）到高斯信道对数效用（Eq. 52）、线性预算（Eq. 55）、变分前沿解与极化率（Eqs. 15–33）、随机尾打包跨模型相关公式（Eq. 63）以及合成验证（Fig. 27）环环相扣；再配合阅读 App. C.4（Table 4 固定 token 暴露控制）、App. E.3（Fig. 30 零消融）、App. F（Table 6 单神经元 vs. DSIR / 零样本提示）与 App. I.1（Fig. 40 DINOv3 失败案例）。
- **避坑提示**：注意本文标度律的横轴是匹配模型对的**平均总 MLP 神经元数** $x$（而非总参数量），且语言模型仅涵盖未做后训练的基座权重；此外，单义性与多义性在真实模型中均通过代理指标（词表峰度、前激活峰度、GPT-5.4 VLM 判定）衡量，应理解为相对群体分化趋势而非绝对单义比例。
### 中英术语表

| 英文术语 | 中文译名 | 本文中的具体含义 |
|---|---|---|
| Rosetta Neurons | Rosetta 神经元（跨模型共享神经元） | 在独立训练的不同模型之间通过对齐输入上的 Pearson 相关互最近邻匹配识别出的共享 MLP 神经元 |
| Neuron Polarization Effect | 神经元极化效应 | 随模型规模增大，Rosetta 神经元愈发单义与高选择性，而非 Rosetta 主体停留在低选择性叠加背景的双向分化现象 |
| Isolation score ($s_r$) | 特征隔离度（信号干扰比） | 特征 $r$ 在其最专用神经元坐标 $c(r)$ 上的信号方差与其余特征干扰加噪声底方差之比（Eq. 47） |
| Persistent superposition regime | 永续叠加态 | 随模型规模增大，活跃潜特征数 $A(N) = \Omega(N) > N$ 始终超过神经元坐标数的运行区间 |
| Rosetta frontier ($r_\tau(N)$) | Rosetta 可检测前沿 | 满足最优隔离度 $s^\star(r_\tau; N) = \tau$ 的临界特征排序，按 $\Theta(N^{1/\beta})$ 向长尾推进 |
| Random tail packing | 随机尾特征打包 | 独立训练模型在 $L_r$ 维未解析尾特征空间中以近似独立、各向同性方向混合干扰的理论近似（App. D.6） |
| Shared byte boundaries | 共享字节边界 | 在 UTF-8 字节空间取不同分词器边界交集形成的分词器无关对齐跨度（App. B.4） |
| Vocabulary-space excess kurtosis | 词表空间超额峰度 | MLP 神经元输出权重 $W_{\text{out}}^u$ 与所有词元反嵌入余弦相似度的超额峰度，度量输出侧选择性 |
| Pre-activation excess kurtosis | 前激活超额峰度 | 神经元激活前数值分布的超额峰度，作为横跨语言与视觉模型的统一选择性代理指标（App. E.2） |
| VLM-as-a-Judge | 视觉语言模型裁判 | 向 GPT-5.4 输入单个视觉神经元的 top-20 激活图与热图以判定其单义性的评测协议（App. H） |
