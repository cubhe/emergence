# D02｜Vafa et al. 2025｜What Has a Foundation Model Found? Using Inductive Bias to Probe for World Models｜基础模型究竟学到了什么？用归纳偏置探测世界模型

> Notion 原页：https://www.notion.so/43851f3253a98100b7c0c6094253f89a

> 🧭 **作者与谱系**：Keyon Vafa（Harvard）、Peter G. Chang（MIT）、Ashesh Rambachan（MIT）、Sendhil Mullainathan（MIT）。属「Harvard/MIT 世界模型评估线」（D01 原班续作）。
> **学术脉络**：直接承接 Vafa et al.（D01），从静态压缩指标升级为动态微调外推检验（归纳偏置探针），在牛顿轨道力学与 Othello 棋盘上揭示近乎完美的序列预测模型并未按真实物理规律外推，与 Platonic 假说（F01）形成审慎对照。
>
> **引用数量**：90 次（OpenAlex，2026-12）
>

**原文**：Vafa, Chang, Rambachan, Mullainathan, *What Has a Foundation Model Found? Using Inductive Bias to Probe for World Models*, ICML 2025 (PMLR 267)。[arXiv:2507.06952](https://arxiv.org/abs/2507.06952)

**形式**：中文解读 + 全文中英对照，PDF 共 25 页。**许可**：CC BY 4.0（arXiv 版）。全文中英对照在 PDF 里，本页只放解读。

> 📎 *pdf: `D02-vafa-2025-inductive-bias-probe.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 预测得准，就学到世界模型了吗？</b></summary>

*Does accurate prediction mean a model learned the world?*

**问题与直觉 · Question**　对照 PDF · Reading edition 1, 6

这份 PDF 是 Vafa 等人论文的中英对照解读。据其转述，论文追问一个序列预测得很准的模型是否也学到了生成数据的状态。设想一个像开普勒那样能预测行星位置的模型，连没见过的太阳系也能预测。若它真掌握了牛顿力学，少量力向量数据就该足以让它学会预测力。作者报告它给出的力向量很差。

This PDF is a bilingual reading guide to the paper by Vafa and colleagues. As the guide reports, the paper asks whether a sequence model that predicts well has also learned the state that generates its data. Picture a Kepler-like model that forecasts planet positions, even for unseen solar systems. If it had internalized Newtonian mechanics, a small set of force vectors should be enough to teach it to predict forces. The authors report that its force vectors are poor.

**方法 · Method**　对照 PDF · Reading edition 9–10

世界模型给每个输入 x 指定一个状态 ϕ(x)。探针构造许多小型合成任务，每个状态随机标为 0 或 1，再把预训练模型分别微调，并比较留出输入对上的预测。R-IB 是同状态输入得到相同预测的比例。D-IB 是 1 减去异状态输入得到相同预测的比例。总输出常数的模型 R-IB 高而 D-IB 差，所以两者都需要。

The world model assigns each input x a state ϕ(x). The probe builds many small synthetic tasks in which every state is randomly labeled 0 or 1. It fine-tunes the pretrained model on each task separately and compares predictions on held-out input pairs. R-IB is how often two same-state inputs receive identical predictions. D-IB is one minus that rate for different-state pairs. A model that always outputs a constant scores high R-IB but poor D-IB, so both metrics are needed.

**关键证据 · Evidence**　对照 PDF · Reading edition 2, 6

1.09 亿参数的 Transformer 在 1000 万条轨道序列上训练后，留出 R² 超过 0.9999（无量纲）。用 1% 的真实力向量微调后，它预测的力却很差（图 1）。对五个星系的力大小做符号回归，得到五条互异且不合物理的公式，真实状态神谕则每次恢复 F ∝ m1m2/r²。可见在此设定下，预测准确不等于按牛顿力学外推。

The guide reports that a 109M-parameter transformer trained on 10 million orbital sequences reached held-out R² above 0.9999, a dimensionless fit score. After fine-tuning on 1% of true force vectors, its predicted forces were poor (Figure 1). Symbolic regression on force magnitudes in five systems returned five different, unphysical formulas, while a true-state oracle recovered F ∝ m1m2/r² each time. Under this setup, accurate prediction did not come with Newtonian extrapolation.

**再看一步 · A second result**　对照 PDF · Reading edition 1–2

第二项分析问模型实际归并了什么。若两个状态的合法下一词元集合相同，就视为同类。解读称，在格点和 Othello 上，所有模型对同类的异状态输入都给出更相似的预测，例如 Othello 上 Mamba 的 D-IB 为 0.485 对 0.729（表 8）。微调预测整盘时，Mamba 常错棋盘却对合法走法。这提示模型按更粗的划分外推。

A second analysis asks what the models actually group together. Two states fall in one class when they allow the same set of legal next tokens. The guide reports that for every model, in both lattice and Othello, different-state pairs sharing that set received more similar predictions, for example Mamba on Othello scored D-IB 0.485 versus 0.729 (Table 8). Fine-tuned to output whole boards, Mamba often erred on the board yet got the legal moves right. This suggests extrapolation along a coarser partition.

**结论边界 · Limits**　对照 PDF · Reading edition 2, 11

探针只检验研究者指定的世界模型，解读指出它无法揭示模型实际用了什么。数值也依赖微调，Othello 上微调样本从 10 增到 500，Transformer 的 D-IB 从 0.363 升到 0.853（表 5）。物理任务每次只用 6 维状态的一维投影，解读认为偏置弱可能部分来自微调难度。另一方面，能从激活线性读出棋盘，也不代表外推时会使用它。

The probe tests only a world model the researchers specify, and the guide notes it cannot reveal what the model actually uses. Values also depend on fine-tuning. On Othello, raising fine-tuning samples from 10 to 500 moved Transformer D-IB from 0.363 to 0.853 (Table 5). Each physics task used a one-dimensional projection of a 6-D state, so the guide suggests weak bias may partly reflect fine-tuning difficulty. Conversely, a board linearly decodable from activations need not be used in extrapolation.

**实验设想 · Proposed test**

我们在 Othello 模型上操纵合成任务的划分，即完整棋盘、合法走法集合，以及类数和类大小与后者匹配的随机划分。在 10 到 500 的多个样本量下固定微调协议作对照。指标为 R-IB、D-IB 和线性探针棋盘读出率。若合法走法得分高于随机划分而棋盘仍可读出，说明可读与被用分离。若样本增多后棋盘得分追上，弱偏置更可能源于适配限制。

We would manipulate the partition behind Othello synthetic tasks, using full board, legal-move set, and a random partition matched to the legal-move set in class count and sizes. As a fair control, the fine-tuning protocol stays fixed across several sample sizes from 10 to 500. Metrics are R-IB, D-IB and linear-probe board accuracy. If legal-move scores beat the random partition while boards stay decodable, readout and use diverge. If board scores catch up with more samples, weak bias more likely reflects adaptation limits.

页码依中英对照读本的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/html/2507.06952v4)

</details>

## 解读

### 一句话结论

一个模型能把序列预测得很准，不等于它学到了生成这些序列的世界模型。作者提出「归纳偏置探针」：把预训练模型反复微调到许多由世界状态决定的小型合成任务上，看它的外推是否「同状态同输出、异状态异输出」。在轨道力学、一维格点和 Othello 三个领域，预测几乎完美的模型都没有表现出朝向真实状态的归纳偏置。证据是一致的，但实验规模中等（约 1 亿参数模型、合成数据），而且只检验研究者事先指定的世界模型。

### 这篇在回答什么问题

Othello-GPT 一类工作用线性探针问「表征里有没有编码状态」。这篇换了一个问题：把基础模型看成一个学习算法，问它面对新任务、只给少量数据时，会不会按世界状态去外推。理由来自没有免费午餐定理：任何学习算法只在它偏好的那一类函数上表现好，这类函数就是它的归纳偏置。如果模型真的学到了世界模型，它偏好的函数就应该是「状态的函数」。

### 核心想法和方法

设输入 $x$，世界模型给出状态 $\phi(x)\in\Phi$。一个数据集若满足 $y=g(\phi(x))$，就叫与世界模型「一致」。基础模型拿到数据集 $D$ 后输出预测函数 $\widehat{m}_D$。

有限状态、二值输出时（第 2.2 节），每次给每个状态随机分配 0 或 1，生成大量一致的小数据集，分别微调，然后比较两个留出输入的预测：

$$
\text{R-IB}=\mathbb{E}\big[1(\widehat{m}_D(X_i),\widehat{m}_D(X_j))\mid \phi(X_i)=\phi(X_j)\big],\qquad \text{D-IB}=1-\mathbb{E}\big[1(\widehat{m}_D(X_i),\widehat{m}_D(X_j))\mid \phi(X_i)\neq\phi(X_j)\big]
$$

$1(\cdot,\cdot)$ 是「两个预测相等」的指示函数，期望对随机数据集 $D$ 和输入对取。R-IB 高表示模型不把同一状态拆开，D-IB 高表示模型不把不同状态合并，两者类似精确率和召回率。表 2 报告的是重新缩放后的值：1 为完美，0 相当于无信息模型（表 2 图注）。附录 B.2 的文字把 0 和 1 的含义写反了，但同一句又说两者越大越好，应以表 2 图注为准。

一般情形（第 2.3 节）定义外推可预测性

$$
\widehat{I}(x_i,x_j)=-\min_{h\in\mathcal{H}}\mathbb{E}_{D}\big[\ell\big(h(\widehat{m}_D(x_i)),\widehat{m}_D(x_j)\big)\big],
$$

即跨许多数据集，能否用 $h$ 从一个输入上的预测推出另一个输入上的预测。再用一个直接看到真实状态的「神谕」模型算出 $I^*$，按 $I^*$ 分箱，画出模型的 $\widehat{I}$ 对神谕的 $I^*$。理想情况下点落在 45 度线上，像一条校准曲线（式 (6)，图 4）。

第 4 节还引入「下一词元粗化」$q$：两个状态的合法下一词元集合相同时视为同类。若不同状态之间，$q$ 相同的那一组预测更像（$\text{D-IB}_{q=}<\text{D-IB}_{q\neq}$），说明模型按「接下来能走什么」来归并状态，而不是按完整状态。

### 关键结果

1. 轨道预测本身极好：109M 参数的 Transformer 在 1000 万条序列、200 亿词元上训练，留出数据 $R^2>0.9999$（第 3 节，附录 G 表 7）。
2. 归纳偏置探针显示它几乎不朝向牛顿状态向量：图 4 中模型的外推可预测性基本不随神谕值变化，点挤在一条竖线附近，远离 45 度线；线性神谕和 MLP 神谕结论相同。
3. 只给 1% 的真实力向量微调后，太阳系各行星的力向量预测很差（图 1）。在 1 万个太阳系上微调后对力的大小做符号回归，五个星系样本得到五个互不相同且不合物理的公式（表 1）。用真实状态的神谕（$k=2$ 的近邻）每次都恢复出 $F\propto m_1m_2/r^2$（附录 C）。
4. 格点问题中，状态数从 2 增到 5，R-IB 和 D-IB 都下降；Transformer 一直最差，5 个状态时 R-IB 为 0.483（图 5，表 2）。Othello 上模型的首选下一步几乎都合法（附录 G 表 6 为 0.992–0.999；正文第 4 节写的是约 90%，两处不一致），但预训练模型的 R-IB 只在 0.563–0.703、D-IB 在 0.610–0.797 之间（表 2）。
5. 所有模型、两个领域都有 $\text{D-IB}_{q=}<\text{D-IB}_{q\neq}$，例如 Othello 上的 Mamba 为 0.485 对 0.729（附录 H 表 8）。微调去预测完整棋盘时，Mamba 常常棋盘预测错了，合法走法集合却是对的（图 6）。
6. 正文称归纳偏置指标与三项迁移任务的表现高度相关。但这张表在 arXiv HTML 版里缺失，我没有核对到具体数字。
### 假设和局限

- 必须事先指定世界模型 $\phi$。探针只能回答「是不是朝向这个世界模型」，回答不了「模型实际用的是什么」。作者在结论中承认了这一点。
- 指标依赖微调的具体做法：附录 E 显示，Othello 上微调样本从 10 增到 500 时，R-IB 和 D-IB 反向变化幅度很大，例如 Transformer 的 D-IB 从 0.363 升到 0.853（表 5）。我认为这说明数值本身的绝对意义有限，跨模型比较时必须固定微调协议。
- 物理实验的状态是 6 维向量，每个合成任务只取它的一个一维线性投影：从 50 个高斯随机投影里挑最能保持两两距离顺序的那个（附录 B.1）。我认为「没有归纳偏置」也可能部分来自微调难度，而不全是表征问题。
- 轨道数据把坐标离散成每维 7000 个 bin，属于分类任务。模型可能学的是 bin 之间的转移统计，而不是连续动力学。这是论文自己的设计选择，作者没有专门讨论它的影响。
- 规模：最大的模型约 1 亿参数。LLM 只做了上下文学习的小实验（附录 D，o3、Claude Sonnet 4、Gemini 2.5 Pro，共 5 个随机太阳系，每个 450 个观测），结论较弱。
- 「模型用启发式」是解释性推测。符号回归在搜索空间有限（最多 20 个节点）时，恢复不出简洁公式，不一定意味着模型内部确实是「不同的定律」。
### 和「SMT / 涌现」课题的关系

- **第 6 条「有没有一个 measure」。** 你的三个候选是线性可读出、可迁移、可等变。这篇提供第四种，而且和前两种都不同：它测的是「学习算法在新任务上的外推结构」，而不是固定表征里有什么。R-IB 和 D-IB 只依赖状态的等价关系，对状态怎么参数化不敏感（第 2.2 节末尾对 Nanda 等人 Othello 棋盘「按谁走翻转」的讨论）。这正好对应你在第 5 条里说的「去掉规范自由度后的商空间」：探针天然只看商空间，不看坐标选择。
- **第 8 条，给合作者讲 Othello-GPT。** 这篇是最直接的反面证据：线性探针能读出棋盘，不代表模型在新任务上用棋盘外推。表 8 的「下一词元划分」结果，可以和 Li 等人的探针结果并排讲。合法走法集合是比棋盘更粗的商。
- **第 2 条，位移跨纹理互换。** 你的互换成功率，本质上也是一种外推可预测性：同一「where」状态、不同「what」时，模型输出能否互相预测。可以直接借用 R-IB/D-IB 的写法，把 $\phi$ 设为位移，把纹理当成状态之外的干扰。R-IB 测的是同位移跨纹理的一致性，D-IB 测的是不同位移能否分开。
- **第 3 条，打乱像素。** 格点实验是一维的「不给邻接关系、只靠序列学拓扑」的玩具版本，结果是状态数一多就崩。这可以当作你那个 5×5×5×5 光场世界的对照：同样的指标可以检验模型是否按真实的 4D 坐标外推。
- **第 4 条，相机分解。** 本文的「神谕」对应「已知 $\Phi(\theta)$ 和 $L$ 的推断」。拿神谕的 $I^*$ 做基准，正是区分「推断出来的」和「凑出来的」的一种操作化方式。
- **不一样的地方。** 本文的世界状态是离散的或低维的，而且只研究自回归序列模型。SMT 关心的是连续流形和稀疏性，需要自己定义 $\mathcal{G}$（例如 Lipschitz 函数类）。
### 可以动手的小实验

1. **光场玩具世界上的 R-IB/D-IB。** 输入：你的 5×5 像素 × 5×5 视角数据，像素和视角顺序打乱。先用一个小模型做自监督预测预训练。然后生成 100 个合成二分类任务：每个任务给每个真实场景状态（例如深度或位移）随机分配 0/1，每个任务只给 50–100 个样本，分别微调。测量：同一状态的样本对和不同状态的样本对上，预测一致的比例，即 R-IB 和 D-IB。预期：如果几何真的涌现了，两者都应明显高于随机初始化的模型（对照表 2 的 untrained 行）。如果 R-IB 高、D-IB 低，说明模型把不同几何合并了，可能只学到了某种更粗的统计量。
2. **位移互换的「下一词元划分」版本。** 在平移纹理数据上，定义两种划分：真实位移，以及只看局部梯度方向这种更粗的划分。用第 4 节的 $\text{D-IB}_{q=}$ 与 $\text{D-IB}_{q\neq}$ 比较。若 $\text{D-IB}_{q=}$ 明显更低，说明模型按粗划分外推，这能解释为什么位移编码跨纹理互换失败。
### 阅读指引

- 先读第 2.2 节和图 3，掌握 R-IB/D-IB；再看图 1、表 1 和图 4，体会轨道实验的冲击力。第 2.3 节的一般形式可以第二遍再读。
- 第 4 节的「What are the inductive biases?」一段和附录 H 表 8，是和 Othello-GPT 对话最有用的部分。
- 第 5 节相关工作可以快速浏览，其中关于探针可靠性和「一堆启发式」的段落值得记下引用。
- 未翻译的附录：A 给出各模型结构和物理数据的采样分布；B 给出指标的具体估计步骤，以及两体系统、同轨迹外推的改动设定（结果相同，符号回归得到 $F\propto m_1 e^{-r}$）；C 给出力预测和 PySR 设置及神谕对照（图 8）；D 是 o3、Claude Sonnet 4 和 Gemini 2.5 Pro 的上下文学习实验，同样恢复不出引力定律（表 3）；E 是微调迭代数和样本数的消融（表 4、表 5）；F 应为迁移结果完整表，但 HTML 版缺失；G 是下一个词元合法率（表 6）和轨道预测 MSE（表 7）；H 是下一词元划分的实现和表 8。
### 术语表

| English | 中文 | 说明 |
|---|---|---|
| foundation model | 基础模型 | 本文视为「数据集到预测函数」的学习算法 |
| world model | 世界模型 | 状态空间 $\Phi$ 加映射 $\phi$ |
| inductive bias | 归纳偏置 | 算法在少量数据下倾向学到的函数类 |
| inductive bias probe | 归纳偏置探针 | 本文的方法 |
| R-IB | 尊重状态的归纳偏置 | 同状态是否同输出 |
| D-IB | 区分状态的归纳偏置 | 异状态是否异输出 |
| extrapolative predictability | 外推可预测性 | 式 (3) |
| oracle foundation model | 神谕基础模型 | 直接使用真实状态的参照 |
| admissible functions | 容许函数 | $\mathcal{G}$ |
| consistent dataset | 一致的数据集 | 输出由状态决定 |
| next-token coarsening | 下一词元粗化 | 按合法下一词元集合归并状态 |
| next-token partition | 下一词元划分 | 同上的划分 |
| symbolic regression | 符号回归 | 搜索符号表达式，本文用 PySR |
| no-free-lunch theorem | 没有免费午餐定理 | Wolpert 1996 |
| lattice | 格点（问题） | 一维有限位置上的移动 |
| heuristic | 启发式 |  |
| fine-tune | 微调 |  |
| next-token prediction | 下一个词元预测 |  |
| standard probe | 标准探针 | 从中间表征预测状态 |
| model multiplicity | 模型多重性 | 罗生门效应 |
| behavioral probe | 行为探针 | 只看输入输出行为、不看内部表征的检验 |
| top prediction | 首选预测 | 模型概率最高的下一个词元 |
| ablation | 消融实验 | 附录 E |
