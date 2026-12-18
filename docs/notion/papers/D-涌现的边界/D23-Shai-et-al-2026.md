# D23｜Shai et al. 2026｜Transformers learn factored representations｜Transformer 学习因子化表征

> Notion 原页：https://www.notion.so/43a51f3253a981e298b4d813f447ce82

> 🧭 **核心问题：**仅通过标准下一 token 预测预训练、面对未切分的单一整数 token 流，Transformer 能否自动把世界分解为多个潜在因子并编码在残差流的正交子空间中？这种因子化仅仅是容量受限时的权宜之计，还是架构固有的归纳偏置？
> *Core Question: Trained solely via next-token prediction on an undifferentiated stream of integer tokens, do transformers automatically decompose the world into latent factors in orthogonal subspaces of the residual stream—and is this factoring merely a capacity-saving trick or a genuine inductive bias?*

### 基本信息

- **英文标题**：Transformers learn factored representations
- **中文标题**：Transformer 学习因子化表征
- **作者**：Adam Shai, Loren Amdahl-Culleton, Casper L. Christensen, Henry R. Bigelow, Fernando E. Rosas, Alexander B. Boyd, Eric A. Alt, Kyle J. Ray, Paul M. Riechers（Simplex / Astera Institute, University of Sussex, Imperial College London, University of Oxford, BITS）
- **年份**：2026
- **会议或期刊**：ICML 2026, Proceedings of Machine Learning Research (PMLR), Vol. 306
- **发表状态**：已正式发表（ICML 2026）
- **DOI / arXiv**：`arXiv:2602.02385` ｜ PMLR v306 (`shai26a`)
- **原文链接**：[PMLR v306 官方页面](https://proceedings.mlr.press/v306/shai26a.html) ｜ [arXiv 2602.02385](https://arxiv.org/abs/2602.02385)
- **代码 / 项目主页**：[GitHub: Astera-org/factored-reps](https://github.com/Astera-org/factored-reps)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF（ICML 2026 PMLR v306 正式版，31 页）生成；已附双语精读 PDF 与原版 PDF。
> 📎 *pdf: `D23-shai-2026-factored-representations-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>原文 PDF · Original Paper (PMLR v306, 31 pp.)</b></summary>

> 📎 *pdf: `D23-shai-2026-factored-representations.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question (§1–§2, pp. 1–2)

**中文：**
物理世界由彼此相对独立的部件（物体、智能体、子过程）构成，但 Transformer 在预训练时接收的只是一串毫无显式分解标记的单一整数 token 流。Shai et al. (2024, D03) 曾证明 Transformer 会在残差流中以几何形式编码单个隐马尔可夫过程（HMM）的贝叶斯信念状态。本文进一步追问：当数据生成过程本身由多个潜在部件（factors）复合而成、且所有部件的子 token 被打包成一个不透明的观测整数 token 时，Transformer 会如何组织其内部表征？

数学上存在两种截然不同的合法表征：（1）**联合表征（joint representation）**：在所有因子的张量积空间中追踪完整联合预测向量，永远无损，但维度随因子数 $N$ 呈指数增长 $\prod_n d_n - 1$；（2）**因子化表征（factored representation）**：将各因子的局部预测向量编码在彼此正交的低维子空间直和中，维度仅呈线性增长 $\sum_n (d_n - 1)$，在因子条件独立时无损，但一旦存在跨因子不可分解相关性就会牺牲预测保真度。本文旨在建立可证伪的几何预测，并区分“因子化作为最优解”与“因子化作为归纳偏置”。

**English:**
The world is composed of parts, yet transformers observe only an undifferentiated stream of integer tokens. Building on Shai et al. (2024, D03)—which showed that transformers encode Bayesian belief-state geometry for a single HMM—this paper asks how transformers represent a data-generating process composed of multiple latent factors whose subtokens are fused into opaque integer tokens.

Two mathematically natural representations compete: (1) a **joint representation** in the tensor product of factor spaces, always lossless but scaling exponentially in dimension $\prod_n d_n - 1$; and (2) a **factored representation** in a direct sum of orthogonal subspaces, scaling linearly as $\sum_n (d_n - 1)$, lossless under conditional independence but lossy when cross-factor correlations persist. The authors derive falsifiable geometric predictions to adjudicate between them and distinguish factoring-as-optimality from factoring-as-inductive-bias.

#### 02. 核心方法 / Method (§2–§3, App. A, F–H, pp. 2–5, 12–15, 25–31)

**中文：**

1. **广义隐马尔可夫模型（GHMM）与条件独立分解（§2.1–§2.4，附录 A）**：将任意序列分布建模为 GHMM $\mathcal{M} = (\mathcal{X}, \mathcal{S}, \eta^{(\emptyset)}, (T^{(x)}))$，包含经典 HMM 与名义量子 HMM（如 Bloch Walk）。若每个 token 的线性转移算子可写成张量积 $T^{(x)} = \bigotimes_{n=1}^N T_n^{(x)}$（定义 2.1），则称其条件独立。命题 2.2 证明：乘积态在条件独立更新下封闭，始终停留在联合空间内的弯曲低维乘积态子流形（Segre 簇）上。定理 2.3（附录 A.4–A.5）进一步构造了显式无损线性投影（广义偏迹复合正交嵌入 $\iota_n$），把乘积态映射为正交子空间直和 $\eta_{\text{FWH}} = \bigoplus_{n=1}^N \eta_n$，实现从 $\prod_n d_n - 1$ 到 $\sum_n (d_n - 1)$ 的指数级降维。
2. **因子化世界假说（FWH, §2.5–§2.6）**：提出三项可检验预测——（a）有效维度集中于 $\sum_n(d_n - 1)$ 而非 $\prod_n d_n - 1$；（b）组织为 $N$ 个彼此正交的子空间；（c）即使模型容量足以容纳联合表征，甚至当数据不满足条件独立导致因子化有损时，模型仍优先选择因子化。
3. **三档压力测试与几何分析工具（§3，附录 F–H）**：以 3 个 Mess3（3 态 HMM，3 字符）+ 2 个 Bloch Walk（3 维 GHMM，4 字符）合成 5 因子系统，将 5 元子 token 笛卡尔积映射为单一整数词表（$|\mathcal{X}| = 3^3 \times 4^2 + 1 = 433$，含 BOS）。联合空间需 $3^5 - 1 = 242$ 维（95% CEV 需 135 维），因子化仅需 $5 \times 2 = 10$ 维。设计三类机制：（i）完全独立；（ii）有向无环依赖链（仍保持张量积结构）；（iii）噪声信道破缺（以概率 $\varepsilon \in [0, 0.5]$ 均匀随机替换观测 token，使信念偏离乘积态流形）。在 4 层 GPT-2 风格 Transformer（主实验 $d_{\text{model}} = 120$，无权重衰减，对照组扩至 $d_{\text{model}} = 480$ 及 $L = 33, 101$ 与 RNN/LSTM）上，采用 PCA 累计解释方差（$k_{0.95}^*$）、SVD 线性回归、vary-one 分析及子空间重叠度 $\mathrm{overlap}(A,B) = \frac{1}{d_{\min}}\mathrm{Tr}(P_A P_B)$ 进行定量检验。
**English:**

1. **GHMM Formalism & Lossless Linear Projection (§2.1–§2.4, App. A)**: Sequence distributions are formalized as GHMMs $\mathcal{M} = (\mathcal{X}, \mathcal{S}, \eta^{(\emptyset)}, (T^{(x)}))$, encompassing classical HMMs and nominally quantum GHMMs (Bloch Walk). Under conditional independence $T^{(x)} = \bigotimes_{n=1}^N T_n^{(x)}$ (Def. 2.1), Prop. 2.2 proves that product states remain on the curved product-state submanifold (Segre variety). Theorem 2.3 constructs an invertible linear map (generalized partial trace plus orthogonal embeddings $\iota_n$) from this submanifold to the direct sum $\eta_{\text{FWH}} = \bigoplus_{n=1}^N \eta_n$, yielding exponential dimension reduction from $\prod_n d_n - 1$ to $\sum_n (d_n - 1)$.
2. **Factored World Hypothesis (FWH, §2.5–§2.6)**: Predicts (a) activations concentrate in $\sum_n(d_n - 1)$ dimensions, (b) organized into $N$ orthogonal subspaces, and (c) this preference holds even with excess capacity or when factoring is provably lossy.
3. **Three Experimental Regimes & Geometric Diagnostics (§3, App. F–H)**: Five 3D factors—three Mess3 (ternary) and two Bloch Walk (quaternary)—are combined via Cartesian product into opaque integer tokens ($|\mathcal{X}| = 433$ incl. BOS). Joint space requires 242D (135D at 95% CEV); factored space requires 10D. Three regimes test FWH: (i) independent factors, (ii) a feed-forward dependency chain preserving tensor-product transitions, and (iii) an indecomposable noisy channel replacing tokens uniformly with probability $\varepsilon \in [0, 0.5]$. On 4-layer GPT-2 transformers ($d_{\text{model}} = 120$, no weight decay; controls up to $d_{\text{model}} = 480$, $L = 33, 101$, plus RNNs/LSTMs), activations are analyzed via PCA cumulative explained variance ($k_{0.95}^*$), SVD linear regression, vary-one PCA, and principal-angle subspace overlap $\mathrm{overlap}(A,B) = \frac{1}{d_{\min}}\mathrm{Tr}(P_A P_B)$.
#### 03. 关键证据 / Key Evidence (§4.1–§4.3, App. D, pp. 5–8, 22–26)

**中文：**

1. **独立因子：维度塌缩与正交子空间（§4.1，图 2–3）**：残差流线性回归高精度复现全部 5 个因子的信念几何（RMSE 随交叉熵损失单调下降，图 9）。95% CEV 有效维度从初始化时的约 100 维迅速塌缩并稳定在**11 维**（紧贴因子化预测 10 维，彻底排除联合预测的 135/242 维）；即使将 $d_{\text{model}}$ 扩大到 480（远超 242 维联合需求）或将上下文增至 $L = 33, 101$，结论依然不变（图 11）。Vary-one 分析显示单因子有效维度之和降至 14（接近并集维度 12），全部 10 对因子在前 2 个主成分上的归一化子空间重叠度显著趋近于 0（图 3b）。
2. **有向依赖链（条件独立但不独立，§4.2，图 10）**：当每个因子动态受制于上游因子子 token 输出（表 2）时，跨因子存在显著协方差，但观测到 token 后条件独立。Transformer 同样将 95% CEV 维度塌缩至 10 维并线性重构全部 5 个因子几何。
3. **噪声信道破缺：因子化解作为强归纳偏置吸引子（§4.3，图 4、图 13）**：当 $\varepsilon > 0$ 时，观测者不知当前 token 是否被篡改，贝叶斯后验将各因子信念纠缠在一起、推离乘积态流形，造成“因子化 vs 联合”之间可度量的损失缺口（图 8）。然而实验惊人地发现：**无论** $\varepsilon$ **取何值（最高至 0.5），Transformer 都在训练前数百步内率先塌缩到约 10 维的有损因子化表征**，并在此“表征吸引子”停留，直到后期在持续损失梯度压迫下才缓慢展开更高维度以夺回预测精度（图 4b）。
**English:**

1. **Independent Factors: Dimensional Collapse & Orthogonality (§4.1, Figs. 2–3)**: Linear probes recover all 5 factor geometries with monotonically falling RMSE (Fig. 9). Effective dimension at 95% CEV collapses from ~100 at init to **11** (matching factored 10D, ruling out joint 135D/242D), even when $d_{\text{model}} = 480$ (exceeding 242D) or $L = 33, 101$ (Fig. 11). Vary-one dimensionality sums to 14 vs. union 12, and pairwise subspace overlap drops sharply toward 0 in the first two PCs across all 10 factor pairs (Fig. 3b).
2. **Conditionally Independent Dependency Chain (§4.2, Fig. 10)**: When each factor's dynamics depend on preceding factors' subtokens (Table 2), cross-factor covariance exists yet conditional independence holds. Transformers still collapse 95% CEV to 10D and linearly recover all 5 belief geometries.
3. **Noisy Channel: Factoring as a Representational Attractor (§4.3, Figs. 4, 13)**: For $\varepsilon > 0$, unknown token corruption entangles beliefs off the product-state manifold, imposing a loss penalty on factoring (Fig. 8). Strikingly, **across all** $\varepsilon$ **up to 0.5, transformers first collapse to the ~10D lossy factored representation within hundreds of steps**, dwell in this attractor, and expand into higher dimensions only later under sustained loss-gradient pressure (Fig. 4b).
#### 04. 进一步发现 / Further Findings (§4.1, §4.4, §5, App. D.4, D.6)

**中文：**

1. **因子化从 Token 嵌入层即已启动（§4.1、附录 D.6，图 14）**：尽管输入只是 0–431 的无结构整数 ID，训练至 500k 步后，词嵌入矩阵本身就自发呈现出极低有效秩——仅有约**12 个**非可忽略奇异值，对应 5 个因子的子 token 单纯形直和（3 个 Mess3 的 2-单纯形与 2 个 Bloch Walk 的 3-单纯形），相邻主成分对 PC1–2 至 PC11–12 分别按不同因子的子 token 身份切分出晶体结构。说明模型在进入任何 Transformer block 之前就已发现潜在子 token 分解。
2. **循环神经网络（RNN/LSTM）也具因子化倾向（§4.4、附录 D.4，图 12）**：在同样 5 因子独立过程上，2 层 vanilla RNN（$d_{\text{model}} = 32$）同样在 10 维达到约 95% CEV；扩至 $d_{\text{model}} = 64$ 时 CEV 曲线变平滑（约 16 维），LSTM 在 $d_{\text{model}} = 32$ 即显平滑；但即便 RNN 宽度增至 $d_{\text{model}} = 256$（超过联合表征 242 维），其 CEV 曲线仍远靠近因子化而非联合表征。表明因子化偏置并非 Transformer 独有，只是 Transformer 表现得更锐利。
3. **对稀疏自编码器（SAE）与线性表征假说的理论修正（§5）**：每个因子子空间内部是高密度的多维信念流形，其中激活向量的**非正交性**是有意义的（编码预测分布的相似性）；这解释了为何真实 LLM 中存在稠密 SAE 潜变量（Sun et al., 2025），并挑战了“容量足够大时所有概念都应彼此一维正交”的朴素假设。
**English:**

1. **Factorization Begins at the Token Embedding (§4.1, App. D.6, Fig. 14)**: Despite opaque integer token IDs (0–431), the trained token-embedding matrix spontaneously collapses to ~12 non-negligible singular values corresponding to the direct sum of subtoken simplices (three 2-simplices for Mess3 plus two 3-simplices for Bloch Walk), with successive PC pairs (PC1–2 through PC11–12) partitioning tokens by individual factor subtoken identity.
2. **Partial Generalization to RNNs and LSTMs (§4.4, App. D.4, Fig. 12)**: Vanilla RNNs ($d_{\text{model}} = 32$) replicate ~95% CEV at 10 components; larger RNNs ($d_{\text{model}} = 64$, ~16D) and LSTMs ($d_{\text{model}} = 32$) show smoother CEV curves, yet even an RNN with $d_{\text{model}} = 256$ (above the 242D joint requirement) stays far closer to the factored curve than the joint one—suggesting a broader neural preference sharpened in transformers.
3. **Implications for SAEs & Linear Representation (§5)**: Within each orthogonal factor subspace, activations form dense multi-dimensional geometries where **non-orthogonality** purposefully encodes predictive similarity. This helps explain dense SAE latents (Sun et al., 2025) and challenges the assumption that all features become 1D orthogonal given sufficient dimensions.
#### 05. 假设与局限 / Assumptions and Limitations (§3, §4.3, §6, App. H)

**中文：**

1. **小模型与已知合成生成器**：实验仅在小型 Transformer（主实验 4 层 $d_{\text{model}} = 120$，最大 $480$）和人工构造的 5 因子合成 GHMM 上进行；真实大规模自然语言语料中潜在因子数未知、存在强反馈耦合与多尺度嵌套，如何无监督发现这些正交因子子空间仍是开放难题（§6）。
2. **缺乏干预性因果验证**：本文重点验证了表征的几何存在性（PCA CEV、线性回归 RMSE 与子空间正交性），未像后续 D24 那样对单个因子子空间执行反事实激活修补（belief patching）来直接证明因果操控性。
3. **归纳偏置的机理与容量不足区仍未量化**：为什么无权重衰减的 Adam 优化会自动把 Transformer 拉向低维正交因子吸引子？模型甚至在连完整因子化表征都放不下的极小容量下会如何取舍（叠加 vs 丢弃因子）？作者坦言该归纳偏置的精确强度与架构级力学机制尚待建立（§4.3）。
4. **观测假设：单步可见笛卡尔积**：在独立与依赖链实验中，观测 token 与子 token 元组一一对应；一旦存在多对一粗粒化（隐藏某些因子输出），条件独立性即被破坏（这也是 D24 重点补充的方向）。
**English:**

1. **Small Models & Known Synthetic Generators**: Experiments use small 4-layer transformers ($d_{\text{model}}$ up to 480) on synthetic 5-factor GHMMs; unsupervised discovery of factored subspaces in frontier LLMs trained on natural text remains open (§6).
2. **Correlational Geometric Evidence**: The paper establishes dimensionality, linear decodability, and subspace orthogonality, without performing causal counterfactual patching on individual factor subspaces (addressed later in D24).
3. **Unquantified Mechanism of Inductive Bias**: Why Adam without weight decay reliably drives transformers into the factored attractor—and how models behave when capacity is even smaller than the factored dimension—remains an open mechanistic question (§4.3).
4. **Bijective Token Observation**: Factor outputs map one-to-one to observed tokens in the clean regimes; many-to-one coarse-graining breaks conditional independence.
#### 06. 延伸解读 / Research Commentary

**中文：**
D23 是 D03（Shai et al. 2024 信念状态几何）的里程碑式升级，直接回答了我们核心课题“When Does a Relation Become a Representation?”中关于**组合世界分解与维度经济学**的关键一环：

1. **关系何时“应该”且“会被”内化为正交表征？** 定理 2.3 给出了精确的代数判据：当且仅当转移算子满足条件独立张量积结构 $T^{(x)} = \bigotimes_n T_n^{(x)}$ 时，指数级昂贵的联合关系可无损压缩为线性维的正交子空间直和。更惊人的是 §4.3 的发现——即使真实数据因为噪声或隐藏耦合不再严格满足条件独立，Transformer 的优化动力学仍把因子化表征当作**第一站吸引子**，先做近似分解、再慢慢补足跨因子残差！
2. **与梯度内积** $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ **的深层呼应**：为什么词嵌入层都能在 433 个不透明整数 ID 中自发长出 12 维晶体结构（图 14）？因为任何共享同一子 token $z^{(n)}$ 的两个整数 token $x_A, x_B$ 在预测第 $n$ 个因子的未来分布时会产生高度对齐的梯度内积 $\langle\nabla L_{x_A}, \nabla L_{x_B}\rangle > 0$，而不同因子之间的梯度相互抵消、趋于正交——这正是 G26 的 Shared Gradient Discovery 在表示几何上的静态投影！同时，D23 对“子空间间正交、子空间内稠密非正交”的刻画，也为理解 D18/D19 的特征叠加提供了全新的几何底座：真实表征不是一维特征的随机球面堆叠，而是低维信念流形在正交子空间中的模块化拼装。
**English:**
D23 is a landmark extension of D03 (belief-state geometry) that directly illuminates the dimensional economics of "When Does a Relation Become a Representation?":

1. **When Does a Compositional Structure Become Orthogonal Representations?** Theorem 2.3 gives an exact algebraic criterion: conditional-independence tensor factorization $T^{(x)} = \bigotimes_n T_n^{(x)}$ unlocks exponential compression into orthogonal subspaces. Even more remarkably, §4.3 shows that transformers treat the factored solution as an **early-training attractor** even when it is provably lossy—factoring first, and recovering cross-factor correlations only under sustained gradient pressure.
2. **Bridge to** $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$**, G26, and D18/D19**: Why does even the token embedding matrix crystallize into 12 singular values from 433 opaque integer IDs (Fig. 14)? Tokens sharing subtoken $z^{(n)}$ exert strongly aligned gradients on predicting factor $n$, while unrelated factors average out into orthogonal subspaces—the geometric twin of G26's Shared Gradient Discovery. Moreover, D23's picture of "orthogonal across factors, dense and non-orthogonal within each factor" refines D18/D19's superposition view from 1D feature packing to modular multi-dimensional belief manifolds.
</details>

### 一句话结论

本文基于广义隐马尔可夫模型（GHMM）提出“因子化世界假说（FWH）”，证明条件独立的多因子过程可从指数维联合张量积空间无损线性投影至线性维正交子空间直和；实验表明 Transformer 不仅在容量充裕与有向依赖链下自动习得因子化表征（且始于词嵌入层），甚至在噪声破坏条件独立性时仍率先塌缩至有损因子吸引子，揭示了对因子化的内在归纳偏置。

### 这篇论文在回答什么问题

人类能从连续的原始感官流中自然切分出椅子、杯子、他人等离散部件。仅靠标准下一 token 预测（next-token prediction）预训练的 Transformer，面对一串没有任何分解提示的整数 token，能否也自发把世界分解成潜在因子？

具体而言，本文要裁决两种数学上都合法的表征几何：

1. **联合表征（Joint Representation）**：活在所有因子潜空间的张量积中，维度为 $\prod_{n=1}^N d_n - 1$，随部件数量指数爆炸，但对任何跨因子相关性都永远无损。
2. **因子化表征（Factored Representation）**：把每个因子的局部预测向量编码在彼此正交的低维子空间直和中，维度仅为 $\sum_{n=1}^N (d_n - 1)$，随部件数量线性增长，在因子条件独立时无损，但一旦条件独立被破坏就会损失预测精度。
更进一步，如果 Transformer 确实学到了因子化表征，这究竟是因为它“容量不够装不下联合表征”而被迫省维度，还是它天生具备**把世界因子化的归纳偏置（inductive bias）**——即使容量绰绰有余、甚至即使因子化会损害损失，它依然执意先走因子化路线？

### 核心想法与数学方法

#### 1. GHMM 与条件独立转移算子（§2.1–§2.3，附录 A.1–A.3）

任意非马尔可夫序列分布都可用广义隐马尔可夫模型（GHMM）$\mathcal{M} = (\mathcal{X}, \mathcal{S}, \eta^{(\emptyset)}, (T^{(x)})_{x \in \mathcal{X}})$ 描述，其中观测上下文 $x_{1:\ell}$ 诱导的**预测向量（predictive vector）**为最优预测的充分统计量（式 3）：

$$
\eta^{(x_{1:\ell})} := \frac{\eta^{(\emptyset)} T^{(x_1)} \cdots T^{(x_\ell)}}{\eta^{(\emptyset)} T^{(x_1)} \cdots T^{(x_\ell)} \mathbf{1}}
$$

当一个由 $N$ 个部件组成的生成器满足**条件独立性**（定义 2.1，式 4）——即每个观测 token 对应的线性转移算子可分解为各部件算子的张量积：

$$
T^{(x)} = \bigotimes_{n=1}^N T_n^{(x)}
$$

那么**命题 2.2**（式 5）保证乘积态在贝叶斯更新下封闭：

$$
\eta^{(x_{1:\ell})} = \bigotimes_{n=1}^N \eta_n^{(x_{1:\ell})} \implies \eta^{(x_{1:\ell+1})} = \bigotimes_{n=1}^N \eta_n^{(x_{1:\ell+1})}
$$

几何上，所有乘积态构成嵌入在指数维联合空间中的低维弯曲子流形（射影几何中的 Segre 簇），其内禀维数仅为 $\sum_n (d_n - 1)$。

#### 2. 无损线性投影与广义偏迹（定理 2.3，附录 A.4–A.5）

虽然所有乘积态的线性张成仍是满维 $\prod_n d_n$，但**定理 2.3** 指出存在一个显式线性映射（在乘积态子流形上可逆！），通过广义偏迹（generalized partial trace，用各子系统稳态右特征向量 $|1_m\rangle$ 缩并掉其他因子）并复合正交线性嵌入 $\iota_n$，将联合态无损投影到正交子空间直和（式 6、式 17）：

$$
\langle \eta_{\text{FWH}}^{(x_{1:\ell})} | = \langle \eta^{(x_{1:\ell})} | \sum_{n=1}^N \left[ \left(\bigotimes_{m=1}^{n-1} |1_m\rangle\right) \otimes I_n \otimes \left(\bigotimes_{m=n+1}^{N} |1_m\rangle\right) \iota_n \right] \equiv \bigoplus_{n=1}^N \eta_n^{(x_{1:\ell})}
$$

当数据不满足条件独立时，真实联合预测向量会偏离乘积态流形，上述投影不再可逆，丢弃的总相关性可用广义相对熵 $C[\eta] := D(\eta \,\|\, \bigotimes_n \eta_n)$ 精确度量（式 16）。

#### 3. 因子化世界假说（FWH）与正交性检验指标（§2.5–§2.6，附录 F–H）

为了严格检验 FWH 的三项预测（维度、正交性、归纳偏置），作者定义了三套定量工具：

- **有效维度** $k_{0.95}^*$：最后一层残差流（`blocks.3.hook_resid_post`）PCA 累计解释方差达到 95% 所需的主成分数（式 34–35）。
- **Vary-one 维度可加性**：固定其余 4 个因子的子序列、仅变化第 $n$ 个因子并按固定背景去均值，比较单因子有效维度之和 $\sum_n k_{0.95}^{*(n)}$ 与并集维度 $k_{0.95}^{*(\text{all})}$（式 42）。
- **基不变子空间重叠度**：对两个因子候选子空间的正交基 $Q_A, Q_B$，用主夹角余弦平方和定义（式 43）：
$$
\mathrm{overlap}(A, B) = \frac{1}{d_{\min}} \sum_{i=1}^{d_{\min}} \sigma_i^2 = \frac{1}{d_{\min}}\|Q_A^\top Q_B\|_F^2 = \frac{1}{d_{\min}}\mathrm{Tr}(P_A P_B) \in [0, 1]
$$

### 实验设计与关键结果

所有实验均由 5 个 3 维基础因子复合：3 个 Mess3（3 态经典 HMM，3 字符，$\alpha=0.6, x=0.15$）+ 2 个 Bloch Walk（3 维名义量子 GHMM，4 字符，$\alpha=1.0, \beta=3.0$）。5 个子 token 的笛卡尔积映射为单一不透明整数 $x_\ell \in \{0, \dots, 431\}$（加 BOS 共 $|\mathcal{X}|=433$）。联合表征需 $3^5 - 1 = 242$ 维（95% CEV 需 135 维），因子化表征仅需 $5 \times 2 = 10$ 维。主模型为 4 层 3 头 GPT-2 架构（$d_{\text{model}}=120, d_{\text{MLP}}=480, L=8$，Adam，$\text{lr}=5\times 10^{-4}$，无权重衰减）。

1. **完全独立因子（§4.1，图 2–3、图 9、图 11）**：
  - 线性回归高精度恢复全部 5 个因子的信念几何（3 个分形单纯形 + 2 个 Bloch 圆盘），RMSE 与交叉熵损失单调同步下降。
  - 95% CEV 有效维度从初始化约 100 维迅速塌缩并稳定在**11 维**（紧贴因子化理论值 10 维，远低于联合理论值 135/242 维）。
  - 控制实验证实：即便把模型宽度放大到 $d_{\text{model}} = 480$（轻松容纳 242 维联合空间），或把上下文延长至 $L = 33, 101$，模型依然选择 10 维因子化表征（图 11）。
  - 正交性检验：vary-one 单因子维度之和降至 14（并集 12）；全部 10 对因子在前 2 个主成分上的子空间重叠度从随机初始化显著跌向 0（图 3b）。
2. **因子化始于词嵌入矩阵（§4.1，附录 D.6，图 14）**：
  - 训练 500k 步后，词嵌入矩阵本身自发降秩为仅约**12 个**非可忽略奇异值，对应 5 个因子的子 token 单纯形直和；PC1–2 到 PC11–12 逐对按各因子的子 token 身份呈现规则晶体分区。
3. **有向无环依赖链（条件独立但存在状态协方差，§4.2，表 2，图 10）**：
  - 每个因子的转移参数由前序因子输出控制（$T^{(x)} = \bigotimes_n T_n^{(z^{(n)}|z^{(1:n-1)})}$）。Transformer 依然将 95% CEV 塌缩至 10 维并线性重构所有 5 个因子几何。
4. **噪声信道破缺——强归纳偏置的核心证据（§4.3，图 4、图 8、图 13）**：
  - 以概率 $\varepsilon \in \{0, 0.001, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5\}$ 将观测 token 均匀替换为随机 token（式 33）。由于模型不知当前 token 是否出错，后验信念跨因子纠缠，因子化产生可度量的损失惩罚（图 8）。
  - 结果令人震撼（图 4b）：**在所有** $\varepsilon$ **下，Transformer 都在前数百步内先塌缩到 10 维有损因子化表征并驻留其中**，仅在后期持续损失梯度的推力下才逐步展开更高维度。这直接证明因子化解是一个**表征吸引子（representational attractor）**，是架构/优化的内在归纳偏置。
5. **RNN 与 LSTM 对照（§4.4，附录 D.4，图 12）**：
  - 2 层 vanilla RNN 在 $d_{\text{model}}=32$ 时同样在 10 维达约 95% CEV；在 $d_{\text{model}}=64$ 时平滑至约 16 维；即便扩到 $d_{\text{model}}=256$（大于 242 维联合需求），其 CEV 仍明显更贴近因子化而非联合。LSTM 在 $d_{\text{model}}=32$ 即表现平滑。
### 假设与局限性

1. **仅限小模型与已知合成过程**：所有实证均在 4 层小 Transformer 与 5 因子合成 GHMM 上完成，尚未在真实大规模自然语言预训练模型中无监督发现正交因子子空间（§6）。
2. **偏重几何观测而非因果干预**：主要通过 PCA CEV、线性探针与子空间重叠度验证，未执行单因子反事实信念修补（该缺口由同批的 D24 补全）。
3. **归纳偏置的底层优化机制未解**：论文清楚展示了无权重衰减下“先因子化、后展开”的吸引子现象，但尚未给出解释该偏好强度与架构瓶颈的解析理论，也未测试模型宽度小于因子化需求（$d_{\text{model}} < 10$）时的行为（§4.3）。
4. **双射观测假设**：独立与依赖链实验假设观测 token 完整编码所有子 token 元组；若存在多对一隐藏/粗粒化，则破坏条件独立性。
### 和我的研究有什么关系

D23 是 **D03** 锚点下的核心重磅进展（ICML 2026），与我们的核心问题**「When Does a Relation Become a Representation?」**以及 **D24、D18/D19、G25/G26、G01/G06/G08/G10/G11** 高度共振：

1. **为“关系何时变成正交表征”给出精确代数边界与动力学规律**：在复合系统中，关系何时会被模型拆成独立表征？D23 的定理 2.3 指出：**条件独立性（**$T^{(x)} = \bigotimes_n T_n^{(x)}$**）是无损正交分解的充分条件**，能带来从 $\prod d_n$ 到 $\sum d_n$ 的指数级维度红利；而 §4.3 进一步揭示了一个动力学规律——即便条件独立性只近似成立，Transformer 也会**先把它当作正交因子表征来学（吸引子阶段）**，再按需用额外维度修补不可分解的残差相关性。
2. **与核心梯度内积** $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ **及 G26 的几何-动力学对偶**：词嵌入矩阵能从 433 个毫无结构提示的整数 ID 中自发长出 12 维晶体分区（图 14），本质上是因为共享同一子 token $z^{(n)}$ 的不同观测 token 在预测因子 $n$ 的未来序列时具有强正梯度内积 $\langle\nabla L_A, \nabla L_B\rangle > 0$，促使它们的嵌入向量在因子 $n$ 的子空间中聚拢对齐；而不同因子的梯度在统计上近似正交。这与 G26（Shared Gradient Discovery）从梯度侧看到的“先粗共享特征后精细分化”完全互为镜像！
3. **与 D18/D19（叠加相变）的互补与修正**：D18/D19 研究稀疏一维特征在容量受限时的叠加几何；而 D23 在 §5 明确指出，在每个正交因子子空间内部，信念状态是**稠密的多维流形**，向量之间的非正交性并非容量不足的妥协，而是精准编码了未来预测分布的相似性。这提示我们在构建“关系 $\to$ 表征”的统一理论时，必须区分**跨因子正交化**与**因子内流形几何**两个层次。
### 延伸思考

- **[原论文结论]** 在噪声信道破缺（$\varepsilon > 0$）条件下，Transformer 都在前数百步内先塌缩到约 10 维有损因子化表征，再在后期持续梯度压迫下缓慢增加有效维度（§4.3，图 4b）。
- **[我们的推测]** 这种“先低维因子吸引子 $\to$ 后高维保真展开”的两阶段轨迹，极可能源于梯度信噪比（SNR）的阶数差异：单因子边际统计量（一阶/低阶关系）在所有样本中出现频率极高、跨样本梯度内积 $\langle\nabla L_A, \nabla L_B\rangle$ 最强，因此 Adam 在训练早期最快放大这些正交的边际因子子空间；而跨因子的纠缠相关性（高阶联合项）样本稀疏、梯度信噪比低，只有等一阶因子损失降到平台期后，二阶纠缠梯度才主导参数更新。若此推测成立，直接计算训练早期 vs 后期“同因子样本对”与“跨因子样本对”的梯度余弦对齐（即把 G26 的探针搬到 D23 的实验上），应当能精确预测图 4b 中维度从 10 维开始抬升的拐点！
- **[原论文结论]** 因子化在词嵌入层就已出现（约 12 个奇异值，图 14）。
- **[我们的推测]** 这意味着在多属性实体关系任务中，表征的因子化未必需要深层注意力电路，输入嵌入层与解嵌入层的低秩双线性瓶颈可能就是最初的“因子化筛子”。
### 阅读指引

- **核心速读（20 分钟）**：图 1（全文总览与指数降维直觉）、§2.3–§2.6（定义 2.1、命题 2.2、定理 2.3 与 FWH 三预测）、图 2–3（独立因子的 CEV 塌缩与子空间正交性）、图 4（噪声破缺下的因子吸引子，全文最精彩结果）。
- **数学细节**：附录 A.3–A.5（乘积态子流形、广义偏迹与式 17 显式联合到因子线性映射）、附录 B（两因子 SNS 极简解析例子与图 5）。
- **精彩扩展**：附录 D.6 与图 14（词嵌入矩阵 12 维晶体结构）、附录 D.4 与图 12（RNN/LSTM 对比）、附录 H（vary-one 与式 43 主夹角重叠度定义）。
### 中英术语表

| English | 中文 | 说明 |
|---|---|---|
| Factored World Hypothesis (FWH) | 因子化世界假说 | Transformer 具有将激活组织为低维正交子空间直和的内在归纳偏置 |
| Generalized Hidden Markov Model (GHMM) | 广义隐马尔可夫模型 | 包含经典 HMM 与名义量子 HMM（如 Bloch Walk）的通用线性算子序列模型 |
| Predictive Vector | 预测向量 | 给定上下文后关于未来所有 token 的充分统计量 $\eta^{(x_{1:\ell})}$ |
| Product-State Submanifold (Segre Variety) | 乘积态子流形（Segre 簇） | 联合空间中所有张量积态构成的弯曲低维子流形 |
| Generalized Partial Trace | 广义偏迹 | 用右特征向量 $ |
| Direct Sum of Orthogonal Subspaces | 正交子空间直和 | 因子化表征的几何形式 $\bigoplus_n \eta_n$，维度线性增长 $\sum(d_n-1)$ |
| Cumulative Explained Variance (CEV) | 累计解释方差 | PCA 前 $k$ 个主成分解释的方差占比，95% 阈值记为 $k_{0.95}^*$ |
| Vary-One Analysis | 单因子变化分析 | 固定其余因子、仅变化单一因子并去均值以分离候选子空间的方法 |
| Subspace Overlap Metric | 子空间重叠度指标 | 基于主夹角余弦平方和的基不变正交性度量 $\frac{1}{d_{\min}}\mathrm{Tr}(P_A P_B)$ |
| Representational Attractor | 表征吸引子 | 模型在训练早期快速收敛、驻留且仅在持续损失压力下才离开的低维解 |
| Mess3 / Bloch Walk | Mess3 / Bloch Walk 过程 | 本文选用的 3 态经典分形 HMM 与 3 维名义量子 GHMM 基础因子 |
