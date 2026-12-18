# C10｜Bhalla et al. 2026｜Do Sparse Autoencoders Capture Concept Manifolds?｜稀疏自编码器能捕捉概念流形吗？

> Notion 原页：https://www.notion.so/43951f3253a9812195d7f08199c44e5d

> 🧭 **稀疏自编码器能否完整捕获概念流形？**  Do sparse autoencoders keep concept manifolds whole?

**Do Sparse Autoencoders Capture Concept Manifolds?**  ·  arXiv 2026

Usha Bhalla, Thomas Fel, Can Rager, Sheridan Feucht, Tal Haklay, Daniel Wurgaft, Siddharth Boppana, Matthew Kowal, Vasudev Shyam, Owen Lewis, Thomas McGrath, Jack Merullo, Atticus Geiger, Ekdeep Singh Lubana

**原文**  [arXiv 2604.28119](https://arxiv.org/abs/2604.28119)　·　[PDF](https://arxiv.org/pdf/2604.28119)

**形式**　中英双语精读 2 页，另附英文原文 33 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `C10-bhalla-2026-manifolds.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `C10-Original.pdf`* — Do Sparse Autoencoders Capture Concept Manifolds? （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 稀疏自编码器能否完整捕获概念流形？</summary>

**直觉与问题 · Question**　原文 1–2 页

设想一周七天在Llama3.1-8B第19层排成一个圆（图2）。稀疏自编码器用少数活跃字典原子重写激活，既可用两个原子张成圆所在平面，也可让许多特征各管一天附近。作者认为两者原理上都可行，但训练出的模型多处于称为“稀释”的碎片化混合状态，单个特征因而难以显出这个圆。

Imagine the seven weekdays, which Llama3.1-8B layer 19 arranges on a circle (Fig. 2). A sparse autoencoder rewrites activations as a few active dictionary atoms. It could span the circle's plane with two atoms, or let many features each cover the region near one day. The authors argue both are possible in principle, yet trained SAEs mostly sit in a fragmented mixture called dilution, so a single feature rarely reveals the circle.

**研究方法 · Method**　原文 5 页

激活被设为x=Σf_i(m_i)，即少数低维流形上点之和（定义2），取射线时即为线性表示假说。捕获指固定的至多k_M个原子能在误差ε内重建流形每一点（定义3）。定理1表明，若k个原子张成其子空间、原子彼此重叠小（µ<1/(2k−1)）且重建误差≤λ，理想化解码器以O(λ)精度捕获。

Activations are modeled as x = Σ f_i(m_i), a sum of points on a few low-dimensional manifolds (Definition 2), with rays giving the linear representation hypothesis. Capture means one fixed set of at most k_M atoms rebuilds every manifold point within ε (Definition 3). Theorem 1 guarantees this for an idealized decoder when k atoms span the manifold's subspace, atoms overlap little (µ < 1/(2k−1)), and reconstruction error stays ≤ λ, giving precision O(λ).

**关键证据 · Evidence**　原文 7–8 页

作者在Llama3.1-8B第19层训练五种SAE（扩展8或16倍，稀疏度64、128或256），仅分析方差解释率高于0.85者。限用贪心选出的n个原子重建各流形时，方差解释率随n上升，却远超流形环境维数才趋平（图6），说明无紧凑张成原子组，属稀释。此结果只涉及重建，不涉及模型使用。

The authors trained five SAE architectures on Llama3.1-8B layer 19 (expansion 8 or 16, sparsity 64, 128 or 256) and analyzed those with variance explained above 0.85. When each manifold is restricted to n greedily chosen atoms, variance explained rises with n but plateaus well beyond the manifold's ambient dimension (Fig. 6). This indicates no compact spanning group, which the authors read as dilution. This concerns reconstruction, not model use.

**再看一步 · Second result**　原文 10–11 页

作者对二值化编码拟合成对Ising模型（式4）来给原子分组，耦合J_ij表示其余原子给定时两原子的依赖。铺砌原子方向未必相近，故看共同激活。三个流形上，Ising耦合与条件共激活分块最清晰，解码器余弦和Pearson相关失败（图9）。流程还提出认知不确定性流形（图10），仅为待检验假说。

To group atoms, the authors fit a pairwise Ising model (Eq. 4) to binarized codes, so each coupling J_ij reflects two atoms' dependence given all others. Since tiling atoms need not point alike, firing statistics matter. On three manifolds, Ising couplings and conditional co-activation gave the cleanest blocks, whereas decoder cosine and Pearson correlation failed (Fig. 9). The pipeline also proposed an epistemic-uncertainty manifold (Fig. 10), a hypothesis awaiting testing.

**结论边界 · Limits**　原文 2, 5 页

定理1假设一个理想化的稀疏恢复解码器，训练出的编码器可能达不到，附录D讨论了这一差距。作者把低维概念流形当作工作假设。若模板提示词引入了真实的额外维度，受限重建也可能较晚趋平，未必源于SAE冗余。图2的激活引导在PCA质心间移动，因此单个SAE特征的因果作用仍未检验。

Theorem 1 assumes an idealized sparse-recovery decoder, and trained encoders may fall short of it, a gap App. D discusses. The authors treat low-dimensional concept manifolds as a working assumption. If template prompts add genuine extra dimensions, restricted fits could plateau late without SAE redundancy. The Fig. 2 steering moves between PCA centroids, so it leaves the causal role of single SAE features untested.

**延伸解读 · Commentary**　本笔记

按我们的解读，图2沿PCA路径的平滑引导与一种编码相容，即“前进一天”这类位移可在各位置及共享该流形的情境中复用。稀释的SAE描述把该操作拆成许多局部片段，易让人误以为某区域的学习只留在局部。附录B.3中各SAE流形坐标一致，提示复用宜在共享几何层面判断。

In our interpretation, smooth steering along PCA paths (Fig. 2) fits a code where one shift, such as advancing one weekday, could be reused at every position and across contexts sharing the manifold. A diluted SAE description splits that single operation into many tile-specific pieces, so feature-level analyses might misleadingly suggest that learning in one region stays local. Cross-SAE agreement on manifold coordinates (App. B.3) suggests reuse is best judged in shared geometry.

</details>

### 一句话结论

稀疏自编码器既可能用一组方向覆盖整个概念流形，也可能用许多局部特征拼起来。单看一个特征容易漏掉整体结构。

### 这篇在回答什么问题

设想一周七天在Llama3.1-8B第19层排成一个圆（图2）。稀疏自编码器用少数活跃字典原子重写激活，既可用两个原子张成圆所在平面，也可让许多特征各管一天附近。作者认为两者原理上都可行，但训练出的模型多处于称为“稀释”的碎片化混合状态，单个特征因而难以显出这个圆。

### 核心想法和方法

激活被设为x=Σf_i(m_i)，即少数低维流形上点之和（定义2），取射线时即为线性表示假说。捕获指固定的至多k_M个原子能在误差ε内重建流形每一点（定义3）。定理1表明，若k个原子张成其子空间、原子彼此重叠小（µ<1/(2k−1)）且重建误差≤λ，理想化解码器以O(λ)精度捕获。

### 关键结果

作者在Llama3.1-8B第19层训练五种SAE（扩展8或16倍，稀疏度64、128或256），仅分析方差解释率高于0.85者。限用贪心选出的n个原子重建各流形时，方差解释率随n上升，却远超流形环境维数才趋平（图6），说明无紧凑张成原子组，属稀释。此结果只涉及重建，不涉及模型使用。

作者对二值化编码拟合成对Ising模型（式4）来给原子分组，耦合J_ij表示其余原子给定时两原子的依赖。铺砌原子方向未必相近，故看共同激活。三个流形上，Ising耦合与条件共激活分块最清晰，解码器余弦和Pearson相关失败（图9）。流程还提出认知不确定性流形（图10），仅为待检验假说。

### 假设和局限

定理1假设一个理想化的稀疏恢复解码器，训练出的编码器可能达不到，附录D讨论了这一差距。作者把低维概念流形当作工作假设。若模板提示词引入了真实的额外维度，受限重建也可能较晚趋平，未必源于SAE冗余。图2的激活引导在PCA质心间移动，因此单个SAE特征的因果作用仍未检验。

### 和「SMT / 涌现」课题的关系

C07 从稀疏活动中构造连贯坐标。这篇从已训练的稀疏字典反过来问，哪些特征合起来才构成一个有组织的概念。字典分解与模型实际采用的更新操作还隔着一步。

### 延伸解读

按我们的解读，图2沿PCA路径的平滑引导与一种编码相容，即“前进一天”这类位移可在各位置及共享该流形的情境中复用。稀释的SAE描述把该操作拆成许多局部片段，易让人误以为某区域的学习只留在局部。附录B.3中各SAE流形坐标一致，提示复用宜在共享几何层面判断。

### 阅读指引

先看局部覆盖和全局张成两种解，再读图 6 的重构曲线。区分单个原子的可解释性与整组原子的几何。

### 术语表

atom　字典原子，解码器中的一个特征方向。

local tiling　局部覆盖，用不同原子表征流形的不同区域。

dilution　分散现象，概念结构散布在多个不完整的特征组中。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981acac93de5f69773f70)
