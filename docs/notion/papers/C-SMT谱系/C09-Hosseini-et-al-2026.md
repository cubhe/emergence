# C09｜Hosseini et al. 2026｜Context Structure Reshapes the Representational Geometry of Language Models｜上下文结构如何重塑语言模型的表征几何

> Notion 原页：https://www.notion.so/43951f3253a981efa89ce0bf40d7d5e4

> 🧭 **上下文学习何时让模型表征轨迹变直？**  When does in-context learning straighten an LLM's trajectories?

**Context Structure Reshapes the Representational Geometry of Language Models**  ·  arXiv 2026

Eghbal A. Hosseini, Yuxuan Li, Yasaman Bahri, Declan Campbell, Andrew Kyle Lampinen

**原文**  [arXiv 2601.22364](https://arxiv.org/abs/2601.22364)　·　[PDF](https://arxiv.org/pdf/2601.22364)

**形式**　中英双语精读 2 页，另附英文原文 21 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `C09-hosseini-2026-context.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `C09-Original.pdf`* — Context Structure Reshapes the Representational Geometry of Language Models （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 上下文学习何时让模型表征轨迹变直？</summary>

**直觉与问题 · Question**　原文 1–2 页

设想平滑连贯的自然视频。前人研究报告，人类视觉把这类序列表征得更直，便于线性外推。本文问Gemma 2在上下文学习中是否也会拉直轨迹。在故事文本和网格世界随机游走中，更长上下文确实带来拉直。在少样本问答任务里，拉直只出现在模板词元上，作者据此认为模型拥有一套不同策略。

Picture a video where each frame follows smoothly from the last. Prior work the authors cite reports that human vision represents such sequences as straighter paths, which eases linear extrapolation. The authors ask whether Gemma 2 straightens trajectories while learning in context. Longer context does straighten them in story text and grid-world walks. In few-shot question–answer tasks, straightening appears only in template tokens, which the authors read as a toolkit of distinct strategies.

**研究方法 · Method**　原文 5 页

每个词元在某层残差流中的激活是一个点，一段序列便连成一条轨迹。相邻步长向量为vₖ = xₖ₊₁ − xₖ，局部曲率是相邻两步的夹角，即其余弦的反余弦。夹角取平均得到序列曲率，拉直量等于第一层曲率减去第p层曲率，单位为度。网格任务的行为则比较邻居与非邻居词元的logit。

Each token's residual-stream activation at a layer is a point, so a sentence traces a path. The step vector is vₖ = xₖ₊₁ − xₖ, and local curvature is the angle between consecutive steps, the arccos of their cosine. Averaging angles gives sequence curvature, and straightening is curvature at the first layer minus curvature at layer p, in degrees. Grid-world behavior is scored by comparing logits for true graph neighbors versus non-neighbors.

**关键证据 · Evidence**　原文 8 页

在6×6网格世界（图3）中，置于上下文后段的测试游走在中间层（L15–25）的拉直量（度）高于置于前段者（t = −7.46，p < 0.001，d = 0.75）。在64至1024个词元的上下文长度范围内，拉直量与邻居logit的皮尔逊相关r = 0.99，与邻居减非邻居logit差的相关r = 0.87。这表明两者紧密共变，但未经因果检验。

In the 6 × 6 grid world (Fig. 3), test walks placed late in context showed more middle-layer (L15–25) straightening (degrees) than walks placed early (t = −7.46, p < 0.001, d = 0.75). Across context lengths from 64 to 1024 tokens, straightening tracked neighbor logits with Pearson r = 0.99 and the neighbor minus non-neighbor logit difference with r = 0.87. This shows tight covariation, without a causal test.

**再看一步 · Second result**　原文 9–10 页

潜在网格（图5）针对隐变量。随机游走发生在4×4的父节点格子上，模型只看到每个节点四个语义相近子词中的一个。某些子词间的转移在上下文中被扣留，只在测试时出现。模型仍给潜在邻居更高logit，且长上下文下这些推断转移拉直更多（t = −6.0，p < 0.001，d = 0.6）。这不支持单纯记忆词对的解释。

The latent grid (Fig. 5) targets a hidden variable. Walks run over a 4 × 4 lattice of parent nodes, yet the model sees only one of four semantically similar child words per node. Some child-to-child transitions were withheld from context and shown only at test. Gemma still gave latent neighbors higher logits, and those inferred transitions straightened more with long context (t = −6.0, p < 0.001, d = 0.6). This argues against pair memorization.

**结论边界 · Limits**　原文 11–12 页

拉直并非普遍现象。在国家—首都少样本任务（图6B）中，答案前的格式词元随示例增多而拉直（F = 152.7，p < 0.001），答案词元则无变化（F = 0.67，p = 0.72）。谜语任务（图7B）的答案阶段拉直反而下降。另一种解释是拉直反映的是格式可预测性，而非任务学习。证据仅为相关性，限于Gemma 2，少样本分析只用答对的样本。

Straightening is not universal. In the Country-Capital few-shot task (Fig. 6B), formatting tokens before each answer straightened with more shots (F = 152.7, p < 0.001), whereas answer tokens did not change (F = 0.67, p = 0.72). In riddles (Fig. 7B) answer-phase straightening fell. One alternative is that straightening tracks predictable formatting rather than task learning. The evidence is correlational, limited to Gemma 2, and few-shot analyses use only correct trials.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。更直的轨迹或许让同一个线性读出或外推步骤在多种上下文中复用，这与网格中已见转移和推断转移共享同一几何特征相符。少样本中的分离提示，复用国家到首都这类映射可能依赖另一种表征形式，因此一种操作的共享几何不意味着另一种操作可迁移。可逆或可解码的状态也未必能被线性使用。

Our interpretation. Straight trajectories may let a single linear readout or extrapolation step serve many contexts, consistent with the shared signature for observed and inferred grid transitions. The few-shot dissociation suggests that reusing a mapping such as Country to Capital may draw on a different format, so a shared geometry for one operation need not imply transfer of another. Invertible or decodable states still may not be linearly usable.

</details>

### 一句话结论

在 Gemma 2 的连续预测任务里，更长上下文常伴随更直的轨迹。少样本任务中的拉直则依赖序列所在阶段。

### 这篇在回答什么问题

设想平滑连贯的自然视频。前人研究报告，人类视觉把这类序列表征得更直，便于线性外推。本文问Gemma 2在上下文学习中是否也会拉直轨迹。在故事文本和网格世界随机游走中，更长上下文确实带来拉直。在少样本问答任务里，拉直只出现在模板词元上，作者据此认为模型拥有一套不同策略。

### 核心想法和方法

每个词元在某层残差流中的激活是一个点，一段序列便连成一条轨迹。相邻步长向量为vₖ = xₖ₊₁ − xₖ，局部曲率是相邻两步的夹角，即其余弦的反余弦。夹角取平均得到序列曲率，拉直量等于第一层曲率减去第p层曲率，单位为度。网格任务的行为则比较邻居与非邻居词元的logit。

### 关键结果

在6×6网格世界（图3）中，置于上下文后段的测试游走在中间层（L15–25）的拉直量（度）高于置于前段者（t = −7.46，p < 0.001，d = 0.75）。在64至1024个词元的上下文长度范围内，拉直量与邻居logit的皮尔逊相关r = 0.99，与邻居减非邻居logit差的相关r = 0.87。这表明两者紧密共变，但未经因果检验。

潜在网格（图5）针对隐变量。随机游走发生在4×4的父节点格子上，模型只看到每个节点四个语义相近子词中的一个。某些子词间的转移在上下文中被扣留，只在测试时出现。模型仍给潜在邻居更高logit，且长上下文下这些推断转移拉直更多（t = −6.0，p < 0.001，d = 0.6）。这不支持单纯记忆词对的解释。

### 假设和局限

拉直并非普遍现象。在国家—首都少样本任务（图6B）中，答案前的格式词元随示例增多而拉直（F = 152.7，p < 0.001），答案词元则无变化（F = 0.67，p = 0.72）。谜语任务（图7B）的答案阶段拉直反而下降。另一种解释是拉直反映的是格式可预测性，而非任务学习。证据仅为相关性，限于Gemma 2，少样本分析只用答对的样本。

### 和「SMT / 涌现」课题的关系

把第 3 节的轨迹拉直当作局部现象来读。重复提示模板本身就能形成节奏。要解释内容计算，必须与模板位置分开。

### 延伸解读

以下为我们的解读。更直的轨迹或许让同一个线性读出或外推步骤在多种上下文中复用，这与网格中已见转移和推断转移共享同一几何特征相符。少样本中的分离提示，复用国家到首都这类映射可能依赖另一种表征形式，因此一种操作的共享几何不意味着另一种操作可迁移。可逆或可解码的状态也未必能被线性使用。

### 阅读指引

先比较图 3 和图 5 的随机游走。最后在少样本问答中把重复模板和待预测内容分开看。

### 术语表

in-context learning　上下文学习，借助当前提示中的信息改变预测。

latent graph　潜在图，决定哪些状态可以相继出现。

trajectory curvature　表征轨迹的弯曲程度。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981acac93de5f69773f70)
