# D04｜Li et al. 2023｜Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task｜涌现的世界表征：在合成任务上探究序列模型

> Notion 原页：https://www.notion.so/43951f3253a9817ab505e26073ff00b1

> 🧭 **Othello-GPT · ICLR 2023 Oral**
> Kenneth Li, Aspen K. Hopkins, David Bau, Fernanda Viégas, Hanspeter Pfister and Martin Wattenberg
>
> 建议从 D04 开始看这组论文。这里先问“改一格，模型的预测会跟着变吗？”再到 D01 看不同棋谱走到同一局面时，模型能否认出它们。D02 追问迁移到新任务时，哪些区别能保留下来。
>

**原文**　[Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task](https://arxiv.org/abs/2210.13382) · [ICLR 2023](https://openreview.net/forum?id=DeG07_TcZvT) · [原文 PDF](https://arxiv.org/pdf/2210.13382v5) · [作者代码](https://github.com/likenneth/othello_world)

**形式**　中文长解及中英双语精读，导读 PDF 共 4 页，另附英文原文 17 页。导读按问题与证据组织，未作逐句全译。原文于 2022 年首次发布，本页按会议年份编号，页码对应 arXiv v5，原文采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。

> 📎 *pdf: `D04-li-2023-othello-gpt.pdf`* — D04 · 中英双语精读　/　Bilingual reading guide · 4 pp. （Notion 附件，未随仓库导出）

<details><summary><b>英文原文 · Original paper　/　17 pp.</b></summary>

> 📎 *pdf: `Li-et-al-2023-Othello-GPT-2210.13382v5.pdf`* — Li et al. · ICLR 2023 · arXiv 2210.13382v5 （Notion 附件，未随仓库导出）

</details>

<details><summary><b>双语解读 · 只读棋谱，模型能学到棋盘吗？</b></summary>

*Can a model learn the board from moves alone?*

**问题与直觉 · Question**　原文 · pp. 2–4

想象你只能听人报出黑白棋的落点。棋子每次被翻面，都没有人告诉你。下一手能下在哪里？作者给一个 8 层 GPT 看这样的棋谱，用 60 个落点作词表。训练时它要预测棋谱中实际走出的一手，评估时只检查它最看好的一手是否合法。

Imagine hearing the moves of an Othello game without seeing which discs flip. Where can you play next? The authors train an eight-layer GPT on transcripts with a vocabulary of 60 squares. The training target is the move actually played. At evaluation, any legal top choice counts as a success.

**棋盘藏在哪里 · Reading the board**　原文 · pp. 4–5

先固定模型，再训练一个小分类器，从某一层的激活中判断每格是黑、白还是空。合成棋谱模型第 7 层的线性探针逐格错误率为 22.2%，换成带一层隐藏层的非线性探针后降至 1.7%。随机初始化的模型用同样的非线性探针，错误率为 26.2%。

Freeze the model and train a small classifier to label each square black, white or empty. At layer 7 of the synthetic model, per-square error falls from 22.2% with a linear probe to 1.7% with a nonlinear probe that has one hidden layer. On a randomly initialized model, the same nonlinear probe yields 26.2% error.

**改一格，预测会跟着变吗 · Intervention**　原文 · pp. 5–7

作者选一格作为目标，从第 4 层到第 8 层，逐层调整最后一个时间步的激活，让探针倾向于把这格读成指定状态。原棋谱保持不变。若目标棋盘有 N 个合法落点，就把概率最高的 N 个预测与这组落点比较，把多报和漏报的格数相加。

The authors target one square and adjust the last token’s activations across layers 4 through 8 so the probe favors a chosen state for that square. The transcript stays fixed. If the target board has N legal moves, they compare the N highest-ranked predictions with that set and count extra plus missing squares.

原文图 3 的两个测试集各有 1,000 例。对可达局面，干预使每例平均错误从 2.68 格降到 0.12 格。对无法通过正常对局到达的局面，错误从 2.59 格降到 0.06 格。

Figure 3 uses 1,000 cases per benchmark. The average error drops from 2.68 to 0.12 squares on reachable boards and from 2.59 to 0.06 on unreachable boards.

**显著性图会漏掉什么 · A limit of attribution**　原文 · pp. 7–8, 15

图 4 逐格改写内部状态，观察原先首选落点的概率降了多少。合成模型的高分多集中在使这步合法的棋子上，比赛模型的高分分布更广。若横向和斜向都能翻子，破坏其中一条线仍能合法落子。单格干预就可能低估这条线的作用。

Figure 4 changes one square at a time and tracks the drop in probability of the original top move. High scores cluster around legality in the synthetic model and spread further in the tournament model. When a move flips discs in two directions, blocking one line leaves the other intact. A single-square edit can then understate the first line’s role.

**线性取决于怎么问 · Choosing coordinates**　原文表 1 及 [Nanda et al., Table 1](https://arxiv.org/abs/2309.00941)

用黑、白、空作标签时，原文表 1 的线性探针错误率始终高于 20%。后续研究中，Nanda 等人沿用合成模型，改问每格属于己方、对方还是空。第 7 层线性探针的准确率达到 99.6%。判断一种表征是否容易读出，得把标签的参照系也说清楚。

With black, white and empty labels, linear probe error exceeds 20% throughout Table 1. In a follow-up, Nanda and colleagues use the synthetic model and label each square as mine, yours or empty. Their layer 7 linear probe reaches 99.6% accuracy. How easy a representation is to read depends on the frame of reference chosen for its labels.

**让两条棋谱走同一步 · Proposed test**　延伸设想 · Proposed here

选取当前合法集合相同的两盘棋，追加同一手后，比较模型对两边独有落点的概率。再把甲局的内部状态往乙局改，检查改动能否保持到下一步。用改动格数相同、两步合法集合都不变的棋局作对照。若预测随乙局改变，就支持模型利用了超出当前合法集合的信息。

Pair boards with identical legal sets. Append the same move and compare probability on replies unique to either board. Then edit A toward B and check whether the edit persists across the move. For controls, change as many squares while preserving both legal sets. A shift toward B’s replies would support use of information beyond the current set.

Opus 5.5 起草，Codex 对照原文校订并补充棋局示例。末节实验为研究设想。 / The final test is a proposal.

</details>

## 解读

### 一句话结论

Othello-GPT 只靠预测棋谱中的下一手，就在内部保留了可以解码的棋盘信息。沿探针找到的方向改写棋格，预测也会随之改变。要知道它把哪些不同历史当作同一局面，还需要检验后续的走法。

### 这篇在回答什么问题

如果你只听到 D3、C3 这样的落点序列，就要跟踪一批没有被报出来的事件。每下一手，都有一些旧棋子翻了面。光记住哪些格子被占过，并不能告诉你其中哪些现在是黑色。

这里可以把“学到棋盘”拆成三个可检验的问题。第一，模型能不能给出合法的一手？第二，外部观察者能不能从中间层还原棋盘？第三，改变读出的棋格状态，模型的预测是否也按规则改变？三个问题用不同的实验回答。

### 核心想法和方法

1. **让棋盘从训练目标中消失。** 8 层 Transformer 的词表只有 60 个可落子的位置，初始占据的四个中心格不在其中。模型没有收到二维坐标关系、翻子规则或棋盘标签。作者用 2,000 万盘合成棋局训练一个模型，用真实比赛棋谱训练另一个模型。两者都以实际下一手为监督信号。
2. **训练后再把棋盘引入分析。** 固定网络，从当前最后一个词元的中间激活出发，训练探针去预测每格的黑、白、空。随机网络也可能保留输入的信息，因此它是有意义的对照。棋盘标签在这一步才出现。
3. **把读出变成一次可以检验的预测。** 选定一个格子和希望它变成的状态。沿探针损失的梯度修改激活，保留棋谱与网络权重。用黑白棋规则独立算出目标棋盘的合法集合，再看模型的高概率落点是否跟上。后层可以重新读取旧信息，所以作者还比较了从不同层开始持续修改的效果。
### 关键结果

- **行为 · 第 4 页 §2.3。** 合成模型首选落点不合法的比例是 0.01%，比赛模型是 5.17%，未训练模型是 93.29%。即使另一个合法落点才是棋手实战所选，模型也能通过这项测试。
- **可读性 · 第 5 页表 1、2。** 固定在合成模型第 7 层，线性探针的逐格错误率为 22.2%，非线性探针为 1.7%。同层随机网络的非线性探针为 26.2%。这里每个样本是一个格子的状态，不能把 1.7% 当作整盘复原的错误率。
- **干预 · 第 7 页图 3。** 两组各 1,000 例。以改写后棋盘的合法落点数 N 为准，比较排名前 N 的落点与真正的合法集合。从第 4 层开始修改，可达局面的平均多报加漏报从 2.68 格降到 0.12 格，不可达局面从 2.59 格降到 0.06 格。这些量的单位是格／例。
- **归因 · 第 8 页图 4 和第 15 页附录 E。** 若某一手横着、斜着都能翻子，单独破坏其中一条线，另一条仍让它合法。于是某格在显著性图上很暗，也可能只是存在另一条充分路径。
### 假设和局限

**线性读出取决于参照系。** 原文的棋格标签固定为黑、白、空。后续 [Nanda 等人的表 1](https://arxiv.org/pdf/2309.00941#page=3) 改用己方、对方、空，在同一合成模型第 7 层得到 99.6% 的线性读出准确率。两套标签之间还差一个变量，即轮次所对应的颜色。一个固定的线性读出器未必能随轮次切换黑白两类。这个数字来自后续论文。

**可控性与自然计算路径。** 同时改动多层，确实可以把预测推向目标棋盘。它仍允许几种解释，例如模型平时会重新读取早期棋谱，或者好几种中间表示共同支持同一个输出。要判断哪一种信息在正常推理时必不可少，还需要选择性移除、恢复和对照实验。

### 和「SMT / 涌现」课题的关系

你关心的是，当训练目标里没有“深度”这个变量，模型内部为什么还可能出现几何。黑白棋给了一个很干净的类比。研究者可以事后拿棋盘作测量尺，训练时并不要求模型交出这张棋盘。把“是否显式监督”“能否用简单函数读出”“预测时是否依赖它”分开测，能够避免把任何一个问题的肯定答案推广给另外两个。

光场中可以先挑两组观测，让它们在小基线下几乎一样，再让相机做相同的侧移，露出不同的遮挡边界。如果模型能对两组输入分别预报正确的显露区域，就说明它保留了足以区分这两种未来的信息。还要进一步检验这些信息能否在未见过的运动方向上复用，才能判断它与几何的关系。这里是本笔记的研究类比。

### 可以动手的小实验

**先看双语 PDF 第 3 页。** 下面的例子由规则程序枚举并验算，列从左到右为 A–H，行从上到下为 1–8。开局 D4、E5 为白，E4、D5 为黑。它说明了任务需要哪些信息，尚未拿模型跑过。

- 甲局黑先下 D3，乙局黑先下 C4。白方在两局的合法集合都是 {C3, C5, E3}。
- 白方都下 C3。甲局黑方可走 {B3, C4, E6, F5}，乙局黑方可走 {C2, D3, E6, F5}。
- 现在问“黑方能走 B3 吗？”只凭白方上一步的合法集合加上 C3，无法给出两个不同的答案。这个反例只涉及可走的集合，两局各步的概率分布仍可能不同。
**怎样做成实验。** 跨开局、跨步数采集这样的成对样本，比较追加共同落子后模型给本局独有走法的总概率与给另一局独有走法的总概率。再加一组由不同历史到达同一棋盘、同一行棋方的样本，检验模型会不会保留无关的历史差异。把“只记第一手”和“只存当前合法集合”都作为基线。

若前一类棋局能分开、后一类棋局能合并，说明模型捕获了对未来有用的一部分状态。单独答对上面的开局，用记忆第一手也能做到。要定位它如何做到，还可以按双语导读第 4 页的方案干预并检查跨步保持。

### 阅读指引

- 先读原文第 3 页图 1，确认哪几枚棋子会翻面。再看第 5 页表 1、2，对齐同一层再比较两种探针。
- 接着看第 6–7 页图 2、3。把“要改哪一格”和“用哪一组合法落点评分”分开看。第 15 页图 7、8 展示单例怎样变化。
- 接读 [D01 的附录 D](https://arxiv.org/html/2406.03689v3)。作者用 Li 等人公开的两个模型检查，合成模型在归并同局面历史和区分不同局面上表现很好，比赛模型明显较弱。再读 [D02 的图 6](https://arxiv.org/pdf/2507.06952#page=9)，看模型能否保留合法走法，却还原出另一张棋盘。
- 与 D03 对读时，留意观测信息的差别。完整黑白棋谱可以确定棋盘。在有隐藏状态的随机过程中，理想观察者可能只能维护对状态的概率分布。
### 术语表

- **Probe · 探针**　固定原网络后，额外训练的读出器。它测量某种信息能否以指定方式提取。
- **Intervention · 干预**　主动改变中间激活，检查输出是否按预先算出的方向改变。
- **Legal move set · 合法落点集合**　在当前局面按规则允许落子的所有格子，集合本身不含概率。
- **Latent saliency map · 潜在显著性图**　逐格改写内部状态，用目标落子的概率变化衡量敏感程度。
- **Predictive equivalence · 预测等价**　需要事先指明比较哪些未来、比较可行性还是概率。只看下一手的合法集合，比要求所有后续合法序列都相同弱得多。
> 📚 **组内串读**
> [D01｜Vafa et al. 2024｜Evaluating the World Model Implicit in a Generative Model｜评估生成模型中隐含的世界模型](D01-Vafa-et-al-2024.md)
>
> [D02｜Vafa et al. 2025｜What Has a Foundation Model Found? Using Inductive Bias to Probe for World Models｜基础模型究竟学到了什么？用归纳偏置探测世界模型](D02-Vafa-et-al-2025.md)
>
> [D03｜Shai et al. 2024｜Transformers Represent Belief State Geometry in Their Residual Stream｜Transformer 在残差流中表征信念状态几何](D03-Shai-et-al-2024.md)
>
