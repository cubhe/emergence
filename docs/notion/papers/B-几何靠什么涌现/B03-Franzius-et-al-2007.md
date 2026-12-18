# B03｜Franzius et al. 2007｜Slowness and Sparseness Lead to Place, Head-Direction, and Spatial-View Cells｜慢性与稀疏性导出位置细胞、头朝向细胞和空间视野细胞

> Notion 原页：https://www.notion.so/43851f3253a98174a5e7e300c88100c1

> 🧭 **作者与谱系**：Mathias Franzius、Henning Sprekeler（现 TU Berlin 教授）、Laurenz Wiskott（慢特征分析 SFA 提出者，原柏林洪堡大学、现波鸿鲁尔大学）。属「SFA 计算神经科学学派」。
> **学术脉络**：慢特征分析（SFA）的经典代表作，采用“先求慢、再求稀疏”从虚拟大鼠视觉流导出海马位置细胞、头朝向细胞和空间视野细胞——处理顺序恰好与 SMT（C02，“先稀疏、再谱慢嵌入”）互为镜像对照，并启发了后续海马预测模型（B04、N1）。
>
> **引用数量**：287 次（OpenAlex，2026-12；原 24 篇中引用 Top 6）
>

**原文**：Franzius, Sprekeler, Wiskott, *Slowness and Sparseness Lead to Place, Head-Direction, and Spatial-View Cells*, PLoS Computational Biology 3(8):e166, 2007。[期刊页面](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.0030166)

**形式**：中文解读 + 全文中英对照，PDF 共 42 页。**许可**：CC BY。全文中英对照在 PDF 里，本页只放解读。

