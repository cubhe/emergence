# C02｜Chen et al. 2023｜Minimalistic Unsupervised Representation Learning with the Sparse Manifold Transform｜用稀疏流形变换做极简的无监督表征学习

> Notion 原页：https://www.notion.so/43851f3253a981cf97dfc5fc0819e0ac

> 🧭 **作者与谱系**：Yubei Chen（Olshausen 博士生 → Meta FAIR / UC Davis 助理教授）、Zeyu Yun（UC Berkeley）、Yi Ma（UC Berkeley / HKU，低维白盒网络领军学者）、Bruno A. Olshausen（UC Berkeley Redwood Center）、Yann LeCun（NYU / Meta）。属「Berkeley Redwood Center × LeCun/Yi Ma 稀疏流形学派」。
> **学术脉络**：承接 Barlow（G06）、Cadieu & Olshausen（A01）、Hillar & Sommer（C04）及 2018 年原始 SMT，给出“稀疏升维 + 共现谱嵌入”的白盒闭式框架，并与 VICReg 等自监督学习建立联系；其“先稀疏再慢/谱嵌入”与 Franzius（B03）互为顺序对照。
>
> **引用数量**：15 次（OpenAlex，2026-12；注：ICLR 2023 与 arXiv 统计较分散，Google Scholar 通常更高）
>

