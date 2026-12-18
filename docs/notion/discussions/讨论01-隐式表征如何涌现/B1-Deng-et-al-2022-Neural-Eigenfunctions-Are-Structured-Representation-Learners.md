# B1｜Deng et al. 2022｜Neural Eigenfunctions Are Structured Representation Learners｜用神经网络直接学习谱坐标

> Notion 原页：https://www.notion.so/43951f3253a98146a5aac7c87b2ab236

> 🧭 **作者与谱系**：第一作者 Zhijie Deng（上海交通大学）与 Jiaxin Shi（斯坦福）贡献相同，通讯作者是清华大学的朱军（Jun Zhu），合作者有 Hao Zhang（UC Berkeley）、Peng Cui（清华）和 Cewu Lu（上海交大）。据我所知，Deng 和 Shi 都出自朱军在清华的贝叶斯机器学习组，Shi 长期做用谱方法估计核特征函数；这篇是同组 NeuralEF（Deng, Shi & Zhu 2022）的应用扩展。
> **学术脉络**：这条线从谱聚类（Shi & Malik 2000）和拉普拉斯特征映射（Belkin & Niyogi 2003）出发，经 EigenGame（Gemp et al. 2020）、NeuralEF 到这里，把“求核的前 k 个特征函数”交给神经网络；在自监督一侧，它接 HaoChen et al. 2021 的谱对比损失和 Johnson et al. 2022 的增强核，并把 Barlow Twins 解释成它的近似。合集里，它是 Chen et al. 2023（C02）“稀疏地标 + 谱嵌入”去掉地标、直接参数化特征函数的对应路线；Le Roux et al. 2007（B01）用像素相关做谱嵌入恢复拓扑，Franzius et al. 2007（B03）的慢特征分析也可以写成时间邻接图上的同类特征问题。讨论 01 第 6.1 节把它列为“B 组：直接学函数”的参考。
>
> **引用数量**：16 次（OpenAlex，2026-12）
>

