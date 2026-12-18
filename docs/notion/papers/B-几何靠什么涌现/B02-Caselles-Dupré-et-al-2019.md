# B02｜Caselles-Dupré et al. 2019｜Symmetry-Based Disentangled Representation Learning requires Interaction with Environments｜基于对称性的解耦表征学习需要与环境交互

> Notion 原页：https://www.notion.so/43851f3253a981ff8274d4df620dbd4b

> 🧭 **作者与谱系**：Hugo Caselles-Dupré（ENSTA Paris / INRIA）、Michael Garcia Ortiz（SoftBank Robotics Europe）、David Filliat（ENSTA Paris 机器人教授）。属「法国 ENSTA 具身感知与群对称解耦组」。
> **学术脉络**：回应 Higgins et al. (2018) 的对称性解耦表征（SBDRL）定义，证明只看静态无序图像无法确定对称群作用，必须与环境交互获取动作转移数据；与同通讯作者的 Laflaquière & Garcia Ortiz（G02）互为姐妹篇。
>
> **引用数量**：60 次（OpenAlex，2026-12）
>

**原文**：Caselles-Dupré, Garcia Ortiz, Filliat, *Symmetry-Based Disentangled Representation Learning requires Interaction with Environments*, NeurIPS 2019。[论文集页面](https://papers.nips.cc/paper_files/paper/2019/hash/36e729ec173b94133d8fa552e4029f8b-Abstract.html)

**形式**：中文解读 + 全文中英对照，PDF 共 13 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `B02-caselles-dupre-2019-symmetry-interaction.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 只看静态图像能学到世界的对称性吗？</b></summary>

*Can still images alone reveal how a world's symmetries act?*

**问题与直觉 · Question**

这份 PDF 本身是一份中文解读。按它的转述，论文主张学习基于对称性的解耦表征必须依赖带动作的转移数据。直观例子是颜色循环。红到绿到蓝的世界，与红到蓝到绿的世界，会产生完全相同的静态图像集合。只看无序快照，无法分辨某个变换把哪个状态送到哪里。解读者认为，这属于最坏情况下的不可辨识性结论。

This PDF is itself a Chinese reading guide. As it reports, the paper argues that learning symmetry-based disentangled representations requires transitions with actions. Picture a world whose colour cycles red, green, blue versus one cycling red, blue, green. Both yield the same unordered set of still images, so snapshots cannot reveal where each transformation sends a state. The guide's author reads this as a worst-case identifiability result.

**方法 · Method**

一切建立在等变性上。世界状态 w 经生成过程 b 变成图像，再经编码器 h 变成隐变量。复合映射 f = h∘b 须满足 f(g·w) = g·f(w)，也就是说，在世界里做一次平移，等于在表征里做对应的变换。在周期边界的平面上，x 和 y 各自成为一个相位，每走一步就旋转其中一个相位。Forward-VAE 为每个动作配一个分块的 4×4 矩阵 Â(a)，把一步前向误差 ‖Â(at)zt − zt+1‖² 加到重建项和退火 KL 项上。

Everything rests on equivariance. An image is rendered from world state w by b and encoded by h, and f = h∘b must satisfy f(g·w) = g·f(w), so shifting the world matches a transformation of the code. On the periodic plane, x and y become phases and each step rotates one phase. Forward-VAE gives each action a block-structured 4×4 matrix Â(a) and adds the forward error ‖Â(at)zt − zt+1‖² to reconstruction and annealed KL terms.

**关键证据 · Evidence**

Forward-VAE 学到的四个动作矩阵接近理想旋转阵。每步旋转角约 π/3 弧度，与理想矩阵的均方差在 10⁻⁴ 量级。作为对照，普通的 4 维 CCI-VAE 只用上了 2 维。这一结果有前提，分块结构由人指定，论文也没有给出网格大小 N。它表明动作监督能让编码出现相位式的线性作用，但不能说明解耦会自发出现。

As relayed in the guide, Forward-VAE learned four action matrices close to ideal rotations, with a step angle of about π/3 radians and a mean squared deviation from the ideal matrices on the order of 10⁻⁴. A plain 4-dimensional CCI-VAE used only 2 dimensions. The block structure was imposed by hand and the grid size N was not reported. This shows action supervision can yield a phase-like linear action, without showing disentanglement emerges on its own.

**再看一步 · A second result**

附录 D 的图 4 给出更严格的检验。理想旋转矩阵连续复合后，行列式始终为 1。学到的矩阵从约 0.85 起步（解读者目测），复合几十次后衰减到接近 0。一个循环群转 N 步应回到单位阵，可这里一步误差很小，长程复合却偏离了群结构。可见局部拟合良好并不等于学到了闭合的群，复合后的回位误差可以作为补充指标。

Appendix D's Figure 4 offers a stricter test. Composed ideal rotations keep a determinant of exactly 1, while the learned matrices start near 0.85, read by eye by the guide's author, and decay toward 0 after dozens of compositions. Small one-step error therefore coexists with long-range drift, although a cyclic group should return to the identity after N steps. Good local fit thus falls short of a closed group, and return-after-composition error is a useful extra metric.

**结论边界 · Limits**

定理 1 默认对观测毫无先验。真实图像里相邻位置的画面大量重叠，平滑性先验或许就能排除多数顺序被打乱的替代世界。去掉分块约束后，表征仍是线性的，但 x 与 y 混在了一起，说明解耦依赖人为设定。下游随机森林逆模型的优势很小，而且 Forward-VAE 训练了 35 轮，其余模型只有 11 轮。此外，表征能被分类器读出，也不说明它真的被使用。

Theorem 1 assumes no prior over observations. In real images neighbouring positions overlap heavily, so a smoothness prior might rule out most order-shuffled alternative worlds. Without the block constraint the code stays linear but mixes x and y, so disentanglement depends on a hand-set structure. Downstream random-forest inverse-model gains are small, Forward-VAE trained 35 epochs versus 11 for the others, and readability by a classifier does not show the representation is used.

**实验设想 · Proposed test**

我们提议操纵一个变量，即是否对所有图像施加同一个固定的像素置换。这样做保留了图像集合，却抹掉了相邻位置之间的相似性。两组使用相同的全连接编码器、15k 个转移和相同轮数，比较只用静态帧的 2 维 CCI-VAE 与 Forward-VAE。指标是隐空间最近邻与真实网格邻居的一致率。若静态模型只在置换后失败，说明平滑性先验能部分替代交互。若未置换时也失败，则更支持交互是必要的。

We propose manipulating whether a fixed pixel permutation is applied to every image, keeping the image set but erasing visual similarity between neighbouring positions. Both arms use the same fully connected encoder, 15k transitions and equal epochs, comparing a stills-only 2-dimensional CCI-VAE with Forward-VAE. The metric is the agreement between latent nearest neighbours and true grid neighbours. If the stills model fails only after permutation, a smoothness prior partly substitutes for interaction. If it also fails without permutation, interaction looks necessary.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://papers.nips.cc/paper_files/paper/2019/hash/36e729ec173b94133d8fa552e4029f8b-Abstract.html)

</details>

## 解读

### 一句话结论

Higgins 等人 2018 年把「解耦」定义成表征要和世界的对称群等变。这篇论文指出：只看一堆无序静态图像，无法确定群在世界上怎么作用，所以要学到这种表征，就必须用带动作的转移 $(o_t,a_t,o_{t+1})$。作者在一个 2D 环面小世界里给出两个证明和两个可行的学习方案（Forward-VAE 学到了 4 维的「相位旋转」表征）。理论部分基本是一个可辨识性的观察，下游实验规模很小、优势也不大，证据强度属于「概念验证」。

### 这篇在回答什么问题

SBDRL 的定义有三条：存在群在表征空间 $Z$ 上的作用；从世界到表征的映射 $f$ 是等变的；$Z$ 能拆成若干子空间，每个子群只动自己那一块。当时的主流方法（β-VAE 一类）只吃静态图像。作者问了三件事：

1. 静态数据在原理上够不够学出 SB 表征？
2. 在最简单的环面世界里，线性的 SB 解耦表征至少要几维？
3. 实际上该怎么学？学到的表征对下游任务有没有用？
### 核心想法和方法

**等变性是核心约束。** 记世界状态 $w\in W$，观测 $o=b(w)$，编码 $z=h(o)$，复合映射 $f=h\circ b$。SB 表征要求

$$
f(g\cdot_W w) = g\cdot_Z f(w), \quad \forall g\in G,\ w\in W
$$

$g\cdot_W$ 是对称变换在世界上的效果（比如平移一格），$g\cdot_Z$ 是同一变换在表征上的效果。静态数据只给出 $f$ 的定义域里有哪些点，却没有告诉你 $g$ 把哪个点送到哪个点。定理 1 的论证就是：把某一轴上状态的顺序打乱，得到的世界状态集合和对称群都不变、静态图像集合也完全相同，但群作用不同，原来的 $(f,\cdot_Z)$ 对新世界就不再等变。作者给出这种「冒名世界」数目的下界 $n\,[(\min_k |W_k|)!]-1$（$n$ 是子群个数，$|W_k|$ 是第 $k$ 维状态的取值个数）。

**环面上的线性表示要 4 维。** 环境是 Flatland 里的一个圆形小球，在周期边界的平面上上下左右移动，世界状态就是 $(x,y)$。定理 2（附录 A.3）声称：在 $G=G_x\times G_y$ 的分解下，不存在非平凡的 2 维 LSB 解耦表征。直观原因是循环群 $\mathbb{Z}_N$ 在一条实数轴上没有「转一圈回到原点」的忠实线性作用。作者用 Higgins 等人的复数构造给出 4 维解：

$$
f(x,y)=\big(e^{2\pi i x/N},\,e^{2\pi i y/N}\big),\qquad \rho(g_x)(z_x,z_y)=\big(e^{2\pi i n_x/N}z_x,\ z_y\big)
$$

每个平移在对应的复平面里是一次旋转。写成实数就是 4×4 分块对角矩阵，每块是 2×2 旋转。

**Forward-VAE。** 每个动作配一个可训练矩阵 $\hat A(a)$。按设计，左右移动只能改第一个 2×2 块，上下移动只能改第二块，其余位置固定为单位阵。损失为

$$
\mathcal{L}=\mathcal{L}_{\text{recon}}+\gamma_t\,\mathcal{L}_{KL}+\lVert \hat A(a_t)\,z_t - z_{t+1}\rVert^2
$$

其中 $z_t,z_{t+1}$ 是编码器对相邻两帧给出的均值，$\gamma_t$ 是退火的 KL 权重。另一条路线是「分步法」：先用 CCI-VAE 学 2 维表征，再用一个 MLP 学每个动作在 $Z$ 上的作用。

### 关键结果

- 分步法：CCI-VAE 的 2 维隐变量在相差一个缩放的意义下对应 $(x,y)$；之后用 MLP 学到的动作作用能再现循环移动（§6.1，图 2 左）。
- 用 4 维的普通 CCI-VAE 学不出复数表征，实测只用了 2 维，另 2 维闲置（§6.2）。
- Forward-VAE 学到的 4 个动作矩阵接近理想旋转阵，每步旋转角约 $\pi/3$，与理想矩阵的均方差在 $10^{-4}$ 量级（§6.2，附录 D）。注意论文在式 (1) 后的矩阵里把旋转角直接写成 $n_x$，和复数构造里的 $2\pi n_x/N$ 记号不一致。按等变性，每步转角应为 $2\pi k/N$；如果学到的是 $k=1$ 的最小转角，$\pi/3$ 对应 $N\approx 6$。这只是我的推断，论文没有给 $N$，而且转角本身也只是近似值。
- 去掉分块约束、让动作矩阵整体可训练后，表征仍是线性 SB 的，但 $x$、$y$ 不再分在两块里，也就是不再解耦（§6.3，只有文字描述，没有给数字）。
- 下游逆模型任务（随机森林，10 折交叉验证，图 3）：数据充足、容量充足时四种表征都接近 100%。1k 样本、深度中等时，2 维 CCI-VAE 最好；10k 样本、深度很浅时，Forward-VAE 略好。作者自己承认优势不大（§7.3）。
- 学到的矩阵只是近似旋转，行列式不严格等于 1（图 4 目测单个矩阵约 0.85）。连续复合几十次后，行列式衰减到接近 0（附录 D，图 4）。
### 假设和局限

- 定理 1 依赖一个隐含前提：对观测没有任何先验。真实图像里相邻位置的画面大幅重叠，加上平滑性先验，就足以排除大多数「打乱顺序」的冒名世界。所以这条定理说的是「纯无序集合不可辨识」，没有说「静态图像统计在实践中一定不够」。下界公式里用 $n$ 乘阶乘也不太自然，我认为按各子群独立打乱应该是乘积关系。
- 我认为定理 2 的证明有漏洞。由 $a^{2N}=1$ 只能推出 $a=\pm1$，作者只讨论了 $a=1$。取 $a=-1$、$N$ 为偶数时，存在非常数的 $f_1$（相邻格子取值交替）满足等变，所以严格来说「非平凡」应改成「忠实（单射）」，结论才成立。另外，证明默认每个子空间是 1 维，而且作用是仿射的。直观结论（环面需要 2 个 2 维旋转块）没有问题，它是 $\mathbb{Z}_N$ 实表示论的标准事实。
- 解耦是硬编码进去的：动作到矩阵块的对应关系和分块结构都由人指定。动作本身又被假设恰好是对称变换。作者承认这是从理论构造来的归纳偏置（§6.3）。
- 实验只有一个圆点、一种外观、一个网格，没有报告网格大小 $N$ 的具体取值，也没有多次随机种子。各模型训练轮数不同（Forward-VAE 35 轮，其余 11 轮，附录 B），下游比较里有这个混杂因素。
### 和「SMT / 涌现」课题的关系

- **位移实验（what / where）。** Forward-VAE 学到的正是「位置 = 相位，平移 = 相位旋转」。这和 SMT、Cadieu–Olshausen 的振幅/相位分解是同一个结构，只是这里由动作监督得到。但本文只有一种外观，没法回答「同一个 $\hat A(a)$ 换一块纹理还能不能用」。你推的互换成功率下界可以在这个设定上直接补实验：固定学好的动作矩阵，换一个外观的小球或纹理，测前向误差。
- **打乱像素 / 视角。** 定理 1 是你第 3 个问题的一个形式化反例：如果只有无序快照、又没有平滑性先验，相邻关系不可辨识。你的玩具光场正好可以拿来对照两种恢复方式：只靠快照统计（依赖局部相关性这个先验），和用「视角平移」转移（依赖动作）。它们各自能恢复出多少结构？
- **规范自由度。** 在 4 维解里，每个 2×2 块的初始相位、旋转方向、块内基的选择都不可辨识。可辨识的是群作用的结构：旋转角、阶数、哪块对应哪个子群。这和「Splats are measurements」的商空间思路一致：真正的表征是去掉相位和基之后的轨道结构。
- **measure。** 本文给了两个可以借用的「等变 / 可行动」指标。一是一步前向误差 $\lVert \hat A z_t - z_{t+1}\rVert$。二是复合 $N$ 次后能否回到单位阵（图 4 的行列式漂移）。后者比一步误差严格得多，能直接检验群结构是否「真的涌现」，而不只是局部拟合。图 3 用最大深度来扫探针容量，这个做法也可以移到 Othello-GPT 的探针讨论里：线性可读和高容量可读之间的差距本身就是一个量。
### 可以动手的小实验

1. **验证定理 2 和它的漏洞（半天）。** 输入：环 $\mathbb{Z}_N$，$N=8$ 和 $N=7$。用梯度下降拟合 $f:\mathbb{Z}_N\to\mathbb{R}^d$ 和一个线性矩阵 $R$，使 $f(x+1)=Rf(x)$；再加一项防止 $f$ 塌缩的单射约束（例如最小两两距离）。分别测 $d=1$ 和 $d=2$ 时的等变误差，以及 $R^N$ 与单位阵的距离。预期：$d=1$ 时只有 $N$ 为偶数才能得到非常数的 $f$，而且最多只有 2 个不同取值（$R=-1$）；$d=2$ 时可以学到忠实的旋转。如果 $d=1$ 也学出了单射解，说明实现里漏了线性约束。
2. **动作矩阵跨纹理迁移（一两天）。** 输入：16×16 周期网格，两种外观（圆点、带纹理的方块）。在外观 A 上训练「编码器 + 分块旋转动作矩阵」，冻结 $\hat A$，只为外观 B 重训编码器（或不重训）。要测：B 上的一步前向误差；连续复合 $N$ 次后的回位误差；随机森林逆模型的准确率。预期：重训编码器后 $\hat A$ 能直接复用，因为平移群与外观无关。不重训时误差会大幅上升。如果重训后仍然失败，说明学到的相位编码掺进了外观信息，what 和 where 没有分开。这正好可以拿来检验你的互换下界。
### 阅读指引

先读 §3（定理 1 和「动作当对称」的类比）、§6.2（Forward-VAE 和式 (2)）、图 2 右和图 3。§2 是 Higgins 等人定义的复述，熟悉的话可以略读。§7 的下游实验结论很弱，看图 3 就够了。附录 A.3 的证明建议带着上面指出的 $a=-1$ 问题去读。附录 D 的图 4（复合后行列式衰减）很短，但对「怎么度量群结构」最有用。附录 B 只有超参数，可以跳过。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| SBDRL | 基于对称性的解耦表征学习 | Higgins 等人 2018 的定义 |
| SB-disentangled | 对称性解耦（SB 解耦） | 满足三条定义 |
| LSB-disentangled | 线性对称性解耦 | 群作用在 $Z$ 上是线性的 |
| group action | 群作用 | $\cdot_W$、$\cdot_Z$ |
| group representation | 群表示 | $\rho:G\to GL(Z)$ |
| equivariant map | 等变映射 | $f(g\cdot w)=g\cdot f(w)$ |
| direct product | 直积 | $G_x\times G_y$ |
| transition | 转移 | $(o_t,a_t,o_{t+1})$ |
| still observation | 静态观测 | 无序单帧 |
| trivial representation | 平凡表征 | $f$ 为常数 |
| cyclic world | 循环（环面）世界 | 周期边界 |
| decoupled approach | 分步法 | 先表征后作用 |
| end-to-end approach | 端到端方法 | 联合学习 |
| action matrix | 动作矩阵 | $\hat A(a)$ |
| forward loss | 前向损失 | 一步预测误差 |
| latent traversal | 隐变量遍历 | 扫描单维看解码 |
| inverse model | 逆模型 | 由前后状态预测动作 |
| classifier capacity | 分类器容量 | 用最大深度控制 |
| inductive bias | 归纳偏置 | 分块结构是人为指定的 |
| determinant | 行列式 | 检验复合稳定性 |

## 逐节解读

### §1 引言：为什么要「交互」

作者先交代背景。解耦表征被认为能提高智能体学策略的数据效率，但「解耦」一直没有公认的形式定义。Higgins 等人借用物理里的对称性，提出 SBDRL：一个变换只改世界的部分性质、其余不变，这种结构就是数据里可利用的规律。他们还区分了线性和非线性两种 SB 解耦，并猜测线性的对下游任务更好用。

本文的主张是：要学 SB 表征，必须使用转移数据，也就是让智能体与环境交互。贡献有三条：证明交互是必要的；给出分步和端到端两种学习方案；在逆模型任务上做初步的下游评估。图 1 左边是环境（周期边界平面上的一个圆点），右边是 Forward-VAE 的结构：编码器把 $o_t$、$o_{t+1}$ 编码成 $z_t$、$z_{t+1}$，用动作矩阵把 $z_t$ 推到下一步，再和 $z_{t+1}$ 比较。

### §2 SBDRL 定义回顾

记号：世界状态集合 $W$，生成过程 $b:W\to O$，推断过程 $h:O\to Z$，复合 $f=h\circ b$。对称群 $G$ 通过 $\cdot_W$ 作用在世界上。要找的是：

1. $Z$ 上的一个群作用 $\cdot_Z$；
2. $f$ 在两个作用之间等变；
3. $Z$ 可以拆成 $Z_1\times\dots\times Z_n$，第 $i$ 块只被 $G_i$ 改动。
如果 $\cdot_Z$ 是线性的，就叫 LSB 解耦。容易误解的地方是：解耦是相对于某个指定的群分解而言的，不存在脱离分解的「解耦」。

### §3 为什么必须交互（定理 1）

作者先把定义拆成两半。前两条定义「SB 表征」，第三条才是「解耦」。学 SB 表征需要知道群如何作用在 $Z$ 上，而这只能从「施加变换、观察结果」的样本里学。作者把对称变换类比成动作：$o_t$ 对应变换前，$a_t$ 对应群元，$o_{t+1}$ 对应变换后，环境动力学充当 $\cdot_W$。他们也提醒，并非所有动作都是对称变换，例如不可逆的「吃掉道具」就不是。

定理 1 的内容：假设 $(f,\cdot_Z)$ 是用无序观测训练出的 SB 表征。那么至少存在 $n\,[(\min_k |W_k|)!]-1$ 个其他世界，它们的状态集合和群相同、作用不同，$(f,\cdot_Z)$ 对它们都不等变，而它们能生成完全相同的静态训练集。正文举的例子是色相轴：颜色循环顺序可以是红→绿→蓝，也可以是红→蓝→绿，单看颜色集合无法区分。

读这一节要注意两点。第一，论证只用到「集合相同」，完全没有用到观测之间的相似性，所以它是一个最坏情况下的不可辨识性结论。第二，节末作者把「如何发现对称群」这个难题交给高层动作：平移、旋转、换颜色、无操作。这是一个假设，不是结论。

### §4 环境

环境是 Higgins 等人那个环境的简化版：Flatland 里一个圆点，可以上下左右移动，越界从对边出现，世界状态是 $(x,y)$。选它是因为这里的 SB 表征可以精确写出。代码在 Colab 和 GitHub 公开，架构细节放在附录 B。

### §5 理论分析（定理 2）

2 维的非线性 SB 表征是存在的：直接编码 $(x,y)$，再把平移写成模 $N$ 的加法。但作者证明 2 维的 LSB 解耦表征只能是平凡的（$f$ 为常数），理由是两个维度是循环的，不是线性的。附录 A.2 先说明常数映射配上恒等作用总是满足 LSB 定义（所以要排除平凡解）。A.3 用反证：把每个子群在 1 维上的作用写成 $a x+b$，复合 $2N$ 次必须回到原值，由此推出 $(a^{2N}-1)(f_1(x_1)-f_1(x_2))=0$。

我认为这里有个漏洞。实数解除了 $a=1$ 还有 $a=-1$，作者没有讨论后者。$N$ 为偶数时，取相邻格子交替两个值的 $f_1$，配上反射作用，就能等变而不是常数。结论应收紧为「没有忠实的 2 维 LSB 解耦表征」。直观结论本身没有问题。

### §6 实践中的两种学法

**§6.1 分步法。** 先用 CCI-VAE 的一个变体学 2 维表征，结果在相差缩放的意义下就是 $(x,y)$；再用 MLP 从转移数据学每个动作在 $Z$ 上的映射。图 2 左上半部分是逐维扫描隐变量（从 −2 到 2）的解码图像，下半部分四行对应四个动作：从同一个起点反复施加 MLP 预测的作用并解码，可以看到圆点逐格移动。作者把这种做法比作 Ha 和 Schmidhuber 的「视觉与物理分开学」。

**§6.2 端到端法。** 目标是复数构造的 4 维 LSB 表征，每个平移对应一个复平面上的旋转。普通 4 维 CCI-VAE 只用上 2 维，学不出这个表征。Forward-VAE 给四个动作各配一个 4×4 矩阵：左右动作只有左上 2×2 块可训练，上下动作只有右下块可训练，其余固定为单位阵（具体形式见附录 C.1）。损失是重建项、带退火系数 $\gamma_t$ 的 KL 项和前向 MSE 项之和，即式 (2)。结果：两个复数维度对应 $x$ 和 $y$；学到的矩阵接近理想旋转阵，每步旋转角约 $\pi/3$，均方差在 $10^{-4}$ 量级。注意记号：复数构造里转角是 $2\pi n_x/N$，式 (1) 后的矩阵却直接把转角记作 $n_x$，报告的 $\pi/3$ 是后者。图 2 右是沿每个复数维的相位做遍历的解码图像，以及每个动作的线性预测效果。注意图注把它写成「非线性 LSB」，按上下文应为线性，是笔误。

**§6.3 讨论。** 分步法学 LSB 不可行，因为先学出的 2 维表征本身就不支持线性作用。分块结构来自理论构造，是很强的归纳偏置。作者补做了一个实验：不加分块、整个矩阵都可训练，得到的表征是线性 SB 的，但 $x$、$y$ 混在一起，不再解耦。所以在这个架构下，解耦只能靠人为强加。作者还提到，重建和前向两个目标可能互相拉扯，但实际训练时没有调权重也能收敛，他们自己也觉得意外。

### §7 下游任务：逆模型

问题是：从非解耦到 SB 解耦再到 LSB 解耦，下游任务是否越来越容易？任务是由 $(s_t,s_{t+1})$ 预测 $a_t$，分类器是 scikit-learn 的随机森林，用最大深度控制容量。共收集 10k 个转移。比较对象有四个：4 维 Forward-VAE、2 维 CCI-VAE、2 维普通自编码器，以及 4 维 CCI-VAE（用来控制维数的影响）。

图 3 的读法：横轴是最大深度（2 到 14），纵轴是 10 折交叉验证的平均准确率；(a) 用 1k 样本，(b) 用 10k 样本。深度够大时所有曲线都接近 1。在 (a) 中，2 维 CCI-VAE 在中等深度明显领先；在 (b) 中，Forward-VAE 在浅层略占上风，自编码器整体偏低。作者据此得出结论：数据少时 SB 解耦占优，容量小时 LSB 解耦占优。他们也承认差距不大、任务太简单，并呼吁做大规模评估。

### §8 讨论与结论

作者强调，转移数据在以前的工作里已经被当作有益的选项。这里的新意是：在 SBDRL 的定义下，转移是必需的。对更复杂的环境，比如再加一个物体，靠近物体时全局对称性会被破坏，但局部仍成立，作者建议从局部对称性出发去学近似的 SB 表征。

### 附录要点

- A：定理 1、2 的证明，及「平凡表征总是 LSB 解耦」的命题（问题见 §5）。
- B：训练用 15k 个转移，batch 为 128，$\beta$ 从 1 开始每个 batch 乘以 0.995，优化器是 Adam。Forward-VAE 训练 35 轮，其余模型 11 轮。这是 §7 比较的混杂因素。
- C：动作矩阵形式和训练伪代码；伪代码的总损失没写 KL 系数，与式 (2) 略有出入。
- D：图 4 中理想矩阵复合后行列式恒为 1，学到的矩阵从约 0.85（目测）起步，几十次后衰减到接近 0。
## 后续工作

这篇留下的几个缺口，后来分别有人补上。三篇各有 PDF 和解读：

- [B05｜Quessard et al. 2020｜学习动态环境的解耦表征与群结构](B05-Quessard-et-al-2020.md)：补分块写死的缺口。不再规定哪个动作动哪个块，只假设动作矩阵是 SO(n) 旋转，再加一个「每个动作只转一个平面」的稀疏正则，分块结构自己长出来。仍然需要动作标签。它的附录 E 里，周期为 5 的因子被学成了二重覆盖：连乘 5 次得到 $-I$，重建却完美。所以「回到单位阵」要在隐空间里测，看重建看不出来。
- [B06｜Painter et al. 2020｜线性解耦表征与无监督动作估计](B06-Painter-et-al-2020.md)：去掉动作标签。策略网络看前后两帧，从一组所有样本共享的旋转矩阵里挑一个，用 REINFORCE 训练。代价是假设每对图像之间只发生一个生成元动作。dSprites 上旋转只学成了 $C_4$：方块、椭圆、心形的稳定子不同，单个 2×2 块不可能对所有形状都忠实。
- [B08｜Keurti et al. 2023｜同态自编码器：从观测到的转移中学习群结构表征](B08-Keurti-et-al-2023.md)：给出理论保证。动作信号经网络映到李代数再取矩阵指数，用 2 步隐空间预测把同态「逼」出来，并证明在全局最优、转移覆盖整个群时，$\rho$ 在编码张成的子空间上是群同态。仍然需要动作信号，但不再要求按因子对齐。SO(3) 兔子上自己分出了 3 维和 5 维两个不可约块。
三篇都没有在没见过的外观上测试同一个动作矩阵能不能复用，这正是位移实验（换一块纹理还能不能用）要补的地方。