**原文**：Yubei Chen, Zeyu Yun, Yi Ma, Bruno Olshausen, Yann LeCun, *Minimalistic Unsupervised Representation Learning with the Sparse Manifold Transform*, ICLR 2023。[arXiv:2209.15261](https://arxiv.org/abs/2209.15261)

**形式**：中文解读 + 全文中英对照，PDF 共 14 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `C02-chen-2023-minimalistic-smt.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 稀疏升维加谱嵌入能否媲美深度自监督？</b></summary>

*Can sparse coding plus a spectral embedding rival deep SSL?*

**问题与直觉 · Question**

据这份中文解读，Chen 等人主张，两层稀疏流形变换（SMT）不需要深度网络和反向传播，只做一次闭式求解就能学到可用的表征。直观的例子是平面上缠绕的两条螺旋。欧氏近邻可能跨到另一条螺旋上，变换后的余弦近邻则只落在同一条螺旋上。由此引出两个问题，相似性从哪里来，以及怎样构造一个让相似样本靠近又不塌缩的变换。

According to this Chinese reading guide, Chen and colleagues argue that a two-layer sparse manifold transform (SMT) yields usable representations without deep networks or backpropagation. It needs only one closed-form solve. Picture two intertwined spirals in a plane. Euclidean neighbors can jump to the other spiral, while cosine neighbors after the transform stay on the same one. This raises two questions, where similarity comes from and how to build a map that pulls similar samples together without collapsing.

**方法 · Method**

第一步用稀疏函数 f 把图块升到高维稀疏码 α = f(x)，字典元素像地标一样铺满数据空间。第二步求线性投影 β = Pα，使邻居嵌入之差的平方和最小，并用 P V Pᵀ = I 防止塌缩，其中 V 是稀疏码的二阶矩。解来自广义特征值问题中最小特征值的特征向量，即在地标上平滑变化的低频函数。在图像中，同一张图内相距不超过 d 像素的图块互为邻居。

First, a sparse function f lifts each patch to a high-dimensional sparse code α = f(x), and its dictionary elements tile the data like landmarks. Second, a linear projection β = Pα minimizes squared differences between neighbors' embeddings. The constraint P V Pᵀ = I prevents collapse, where V is the second moment of the codes. The solution uses the eigenvectors with the smallest eigenvalues, which are low-frequency functions that vary smoothly across landmarks. In images, patches within d pixels in one image count as neighbors.

**关键证据 · Evidence**

表 3 显示，在 CIFAR-10 上不加颜色增强时，SMT-GQ（字典 65536）的软 KNN top-1 准确率为 81.1%。ResNet-18 上的 SimCLR 为 68.3%，VICReg 为 70.2%。不过这两种 SSL 方法仍然使用了随机裁剪和翻转。加上完整颜色增强后，它们分别达到 90.1% 和 91.1%，SMT 没有对应的结果。因此这项比较只说明白盒模型在弱增强条件下有竞争力，不能说明它全面胜出。

Table 3, as reported in the guide, compares soft KNN top-1 accuracy on CIFAR-10 without color augmentation. SMT-GQ with a 65536-element dictionary reaches 81.1%. On ResNet-18, SimCLR reaches 68.3% and VICReg 70.2%. These SSL methods still used random crops and flips, however. With full color augmentation they reach 90.1% and 91.1%, and SMT has no counterpart. This comparison therefore shows competitiveness under weak augmentation, without establishing overall superiority.

**再看一步 · A second result**

据指南，附录 E 的消融把主要作用归于谱嵌入。在 CIFAR-10 上，只用稀疏特征为 71%，加白化为 75%，两者都不随字典增大而提升。在同为 500 维时，PCA 降维只有 59.9%，SMT 则达到峰值 79.4%。附录 I 又显示，KNN 在 500 维时最好，线性探测在 3200 维时达到 81.0%。这说明尊重局部性的降维会影响简单读出器能提取的信息，而读出方式本身也会改变最佳维数。

Per the guide, the Appendix E ablation credits the spectral embedding. On CIFAR-10, sparse features alone give 71% and adding whitening gives 75%, and neither improves with larger dictionaries. At 500 dimensions, PCA reaches 59.9% while SMT peaks at 79.4%. Appendix I adds that KNN peaks at 500 dimensions and linear probing peaks at 3200 dimensions with 81.0%. Locality-respecting reduction thus shapes what a simple reader can extract, and the choice of reader also shifts the best dimension.

**结论边界 · Limits**

图像邻居由像素距离定义，相当于预先给定了二维拓扑和平移结构。SMT 的部分优势可能来自这一先验，也可能来自余弦加权的软 KNN 评估（K = 30，温度 0.03）。指南指出，论文没有给 SSL 基线报告线性探测结果。附录 M 中有失败案例，鹿和狗被判为马，作者归因于局部部件匹配。与 VICReg 的等价把软惩罚当作硬约束，只能说明两者的目标同族。实验也只用了 32×32 及以下的小图。

Image neighbors come from pixel distance, which presupposes 2D topology and translation structure. Part of SMT's advantage could reflect this prior. It could also reflect the cosine-weighted soft KNN evaluation (K = 30, temperature 0.03). The guide notes that no linear-probe results are reported for the SSL baselines. In Appendix M, deer and dogs are labeled horse, which the authors attribute to local part matching. The VICReg equivalence treats soft penalties as a hard constraint, so it shows only related objectives. Tests use only images of 32×32 or smaller.

**实验设想 · Proposed test**

我们提议在 CIFAR-10 上固定 SMT-GQ 的字典（65536，t = 0.3）和 384 维嵌入，只改变邻居对的来源。实验组取同一张图内相距不超过 4 像素的图块。对照组取两张随机图像在同一相对位置上的图块，邻居对数量相同。指标为软 KNN 和线性探测的 top-1 准确率。若对照组接近实验组，增益主要来自图块的外观统计。若实验组明显更高，则说明同一物体这一共享潜变量通过共现塑造了嵌入。

We propose fixing the SMT-GQ dictionary (65536, t = 0.3) and the 384-dimensional embedding on CIFAR-10, and changing only the source of neighbor pairs. The test condition pairs patches within 4 pixels in the same image. The control pairs patches at the same relative position in two random images, with the number of pairs matched. Metrics are soft KNN and linear-probe top-1 accuracy. If the control comes close, the gains mainly reflect patch appearance statistics. If same-image pairs clearly win, a shared latent object shapes the embedding through co-occurrence.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/abs/2209.15261)

</details>

## 解读

### 一句话结论

不用深度网络、不用数据增强、只做一次闭式求解，「稀疏升维 + 谱嵌入降维」的两层稀疏流形变换（SMT）就能在 MNIST 上达到 99.3%、在 CIFAR-10 上达到 81.1% 的 KNN top-1 准确率（表 1、表 3）。在弱增强或无增强条件下，它比同样条件训练的 SimCLR、VICReg（ResNet-18）更好；SSL 加上完整颜色增强（90.1%、91.1%）后，比 SMT 的最好成绩（83.2%）高约 7–8 个百分点，而 SMT 没有对应的完整增强版本。作者还证明了一个形式上的对应：VICReg 在特定简化下与 SMT 的目标相同。证据是若干小数据集上的经验结果加一个代数推导，没有 ImageNet 规模的验证。

### 这篇在回答什么问题

自监督表征学习效果很好，但「表征到底是什么、怎么形成的」说不清。作者想用最少的、来自经典原理的部件，搭一个每一步都可解释的白盒模型，看它离 SOTA 有多远。文章把问题拆成三问：什么是表征（把「相似」的东西放近、又不塌缩成一点的变换）；「相似」从哪来（时间共现、空间共现、原始空间的局部邻域）；怎样构造这个变换（稀疏性 + 低秩谱嵌入）。

和 2018 年原始 SMT 论文相比，这篇的新意在于：给出共现（概率）视角，而不只是流形视角；说明 SMT 不需要时间序列，空间共现或欧氏邻域都可以定义邻居；第一次给出标准基准上的数字；把 SMT 和 VICReg 联系起来。

### 核心想法和方法

两步。第一步用非线性稀疏函数把信号升到高维：$\alpha = f(x)$，$\alpha \in \mathbb{R}^K$ 是稀疏的，$K$ 是字典大小。稀疏码的作用是把数据空间铺成许多小块（地标点），在高维里形成一个「支撑集」。第二步找线性投影 $\beta = P\alpha$，$P \in \mathbb{R}^{d\times K}$，让邻居映射到相近位置：

$$
\min_P \sum_i \sum_{j \in n(i)} \lVert P\alpha_i - P\alpha_j \rVert^2 \quad \text{s.t.}\quad P\,\mathbb{E}[\alpha\alpha^\top]\,P^\top = I
$$

其中 $n(i)$ 是样本 $i$ 的邻居集合（由共现或局部邻域定义），约束防止塌缩并去相关。把所有稀疏码排成矩阵 $A$（每列一个样本），把「邻居之差」写成差分矩阵 $D$，就得到统一形式：

$$
\min_P \lVert PAD \rVert_F^2 \quad \text{s.t.}\quad PVP^\top = I,\qquad V = \tfrac{1}{N}AA^\top
$$

这是一个广义特征值问题。令 $Q = V^{-1/2}ADD^\top A^\top V^{-1/2}$，取 $Q$ 特征值最小的 $L$ 个特征向量组成 $U$，则 $P = U^\top V^{-1/2}$（原文写作 $UV^{-1/2}$）。$P$ 的每一行是定义在字典元素上的一个「低频函数」：相邻地标取值相近。若 $U$ 取全部特征向量，SMT 退化为白化。若把一阶差分换成「点减去邻居的加权和」（权重和为 1），就是二阶的「线性」版本（第 2 节式 (2)）。

用于图像时：取所有 $6\times6$ 图块，做上下文均值中心化和白化，再 L2 归一化；同一张图上相距不超过 $d$ 像素的图块互为邻居；图块嵌入 $\beta_{ij} = Pf(x_{ij})$ 归一化后做平均池化（核 4、步长 2），再逐位置 L2 归一化，拼成图像表征，用软 KNN 评估（第 2–3 节，附录 C、J）。稀疏函数有两种：$f_{vq}$ 是 1-稀疏的矢量量化（等价于聚类）；$f_{gq}$ 对随机采样的图块字典做余弦阈值（彩色 $t=0.3$，灰度 $t=0.45$）。

### 关键结果

1. MNIST：字典 65536、上下文 3 像素时 KNN 准确率 99.3%；把图块当词训练的 GloVe 嵌入（字典 100K）最好为 99.0%，略差（表 1）。
2. MNIST 的图块嵌入只要 4 维就有 98.8%，3 维降到 98.3%，2 维 97.1%。作者据此推测 MNIST 图块空间近似一个 3 维流形（表 2）。这是推测，没有独立验证。
3. CIFAR-10，无颜色增强：SMT-GQ（字典 65536）81.1%，同条件的 SimCLR 68.3%、VICReg 70.2%；原图加灰度版：SMT 83.2%，SimCLR 85.7%，VICReg 83.7%；完整增强下 SimCLR 90.1%、VICReg 91.1%，SMT 没有对应数字（表 3）。CIFAR-100 趋势相同：无增强 53.2% 对 32.4%/32.6%，原图加灰度 57.0%（表 4）。
4. 谱嵌入是关键：只用稀疏特征 71%，加白化 75%；把谱嵌入换成 PCA，500 维时 59.9%，而 SMT 在 500 维达到峰值 79.4%（附录 E，图 6）。
5. 小样本更稳：CIFAR-10 只用 1000 张训练图，SMT 58.7%，SimCLR 28.9%（附录 H，表 6）。
6. 上下文范围的作用在两个数据集上相反：MNIST 上 3 像素好于整图；CIFAR-10 上 $d$ 从 4 增到 32，准确率从 78.0% 升到 79.4%（表 1、表 5）。作者用「MNIST 更像流形，CIFAR 更依赖共现」解释。
### 假设和局限

- 方法依赖「邻居」的定义。图像实验里邻居由像素距离给出，等于默认已知像素的二维拓扑和平移结构；图块本身也是按网格切的。
- 与 SSL 的比较不完全对等：SSL 一直带随机裁剪和翻转，SMT 只用翻转；评估用软 KNN（$K=30$，温度 0.03），我认为这个设置可能偏向 SMT，论文没有给出 SSL 模型的线性探测数字来排除这一点。附录 I 的线性探测结果（最高 81.0%）只报了 SMT 自己。
- 结果只在 32×32 及以下的小图上；作者自己把扩展到 ImageNet、做多层层级列为未解决问题（第 5 节）。
- VICReg 与 SMT 的等价（附录 K）需要把铰链方差损失换成平方损失、三个权重都设为 1，并把软惩罚视同硬约束。我认为这只说明两者目标同族，不能说明 VICReg 学到的就是 SMT 的解。
- 文字有不一致：摘要说「一层」，正文说「两层」；第 3 节 $f_{vq}$ 的定义写成对距离取 argmax，应为 argmin。
- 解的规范自由度：约束和目标对 $P \to OP$（$O$ 正交）不变，所以嵌入坐标只确定到一个旋转；文中用余弦 KNN 评估，恰好对旋转不敏感。论文没有讨论这一点，这是我的补充。
### 和「SMT / 涌现」课题的关系

- **编码了什么（问题 1、5）**：SMT 把「显式稀疏的地标」和「隐式的低频坐标」分得很清楚。字典元素是载体，可以换成随机采样的图块而性能几乎不变（$f_{gq}$ 的字典就是随机采样的）；真正承载结构的是谱嵌入。这和「Splats are measurements」的立场直接对应：高斯或地标本身不可辨识，可辨识的是去掉旋转自由度后的谱坐标，或者等价地，嵌入之间的 Gram 矩阵和余弦近邻关系。
- **位移实验（问题 2）**：本文实验只用一阶相似性目标，它把同一张图内相近位置的图块拉到一起，学到的是对小位移不变的「what」，主动丢掉「where」。原始 SMT 的二阶「轨迹线性」才可能把位移编码成嵌入空间中的线性方向。所以这篇可以作为「只有不变性、没有等变性」的对照基线；要做位移互换，需要换成式 (2)。
- **不告诉像素邻接（问题 3）**：词嵌入版本（附录 A、B）只靠共现，完全不用度量。把像素或视角索引当成「词」，用它们在图像里的统计共现做 SMT，我认为这相当于 Le Roux et al. 2007 恢复二维拓扑那条思路的谱方法版本（本文没有引用这篇，这是我的类比）。这对你的 5×5×5×5 光场玩具世界可以直接拿来用。
- **度量涌现（问题 6）**：附录 I 显示 KNN 准确率在 500 维达到峰值，线性探测在 3200 维达到峰值，两种读出给出不同的「最佳维数」。表 2 用「准确率随嵌入维数下降的拐点」估计流形维数，可借来当「几何是否涌现」的一个量。
- **与 VICReg 的联系**：如果你要讲 Othello-GPT 或线性探针，这篇提供了一个闭式可解的对照：线性可读出性来自一个已知的谱目标，而不是黑箱训练。
### 可以动手的小实验

1. **一阶与二阶目标对位移编码的影响。** 输入：一维或二维随机纹理（例如 20 种），每种做 0–15 像素的循环平移，取窗口作为样本；$f$ 用 VQ（K 约 512），邻居定义为相邻平移量的同一纹理。分别解一阶目标（式 1）和二阶目标（式 2，权重取前后两帧各 0.5）。测量：用线性回归从 $\beta$ 读出平移量的 $R^2$，用线性分类读出纹理身份的准确率，以及「平移方向向量」在不同纹理之间的余弦相似度。预期：一阶目标纹理可读、平移难读；二阶目标平移方向在不同纹理间更一致。若一阶也能线性读出平移，说明 VQ 的地标本身就保留了位置信息，「what/where 分离」不是由目标函数带来的。
2. **打乱像素后用 SMT 恢复光场拓扑。** 输入：玩具光场 625 个像素（5×5 像素 × 5×5 视角），随机打乱顺序。把每个像素当成一个「词」，$f$ 取独热编码，邻居定义为在同一观测中强度相近或相关度最高的像素（或直接用协方差构造 $ADD^\top A^\top$）。解出每个像素的 4 维谱坐标，与真实的 $(x,y,u,v)$ 做 Procrustes 对齐，报告对齐误差和近邻保持率。预期：低频特征向量对应平滑的空间和视角坐标，可能混有沿对极线的耦合。若恢复失败，说明单纯的共现统计不足以区分空间轴和视角轴，需要预测型目标。
### 阅读指引

先读第 1 节的「三个基本问题」和图 1，再读第 2 节的式 (1)–(3) 和图 2（双螺旋例子最能说明「稀疏铺砌 + 低频函数」）。图 3 交代了图像管线，表 3、表 4 是主结果。第 4 节相关工作可以跳读。附录里值得看的是：A（词嵌入的共现与余弦相似度对比）、E（谱嵌入对比 PCA）、G（上下文范围）、K（与 VICReg 的推导）、L（相似性作为一阶方向导数）。附录 D、F、J 是实现细节，M 是误分类可视化（鹿和狗被分成马，原因是局部部件匹配）。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| sparse manifold transform (SMT) | 稀疏流形变换 | 稀疏升维 + 谱嵌入降维 |
| sparse feature function | 稀疏特征函数 | $f$，输出高维稀疏码 $\alpha$ |
| vector quantization (VQ) | 矢量量化 | 1-稀疏编码，等价于聚类 |
| landmark | 地标点 | 铺满数据空间的字典元素 |
| support | 支撑集 | 嵌入函数定义于其上的字典集合 |
| spectral embedding | 谱嵌入 | 取最小特征值的特征向量作坐标 |
| trailing eigenvectors | 末端特征向量 | 特征值最小的特征向量 |
| low-frequency function | 低频函数 | 邻近地标取值相近 |
| whitening | 白化 | 全部特征向量时 SMT 的退化情形 |
| co-occurrence | 共现 | 时间或空间上一起出现 |
| context range | 上下文范围 | 图块邻域的像素半径 $d$ |
| manifold disentanglement | 流形解缠 | 双螺旋例子 |
| trajectory linearity | 轨迹线性 | 二阶目标 |
| soft KNN | 软 KNN | 余弦加权的近邻投票 |
| linear probing | 线性探测 | 线性分类器读出 |
| white-box model | 白盒模型 | 可解析、可解释 |
| hard constraint | 硬约束 | $PVP^\top = I$ |

## 逐节解读

### 摘要：主张和数字

摘要给出三层主张。第一，方法极简：不需要数据增强、不需要调超参、没有工程技巧。第二，数字：一次确定性求解的 SMT 在 MNIST 上 KNN top-1 为 99.3%，CIFAR-10 为 81.1%，CIFAR-100 为 53.2%；加入灰度增强后 CIFAR-10 为 83.2%，CIFAR-100 为 57%。第三，理论联系：该方法可以看作 VICReg 的最简形式。

读的时候注意两点。摘要称「一层」SMT，引言和讨论里称「两层」模型，指的是同一个东西（稀疏特征一层、线性投影一层）。「不需要调超参」要打折扣：图块大小、字典大小、阈值 $t$、嵌入维数、池化核和步长都是手选的，第 3 节还提到彩色图上丢掉前 16 个嵌入维度能多涨约 1%。

### §1 引言：三个基本问题

引言先交代动机：自监督方法很强，但表征是什么、怎样形成、背后有没有共同原理，仍不清楚。作者把这篇定位成朝「白盒」理论迈的一小步，并列出四点贡献：从概率共现角度重新解释 SMT；说明 SMT 不需要时间，各种「局部性」都能定义邻居；给出基准结果；建立与 VICReg 的联系。

随后是三个问题，是全文的骨架：

- **什么是表征。** 任何非恒等变换都算。无监督学习的目标是让「相似」的东西靠近，同时新空间不能塌缩成一点（脚注 1）。
- **相似从哪来。** 三种来源：时间共现、空间共现、原始空间的局部度量邻域。当底层结构是几何的（信号之间由平滑变换相连），三者等价（脚注 2）；当结构是随机的、概率性的，它们在概念上不同。
- **怎样构造变换。** 用稀疏性把数据空间分解并铺砌成支撑集，再用低频函数在支撑集上给相似的点赋相近的值。
**图 1** 画的是这两种视角的区别。左图（流形）：几块图块之间在图块空间里有一条连续路径，所以欧氏近邻、空间共现、时间共现都能把它们联系起来。右图（概率）：两条「腿」的图块之间未必有连续路径，但它们都和「草地」「身体」这些图块一起出现，所以在空间共现意义下相似。文中用词嵌入作类比：两个城市名很少直接共现，但上下文相似，因此嵌入接近。这个类比是理解后文 CIFAR 结果的钥匙。

### §2 用稀疏流形变换做无监督学习

#### 目标函数

SMT 两步：先用非线性稀疏函数 $f$ 把 $x$ 升到高维稀疏码 $\alpha = f(x)$，尊重局部性和可分解性；再找线性投影 $\beta = P\alpha$ 把它降到低维，保持相似性。

一阶版本（式 1）：对每个样本 $i$ 和它的每个邻居 $j \in n(i)$，最小化 $\lVert P\alpha_i - P\alpha_j\rVert^2$ 之和，约束 $P\,\mathbb{E}[\alpha\alpha^\top]P^\top = I$。附录 L 把这个相似性项解释成在数据图上沿邻居方向的一阶方向导数。

二阶版本（式 2）：把「点与邻居之差」换成「点与邻居加权平均之差」，权重和为 1，可由局部线性插值、时间插值或空间插值得到。它要求的是线性（二阶导数为零），比相似性更强。原始 SMT 论文里的「轨迹线性」就是这一类。

统一形式（式 3）：

$$
\min_P \lVert PAD\rVert_F^2,\qquad \text{s.t. } PVP^\top = I,\quad V = \tfrac{1}{N}AA^\top
$$

$A$ 的每列是一个样本的稀疏码。一阶时 $D$ 的每一列对应一对邻居，在两个位置分别是 $+1$ 和 $-1$；二阶时 $D$ 的对角为 1，邻居位置为 $-w(i,j)$。解法：令 $Q = V^{-1/2}ADD^\top A^\top V^{-1/2}$，取特征值最小的 $L$ 个特征向量组成 $U$，$P$ 由 $U$ 和 $V^{-1/2}$ 相乘给出。如果 $U$ 取全部特征向量，$P$ 就只是白化矩阵。脚注说也可用 SGD 求解，但本文全部用确定性解法。

容易误解的地方：这里没有任何反向传播或迭代训练，所谓「一个 epoch」指的是扫一遍数据累积 $ADD^\top A^\top$ 和 $V$，然后做一次特征分解。

#### 流形视角：二维双螺旋

**图 2** 是全文最好的直观例子，分六格：(a) 二维平面上缠在一起的两条一维螺旋；(b) 用 1-稀疏编码（等价于聚类，脚注 3 说直接采样数据点当字典也行）学到的字典点，像地标一样铺满两条螺旋，红绿两个叉被映射到各自最近的地标；(c) 谱嵌入的前四个维度，即 $P$ 的前四行，在每个地标上的取值用颜色表示；(d) 把 $Pf(\cdot)$ 画回原平面；(e) 某点在原空间的欧氏近邻；(f) 变换后余弦相似度意义下的近邻，只落在同一条螺旋上。

构造邻居的方法很简单：给同一个点加两次高斯噪声，得到的两个样本视为相似。这和自监督里的「两个增强视图」完全同构。作者对 (c) 的解读是：前两维在两条螺旋的并集上是分段常数，任取其一就能判断点属于哪条螺旋；后两维沿螺旋线性变化，二者的线性组合保留了螺旋上的坐标。（原文这里有一处编号笔误，把沿螺旋线性变化的维度写成了第 2、3 维，按上下文应为第 3、4 维。）所以 SMT 同时做到了「分开不同流形」和「保留流形内坐标」。

#### 概率视角：共现建模

把词表里每个词当成独热向量，同一上下文窗口里出现的词互为邻居，解式 (1)，$P$ 的每一列就是一个词的嵌入。在 WikiText-103 上训练，可视化放在附录 A。要点是：嵌入接近的词不一定共现最多，而是上下文模式相似。

#### 稀疏性、局部性、组合性、层级

这一小节解释每个部件的角色。稀疏性提供局部性和组合性，搭出支撑集；谱嵌入负责在支撑集上做平滑赋值。低维情形（如双螺旋）1-稀疏的 VQ 就够，此时 SMT 和流形学习、谱聚类没有本质区别，也可以换成 RBF 或热核来体现局部性。高维信号（图像）里，有限样本下全局近邻不可靠，所以要先在图块上建表征。MNIST 的图块空间够简单，VQ 就够；CIFAR 的图块内部也有组合结构，需要更一般的稀疏特征。高分辨率图像还需要多层堆叠，本文未做。

#### 图像管线

**图 3** 是流程图：$S\times S$ 的图像切成 $(S-T+1)^2$ 个重叠的 $T\times T$ 图块；每个图块白化、算稀疏特征、乘 $P$、L2 归一化，得到图块表征 $\beta_{ij}$；在空间上做局部平均池化，再在每个位置做 L2 归一化，拼成图像表征 $z$。邻居定义为同一张图上横纵坐标都相差不超过 $d$ 的图块；$d$ 取到 $S-T+1$ 时整张图的图块互为邻居。

#### 与深度隐嵌入方法的联系

作者指出式 (1) 可视为 VICReg 的最简形式：方差-协方差正则换成硬约束，深度编码器换成稀疏特征函数。他们还引用同组工作，说 VICReg 本质上也在给图块建表征，以此加强这一联系。完整推导在附录 K。

### §3 实验结果

#### 两种稀疏特征

$f_{vq}$：1-稀疏矢量量化，最近的字典元素位置为 1。原文定义里写的是对距离取 argmax，应理解为 argmin（附录 D 算法 1 第 10 行也有同样的笔误）。用它的模型叫 SMT-VQ。

$f_{gq}$：字典的每一列是一个图块，与 $x$ 余弦相似度不低于阈值 $t$ 的位置置 1，其余为 0，所以一次可以激活多个元素。用它的模型叫 SMT-GQ。作者说它在基准上与稀疏编码特征相当，但不需要迭代推断，更快。

两类实验都用 $6\times 6$ 图块，池化核 4、步长 2。

#### MNIST

字典用 1-稀疏编码（即聚类）学得，嵌入维数 32。**表 1** 比较两种字典大小（16384、65536）和两种上下文范围（3 像素、整图），并加了一列把图块当词、整图当句子训练的 GloVe 嵌入。读法：每一列从上到下看上下文范围的影响，3 像素都优于整图（如 65536 字典：99.3% 对 98.9%）；横向看，GloVe 略差。作者的解释是 MNIST 图块空间更接近流形，共现信息用处不大。

**表 2** 是嵌入维数从 2 到 32 的扫描：2 维 97.1%，3 维 98.3%，4 维 98.8%，之后缓慢升到 99.2%。作者注意到 4 维嵌入归一化后落在 3 维球面上，于是推测 MNIST 图块空间近似一个 3 维流形，并类比高对比度自然图块的已知低维结构。这是由准确率曲线拐点得出的推断，不是直接的维数估计。

#### CIFAR-10 和 CIFAR-100

设置：VQ 的字典由 1-稀疏编码学得；GQ 的字典直接从所有图块随机采样。彩色 $t=0.3$，灰度 $t=0.45$，嵌入维数 384。彩色时丢掉 $P$ 的前 16 维约涨 1%。对照组是 ResNet-18 上的 SimCLR 和 VICReg，训练 1000 个 epoch，默认用随机缩放裁剪和水平翻转；SMT 训练集包含原图和水平翻转图。颜色方面有四档：只用原图；只用灰度图；原图加灰度（SMT 把彩色嵌入和灰度嵌入拼接，SSL 加随机灰度增强）；完整增强（颜色抖动等，只有 SSL 有）。

**表 3（CIFAR-10）** 怎么看：行是颜色增强档位，列是 SMT-VQ（100K 字典）、SMT-GQ（8192、65536）、SimCLR、VICReg。关键对比：

| 档位 | SMT-GQ 65536 | SimCLR | VICReg |
|---|---|---|---|
| 原图 | 81.1% | 68.3% | 70.2% |
| 仅灰度 | 78.9% | 80.6% | 81.3% |
| 原图 + 灰度 | 83.2% | 85.7% | 83.7% |
| 完整增强 | — | 90.1% | 91.1% |

SMT-VQ 只在灰度档有数字（78.4%），因为作者发现 VQ 在彩色图块上不如灰度。

**表 4（CIFAR-100）** 同样结构：原图档 SMT-GQ 65536 为 53.2%，两种 SSL 都约 32.5%；原图加灰度档 SMT 57.0%，SSL 为 48.9% 和 46.0%；完整增强下 SSL 为 63.7% 和 65.4%。在 CIFAR-100 上，只要没有完整颜色增强，SMT 每一档都领先。

容易误解的地方：表中「原图」档并非对 SSL 不做任何增强，SSL 仍然使用随机裁剪和翻转，只是没有颜色增强。作者坦言找不到简单办法把颜色抖动这类增强加到 SMT-GQ 上，所以最后一档空着。最大差距出现在 SSL 最弱的设置下，这一点在引用数字时要说明。

正文最后把读者指向附录里的消融：上下文范围（G）、训练样本数（H）、KNN 与线性探测（I）、把谱嵌入换成不尊重局部性的降维会显著变差（E）。

#### 可视化

**图 4** 有四个小图，每个小图左上角红框是一个字典元素，后面按余弦相似度从高到低排列它在嵌入空间的近邻图块（已反白化以便观看）。(a) 是 MNIST 里一段微弯的笔画，(b) 是数字 4 的中心部分，(c) 是 CIFAR 里车轮的一部分，(d) 是动物脸的一部分。作者认为近邻在语义上一致，相当于图 2(f) 的高维版本。这是定性展示，没有量化指标。

### §4 相关工作

作者沿四条线简述背景。一是 SOTA 自监督方法和试图从理论上理解它们的工作（散射网络、神经正切核等）。二是信号模式建模的谱系：小波、可操纵与可平移滤波器、基追踪、稀疏编码与 ICA，以及在字典元素之间引入拓扑和变换的工作（拓扑 ICA、Cadieu 与 Olshausen 的形状-运动模型），还有用拓扑工具研究自然图块空间的工作、流形学习和谱聚类。三是生物视觉建模：稀疏编码学出类似 V1 简单细胞感受野的字典；视觉皮层做层级流形解缠的假说；知觉拉直的心理物理和 V1 证据被引为对 SMT 的支持；视频线性化的工作。四是「第一性原理」的白盒模型（PCANet、ReduNet、简约与自洽原则），以及一些表明浅层或基于图块的模型与深度网络差距不像想象中大的研究。

我认为这一节对课题有用的是它给出的引用线索：拓扑 ICA 与形状-运动模型是「内容 / 变换分离」的前人工作；知觉拉直的两篇是 SMT 二阶目标的实验旁证。

### §5 讨论：局限和方向

作者总结后列出四个局限：要扩展到 ImageNet 这类更大的数据集；需要白盒的层级模型来理解层级表征怎么形成；谱嵌入与上下文无关，而上下文化嵌入明显有好处；本文只用了稀疏特征，$f$ 其实可以是任何能捕捉局部结构的函数，比如取二次展开时式 (1) 就退化为慢特征分析。最后一段重申：极简模型更容易分析，可以帮助建立关于最优性和效率的理论，也便于建模生物学习系统。

### 附录简述

- **A、B 词嵌入。** WikiText-103，约 1.03 亿词元，词表取频率最高的 33,474 个词，上下文为前后各 4 个词，$f$ 为独热编码，所以 $P$ 的每一列直接就是词向量。**图 5** 对四个查询词各画一张图，把每个词与查询词的共现次数和嵌入余弦相似度对照着画出来，并标出最近的 10 个词和共现最多的 10 个词。看点是两组词基本不重合：与动物名共现多的是泛用词，嵌入最近的是其他动物；与城市名最近的是其他大城市。这直观展示了「相似 = 上下文模式相似」。
- **C 白化。** 每个图块减去上下文均值（邻近图块的平均），而不是全局均值，作者说这样更好；然后乘 $(\lambda I + \Sigma)^{-1/2}$。可视化时乘其逆。
- **D 1-稀疏字典学习。** 即 K-means；高维稀疏数据上先投到单位球面，用球面 K-means。给出在线算法 1。
- **E 消融：维数。** 图 6(a)：只用稀疏特征 71%，加白化 75%，且这两者不随字典变大而提升；加谱嵌入后随字典增大持续提升。图 6(b)：PCA 降维时准确率随维数减少单调下降；SMT 先升后降，500 维峰值 79.4%，高于同维 PCA 的 59.9% 和不降维 PCA 的 75.2%。
- **F SSL 超参。** solo-learn 流程，ResNet-18，批大小 256，LARS，10 个 epoch 预热后余弦衰减，以及各自的颜色抖动参数。
- **G 上下文范围。** 表 5：CIFAR-10 上 $d$ 为 4、6、12、24、32 时分别为 78.0%、78.5%、78.5%、79.0%、79.4%，与 MNIST 的趋势相反。作者解释：CIFAR 需要捕捉远处部件（如动物的腿和头）的共现；MNIST 更像流形，大范围共现反而像过拟合，需要小范围来提取慢特征。
- **H 训练样本数。** 表 6：从 1000 到 50000 张，SMT 由 58.7% 升到 79.4%，SimCLR 由 28.9% 升到 68.3%。小数据时差距最大。
- **I KNN 与线性探测。** 表 7：KNN 在 500 维达到峰值 79.4%；线性探测在 3200 维达到峰值 81.0%。作者认为 SMT 的线性层对分类不是最优，但已经抓住了大部分有用信息。
- **J 软 KNN。** 近邻投票按余弦相似度加权，再过带温度的 softmax；全部实验 $K=30$，温度 0.03。
- **K 与 VICReg 的联系。** 把 SMT 推广为 $\min_{f,g}\lVert ZD\rVert_F^2$，约束 $ZZ^\top = I$，$Z = g(f(X))$。VICReg 的方差项从铰链换成平方、三项权重都取 1 后，方差项和协方差项合起来就是 $\lVert ZZ^\top - I\rVert_F^2$，于是作者把它与硬约束等同，得到同一目标。需要注意：软惩罚和硬约束在数学上并不等价，这一步是类比性的。
- **L 相似性作为方向导数。** 在数据图上，从 $x_i$ 指向邻居 $x_j$ 的方向取为稀疏特征之差，步长取 1，方向导数就是 $g(f(x_j)) - g(f(x_i))$，相似性损失即它的平方和。
- **M 误分类可视化。** 图 7–9：被误分的鹿、狗图像，24 个近邻几乎都是马；右侧是各近邻里与原图对应位置最相似的图块。作者认为错误来自局部部件匹配（鹿角只占相似度的一小部分），需要层级表征来解决。
