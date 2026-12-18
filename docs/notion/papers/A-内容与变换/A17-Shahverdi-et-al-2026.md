# A17｜Shahverdi et al. 2026｜Identifiable Equivariant Networks are Layerwise Equivariant｜可辨识的等变网络具有逐层等变性

> Notion 原页：https://www.notion.so/43951f3253a98196a382fe16a35ca8c2

> 🧭 **端到端等变的网络，每一层也必须等变吗？**  Does end-to-end equivariance force every layer to be equivariant?

**Identifiable Equivariant Networks are Layerwise Equivariant**  ·  ICML 2026

Vahid Shahverdi, Giovanni Luca Marchetti, Georg Bökman, Kathlén Kohn

**原文**  [arXiv 2601.21645](https://arxiv.org/abs/2601.21645)　·　[PDF](https://arxiv.org/pdf/2601.21645)

**形式**　中英双语精读 2 页，另附英文原文 14 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `A17-shahverdi-2026-layerwise-equivariance.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A17-arXiv-2601.21645.pdf`* — Identifiable Equivariant Networks are Layerwise Equivariant （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 端到端等变的网络，每一层也必须等变吗？</summary>

**直觉与问题 · Question**　原文 1, 4 页

照片左右镜像后，分类结果保持不变。镜像在网络内部又是怎样传递的？定理 4.1 说明，在论文的模型设定下，若给定参数弱可辨识、端到端函数精确等变，那么各隐空间上存在群作用，使每一层都等变。弱可辨识性允许从可辨识的子模型出发。

A classifier gives the same answer after a horizontal flip. How does that flip travel through its hidden layers? In the paper’s setting, Theorem 4.1 assumes weak identifiability of the parameters and exact end-to-end equivariance. It then guarantees group actions on the hidden spaces making each layer equivariant. Weak identifiability allows an identifiable submodel.

**研究方法 · Method**　原文 4, 12 页

可辨识性是指，实现同一函数的两组参数只相差一串唯一的潜空间对称kᵢ，例如神经元置换，并且这种变换会在下一层被抵消。证明先固定群元素g，再借助伴随性质把g推入首末两层的权重，得到一组函数不变的新参数。可辨识性给出唯一的kᵢ(g)，唯一性又迫使g↦kᵢ(g)成为群同态，由此定义潜空间上的群作用。

Identifiability means that two parameters producing the same function differ only by a unique chain of latent symmetries kᵢ, such as neuron permutations, which the next layer undoes. The proof fixes a group element g, moves it into the first and last layer weights through an adjunction property, and obtains a new parameter with the same end-to-end function. Identifiability then yields unique symmetries kᵢ(g), and uniqueness forces g ↦ kᵢ(g) to be a group homomorphism, which defines the latent action.

**关键证据 · Evidence**　原文 8 页

表1报告中位相对等变误差，即残差与输出范数之比，没有单位。作者用最小二乘拟合线性映射Aᵢ，把fᵢ(x)映到fᵢ(mirror[x])，拟合与检验各用10万个噪声样本。Tanh自编码器第一层之后，左右镜像误差为0.029，GELU为0.40，Tanh 的上下镜像误差为 0.15。这说明训练后的网络中左右镜像的作用在 Tanh 网络中可被线性映射近似，但事后拟合无法证明网络在功能上使用了它。

Table 1 reports the median relative equivariance error, a unitless ratio of residual norm to output norm. A linear map Aᵢ sending fᵢ(x) to fᵢ(mirror[x]) is fitted by least squares on 100k noise samples and tested on 100k independent ones. After the first Tanh layer of the autoencoder, left-right error is 0.029, versus 0.40 for GELU, with Tanh at 0.15 for vertical flips. Mirroring is linearly readable in the trained network, yet this post hoc fit cannot show functional use.

**再看一步 · Second result**　原文 7–8 页

图2展示了第一层滤波器。使用Tanh时，滤波器要么左右对称，要么与其镜像副本或镜像取负副本成对出现，因此输入镜像在潜空间上表现为带符号置换，这正对应Tanh的交织群，即满足σ∘A = B∘σ的可逆映射A。使用GELU时，大量滤波器带有取负副本，作者将其归因于σ(x) − σ(−x) = x使层得以绕过非线性。可见激活函数的对称性似乎决定了潜编码的形式。

Figure 2 shows first-layer filters. With Tanh, filters are either mirror symmetric or paired with a mirrored or mirrored-and-negated copy, so input mirroring acts on the latent layer as a signed permutation. This matches the intertwiner group of Tanh, the invertible maps A with σ∘A = B∘σ. With GELU many filters have negated copies, which the authors attribute to σ(x) − σ(−x) = x letting layers bypass the nonlinearity. The activation's symmetries appear to shape the latent code.

**结论边界 · Limits**　原文 9, 13 页

该定理是存在性结论，依赖精确等变和弱可辨识性，而后者对ReLU类激活尚未得到证明。附录B给出一个具体反例，不变函数−2σ(x₁ + x₂)由含失活神经元的参数实现，其权重行(2, 3)破坏了对称，因此第一层不等变，将该行置零后才恢复等变。此外，CIFAR10实验同时使用了镜像增强和显式等变损失，观察到的结构可能由这些训练信号驱动，而与可辨识性无关。

The theorem is existential and assumes exact equivariance plus weak identifiability, which remains unproven for ReLU-style activations. Appendix B gives a concrete failure case, an invariant function −2σ(x₁ + x₂) realized with an inactive neuron whose weight row (2, 3) breaks the symmetry, so the first layer is not equivariant until that row is zeroed. The CIFAR10 networks were also trained with mirror augmentation and an explicit equivariance loss, which could drive the observed structure independently of identifiability.

**实验设想 · Proposed test**　未实施

我们拟训练深度为4的CIFAR10 MLP，第一层非线性取Tanh或GELU，并与等变损失权重λ交叉设计，λ取0或原文方案，所有组均保留镜像增强。对照条件是让各组的端到端镜像误差相互匹配。指标有两个，一是表1式的f₁误差，二是在前向计算中用A₁f₁(x)替换f₁(mirror[x])后的输出偏差，用以检验功能使用。若仅Tanh组的f₁误差低，说明激活选择影响内部结构，仍须另证可辨识性，若误差随λ变化，则指向训练信号。

We would train depth-4 CIFAR10 MLPs with a Tanh or GELU first nonlinearity, crossing the equivariance loss weight λ (0 versus the paper's schedule) and keeping mirror augmentation in all arms. The control matches end-to-end mirror error across arms. Metrics are Table-1 error for f₁ and the output deviation when A₁f₁(x) replaces f₁(mirror[x]) in the forward pass, which tests functional use. Low f₁ error only for Tanh points to an activation effect, leaving identifiability open, whereas error tracking λ points to training signals.

</details>

### 一句话结论

精确的端到端等变性在弱可辨识等条件下可以约束逐层计算。这个结论不能保证普通训练会找到这样的解。

### 这篇在回答什么问题

照片左右镜像后，分类结果保持不变。镜像在网络内部又是怎样传递的？定理 4.1 说明，在论文的模型设定下，若给定参数弱可辨识、端到端函数精确等变，那么各隐空间上存在群作用，使每一层都等变。弱可辨识性允许从可辨识的子模型出发。

### 核心想法和方法

可辨识性是指，实现同一函数的两组参数只相差一串唯一的潜空间对称kᵢ，例如神经元置换，并且这种变换会在下一层被抵消。证明先固定群元素g，再借助伴随性质把g推入首末两层的权重，得到一组函数不变的新参数。可辨识性给出唯一的kᵢ(g)，唯一性又迫使g↦kᵢ(g)成为群同态，由此定义潜空间上的群作用。

### 关键结果

表1报告中位相对等变误差，即残差与输出范数之比，没有单位。作者用最小二乘拟合线性映射Aᵢ，把fᵢ(x)映到fᵢ(mirror[x])，拟合与检验各用10万个噪声样本。Tanh自编码器第一层之后，左右镜像误差为0.029，GELU为0.40，Tanh 的上下镜像误差为 0.15。这说明训练后的网络中左右镜像的作用在 Tanh 网络中可被线性映射近似，但事后拟合无法证明网络在功能上使用了它。

图2展示了第一层滤波器。使用Tanh时，滤波器要么左右对称，要么与其镜像副本或镜像取负副本成对出现，因此输入镜像在潜空间上表现为带符号置换，这正对应Tanh的交织群，即满足σ∘A = B∘σ的可逆映射A。使用GELU时，大量滤波器带有取负副本，作者将其归因于σ(x) − σ(−x) = x使层得以绕过非线性。可见激活函数的对称性似乎决定了潜编码的形式。

### 假设和局限

该定理是存在性结论，依赖精确等变和弱可辨识性，而后者对ReLU类激活尚未得到证明。附录B给出一个具体反例，不变函数−2σ(x₁ + x₂)由含失活神经元的参数实现，其权重行(2, 3)破坏了对称，因此第一层不等变，将该行置零后才恢复等变。此外，CIFAR10实验同时使用了镜像增强和显式等变损失，观察到的结构可能由这些训练信号驱动，而与可辨识性无关。

### 和「SMT / 涌现」课题的关系

对读 A13。把“网络整体有对称性”和“隐层沿某些坐标变换”分开。即使群作用存在，它也未必对应固定字典中的单独一个原子。

### 可以动手的小实验

本笔记提出的实验，尚未执行。我们拟训练深度为4的CIFAR10 MLP，第一层非线性取Tanh或GELU，并与等变损失权重λ交叉设计，λ取0或原文方案，所有组均保留镜像增强。对照条件是让各组的端到端镜像误差相互匹配。指标有两个，一是表1式的f₁误差，二是在前向计算中用A₁f₁(x)替换f₁(mirror[x])后的输出偏差，用以检验功能使用。若仅Tanh组的f₁误差低，说明激活选择影响内部结构，仍须另证可辨识性，若误差随λ变化，则指向训练信号。

### 阅读指引

先读第 4 页定义 3.5、定理 4.1，再看第 8 页表 1 和附录 B。注意实验后半程加入了等变损失。

### 术语表

等变性 Equivariance · 改变输入后，输出按对应规则改变。

弱可辨识性 Weak identifiability · 参数可由一个可辨识子模型嵌入得到。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
