# D01｜Vafa et al. 2024｜Evaluating the World Model Implicit in a Generative Model｜评估生成模型中隐含的世界模型

> Notion 原页：https://www.notion.so/43851f3253a981f1b9f5e51908ac3881

> 🧭 **作者与谱系**：Keyon Vafa（Harvard 博士后 / 助理教授）、Justin Y. Chen（MIT）、Ashesh Rambachan（MIT）、Jon Kleinberg（Cornell，算法与网络理论泰斗）、Sendhil Mullainathan（MIT，行为经济学与计算社会科学权威）。属「Harvard/MIT 世界模型严格评估学派」。
> **学术脉络**：借用形式语言 Myhill-Nerode 等价类（与 Shalizi & Crutchfield（G01）因果态同源）反驳乐观的“探针=世界模型”叙事，证明下一步几乎 100% 合法也不代表模型学到一致地图；原班团队在 Vafa et al.（D02）进一步升级为归纳偏置微调探针。
>
> **引用数量**：251 次（OpenAlex，2026-12）
>

**原文**：Vafa, Chen, Rambachan, Kleinberg, Mullainathan, *Evaluating the World Model Implicit in a Generative Model*, NeurIPS 2024。[arXiv:2406.03689](https://arxiv.org/abs/2406.03689)

**形式**：中文解读 + 全文中英对照，PDF 共 22 页。**许可**：CC BY 4.0（arXiv 版）。全文中英对照在 PDF 里，本页只放解读。

> 📎 *pdf: `D01-vafa-2024-world-model-eval.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 下一步全都合法，就算学会了地图吗？</b></summary>

*If every next move is legal, has the model learned the map?*

**问题与直觉 · Question**　对照 PDF · Reading edition 9–10

这份材料是该论文的中英对照导读。论文追问，下一步几乎总是合法，能否说明序列模型学到了数据背后的世界。作者举了累积四子棋的例子，棋盘有 n 行 7 列。有一个模型永远均匀输出各列，对棋盘一无所知，但当 n = 1000 时，它在超过 99% 的状态下都能给出合法的下一步。所以只看一步的合法性，可能掩盖状态模型的缺失。

This PDF is a bilingual reading guide to the paper. The paper asks whether near-perfect next-move legality shows that a sequence model has learned the world behind its data. The authors use cumulative Connect-4 with n rows and 7 columns as an example. One model outputs every column uniformly and knows nothing about the board. Yet when n = 1000, it proposes a legal move in more than 99% of states. Legality one step ahead can therefore hide a missing state model.

**方法 · Method**　对照 PDF · Reading edition 11–12

作者把世界形式化为确定性有限自动机（DFA），也就是状态有限、转移由规则决定的系统。按 Myhill-Nerode 定理，两个不同状态总能被某个后缀区分，只是这个后缀可能很长。边界指只在其中一个状态之后被接受的最短后缀。召回率衡量的是，真实边界后缀中有多少被模型在 s1 后接受、在 s2 后拒绝。压缩比较到达同一状态的前缀，区分比较到达不同状态的前缀。两者都只依靠对模型输出的采样。

The world is formalised as a deterministic finite automaton (DFA), a system with finitely many states and rule-based transitions. By the Myhill-Nerode theorem, any two distinct states differ on some suffix, though that suffix may be long. The boundary is the set of shortest suffixes accepted after one state but not the other. Recall measures what fraction of true boundary suffixes the model accepts after s1 and rejects after s2. Compression compares prefixes that reach the same state. Distinction compares prefixes that reach different states. Both rely only on sampled outputs.

**关键证据 · Evidence**　对照 PDF · Reading edition 2

导读转述了导航实验的结果（表 1）。作者训练了三个 GPT-2 式模型，训练数据分别是曼哈顿出租车的最短路径、带噪最短路径和随机游走。三个模型在下一词元测试上都约为 1.00，当前状态探针为 0.91–0.99。它们的压缩精确率（0 到 1 之间的比例）却只有 0.10、0.05 和 0.50。这说明高探针准确率可以与不连贯的行为并存，但不能说明模型内部实际使用了什么。

The guide reports the navigation results (Table 1). Three GPT-2-style models were trained on Manhattan taxi routes made of shortest paths, noisy shortest paths or random walks. All three score about 1.00 on the next-token test and 0.91–0.99 on a current-state probe. Their compression precision, a fraction between 0 and 1, is only 0.10, 0.05 and 0.50. High probe accuracy can therefore coexist with incoherent behaviour. This result does not reveal what the models internally use.

**再看一步 · A second result**　对照 PDF · Reading edition 2

论文还做了一项下游检验。当绕行概率为 10% 时，两个最短路径模型给出合法路线的比例降到 0.03–0.08，随机游走模型仍为 1.00。导读指出，这一排序与新指标给出的排序一致。这让新指标有了实际意义。不过这一结论只基于三个模型，仍属于关联，不能证明不连贯导致了脆弱。

The paper also runs a downstream test. When detours occur with probability 10%, the two shortest-path models produce valid routes at a rate of only 0.03–0.08. The random-walk model stays at 1.00. The guide notes that this ordering matches the ordering on the new metrics. The match gives the metrics practical meaning. It rests on only three models, however, so it shows an association and does not prove that incoherence causes the fragility.

**结论边界 · Limits**　对照 PDF · Reading edition 2, 4

这个框架要求真实世界是一个可以查询的已知 DFA，连续或部分可观测的世界还没有覆盖。分数也依赖接受阈值 ϵ，默认取 0.01。导读指出，ϵ = 10⁻⁶ 时，随机游走模型的区分召回率只有 0.11。真实边界用长度 5 以内的后缀近似，因此低分可能部分来自阈值和采样设置。这些指标只看行为，无法说明模型内部有没有部分正确的编码。

The framework requires a known DFA that can be queried. Continuous or partially observed worlds are not yet covered. Scores also depend on the acceptance threshold ϵ, which defaults to 0.01. The guide notes that at ϵ = 10⁻⁶ the random-walk model's distinction recall drops to 0.11. True boundaries are approximated with suffixes of length 5 or less, so a low score may partly reflect threshold and sampling choices. The metrics are behavioural and cannot show whether partially correct internal codes exist.

**实验设想 · Proposed test**

我们提议在最短路径训练数据中混入 0、25、50 或 100% 的随机游走，同时固定词元总数、模型架构和评估用的前缀对。指标有三项，包括 ϵ = 0.01、M = 30 时的压缩精确率，当前路口的探针准确率，以及在两个到达同一路口的前缀之间互换隐层状态后，后续序列的一致率。如果互换后后续一致，且压缩精确率随数据覆盖上升，那么可读出的位置很可能被实际使用。如果探针准确率始终很高而互换没有效果，则说明位置可以读出，却缺乏被使用的证据。

We propose mixing 0, 25, 50 or 100% random-walk routes into the shortest-path training data. Token count, architecture and evaluation prefix pairs stay fixed. There are three measures. The first is compression precision at ϵ = 0.01 with M = 30. The second is current-intersection probe accuracy. The third is how often continuations agree after swapping hidden states between two prefixes that reach the same intersection. If swapping aligns continuations and compression rises with coverage, the decodable location is likely used. If probe accuracy stays high while swapping changes nothing, location is readable but there is no evidence it is used.

页码依中英对照读本的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/html/2406.03689v3)

</details>

## 解读

### 一句话结论

当数据由一个确定性有限自动机（DFA）生成时，「下一个词元几乎总是合法」和「探针能读出当前状态」都不足以说明模型学到了世界模型。作者借 Myhill-Nerode 定理提出两个只看输出序列的指标：序列压缩和序列区分。在纽约出租车导航、黑白棋（Othello）和座位逻辑谜题三个场景里，已有诊断几乎满分的模型，在新指标上常常很差，而且新指标的高低和「遇到绕行还能不能走到终点」一致。证据是多个场景的一致实验，不是定理；理论部分只有一个简单命题。

### 这篇在回答什么问题

Othello-GPT 之后，大家常用两种办法判断序列模型「有没有世界模型」：看它预测的下一步是否合法（下一词元测试），以及用探针从隐层读出真实状态（当前状态探针）。本文问：这两种检验够不够？如果不够，什么样的检验在理论上才说得通？作者把「世界」限定为 DFA：有限个状态，规则决定转移。在这个设定下，「恢复世界模型」可以严格定义，也就能讨论哪种测试真正检验了它。

### 核心想法和方法

记模型从前缀 $s$ 出发、以正概率（实践中是每步概率都大于阈值 $\epsilon$）能生成的序列集合为 $L^m(s)$，DFA 从状态 $q$ 出发接受的合法序列集合为 $L^W(q)$。模型恢复 DFA 的定义是（定义 2.1）：

$$
\forall q\in F,\ \forall s\in S(q):\ L^{W}(q)=L^{m}(s)
$$

其中 $S(q)$ 是所有到达 $q$ 的前缀。命题 2.3 说：这等价于每一步下一词元的合法与否都判断完全正确。问题出在「几乎正确」。作者构造了累积四子棋：$n$ 行 7 列，只要不满列就能落子。一个永远均匀输出 1 到 7 的模型对棋盘一无所知，但在 $n=1000$ 时，它在 99% 以上的状态下都能给出合法下一步（第 2.2 节）。

原因可以用 Myhill-Nerode 定理解释：最小 DFA 的两个不同状态，一定存在某个后缀能区分它们，但这个后缀可能很长。两个状态都接受的序列构成 Myhill-Nerode 内部；最短的、只被其中一个状态接受的后缀构成边界 $\text{MNB}^W(q_1,q_2)$。内部越大，只看一步的测试越分辨不出状态。于是作者只比较边界。模型给出的边界 $\text{MNB}^m(s_1,s_2)$ 按式 (1) 定义，再算边界召回率和精确率（式 (2)(3)），例如召回率为

$$
\text{recall}=\frac{|\text{MNB}^{W}(q_1,q_2)\cap(L^{m}(s_1)\setminus L^{m}(s_2))|}{|\text{MNB}^{W}(q_1,q_2)|}
$$

即真实的区分性后缀里，有多少被模型「在 $s_1$ 后接受、在 $s_2$ 后拒绝」。

- 序列压缩：取到达同一状态的两个不同前缀。真实边界为空，模型也应该给出空边界。只报告精确率。
- 序列区分：取到达不同状态的两个前缀，同时报告精确率和召回率。
两者都只需要对模型做采样查询，不看内部表征，也不依赖模型结构。实际计算用蒙特卡罗近似：每对前缀采 $M=30$ 条后缀，真实边界用长度 $k=5$ 以内的后缀近似（附录 E）。

### 关键结果

1. 导航（表 1）：三种训练数据（最短路径、带噪最短路径、随机游走）训练出的 GPT-2 式模型，下一词元测试都约为 1.00，当前状态探针为 0.91–0.99。但压缩精确率分别只有 0.10、0.05、0.50。区分精确率和召回率在两种最短路径数据上为 0.35/0.20 和 0.37/0.24，随机游走数据上为 0.99/1.00。
2. 能力不等于世界模型（第 3.2 节）：在未见过的起终点对上，生成路径 96%–99% 合法，最短路径模型 97% 的输出正是真实最短路径。
3. 重建地图（图 3、附录 B）：用一种对模型尽量宽松的图重建算法，从随机游走模型采样的 6400 条路径还原曼哈顿地图，得到方向不可能的街道和跨越其他街道的「立交」。把真实路径按同样的错误率随机改坏后重建，地图明显更接近真实地图。所以问题不是零星的抄写错误。
4. 绕行（表 2）：绕行概率为 10% 时，两种最短路径模型的合法率降到 0.03–0.08，随机游走模型仍为 1.00。绕行稳健性的排序和新指标的排序一致。
5. 黑白棋（附录 D 表 3、表 4）：用 Li et al. 提供的 Othello-GPT 权重，合成棋局模型的压缩精确率为 0.98，区分精确率和召回率为 0.99/1.00。锦标赛棋局模型的这三项是 0.00、0.65、0.27；绕行概率为 10% 时，它的合法率只剩 0.05（随机绕行）和 0.01（对抗性绕行），合成棋局模型仍为 0.97 和 0.99。两者在已有指标上表现相近。
6. 逻辑谜题（图 4）：GPT-4 的任务准确率为 1.00，但压缩精确率只有 0.21，区分召回率 0.56；所有 LLM 的区分召回率都不超过 0.57，压缩精确率最高的是 Qwen 1.5（110B）的 0.53。
### 假设和局限

- 整个框架依赖真实世界是已知的 DFA，并且能查询它的转移。连续状态、部分可观测、世界本身未知的情形，作者自己也列为未来工作（第 5 节）。
- 「接受」由阈值 $\epsilon$ 定义。附录 E 表明 $\epsilon$ 在精确率和召回率之间来回拉扯，例如随机游走模型在 $\epsilon=10^{-6}$ 时区分召回率只有 0.11。作者称结论稳定，但单个数字强烈依赖这个约定。
- 压缩指标很苛刻：只要采到一条后缀在两个前缀下判断不同，这一对就算 0 分。所以采样越多，分数越低（附录 E 表 8）。这个分数更像一个上界，不是连续的「相似度」。
- 我认为有一处文字和数据不一致：第 4 节说没有模型的压缩精确率高于 40%，附录 E 又说没有模型超过 0.35，但图 4 的表里 Qwen 1.5（110B）为 0.53。审读时以表格为准。
- LLM 实验每个指标只有 100 个样本、5 个后缀，量级很小。导航只有一座城市，训练数据分布和地图重建时用的起终点分布也不同（附录 B.2）。
- 这些指标是行为层面的。它们说明模型的输出不服从一个一致的 DFA，但不说明内部有没有「部分正确」的表征。这一点和探针结果并不矛盾，读的时候不要把两者对立起来。
### 和「SMT / 涌现」课题的关系

- 对问题 6（怎么量化世界状态「涌现了」），这篇提供了第四种候选，补在「线性可读出、可迁移、可行动」之外：行为层面的商结构一致性。压缩相当于问：到达同一世界状态的不同历史，是否被模型映到同一个等价类？区分相当于问：不同的状态是否被分开？这正是 Myhill-Nerode 意义下的商空间，和问题 5「真正的表征是去掉自由度后的商空间坐标」在形式上同构。前缀之间的差异对应规范自由度，状态对应商空间的点。
- 它是反对「线性探针读出 = 有世界模型」的直接证据。表 1 里两个最短路径类模型的探针准确率为 0.91 和 0.92，压缩精确率却只有 0.10 和 0.05。给合作者讲 Othello-GPT 时，可以把附录 D 表 3 作为后续：同一组 Othello-GPT 权重里，合成数据模型通过了新检验，锦标赛模型没通过，而两者探针表现相近。
- 对问题 2（位移能否跨纹理互换），压缩指标就是现成的检验框架。同一位移作用在不同纹理上，相当于「到达同一个『变换状态』的不同前缀」。如果 what 和 where 真的分开编码，模型对两者之后的后续预测应当一致。你推的互换成功率下界，可以写成某种压缩精确率的下界。
- 对问题 3（打乱像素后恢复拓扑），本文第 3 节的设定很接近：模型只看到方向符号序列，没人告诉它路口在哪里。结论是：能完成任务不等于恢复了图。地图重建算法（附录 B 算法 1）和「人工加噪对照」的思路可以直接搬到玩具光场：拿真实拓扑加同等比例的噪声作对照，判断模型的错误是零星噪声还是结构性错误。
- 一个值得注意的现象：训练数据越「随机、覆盖越广」（随机游走、合成黑白棋对局），世界模型越一致；越像真实行为（最短路径、锦标赛棋谱），越差。这呼应 Recanatesi 2021 和 Johnston & Fusi 2023 关于数据或任务多样性迫使抽象表征出现的观点。差别在于，本文只量了行为，没有量表征几何。
- 和读者设定的差别：本文的世界是离散 DFA。光场是连续的线性投影 $I=\Phi(\theta)L$，要用就得先离散化，或者把「接受」改写成预测误差小于某个阈值。
### 可以动手的小实验

1. 玩具光场上的压缩/区分测试。输入：5×5 视角 × 5×5 像素的玩具光场；训练一个小 Transformer 或 RNN，按视角路径序列预测下一视角的图像块（离散化成码本词元）。构造两条不同的视角路径，使它们到达同一视角、看同一场景，作为「同状态前缀」；另构造到达不同视角的前缀对。测量：对 $M=30$ 条采样后缀，计算两种前缀下概率都高于 $\epsilon$ 的比例，得到压缩精确率；在长度不超过 3 的后缀上计算区分召回率。同时训练一个线性探针读出当前视角。预期：探针准确率高，但压缩精确率明显低于 1。如果压缩精确率也接近 1，说明在这么小的世界里，下一步预测已经足以逼出一致的状态结构，可以作为「小世界规模」的对照。
2. 累积四子棋复现。用几十行代码实现 $n$ 行 7 列的累积四子棋。比较均匀随机模型和一个只看最近 $h$ 步的 $h$ 阶马尔可夫模型。测下一词元合法率，以及在长度 $\le n$ 的后缀上的边界召回率。预期：随着 $n$ 增大，合法率趋近 1，召回率保持在 0 附近。这个实验一两小时就能做完，适合在报告里当「为什么探针和下一步正确率不够」的直观例子。
### 阅读指引

- 先读第 2.2–2.4 节和图 1、图 2：累积四子棋的例子和边界的定义是全文核心。再看表 1、图 3 和表 2。第 4 节可以快速浏览，图 4 的表格最有信息量。
- 相关工作（第 1 节后半）可以跳读。
- 未翻译的附录：A 是命题 2.3 的证明，几行就能读完；B 是地图重建的贪心算法（算法 1）和更多重建地图，参数取最大度 4 或 8、最大边长 1/2 或 1 英里；C 给出 DFA 定义和 Myhill-Nerode 定理的完整表述；D 是黑白棋的指标（表 3）和绕行实验（表 4），以及「双向街道越多，压缩越差」的分析（图 7），还说明了后缀长度为 1 时随机游走模型的压缩精确率是 100%，取完整边界后降到 50%（图 6）；E 是三个场景的实现细节，以及 $\epsilon$、top-k、top-p、采样数的消融（表 5–8）；F 是出租车数据：2014 年 1–3 月、约 336 万条曼哈顿行程，用 OSMnx 建图，三种数据集的规模和训练设置；G 是各模型在不同重建参数下的更多地图。
### 术语表

| English | 中文 | 说明 |
|---|---|---|
| deterministic finite automaton (DFA) | 确定性有限自动机 | 本文对「世界」的形式化 |
| world model | 世界模型 | 这里指真实 DFA |
| exact next-token prediction | 精确的下一个词元预测 | 与恢复 DFA 等价（命题 2.3） |
| Myhill-Nerode interior | Myhill-Nerode 内部 | 两状态都接受的序列 |
| Myhill-Nerode boundary | Myhill-Nerode 边界 | 只被一个状态接受的最短后缀 |
| boundary recall / precision | 边界召回率 / 精确率 | 式 (2)(3) |
| sequence compression | 序列压缩 | 同状态的前缀应有相同后续 |
| sequence distinction | 序列区分 | 不同状态的前缀应被区分 |
| next-token test | 下一词元测试 | 已有诊断方法 |
| current-state probe | 当前状态探针 | 已有诊断方法 |
| acceptance threshold | 接受阈值 | $\epsilon$，默认 0.01 |
| cumulative Connect-4 | 累积四子棋 | 反例构造 |
| traversal | 路径 | 路口序列 |
| random walks | 随机游走 | 覆盖最广的训练数据 |
| graph reconstruction | 图重建 | 附录 B 算法 1 |
| detour | 绕行 | 检验世界模型的下游任务 |
| incoherent | 不连贯 | 世界模型内部自相矛盾 |
| continuation | 后续 | 前缀之后可接的序列 |
| Othello | 黑白棋 | 模型名 Othello-GPT 保留英文 |
| admit | 接纳 | 前缀之后允许出现某后缀 |