> 📎 *pdf: `B03-franzius-2007-slowness-place-cells.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 运动统计怎样决定学出哪种空间细胞？</b></summary>

*How can movement statistics decide which spatial cell emerges?*

**问题与直觉 · Question**　对照 PDF · Reading edition 1, 8

一个没有记忆、只看模拟大鼠眼前画面的网络，能否学会它在哪里、朝向哪里？据该导读的概括，在一个人造房间里可以。同一套层级网络先做慢特征分析，即寻找随时间变化最慢的输入函数，再做稀疏编码。朝向变得比位置快时，它学出位置细胞。位置变得更快时，它学出头朝向细胞。网络和房间保持不变，决定结果的是运动统计。

Can a memoryless network that sees only a simulated rat's visual frames learn where the rat is and which way it faces? The guide's summary says it can, within one artificial room. One hierarchy runs slow feature analysis, which finds the most slowly varying functions of the input, and then sparse coding. It yields place cells when heading changes faster than position, and head-direction cells when position changes faster. With network and room fixed, movement statistics decide the outcome.

**方法 · Method**　对照 PDF · Reading edition 1, 9

SFA 在当前输入 x 的函数 g 中寻找使 Δ = ⟨ẏ²⟩ 最小的解。Δ 是输出时间导数的均方。约束要求输出零均值、单位方差、彼此去相关。学成后单帧图像即可给出输出，这一点与低通滤波不同。环境静态时，图像与构型 s（位置加朝向）互相决定。最优解于是成为按速度加权的算子的本征函数，由占据密度 p_s 和速度二阶矩 K 决定。相对转动速度 vrel = vϕ/vr 决定各模式的快慢顺序。

SFA seeks functions g of the current input x that minimize Δ = ⟨ẏ²⟩, the mean squared time derivative of the output, under zero mean, unit variance and decorrelation constraints. Once learned, one frame suffices, unlike low-pass filtering. In a static room image and configuration s (position plus heading) determine each other. The optimum then becomes eigenfunctions of a velocity-weighted operator set by occupancy density p_s and velocity second moment K. The ratio vrel = vϕ/vr orders the modes.

**关键证据 · Evidence**　对照 PDF · Reading edition 2

在头朝向与身体运动各自独立的简单运动范式下，导读报告了两组结果。vrel = 32 时，顶层 SFA 输出与朝向无关，呈矩形余弦模，与理论一致，只差镜像、符号和近简并解的混合。ICA 之后得到单峰位置野。vrel = 0.08 时，输出是朝向上的 Fourier 基，ICA 之后得到头朝向细胞。导读同时指出，这种吻合靠目测判断，没有给出定量误差。

In the simple movement paradigm, where heading and body motion are independent, the guide reports two results. At vrel = 32 the top SFA outputs ignore heading and form rectangular cosine modes. These match theory up to mirroring, sign and mixing of near-degenerate solutions, and ICA then yields single-peaked place fields. At vrel = 0.08 the outputs form a Fourier basis over heading, and ICA yields head-direction cells. The guide also notes that the match is judged visually, without quantitative error.

**再看一步 · A second result**　对照 PDF · Reading edition 2

在 vrel = 26 的线性跑道上，导读解释构型空间的拓扑等价于一个圆，向北走的半圈在跑道两端接上向南走的半圈。前 6 个 SFA 单元的方向方差 ηϕ ≤ 0.1，空间频率依次为 1/2、1、3/2、2、5/2、3，与理论一致。ICA 之后，多数位置野只在一个方向上放电。这一结果的意义在于，恢复出的是运动可达意义下的拓扑，与物理布局不同。

On a linear track with vrel = 26, the guide explains that configuration space is topologically a circle, because the northbound half joins the southbound half at the track ends. The first six SFA units have directional variance ηϕ ≤ 0.1 and spatial frequencies 1/2, 1, 3/2, 2, 5/2 and 3, as theory predicts. After ICA, most place fields fire in one direction only. This matters because the code recovers topology defined by reachable movement, which differs from the physical layout.

**结论边界 · Limits**　对照 PDF · Reading edition 2, 3

理论假设图像与构型一一对应、环境静态、运动遍历、函数空间不受限，而实际网络只做逐节点的二次 SFA。纹理贫乏或墙面对称的房间可能破坏一一对应，导读指出论文缺少相应的定量退化曲线。去相关约束在全局时间上成立，模式因而随房间形状而定，得到矩形图样，不同于六边形网格细胞。解只确定到本征子空间，即使位置可被解码，也不能表明下游回路使用了它。

The theory assumes a one-to-one map between image and configuration, a static environment, ergodic motion and an unrestricted function space, while the network uses node-wise quadratic SFA. Poorly textured or symmetric walls could break the one-to-one map, and the guide notes the paper gives no quantitative degradation curve. Global decorrelation ties modes to room shape, giving rectangular patterns unlike hexagonal grid cells. Solutions are fixed only up to the eigensubspace, so decodable position would not show that downstream circuits use it.

**实验设想 · Proposed test**

我们的提议是在 3:2 矩形开放场中操纵视觉可区分性。四面墙的纹理从各不相同逐步变为 180° 旋转对称，轨迹固定且 vrel = 32。对照条件使用相同轨迹和原始纹理。指标包括顶层 SFA 子空间与理论余弦模之间的主角，以及在留出轨迹上对 x、y 的线性解码。若主角只在出现对称时增大，说明慢特征跟踪的是构型空间的商结构。若主角随纹理减少逐渐增大，限制更可能来自受限的二次函数空间。

Our proposal manipulates visual distinctiveness in the 3:2 open field. Wall textures shift stepwise from fully distinct to 180° rotational symmetry, with trajectories fixed at vrel = 32. The control uses identical trajectories with the original textures. Metrics are principal angles between the learned top-layer SFA subspace and the predicted cosine modes, plus held-out linear decoding of x and y. Angles that grow only under symmetry suggest the slow features track a quotient of configuration space. Gradual growth with texture loss would implicate the restricted quadratic function space.

页码依中英对照读本的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.0030166)

</details>

## 解读

### 一句话结论

一只模拟大鼠在虚拟房间里随机游走，网络只看它眼前的画面。作者在这些画面上逐层做慢特征分析（SFA），最后加一层稀疏编码（ICA 或竞争学习），学出了位置细胞、头朝向细胞和空间视野细胞。三种细胞用的是同一套网络和同一个房间，出哪一种只取决于运动统计：位置变得快还是朝向变得快。论文的力度来自一个可解的理论：顶层 SFA 的输出可以精确预测为构型空间上一个微分算子的本征函数，模拟结果和理论基本吻合（图 3、图 6）。不过实验只在一个人造的静态环境里做，吻合程度主要靠看图判断，没有给出定量误差。

### 这篇在回答什么问题

位置、朝向这类“认知变量”，能不能只靠感觉输入、不靠记忆和路径积分，用无监督的方式从原始高维图像里提取出来？如果能，同一个学习规则什么时候学出位置细胞（对朝向不变），什么时候学出头朝向细胞（对位置不变）？作者给出的回答是：这由运动统计决定。

### 核心想法和方法

**SFA 目标。** 给定输入 $\mathbf{x}(t)$，在函数空间里找瞬时函数 $g_j$，使输出 $y_j=g_j(\mathbf{x}(t))$ 的 Δ 值最小：

$$
\Delta(y_j)=\langle \dot y_j^2\rangle_t,\quad \langle y_j\rangle_t=0,\ \langle y_j^2\rangle_t=1,\ \langle y_iy_j\rangle_t=0\ (i<j)
$$

这里 $\langle\cdot\rangle_t$ 是时间平均。输出要零均值、单位方差，且彼此去相关。$g_j$ 是瞬时函数，所以这不是低通滤波：训练时用到时间结构，用的时候一帧图像就够了。

**网络结构（图 2）。** 输入是 40×320 的 RGB 图像（38,400 维），水平视野 320°。第一层是 7×63 个节点，每个节点看 10×10 像素；第二层 2×15 个节点；第三层只有一个节点。每个节点依次做：线性 SFA 降维，二次扩展，加方差 0.05 的噪声，再做线性 SFA，最后把值截断在 ±4 以内。顶层用 CuBICA 或竞争学习做稀疏化。每层训练 100,000 个时间点。

**理论：把问题搬到构型空间。** 环境固定时，图像由构型 $\mathbf{s}$（位置加朝向）唯一决定，反过来也成立，所以可以直接把 $g$ 看成 $\mathbf{s}$ 的函数。假设运动是遍历的，时间平均就能换成对 $p_{\mathbf s,\mathbf v}$ 的平均。最优解于是是下面这个算子的本征函数，Δ 值就是本征值（定理 1–5）：

$$
\mathcal{D}=-\frac{1}{p_{\mathbf s}(\mathbf s)}\nabla\cdot p_{\mathbf s}(\mathbf s)\,\mathbf K(\mathbf s)\,\nabla,\qquad \mathbf K(\mathbf s)=\langle \mathbf v\mathbf v^T\rangle_{\mathbf v|\mathbf s}
$$

其中 $p_{\mathbf s}$ 是大鼠处在某个构型的概率密度，$\mathbf K$ 是给定构型下速度的二阶矩。这本质上是一个按速度加权的拉普拉斯算子，边界条件是 Neumann 型。在矩形开放场里，速度各向同性且分布均匀，解是 $x$、$y$ 方向的余弦模乘以朝向 $\varphi$ 上的三角函数（式 35–36；原文式 35 的 $n$ 为偶数一支印成了正弦，按推导应为余弦，译文已加译注）。按式 37 改写后：

$$
\Delta_{lmn}\propto l^2+\tfrac{L_x^2}{L_y^2}m^2+v_{rel}^2(n+1)^2\ \ (n\ \text{odd}),
$$

$v_{rel}$ 是相对转动速度，即转动速度和平移速度的比值（式 38）。$v_{rel}\gg1$ 时，最慢的解取 $n=0$，与朝向无关，稀疏化以后就是位置细胞。$v_{rel}\ll1$ 时，最慢的解取 $l=m=0$，与位置无关，稀疏化以后就是头朝向细胞。

### 关键结果

1. 简单运动范式下，$v_{rel}=32$ 时 SFA 输出与朝向无关，呈矩形“网格”式余弦模，和理论一致，只差镜像、符号和近简并解的混合；ICA 之后得到单峰位置野（图 3A–C）。$v_{rel}=0.08$ 时 SFA 输出是朝向上的 Fourier 基，ICA 之后得到头朝向细胞（图 3D–F）。
2. 更真实的运动范式：头朝向限制在运动方向 ±90° 以内，$v_{rel}=0.6$，稀疏化改用竞争学习。用同一份数据训练两群细胞：不加 LRA 的一群成为位置细胞；加 LRA 的一群在快速转头时降低学习率，成为头朝向细胞。两群在 $\eta_{\mathbf r}$–$\eta_\phi$ 散点图上各聚在一角（图 4D）。如果把顶层输入的 SFA 分量加倍，就出现混合选择性（图 4F）。
3. 空间视野范式：动物注视墙上一点 X，X 缓慢游走。ICA 输出只对“看向哪里”有选择性，与所在位置无关，类似灵长类的空间视野细胞（图 5D）。
4. 线性跑道（$v_{rel}=26$）：构型空间的拓扑等价于一个圆（往北走的半圈接上往南走的半圈）。SFA 前 6 个单元的 $\eta_\phi\le0.1$，空间频率是 1/2、1、3/2、2、5/2、3，和理论一致。ICA 之后多数位置野只在一个方向上放电（图 6）。
5. 鲁棒性（「模型参数」一节）：输入降到几百个像素以下才变差；视野缩小到 60° 仍能复现结果。另外，理论方法里的 WKB 分析指出，速度慢的区域（例如靠墙处）解在空间上被压缩，位置野应该更小；线性跑道两端的 SFA 输出确实被压缩（图 6B）。
6. 讨论里的推测：有 $n$ 个房间时，最多 $n-1$ 个 SFA 输出编码“房间身份”，稀疏化之后会出现类似重映射（remapping）的现象（作者注明是未发表数据）。
### 假设和局限

- 理论依赖三个前提：图像和构型一一对应，环境静态，运动遍历。函数空间不受限制。实际网络只是逐节点的二次 SFA，函数空间远小于理论假设的「任意函数」。模拟和理论能吻合，论文只给出经验证据（感受野越大、层数越多结果越好），没有证明受限函数空间为什么够用。
- SFA 的去相关约束在全局时间上成立，所以解的形状由房间形状决定（矩形房间出矩形模式），没有内在尺度。这和真实网格细胞的六边形结构、39–73 cm 的尺度不符（讨论部分）。说“在一定程度上”得到网格细胞是比较宽松的说法。
- 位置细胞和头朝向细胞需要 $v_{rel}$ 取极端值，或者借助 LRA。LRA 是作者为解决问题加上去的机制，生物学证据有限。
- 理论与模拟的比较基本靠目测图像，没有给出子空间角、相关系数这类定量指标。附录里定理的证明我没有读到。
- 我认为最大的弱点是：“一一对应”在纹理丰富时成立，但论文没有给出纹理变少或出现对称时如何退化的定量曲线，只有定性描述。
### 和「SMT / 涌现」课题的关系

- **几何从时间邻接中涌现（问题 3）。** 理论部分说明：顶层慢特征只取决于构型空间上的 $p_{\mathbf s}$ 和 $\mathbf K$，像素怎么排列无关紧要。我认为它其实就是按速度加权的 Laplacian eigenmap（这是我的类比，论文没有这样说）。这正好是“不告诉你哪个像素挨着哪个像素也能恢复拓扑”的一个可解前例。线性跑道的例子还表明，恢复出来的是**运动可达意义下的拓扑**（一个圆），不是物理空间的拓扑。要注意的是，下面几层用了视网膜拓扑的局部感受野。做打乱像素的对照时，应该用单层或全连接的 SFA。
- **规范自由度（问题 1、5）。** SFA 的解只确定到本征空间为止：符号、镜像、简并本征空间内部的旋转都不确定（图 3 的图注；线性跑道的二重简并）。ICA 或 CL 只是在这个轨道上挑一组局部化的坐标。所以“位置细胞”并不是可辨识的量，可辨识的是本征子空间。这和“splat 只是载体、商空间坐标才是表征”是同一个结构。
- **和 SMT 的顺序对照。** 这篇是先求慢、再求稀疏；SMT 是先做稀疏编码、再用时间上的平滑或线性预测把流形展平。值得和合作者讨论：两种顺序得到的表征在什么条件下等价。
- **what/where 分离与互换（问题 2）。** 这篇的核心论断是：哪个变量被编码、对哪个变量不变，取决于哪个变量变化慢。换到位移实验里：如果纹理很少切换、位移变化很快，SFA 会编码纹理而对位移不变；反过来才会编码位移。“房间身份”加重映射的推测还给了一个反例：变量之间形成联合编码之后，稀疏化后的“where”码在不同“what”之间互不相关，互换会失败。这可以作为互换成功率下界的对照情形。
- **测量（问题 6）。** $\eta_{\mathbf r}$ 和 $\eta_\phi$ 是简单的选择性和不变性指标。更好的“涌现”量度是：学到的慢子空间与理论本征函数子空间之间的主角。这样就有了“理论真值”，可以拿来对照线性探针。
### 可以动手的小实验

1. **玩具光场上的 SFA。** 输入是 5×5 视角 × 5×5 像素的光场，让视角在 5×5 网格上做带动量的随机游走，生成序列，把像素随机打乱。做线性 SFA（白化之后，对差分协方差求特征分解），也可以先做二次扩展再做 SFA。要测的量：前 6 个慢特征与 $\cos(l\pi x/L)\cos(m\pi y/L)$ 子空间之间的主角；如果把 x 方向的速度设成 y 方向的 2 倍，按 $\Delta\propto l^2\langle v_x^2\rangle+m^2\langle v_y^2\rangle$ 检查本征函数的顺序有没有相应改变。预期：主角很小，顺序随速度比改变；打乱像素不影响结果。如果对不上，说明 5×5 像素的光场里视角到图像的映射不是单射，或者线性函数空间不够用。
2. **用运动统计切换 what/where。** 输入是 N 种纹理 × K 种位移的小图像。条件 A：纹理切换稀少、位移随机游走很快；条件 B：两者的频率倒过来。分别做 SFA 再做 ICA，计算每个单元对纹理和对位移的方差比（仿照 $\eta_{\mathbf r}$ 和 $\eta_\phi$）。然后在纹理 1 上训练位移的线性读出，拿到纹理 2 上测试。预期：条件 B 下跨纹理迁移成功，条件 A 下失败。如果两个条件都成功，说明位移编码天然与纹理解耦，与运动统计无关。
### 阅读指引

先读引言和「慢特征分析」一节，接着看图 2 了解网络结构。再读 Theoretical Methods 的前两小节和定理 1–5，然后看图 3：理论和模拟并排，是全文最关键的一张图。图 4 和图 5 讲更真实的运动范式和空间视野细胞，图 6 讲线性跑道。WKB 那一小节（非均匀运动统计的定性行为）和 Model Parameters 第一遍可以略读，只记结论。讨论里 Related Work 和 Future Perspectives 的“房间身份与重映射”一段值得读。未翻译的部分只有 Supporting Information（Protocol S1），正文说那里是定理的证明，我没有读到它的内容。参考文献只排英文。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| Slow Feature Analysis (SFA) | 慢特征分析 | 最小化输出导数的均方，约束为零均值、单位方差、去相关 |
| Δ-value | Δ 值 | $\langle\dot y^2\rangle$，越小表示越慢 |
| oriospatial cell | 朝向-空间细胞 | 作者对位置、头朝向、空间视野、网格细胞的统称 |
| place cell | 位置细胞 | 对位置有选择性，对朝向不变 |
| head-direction cell | 头朝向细胞 | 对朝向有选择性，对位置不变 |
| spatial-view cell | 空间视野细胞 | 对“看向哪里”有选择性 |
| grid cell | 网格细胞 | 内嗅皮层里周期性放电的细胞 |
| configuration space | 构型空间 | 位置加头朝向构成的流形 |
| relative rotational speed | 相对转动速度 | $v_{rel}$，转动与平移的均方根速度之比 |
| learning rate adaptation (LRA) | 学习率调节 | 快速转头时降低学习率 |
| movement statistics | 运动统计 | 决定学出哪类细胞的关键因素 |
| self-adjoint operator | 自伴算子 | $\mathcal D$ 在满足边界条件的函数空间上自伴 |
| eigenfunction | 本征函数 | 本征函数就是 Δ 最优解 |
| instantaneous function | 瞬时函数 | 只用当前这一帧输入 |
| sparse coding / sparsification | 稀疏编码 / 稀疏化 | 本文用 ICA 或 CL 实现 |
| competitive learning (CL) | 竞争学习 | 更接近生物的稀疏化方法 |
| mean positional variance | 平均位置方差 | $\eta_{\mathbf r}$ |
| directional variance | 方向方差 | $\eta_\phi$ |
| idiothetic / allothetic | 自体 / 外源 | 自身运动信息 / 外部感觉信息 |
| path integration | 路径积分 | 本模型不含路径积分 |
| remapping | 重映射 | 换房间后位置野彼此无关 |
| local view model | 局部视图模型 | 只靠当前视图解释位置细胞 |
| localized | 局部化的 | 放电只集中在构型空间的一小块区域 |
| Δ-optimal functions | Δ 最优函数 | 函数空间不受限时的最优解，即 $\mathcal D$ 的本征函数 |
| linear track / open field | 线性跑道 / 开放场 | 两种实验装置；跑道的构型空间拓扑是一个圆 |
