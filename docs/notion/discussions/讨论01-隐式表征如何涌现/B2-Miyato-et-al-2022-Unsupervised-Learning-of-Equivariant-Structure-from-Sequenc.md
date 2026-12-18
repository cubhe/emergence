# B2｜Miyato et al. 2022｜Unsupervised Learning of Equivariant Structure from Sequences｜从序列中无监督学习等变结构

> Notion 原页：https://www.notion.so/43951f3253a9818d9e5af2fd437ce392

**Unsupervised Learning of Equivariant Structure from Sequences**

合集编号 A08。完整的中文解读和逐节讲解见 [A08｜Miyato et al. 2022｜Unsupervised Learning of Equivariant Structure from Sequences｜从序列中无监督地学习等变结构](../../papers/A-内容与变换/A08-Miyato-et-al-2022.md)。原文不是开放许可，所以 PDF 只有解读，没有全文译文。

[论文页面 · Source](https://arxiv.org/abs/2210.05972)　[英文原文 · PDF](https://arxiv.org/pdf/2210.05972)

> 📖 **只学预测未来，能否自己找出对称结构？**
> Can predicting the future alone uncover hidden symmetry?
>

**问题与直觉 · Question**　原文 PDF · Paper 1, 3

设想一段视频里，一个数字在匀速旋转、变色和平移，每段视频的速度各不相同。作者主张，训练编码器—解码器用潜空间里的一个线性矩阵外推未来帧，模型就会近似学到等变结构。等变的意思是同一变换无论作用在哪张起始图像上，都对应同一个潜空间矩阵。再对这些矩阵做同时块对角化，各个块会分别对应独立的变化因素。

Picture a clip in which a digit rotates, shifts hue and translates at a constant speed, with the speed differing across clips. The authors claim that training an encoder-decoder to extrapolate such clips with one linear matrix in latent space yields a nearly equivariant code. Equivariant means the same transformation maps to the same latent matrix regardless of the starting image. Jointly block-diagonalizing these matrices then exposes blocks tied to separate factors of variation.

**方法 · Method**　原文 PDF · Paper 4–5

编码器Φ把每帧图像映射为a×m矩阵，实验中为16×256。对每段序列，用前Tc帧的编码求最小二乘转移矩阵M* = H₊₁H₊₀†，其中†表示伪逆。随后把M*的幂作用于最后一帧编码，经解码器Ψ预测之后的帧，并只在这些未见过的帧上计算误差。由于M*有闭式解，梯度可端到端传回Φ和Ψ，作者称之为元序列预测（MSP）。

The encoder Φ maps each frame to an a×m matrix, 16×256 in experiments. For each sequence, the first Tc encoded frames give a least-squares transition M* = H₊₁H₊₀†, where † denotes the pseudo-inverse. Powers of M* applied to the last conditioning code are decoded by Ψ to predict later frames, and the loss is computed only on those unseen frames. Because M* has a closed form, gradients flow end to end into Φ and Ψ, a scheme named meta-sequential prediction (MSP).

**关键证据 · Evidence**　原文 PDF · Paper 8

图 6b 在 3DShapes 上比较两种预测。看两帧预测下一帧，NeuralM* 与 MSP 的误差为 2.09 和 2.74。用一段序列估计变换，再换到同样变化、不同起点的另一段序列，误差变成 217.73 和 2.87。前一种方法在原序列上稍占优势，换个起点却失去了优势。

Figure 6b compares two predictions on 3DShapes. Given two frames to predict a third, NeuralM* and MSP achieve errors of 2.09 and 2.74. Estimate the transformation on one sequence and use it on another with the same transformation but a different starting point, and the errors become 217.73 and 2.87. The small predictive advantage of NeuralM* disappears under transfer.

**再看一步 · A second result**　原文 PDF · Paper 9, 21

第二项证据来自同时块对角化。作者学习一个公共基变换U，使所有M*同时接近块对角。在3DShapes上，只保留一个块、其余位置设为单位阵再外推，生成序列主要只改变地板色、墙色、物体色、大小或朝向中的一个。这提示线性外推目标本身可能带出分解结构。不过块与因素的对应由人工观察确定，证据主要是定性的。

A second line of evidence comes from simultaneous block-diagonalization. The authors learn one change of basis U that makes all M* nearly block-diagonal. On 3DShapes, keeping a single block and setting the rest to identity before extrapolating changes mainly one of floor hue, wall hue, object hue, scale or orientation. This suggests the linear prediction objective alone can expose factorized structure, although the authors matched blocks to factors manually by inspection, so the evidence is largely qualitative.

**结论边界 · Limits**　原文 PDF · Paper 10, 27

理论在G为紧致可交换李群且m>a 等假设下保证同一轨道内M一致，跨轨道仅保证彼此相似，完全等变只是实验观察。方法还假设变换可逆。在ShapeNet三维旋转序列上，物体部分被遮挡，变换不可逆，模型预测失败。另外3DShapes没有划分训练集和测试集，低等变误差也可能部分来自对训练样本的记忆。

The theory guarantees a consistent M within an orbit under assumptions including that G is a compact commutative Lie group and m>a, and across orbits it guarantees only similarity, so full equivariance is an empirical observation. The method also assumes invertible transitions. On rotating ShapeNet objects, occlusion makes transitions non-invertible and prediction fails. Moreover, 3DShapes had no train-test split, so its low equivariance error may partly reflect memorized training examples.

**实验设想 · Proposed test**

我们提议在3DShapes上操纵因素速度的耦合。A组各因素速度独立采样，B组令地板色与墙色速度恒等，其余设置相同。在速度独立的留出序列上比较Lpequiv、外推误差，以及块对角化后两种颜色是否分属不同块。若B组仍分开且能外推，说明MSP能超出训练中的共变。若两者合并且外推失败，说明块结构只反映数据中出现过的变换。

We propose manipulating velocity coupling in 3DShapes. Group A samples factor velocities independently, while group B always ties floor-hue and wall-hue velocities, with all other settings matched. On held-out sequences with independent velocities, we compare Lpequiv, extrapolation error, and whether the two hues fall into separate blocks after block-diagonalization. Separate blocks with good extrapolation in B would suggest MSP generalizes beyond training covariation. Merged blocks with failure would suggest the blocks reflect only transitions seen in data.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

<details><summary>中文解读 PDF · Commentary</summary>

> 📎 *pdf: `A08-miyato-2022-equivariant-structure-sequences.pdf`* （Notion 附件，未随仓库导出）

</details>
