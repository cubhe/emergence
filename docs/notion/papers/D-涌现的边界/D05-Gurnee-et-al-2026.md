# D05｜Gurnee et al. 2026｜Verbalizable Representations Form a Global Workspace in Language Models｜语言模型中可言说的表征如何形成全局工作空间

> Notion 原页：https://www.notion.so/43951f3253a981aeae5bf37215b7e598

> 🧭 **模型能说出口的表征，就是它推理所用的吗？**  Are the thoughts a model can voice the ones it reasons with?

**Verbalizable Representations Form a Global Workspace in Language Models**  ·  arXiv 2026

Wes Gurnee, Nicholas Sofroniew, Adam Pearce, Mateusz Piotrowski, Isaac Kauvar, Runjin Chen, Anna Soligo, Paul Bogdan, Euan Ong, Rowan Wang, Ben Thompson, David Abrahams, Subhash Kantamneni, Emmanuel Ameisen, Joshua Batson, Jack Lindsey

**原文**  [arXiv 2607.15495](https://arxiv.org/abs/2607.15495)　·　[PDF](https://arxiv.org/pdf/2607.15495)

**形式**　中英双语精读 2 页，另附英文原文 117 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D05-gurnee-2026-jacobian-lens.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D05-arXiv-2607.15495.pdf`* — Verbalizable Representations Form a Global Workspace in Language Models （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 模型能说出口的表征，就是它推理所用的吗？</summary>

**直觉与问题 · Question**　原文 4, 16 页

作者主张，语言模型内部存在一小组特殊表征，它们可被报告、按指令保持、用于推理，并能被许多下游计算调用，类似全局工作空间理论中的意识通达。以“会织网的动物有几条腿”为例，蜘蛛一词从未出现，却在中间层的读出中浮现，把它换成蚂蚁，答案就从8变为6（图13）。

The authors claim that a language model keeps a small, privileged set of internal representations it can report, hold on purpose, reason with, and pass to many downstream computations, echoing conscious access in global workspace theory. Consider the prompt about the number of legs on the animal that spins webs. Spider never appears in the text, yet it surfaces in their lens at middle layers, and swapping it for ant changes the answer from 8 to 6 (Figure 13).

**研究方法 · Method**　原文 7–9, 32 页

雅可比透镜考察在第ℓ层残差流h上施加微小扰动后，当前与未来位置的末层残差会如何改变，并对位置和一千条类预训练文本取平均，得到每层一个矩阵Jℓ（图4）。读出为lens(h) = softmax(W_U norm(Jℓ h))，用于对词表排序。W_U Jℓ的每一行是一个词元的透镜向量，J空间即这些向量的稀疏非负组合，图 30 估计的中位占用量约为 25 个方向。这是事后读出，其线性与单词元形式出自分析者的选择。

The Jacobian lens asks how nudging the residual stream h at layer ℓ would shift the final residual at present and future positions, averaged over positions and one thousand pretraining-like prompts (Figure 4). The result is one matrix Jℓ per layer, and lens(h) = softmax(W_U norm(Jℓ h)) ranks vocabulary tokens. Rows of W_U Jℓ are token lens vectors, and the J-space is their sparse nonnegative combinations, with an estimated median occupancy near 25 (Fig. 30). This readout is post hoc, and its linear, single-token form is the analysts' choice.

**关键证据 · Evidence**　原文 18–19 页

最强证据见图16。在90个两跳提示上，作者用均值激活为每个未说出的中间概念构造探针，再拆成J空间部分（约占方差10–15%）与其余部分。仅交换J空间部分，答案在61%的试次中翻转，与原始透镜向量的60%相当。其余部分仅为28%，钳住J空间坐标后降至6%。以输出变化为判据，这支持了因果使用，超出单纯可解码性。

The cleanest test is Figure 16. Across 90 two-hop prompts, the authors built a probe for each unspoken intermediate from mean activations, then split it into a J-space part, about 10–15% of its variance, and a remainder. Swapping only the J-space part flipped the answer on 61% of trials, matching 60% for raw lens vectors. The remainder flipped 28%, falling to 6% when J-space coordinates were clamped. Judged by changed outputs, this supports causal use beyond mere decodability.

**再看一步 · Second result**　原文 22–23 页

图20区分在场与使用。八段未说明语种的文字各配四项任务，语种名称在四项任务中以相近比例出现在透镜读出里。但把西班牙语换成法语的透镜交换，只改变了报告语种和事实类问题，如Hola变为Bonjour，续写仍是流畅的西班牙语，插入语种检测也基本不受影响。可读出的标签可以存在却未被调用，因此正向读出与探针一样，无法证明因果使用。

Figure 20 separates presence from use. Eight passages in an unstated language were paired with four tasks. The language name appeared in lens readouts at comparable rates in all four. Yet a Spanish-to-French lens swap changed explicit naming and fact questions, turning Hola into Bonjour, while continuation stayed fluent Spanish and inserted-language detection was largely unaffected. A readable label can therefore sit in the J-space without being consulted, which is why a positive readout, like a probe, cannot certify causal use.

**结论边界 · Limits**　原文 21, 82 页

透镜只能为单词元概念命名，因此读不出不等于不存在。在泛化测试中，国家类交换在48个非对角格中有42个达到第1名，数字关系类在α = 1时为48个中0个（图68）。作者给出两种解释，模型可能在工作空间之外计算小整数，或其整数表征与数字词元的透镜向量不对齐。同理，前几层近乎空白也可能是透镜在远离输出层处失效。

The lens only names single-token concepts, so absence is ambiguous. In the generalization test, country swaps reached rank 1 in 42 of 48 off-diagonal cells, but number-relation swaps succeeded in 0 of 48 at α = 1 (Figure 68). The authors offer two readings. The model may compute small integers outside the workspace, or its integer code may not align with number-token lens vectors. Similarly, near-empty early layers could reflect the lens failing far from the output layer.

**延伸解读 · Commentary**　本笔记

假如把固定的线性映射 Jℓ h 直接拼在 h 后面，任意线性读出都能把两组权重合并。此时线性可用信息不变。透镜的价值在于指出哪些方向与词表输出敏感性有关。若进一步挑选少数方向并拟合非负系数，才引入新的非线性计算。模型是否也这样计算，还需独立证据。

Append a fixed linear map Jℓ h to h. An unrestricted linear reader can merge the two sets of weights, so its usable information stays fixed. The lens identifies directions related to output sensitivity in a vocabulary basis. Selecting a few directions and fitting nonnegative coefficients adds a nonlinear computation. Whether the model itself performs that computation requires independent evidence.

</details>

### 一句话结论

某些能用词元方向读出的中间概念也能左右模型答案。一个概念是否参与当前任务，必须结合任务和干预效果判断。

### 这篇在回答什么问题

作者主张，语言模型内部存在一小组特殊表征，它们可被报告、按指令保持、用于推理，并能被许多下游计算调用，类似全局工作空间理论中的意识通达。以“会织网的动物有几条腿”为例，蜘蛛一词从未出现，却在中间层的读出中浮现，把它换成蚂蚁，答案就从8变为6（图13）。

### 核心想法和方法

雅可比透镜考察在第ℓ层残差流h上施加微小扰动后，当前与未来位置的末层残差会如何改变，并对位置和一千条类预训练文本取平均，得到每层一个矩阵Jℓ（图4）。读出为lens(h) = softmax(W_U norm(Jℓ h))，用于对词表排序。W_U Jℓ的每一行是一个词元的透镜向量，J空间即这些向量的稀疏非负组合，图 30 估计的中位占用量约为 25 个方向。这是事后读出，其线性与单词元形式出自分析者的选择。

### 关键结果

最强证据见图16。在90个两跳提示上，作者用均值激活为每个未说出的中间概念构造探针，再拆成J空间部分（约占方差10–15%）与其余部分。仅交换J空间部分，答案在61%的试次中翻转，与原始透镜向量的60%相当。其余部分仅为28%，钳住J空间坐标后降至6%。以输出变化为判据，这支持了因果使用，超出单纯可解码性。

图20区分在场与使用。八段未说明语种的文字各配四项任务，语种名称在四项任务中以相近比例出现在透镜读出里。但把西班牙语换成法语的透镜交换，只改变了报告语种和事实类问题，如Hola变为Bonjour，续写仍是流畅的西班牙语，插入语种检测也基本不受影响。可读出的标签可以存在却未被调用，因此正向读出与探针一样，无法证明因果使用。

### 假设和局限

透镜只能为单词元概念命名，因此读不出不等于不存在。在泛化测试中，国家类交换在48个非对角格中有42个达到第1名，数字关系类在α = 1时为48个中0个（图68）。作者给出两种解释，模型可能在工作空间之外计算小整数，或其整数表征与数字词元的透镜向量不对齐。同理，前几层近乎空白也可能是透镜在远离输出层处失效。

### 和「SMT / 涌现」课题的关系

[**讨论 01 §§10.7–10.8**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981539224e5f57a0c0b8a) 区分了固定的线性读出、稀疏拟合与跨任务调用。图 16 研究概念探针的方差，图 30 研究激活相对随机对照多解释的方差，两处百分比的分母与参照不同。

### 延伸解读

假如把固定的线性映射 Jℓ h 直接拼在 h 后面，任意线性读出都能把两组权重合并。此时线性可用信息不变。透镜的价值在于指出哪些方向与词表输出敏感性有关。若进一步挑选少数方向并拟合非负系数，才引入新的非线性计算。模型是否也这样计算，还需独立证据。

### 阅读指引

先看第 7–9 页如何构造透镜，再对照第 18–19 页图 16、第 22–23 页图 20 与第 32 页图 30。分别问交换影响什么、何时失效，以及占用量如何估计。

### 术语表

Jacobian lens　雅可比透镜。用跨上下文平均的局部导数把隐藏状态映射到词表。

J-space　由少量词元透镜向量的非负组合构成的集合。

occupancy　占用量。比较稀疏拟合与随机对照的边际改善所得的方向数估计。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)

**相关阅读**　[讨论 01 第 9 节引用的另一份笔记](https://app.notion.com/p/3c351f3253a9811ea98efd7f093d1f17)
