# F02｜Balestriero & LeCun 2024｜Learning by Reconstruction Produces Uninformative Features for Perception｜以重建为目标的学习产生对感知无信息的特征

> Notion 原页：https://www.notion.so/43851f3253a981b882c1cea9b2c780e4

> 🧭 **作者与谱系**：Randall Balestriero（Brown 大学助理教授，原 Meta FAIR）、Yann LeCun（NYU / Meta，图灵奖得主，JEPA 范式主推者）。属「LeCun / JEPA 非重建自监督理论学派」。
> **学术脉络**：从线性谱理论论证像素重建把容量浪费在高方差主子空间、对下游感知无信息，为 LeCun 的潜空间预测（JEPA）与 SMT 第一步白化（C02）提供现代理论依据，与 Barlow（G06）及 Recanatesi（G07，预测优于重建）遥相呼应。
>
> **引用数量**：84 次（OpenAlex，2026-12）
>

**原文**：Balestriero & LeCun, *(How) Learning by Reconstruction Produces Uninformative Features For Perception*, ICML 2024 (PMLR 235)。[arXiv:2402.11337](https://arxiv.org/abs/2402.11337)

**形式**：中文解读 + 全文中英对照，PDF 共 30 页。**许可**：CC BY 4.0（arXiv 版）。英文取自 arXiv v1，和 ICML 正式版可能有出入。全文中英对照在 PDF 里，本页只放解读。

> 📎 *pdf: `F02-balestriero-2024-reconstruction-uninformative.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 重建得越好，表征就越能用于识别吗？</b></summary>

*Does better reconstruction mean features you can read out?*

**问题与直觉 · Question**　对照 PDF · Reading edition 1, 7

本文经由一份中英对照解读呈现。它主张，像素重建会把模型容量优先花在高方差方向上，而分类所需的信息有相当一部分落在低方差方向。一个谜题可以说明这一点。作者报告，在 Imagenet-10 上，重建误差相同的模型，top-1 准确率可以从 50% 到接近 90% 不等。因此，重建清晰本身并不能说明标签能否从隐表征中轻松读出。

This paper reaches us through a bilingual reading guide. It argues that pixel reconstruction spends model capacity on high-variance directions, while much of the information needed for classification sits in low-variance ones. A puzzle makes this concrete. The authors report that on Imagenet-10, models with the same reconstruction error reached top-1 accuracy anywhere from 50% to almost 90%. A crisp reconstruction alone therefore does not tell you whether labels are easy to read from the latent code.

**方法 · Method**　对照 PDF · Reading edition 9, 12

关键一步是一个线性模型。同一个编码器 V 同时供给解码器 Z 和分类头 W，权重 λ 在标签损失与像素损失之间权衡。λ = 0 时，解为普通最小二乘。λ 趋于无穷时，解变为主成分分析。作者据此定义 alignment(k)，即数据前 k 个主成分能捕获的标签结构 Y⊤Y 所占比例。它只需一次矩阵分解就能算出，无需训练网络。

The key move is a linear model in which one encoder V feeds both a decoder Z and a classifier head W. A weight λ trades the label loss against the pixel loss. At λ = 0 the solution is ordinary least squares, and as λ grows without bound it becomes PCA. The authors then define alignment(k), the share of label structure Y⊤Y captured by the top k principal components of the data. It is computed from one decomposition, without training a network.

**关键证据 · Evidence**　对照 PDF · Reading edition 5–6

最清楚的结果见摘要和图 1。作者把 TinyImagenet 图像投影到某一个子空间上，再在这些图像上训练并测试 ResNet9。只保留解释 90% 像素方差的顶部子空间时，测试准确率为 45%。只保留仅占 20% 方差的底部子空间时，测试准确率为 55%。这说明对该网络而言，低方差部分含有更多可用的标签信息。它并不能说明训练好的自编码器实际用了什么。

The clearest result appears in the abstract and Fig. 1. The authors projected TinyImagenet images onto one subspace, then trained and tested a ResNet9 on them. Keeping the top subspace, which explains 90% of pixel variance, gave 45% test accuracy. Keeping the bottom subspace, which holds only 20% of the variance, gave 55%. This shows that, for this network, the low-variance part carries more usable label information. It does not show what a trained autoencoder actually uses.

**再看一步 · A second result**　对照 PDF · Reading edition 2, 5

第二个发现关于去噪自编码器中的噪声。据解读对定理 3 与推论 3.1 的概括，在线性模型里，各向同性的加性高斯噪声给每个特征值加上同一个常数，所以特征值排序和选中的子空间都不变。掩码则会改变输入的二阶矩矩阵，因而可能改变被选中的子空间。这为掩码为何有效提供了一种机制。不过，掩码的收益随其形状、比例和数据集而变化。

A second finding concerns noise in denoising autoencoders. According to the guide's summary of Theorem 3 and Corollary 3.1, isotropic additive Gaussian noise adds the same constant to every eigenvalue in the linear model. Their order and the selected subspace therefore stay unchanged. Masking instead reshapes the input second-moment matrix and can change which subspace is chosen. This offers one mechanism for why masking helps, although its gains depended on mask shape, mask ratio and dataset.

**结论边界 · Limits**　对照 PDF · Reading edition 2, 12

理论只在线性编码器、解码器和分类头下推出。低方差与有用性之间的联系只是数据的经验性质。它在无背景图像上就不成立，例如 ArabicDigits 在 K 约为输入维数 20% 时，对齐度已经很高。对齐度也只评估主成分基下的线性读出。非线性分类头或许能从顶部成分中读出标签，所以对齐度低并不证明信息缺失。

The theory is derived only for linear encoders, decoders and heads. The link between low variance and usefulness is an empirical property of the data. It breaks for background-free images such as ArabicDigits, where alignment was already high with K near 20% of the input dimension. Alignment also scores only linear readout in the PCA basis. A nonlinear head might still extract labels from the top components, so low alignment does not prove that the information is absent.

**实验设想 · Proposed test**

我们提议在 CIFAR10 中沿固定的底部主成分方向植入一个决定标签的图案，只操纵它的幅度，从而改变它的方差排位。公平对照保持图案方向、图像集和自编码器不变，并加入一组 ZCA 白化输入。指标是隐表征上的线性探针超过固定准确率时的训练轮次，以及 alignment(k)。若起点随幅度提前，且白化消除了差异，方差排序很可能主导学习顺序。若起点与幅度无关，架构偏置更可能起作用。

We propose planting a label-defining pattern in CIFAR10 along fixed bottom principal directions and manipulating only its amplitude, which changes its variance rank. A fair control keeps the pattern direction, image set and autoencoder fixed, and adds a ZCA-whitened input group. The metric is the training epoch at which a linear probe on the latent exceeds a fixed accuracy, plus alignment(k). If onset tracks amplitude and whitening removes the gap, variance ordering likely drives learning order. If onset ignores amplitude, architectural biases are more plausible.

页码依中英对照读本的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/html/2402.11337v1)

</details>

## 解读

### 一句话结论

像素空间的重建损失按「方差」分配模型容量：它先学、并且主要学数据协方差的顶部子空间（低频、解释大部分像素方差），而分类所需的信息更多落在方差小的底部子空间。所以重建得好看不等于表征好用。去噪能纠偏，但只有部分噪声有效：线性模型里加性高斯噪声被证明完全无效，掩码有效但要按数据集调参。证据是线性模型里的闭式推导加上中小规模图像数据集（到 TinyImagenet、Imagenette 为止）的实验，结论清楚但规模有限。

### 这篇在回答什么问题

为什么自编码器、MAE 一类方法很快就能给出逼真的重建，却要很长的训练和微调才能得到有竞争力的感知表征？作者把原因拆成三条（第 1 节）：

- R1 错位：重建能力最强的特征，对感知最没用；
- R2 病态：有用的特征（低方差子空间）最后才学到；
- R3 不适定：重建误差相同的两个模型，分类能力可以差很多。
进一步的问题是：MAE 的掩码为什么有用？什么样的噪声对感知有帮助？

### 核心想法和方法

**线性联合目标。** 编码器 $V$、解码器 $Z$、分类头 $W$，数据 $X\in\mathbb{R}^{D\times N}$（每列一个样本），标签 $Y$：

$$
\mathcal{L}(V,W,Z)=\|W^\top V^\top X-Y\|_F^2+\lambda\|Z^\top V^\top X-X\|_F^2 .
$$

$\lambda$ 从 0 到 $\infty$，解从普通最小二乘（纯监督）连续过渡到 PCA（纯重建）。定理 1 给出闭式解：最优 $V$ 是一个广义特征值问题的前 $K$ 个特征向量，矩阵是 $X(Y^\top Y+\lambda X^\top X)X^\top$ 相对于 $XX^\top$。命题 1：两任务完全一致，当且仅当 $X^\top X$ 和 $Y^\top Y$ 的前 $K$ 维特征空间重合。

**连续的对齐度量（式 7）。** 记 $P$ 为数据协方差的特征向量（按特征值从大到小排），

$$
\mathrm{alignment}(k)=\frac{\|Y^\top Y\,P_{1:k}\|_F^2}{\|Y^\top Y\,P\|_F^2}\in[0,1].
$$

含义：只用重建最优的前 $k$ 个主成分做线性分类，能解释多少标签结构。它不需要训练网络，一次 SVD 就能对所有 $k$ 算出来（附录 6.8 给了代码）。

**为什么低方差特征学得慢。** 梯度下降与幂迭代类似，收敛速度取决于特征值间隙；自然图像的特征值近似指数衰减，所以顶部子空间被指数级更快地拟合（第 3.2 节）。定理 2 说明：编码器容量足够大时，非线性目标（式 8）在初始化时、以及解码器为线性时，等价于线性目标。

**去噪的闭式分析（定理 3）。** 把去噪目标取噪声期望后，最优 $V$ 只依赖 $G=\mathbb{E}[X'X'^\top]$ 和 $S=\mathbb{E}[X']$。推论 3.1：加性各向同性高斯噪声只把每个特征值加上同一个常数，特征值的排序不变，所以选出的子空间不变，监督性能与无噪声时完全相同，并且与任务无关。掩码则改变了 $G$ 的结构，能改变选中的子空间。

### 关键结果

1. **TinyImagenet（摘要、图 1 上）**：只保留解释 90% 像素方差的顶部子空间，测试准确率 45%；只保留仅占 20% 方差的底部子空间，准确率 55%。
2. **对齐度随数据变化（图 2）**：无背景数据集（ArabicDigits 等）在 $K$ 约为输入维数 20% 时已高度一致；CIFAR10 到 CIFAR100 类别变多，一致程度下降；TinyImagenet 的对齐度随 $K$ 只呈线性增长，要到 $K=D$ 才完全一致。
3. **训练动态（图 1 下、图 3）**：MLP 和卷积自编码器在 CIFAR10 上都是先拟合顶部特征方向，底部方向很晚才学到。
4. **R3（图 5、图 6）**：Imagenette 上的 resnet34 自编码器，加不加监督头，重建损失几乎一样。图 5 中各嵌入维数的配对模型，线性探针准确率约 35–48% 对约 89%，差距从约 54 个百分点（$K$ 最小）降到约 41 个百分点（$K\approx 4000$）；图 6 中的单对模型，线性探针约 60% 对约 87%，非线性探针约 67% 对约 87%（读图估计）。第 1 节把它概括为同一重建误差下 top-1 从 50% 到接近 90%。
5. **噪声（推论 3.1、图 7）**：高斯噪声可证无效；掩码在原本对齐差的 CIFAR100 上提高对齐度，在原本对齐好的 ArabicDigits 上，除 $(1,1)$ 掩码外都有害；最佳图块大小因数据集而异，$K$ 越大收益越小。
6. **背景事实（第 2、5 节）**：MAE 在 Imagenet 上 1600 轮仍未饱和，线性评估约 70%、微调约 84%；有无掩码大约是 50% 对 74%（本文第 5 节转述的 MAE 结果，不是本文的实验）。
### 假设和局限

- 理论全部在线性编码器、解码器和分类头下推出。定理 2 依赖「编码器能表达任意表征」，并在 $\lambda\to\infty$ 时把编码器推回线性；它能说明训练早期的行为，但不能说明深网络训练后期的状态。
- 「方差小 = 对感知有用」是数据统计的经验事实，不是定理。在无背景数据集上它就不成立（图 4）。
- 对齐度只衡量线性可读出，而且只考虑主成分基；非线性分类头能读出什么，它不管。
- 实验规模止于 TinyImagenet、Imagenette，没有在完整 ImageNet 上验证掩码结论，掩码只用了随机方块。
- 推导有一些笔误，读证明时要留意：$Y$ 的维度写成了 $D\times N$（应为 $C\times N$）；推论 1.1 中的「Theorem 2」应为定理 1；附录 6.4、6.5 把 $\mathbb{E}[X'X'^\top]$ 写成 $X'X'^\top+\sigma I$（应为 $XX^\top$ 加噪声项，且 $\sigma$ 与 $\sigma^2$ 混用）；式 7 中 $Y^\top Y$（$N\times N$）乘 $D\times D$ 的 $P$ 维度不匹配，代码里实际用的是 $X$ 的右奇异向量；6.7 节中矩阵尺寸 $K\times K$、$N\times N$ 的写法也有混淆。我认为这些不影响主结论，但说明证明没有经过细致审校。
### 和「SMT / 涌现」课题的关系

- **「编码了什么」取决于度量。** 像素 MSE 等于选了一个按方差加权的度量，表征被引向顶部子空间。这与 Barlow 的冗余削减正好互补：SMT 第一步先白化再做稀疏编码，白化抹平了方差排序，按本文的逻辑，这正是让「低方差但有结构」的成分有机会被编码的原因。可以把本文当作「为什么要先白化」的一个现代论据。
- **对齐度可以当作「涌现」的一个线性可读出指标。** 式 7 对任意 $(X, Y)$ 都能算，不训练网络。把 $X$ 换成光场样本、$Y$ 换成深度或视差，就能问：几何信息在光场的顶部还是底部主成分里？这是候选 measure 里「线性可读出」的一个无训练基线，能和 Othello-GPT 的线性探针做对照：探针读的是学出来的残差流，式 7 读的是原始数据的固定基。
- **排列不变性。** PCA 和式 7 对像素排列是等变的，完全不用「哪个像素挨着哪个」。所以它可以当「打乱像素」实验的零假设：凡是式 7 能读出来的，都不需要拓扑。反过来，MAE 的块状掩码（2×2、4×4）需要知道相邻关系，是一种拓扑先验；只有 $(1,1)$ 掩码与排列无关。图 7 里不同块大小的差别，可以理解为「告诉模型邻接关系」带来的增益或损害。
- **相机分解。** 若 $I=\Phi(\theta)L$，在测量空间做重建，模型会优先拟合 $\Phi$ 放大的方向（大奇异值）。这对应读者区分「测到的」和「推断的」：重建误差小只说明拟合好了大奇异值方向，被 $\Phi$ 压小的方向可能主要是先验或幻觉。
- **位移实验。** 本文没有直接处理 what/where 分离。我认为可以借它的思路问：位移信息在纹理图像的哪个主成分子空间里？平移主要改变相位，在 PCA 基下常分散到高频、低方差方向。如果是这样，纯重建训练会很晚才编码位移，这会影响跨纹理互换实验的训练时长和结论。
### 可以动手的小实验

**实验 1：玩具光场的对齐度曲线（半天）。** 输入：5×5 像素 × 5×5 视角的光场样本展平成 625 维，$Y$ 取场景深度（离散成若干类做 one-hot）以及纹理身份两种标签。计算式 7 的 alignment($k$)，$k=1..625$；再在像素和视角都随机打乱后重算。预期：打乱前后曲线完全相同（排列不变）；深度的曲线比纹理身份上升得慢，即几何在低方差方向。若深度曲线反而很快到 1，说明在这个玩具里几何主要由大方差（例如整体亮度随视角的变化）承载，本文的「错位」不适用于你的设定，纯重建目标就足以拿到几何。

**实验 2：线性自编码器的学习顺序与白化（一天）。** 同样的数据（或 CIFAR10 子集），用 Adam 训练线性自编码器（$K$ 取 $D$ 的 10–30%），每隔若干步记录重建在数据特征向量上的投影（复现图 1 下），并用线性探针测深度或类别准确率。对比三种输入：原始、ZCA 白化、$(1,1)$ 随机掩码；另外加一组加性高斯噪声。预期：原始输入先学顶部方向，探针准确率上升晚；白化后学习顺序变平，探针更早上升；高斯噪声组与无噪声组的最终探针结果一致（推论 3.1）。如果高斯噪声组明显不同，说明非线性或优化路径打破了线性理论，值得深挖。

### 阅读指引

先读第 1 节（R1–R3 的提出）和图 1，再读 3.1 节的定理 1、命题 1 和式 7，配合图 2、图 4 看结论。3.2 节的学习顺序论证短，配图 1 下、图 3 看。第 4 节看图 5、图 6（R3）和推论 3.1、图 7（噪声）。第 2 节的相关工作和定理 1 的证明细节可以跳过。

本文附录较短，已一并翻译：6.1–6.6 是定理 1、推论 1.1、推论 1.2、定理 3、推论 3.1、定理 2 的证明；6.7、6.8 给出大矩阵特征分解和对齐度扫描的 NumPy 代码（代码原样排版）；6.9 是补充图，图 8 用梯度下降验证定理 1 的闭式解，图 9 展示 ImageNet 图像投影到顶部 75% 与底部 25% 方差子空间后的样子。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| learning by reconstruction | 以重建为目标的学习 | 自编码器、MAE 等 |
| perception task | 感知任务 | 本文指图像分类 |
| misalignment | 错位 | 重建与感知所需特征不一致 |
| alignment(k) | 对齐度 | 式 7，前 $k$ 个主成分能解释的标签结构比例 |
| top / bottom subspace | 顶部 / 底部子空间 | 按协方差特征值排序 |
| explained variance | 解释方差 |  |
| eigengap | 特征值间隙 | 决定各方向的学习速度 |
| ill-conditioned | 病态 | R2 |
| ill-posed | 不适定 | R3 |
| generalized eigenvalue problem | 广义特征值问题 | 定理 1、3 的解法 |
| OLS | 普通最小二乘 | $\lambda=0$ 的极限 |
| PCA | 主成分分析 | $\lambda\to\infty$ 的极限 |
| denoising autoencoder | 去噪自编码器 |  |
| masked autoencoder (MAE) | 掩码自编码器 |  |
| additive Gaussian noise | 加性高斯噪声 | 推论 3.1：对监督任务无影响 |
| masking | 掩码 | 图块大小与比例需调参 |
| linear probe | 线性探针 |  |
| spectral bias | 频谱偏置 | 网络先学低频 |
| capacity | 容量 | 隐空间维数 $K$ |
| discriminative feature | 判别性特征 | 对分类有用的特征 |
| Mean Squared Error (MSE) | 均方误差 | 像素空间重建损失 |
| cross-validation | 交叉验证 | 去噪任务（掩码形状、比例）需按数据集调 |
| power iteration | 幂迭代 | 收敛速度取决于特征值间隙 |
