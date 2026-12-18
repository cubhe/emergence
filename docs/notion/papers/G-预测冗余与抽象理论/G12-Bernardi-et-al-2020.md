# G12｜Bernardi et al. 2020｜The Geometry of Abstraction in the Hippocampus and Prefrontal Cortex｜海马与前额叶皮层中的抽象几何

> Notion 原页：https://www.notion.so/43951f3253a9818688ecd87512c55d30

> 🧭 **隐藏的情境何时能被跨条件读出？**  When can a hidden context be read out across new conditions?

**The Geometry of Abstraction in the Hippocampus and Prefrontal Cortex**  ·  Cell 2020

Silvia Bernardi, Marcus K. Benna, Mattia Rigotti, Jérôme Munuera, Stefano Fusi, C. Daniel Salzman

**原文**  [DOI 10.1016/j.cell.2020.09.031](https://doi.org/10.1016/j.cell.2020.09.031)　·　[PDF](https://www.matrig.net/publications/articles/bernardi2020.pdf)

**形式**　中英双语精读 2 页，另附英文原文 36 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `G12-bernardi-2020-abstraction.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G12-Original.pdf`* — The Geometry of Abstraction in the Hippocampus and Prefrontal Cortex （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 隐藏的情境何时能被跨条件读出？</summary>

**直觉与问题 · Question**　原文 3–4 页

两只猴子在两种情境间无提示切换，每种情境含四种刺激—反应—结果映射。切换后经历一个或多个已变图像，它们对新情境中未见过的图像仍高于随机（图1C），提示其在推断隐藏变量。作者追问海马、DLPFC与ACC如何保存这种变量，并主张这些脑区以既抽象又高维的几何编码多个变量。

Two monkeys switched without warning between two contexts, each a set of four stimulus–response–outcome mappings. After meeting one or more changed images, they performed above chance on images not yet seen in the new context (Figure 1C). This suggests inference about a hidden variable. The authors ask how hippocampus, DLPFC and ACC could store such a variable. They claim these areas encode several variables in a geometry that is both abstract and high-dimensional.

**研究方法 · Method**　原文 5–6 页

抽象被操作性地定义。线性解码器在部分条件上学习一个二元变量，再在未训练的条件上测试，对所有训练/测试划分取平均即为跨条件泛化表现（CCGP）。打散维度（SD）是8个条件全部35种均衡二分的平均线性解码准确率。平行度分数（PS）衡量连接成对条件均值的编码方向之间的余弦（图2、图S1）。

Abstraction is defined operationally. A linear decoder learns a binary variable on some task conditions and is then tested on conditions it never saw. Its accuracy, averaged over all train–test splits, is the cross-condition generalization performance (CCGP). Shattering dimensionality (SD) is the mean linear decoding accuracy over all 35 balanced splits of 8 conditions. The parallelism score (PS) is the cosine between coding directions, which are the vectors linking paired condition means (Figure 2, Figure S1).

**关键证据 · Evidence**　原文 10 页

图6A显示，刺激出现后100ms截止的900ms窗口内，错误试次的情境CCGP比正确试次低，HPC降0.107±0.038，DLPFC降0.0691±0.0303，ACC降0.0651±0.0309。常规解码准确率无显著变化（图6B）。此为相关，不证明因果。

In Figure 6A, during the 900 ms window ending 100 ms after stimulus onset, context CCGP was lower on error than on correct trials. The drop was 0.107 ± 0.038 in HPC, 0.0691 ± 0.0303 in DLPFC and 0.0651 ± 0.0309 in ACC. Standard context decoding accuracy showed no significant change (Figure 6B). This is a correlation, so it does not show that the geometry causes choices.

**再看一步 · Second result**　原文 7–8 页

可解码与抽象可分离。刺激后100–1,000 ms窗口内，DLPFC的情境解码准确率为0.9，CCGP却在随机水平（图5A）。刺激前ACC的情境解码同为0.9，CCGP达0.8。刺激前三区SD均大于0.7，且高于按CCGP匹配的完全因子化模型（图3E）。

Decodability and abstraction can come apart. In the window 100–1,000 ms after stimulus onset, context decoding accuracy was 0.9 in DLPFC, yet its CCGP was at chance (Figure 5A). Before the stimulus, ACC context had the same 0.9 decoding accuracy with a CCGP of 0.8. Meanwhile, pre-stimulus SD exceeded 0.7 in every area. It was also higher than a perfectly factorized model matched for CCGP (Figure 3E).

**结论边界 · Limits**　原文 11–12, 17 页

留出的条件对猴子并不新，CCGP只是真实新情境的替代，作者也承认这一假设。推断也可能来自记录试次序列的查找表，无需显式情境。CCGP只衡量线性迁移，且伪同步群体（分开记录的神经元拼成群体）忽略了神经元间噪声相关。图7网络重现了相似几何，但不能确立相同机制。

Held-out conditions were familiar to the monkeys, so CCGP is only a proxy for genuine novelty, an assumption the authors flag. Inference could also arise from a look-up table of trial sequences that needs no explicit context. CCGP measures linear transfer only. Pseudo-simultaneous populations, built from separately recorded neurons, ignore noise correlations between neurons. The networks in Figure 7 reproduce comparable geometry, which does not establish a shared mechanism.

**延伸解读 · Commentary**　本笔记

我们的解读。当情境的编码方向在不同刺激间平行（图2C），在部分条件上拟合的线性读出也适用于其余条件，读出操作本身因此可被复用。高SD则为新的、特定情境的读出保留余地。作者的思想实验提出，若可塑性过程中几何得以保持，为某情境三个条件学习的新线索可能延及第四个，这尚未检验。

Our interpretation. When context coding directions are parallel across stimuli (Figure 2C), a linear readout fitted on some conditions also applies to the others. The readout itself therefore becomes reusable across conditions. High SD keeps room for new, context-specific readouts. The authors' thought experiment suggests that learning a new cue for three conditions of a context could carry over to the fourth if geometry is preserved during plasticity. This remains untested.

</details>

### 一句话结论

海马与前额叶的群体活动可以同时支持跨条件的抽象读出和大量具体条件的区分。

### 这篇在回答什么问题

两只猴子在两种情境间无提示切换，每种情境含四种刺激—反应—结果映射。切换后经历一个或多个已变图像，它们对新情境中未见过的图像仍高于随机（图1C），提示其在推断隐藏变量。作者追问海马、DLPFC与ACC如何保存这种变量，并主张这些脑区以既抽象又高维的几何编码多个变量。

### 核心想法和方法

抽象被操作性地定义。线性解码器在部分条件上学习一个二元变量，再在未训练的条件上测试，对所有训练/测试划分取平均即为跨条件泛化表现（CCGP）。打散维度（SD）是8个条件全部35种均衡二分的平均线性解码准确率。平行度分数（PS）衡量连接成对条件均值的编码方向之间的余弦（图2、图S1）。

### 关键结果

图6A显示，刺激出现后100ms截止的900ms窗口内，错误试次的情境CCGP比正确试次低，HPC降0.107±0.038，DLPFC降0.0691±0.0303，ACC降0.0651±0.0309。常规解码准确率无显著变化（图6B）。此为相关，不证明因果。

可解码与抽象可分离。刺激后100–1,000 ms窗口内，DLPFC的情境解码准确率为0.9，CCGP却在随机水平（图5A）。刺激前ACC的情境解码同为0.9，CCGP达0.8。刺激前三区SD均大于0.7，且高于按CCGP匹配的完全因子化模型（图3E）。

### 假设和局限

留出的条件对猴子并不新，CCGP只是真实新情境的替代，作者也承认这一假设。推断也可能来自记录试次序列的查找表，无需显式情境。CCGP只衡量线性迁移，且伪同步群体（分开记录的神经元拼成群体）忽略了神经元间噪声相关。图7网络重现了相似几何，但不能确立相同机制。

### 和「SMT / 涌现」课题的关系

第 5 节的 Γ 比较两种读出损失。本文关注在部分条件上拟合的分类器能否迁移到未见条件。共同读出与跨条件泛化有关，两个指标并不等价。

### 延伸解读

我们的解读。当情境的编码方向在不同刺激间平行（图2C），在部分条件上拟合的线性读出也适用于其余条件，读出操作本身因此可被复用。高SD则为新的、特定情境的读出保留余地。作者的思想实验提出，若可塑性过程中几何得以保持，为某情境三个条件学习的新线索可能延及第四个，这尚未检验。

### 阅读指引

先用图 2 理解跨条件划分，再对照图 6A 和 6B 的错误试次。关注训练条件与测试条件是否重合。

### 术语表

CCGP　跨条件泛化表现，在新条件上读出训练时的变量。

parallelism score　平行度，比较不同条件中的编码方向。

shattering dimensionality　可分维度，刻画多种二分标签能被线性区分的程度。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981779750ef1a52751c89)
