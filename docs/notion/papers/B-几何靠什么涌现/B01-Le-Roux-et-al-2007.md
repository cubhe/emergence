# B01｜Le Roux et al. 2007｜Learning the 2-D Topology of Images｜从数据中学习图像的二维拓扑

> Notion 原页：https://www.notion.so/43851f3253a981a29884d90feba63021

> 🧭 **作者与谱系**：Nicolas Le Roux（Mila / Google DeepMind）、Yoshua Bengio（Mila / 蒙特利尔大学，图灵奖得主）、Pascal Lamblin、Marc Joliveau、Balázs Kégl。属「Mila 表征学习早期探索线」。
> **学术脉络**：早期探索“不告知像素邻接关系能否仅靠图像统计恢复 2D 空间拓扑”的精巧实验，用像素相关性 + Isomap 还原打乱像素的网格排布，是 SMT 共现谱恢复拓扑（C02）的早期精神前驱。
>
> **引用数量**：17 次（OpenAlex，2026-12）
>

**原文**：Le Roux, Bengio, Lamblin, Joliveau, Kégl, *Learning the 2-D Topology of Images*, NIPS 2007。[论文集 PDF](https://proceedings.neurips.cc/paper_files/paper/2007/file/7fa732b517cbed14a48843d74526c11a-Paper.pdf)

**形式**：中文解读 + 全文中英对照，PDF 共 11 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `B01-le-roux-2007-2d-topology.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 打乱像素后，相关性能找回图像网格吗？</b></summary>

*Can pixel correlations alone rebuild a shuffled image grid?*

**问题与直觉 · Question**

设想收到成千上万张照片，每张的像素都被同一个未知置换打乱。据这份解读，Le Roux 等人要回答的是，能否只靠数据找回像素的二维排布。他们的结果大体是肯定的。强度一起涨落的像素很可能彼此相邻，把高相关像素放近，就能拼回近似网格。这为“二维结构必须作为强先验硬编码”的看法提供了一个反例。

Imagine receiving thousands of photos whose pixels were all scrambled by the same unknown permutation. According to this guide, Le Roux and colleagues ask whether the 2-D layout can be recovered from data alone. Their results suggest it largely can. Pixels whose intensities rise and fall together are probably neighbors, so placing highly correlated pixels close together rebuilds an approximate grid. This offers a counterexample to the view that 2-D structure must be hard-coded as a strong prior.

**方法 · Method**

关键一步是嵌入像素本身，共约1000个点。像素i、j在n张图上的经验相关系数ρij被换算为伪距离Dij = √(−log|ρij|)。这相当于假设|ρij|是两者未知二维坐标的高斯核。随后Isomap只在每个像素的k = 4个最近邻之间连边，用最短路径近似测地距离，再做度量多维尺度分析（MDS）并保留前两维。

The key step is to embed the pixels themselves, roughly 1000 points. For pixels i and j, the empirical correlation ρij over n images is converted to a pseudo-distance Dij = √(−log|ρij|). This amounts to assuming that |ρij| is a Gaussian kernel of their unknown 2-D positions. Isomap then links each pixel only to its k = 4 nearest neighbors, approximates geodesic distances by shortest paths, and applies metric multidimensional scaling (MDS), keeping the top two dimensions.

**关键证据 · Evidence**

唯一的定量结果是NORB 27×27图像上的图3。用相似变换（旋转、各向同性缩放、镜像）把嵌入对齐到真实网格后，位置RMSE从10张图的9.25像素降到50张的2.43像素、100张的1.68像素、1000张的1.21像素和2000张的1.13像素。这说明约100张图就能恢复可用的排布，但误差是在排除上述对称之后才衡量的。

The only quantitative result is Figure 3 on NORB 27×27 images. After the embedding is aligned to the true grid by a similarity transform (rotation, isotropic scaling, mirroring), position RMSE falls from 9.25 pixels with 10 images to 2.43 pixels with 50, 1.68 pixels with 100, 1.21 pixels with 1000, and 1.13 pixels with 2000. This shows that about 100 images yield a usable layout, with error measured only after those symmetries are removed.

**再看一步 · A second result**

图2解释了Isomap为何优于普通MDS。以真实网格距离为横轴，相关伪距离只在近处呈线性，远处因|ρ|趋近零而发散，噪声也大。k = 4邻域图上的最短路测地距离则几乎全程线性。这与图1中MDS塌成无形点云的现象相吻合。可见有用信号集中在局部相关里，邻域图负责把局部关系拼成全局几何。

Figure 2 explains why Isomap beats plain MDS. Plotted against true grid distance, the correlation pseudo-distance is linear only for nearby pixels. Far away it becomes noisy and diverges, because |ρ| near zero sends −log|ρ| toward infinity. Shortest-path geodesic distances on the k = 4 graph stay nearly linear throughout. This matches Figure 1, where MDS collapses into a shapeless cloud. The useful signal is concentrated in local correlations, and the graph stitches these local relations into global geometry.

**结论边界 · Limits**

方法依赖平稳性，即相关主要取决于像素间的位移，并随距离下降。解读作者认为这才是真正起作用的先验，但论文没有量化它。MNIST给出了具体的失败情形。边缘背景像素几乎恒定，彼此显得“相似”，会把流形折叠，因此须删去标准差低于最大值15%的像素。维数被预设为二，也没有下游分类实验表明恢复出的拓扑真正有用。

The method relies on stationarity, meaning correlation depends mainly on pixel displacement and decays with distance. The guide's writer views this as the prior that actually does the work, but the paper does not quantify it. MNIST provides a specific failure case. Its border pixels are nearly constant background and appear mutually similar, which folds the manifold unless pixels below 15% of the maximum standard deviation are dropped. The dimension is fixed at two, and no downstream classification test shows the recovered topology is useful.

**实验设想 · Proposed test**

我们提议把NORB 27×27图像中每个像素的强度级各自做一次固定随机置换。这种可逆重编码保留全部信息，却打乱线性相关。比较论文的相关距离与预测距离，后者用非线性回归由像素j预测像素i的准确度来定义。对照组不做重编码，其余设置相同。指标为相似变换对齐后的RMSE（像素）。若只有预测距离恢复网格，说明共享依赖仍在但无法线性读出。若两者都失败，则恢复依赖强度编码的平滑性。

We propose recoding every NORB 27×27 pixel with its own fixed random permutation of intensity levels. This invertible map keeps all information but scrambles linear correlation. We compare the paper's correlation distance with a predictive distance, defined by how accurately a nonlinear regressor predicts pixel i from pixel j. The control skips recoding, with all other settings unchanged. The metric is similarity-aligned RMSE in pixels. If only prediction recovers the grid, shared dependence persists without linear readout. If both fail, recovery relies on smooth intensity coding.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://proceedings.neurips.cc/paper_files/paper/2007/file/7fa732b517cbed14a48843d74526c11a-Paper.pdf)

</details>

## 解读

### 一句话结论

把图像像素按一个固定但未知的置换打乱之后，只用像素强度之间的相关系数，加上 Isomap 降到二维，就能把像素的相对位置大致复原。在 NORB 的 27×27 图像上，约 100 张训练图就能得到可用的排布，2000 张时对齐后的位置误差约 1.13 个像素（图 3）。证据是小规模的演示实验（两个图像数据集加一个音频数据集），没有下游任务的定量对比，但对「二维结构是否需要硬编码为先验」这个问题给了清楚的反例。

### 这篇在回答什么问题

卷积网络、SIFT 等方法都预先知道「哪个像素挨着哪个像素」。LeCun 和 Denker（1992）等人猜测：如果从所有置换上的均匀先验出发，指定这种二维结构需要大量信息，所以它只能是一个很强的先验。本文把问题变成一个可检验的任务：给你一批像素顺序被同一个未知置换打乱的图像，能否只从数据里恢复像素的二维排布，并把向量重新排成网格图像，供依赖网格的算法使用。

### 核心想法和方法

把每个**像素**当成要嵌入的一个点（约 1000 个点），而不是把每张图当成点。相邻像素的强度高度相关，所以用相关性定义像素之间的距离，再用流形学习把这些点放到二维平面上。

距离的定义：设像素 $i,j$ 在 $n$ 张图上的经验相关系数为 $\rho_{ij}$。作者取绝对值（边缘两侧的像素是负相关的，但离得近），并假设它等于嵌入坐标上的高斯核：

$$
\lvert\rho_{ij}\rvert = \exp\!\left(-\tfrac12\lVert x_i-x_j\rVert^2\right) \;\Rightarrow\; D_{ij} = \sqrt{-\log\lvert\rho_{ij}\rvert}
$$

其中 $x_i$ 是像素 $i$ 待求的二维坐标，$D_{ij}$ 是喂给流形学习的伪距离。核宽度只会整体缩放嵌入，所以不需要。

嵌入：比较了 MDS、Isomap、LLE、MVU，Isomap 最好。Isomap 先在每个像素的 $k=4$ 个最近邻之间连边，用最短路径近似测地距离，再做度量 MDS：对平方距离矩阵双中心化得到 Gram 矩阵 $M$，取前两个特征向量 $v_k$ 和特征值 $\lambda_k$，第 $i$ 个像素的坐标为 $x_{ik}=v_{ki}\sqrt{\lambda_k}$。图 2 解释了 Isomap 为什么比 MDS 好：伪距离只在小邻域内和真实网格距离成线性关系，而邻域图上的测地距离和真实距离几乎全程线性。

预处理与重排：方差低于最大标准差 15% 的像素直接去掉（MNIST 边缘是固定背景，这些像素方差几乎为 0，彼此「相似」，会挤在一起把流形折叠起来；NORB 背景多变，这一步不删任何像素）。得到嵌入后，旋转坐标轴使之对齐网格，再用凸组合把每个输入强度分配到网格点上：

$$
M_{i,j} = \sum_k w_{i,j,k}\, x_k,\qquad w_{i,j,k}\propto \exp\!\big(-\gamma\lVert (i,j)-p_k\rVert_1\big)
$$

$p_k$ 是第 $k$ 个输入像素的嵌入坐标，$x_k$ 是它的强度，只对 L1 距离小于 2 的像素求和，$\gamma=3$。注意原文式 (3) 和算法 1 里的指数漏了负号，按文字描述（远处权重更小）应为负。

### 关键结果

- **四种方法的比较**（图 1，NORB 250 张图）：Isomap 的嵌入最接近规则网格，MDS 塌成一团最差，LLE 有斜向变形，MVU 被拉成扇形。只有可视化，没有数字。
- **样本量曲线**（图 3，NORB 27×27）：相似变换对齐后的 RMSE 分别为 10 张 9.25、50 张 2.43、100 张 1.68、1000 张 1.21、2000 张 1.13 像素。
- **MNIST 全流程**（图 4）：打乱后的数字经嵌入和重采样，能重新排成可辨认的数字图像。只有示例图。
- **音频**（第 5 节末、图 5）：100 首 blues 曲子，30 个频带 × 30 帧的声谱图块共 2600 个，去掉 30 个低方差坐标后，Isomap 也恢复出时间—频率二维结构；特征值谱显示前两个特征值占优。
- **样本复杂度论证**（第 6 节）：$d$ 个元素的置换约有 $d!$ 种，取对数约 $d\log d-d$；MNIST 有效像素 $d=400$ 时约 2000。作者认为实际需要更少，原因有二：对称性和小误差构成大的等价类；成对相关提供 $d(d-1)/2$ 个打分，而不是一个标量。
### 假设和局限

- **依赖平稳性**。方法之所以成立，是因为自然图像的相关性主要取决于像素间的位移，并随距离单调下降。我认为这才是真正起作用的先验：相关性只是位移的函数。作者在第 6 节承认，「偏好让相邻像素分布相似的排列」本身就是一个额外先验，并自问这个先验有多强、多大程度上只适用于自然图像，但没有回答。我认为它比直接给定二维网格弱，但论文没有量化这一点。
- **维数要事先给定**。作者直接嵌入到二维；维数能从特征值谱里读出来只在音频上展示了，图像上只是一句话的说法。
- **评价很薄**。只有 NORB 一组 RMSE 数字；MDS、LLE、MVU 没有定量对比；摘要说要展示「如何利用」恢复出的拓扑，但正文没有任何分类或卷积网络的下游实验。
- **尺度小**。约 1000 个像素，$k=4$；$k$ 更小时邻域图不连通，Isomap 无法处理。
- **非线性统计没用上**。只用二阶统计（相关），对强度分布的高阶依赖未作探讨。
- **镜像、旋转、缩放不可辨识**。作者用相似变换对齐后再算误差，本质上是在商掉这些自由度之后衡量。
### 和「SMT / 涌现」课题的关系

- **问题 3 的直接前人工作**。这正是「不告诉你哪个像素挨着哪个像素」的原始版本。你的玩具光场是 5×5 像素 × 5×5 视角，共 625 个变量，规模和本文（约 1000 像素）相当，可以把本文流程原样搬过去当基线：相关距离 + Isomap，嵌入到 $d$ 维，看特征值谱是否给出 4 个主导维度。
- **测量方法可以直接借**。「相似变换（Procrustes）对齐后的 RMSE」就是一个先商掉规范自由度（旋转、缩放、镜像）、再测线性可读出性的指标。它对应问题 5 的商空间观点和问题 6 的「线性可读出」候选。对 4D 光场，空间轴和视角轴的尺度不同，应改用仿射或分块相似变换。
- **和 SMT 的关系**。我认为 SMT 第二层做的是同类事情：按字典元素在时间上的共激活相似性，把它们嵌入一个低维流形。本文的对象是像素，用的是静态相关；SMT 的对象是稀疏码元，用的是时间邻近。可以把本文看成「像素层面的 SMT 前身」，也可以作为对照：只用二阶相关能走多远。
- **问题 2（位移）**。本文恢复的拓扑正是让卷积，也就是平移等变成为可能的那一层结构。方法依赖「相关只取决于位移」，这和「位移可以跨纹理共享」是同一个平稳性假设的两面。
- **不同之处**。本文不做预测，也不学习世界状态，只恢复输入空间的几何；它不区分 what 和 where，也不涉及相机算子。
### 可以动手的小实验

1. **复现样本量曲线，加一个平稳性对照**。输入：自然图像 16×16 patch，N ∈ {10, 30, 100, 300, 1000}，像素打乱。测量：Procrustes 对齐后的 RMSE。对照组：把每张图乘一个固定的空间不均匀增益图，或换成居中物体（类 MNIST），破坏平稳性。预期：自然 patch 下 RMSE 随 N 快速下降，非平稳组变差、边缘折叠。若非平稳组同样好，说明起作用的不是平稳性，而是单纯的局部相关衰减。
2. **玩具光场的 4D 拓扑恢复**。输入：你的 5×5×5×5 光场样本，625 个变量打乱。做法：相关距离 + Isomap（或拉普拉斯特征映射）嵌到 2、3、4、6 维，看特征值谱。测量：对 $(x,y,u,v)$ 做仿射对齐后的 RMSE，以及嵌入轴和 $(x,u)$ 的夹角。预期（我的推测）：场景只有单一深度（视差 $s$）时，$L(x,u)=f(x-su)$，沿极平面图（EPI）斜线 $x-su=\text{常数}$ 的变量几乎完全相关，嵌入会塌成以 $(x-su,\,y-sv)$ 为轴的 2 维；深度有变化时视角方向才有独立的方差，主导维数才可能升到 3–4。若出现干净的 4 个主导特征值并对齐到 $(x,y,u,v)$，说明仅二阶统计就足以恢复光场的几何；若只有 2 个主导维度，说明视角维度被空间维度吸收，需要预测或高阶统计。
### 阅读指引

全文 7 页正文，很短，可以一口气读完。先看摘要和第 1 节的问题设定，然后看第 3 节式 (1)（整篇的核心就是这一个距离），再看图 2 和图 3：图 2 解释 Isomap 为什么比 MDS 好，图 3 给出唯一一组定量结果。第 4 节和算法 1、2 是把嵌入重新排成网格的工程细节，关心实现再看，并注意指数符号的笔误。第 6 节的计数论证值得读，它解释了为什么样本需求比直觉低得多。第 2 节的 MDS 公式在 PDF 里排版有错位，可对照本解读的说明。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| topology (of pixels) | 像素拓扑 | 哪些像素彼此相邻 |
| permutation | 置换 | 固定但未知的像素重排 |
| manifold learning | 流形学习 |  |
| embedding | 嵌入 | 这里是把每个像素放到二维平面 |
| pseudo-distance | 伪距离 | 由相关系数换算的距离 |
| empirical correlation | 经验相关系数 |  |
| geodesic distance | 测地距离 | 邻域图最短路近似 |
| neighborhood graph | 邻域图 |  |
| metric MDS | 度量多维尺度分析 |  |
| double-centering | 双中心化 |  |
| Isomap | Isomap |  |
| LLE / MVU | 局部线性嵌入 / 最大方差展开 |  |
| low-variance pixel | 低方差像素 |  |
| convex average | 凸组合平均 |  |
| smoothing coefficient | 平滑系数 | 即 $\gamma$ |
| similarity transformation | 相似变换 | 旋转、缩放、镜像、平移 |
| RMSE | 均方根误差 |  |
| spectrogram | 声谱图 |  |
| VC-dimension | VC 维 |  |
| equivalence class | 等价类 |  |
| local connectivity | 局部连接 |  |
| intrinsic dimensionality | 内在维数 |  |

## 逐节解读

### §1 引言：问题设定

本节先区分两类学习算法：一类把输入当成无结构的向量（SVM、决策树、普通神经网络），另一类利用输入的拓扑（卷积网络、时延网络、SIFT）。随后提出被检验的猜想（文献 [8, 2]）：在所有置换上均匀先验时，二维结构需要很多比特才能指定。作者设计的检验任务是：像素被一个固定未知的置换打乱，能否从少量样本里恢复相对位置。基本思路一句话：找一个二维嵌入，使强度分布相似的像素彼此靠近。本节还说，图像上前两个维度占主导，但没有给出对应的图。

### §2 所用的流形学习方法

图像为 27×27 到 30×30，所以要嵌入的点约 1000 个，这个规模下 MDS、Isomap、LLE、MVU 都算得动。本节重点回顾 Isomap：k 近邻建图，最短路近似测地距离，再做度量 MDS。MDS 那一步是：对平方距离做双中心化

$$
M_{ij} = -\tfrac12\Big(D_{ij}^2 - \tfrac1n\textstyle\sum_{l} D_{lj}^2 - \tfrac1n\sum_{l} D_{il}^2 + \tfrac1{n^2}\sum_{l,m}D_{lm}^2\Big),
$$

取前 $d$ 个特征对，坐标为 $x_{ik}=v_{ki}\sqrt{\lambda_k}$。PDF 里这一段的公式排版严重错位，读原文时以上式为准。

### §3 拓扑发现：距离怎么定义

核心是式 (1)。用相关系数的绝对值，理由是强边缘两侧的像素负相关但很近。把 $\lvert\rho_{ij}\rvert$ 看作高斯核取值，反解得到 $D_{ij}=\sqrt{-\log\lvert\rho_{ij}\rvert}$。$\rho\to1$ 时距离趋于 0，$\rho\to0$ 时距离发散，所以远处像素之间的距离噪声很大，这也是后面要靠测地距离的原因。作者明确说其他相似度大概也可行，选相关只因简单。

§3.1 处理低方差像素。MNIST 边缘像素几乎恒为背景，它们彼此「相似」，会把流形折起来。做法是丢掉标准差低于最大值 15% 的像素；NORB 背景多变，这一步什么也不删。

### §4 重新排成网格图像

两步：先选坐标轴（嵌入只确定到旋转为止），再把散布在不规则位置上的像素强度重采样到规则网格。横轴取散布较小的方向，纵轴与之正交。重采样是式 (2)–(3) 的凸组合，权重随 L1 距离指数衰减，正文说只用 L1 半径 2 以内的输入像素（找不到就扩大半径）；算法 1 的伪代码却是从半径 1 开始逐次加 1，直到找到邻居为止，两处不完全一致。$\gamma$ 试过 1、3、10，取 3：$\gamma$ 大接近最近邻，小则更平滑但损失分辨率。容易误解的地方：式 (3) 和算法 1 的指数都没有负号，与「远处权重小」的文字矛盾，应是笔误。本节还和 Hyvärinen 等的地形 ICA [4] 作了区分：后者从原始数据训练图模型，而不是从连续嵌入出发。

算法 1 是完整流程：算均值方差、删低方差列、算全部成对相关、换成伪距离、Isomap 降到二维、旋转、算权重。默认参数为 $\delta=0.15$，$k=4$，输出尺寸为 $\sqrt N\times\sqrt N$，$\gamma=3$。算法 2 只是用这些权重把一条新向量变成图像。

### §5 实验

数据：MNIST，以及 NORB 的「抖动物体 + 杂乱背景」子集（108×108 经 4×4 平均降到 27×27）。$k=4$；更小的 $k$ 常导致邻域图不连通。

- 图 1（NORB，250 张）：四种方法的嵌入散点，圆的大小和灰度编码像素原本的位置。看法：颜色梯度越平滑、越像规则网格越好。Isomap 的点阵接近一块规则的方形网格；LLE 也呈网格状但有斜向变形；MVU 被拉成扇形；MDS 塌成一团不规则的点云，看不出网格。
- 图 2：横轴为网格上的真实距离，纵轴分别为伪距离（a、c）和测地距离（b、d），参考点分别取左上角和中心。伪距离只在近处线性、远处饱和发散；测地距离几乎是一条直线。这张图是 Isomap 优于 MDS 的机制解释。
- 图 3：样本数 10、50、100、1000、2000 时的嵌入，第二行是相似变换对齐后的结果，第三行是 RMSE（9.25、2.43、1.68、1.21、1.13）。对齐允许旋转、各向同性缩放和镜像，所以 RMSE 衡量的是商掉这些自由度后的误差。
- 图 4：MNIST 一张数字从原图到打乱、到嵌入散点、再到重建网格图的四行示意。
- 音频：Tzanetakis 和 Cook 的音乐流派数据集 [14] 中前 100 首 blues，FFT 每秒 86 帧，保留前 30 个频带（每带 21.51 Hz），取 30 帧为一块，共 2600 块。图 5(a) 是去掉 30 个低方差坐标后的嵌入，图 5(b) 画前 10 个特征值及相邻特征值之比，比值在第 2 个位置出现最高峰，用来说明前两维占优。
### §6 讨论：为什么样本需求这么低

作者用计数论证回应 [8]：$d$ 元置换的个数由斯特林近似约为 $\sqrt{2\pi d}\,(d/e)^d$，取对数约 $d\log d-d$，作者把它当作有限函数类的容量（称为 VC 维）。按 Vapnik 的有限类界，泛化差距约为 $\sqrt{\log(N/\eta)/(2n)}$ 的量级，样本数是 $d\log d$ 的倍数就够。MNIST 有效像素 $d=400$ 时约 2000，比实际所需多，作者给了两个解释：图像的对称、旋转和小误差构成大等价类；成对相关一次给出 $d(d-1)/2$ 个打分，信息远多于一个标量损失。

本节还提出一个更一般的原则：若计算只能在变量子集上局部进行，就应把彼此依赖的变量放在一起，这对应大脑中空间相邻神经元的局部连接，也正是卷积网络利用的结构。作者顺带指出，相邻像素相关在多个尺度上成立，这也是 ICA 和专家乘积模型学出类 Gabor 滤波器的原因。注意：这部分是推测，没有实验支撑；把 $\log d!$ 称为 VC 维是一种宽松说法。

### §7 结论与展望

作者总结：少量样本即可几乎完美地恢复图像二维拓扑，唯一需要的先验是坐标维数；在声音数据上也有效。展望是维数未知的情形：不再强行排成网格，而是保留嵌入，只连接坐标相近的输入（如 k 近邻）。这种嵌入对其他类型数据是否有用，作者认为尚不清楚。
