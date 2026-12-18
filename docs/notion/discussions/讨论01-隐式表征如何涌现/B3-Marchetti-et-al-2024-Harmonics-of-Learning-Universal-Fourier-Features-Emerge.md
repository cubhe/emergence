# B3｜Marchetti et al. 2024｜Harmonics of Learning: Universal Fourier Features Emerge in Invariant Networks｜不变网络何时会学出傅里叶特征

> Notion 原页：https://www.notion.so/43951f3253a98145a20ef04d0a0c9ae2

**Harmonics of Learning: Universal Fourier Features Emerge in Invariant Networks**

合集编号 A13。完整的中文解读和全文中英对照见 [A13｜Marchetti et al. 2024｜Harmonics of Learning: Universal Fourier Features Emerge in Invariant Networks｜学习的谐波：普适的傅里叶特征在不变网络中涌现](../../papers/A-内容与变换/A13-Marchetti-et-al-2024.md)（原文为 CC BY 4.0）。

[论文页面 · Source](https://proceedings.mlr.press/v247/marchetti24a.html)　[英文原文 · PDF](https://proceedings.mlr.press/v247/marchetti24a/marchetti24a.pdf)

> 📖 **何时能从不变性推出傅里叶结构？**
> When does invariance imply Fourier structure?
>

**问题与直觉 · Question**　原文 PDF · Paper 1, 3

若训练网络在图像旋转时保持输出不变，某些模型的权重会呈现圆谐波的样貌，图1用前人数据展示了这一现象。作者为此给出解释，并在一定条件下证明，某类模型若对有限群不变，每个权重分量都等于该群的一个谐波再乘以一个线性变换。若权重正交归一，在相应线性变换的意义下，可恢复群傅里叶变换。

Train a network to give the same output when an image is rotated, and its first-layer weights may come to look like circular harmonics, as Figure 1 illustrates with data from earlier work. The authors explain why and prove it under stated conditions. If a model of a certain kind is invariant to a finite group, each weight component equals a harmonic of that group up to a linear map. With orthonormal weights, one can recover the group Fourier transform up to linear transformations.

**方法 · Method**　原文 PDF · Paper 6–7

若两组范数相同的权重给出同一函数，而每个单元只相差一个酉旋转，模型就具有酉对称性。伴随性质说明，把输入平移g等价于把权重平移g⁻¹。于是输入不变性使平移后的权重彼此等价，这些酉算子按群的规律复合。定理10由此给出W_i(g)=W_i′ρ_i(g)†，当每个单元的映射为满射时，ρ_i是不可约表示。

A model has unitary symmetries when two weight sets of equal norm that give the same function differ only by a unitary rotation within each unit. The adjunction property says shifting the input by g equals shifting the weights by g⁻¹. Input invariance then makes shifted weights equivalent, the unitaries compose like group elements, and Theorem 10 gives W_i(g) = W_i′ ρ_i(g)†, where ρ_i is an irreducible representation if each unit's map is surjective.

**关键证据 · Evidence**　原文 PDF · Paper 12–13

作者用对比学习训练功率谱网络，并用惩罚项推动权重趋向酉矩阵。数据是高斯信号与其经群变换的副本，再叠加各向同性高斯噪声。表格准确率指20次训练中，恢复出的乘法表在重新标号后与真实群一致的比例。对C5和C6，噪声标准差在约0.5以内时准确率保持较高，随后急剧下降。这支持该专门设计模型的群恢复具有稳健性，与定理17一致。

A Power-Spectral Network was trained contrastively, with a penalty pushing weights toward unitarity, on Gaussian signals paired with group-shifted copies plus isotropic Gaussian noise. Table accuracy, the fraction of 20 training runs whose recovered multiplication table matched the true group up to relabeling, stayed high up to roughly 0.5 noise standard deviation and then fell sharply, shown for C5 and C6. This supports robustness of recovery for this designed model, consistent with Theorem 17.

**再看一步 · A second result**　原文 PDF · Paper 9–10

这一结论还延伸到深度网络。命题15把网络写成复数第一层、逐坐标激活和其后的实数层，第一层单元正交归一。若后续层在激活零点附近局部仿射且系数互异非零，ReLU类网络常满足此条件，并且激活函数在零点的混合二阶导数非零，模型就具有酉对称性。于是不变网络的第一层承载群的傅里叶变换，与早期层的观察相符。

The result also reaches deep networks. Proposition 15 models a network as a complex first layer with orthonormal units, a coordinate-wise activation, and real later layers. If the later layers are locally affine with distinct nonzero coefficients near the activation at zero, as ReLU-like networks often are, and the activation's mixed second derivative at zero is nonzero, the model has unitary symmetries. An invariant network then carries the Fourier transform in its first layer, matching observations of early layers.

**结论边界 · Limits**　原文 PDF · Paper 11, 13

这一理论有几条边界。它要求复数权重和有限群，并要求精确不变或满足定理界限的近似不变。在群恢复实验中，不可约表示的维数是预先给定的，W_i(1)也被固定为单位阵，因此部分结构已被提供。V1中局部化的类Gabor特征也不在理论范围内，因为小波不是群同态。作者引用的基于自然图像统计的稀疏编码，为这类特征提供了另一种解释。

Several boundaries apply. The theory needs complex weights, finite groups, and either exact invariance or approximate invariance within the theorem's bounds. In the group-recovery experiment the dimensions of the irreducible representations were supplied and W_i(1) was fixed to the identity, so part of the structure was given. Localized Gabor-like features in V1 fall outside the theory, since wavelets are not group homomorphisms. Sparse coding of natural image statistics, which the authors cite, offers a rival account of such features.

**实验设想 · Proposed test**

我们提议在C6信号上训练同一功率谱网络，只改变连接每对样本的潜在变换。主条件使用真实的群作用，匹配对照使用六个不构成群的随机置换，输入与噪声相同。指标为每个单元与C6傅里叶谐波的最大归一化重叠，以及20次训练的表格准确率。若只有群条件下重叠高，支持群不变性是原因。若两者重叠相近，则提示酉性惩罚或网络结构本身起作用。

We propose training the same Power-Spectral Network on C6 signals while varying the latent transformation linking each pair. The main condition uses the true group action. A matched control uses six random permutations that form no group, with identical inputs and noise. Metrics are each unit's best normalized overlap with a C6 Fourier harmonic, and table accuracy over 20 runs. High overlap only under the group would support group invariance as the cause. Similar overlap in both would implicate the unitarity penalty or architecture.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

<details><summary>中英对照 PDF · Bilingual</summary>

> 📎 *pdf: `A13-marchetti-2024-harmonics-of-learning.pdf`* （Notion 附件，未随仓库导出）

</details>
