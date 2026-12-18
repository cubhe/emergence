# D22｜Li & Webb 2026｜What drives the emergence of symbolic mechanisms in large language models?｜是什么驱动了大语言模型中符号机制的涌现？

> Notion 原页：https://www.notion.so/43a51f3253a981e08fcbc479adc54f6e

> 🧭 **核心问题：**大语言模型中支撑抽象推理的涌现符号机制（如符号抽象头与绑定 ID），究竟是由 Transformer 架构归纳偏置驱动，还是由训练数据的多样性驱动？
> 
> 
> *Research Question: Are emergent symbolic mechanisms in LLMs (such as symbol abstraction heads and binding IDs) driven by Transformer architectural inductive biases, or by the diversity of the training data distribution?*

### 基本信息

- **英文标题**：What drives the emergence of symbolic mechanisms in large language models?
- **中文标题**：是什么驱动了大语言模型中符号机制的涌现？
- **作者**：Melody Zixuan Li, Taylor Webb（Princeton Neuroscience Institute & Department of Psychology, Princeton University）
- **年份**：2026
- **会议或期刊**：40th Conference on Neural Information Processing Systems（NeurIPS 2026）
- **发表状态**：已录用（To appear at NeurIPS 2026；arXiv 提交于 2026-11-09，PDF 共 20 页，含 15 张图与 5 个附录）
- **DOI / arXiv**：`arXiv:2611.13270`
- **原文链接**：[https://arxiv.org/abs/2611.13270](https://arxiv.org/abs/2611.13270)
- **代码 / 项目主页**：文中未提供公开代码仓库链接
- **形式与模型说明**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读指南 PDF、原文 PDF 折叠附件及详细中文深度分析。
- **关联导航**：分组 D（表征几何与符号机制）｜锚点 D04（直接承接 Yang et al. 2025 ICML 涌现符号机制）｜紧密关联 D20、D21、23（Wang, Johnston & Fusi 2025 抽象表征数学理论）、Feng & Steinhardt (2024)。
> 📎 *pdf: `D22-li-webb-2026-symbolic-mechanisms-emergence-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D22-li-webb-2026-symbolic-mechanisms-emergence.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

**01. 直觉与问题 / Research Question**　Section 1, Fig. 1, pp. 1–2

近期研究（Yang et al., 2025）在预训练大语言模型中发现了支撑抽象推理的三类涌现符号注意力头：符号抽象头（symbol abstraction heads）、符号归纳头与检索头；Feng & Steinhardt（2024）亦发现了上下文实体-属性绑定 ID 机制。然而，这些符号计算机制究竟为何会涌现，仍是一个核心未解问题。具体而言，它们是依赖于 Transformer 特有的架构归纳偏置——例如跨位置权重共享、独立的 Q/K/V 投影（支持间接寻址）或内积注意力（天然契合关系计算，Altabaa & Lafferty, 2024）——还是主要由训练数据的分布特性所决定？本文通过在受控抽象序列任务（ABA/ABB）与实体-属性绑定任务上从零训练神经网络，系统解耦了数据多样性与架构偏置的各自贡献。

Recent work (Yang et al., 2025) identified an emergent three-stage symbolic circuit in pretrained LLMs (symbol abstraction heads, symbolic induction heads, and retrieval heads), while Feng & Steinhardt (2024) uncovered in-context binding IDs. Yet what actually drives these symbolic mechanisms to emerge remains unknown. Specifically, do they depend on Transformer-specific architectural inductive biases—such as positional weight sharing, separate Q/K/V projections for indirection, or dot-product attention suited to relational computation (Altabaa & Lafferty, 2024)—or are they primarily determined by the training data distribution? This paper trains neural networks from scratch on controlled ABA/ABB abstract sequence tasks and an entity-attribute binding task to systematically dissociate data diversity from architectural bias.

**02. 核心方法 / Method**　Section 2–4, Fig. 3a, App. A, pp. 2–8, 13–15

主任务为 5-token 抽象规则补全：输入 `A1 B1 A1 A2 B2`（ABA）或 `A1 B1 B1 A2 B2`（ABB），预测第 6 个 token（`A2` 或 `B2`），四个 token 均从词表无放回随机抽取。基准模型为从零训练的 GPT-2 Small（12 层 12 头，$d = 768$，约 86M–94M 参数）。作者综合使用因果中介分析（CMA）、注意力模式、表征相似性分析（RSA）、跨规则线性探针与共享 PCA 解剖学到的电路。为定量追踪符号机制的涌现程度，作者定义概念干预（concept intervention, Eq. 1–2, p. 5）：在第 3 个位置 $t^\star$ 对每层估计规则角色均值向量 $\hat{e}_{A,\ell} = \mathbb{E}_{\text{ABA}}[z_{t^\star,\ell}]$ 与 $\hat{e}_{B,\ell} = \mathbb{E}_{\text{ABB}}[z_{t^\star,\ell}]$（基于 1,000 对匹配提示），测试时在全层同步施加角色置换 $z_{t^\star,\ell} \leftarrow z_{t^\star,\ell} - \hat{e}_{A,\ell} + \hat{e}_{B,\ell}$，以预测翻转为相反规则答案的**翻转率（flip rate）**作为核心机制指标，并辅以反转角色分布外（OOD）泛化测试。

The primary task is a 5-token abstract sequence completion problem: given `A1 B1 A1 A2 B2` (ABA) or `A1 B1 B1 A2 B2` (ABB) with four fresh distinct tokens, predict the 6th token (`A2` or `B2`). Baseline models are GPT-2 Small transformers trained from scratch (12 layers, 12 heads, $d = 768$, ~86M–94M parameters). Circuits are dissected via causal mediation analysis (CMA), attention patterns, representational similarity analysis (RSA), cross-rule linear probes, and shared-space PCA. To quantify symbolic emergence, the authors introduce a concept intervention (Eq. 1–2, p. 5): estimating mean role embeddings $\hat{e}_{A,\ell} = \mathbb{E}_{\text{ABA}}[z_{t^\star,\ell}]$ and $\hat{e}_{B,\ell} = \mathbb{E}_{\text{ABB}}[z_{t^\star,\ell}]$ at the 3rd token $t^\star$ across 1,000 matched prompt pairs, then swapping them simultaneously at all layers via $z_{t^\star,\ell} \leftarrow z_{t^\star,\ell} - \hat{e}_{A,\ell} + \hat{e}_{B,\ell}$. The **flip rate**—fraction of 400 test prompts switching to the opposite rule's exact answer—serves as the primary mechanistic metric, paired with reversed-role OOD accuracy.

**03. 关键证据 / Key Evidence**　Section 2–3, Figs. 2–4, App. B, Fig. 7, pp. 3–6, 15

首先，从零训练的 Transformer 形成了两阶段符号电路（Figs. 1–2, pp. 2–4）：第 1 层的 3 个符号抽象头将第 3 个 token 注意向同符号前序 token，其输出在 RSA 中呈现与具体词形无关的规则分块结构；但与预训练 LLM 不同，模型并未发展出符号归纳头与检索头，而是在末尾位置通过**规则依赖的子空间旋转**将角色子空间旋转到输出子空间——跨规则线性探针显示，第 0–4 层符号角色泛化为 **100%**（答案泛化 0%），第 5–6 层过渡（71%/27%），第 7–11 层反转为答案泛化 **100%**（App. B, Fig. 7, p. 15）。其次，在四个数据多样性轴上（达到 95% 准确率收敛时测量，Fig. 3, pp. 5–6），更大自由度一致产生更强符号翻转率：（1）样本量从 200 增至 100k 时翻转率由 **~0% 升至 100%**；（2）角色-token 偏置从 0% 增至 100% 时（尽管分布内准确率始终满格）翻转率由 **98% 跌至 ~0%**；（3）词表从 $V = 50/100$ 增至 $\ge 500$ 时由 **0%/5% 跃升至 ~100%**；（4）$V = 100$ 下规则数从 2 增至 10 时由 **5% 跃升至 95%**。大词表同样解锁了 100% 偏置下的 OOD 反转泛化（Fig. 4）。

First, from-scratch Transformers learn a two-stage symbolic circuit (Figs. 1–2, pp. 2–4): three Layer-1 symbol abstraction heads attend from the 3rd token to its matching antecedent and exhibit token-invariant rule blocks in RSA. Unlike pretrained LLMs, rule application uses a **rule-dependent subspace rotation** at the final position rather than symbolic induction/retrieval heads: cross-rule linear probes decode abstract role at **100%** in layers 0–4 (answer 0%), transition through layers 5–6 (71%/27%), and decode the rule-dependent answer at **100%** in layers 7–11 (App. B, Fig. 7, p. 15). Second, across four axes of data diversity (measured at 95% accuracy convergence, Fig. 3, pp. 5–6), higher diversity consistently drives higher flip rates: (1) unique training examples 200 → 100k raises flip rate from **~0% to 100%**; (2) role-token bias 0% → 100% drops flip rate from **98% to ~0%** despite ceiling in-distribution accuracy; (3) vocabulary size $V = 50/100 \to \ge 500$ jumps from **0%/5% to ~100%**; and (4) at $V = 100$, increasing rules from 2 to 10 lifts flip rate from **5% to 95%**. Larger vocabularies also recover reversed-role OOD generalization under high bias (Fig. 4).

**04. 进一步发现 / Further Findings**　Section 4–5, Figs. 5–6, App. C–E, Figs. 10–15, pp. 6–9, 16–20

最出人意料的发现是**架构归纳偏置并非必要条件**（Sec. 4, Fig. 5, pp. 6–8）。在 $V = 10\text{k}$ 下，去除位置权重共享的 Transformer、强制 $Q=K=V$ 对称投影的 Transformer，以及无注意力的**纯残差 MLP**（4 层 17M 参数，直接拼接展平词嵌入）均在全部种子中达到 **100% 翻转率**，MLP 注意力变体亦达约 **90%**。纯 MLP 呈现出与 Transformer 完全一致的偏置衰减曲线与大词表 OOD 恢复，差异仅在于收敛速度稍慢（约 40k 步 vs. Transformer 约 20k 步，Fig. 5d）。此外，训练动力学揭示了类似顿悟（grokking）的阶段转换（App. C–D, Figs. 10–13）：在 $V = 50$ 时，85.9M 的 12L12H 大模型先靠统计捷径收敛（收敛时翻转率 0%），直到约 **6.5×** 更晚才跃升为符号机制；而 0.53M 的 2L2H 小模型容量不足以走捷径，收敛瞬间翻转率即达 **96.2% ± 1.3%**。上述规律在实体-属性绑定任务上完全复现（Sec. 5, Fig. 6; App. E, Figs. 14–15）：偏置 0%→100% 使绑定 ID 翻转率从 **100% 降至 44%**，$V = 5$ 时仅 **23%**、增大后达满格，且 Transformer 与 8 层纯 MLP（35M）均达 **100%** 翻转率。

Surprisingly, **architectural inductive biases are not necessary** (Sec. 4, Fig. 5, pp. 6–8). At $V = 10\text{k}$, Transformers without positional weight sharing, Transformers with shared Q/K/V projections, and an attention-free **pure residual MLP** (4 blocks, ~17M params over flattened embeddings) all achieve **100% flip rate** (with MLP-attention averaging **~90%**). The pure MLP mirrors the Transformer's bias curve and OOD generalization, differing only in modest training efficiency (~40k steps vs. ~20k steps to ceiling, Fig. 5d). Training dynamics further reveal a grokking-like phase transition (App. C–D, Figs. 10–13): at $V = 50$, the 85.9M 12L12H model first generalizes via a statistical shortcut (0% flip rate at convergence) and develops symbolic signatures only **~6.5× later**, whereas a tiny 0.53M 2L2H model skips the statistical phase entirely (**96.2% ± 1.3%** flip rate at convergence). All core findings replicate on entity-attribute binding (Sec. 5, Fig. 6; App. E, Figs. 14–15): role-token bias 0%→100% drops binding-ID flip rate from **100% to 44%**, $V = 5$ yields **23%** vs. ceiling for larger $V$, and both Transformer and an 8-block pure MLP (~35M) reach **100%** flip rate.

**05. 假设与局限 / Assumptions and Limitations**　Section 7, App. A.2, D–E, pp. 10, 13, 18–20

首先，本文仅部分复现了预训练 LLM 的完整符号电路（Sec. 7, p. 10）：从零训练的模型形成了符号抽象头，但未形成 Yang et al.（2025）中用于规则泛化的符号归纳头与检索头，而是采用更专用的子空间旋转。作者推测需要更高的规则多样性与规则不确定性才能诱导出完整三阶段电路。其次，纯 MLP 虽达到 100% 翻转率，但其内部如何实现抽象角色计算尚未被机制性拆解，且实验固定在极短定长序列（5 token 或 10 token，MLP 填充至 16 位且无因果掩码，App. A.2, p. 13），无法像 Transformer 那样自然泛化至可变长或长上下文。第三，概念干预在全层同时施加固定均值位移，衡量的是“线性可操控的符号角色方向是否存在”，但翻转率高并不等价于电路内部机制在 MLP 与 Transformer 间完全同构；且实验全为从零训练的单任务小模型，尚不清楚在混合预训练语料与后训练的大模型中，数据多样性与容量-统计捷径的博弈如何演化。

First, the from-scratch models only partially reproduce the full symbolic circuit of pretrained LLMs (Sec. 7, p. 10): they develop symbol abstraction heads but rely on a task-specific subspace rotation rather than the symbolic induction and retrieval heads reported by Yang et al. (2025); inducing the full circuit likely requires greater rule diversity and uncertainty. Second, while the pure MLP reaches 100% flip rate, how it actually implements symbolic computation remains unanalyzed, and it operates on fixed short sequences (padded to 16 positions without causal masking, App. A.2, p. 13), lacking Transformers' variable-length generality. Third, applying simultaneous all-layer mean-difference swaps tests for a causally effective linear role direction, but matched flip rates do not guarantee circuit-level isomorphism between MLPs and Transformers. Finally, the experiments study small single-task models trained from scratch, leaving open how data diversity and capacity–shortcut dynamics unfold in large-scale mixed pretraining and post-training.

**06. 延伸解读 / Research Commentary**　与本研究课题的联系

对核心问题“关系何时成为表征（When Does a Relation Become a Representation?）”，本文给出了极具冲击力的**“多样性–容量博弈”**判据：神经网络并不是一见到关系任务就会形成抽象关系表征。只要一阶表面统计捷径在给定模型容量与数据多样性下依然可行（如高角色偏置、小词表 $V = 50/100$ 配合 85.9M 大容量），优化器就会优先收敛到非符号统计解（分布内 100% 准确但翻转率 0%）；只有当数据多样性（大词表、多规则、大样本、低偏置）或低容量瓶颈（0.53M 小模型）彻底封死表面捷径，或经历漫长过训练（6.5× 延迟顿悟）后，抽象关系才会凝聚为可因果操控的线性符号表征。更深一层，纯 MLP 的 100% 翻转率修正了“关系瓶颈 / 内积注意力是符号表征必要条件”的直觉（Webb et al., 2024）：架构偏置提供的是**优化效率优势（2× 加速）与变长可扩展性**，而真正把关系逼成表征的底层力量，是数据组合覆盖度与模型容量之间的压缩张力。

For 'When Does a Relation Become a Representation?', this paper delivers a compelling **diversity-versus-capacity** criterion: neural networks do not automatically represent relations abstractly merely because a task is relational. Whenever first-order statistical shortcuts remain viable given model capacity and data diversity (e.g., high role-token bias, or $V = 50$ with an 85.9M model), training converges first to a non-symbolic solution (ceiling in-distribution accuracy, 0% flip rate). An abstract relation crystallizes into a causally manipulable linear representation only when data diversity (large $V$, more rules, more samples, low bias) or tight capacity (0.53M 2L2H model) eliminates the shortcut—or after prolonged grokking-like training (~6.5× delay). Equally important, the pure MLP's 100% flip rate qualifies relational-bottleneck theories (Webb et al., 2024): inner-product attention confers **training efficiency (~2× faster)** and variable-length scalability, but the primary force turning relations into representations is the compression pressure between combinatorial data diversity and finite capacity.

</details>

### 一句话结论

Li 与 Webb（2026, NeurIPS）通过在受控抽象序列（ABA/ABB）与实体-属性绑定任务上从零训练模型，系统消融四维数据多样性与四种架构变体，证明**训练数据多样性（样本数、词表大小、规则数、低角色-token 偏置）才是驱动神经符号机制涌现的主导力量**，而 Transformer 的核心架构归纳偏置（跨位置权重共享、独立 Q/K/V 投影、点积注意力，乃至注意力机制本身）均**非必要条件**——连无注意力的纯残差 MLP 也能以 100% 概念干预翻转率与相同的 OOD 泛化曲线涌现出符号表征（仅训练收敛慢约 2 倍）；此外，低多样性下大模型会先学会统计捷径并延迟约 6.5 倍步数才“顿悟”出符号机制，而小容量模型直接跳过统计阶段。

### 这篇论文在回答什么问题

关于神经网络究竟是在做真正的结构化符号抽象，还是在利用表层统计模式，认知科学与 AI 领域争论了数十年。Yang 等人（2025, ICML；本库锚点 D04）在预训练 LLM 中发现了由**符号抽象头、符号归纳头与检索头**组成的三阶段涌现符号电路，而 Feng & Steinhardt（2024）发现了上下文**实体-属性绑定 ID** 机制。

但“发现电路存在”之后，最关键的发育与机理问题依然悬而未决：**究竟是什么驱动了符号机制的涌现？**

1. **架构假说（Architectural Inductive Bias）**：是否必须依赖 Transformer 的特定结构——如跨位置权重共享（支撑组合性）、独立 Q/K/V 投影（支撑间接寻址 indirection）或点积内积注意力（天然适合关系比较，Webb et al. 2024; Altabaa & Lafferty 2024）？
2. **数据分布假说（Data Distributional Diversity）**：还是说只要训练数据在样本量、词表规模、规则数量与统计无偏性上足够多样、使表面捷径失效，任何通用神经网络都会被迫涌现出符号机制？
3. **动力学与容量交互**：当数据多样性不足时，模型是永远学不会符号机制，还是会先学统计解再经历类似顿悟（grokking）的相变？模型容量大小如何改变这一相变？
### 核心想法与数学方法

#### 1. 两个受控抽象推理任务（App. A.1, p. 13）

- **任务一：ABA / ABB 抽象序列补全**。输入 5 个无分隔符 token：`A1 B1 A1 A2 B2`（ABA）或 `A1 B1 B1 A2 B2`（ABB），预测第 6 个 token（`A2` 或 `B2`）。四个 token 每次均从词表 $\{\text{tok}_1, \dots, \text{tok}_V\}$ 无放回全新采样，两种规则等概率。
- **任务二：实体-属性绑定（Entity–Attribute Binding）**。输入 5 个 token：$[e_1, a_1, e_2, a_2, q]$，其中 $e_1 \neq e_2$、$a_1 \neq a_2$、$q \in \{e_1, e_2\}$ 等概率选取，输出与 $q$ 配对的属性（$a_1$ 或 $a_2$），词表 $V \approx 20{,}000$。
#### 2. 电路解剖方法：CMA + RSA + 共享 PCA + 跨规则探针（Sec. 2, App. B, E）

- **因果中介分析（CMA）**：构造规则不同但第 3 个 token 表面完全相同的提示对（如 `tok13 tok49 tok49` vs. `tok49 tok13 tok49`），逐层、逐头修补激活以定位对规则具有纯抽象因果效应的注意力头。
- **CMA 加权表征相似性分析（RSA）**：计算已定位注意力头输出在多对上下文间的余弦相似度矩阵，并按 CMA 分数加权平均，验证其是否按抽象规则（而非 token 身份）聚成二阶分块矩阵。
- **跨规则线性探针（App. B, p. 15）**：固定查询的两个 token，仅变化哪一个充当角色 A 以及当前规则；在一种规则（如 ABA）上训练 L2 逻辑回归探针（$C=1$）预测第一个查询 token 是否为正确答案，再迁移到相反规则（ABB）上分别评估**符号角色泛化**与**正确答案泛化**（两者在单规则内重合，跨规则严格互补）。
#### 3. 概念干预与翻转率（Concept Intervention & Flip Rate, Sec. 3.2, Eq. 1–2, App. A.4, pp. 5, 14）

令 $z_{t,\ell}$ 为位置 $t$、层 $\ell$ 的残差流激活，$t^\star$ 为上下文示例的第 3 个位置（ABA 与 ABB 首次分叉的位置；对 10 规则长度 5 序列则取示例末位位置 4）。利用 $2n = 1{,}000$ 对由相同 token 对按相反顺序构成的匹配提示，估计各层的抽象角色均值向量（Eq. 1, p. 5）：

$$
\hat{e}_{A,\ell} = \mathbb{E}_{\text{ABA}}\!\left[z_{t^\star, \ell}\right], \qquad \hat{e}_{B,\ell} = \mathbb{E}_{\text{ABB}}\!\left[z_{t^\star, \ell}\right]
$$

测试时，对一条 ABA 提示在**所有层同步**于 $t^\star$ 执行线性角色置换（Eq. 2, p. 5；ABB 提示则反向操作；纯 MLP 直接施加于展平隐藏向量）：

$$
z_{t^\star, \ell} \leftarrow z_{t^\star, \ell} - \hat{e}_{A,\ell} + \hat{e}_{B,\ell}, \qquad \forall \ell
$$

在 400 条全新 token 测试提示（每规则 200 条）上，**翻转率（flip rate）**定义为干预后模型输出精确等于相反规则正确答案的比例。除特殊说明外，所有数据多样性比较均在验证集准确率首次收敛至 **95%** 的检查点处测量（App. A.6, pp. 14–15）。

#### 4. 四维数据多样性操纵与四种架构消融（App. A.2 & A.5, pp. 13–14）

- **四维数据多样性**：（1）唯一训练样本数 $N \in \{200, 1\text{k}, 5\text{k}, 20\text{k}, 50\text{k}, 100\text{k}, 200\text{k}\}$（$V=10\text{k}$）；（2）**角色-token 偏置** $b \in \{0, 0.25, 0.5, 0.75, 1\}$：词表中比例 $b$ 的 token 在训练期严格绑定于单一角色（一半只当 A，一半只当 B），测试时**反转角色分配**作 OOD 评估；（3）词表大小 $V \in \{50, 100, 500, 1\text{k}, 2\text{k}, 4\text{k}, 8\text{k}, 10\text{k}\}$；（4）规则数量 $R=2$ vs. $R=10$（10 条长度 5 规则：`ABABA, ABABB, ABCBA, ABCBB, ABCCC, AAABA, AAABB, AABAA, AABAB, AABBA`，$V=100$）。
- **四种架构消融（均于** $V=10\text{k}$ **训练）**：
  1. `No pos. weight sharing`：每个输入位置拥有独立 MLP 权重（注意力权重仍共享）；
  2. `Shared Q/K/V`：单投影 $W_s \in \mathbb{R}^{768\times 768}$ 产生 $q=k=v=W_s h$，注意力分数严格对称；
  3. `MLP attention`：以两层 MLP $s(q,k) = W_2 \operatorname{GELU}(W_1[q;k]+b_1)+b_2$（隐宽 64）取代点积注意力；
  4. `Pure MLP`（无注意力）：序列填充至 16 位，64 维词+位置嵌入展平为 1024 维，接 4 个残差块（`LN → Linear 1024→2048 → GELU → Dropout 0.1 → Linear 2048→1024`），无因果掩码，从末位切片经绑定反嵌入输出（约 17M 参数；绑定任务用 8 块约 35M 参数）。
### 实验设计与关键结果

- **基准配置（App. A.2–A.3, Table 1, pp. 13–14）**：从零训练 GPT-2 Small（12L12H，$d=768$，MLP 3072，GELU，pre-LN，dropout 0.1，约 86M–94M 参数），AdamW（无权重衰减），峰值 lr $10^{-4}$（MLP 注意力 $3\times 10^{-4}$），3–5 种子。训练集规模 2M–5M 提示（样本量实验 200–200k）。
#### 关键实证结果

1. **从零训练的 Transformer 涌现两阶段符号电路（Sec. 2, Figs. 1–2, App. B, Fig. 7, pp. 2–4, 15）**：
  - **阶段 1（符号抽象头）**：层间 CMA 将规则编码精确定位到 **Layer 1、位置 3**（Fig. 2a），头级 CMA 识别出 **3 个符号抽象头**（Fig. 2b）；其注意力从第 3 个 token 精准指向同符号前序 token（ABA 指位置 1，ABB 指位置 2，Fig. 2c），CMA 加权 RSA 呈现清晰的规则分块结构（Fig. 2d）。
  - **阶段 2（规则依赖的子空间旋转）**：模型并未形成预训练 LLM 中的符号归纳头与检索头，而是在末尾位置将查询的 A/B token 存入角色子空间，随后按规则旋转进输出子空间。共享 PCA 显示弧形层间轨迹（Fig. 2e–f）；跨规则线性探针（App. B, Fig. 7, p. 15）精确量化了这一转换：**符号角色泛化在 Layers 0–4 为 100%，L5 降至 71%，L6 降至 27%，L7–11 为 0%；而正确答案泛化恰好互补，从 L0–4 的 0% 经 L5 (29%)、L6 (73%) 升至 L7–11 的 100%**。
2. **四维数据多样性一致驱动符号涌现与 OOD 泛化（Sec. 3, Figs. 3–4, App. C, Figs. 8–11, pp. 5–6, 15–17）**：
  - **样本量（Fig. 3b）**：$N=200$ 时翻转率近 **0%**（且不泛化，Fig. 8），$N \ge 100\text{k}$ 达 **100%**。
  - **角色-token 偏置（Fig. 3c, Fig. 9）**：在所有偏置水平（含 100%）分布内准确率均接近满分，但翻转率从 0% 偏置的 **98%** 单调跌落至 100% 偏置的 **~0%**——证明分布内泛化与符号机制可完全脱钩。
  - **词表规模（Fig. 3d, Fig. 10）**：$V=50$ 为 **0%**，$V=100$ 为 **5%**，$V \ge 500$ 起跃升至 **~100%**。
  - **规则数量（Fig. 3e, Fig. 11）**：固定 $V=100$，规则从 2 条增至 10 条时，翻转率从 **5% 跃升至 95%**。
  - **OOD 反转角色泛化（Sec. 3.3, Fig. 4, p. 6）**：$V=100$ 时 100% 偏置导致反转测试彻底失败，而增大词表后在所有偏置水平下均实现高 OOD 反转泛化。
3. **架构归纳偏置非必要：纯 MLP 同样达 100% 翻转率（Sec. 4, Fig. 5, pp. 6–8）**：
  - 在 $V=10\text{k}$ 下：标准 Transformer、无位置权重共享、共享 Q/K/V 与 **纯 MLP（5 次运行全满）均达 100% 翻转率**，MLP 注意力变体平均约 **90%**（Fig. 5a）。
  - 纯 MLP 复现了与 Transformer 几乎重合的偏置衰减曲线（Fig. 5b）与词表×偏置 OOD 泛化热图（Fig. 5c）；唯一差异在于优化效率：Transformer 约 **20k 步** 达顶，纯 MLP 约 **40k 步** 达顶（Fig. 5d）。
4. **类似顿悟（Grokking）的延迟涌现与“容量 vs. 多样性”博弈（App. C–D, Figs. 12–13, pp. 16–18）**：
  - 翻转率收敛步数与准确率收敛步数之比在 $V \ge 500$ 时约为 **1**（同步涌现），而在 $V=50/100$ 时显著大于 1（Fig. 12）。
  - 在 $V=50$ 对比容量（Fig. 13, p. 18）：85.9M 的 12L12H 模型很快靠统计捷径达 95% 准确率（此时翻转率 **0%**），延迟约 **6.5×** 步数后翻转率才陡升；而 **0.53M 的 2L2H 小模型在准确率收敛瞬间翻转率即达 96.2% ± 1.3%**，彻底跳过统计阶段！
5. **实体-属性绑定任务全面复现（Sec. 5, Fig. 6; App. E, Figs. 14–15, pp. 8–9, 18–20）**：
  - 角色-token 偏置 0%→100% 使绑定 ID 翻转率从 **100% 降至 44%**（Fig. 6a）；词表 $V=5$ 时仅 **23%**，更大词表均近满分（Fig. 6b）；Transformer 与 8 层纯 MLP（35M）均达 **100% 翻转率**（Fig. 6c）。
  - 机制剖析（App. E, Figs. 14–15）：阶段 1（绑定 ID 检索）集中于 Layer 0 查询位点（L0H3 分数 23.2、L0H6 分数 22.5，RSA 呈清晰两块结构）；阶段 2（属性 token 检索）分布于 Layers 2–6（峰值 L5H7 分数 0.63，RSA 同时保留分块结构与 token 身份对角线）。
### 假设与局限性

1. **仅部分复现预训练 LLM 的完整符号电路（Sec. 7, p. 10）**：从零训练的 Transformer 涌现出了“符号抽象头”，却用“子空间旋转”替代了 Yang et al.（2025）在预训练 LLM 中观察到的“符号归纳头 + 检索头”。这意味着当前任务的规则空间（2 条或 10 条固定模式）仍不足以逼迫模型演化出完全通用的多阶段变量操作电路。
2. **纯 MLP 的机制黑箱与序列长度假设**：虽然纯 MLP 在概念干预上拿到 100% 翻转率且行为曲线与 Transformer 一致，但作者坦承**尚未剖析纯 MLP 内部究竟如何实现符号机制**（Sec. 7, p. 10）。此外，纯 MLP 依赖固定填充长度（16 位）、展平拼接且无因果掩码（App. A.2, p. 13），其成功仅适用于短定长输入，不能否定注意力机制在变长序列泛化上的架构优势。
3. **概念干预翻转率 vs. 完整电路同构性**：全层同步加减均值向量 $z_{t^\star,\ell} \leftarrow z_{t^\star,\ell} - \hat{e}_{A,\ell} + \hat{e}_{B,\ell}$ 验证了“残差流中存在线性可加、具因果效力的角色方向”，但翻转率同为 100% 并不意味着不同架构内部实现了同构的计算图。
4. **训练涌现机制的动力学解释尚不完备**：实验明确观察到无权重衰减（App. A.3 注明 `no weight decay`！）下 $V=50$ 仍发生了 6.5× 延迟的“统计→符号”相变，这不同于经典 grokking 对显式权重衰减的强依赖，其背后由 dropout（0.1）还是 SGD 隐式正则驱动尚未深究。
5. **从零单任务小模型 vs. 真实预训练大模型**：所有实验均在合成单任务上从零训练，真实 LLM 在异构混合语料与后训练阶段中数据多样性如何驱动符号机制仍待检验。
### 和我的研究有什么关系

围绕核心问题**「When Does a Relation Become a Representation?」**，D22 堪称一块基石级实证拼图：

- **直接回答“何时”：多样性–容量压缩张力**。D22 最锐利的实验对照在于（1）**100% 角色偏置**下模型分布内准确率满分、翻转率却为 0%，以及（2）$V=50$ **下 12L12H（0% 翻转率，延迟 6.5×）vs. 2L2H（96.2% 同步涌现）**。这表明“关系任务本身”并不足以催生关系表征——当且仅当**数据组合多样性超过模型用低阶统计捷径记忆的容量上限**（或者经过足够长的隐式压缩训练）时，关系才会脱离具体 token 身份，凝固为与表面载体正交/不变的显式线性表征（如 L1 符号抽象头输出或 L0 绑定 ID）。
- **厘清“架构归纳偏置”的真实角色**：此前关系瓶颈理论（Webb et al., 2024）与 Abstractor（Altabaa et al., 2024）强调内积注意力对关系表征的特殊适配性。D22 用纯 MLP 的 100% 翻转率给出了精确修正：**架构偏置决定的是“学得多快（20k vs. 40k 步）”和“能否处理变长输入”，而不是“能不能涌现符号表征”**。真正决定表征涌现的是数据分布的组合结构。
- **与库内论文的直接联系**：
  - 直接为锚点 **D04（Yang et al., 2025）** 补上了“从零训练的因果起源”；
  - 与 **23（Wang, Johnston & Fusi, 2025）** 的抽象表征数学理论高度呼应：两者共同从理论与机制实证两端指向“组合任务/数据多样性打破表面相关性、迫使低维因子化抽象表征涌现”；
  - 与 **D20（Christensen et al., 2026）** 形成精彩张力与互补：D22 说明**抽象表征本身**不依赖注意力架构即可在足够多样的数据下涌现；而 D20 的窗口 vs. 稠密对照说明，即便抽象能力存在，**表征是否被局域化压缩到可寻址的持久编译位点**，依然取决于注意力窗口或循环瓶颈；
  - 与 **D21（Han et al., 2026）** 上下衔接：D22 揭示了一阶绑定 ID（L0H3/L0H6）与符号抽象头如何从数据多样性中诞生，D21 则展示了超大规模模型如何在此指针原语之上构建前瞻/回溯双多跳推理机制。
- **未解决的问题**：在无权重衰减（only dropout 0.1）的情况下，是什么优化动力学驱动了 $V=50$ 大模型在 6.5× 延迟后自发放弃已达 100% 准确率的统计解、转向符号解？以及纯 MLP 内部究竟用怎样的权重几何实现了符号角色与绑定 ID？
### 延伸思考

- **【原论文结论】**在 ABA/ABB 与实体-属性绑定两类任务上，四维数据多样性（样本数、词表规模、规则数、低角色-token 偏置）系统性地驱动了符号抽象头/绑定 ID 的涌现与 OOD 反转泛化；去除位置权重共享、共享 Q/K/V、MLP 注意力乃至完全去掉注意力的纯 MLP 均能涌现出同等强度的概念干预翻转率，Transformer 仅提供约 2 倍的收敛效率优势。
- **【原论文结论】**缩小模型容量（0.53M 2L2H vs. 85.9M 12L12H）在 $V=50$ 时直接消除了初始统计捷径阶段，使符号翻转率（96.2%）与准确率同步收敛，而大模型需延迟约 6.5 倍步数才发生类似顿悟的符号跃迁。
- **【我们的推测】**将 D22 的“无权重衰减延迟顿悟（App. D）”与 D20 的“共享机制维度账本（App. A.2）”并置来看，Dropout（0.1）配合高维参数空间的平坦极小值偏好，可能等价于一种隐式最小描述长度（MDL）压力：在低词表下，统计查表解的梯度信号在训练早期更强（因此 85.9M 大模型先收敛于查表解），但查表解需要占据大量高曲率、易受 dropout 扰动的冗余方向；而低维不变的符号角色子空间抗噪性更强、有效维度更低，因此最终在漫长训练中胜出。如果这一推测成立，关闭 dropout（0.0）应当会大幅推迟甚至消除 $V=50$ 下的 6.5× 延迟跃迁。
### 阅读指引

- **主线速读（15 分钟）**：精读 Fig. 1（p. 2）、Section 2（Fig. 2, pp. 3–4）、Section 3（Eq. 1–2, Figs. 3–4, pp. 5–6）与 Section 4（Fig. 5, pp. 6–8）。
- **跨任务与关键附录（20 分钟）**：读 Section 5（绑定任务 Fig. 6, pp. 8–9）、Appendix B（跨规则线性探针精确层间反转 Fig. 7, p. 15）、Appendix D（2L2H vs. 12L12H 容量-多样性对照 Fig. 13, pp. 16–18）以及 Appendix E（绑定任务的 L0H3/L0H6 与 L5H7 两阶段 CMA/RSA, Figs. 14–15, pp. 18–20）。
### 中英术语表

| 英文术语 | 中文译名 | 说明 |
|---|---|---|
| Symbol abstraction head | 符号抽象头 | 将输入 token 按其与上下文其他 token 的关系映射为词形不变的抽象角色变量（如 A/B）的注意力头（Yang et al., 2025）。 |
| Rule-dependent subspace rotation | 规则依赖的子空间旋转 | 本文从零训练模型在第 5–6 层附近执行的几何操作：根据 inferred 规则将角色子空间旋转对齐到输出子空间。 |
| Concept intervention | 概念干预 | 在目标位置对全层残差流同步减去原角色均值向量并加上相反角色均值向量（Eq. 2），用于检验符号表征的因果效力。 |
| Flip rate | 翻转率 | 概念干预后模型预测精确切换为相反规则正确答案的测试样本比例。 |
| Role-token bias | 角色-token 偏置 | 训练词表中被严格限定只充当单一角色（A 或 B）的 token 比例 $b$，用于制造表面统计捷径。 |
| Reversed-role OOD test | 反转角色分布外测试 | 测试时将训练期角色专属词表的 A/B 角色互换，用于区分真正规则学习与一阶统计捷径。 |
| Binding ID mechanism | 绑定 ID 机制 | 通过向同一对实体和属性叠加相同的抽象标识符向量（ID0/ID1）实现上下文绑定的机制（Feng & Steinhardt, 2024）。 |
| Relational bottleneck | 关系瓶颈 | 主张限制网络仅处理关系信息（如内积相似度）可作为归纳偏置促进抽象符号表征的假说（Webb et al., 2024）。 |
| Grokking-like delayed emergence | 类顿悟延迟涌现 | 在低多样性高容量条件下，模型先靠统计捷径收敛至高准确率，远在其后才突然涌现符号机制的训练动力学现象。 |
