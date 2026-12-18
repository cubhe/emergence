# G14｜Mill & Cole 2025｜Dynamically shifting from compositional to conjunctive brain representations supports cognitive task learning｜认知练习中从组合式表征到特定组合的整体编码

> Notion 原页：https://www.notion.so/43951f3253a9817baa44f2a0dc9ecbce

> 🧭 **练习会把可复用的规则编码变成任务专属编码吗？**  Does practice turn reusable rule codes into task-specific ones?

**Dynamically shifting from compositional to conjunctive brain representations supports cognitive task learning**  ·  Nat. Commun. 2025

Ravi D. Mill, Michael W. Cole

**原文**  [DOI 10.1038/s41467-025-65041-2](https://doi.org/10.1038/s41467-025-65041-2)　·　[PDF](https://www.nature.com/articles/s41467-025-65041-2.pdf)

**形式**　中英双语精读 2 页，另附英文原文 24 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `G14-mill-2025-conjunctive.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G14-Original.pdf`* — Dynamically shifting from compositional to conjunctive brain representations supports cognitive task learning （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 练习会把可复用的规则编码变成任务专属编码吗？</summary>

**直觉与问题 · Question**　原文 1, 5 页

设想第一次被告知，判断两次刺激对“是年轻面孔吗”的回答是否相同，并用左手食指作答。每条规则都很熟悉，所以能立刻组合使用。Mill与Cole追问练习会改变什么。他们对44名成人的fMRI数据提示，大脑会从可复用的组合式规则编码，逐渐转向任务专属的联合式编码。

Imagine being told, for the first time, to check whether two probes give the same answer to 'young face?' and to reply with your left index finger. Each rule is familiar, so you can combine them at once. Mill and Cole ask what changes with practice. Their fMRI data from 44 adults suggest a shift from reusable rule codes, called compositional, toward task-specific codes, called conjunctive.

**研究方法 · Method**　原文 18 页

每个任务由一条感觉规则、一条逻辑规则和一条运动规则组成。作者在另一次扫描中，对含有某条规则的新任务激活模式取平均，得到模板X1、X2、X3，三者相乘得到非线性的联合模板。随后用稳健回归，把 Yt = β1X1 + β2X2 + β3X3 + β4X1·X2·X3 + C 拟合到每个练习区块的脑区模式（式1）。β1至β3衡量组合强度，β4衡量联合强度。

Each task combines one sensory, one logic and one motor rule. For each rule, the authors averaged activation patterns from novel tasks in a separate session, giving templates X1, X2 and X3. Multiplying them gives X1·X2·X3, a nonlinear conjunctive template. Robust regression fits Yt = β1X1 + β2X2 + β3X3 + β4X1·X2·X3 + C to a region's pattern in each practice block (Eq. 1). β1–β3 index compositional strength and β4 conjunctive strength.

**关键证据 · Evidence**　原文 4, 11 页

图5A中，作者为每名被试拟合了36个练习区块上联合强度的线性斜率。皮层平均斜率为正，t(43) = 2.70，p = 0.009，Cohen's d = 0.41。皮层下斜率为负，t(43) = −2.77，p = 0.008，两者差异可靠。组合强度的斜率在皮层下降，t(43) = −5.68。这一结果确立了拟合模板权重在会话内呈相反趋势，但并未说明驱动这些趋势的原因。

In Fig. 5A, the authors fit a linear slope to each subject's conjunctive strength across 36 Practice blocks. The cortical average slope was positive, t(43) = 2.70, p = 0.009, Cohen's d = 0.41, while the subcortical slope was negative, t(43) = −2.77, p = 0.008, a reliable difference. Compositional slopes fell in cortex, t(43) = −5.68. This establishes opposite within-session trends in the fitted template weights, without showing what drives them.

**再看一步 · Second result**　原文 6, 14 页

图7把编码与表征几何联系起来。神经任务相似性指每个区块中四个练习任务激活模式之间的平均Spearman相关，它随练习下降，提示出现了模式分离。跨区块来看，皮层联合越强，相似性越低，t(43) = −24.26。组合编码减弱也伴随相似性降低，皮层为t(43) = 39.74。由于两项指标都随时间变化，这种关联本身无法证明联合编码导致了分离。

Fig. 7 links the codes to geometry. Neural task similarity, the average Spearman correlation between the four practiced tasks' patterns in a block, fell over practice, a sign of pattern separation. Across blocks, stronger cortical conjunctions went with lower similarity, t(43) = −24.26, and compositional weakening also tracked lower similarity, t(43) = 39.74 in cortex. Because both measures change with time, this association alone cannot show that conjunctions cause separation.

**结论边界 · Limits**　原文 4, 6 页

联合权重依赖单一模型，即由新任务模板相乘得到的交互项。皮层早期估计为负，作者借助补充图S5的模拟，将其解释为组合编码之间的干扰。由于新任务从不重复，另一种独立的联合编码测量方法无法使用。测试会话开始时，组合编码短暂回升（图S7），提示它也反映认知负荷，而不仅仅反映新颖性。研究中没有干预实验来检验因果作用。

The conjunctive weight depends on one model, a product of templates taken from novel tasks. Early cortical estimates were negative, which the authors interpret, using simulations in Fig. S5, as interference among compositions. An independent conjunctive measure could not be applied because novel tasks were never repeated. Compositions also returned briefly at the start of the Test session (Fig. S7), suggesting they track cognitive demand as well as novelty. No intervention tested causal use.

**延伸解读 · Commentary**　本笔记

按我们的理解，本文把复用表述为一种几何权衡。组合编码让习得的规则操作能在新的任务组合中再次调用。联合编码则能分离任务、减少干扰，代价是削弱这种复用能力。练习驱动的可塑性或许会把任务从共享子空间移向专属子空间。拟合得到的模板权重只表明某种结构存在，下游回路是否真正复用它，仍有待因果检验。

In our interpretation, this paper frames reuse as a geometric trade-off. Compositional codes let a learned rule operation be redeployed in new task combinations, while conjunctive codes separate tasks and reduce interference at the cost of that reuse. Practice-driven plasticity may thus move a task from a shared subspace to a dedicated one. A fitted template weight shows a structure is present, yet whether downstream circuits actually reuse it remains an open, causal question.

</details>

### 一句话结论

人类学习复杂任务时，组合式编码与特定规则组合的整体编码会随练习改变。后者的增强与干扰减少和表现改善有关。

### 这篇在回答什么问题

设想第一次被告知，判断两次刺激对“是年轻面孔吗”的回答是否相同，并用左手食指作答。每条规则都很熟悉，所以能立刻组合使用。Mill与Cole追问练习会改变什么。他们对44名成人的fMRI数据提示，大脑会从可复用的组合式规则编码，逐渐转向任务专属的联合式编码。

### 核心想法和方法

每个任务由一条感觉规则、一条逻辑规则和一条运动规则组成。作者在另一次扫描中，对含有某条规则的新任务激活模式取平均，得到模板X1、X2、X3，三者相乘得到非线性的联合模板。随后用稳健回归，把 Yt = β1X1 + β2X2 + β3X3 + β4X1·X2·X3 + C 拟合到每个练习区块的脑区模式（式1）。β1至β3衡量组合强度，β4衡量联合强度。

### 关键结果

图5A中，作者为每名被试拟合了36个练习区块上联合强度的线性斜率。皮层平均斜率为正，t(43) = 2.70，p = 0.009，Cohen's d = 0.41。皮层下斜率为负，t(43) = −2.77，p = 0.008，两者差异可靠。组合强度的斜率在皮层下降，t(43) = −5.68。这一结果确立了拟合模板权重在会话内呈相反趋势，但并未说明驱动这些趋势的原因。

图7把编码与表征几何联系起来。神经任务相似性指每个区块中四个练习任务激活模式之间的平均Spearman相关，它随练习下降，提示出现了模式分离。跨区块来看，皮层联合越强，相似性越低，t(43) = −24.26。组合编码减弱也伴随相似性降低，皮层为t(43) = 39.74。由于两项指标都随时间变化，这种关联本身无法证明联合编码导致了分离。

### 假设和局限

联合权重依赖单一模型，即由新任务模板相乘得到的交互项。皮层早期估计为负，作者借助补充图S5的模拟，将其解释为组合编码之间的干扰。由于新任务从不重复，另一种独立的联合编码测量方法无法使用。测试会话开始时，组合编码短暂回升（图S7），提示它也反映认知负荷，而不仅仅反映新颖性。研究中没有干预实验来检验因果作用。

### 和「SMT / 涌现」课题的关系

第 10 节需要这一反例。任务之间存在干扰时，练习可能使它们分得更开。理论上应同时解释共享与专门化。

### 延伸解读

按我们的理解，本文把复用表述为一种几何权衡。组合编码让习得的规则操作能在新的任务组合中再次调用。联合编码则能分离任务、减少干扰，代价是削弱这种复用能力。练习驱动的可塑性或许会把任务从共享子空间移向专属子空间。拟合得到的模板权重只表明某种结构存在，下游回路是否真正复用它，仍有待因果检验。

### 阅读指引

先读任务和模板的定义，再看图 5A 的皮层与皮层下趋势。区分拟合权重、表现改善和因果机制。

### 术语表

compositional code　组合式编码，不同任务可以沿用单项规则。

conjunctive code　联合编码，区分具体规则组合。

interference　干扰，共用成分使不同任务相互影响。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981b3b2fcc4f50c0cf9a8)
