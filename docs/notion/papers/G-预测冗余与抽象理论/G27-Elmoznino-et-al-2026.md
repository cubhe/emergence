# G27｜Elmoznino et al. 2026｜Defining and Generating Compositional Structure｜定义与生成组合结构

> Notion 原页：https://www.notion.so/43a51f3253a9816bb04fc78d96d49a09

> 🧭 **核心问题**：在不预先规定语义要素或组合规则的前提下，如何对任意单个对象的「内在组合结构（compositional structure）」给出严谨的数学定义，区分真正的层级复用/重组与单纯的随机性、重复性或共享信息，并反向将其作为优化目标生成具有层级组织的字符串与图像？
> *Core Question*: Without prescribing semantic constituents or composition rules in advance, how can we mathematically formalize the intrinsic compositional structure of an arbitrary individual object—separating hierarchical reuse and recombination from mere complexity, repetition, or shared information—and invert this definition to generate compositional strings and images?
>

### 基本信息

- **英文标题**：Defining and Generating Compositional Structure
- **中文标题**：定义与生成组合结构
- **作者**：Eric Elmoznino, Tejas Kasetty, Blaise Agüera y Arcas, Yoshua Bengio, Guillaume Lajoie（Mila / Université de Montréal / Google Paradigms of Intelligence / LawZero）
- **年份**：2026（2026 年 11 月 27 日正式发表）
- **会议或期刊**：*Entropy* 2026, 28(12), 1315
- **发表状态**：**已正式发表**（开放获取 CC BY 4.0，48 页）
- **DOI / arXiv**：`DOI: 10.3390/e28121315` ｜ `arXiv:2610.20922`
- **原文链接**：[MDPI Entropy 正式版](https://www.mdpi.com/1099-4300/28/12/1315) ｜ [arXiv](https://arxiv.org/abs/2610.20922)
- **代码仓库**：[https://github.com/EricElmoznino/defining_and_generating_compositional_structure](https://github.com/EricElmoznino/defining_and_generating_compositional_structure)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF（*Entropy* 2026, 28(12), 1315 开放获取 48 页完整正文及 Appendix A–D）生成；含双语精读 PDF 与英文原文 PDF。
> 📎 *pdf: `G27-elmoznino-2026-defining-compositional-structure-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G27-elmoznino-2026-defining-compositional-structure.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Abstract, Sec. 1 & 2.1, pp. 1–4)*

组合结构（compositional structure）遍布自然与智能系统：原子组成冰晶与分子、分子组成细胞与器官、动机组成乐章、函数库组合成程序。尽管人类一眼就能认出组合性，现有的机器学习与形式语义学定义大多要求**预先给定语义要素、对象槽位或固定组合算子**，从而无法回答更根本的问题：对于任意未知对象，其内在组合结构究竟是什么、有多少、在哪些尺度涌现？作者以「程序与最优代码库」建立直觉（Sec. 2.1）：将程序拆为 $x_a$ 和 $x_b$，分别求各自的最短两段压缩模型（最优函数库 $m_{x_a}, m_{x_b}$）以及整体 $x = [x_a, x_b]$ 的最优函数库 $m_x$。如果 $x_b$ 只是重复使用 $m_{x_a}$，或两者毫无关系（$m_x$ 只是把两个独立库并排放置），那么从 $(m_{x_a}, m_{x_b})$ 构造 $m_x$ 几乎不需要新信息；**唯有当两部分放在一起时，才催生出原本任何单独部分都不值得抽取的新抽象或重构（refactoring）**，真正的「新颖组合结构」才得以涌现。

Compositional structure pervades nature and intelligence—from atoms to organisms, musical motifs to movements, and software modules to programs. Yet existing definitions in machine learning and formal semantics typically presuppose known semantic constituents, object slots, or fixed composition rules, leaving open how to quantify the *intrinsic compositional structure* of an arbitrary object across scales. Using computer programs and optimal libraries as intuition (Sec. 2.1), the authors compare the optimal libraries of parts $m_{x_a}, m_{x_b}$ against that of the whole $m_x$. If $x_b$ merely reuses $m_{x_a}$ or if $x_a$ and $x_b$ are unrelated, describing $m_x$ from $(m_{x_a}, m_{x_b})$ requires negligible new information. *Novel compositional structure* emerges precisely when considering parts together justifies new shared abstractions or refactorings absent from either part alone.

#### 02. 核心方法 / Method *(Sec. 2.2, Def. 1–2, App. A–B, pp. 5–10, 23–26)*

基于前缀柯尔莫哥洛夫复杂度 $K(\cdot)$ 与两段 MDL 编码 $L_m(x) = K(m) + l_m(x)$（式 3），作者先定义对象 $x$ 的**奥卡姆剃刀模型** $m_x := \arg\min_{m \in M^*(x)} K(m)$（式 4–5，对应最小算法充分统计量），将结构信息 $K(m_x)$ 与随机残差 $l_{m_x}(x)$ 剥离。在此基础上提出两大核心定义：（1）**新颖组合结构（Definition 1，式 6–7，p. 7）**：$C(x_a, x_b \to x) := K(m_x \mid m_{x_a}, m_{x_b})$（推广至 $k$ 部分为 $K(m_x \mid m_{x_1}, \dots, m_{x_k})$）；（2）**多尺度组合结构剖面（Definition 2，式 8–9，p. 8）**：沿有根分解树 $T$ 在每个内部节点 $v$ 记录 $C_{T,x}(v)$，构成剖面 $P_T(x)$，清晰区分非组合、平坦（i.i.d.）、层级（音乐/艺术）与开放式（课程/演化）四类签名（Fig. 1）。在实践中，以经验两段 MDL 方案 $f$ 与条件模型压缩方案 $g$ 替代不可计算量（式 10–11，App. A），定义 $C^{f,g} = L_{\text{cond}}^g(m_x^f \mid m_{x_1}^f, \dots, m_{x_k}^f)$，并以 $p=0.75$ 幂平均（式 14–15）聚合各尺度得分作为演化生成奖励。

Building on prefix Kolmogorov complexity $K(\cdot)$ and two-part MDL codes $L_m(x) = K(m) + l_m(x)$ (Eq. 3), the authors define an object's *Occam's razor model* $m_x := \arg\min_{m \in M^*(x)} K(m)$ (Eqs. 4–5), separating structure $K(m_x)$ from random residual $l_{m_x}(x)$. This yields: (1) *Novel compositional structure (Definition 1, Eqs. 6–7, p. 7)*: $C(x_a, x_b \to x) := K(m_x \mid m_{x_a}, m_{x_b})$; and (2) *Compositional structure profile (Definition 2, Eqs. 8–9, p. 8)*: $P_T(x) = (C_{T,x}(v))_{v \in \mathrm{Int}(T)}$ over a rooted tree $T$, distinguishing uncompositional, flat (i.i.d.), hierarchical, and open-ended regimes (Fig. 1). For tractability, an empirical MDL scheme $f$ and conditional coder $g$ yield $C^{f,g} = L_{\text{cond}}^g(m_x^f \mid m_{x_1}^f, \dots, m_{x_k}^f)$ (Eqs. 10–11, App. A), aggregated across scales with a $p=0.75$ power mean (Eqs. 14–15) as a generative reward.

#### 03. 关键证据 / Key Evidence *(Sec. 2.2.4, App. B–C, pp. 10–14, 25–31)*

附录 C（pp. 26–31）给出了四条核心定理与四条推论，系统刻画了新定义的数学性质与「最大分解树」$T_x^{\max} := \arg\max_T S_T(x)$（其中 $S_T(x) = \sum_{v \in \mathrm{Int}(T)} C_{T,x}(v)$）的规范性：**Theorem A1（pp. 26–27）**证明在无平局假设（式 A7）下，$C(x_a, x_b \to x) > 0 \implies I(x_a : x_b) > 0$，但逆命题不成立（共享同一模型 $m$ 时 $I>0$ 而 $C=0$）；**Theorem A2 与 Corollaries A1–A4（pp. 27–30）**证明 $S_T(x) \ge K(m_x) - K(\tau_T, M_{\text{leaf}}) - O(1)$，最大分解树可细化至单比特叶节点且满足 $S_{T_x^{\max}}(x) \ge K(m_x) - K(n) - O(1)$（并可严格大于 $K(m_x)$），而最小完全分解退化为单次合并的平凡树（Cor. A3）、无限制最小分解恒为 0（Cor. A4）；**Theorem A3（p. 30）**证明最大分解具有**递归一致性**（任意子树 $T_v$ 必是 $x_v$ 的最大分解树）；**Theorem A4（pp. 30–31）**证明**二元细化定理**（任何多元树都存在叶序相同的二元细化 $B$ 满足 $S_B(x) \ge S_T(x) - c N_{>2}(T)$）。

Appendix C (pp. 26–31) proves four theorems and four corollaries characterizing $C$ and the conjectured canonical *maximal decomposition* $T_x^{\max} := \arg\max_T S_T(x)$: *Theorem A1 (pp. 26–27)* establishes $C(x_a, x_b \to x) > 0 \implies I(x_a : x_b) > 0$ under a no-tie condition (Eq. A7), while the converse fails ($I > 0$ yet $C = 0$ when $m_{x_a}=m_{x_b}=m_x=m$); *Theorem A2 & Corollaries A1–A4 (pp. 27–30)* prove $S_T(x) \ge K(m_x) - K(\tau_T, M_{\text{leaf}}) - O(1)$, show maximizers refine to single-bit leaves with $S_{T_x^{\max}}(x) \ge K(m_x) - K(n) - O(1)$ (and can strictly exceed $K(m_x)$), whereas minimal decompositions degenerate trivially; *Theorem A3 (p. 30)* proves *recursive consistency* ($S_{T_v}(x_v) = S_{\max}(x_v)$ for every subtree); and *Theorem A4 (pp. 30–31)* proves *binary refinement* ($S_B(x) \ge S_T(x) - c N_{>2}(T)$).

#### 04. 进一步发现 / Further Findings *(Sec. 2.3, Sec. 3, Fig. 2–3, App. D, pp. 14–21, 31–45)*

反向演化生成实验将组合性奖励与仅最大化总结构复杂度 $K(m_x)$ 的「纯结构奖励」严格对照。其一，**组合字符串（Fig. 2，pp. 15–17, 19–20）**：在 $\{0,\dots,7\}^{128}$ 上沿 5 尺度平衡二叉树用扩展 MDL RePair/MR-RePair 文法与规则对齐条件编码，精英遗传算法演化 2000 代（种群 10,000，10 种子），生成出规则数更少、展开更短但**嵌套深度显著更深**的文法，点图呈现密集嵌套副对角线。其二，**组合图像（Fig. 3，pp. 17–21, 38–43）**：在 $\{0,\dots,3\}^{64\times 64\times 3}$ 上沿 3 尺度四叉树用 3 层宽 128 坐标 MLP + 学习曲线 MDL 与**路由子模型微调蒸馏**作函数级条件压缩，NEAT 演化 CPPN（种群 200，600 代，3 种子）。两者 CPPN 节点数与深度相近，但组合性奖励在前 300–450 代显著提升路径数、扇出/扇入与节点复用/组合率（Welch $t$ 检验 $p<0.05$），且最终稳定生成**统一主题与重复母题**的抽象图像，而纯结构奖励退化为割裂的横竖彩条。

Generative optimization benchmarks the compositionality reward against a structure-only baseline maximizing $K(m_x)$: (1) *Strings (Fig. 2, pp. 15–17, 19–20)*: over $\{0,\dots,7\}^{128}$ on a 5-scale binary tree with MDL RePair/MR-RePair grammars and rule-alignment delta coding, an elitist GA (10,000 pop, 2,000 gens, 10 seeds) yields *significantly deeper nested grammars* despite fewer/shorter rules, with dense nested diagonals in dot plots. (2) *Images (Fig. 3, pp. 17–21, 38–43)*: over $\{0,\dots,3\}^{64\times 64\times 3}$ on a 3-scale quadtree with 3-layer width-128 coordinate MLPs and *routed-student distillation fine-tuning*, NEAT-evolved CPPNs (200 pop, 600 gens, 3 seeds) match baseline size/depth while showing greater path counts, fan-out/fan-in, and feature reuse/recombination (Welch's $t$-test $p<0.05$ mostly gens 1–300, up to 450 for fan-out), producing *unified thematic motifs* rather than disjoint bands.

#### 05. 假设与局限 / Assumptions and Limitations *(Sec. 2.2.2, 2.2.4, 4.3, Box 1 & A1, pp. 5, 8–11, 22–27)*

第一，$C$ 依赖奥卡姆剃刀模型 $m_x$ 的唯一性，在多模型码长近似平局时对微小扰动敏感（类似 sophistication 的已知敏感性，pp. 10–11）。第二，核心定理抑制了 $O(1)/O(\log n)$ 编码与边界开销（Box 1, Box A1），经验近似 $C^{f,g}$ 仅是依赖特定编码器的操作性替代而非理想值的严格界。第三，最大分解树 $T_x^{\max}$ 作为固有分解仍属猜想，实验采用固定二叉树/四叉树；图像实验仅 3 种子且生成器与压缩器同属坐标网络家族。

First, $C$ relies on uniqueness of the Occam model $m_x$ and inherits sophistication-like sensitivity under near-ties (pp. 10–11). Second, idealized theorems suppress $O(1)/O(\log n)$ coding and boundary overheads (Box 1, Box A1), and empirical $C^{f,g}$ is a codec-dependent surrogate rather than a formal bound. Third, $T_x^{\max}$ remains a conjecture while experiments use fixed trees, and image runs use only 3 seeds with coordinate networks for both generation and compression.

#### 06. 延伸解读 / Research Commentary *(Synthesis & Research Connection)*

G27 为「When Does a Relation Become a Representation?」与 G01（Shalizi & Crutchfield 2001 计算力学）提供了精准的算法信息论桥梁：相比 G01 刻画单个过程的最小充分统计量，G27 通过 $K(m_x \mid m_{x_a}, m_{x_b})$ 严格刻画了**跨部分关系何时迫使系统在整体模型中催生无法由局部模型还原的新表征**。其对网络深度（动机来自多尺度新结构，呼应 looped layers/reasoning）与开放式课程（用 $C(x_a, x_b \to x)$ 筛选能迫使既有世界模型重构的新经验）的讨论，也为纯视觉预测与世界模型研究提供了第一性原理指导。

G27 bridges 'When Does a Relation Become a Representation?' with G01 (Shalizi & Crutchfield 2001): comparing part and whole Occam models via $K(m_x \mid m_{x_a}, m_{x_b})$ formalizes exactly when cross-part relations force a genuinely new representation to emerge. Its implications for adaptive/looped depth (Sec. 4.1) and open-ended curricula maximizing representational refactoring (Sec. 4.2) directly inform visual world-model design.

</details>

---

### 一句话结论

本文基于算法信息论与奥卡姆剃刀两段编码，定义新颖组合结构 $C(x_a, x_b \to x) = K(m_x \mid m_{x_a}, m_{x_b})$ 及多尺度组合结构剖面，证明其与算法互信息、最大分解树的一致性定理，并经近似反演进化出具有深层嵌套文法的字符串与统一主题的抽象图像。

### 这篇论文在回答什么问题

组合性（复用与重组局部组件以构建新结构）是生命、语言、程序与智能的标志性特征，但现有数学框架大多局限于「给定已知语义要素与组合规则」的外部视角（如 Montague 语义学、对象槽位或线性组合，pp. 2, 12）。本文试图填补这一空白：

1. **如何不预设内容与规则，从第一性原理定义单个任意对象的内在组合结构**，并精确区分「组合性」与「高复杂度（随机性）」「规则重复」及「单纯共享信息（互信息）」？
2. **如何刻画组合结构在多尺度上的涌现位置与形态**，以及是否存在对象固有的规范分解树？
3. **能否将这一定义反演为可计算的生成目标**，在不指定任何具体内容的情况下，从随机字符串和初始神经拓扑中自动演化出人类一眼可辨的层级组合对象？
### 核心想法与数学方法

#### 1. 奥卡姆剃刀模型与结构/随机剥离（Sec. 2.2.1, Eqs. 1–5, pp. 5–6）

在固定通用前缀图灵机 $U$ 下，令 $K(x)$ 为前缀柯尔莫哥洛夫复杂度。给定模型类 $\mathcal{M}$，模型 $m \in \mathcal{M}$ 对 $x$ 的两段描述长度为：

$$
L_m(x) = K(m) + l_m(x)
$$

记最短两段码模型集合为 $M^*(x) := \arg\min_{m \in \mathcal{M}} L_m(x)$，假设其中存在唯一具有最小 $K(m)$ 的模型，则定义 $x$ 的**奥卡姆剃刀模型**（对应最小算法充分统计量）：

$$
m_x := \arg\min_{m \in M^*(x)} K(m)
$$

由此 $K(m_x)$ 捕获 $x$ 中可压缩的**结构信息**（sophistication），而残差 $l_{m_x}(x)$ 捕获不可压缩的随机细节。

#### 2. 新颖组合结构与多尺度剖面（Sec. 2.2.2, Def. 1–2, Eqs. 6–9, pp. 7–8）

- **Definition 1（新颖组合结构，Eq. 6–7, p. 7）**：对拼接分解 $x = [x_a, x_b]$，定义：
$$
C(x_a, x_b \to x) := K(m_x \mid m_{x_a}, m_{x_b})
$$

一般地，对 $k$ 部分分解 $x = [x_1, \dots, x_k]$，定义 $C(x_1, \dots, x_k \to x) := K(m_x \mid m_{x_1}, \dots, m_{x_k})$。该量度衡量的不是原始数据 $x$ 中多了什么信息（$x$ 只是拼接），而是**整体最优结构模型** $m_x$ **相对于局部最优模型** $(m_{x_a}, m_{x_b})$ **多出了多少无法还原的新抽象或重构信息**。

- **Definition 2（组合结构剖面，Eqs. 8–9, p. 8）**：给定有根分解树 $T$，对每个内部节点 $v$ 及其子节点 $v_1, \dots, v_{k_v}$，定义局部组合度 $C_{T,x}(v) := K(m_{x_v} \mid m_{x_{v_1}}, \dots, m_{x_{v_{k_v}}})$，全体内部节点得分构成剖面向量 $P_T(x) := (C_{T,x}(v))_{v \in \mathrm{Int}(T)} \in \mathbb{R}_{\ge 0}^{\mathrm{Int}(T)}$。
#### 3. 最大分解树与四条核心定理（Appendix B–C, pp. 25–31）

定义树总组合度 $S_T(x) := \sum_{v \in \mathrm{Int}(T)} C_{T,x}(v)$ 与最大分解树 $T_x^{\max} := \arg\max_T S_T(x)$（Eqs. A5–A6, p. 25）。附录 C 严格证明了四条定理与四条推论（在 Box 1 / Box A1 声明的抑制 $O(1)/O(\log n)$ 加性编码项约定下）：

1. **Theorem A1（与算法互信息的单向蕴含，pp. 26–27, Eqs. A7–A17）**：在无精确平局假设 $C(x_a, x_b \to x) > 0 \implies K(m_x) + l_{m_x}(x) \ne K(m_{x_a}) + l_{m_{x_a}}(x_a) + K(m_{x_b}) + l_{m_{x_b}}(x_b)$ 下，必有
$$
C(x_a, x_b \to x) > 0 \implies I(x_a : x_b) = K(x_a) + K(x_b) - K(x) > 0
$$

但逆命题不成立：若 $x_a, x_b, x$ 共享同一最优模型 $m$（$c = K(m) > 0$），则 $I(x_a : x_b) > 0$，而 $C(x_a, x_b \to x) = K(m \mid m, m) = 0$。
2. **Theorem A2 与 Corollaries A1–A4（模型复杂度下界与极小分解退化，pp. 27–30, Eqs. A18–A33）**：对任意有根有序分解树 $T$（树形 $\tau_T$、叶模型元组 $M_{\text{leaf}}$）：

$$
S_T(x) \ge K(m_x) - K(\tau_T, M_{\text{leaf}}) - O(1)
$$

最大分解树总可细化至单比特叶节点（**Cor. A1**）；当单比特共享空模型 $m_0 = m_1 = m_\emptyset$ 时，有 $S_{T_x^{\max}}(x) \ge K(m_x) - K(n) - O(1)$（**Cor. A2**），且对部分串可严格大于 $K(m_x)$。相反，最小完全分解由把全部 $n$ 比特一次合并的平凡树达成 $S_{T_\star}(x) = K(m_x \mid n) + O(1)$（**Cor. A3**），而无限制最小分解恒为 $0$（仅根节点的平凡树，**Cor. A4**）。
3. **Theorem A3（最大分解的递归一致性，p. 30, Eqs. A34–A36）**：若 $T$ 最大化 $S_T(x)$，则对 $T$ 的任意节点 $v$，以 $v$ 为根的子树 $T_v$ 必满足 $S_{T_v}(x_v) = S_{\max}(x_v)$，且替换为 $x_v$ 的任意其他最大分解仍得 $x$ 的最大分解。
4. **Theorem A4（二元细化定理，pp. 30–31, Eqs. A37–A40）**：存在与 $x, T$ 无关的常数 $c \ge 0$，使任意树 $T$ 都存在同叶序的二元细化树 $B$ 满足

$$
S_B(x) \ge S_T(x) - c\,N_{>2}(T)
$$

其中 $N_{>2}(T)$ 为子节点数超过 2 的内部节点数。从而在忽略加性常数时，最大分解总可由纯二元合并构成。

#### 4. 与既有复杂性/组合性度量的精准对比（Sec. 2.2.4, pp. 10–14）

- **vs. AMI**：AMI 混杂「共享既有结构」与「合并产生新结构」，$C$ 只取后者（但以依赖模型唯一性为代价）。
- **vs. PID（部分信息分解）**：在内在部分—整体设定中若取目标 $Y = (X_a, X_b)$，协同信息恒为 $\mathrm{Syn}(X_a, X_b; (X_a, X_b)) = 0$，无法检测内在涌现；而 $C$ 是单个对象上的算法版协同信息。
- **vs. 柯尔莫哥洛夫结构函数 / 有效复杂度 / BDM / 组装理论（Assembly Theory）**：结构函数按模型复杂度预算而非对象分解尺度刻画涌现；CTM/BDM 估计总 $K(x)$ 混杂随机性；组装理论依赖预设物理构造空间与拷贝数，而 $C$ 适用于任意单个抽象对象。
#### 5. 可计算经验近似与反演生成（Sec. 2.2.3 & 2.3, Eqs. 10–15, pp. 9–10, 14–19）

用经验两段编码器 $f$ 与条件模型压缩器 $g$ 定义 $C^{f,g}(x_1, \dots, x_k \to x) := L_{\text{cond}}^g(m_x^f \mid m_{x_1}^f, \dots, m_{x_k}^f)$。在树 $T$ 的第 $\ell$ 层（共 $L$ 层）计算按尺寸归一化的均值 $r_\ell(x) = \frac{1}{|V_\ell|}\sum_{v \in V_\ell} C_{T,x}^{f,g}(v)/|x_v|$，并以幂平均 $R(x) = (\frac{1}{L}\sum_{\ell=1}^L r_\ell(x)^p)^{1/p}$（$p = 0.75$，向最弱尺度施压）作为演化优化奖励。

### 实验设计与关键结果

#### 1. 组合字符串演化（Sec. 2.3.1 & 3.1, Fig. 2, App. D.1, pp. 15–17, 19–20, 31–38）

- **设定**：域 $X = \{0, \dots, 7\}^{128}$；5 尺度平衡二叉树（叶长 4，合并至 8/16/32/64/128）；$f$ 为基于 MDL 扩展的 RePair/MR-RePair 确定性上下文无关文法 + 零阶熵编码；$g$ 先对齐局部与整体文法规则名（消除任意命名自由度）再对每条规则取「直接编码」与「对齐规则差分编码」之短者；精英遗传算法（种群 10,000，每代 5,000 子代，双点交叉 + $2/128$ 变异，2,000 代，10 种子），对照仅最大化 $L_{\text{model}}^f(m_x^f)$（即 $K(m_x)$）的纯结构奖励。
- **关键结果（Fig. 2c–d）**：组合性奖励优化出的字符串虽文法规则更少、展开更短，但**文法嵌套深度显著远超纯结构奖励**；DNA 式点图（dot plots）显示密集嵌套的多尺度副对角线子模式，而纯结构奖励仅生成夹杂随机片段的少数长平坦重复（近似随机串加几条长对角线）。
#### 2. 组合图像演化（Sec. 2.3.2 & 3.2, Fig. 3, App. D.2, pp. 17–21, 38–45）

- **设定**：域 $X = \{0, \dots, 3\}^{64\times 64\times 3}$；3 尺度四叉树（$8\times 8 \to 16\times 16 \to 32\times 32 \to 64\times 64$）；$f$ 为 3 隐藏层（每层 4 组 × 32 单元 = 宽 128）坐标 MLP，以随机 50%/50% 像素划分早停（AdamW，至多 250 步，不优于常数边际基线则回退），用**学习曲线超额训练损失累积**估计模型比特数；$g$ 用四个子象限模型拼成「路由学生网络」并向父模型微调蒸馏（以蒸馏学习曲线比特 + 残余散度计条件码长，完全绕开神经网络参数置换对称性！）；使用 NEAT 演化 CPPN 基因型（种群 200，600 代，3 种子）。
- **关键结果（Fig. 3c–d）**：两种奖励演化出的 CPPN 隐藏节点数、连接数与最长路径深度基本相当，但组合性奖励在每一代均值上均具有更多输入—输出路径、更高最大扇出/扇入及更高复用/组合节点比例（Welch $t$ 检验 $p < 0.05$ 主要显著于前 300 代，扇出延续至 450 代；3 种子导致后期方差增大、未达显著）。视觉上（Fig. 3d, App. D.2.8），所有 3 种子下组合性图像均稳定呈现**统一主题、重复几何母题与协调色板**，而纯结构图像普遍退化为彼此独立的横竖彩条。
### 假设与局限性

1. **模型唯一性与近乎平局时的敏感性（Sec. 2.2.4, pp. 10–11）**：$C(x_a, x_b \to x)$ 依赖唯一奥卡姆模型 $m_x$。当多个迥异模型总两段码长几乎相等时，微小数据变动会切换 $m_x$ 导致 $C$ 剧烈波动（类似 sophistication 的已知敏感性）。
2. **加性编码开销与经验替代（Box 1, Box A1, App. A）**：理论结果抑制了 $O(1)/O(\log n)$ 编码项及拼接边界边信息；经验量 $C^{f,g}$ 取决于所选模型类与搜索预算，并非理想柯尔莫哥洛夫量的严格上下界，跨不同压缩器的稳定性尚未系统评测。
3. **固有分解树尚属猜想与实验规模有限（Sec. 2.2.2, 4.3, p. 21）**：最大分解树 $T_x^{\max}$ 能否恢复对象的真实内在层级尚待验证，实验仅在固定二叉树/四叉树上进行；图像演化仅 3 种子且生成器（CPPN）与压缩器同为坐标网络，尚未验证在自然图像/视频与非坐标模型上的泛化。
### 和我的研究有什么关系

- **为「When Does a Relation Become a Representation?」提供算法信息论的一阶公理化定义**：在我们的核心问题下，局部观测 $x_a, x_b$ 各自已有最优模型 $m_{x_a}, m_{x_b}$；何时跨部分的关系才真正迫使系统凝结出一个新的显式表征？G27 的答案干净利落：**当且仅当** $C(x_a, x_b \to x) = K(m_x \mid m_{x_a}, m_{x_b}) \gg 0$——即把两部分联合起来压缩时，必须对既有表征做非平凡抽象或重构（而非简单拼装或重复旧库），新表征才在 MDL 意义下获得存在理由！
- **与 G01（Shalizi & Crutchfield 2001 计算力学）及 G06/G10（抽象与可辨识性）的纵深衔接**：G01 用最小充分统计量（$\epsilon$-机因果态）定义了单个平稳过程的最优预测表征；G27 则把最小算法充分统计量 $m_x$ 推向了**多尺度跨部分比较**，并用 Theorem A1 证明了「共享互信息（预测相关）」弱于「新颖组合表征涌现」，正好解释了为什么某些高互信息任务只需重复已有特征（平坦 i.i.d.），而真正的多层级抽象（联系 G06/G10）需要跨尺度的新结构涌现。
- **与 A01、A18、A24、A25、B13 及讨论 01 第 13 节（纯视觉预测与课程/深度）的直接启发**：Sec. 4.1 指出，自然视觉流若在越来越多时间/空间尺度上持续产生 $C > 0$ 的新结构，固定层深的前馈网络必将遇到瓶颈，需要循环/迭代深度（如 A24 揭示的猕猴 IT 120→300 ms 动态重加权！）；Sec. 4.2 则给出了一套**组合性课程评分标准**——在纯视觉像素预测训练中，优先采样最大化 $C(x_{\text{past}}, x_{\text{new}} \to x)$ 的新视频片段，正是迫使世界模型从死记局部像素转向重构可复用物理/运动表征的理论最优课程。
### 延伸思考

- **原论文结论**：以 $C(x_a, x_b \to x) = K(m_x \mid m_{x_a}, m_{x_b})$ 定义新颖组合结构，可严格区分组合性与互信息/单纯结构复杂度；最大分解树具有递归一致性（Thm. A3）与二元细化性质（Thm. A4）；将经验近似反演为演化奖励，无需预设语义即可生成深层嵌套字符串与统一主题抽象图像。
- **我们的推测（非原论文直接证明）**：
  1. *用于测量神经表征涌现阶段（联系 A25 与 D22/D23）*：对于视频世界模型或 Transformer，完全可以把「训练数据切片」按时间或模态拆为 $x_a, x_b$，借用本文的**路由学生微调蒸馏（Sec. 2.3.2）**，在函数空间直接量化「合并两个任务/两类物理现象后，模型是否被迫学出了新的共享抽象（$C^{f,g} \gg 0$）」——这为诊断跨任务/跨物体表征复用提供了不依赖参数对齐的实用度量！
  2. *与最大分解树的算法可行性*：在长视频或语言序列上，直接搜索全局 $T_x^{\max}$ 组合爆炸，但可借助 Theorem A3 的递归一致性与动态规划（类似 CYK 句法分析），在近似线性/多项式时间内自底向上发现视频事件或物理交互的内在层级边界。
### 阅读指引

- **核心精读（20 分钟）**：Sec. 2.1（pp. 3–4，程序与代码库直觉，写得极其透彻）→ Sec. 2.2.1–2.2.2 & Fig. 1（pp. 5–9，奥卡姆模型、Def. 1–2 与四类剖面图）→ Sec. 2.2.4（pp. 10–12，重点看与 AMI 和 PID 的精确区分）→ Sec. 4.1–4.2（pp. 21–22，对深度学习深度与开放式课程的洞见）。
- **定理与实验核验**：Appendix C（pp. 26–31）完整核读 Theorem A1–A4 与 Corollaries A1–A4（证明都很短小精悍）；Sec. 2.3.2（pp. 18–19）的「路由学生微调蒸馏」思路对神经网络条件复杂度近似极有借鉴价值。
### 中英术语表

| 英文术语 | 中文译名 | 本文含义 |
|---|---|---|
| Occam's razor model ($m_x$) | 奥卡姆剃刀模型 | 最短两段 MDL 编码中模型本身复杂度 $K(m)$ 最小的模型（最小算法充分统计量） |
| Novel compositional structure ($C$) | 新颖组合结构 | $C(x_a, x_b \to x) := K(m_x \mid m_{x_a}, m_{x_b})$，整体模型相对局部模型多出的不可还原结构信息 |
| Compositional structure profile ($P_T(x)$) | 组合结构剖面 | 沿有根分解树 $T$ 各内部节点记录的局部组合度向量，刻画多尺度结构签名 |
| Algorithmic mutual information (AMI) | 算法互信息 | $I(x_a : x_b) = K(x_a) + K(x_b) - K(x_a, x_b)$，混杂既有结构冗余与新颖组合结构 |
| Maximal decomposition ($T_x^{\max}$) | 最大分解树 | 最大化全树局部组合度之和 $S_T(x)$ 的分解树，猜想为对象的内在规范层级 |
| Recursive consistency | 递归一致性 | Theorem A3：最大分解树的任意子树仍是对应子串的最大分解树 |
| Binary refinement | 二元细化 | Theorem A4：任意多元合并树均可细化为二元树而不显著损失总组合度 |
| Routed student distillation | 路由学生微调蒸馏 | 将四象限子模型按坐标路由组合后向父模型蒸馏，以函数级学习曲线近似条件复杂度 $g$ |