**原文**：Zhijie Deng, Jiaxin Shi, Hao Zhang, Peng Cui, Cewu Lu, Jun Zhu, *Neural Eigenfunctions Are Structured Representation Learners*, arXiv 2022（v3 2023-12-08）；期刊版 IEEE TPAMI 48(3)。[arXiv](https://arxiv.org/abs/2210.12637)

**形式**：中文解读 + 逐节讲解，PDF 共 7 页。原文不是开放许可（arXiv 非独占分发许可；期刊版由 IEEE 出版，OpenAlex 未记录开放许可），所以不收原文译文，读原文请点上面的链接。

> 📎 *pdf: `deng-2022-neural-eigenfunctions.pdf`* （Notion 附件，未随仓库导出）

## 解读

### 一句话结论

这篇把“求一个相似性核的前 $k$ 个特征函数”交给一个神经网络来做，得到的表征叫 Neural Eigenmap：各维互相正交，并按特征值从大到小排好序，所以截断前几维就能当短编码用。证据是工程性的：在 ImageNet 上训练后做跨数据集检索，正文称达到相近 mAP 所需维数最多少 16 倍；线性探针和迁移也与主流自监督方法持平或略好。排序是否真的对齐特征函数，只在一维 RBF 核上直接验证过，对图像用的增强核只有间接证据。

### 这篇在回答什么问题

拉普拉斯特征映射、谱聚类这类谱方法有清楚的理论含义，但要对全体样本的相似矩阵做特征分解，规模上不去，也不能直接给新样本编码。另一方面，自监督学习的理论工作（HaoChen et al. 2021 等）已经说明，对比学习学到的表征接近某个“增强核”的谱嵌入，但谱对比损失只恢复特征函数张成的子空间，不保留顺序。作者要回答：能不能用网络直接逼近有序的主特征函数，在 ImageNet 和百万节点的图上跑起来，并且让“有序”本身变成可用的性质？

### 核心想法和方法

核积分算子把函数 $f$ 映为 $(T_\kappa f)(x)=\int \kappa(x,x')f(x')p(x')\,dx'$，特征函数满足 $T_\kappa\psi=\mu\psi$。网络 $\psi:\mathcal X\to\mathbb R^k$ 的第 $j$ 个输出要逼近第 $j$ 大特征值对应的特征函数。

图像上用的核来自数据增强（Johnson et al. 2022）：

$$
\kappa(x,x')=\frac{p(x,x')}{p(x)\,p(x')},\qquad R=\mathbb E_{p(x,x')}\big[\psi(x)\psi(x')^\top\big]
$$

其中 $p(x,x')$ 是两张增强视图来自同一原图的联合概率，$R$ 是 $k\times k$ 矩阵，用一个批次里的视图对 $(x_b,x_b^+)$ 直接估计，核本身从不显式算出。

训练目标沿用 NeuralEF（式 3、式 8）：第 $j$ 个输出增大自己的 $R_{jj}$，同时只为与排在前面的输出相关付出惩罚：

$$
\ell=-\sum_{j=1}^{k}R_{jj}+\alpha\sum_{j=1}^{k}\sum_{i\lt j}\tilde R_{ij}^{\,2},\qquad \tilde R_{ij}=\mathbb E\big[\mathrm{sg}(\psi_i(x))\,\psi_j(x')\big]
$$

$\mathrm{sg}$ 表示停止梯度，$\tilde R_{ij}$ 与 $R_{ij}$ 数值相同，只是求导时把前面的输出 $\psi_i$ 当成常数；归一化由网络末端的 $L^2$-BN 层完成。正是这种单向惩罚打破了各维之间的对称，使解按特征值排序。若把停止梯度去掉（式 9），最优解退化为前 $k$ 个特征函数的任意线性混合，作者在线性探针实验里就用这个版本，并指出 Barlow Twins 的目标（式 10）是它的一个近似：Barlow Twins 把对角元推向 1、惩罚全部非对角元，而这里直接最大化对角元、只罚下三角。

图上直接用归一化邻接矩阵 $\bar A=D^{-1/2}AD^{-1/2}$ 当核（式 12）。它可能不是半正定的，定理 1 证明只要核至少有 $k-1$ 个正特征值，同样的优化仍给出前 $k$ 个主特征函数；证明方法是把核整体平移最小特征值（附录引理 1）。

### 关键结果

- 检索（§6.1，图 2）：ImageNet 上训练的 ResNet-50 加 MLP 投影头（$k=4096$），不微调，在 COCO、NUS-WIDE 等四个数据集上做检索。正文称达到相近 mAP 所需维数最多少 16 倍；编码过长时 mAP 反而下降。
- 与“先 SCL 再 PCA”比较（附录表 7、8）：4 维时本方法在 NUS-WIDE 上 mAP 为 0.6706，SCL+PCA 为 0.4845；COCO 上为 0.5934 对 0.4819。到 32 维时 SCL+PCA 反超（NUS-WIDE 0.7579 对 0.7446，COCO 0.6902 对 0.6832）。
- 线性探针（表 1、表 5）：训练 100 轮时 ImageNet top-1 为 68.4%，SimSiam 68.1%，SCL 67.0%，复现的 Barlow Twins 66.2%；训练 400 轮为 71.5%，SimSiam 70.8%。
- 迁移（表 4）：COCO 检测 AP 39.9，Barlow Twins 和 MoCo v2 都是 39.2，有监督预训练 38.2；实例分割 AP 34.9。
- 图（§6.4，表 6）：OGBN-Products（约 245 万节点）上，全部标签时线性探针准确率 78.33%，GCN 75.72%；1% 标签时 68.04% 对 67.61%。单个测试点推断 0.0013 s，GCN 为 0.3818 s。
- 正交性（附录 B.2，图 4）：一维 RBF 核上学到的前 5 个特征函数与真解吻合，互内积矩阵对角为 0.99–1.01，非对角绝对值不超过 0.04。
### 假设和局限

- 排序的理论保证来自 NeuralEF，前提是全局最优和足够容量；论文没有讨论特征值重根。我认为这一点对读者很关键：有对称性的数据上，特征值常成对出现（环上的正弦和余弦），这时停止梯度只能定出子空间，子空间内部仍有任意旋转。
- 线性探针和迁移实验用的是去掉停止梯度的版本，所以这些数字检验的是子空间质量，不是“有序”这一卖点。
- 对增强核，作者承认无法直接核验特征函数（密度未知），只把检索曲线当间接证据。去掉带 BN 的 MLP 投影头，训练失败或明显变差（附录 B.1）。
- 检索里只要有一个标签相同就算相关，粗粒度语义就能拿分；基线是随机抽维度，对无序表征不算公平，SCL+PCA 才是公平对照，而它在 32 维已反超。
- 表 1 的提升幅度很小（相对 SimSiam 0.3 个点），没有误差棒；表 6 中本方法用线性探针，基线用非线性分类器。
- 几何完全由核决定。作者自己在引言里说，谱方法的效果高度依赖相似性度量；本文没有学核，只换了求解器。
### 和「SMT / 涌现」课题的关系

讨论 01 第 3 节在环形数据上推出：平滑性目标加白化约束，全局最优就是沿位移轨道的一对正弦和余弦；第 6.1 节把这篇当作“B 组：不经过稀疏地标表，直接用网络表示特征函数”的代表。这篇回答了其中一半：谱坐标确实可以不经过字典，由一个网络在大规模数据上学出来，并能推广到新样本（定理 1 和式 12 让环图这类不定核也可用）。所以对“一定要有字典吗”，它给出的答案是：求谱这一步不需要字典，Chen et al. 2023（C02）里的稀疏地标可以换成网络。

但它没回答另一半，也就是讨论里反复提醒的：几何从哪里来。这里的几何全部写在核里。按读者在位移实验里的三个缺口来看：

- 不需要知道群：成立，只要给出邻接关系或增强方式。
- where 能否保留：取决于核。增强核把同一原图的所有视图当成相似样本，前几个特征函数在增强轨道上近似常数，于是编码 what、丢掉 where，这和 von Kügelgen et al. 2021（A03）的结论同向。若改成沿轨道的链或环邻接，低阶特征函数就是轨道上的坐标（where）。
- where 能否跨内容共享和组合：本文没有转移算子，也就无从组合；这正是 Miyato et al. 2022（A08）补的部分。我认为谱方法本身给出一个清楚的预测：若不同纹理的轨道在图上互不相连，排在最前的会是“属于哪条轨道”的指示函数（what），每条轨道各自的正弦和余弦在后面，而且各轨道的相位参考彼此独立，无法互换；只有图里存在把不同内容的同一位移连起来的边，才会出现共享的 where 坐标。
可以借来的测量有两个。一是“前缀截断曲线”：只用前 $m$ 维做读出，看性能随 $m$ 怎样上升。它能测出线性探针测不到的结构，因为线性探针对可逆线性变换不变，这正是本文第 3 节说的。二是特征值重根处的旋转自由度，它就是讨论第 3 节里的 $Q$，也就是读者说的规范自由度，可以直接拿来检验哪些坐标可辨识。放到 5×5 光场上：若以 25 个视角为节点、按网格相邻连边，前两个非平凡特征函数近似恢复 $(u,v)$，二者特征值相等，因此方向只能定到旋转；深度不会自动出现，除非把节点换成射线、按极线关系连边。

### 可以动手的小实验

实验一：核决定 what 还是 where。取 8 条随机一维纹理，每条做 32 个循环平移，共 256 张图。构造三种图：(K1) 每条纹理自成一个环；(K2) 在 K1 上再把不同纹理中位移序号相同的图连起来（这等于告诉模型“同一位移”，作为上界）；(K3) 同一纹理的所有平移两两相连（相当于增强核）。用式 12 的损失训练一个小 MLP，$k=24$，同时用 numpy 精确分解作真值。测前缀读出纹理身份和相位 $(\cos,\sin)(2\pi j/32)$ 的线性 $R^2$，以及跨纹理的相位互换误差。预期：K1 前 8 维是纹理指示，相位坐标在后且不能互换；K2 除常数函数外，共享的正弦和余弦排在最前，可以互换；K3 读不出位移。若网络结果偏离精确解，先怀疑容量和优化，而不是理论。

实验二：排序到底测了什么。在读者的 5×5 光场玩具里，以视角网格为图，各训练一个带停止梯度和不带停止梯度的版本。全维线性读出 $(u,v)$ 时两者应当一样好；只用前 2 至 3 维时，只有带停止梯度的版本能读出。再换几个随机种子，看前两维在 $(u,v)$ 平面里的方向是否随种子任意旋转。若方向固定，说明网格或数据破坏了对称；若任意旋转，就直接看到了规范自由度。

### 阅读指引

先读 §2 和 §3（目标函数、增强核、停止梯度的作用、与 Barlow Twins 的比较），再看 §4 的定理 1 和式 12，这是把方法搬到任意图上的关键。实验部分看 §6.1 的检索设置和附录表 7、8，比图 2 更能说明问题；§6.2 的表格可快速扫过。附录 A 是定理 1 的证明，思路就是“平移特征值”，一页读完；附录 B.2 的 RBF 实验是唯一直接检验正交性的地方，值得看图 4。§5 相关工作和 §6.3 的可视化可以跳过。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| eigenfunction | 特征函数 | 满足 $T\psi=\mu\psi$ 的函数，是矩阵特征向量在函数空间的推广 |
| eigenvalue | 特征值 | 与特征函数对应的标量 $\mu$，决定排序 |
| kernel integral operator | 核积分算子 | 用核 $\kappa$ 对函数做加权积分的线性算子 |
| eigenmap | 特征映射 | 把样本映为前 $k$ 个特征函数取值构成的向量 |
| Laplacian Eigenmap | 拉普拉斯特征映射 | Belkin 与 Niyogi 的非参数谱嵌入方法 |
| Neural Eigenmap | Neural Eigenmap | 本文方法名，保留英文 |
| NeuralEF | NeuralEF | 用网络逼近核主特征函数的前作算法 |
| augmentation kernel | 增强核 | 由两视图同源概率定义的核，见式 6 |
| augmentation graph | 增强图 | 以“能否由同一原图增强得到”为边的图 |
| symmetry breaking | 对称性破缺 | 单向惩罚使各维不可互换，从而有序 |
| stop-gradient | 停止梯度 | 求导时把某个量当作常数 |
| ordered / structured representation | 有序表征 / 结构化表征 | 维度按重要性排列、可截断的表征 |
| adaptive-length code | 自适应长度编码 | 按需截断前若干维使用的编码 |
| spectral contrastive loss (SCL) | 谱对比损失 | HaoChen 等的损失，只恢复特征子空间 |
| indefinite kernel | 不定核 | 特征值可正可负的核 |
| normalized adjacency matrix | 归一化邻接矩阵 | $D^{-1/2}AD^{-1/2}$ |
| projector | 投影头 | 编码器之后、计算损失之前的 MLP |
| linear probe | 线性探针 | 冻结表征后训练线性分类器来评估 |
| mean average precision (mAP) | 平均精度均值 | 检索评价指标 |
| out-of-sample generalization | 样本外推广 | 对训练时未见的新样本直接计算表征 |
| degenerate eigenvalue | 重特征值 | 多个特征函数共享同一特征值，子空间内可任意旋转（本文未讨论） |
| gauge freedom | 规范自由度 | 不改变可观测量的坐标选择自由 |

## 逐节解读

本讲解依据 arXiv:2210.12637v3 的 HTML 版（2023-12-08）。节号、表号、式号都按这一版；IEEE TPAMI 期刊版没有核对。HTML 版缺图 2 和图 6–8 的曲线，相关数字只引用正文文字。

### §摘要与 §1 引言：为什么重新捡起谱方法

作者先回顾传统谱方法（多维尺度、拉普拉斯特征映射、局部线性嵌入），再给出它们今天少有人用的两个原因：一是要分解全体样本的相似矩阵，规模上不去；二是效果高度依赖相似性度量，而高维数据上很难选好度量。本文只正面解决第一个：用 NeuralEF 让网络参数化特征函数。第二个原因被“借用增强核”绕过去了，并没有解决。

三条贡献：把 NeuralEF 用在增强核上，得到一个类似自监督学习的目标，并额外带有对称性破缺，使特征按重要性排序；在不看排序的线性探针和迁移基准上也有竞争力；证明 NeuralEF 在不定核上也能用，从而推广到图。

### §2 神经特征函数

式 (1)、(2) 定义核积分算子及其特征函数，核可以看作无穷维对称矩阵。谱聚类和拉普拉斯特征映射里的核通常由图邻接矩阵变来；把前 $k$ 个特征函数的取值拼成向量，就是样本的特征映射（eigenmap）。各维在函数空间里正交，冗余最小。

NeuralEF 是 EigenGame 在函数空间的推广。式 (3) 给每个输出一个优化问题：最大化自身的 $R_{jj}$，同时惩罚它与排在前面各维的 $R_{ij}^2$，权重为 $\alpha$。$R$ 由式 (4) 定义，是核加权的二阶矩。原始 NeuralEF 用 $k$ 个网络，本文改用一个 $k$ 维输出的共享网络，写成矩阵形式的式 (5)。

容易误解的地方：这里的归一化不是靠损失项，而是靠网络末端的 $L^2$-BN 层把每个输出的二阶矩固定为 1。没有这个约束，最大化 $R_{jj}$ 会让输出无限放大。

### §3 从神经特征函数到自监督学习

式 (6) 是 Johnson et al. 2022 的增强核：两视图同源的联合概率除以边缘概率之积。代入式 (4) 后得到式 (7)，$R$ 只需用批次里的正样本对估计，核本身不必显式计算；附录 A.2 给出这一步的推导。

式 (8) 是实际使用的替代损失。帽子记号表示停止梯度，相当于在第 $j$ 个问题里把前面各维固定。按 NeuralEF 的结果，这会让第一维对齐最大特征值的特征函数，依此类推，类似 PCA。

接着作者讨论线性探针：线性分类器能把任意可逆线性混合抵消掉，所以探针看不到排序。于是在探针任务上去掉停止梯度，得到式 (9)，最优解变为前 $k$ 个特征函数的任意张成，作者认为这样还更容易优化。之后式 (10) 把 Barlow Twins 写成同一套记号：它把对角元推向 1、惩罚全部非对角元；本文直接最大化对角元、只惩罚下三角。作者据此称 Barlow Twins 是式 (9) 的近似。我认为这个说法偏强：两者的最优解并不相同，作者自己也承认梯度和最优解会有差别。

最后与相关工作对比：SCL 只恢复子空间、无序；Johnson et al. 2023 的会议版也用 NeuralEF 算这个核，但只做了合成实验。

### §4 图上的表征学习

节点表征直接用归一化邻接矩阵 $\bar A$ 的主特征向量，这正是谱聚类的松弛解。问题是 $\bar A$ 可能不定。脚注里作者解释为什么不用半正定的拉普拉斯矩阵：那样需要最小的特征值，而 NeuralEF 找的是最大的。

定理 1：只要不定核至少有 $k-1$ 个正特征值，式 (3) 的解仍是前 $k$ 个主特征函数，并按特征值排序。作者援引文献说，图中有至少 $k-1$ 个不相交子图时这一条件满足，并称真实数据集通常满足。式 (12) 是批次版本的损失：对一批节点取子图的归一化邻接 $\bar A_B$，计算 $\psi\bar A_B\psi^\top$。

与其他图方法比较：相对拉普拉斯特征映射和 node2vec，它能对新节点做样本外推断，也避免了 $O(n^3)$ 的分解；相对 GCN，测试时不用聚合邻居，只需一次前向。

### §5 相关工作

两段：一段是自监督学习的方法谱系，作者强调本方法不需要大批次、非对称结构或动量编码器来防止塌缩；一段是自监督学习的理论，重点是 HaoChen et al. 2021、Johnson et al. 2022 和 Balestriero & LeCun 2022 把对比与非对比方法联系到谱嵌入。可以跳过。

### §6.1 自适应长度编码与图像检索

设置：ResNet-50 加两层 MLP 投影头，隐层和输出都是 4096 维，所以 $k=4096$；ImageNet 上训练 100 轮，增强与优化沿用 SimCLR；$\alpha=0.005$，$k$ 变化时按比例缩放。评估在 COCO、NUS-WIDE、PASCAL VOC 2012 和 MIRFLICKR-25000 上直接检索，不微调，用余弦相似度，指标是 mAP 和前 $M$ 个返回结果的精度。只要有一个类别标签相同就算相关。

对照有两个：去掉停止梯度的同一方法，以及 SCL。本方法取前若干维，两个无序对照随机抽维，跑 10 次取平均。图 2 画的是 mAP 随维数变化的曲线（HTML 版缺图），正文结论是最多少用 16 倍维数。作者也注意到维数太高时 mAP 下降，推测是小特征值对应的特征函数恢复不准，尾部分量带进了无用信息。

图 1 是 COCO 上的检索示例：五行分别只用前 4、8、16、32、64 维，每行最左是查询图，右边是最近的 10 张。作者称 8 维以上结果已经令人满意。读图时要记住，检索用的是投影头的输出，而不是编码器的输出。

### §6.2 无监督视觉表征

表 1：100 轮训练，本方法批大小 2048，线性探针 top-1 为 68.4%，高于所有列出的基线，但比 SimSiam 只高 0.3 个点。基线数字大多抄自文献，只有 Barlow Twins 是作者复现的。这里用的是式 (9)，即无序版本。

表 2 和表 3 在相同协议下比较 SCL、Barlow Twins 和本方法。批大小从 256 增加到 2048 时，三者大体都在提升；批大小 256 时 SCL 最好（63.0%，本方法 60.5%），1024 以上本方法领先。投影维数增加到 8192 时，本方法到 68.4%，Barlow Twins 66.2%，SCL 不收敛。正文有一处笔误，把“表 2 和表 3”写成了“表 3 和表 3”。

表 5：训练更久时，本方法相对 SimSiam 的领先保持在 0.3–0.7 个点（400 轮时 71.5% 对 70.8%）。表 4：200 轮预训练后，接 Mask R-CNN 在 COCO 上微调，检测和分割六项指标全部最高，例如检测 AP 39.9，次好为 39.2。

### §6.3 特征函数的可视化

图 3 列出 ImageNet 验证集中最能激活前 8 个特征函数的各 10 张图。同一行语义相近，不同行差别明显，作者据此暗示各特征函数近似正交。这只是定性观察，不是正交性的检验。

### §6.4 图上的节点表征

数据是 OGBN-Products（2,449,029 个节点，61,859,140 条边）。编码器是 11 层、宽 2048 的残差 MLP，投影头同上；LARS 优化，批大小 16384，训练 20 轮，$\alpha=0.3$ 按验证集选定。评估是线性探针，分别用 100%、10%、1% 的训练标签。

表 6：三种标签比例下本方法都最好，全部标签时 78.33%，GCN 75.72%，Node2vec 加 MLP 72.50%，拉普拉斯特征映射加 MLP 64.21%。作者解释拉普拉斯特征映射输给本方法，是因为后者的输出经过以节点特征为输入的编码器，相当于按特征“调和”过的谱嵌入。注意比较不对称：本方法用线性分类器，基线用非线性分类器。训练开销明显高于基线，但测试时单点推断只要 0.0013 s，GCN 要 0.3818 s。

### §7 结论

结论重申“前面的维度更重要”是区别于其他自监督方法的关键，并把为视频、图文对、点云设计合适的核列为未来工作。这也等于承认：核的设计仍是开放问题。

### 附录 A 证明

引理 1：把不定核减去最小特征值 $\mu_s$ 乘以一个对角“δ 核”，得到半正定核，特征函数不变，特征值整体平移 $-\mu_s$。定理 1 的证明利用归一化约束 $c_j=1$，使 $R_{jj}$ 和原核的 $\dot R_{jj}$ 只差常数；非对角项相差 $(\mu_i-\mu_s)$ 倍的内积，只要前 $k-1$ 个特征值为正，“$R_{ij}=0$”就等价于“$\dot R_{ij}=0$”。思路简单，但整个证明依赖精确优化，没有讨论有限样本和网络容量。A.2 是式 (7) 的一行推导。

### 附录 B 补充结果

B.1：去掉 MLP 投影头、换成线性投影头或去掉隐层的 BN，训练都会失败或明显变差。B.2：一维 RBF 核上用 3 层、宽 256 的 MLP，在 1024 个随机点上训练、2048 个均匀点上测试；图 4(a) 是学到的特征函数和真解（虚线）的对比，图 4(b) 是前 5 个特征函数的互内积矩阵，对角接近 1，非对角接近 0。作者坦言增强核无法这样直接核验，只能把检索曲线当间接证据。B.3：表 7、8 是与“SCL 后接 PCA”的比较，短编码时本方法明显领先，32 维时 SCL+PCA 反超；作者另指出 PCA 后处理需要额外存储主成分。B.4：从噪声出发优化输入以最大化各特征函数（图 5），图案难以解读。B.5：图 6–8 是精度曲线和小 $k$（输出 128 维）下的检索曲线，图 9 是更多 COCO 检索示例。

<details><summary>讨论 01 里的原摘要</summary>

> 📖 **只保留前几维特征，检索还能准吗？**
> Can the first few features alone keep image retrieval accurate?
>

**问题与直觉 · Question**　原文 PDF · Paper 1–2

作者训练神经网络去逼近某个相似性核的主特征函数，使特征按重要性排序。设想同一张照片的两个随机裁剪，它们源自同一原图的概率就定义了二者的相似度。若编码像主成分那样有序，检索系统只需保留前几维。作者报告，在检索表现相近时，所需编码长度最多比主流自监督方法短16倍。

The authors train a network to approximate the leading eigenfunctions of a similarity kernel, giving features ranked by importance. Picture two random crops of one photo. The probability that such a pair arises from the same clean image defines their similarity. If the code is ordered like principal components, a retrieval system could keep only the first entries. The authors report needing codes up to 16 times shorter than leading self-supervised methods for similar retrieval performance.

**方法 · Method**　原文 PDF · Paper 3–4

每批图像对给出k×k矩阵R的估计，即ψ(x)ψ(x⁺)ᵀ的平均，ψ是网络的k个输出，x⁺是同一图像的另一种增强。第j个输出要增大自身对角项R_jj，同时仅因与排在前面的输出相关而受权重α惩罚。停止梯度把前面的输出固定为常数。这种单向规则打破对称性，按此前NeuralEF的理论，各输出会按特征值顺序对齐特征函数。

Each batch of view pairs gives an estimate of a k×k matrix R, the average of ψ(x)ψ(x⁺)ᵀ, where ψ is the network's k outputs and x⁺ is another augmentation of the same image. Output j raises its own diagonal entry R_jj and is penalized, with weight α, only for correlating with earlier outputs. A stop-gradient holds those earlier outputs constant. This one-sided rule breaks symmetry, and prior NeuralEF theory says the outputs then align with eigenfunctions in eigenvalue order.

**关键证据 · Evidence**　原文 PDF · Paper 6, 18

附录表8中，在ImageNet上训练的ResNet-50不经微调，以余弦相似度检索COCO图像。仅用4维编码时，本方法的mAP为0.5934，SCL为0.4995，SCL加PCA为0.4819。到32维时SCL加PCA为0.6902，略高于本方法的0.6832。这说明前几维在短编码下已含检索相关信息，但不能直接证明它们是精确的特征函数。

In appendix Table 8, a ResNet-50 trained on ImageNet retrieves COCO images by cosine similarity without fine-tuning. With only 4 code dimensions, Neural Eigenmap reaches a mAP, a unitless score, of 0.5934, versus 0.4995 for SCL and 0.4819 for SCL followed by PCA. At 32 dimensions SCL+PCA reaches 0.6902, slightly above Neural Eigenmap's 0.6832. This shows the leading outputs carry retrieval-relevant information at short lengths. It does not directly prove they are exact eigenfunctions.

**再看一步 · A second result**　原文 PDF · Paper 4, 7

作者指出线性探针看不到排序，因为线性分类器可以重新加权，去适配同一组特征函数的任意线性组合。因此该测试去掉了停止梯度。训练100轮、批大小2048时，本方法的ImageNet线性探针top-1准确率为68.4%，作者复现的Barlow Twins为66.2%。可见编码的哪种性质被测到，取决于所选的读出方式。

The authors note that a linear probe cannot see ordering, since a linear classifier can be reweighted to fit any linear mix of the same eigenfunctions. They therefore drop the stop-gradient for this test. After 100 epochs with batch size 2048, Neural Eigenmap reaches 68.4% ImageNet top-1 linear probe accuracy, versus 66.2% for their reproduced Barlow Twins. Which property of a code gets measured thus depends on the readout chosen.

**结论边界 · Limits**　原文 PDF · Paper 7, 17

排序只得到间接检验。正交性与准确性仅在简单的RBF核上验证，对增强核作者把检索曲线当作间接证据。编码过长时检索mAP反而下降，作者推测是小特征值分量恢复不佳。若去掉带BN的MLP投影头，训练会失败或变差。另外，只要有一个类别标签相同就算相关，因此仅捕捉粗略场景类别的短编码也可能得分不低。

Ordering is checked only indirectly. Orthogonality and accuracy were verified on a toy RBF kernel, while for the augmentation kernel the authors treat retrieval curves as indirect evidence. Retrieval mAP also falls when codes grow long, which they tentatively attribute to poorly recovered small-eigenvalue components. Training failed or degraded without a BN-equipped MLP projector. Relevance also counts a hit when any single label matches, so short codes capturing only coarse scene categories could still score well.

**实验设想 · Proposed test**

我们只改变增强方案，沿用论文中ImageNet上的ResNet-50设置（k=4096，α=0.005），分别开启或关闭颜色抖动，使色调在两视图间共享或被打乱。对照是在两种条件下训练的去停止梯度版本。对每个前缀长度，测量色调的线性可解码性，以及将该前缀置零后按色调匹配检索的mAP下降。若色调仅在共享时进入靠前维度，说明排序追踪共享潜变量，否则可能反映架构偏好。

We would vary only the augmentation recipe, training the paper's ImageNet ResNet-50 setup (k=4096, α=0.005) with color jitter on or off, so hue is shared or scrambled across views. The stop-gradient-free variant, trained under both conditions, is the control. Per prefix length, we measure linear hue decodability and the drop in hue-matched retrieval mAP when that prefix is zeroed. If hue enters early indices only when shared, ordering tracks shared latent variables. Otherwise it may reflect architectural bias.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

</details>
