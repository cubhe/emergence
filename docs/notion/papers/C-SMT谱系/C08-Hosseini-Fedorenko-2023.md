# C08｜Hosseini & Fedorenko 2023｜Large language models implicitly learn to straighten neural sentence trajectories to construct a predictive representation of natural language｜语言模型如何学会拉直句子的表征轨迹

> Notion 原页：https://www.notion.so/43951f3253a9814b9d64d887819a1ab3

> 🧭 **语言模型为何把句子轨迹拉直？**  Do language models straighten sentence paths to predict words?

**Large language models implicitly learn to straighten neural sentence trajectories to construct a predictive representation of natural language**  ·  NeurIPS 2023

Eghbal A. Hosseini, Evelina Fedorenko

**原文**  [arXiv 2311.04930](https://arxiv.org/abs/2311.04930)　·　[PDF](https://arxiv.org/pdf/2311.04930)

**形式**　中英双语精读 2 页，另附英文原文 20 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `C08-hosseini-2023-straightening.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `C08-Original.pdf`* — Large language models implicitly learn to straighten neural sentence trajectories to construct a predictive representation of natural language （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 语言模型为何把句子轨迹拉直？</summary>

**直觉与问题 · Question**　原文 2, 5 页

设想要预测一个点下一步落在哪里。若它最近的轨迹是直线，用尺子延长即可。Hénaff等人认为，视觉系统会把弯曲的视频序列重新编码为更直的内部轨迹。本文追问，仅以预测下一个词训练的GPT类模型，是否也会把句子在各层激活中走过的轨迹拉直，使下一状态可由线性外推得到（图1A）。

Imagine predicting where a dot moves next. If its recent path is straight, a ruler suffices. Hénaff and colleagues argued that vision re-encodes curved video sequences into straighter internal paths for this reason. Hosseini and Fedorenko ask whether GPT-style models, trained only on next-word prediction, likewise straighten the trajectory a sentence traces through layer activations, so that the next internal state could be reached by linear extrapolation (Fig. 1A).

**研究方法 · Method**　原文 3 页

在每一层，每个词元是激活空间中的一个点，相邻点相减得到步长向量 vₖ = xₖ₊₁ − xₖ。曲率 cₖ 是相邻两步的夹角，由归一化点积的反余弦给出，完全笔直的轨迹为0°。作者先在句内平均夹角，再换算为相对第一层的变化，并对8408个6至19词的句子求平均，以未训练模型控制结构因素。

For each layer, every token is a point in activation space, and consecutive points give step vectors vₖ = xₖ₊₁ − xₖ. Curvature cₖ is the angle between successive steps, the arccosine of their normalized dot product, so a perfectly straight path scores 0°. Angles are averaged within a sentence, expressed as change from the first layer, and averaged over 8,408 sentences of 6 to 19 words. Untrained copies of each model control for architecture.

**关键证据 · Evidence**　原文 8, 18 页

最直接的检验见图4B。GPT2-XL读取5815个语料句的前3个词元，再以贪心方式生成7个，与原句前10个词元比较。约从第7层起，模型生成句的曲率变化（单位为度）下降更多，差距在第20层附近达到峰值。图S5显示束搜索、采样及14词元续写结果一致。模型偏好的输出轨迹更直，与外推机制相符，但不能证明其存在。

In the most direct test (Fig. 4B), GPT2-XL saw the first 3 tokens of 5,815 corpus sentences and greedily generated 7 more. Compared with the true 10-token sentences, its continuations showed a larger curvature drop, measured in degrees, from about layer 7, with the gap peaking near layer 20. Fig. S5 reports the same for beam search, sampling and 14-token continuations. Model-preferred text is straighter, consistent with yet not proof of extrapolation.

**再看一步 · Second result**　原文 6–7 页

训练动态提供了互补视角（图3C–D）。作者从零训练四个12层GPT2，训练语料分别为100万、1000万、1亿和10亿词。100万词模型的曲率几乎不变，接近未训练模型。1000万与1亿词模型拉直程度依次增大，最大拉直所在层也向深层移动。到10亿词时相对降幅趋于平台，但绝对曲率仍在下降（图S7）。可见在结构固定时，拉直随学习而增长。

Training dynamics add a complementary view (Fig. 3C–D). Four 12-layer GPT2 models were trained from scratch on 1, 10, 100 million or 1 billion words. The 1-million model barely changed curvature, close to untrained. The 10- and 100-million models straightened progressively more, and the layer of maximal straightening moved deeper. Relative reduction plateaued at 1 billion, though absolute curvature kept falling (Fig. S7). Straightening therefore grows with learning in a fixed architecture.

**结论边界 · Limits**　原文 10, 14 页

与预测的联系仍属相关性。性能更好的模型拉直更多，曲率与3-gram惊奇度的相关在第20层附近最高（图5C），但两者都不说明模型真的使用直线轨迹。作者提出另一解释，即语言奖励缓慢变化的上下文，使动态变慢，只是附带更近线性。图S1中消融早期注意力最削弱拉直，但未测下一词表现，故不能得出因果结论。

The links to prediction are correlational. Better-performing models straighten more, and curvature correlates with 3-gram surprisal peaking near layer 20 (Fig. 5C), yet neither shows the model uses straight paths. The authors note an alternative in which language rewards slowly changing context, making dynamics slower and only incidentally more linear. Fig. S1 ablations weakened straightening, especially in early attention, but next-word performance was not tested, so no causal claim follows.

**延伸解读 · Commentary**　本笔记

按我们的解读，拉直空间的吸引力在于同一操作（沿上一步继续前进）可适用于所有句子，类似共享视觉编码让同一读出迁移到不同场景。低曲率只表明这种复用在几何上可行。下游是否跨语境复用同一算子，学习是否改变其所在层（最大拉直层随训练加深暗示此点），仍需因果证据。信息存在也不保证可被线性读取。

Our interpretation. A straightened space is attractive because a single operation, continuing the last step, could serve every sentence, much as a shared visual code lets one readout transfer across scenes. Low curvature only makes such reuse geometrically possible. Whether downstream layers apply one operator across contexts, and whether learning relocates it, as the deepening layer of peak straightening hints, needs causal evidence. Information being present does not guarantee linear access.

</details>

### 一句话结论

在所研究的语言模型中，句子沿词元序列形成的轨迹通常在深层更直。这个现象与下一词预测表现相关。

### 这篇在回答什么问题

设想要预测一个点下一步落在哪里。若它最近的轨迹是直线，用尺子延长即可。Hénaff等人认为，视觉系统会把弯曲的视频序列重新编码为更直的内部轨迹。本文追问，仅以预测下一个词训练的GPT类模型，是否也会把句子在各层激活中走过的轨迹拉直，使下一状态可由线性外推得到（图1A）。

### 核心想法和方法

在每一层，每个词元是激活空间中的一个点，相邻点相减得到步长向量 vₖ = xₖ₊₁ − xₖ。曲率 cₖ 是相邻两步的夹角，由归一化点积的反余弦给出，完全笔直的轨迹为0°。作者先在句内平均夹角，再换算为相对第一层的变化，并对8408个6至19词的句子求平均，以未训练模型控制结构因素。

### 关键结果

最直接的检验见图4B。GPT2-XL读取5815个语料句的前3个词元，再以贪心方式生成7个，与原句前10个词元比较。约从第7层起，模型生成句的曲率变化（单位为度）下降更多，差距在第20层附近达到峰值。图S5显示束搜索、采样及14词元续写结果一致。模型偏好的输出轨迹更直，与外推机制相符，但不能证明其存在。

训练动态提供了互补视角（图3C–D）。作者从零训练四个12层GPT2，训练语料分别为100万、1000万、1亿和10亿词。100万词模型的曲率几乎不变，接近未训练模型。1000万与1亿词模型拉直程度依次增大，最大拉直所在层也向深层移动。到10亿词时相对降幅趋于平台，但绝对曲率仍在下降（图S7）。可见在结构固定时，拉直随学习而增长。

### 假设和局限

与预测的联系仍属相关性。性能更好的模型拉直更多，曲率与3-gram惊奇度的相关在第20层附近最高（图5C），但两者都不说明模型真的使用直线轨迹。作者提出另一解释，即语言奖励缓慢变化的上下文，使动态变慢，只是附带更近线性。图S1中消融早期注意力最削弱拉直，但未测下一词表现，故不能得出因果结论。

### 和「SMT / 涌现」课题的关系

可直接与 C01 的视频轨迹对读。SMT 训练时显式压低二阶差分，这里测量的是已训练模型的轨迹夹角。即使都叫拉直，优化目标和观测量也不同。

### 延伸解读

按我们的解读，拉直空间的吸引力在于同一操作（沿上一步继续前进）可适用于所有句子，类似共享视觉编码让同一读出迁移到不同场景。低曲率只表明这种复用在几何上可行。下游是否跨语境复用同一算子，学习是否改变其所在层（最大拉直层随训练加深暗示此点），仍需因果证据。信息存在也不保证可被线性读取。

### 阅读指引

先读曲率定义，再用图 3C–D 分开训练量与模型大小，最后看图 4B 比较原句和模型续写。

### 术语表

curvature　曲率，本文用相继位移向量的夹角衡量弯曲。

trajectory　轨迹，按词元位置排列的隐藏状态。

greedy decoding　贪心解码，每步选择最高分词元。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981acac93de5f69773f70)
