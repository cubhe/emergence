# E02｜Levin & Durand 2010｜Linear View Synthesis using a Dimensionality Gap Light Field Prior｜利用「维度差」光场先验的线性视角合成

> Notion 原页：https://www.notion.so/43851f3253a98191a906f3f52bd7c064

> 🧭 **作者与谱系**：Anat Levin（MIT / Weizmann / Technion）、Frédo Durand（MIT CSAIL 教授）。属「MIT CSAIL 计算成像与光场学派」（E01 原班续作）。
> **学术脉络**：承接 Levin, Freeman & Durand（E01），发现朗伯场景的 4D 光场频谱能量集中在 3D 子流形上（维度差），从而不估深度即可线性重建光场——完美展现“几何结构隐含于低维统计先验”，直接桥接光场/3DGS 与 SMT 流形视角。
>
> **引用数量**：216 次（OpenAlex，2026-12）
>

**原文**：Levin & Durand, *Linear view synthesis using a dimensionality gap light field prior*, CVPR 2010。[作者主页的 PDF](https://webee.technion.ac.il/people/anat.levin/papers/dimgap/LevinDurand2010-dimgap.pdf)

**形式**：中文解读 + 全文中英对照，PDF 共 14 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `E02-levin-durand-2010-dimensionality-gap.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 不估计深度，焦点堆栈能线性合成新视角吗？</b></summary>

*Can a focal stack alone render new views linearly, without depth?*

**问题与直觉 · Question**

这份解读介绍了 Levin 与 Durand 的观点。朗伯表面在各方向亮度相同，因此场景中每一点只剩深度这一个自由度，4D 光场的频谱能量也几乎都落在一个 3D 子集上。焦点堆栈是一组对焦在不同深度的照片。作者认为仅凭这种 3D 测量，就能用线性、与深度无关的反卷积合成光圈内的新视角，全程无需估计深度。

This guide presents the view of Levin and Durand. A Lambertian surface looks equally bright from every direction, so each scene point keeps only one degree of freedom, its depth. As a result, nearly all spectral energy of the 4D light field sits on a 3D subset. A focal stack is a set of photos focused at different depths. The authors argue that such 3D data suffice to render new viewpoints inside the aperture through a linear, depth-invariant deconvolution, with no depth estimation.

**方法 · Method**

设表面的深度斜率为 s，其光场频谱只在平面 ωu = s·ωx、ωv = s·ωy 上非零。让 s 取遍各值便得到一个 3D 集合，在每个固定 (ωx, ωy) 的切片里，它是一条过原点的线段，称为焦线段。先验是只在焦线段附近给方差的高斯分布。MAP 估计即最大后验估计，在高斯先验下它对测量是线性的，深度只隐含在协方差的形状里。实际做法是把每张焦点堆栈图平移 (s·u0, s·v0)，求平均，再用只依赖视点的核反卷积。

For a surface with depth slope s, the light field spectrum is nonzero only on the plane ωu = s·ωx, ωv = s·ωy. Varying s yields a 3D set, which in each (ωx, ωy) slice is a line through the origin called the focal segment. The prior is a Gaussian with variance only near these segments. Under it, the MAP (maximum a posteriori) estimate is linear in the measurements, and depth hides in the covariance shape. Each focal-stack image is shifted by (s·u0, s·v0), averaged, and deconvolved with a viewpoint-dependent kernel.

**关键证据 · Evidence**

全文唯一的定量统计来自图 2b 的一个真实光场，其中超过 98% 的频谱能量距焦线段不超过一个频率格。这表明这个场景的频谱集中在三维支撑附近，为先验的形状提供了依据，但它并不衡量重建质量。解读指出，文中没有 PSNR，也没有与深度估计法或 4D 插值的数值比较，所以关于渲染质量的结论主要依靠视觉示例。

According to this guide, the paper's only quantitative statistic comes from a real light field in Figure 2b. There, over 98% of spectral energy lies within one frequency bin of the focal segment. This supports the claim that real spectra concentrate on the 3D support, which justifies the prior's shape. It does not measure reconstruction quality. The guide notes there is no PSNR and no numeric comparison with depth-estimation or 4D interpolation methods, so claims about rendering quality rest mainly on visual examples.

**再看一步 · A second result**

命题 3 把一组稀疏视角看作带孔的光圈。只有当光圈沿垂直于各 (ωx, ωy) 方向的 1D 投影处处不为零时，反卷积才稳定。规则网格在竖直等方向上的投影空隙很多，圆形或伪随机图样表现更好（图 6）。在 Stanford 17×17 光场上，仅用外圈 64 个视角就渲染出了圈内视角（图 8）。这把采样设计变成了一个可以事先检验的可辨识性条件。

Proposition 3 treats a set of sparse views as an aperture with holes. Deconvolution stays stable only if the aperture's 1D projection, taken perpendicular to each (ωx, ωy) direction, has no zeros. A regular grid leaves many gaps along some directions, such as vertical, while a circle or pseudo-random pattern does better (Figure 6). Using only the outer ring of 64 views from the Stanford 17×17 light field, views inside the ring were rendered (Figure 8). This turns sampling design into an identifiability condition that can be checked in advance.

**结论边界 · Limits**

该先验假定表面是朗伯的，并且深度在局部为常数。遮挡边界违反这一假定，图 5 显示了由此产生的伪影。在超分辨率任务中，混叠副本在谐波方向（如 ωx = 0）上彼此重叠，3D 先验无法把它们分开，而在 s = 0 时三种先验都恢复不了高频。由于文中没有定量误差比较，良好的视觉效果也可能部分来自对作者有利的场景选择。此外，深度隐含在协方差中，并不说明深度可以被线性读出。

The prior assumes Lambertian surfaces with locally constant depth. Occlusion boundaries break this assumption, and Figure 5 shows the resulting artifacts. In super-resolution, aliased replicas overlap along harmonic directions such as ωx = 0, so the 3D prior cannot separate them, and at s = 0 none of the three priors recovers high frequencies. Since no quantitative error comparison is reported, the good visual results may partly reflect favorable scene choice. Depth being implicit in a covariance also does not show that depth can be linearly read out.

**实验设想 · Proposed test**

我们建议在合成的朗伯场景中逐步增加遮挡边界的密度，同时固定纹理、物体斜率范围 [−0.09, 0.09]，以及覆盖 [−0.23, 0.23] 的 40 张焦点堆栈。对照组是在相同测量下给定真实深度的 2D 先验。指标包括留出视角的重建误差，以及距焦线段一格以内的能量比例。若误差随焦线段外能量同步上升，说明维度差本身是限制因素。若该比例仍然很高而误差上升，则问题出在深度不变反卷积的近似上。

We propose increasing occlusion density in synthetic Lambertian scenes while holding fixed the textures, object slopes in [−0.09, 0.09], and the 40-image focal stack over [−0.23, 0.23]. The control is the depth-conditioned 2D prior given true depth, applied to identical measurements. Metrics are held-out view error and the energy fraction within one bin of focal segments. If error tracks off-segment energy, the dimensionality gap itself is the limiting factor. If error rises while that fraction stays high, the depth-invariant deconvolution approximation is to blame.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://webee.technion.ac.il/people/anat.levin/papers/dimgap/LevinDurand2010-dimgap.pdf)

</details>

## 解读

### 一句话结论

Lambertian 场景的深度只有一个自由度，所以 4D 光场的频谱能量几乎全部落在一个 3D 子集（「维度差」）上。作者把这个事实写成一个只在该 3D 子集上给方差的**高斯先验**，于是只需 3D 的测量（焦点堆栈、一圈稀疏视角、空间混叠的光场）就能用线性、深度不变的反卷积重建 4D 光场，全程不估计深度。证据以定性的视觉结果和一个能量直方图（图 2，约 98% 能量在焦线段一个频率格以内）为主，没有给出 PSNR 之类的定量对比。

### 这篇在回答什么问题

光场相机要直接采 4D 数据，代价高；传统基于图像的渲染只用少数视角，但要先估计深度，深度估计是非线性的、出错就出伪影。作者问：能不能找到一个介于两者之间的办法，测量只要 3D，重建仍然是线性的？

他们的切入点是把各种采集与渲染策略统一看成「对光场先验的不同假设」：

- 4D 平滑先验：各向同性、四个自由度，所以要 4D 测量，但推断简单。
- 以深度为条件的 2D 高斯混合先验（Levin 等 2008）：约束很紧，但推断需要先选对混合分量，也就是估计深度。
- 本文的 3D 高斯先验：约束介于两者之间，推断仍是线性的。
### 核心想法和方法

**1. 维度差。** 朗伯表面上一点发出的所有光线颜色相同。若局部斜率为 $s$，光场满足

$$
L(x,y,u,v) = L_{u_0,v_0}\big(x - s(u-u_0),\, y - s(v-v_0)\big),
$$

其中 $(x,y)$ 是空间坐标，$(u,v)$ 是视点（光圈平面）坐标，$L_{u_0,v_0}$ 是从视点 $(u_0,v_0)$ 看到的 2D 图像，$s=(d-d_0)/d$ 由物体深度 $d$ 和两平面间距 $d_0$ 决定。这样的光场在 4D 频域里只在平面 $\omega_u = s\omega_x,\ \omega_v = s\omega_y$ 上非零。深度分段常数时，$s$ 取遍所有值，频谱支撑就是 3D 集合

$$
\{(\omega_x,\omega_y,\omega_u,\omega_v) : \exists s,\ \omega_u = s\omega_x,\ \omega_v = s\omega_y\}.
$$

在每个固定 $(\omega_x,\omega_y)$ 的 2D 切片里，它是一条穿过原点、方向为 $(\omega_x,\omega_y)$ 的线段，作者叫它「焦线段」。

**2. 把维度差写成高斯先验。** 测量模型是 $b = T\ell + n$：$\ell$ 是光场向量，$T$ 是测量矩阵（通常秩亏），$n$ 是噪声。先验协方差 $C$ 在频域对角，只在焦线段附近给大方差。MAP 估计是二次问题

$$
\hat\ell = \arg\min_\ell \frac{1}{\eta^2}\|T\ell - b\|^2 + \ell^\top C^{-1}\ell,
$$

$\eta^2$ 是噪声方差。因为先验是高斯的，解对 $b$ 是线性的；深度信息被「藏」在协方差的形状里，不需要显式估计出来。

**3. 焦点堆栈恰好覆盖这个 3D 支撑。** 由傅里叶切片定理，光圈无限大时，对焦于斜率 $s$ 的图像的 2D 频谱就是 4D 频谱沿 $\omega_u=s\omega_x,\ \omega_v=s\omega_y$ 的切片。所以一组焦点堆栈图像正好把整个 3D 焦流形采了一遍。实际算法很简单：按目标视点 $(u_0,v_0)$ 把每张焦点堆栈图像平移 $(su_0, sv_0)$（只取决于该图的对焦斜率，与场景无关），全部求平均，再用一个只依赖视点、不依赖场景深度的核做反卷积。

### 关键结果

1. 真实光场的频谱验证：每个 $\omega_{x,y}$ 切片的能量集中在焦线段上，超过 98% 的能量距焦线段不超过一个频率格（图 2b）。这是全文唯一的定量统计；图 10 的期望重建误差图是解析计算的可视化，没有给出数值。
2. 命题 1：平移后平均的图像是目标视图与一个近似深度不变 PSF 的卷积；中心视点时 PSF 为 $1/|(x,y)|$，其他视点时核沿视点方向漂移（第 3.1 节，式 (9)–(13)）。
3. 焦点堆栈实验：40 张 f/2.0 图像，覆盖斜率 $[-0.23, 0.23]$，物体在 $[-0.09, 0.09]$，能合成光圈内的新视角（图 4）；遮挡边界处出现伪影（图 5），作者没看到非朗伯造成的伪影。
4. 命题 3：稀疏视角相当于带孔的光圈，反卷积是否稳定取决于光圈在各方向上的 1D 投影有无零值。网格采样在某些方向投影有大量零，圆形或伪随机采样更好（图 6）。在 Stanford 17×17 光场上只用外圈 64 个视角就能渲染圈内任意视角（图 8）。
5. 空间超分辨率：3D 先验能分开大部分混叠副本，但在谐波方向上失败；$s=0$ 时三种先验都无法恢复高频（图 10，$k=2$）。在聚焦型全光相机数据上，3D 先验在所有深度都提升分辨率，但不如给定正确深度时的 2D 先验（图 9）。
### 假设和局限

- 依赖朗伯和局部深度常数。遮挡边界违反维度差，作者承认这里会出伪影。
- 焦线段的厚度与 $\omega_{u,v}$ 方向的频率间隔成正比，也就是与光圈宽度成反比；光圈小或视角少时，先验会明显变松（第 2.3 节）。
- 实际算法只取焦线段上的能量，丢掉了焦线段之外的少量能量；深度不变也只在焦点堆栈范围远大于物体深度范围时近似成立。
- 结果几乎全是视觉展示，没有与深度估计法或 4D 插值做定量误差比较。我认为「质量介于两者之间」这一主张目前只有定性支持。
### 和「SMT / 涌现」课题的关系

- **相机分解的直接前例。** 论文完全用 $b=T\ell+n$ 来写，焦点堆栈、稀疏视角、全光相机都是对同一个 4D 光场的不同 $T$。这就是你的 $I=\Phi(\theta)L$。差别在于本文先验是手写的，你想知道先验能否从数据里涌现。
- **显式与隐式编码。** 深度在本文从未被估计，只体现在协方差的支撑形状里。我认为这是「世界状态被隐式编码进先验，读出是线性的」的干净例子，可以当作「线性可读出」这个 measure 的解析基线。
- **可辨识性和规范自由度。** 第 5 节把「谁能分开混叠副本」讲得很清楚：在谐波方向上（例如 $\omega_x=0$），各副本的焦线段方向相同、互相重叠，3D 先验分不开；给定正确深度的 2D 先验只要 $s\ne0$ 仍能分开；$s=0$ 时三种先验都恢复不了高频。也就是说，可辨识性同时取决于测量算子和先验有多紧。我认为命题 3 的「光圈在每个方向上的投影处处不为零」可以直接看作这个测量算子的可辨识性判据。这可以借来区分「测到的」「先验推断的」「补出来的」。
- **内容与变换分离。** 重建核只依赖视点和光圈，与纹理无关，与深度近似无关（命题 1）；平移量是设备参数，与场景内容无关。这说明在这个线性框架下，「where」（视点平移）可以与「what」（纹理）完全分开，而且对所有纹理通用。我认为它可以作为你位移互换下界的一个上限参照：在线性、朗伯、无遮挡的设定下，同一个视点平移对任何纹理都适用，互换应当总是成功；遮挡边界处这个前提被打破，正是论文看到伪影的地方（图 5）。这是我的推论，论文本身没有讨论互换。
- **和打乱像素实验的不同。** 维度差依赖已知的 $(x,y,u,v)$ 坐标和傅里叶基。如果坐标被打乱，这个 3D 支撑就看不出来了。所以本文适合当「坐标已知」时的上界参照，而不是打乱实验的前人工作。
### 可以动手的小实验

1. **在你的 5×5×5×5 玩具光场里测维度差。** 输入：随机纹理、分段常数深度生成的大量玩具光场。测量：4D FFT 后，能量落在 $\{\omega_u=s\omega_x,\omega_v=s\omega_y\}$ 附近一格以内的比例；再对所有样本做 PCA，看主成分张成的频率支撑是否接近 3D。预期：因为角度只有 5 个样本，焦线段很厚，能量比例会明显低于 98%，PCA 有效维数介于 3D 和 4D 之间。若 PCA 支撑没有呈现焦线段结构，说明在这个分辨率下维度差太弱，不能作为「几何已涌现」的判据。
2. **比较测量算子的可辨识性。** 在同一个玩具光场上构造三种 $T$：完整 5×5 视角网格的子集（规则网格抽样）、外圈视角、随机子集。用式 (8) 的高斯 MAP（协方差取实验 1 的经验协方差）重建全部视角，记录误差和 $T^\top T + C^{-1}$ 的条件数。预期：圈形和随机子集优于规则网格。若规则网格反而更好，说明 5×5 太小，命题 3 的连续推理不适用。
### 阅读指引

先看第 2.3 节和图 1、图 2，这是全文核心：三种先验在频域里分别是什么样子。然后看第 3.1 节的算法描述（平移、平均、反卷积）和图 3，命题 1 的证明可以略读。第 3.2 节和命题 3 是傅里叶切片推导，想理解「什么采样图样好」时再读。第 5 节的混叠副本分析与图 10 对可辨识性问题最有参考价值。本文没有附录。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| light field | 光场 | 4D 光线空间 $L(x,y,u,v)$ |
| dimensionality gap | 维度差 | 4D 频谱只在 3D 子集上有显著能量 |
| prior | 先验 | 对光场的统计假设 |
| Gaussian prior | 高斯先验 | 推断是线性的 |
| mixture of Gaussians (MOG) | 高斯混合（MOG） | 以深度为条件的 2D 先验 |
| Lambertian | 朗伯（Lambertian） | 各方向亮度相同 |
| slope | 斜率 | 深度的光场参数 $s$ |
| focal stack | 焦点堆栈 | 对焦深度不同的一组图像 |
| focal segment | 焦线段 | 频谱切片中能量集中的线段 |
| focal manifold | 焦流形 | 全部焦线段构成的 3D 集合 |
| point spread function (PSF) | 点扩散函数（PSF） |  |
| depth-invariant deconvolution | 深度不变反卷积 | 核与场景深度无关 |
| measurement matrix | 测量矩阵 | $T$，从光线到传感器读数 |
| Fourier slice theorem | 傅里叶切片定理 | 投影与切片互为傅里叶对偶 |
| aliasing | 混叠 |  |
| replica | 混叠副本 |  |
| harmonic directions | 谐波方向 | 副本重叠、不可分辨的方向 |
| super-resolution | 超分辨率 |  |
| view synthesis | 视角合成 |  |
| plenoptic camera | 全光相机 |  |
| occlusion boundary | 遮挡边界 | 维度差失效处 |

## 逐节解读

### §0 摘要与 §1 引言：问题的提法

引言把现有做法分成两端。一端是光场相机（相机阵列、微透镜），直接采 4D，渲染新视角只是重排已测光线，线性但昂贵，还要牺牲空间分辨率。另一端是基于图像的渲染，只拍少量图像，但要先估计深度，这一步非线性且容易出错。作者的立场是：两端的差别本质上是对光场先验的假设不同。本文要提出一个中间的先验，测量只需 3D，算法仍是线性的。

引言还预告了三种 3D 测量方式：焦点堆栈（第 3 节）、稀疏视角（第 4 节）、空间欠采样的光场（第 5 节）。三者最后都归结为同一个操作，即深度不变的反卷积。

### §2.1 光场背景

用两平面参数化：$(u,v)$ 是视点所在平面，$(x,y)$ 是场景平面。朗伯场景中，一个点发出的光线在光场里构成一个平面，倾斜程度由斜率 $s=(d-d_0)/d$ 决定（式 1）。

普通镜头对焦到斜率 $s$ 时，相当于把光圈圆盘 $D(A,0)$ 内的光线沿这个斜率积分（式 2）。若物体斜率是常数 $s_0$，得到的图像就是某个针孔视图与一个圆盘 PSF 的卷积：圆盘半径正比于 $|s-s_0|$，圆心随视点的视差平移（式 3）。

频域里有两个关键事实。其一，单一斜率 $s$ 的光场，频谱只在 $\omega_u=s\omega_x,\ \omega_v=s\omega_y$ 这个 2D 平面上非零（式 4）。其二，光圈无限大时，对焦于 $s$ 的图像频谱恰好是这块 4D 频谱的一个 2D 切片（式 5，来自 Ng 的傅里叶切片摄影）。最后作者引入抽象的测量模型 $b=T\ell+n$，并指出 $T$ 常常秩亏，所以重建是贝叶斯估计，先验的选择决定了需要多少测量、算法多复杂、结果多好。

### §2.2 已有的两类先验

- **4D 平滑先验**：频域对角的高斯，低频方差大、高频方差小（式 6）。如果场景深度范围有界，非零区域就限制在 $|\omega_u|\le S_{\max}|\omega_x|,\ |\omega_v|\le S_{\max}|\omega_y|$ 的楔形内（图 1a 的图注），全光采样理论正是利用这一点设计更省的采样图样。它有四个自由度，所以需要 4D 测量。
- **深度条件下的 2D 先验**：给定深度后，频谱只在式 (4) 的 2D 平面上非零。对所有可能的深度图求混合，就得到 Levin 等（2008）的高斯混合模型。约束紧，但推断要先选出正确的混合分量，也就是估计深度。
图 1 把三种先验画在一起：外层网格按 $(\omega_x,\omega_y)$ 排列，每个小方格是固定 $(\omega_x,\omega_y)$ 后在 $(\omega_u,\omega_v)$ 上的方差分布。(a) 是一整块填满的区域（4D），(b) 只有一个点（2D，单一深度），(c) 是一条穿过原点、方向随 $(\omega_x,\omega_y)$ 转动的线段（3D）。

### §2.3 维度差高斯先验

深度只有一维，所以分段常数深度的朗伯场景，频谱支撑是所有斜率对应平面的并集，即一个 3D 集合（式 7）。图 2 在真实光场上验证：(a) 是一个视图，(c) 是频谱切片，能量确实集中在线段上，(b) 是能量随距焦线段距离的累计曲线，超过 98% 的能量在一格之内。

焦线段的粗细由 $\omega_{u,v}$ 方向的频率间隔决定，而这个间隔与光圈宽度成反比。图 1(c) 只用了 17×17 个视角，所以线段很粗。

本文的先验就是只在这些焦线段附近给方差的高斯。它比 2D 混合模型松，但推断是线性的：MAP 估计就是式 (8) 的二次最小化。作者强调，后续算法丢掉焦线段之外的能量，只是近似求解带来的限制，先验本身允许那里有少量方差。由于未知量是完整的 4D 向量，直接解线性方程组不现实，所以后面都用近似算法。

### §3.1 从焦点堆栈合成新视角：空间域

算法分三步。给定目标视点 $(u_0,v_0)$：

1. 把对焦于斜率 $s$ 的那张图平移 $(su_0, sv_0)$。平移量只由该图的对焦距离决定，是设备参数，与场景内容无关。
2. 对所有平移后的图像求平均，得到 $\bar B$。
3. 用一个只依赖视点的核做空间不变的反卷积。
中心视点不需要平移，平均图像就等价于扫焦相机的输出，已知它是针孔图像的深度不变卷积。本文把这一点推广到光圈内任意视点。直觉是：光圈很大时只有对准深度的那张图是清晰的，其余的都很模糊、接近平坦，所以把清晰的那张按正确视差平移就够了。

命题 1 把这个直觉写成公式：对每个物体深度 $s_0$，平均图像是目标视图与一个 PSF 的卷积。换积分变量 $s'=s-s_0$ 之后，这个 PSF 只通过积分上下限依赖 $s_0$。只要焦点堆栈的斜率范围远大于物体所在范围，不同深度的 PSF 之差就只是一个小常数项 $1/S'_{\min}+1/S'_{\max}$，作者要求它与噪声同量级。中心视点的核是 $1/|(x,y)|$，其他视点的核沿视点方向漂移（图 3c）。

实验部分：40 张 f/2.0 图像，斜率范围 $[-0.23,0.23]$，物体在 $[-0.09,0.09]$。图 3 是合成场景，依次给出若干焦点堆栈图像、视点位置、PSF、平均图像、重建结果和真值，重建与真值很接近。图 4 是真实场景的新视角。图 5 放大了遮挡边界处的伪影，这里空间不变卷积的模型失效。作者没有观察到非朗伯造成的伪影，并推测在光圈这么小的角度范围内，大多数场景近似朗伯。

### §3.2 同一算法的频域推导

光圈无限大时，焦点堆栈的每张图就是 3D 焦流形上的一片切片，所以焦点堆栈直接给出了焦流形上的全部数据。命题 2 说：目标视图的 2D 频谱等于所有平移后焦点堆栈频谱的平均，再乘以一个与 $s$ 无关的函数 $\chi$。

证明思路：从 4D 频谱得到某个视点的 2D 视图，是先乘以一个与视点有关的相位，再沿 $(\omega_u,\omega_v)$ 方向积分（式 16）。把积分坐标换成沿焦线段的参数 $s$ 和垂直方向的 $t$；维度差意味着 $t\ne0$ 处为零，于是只剩一维积分，雅可比因子是 $|\omega_{xy}|$（式 17）。频域乘相位等于空间域平移，所以这正好就是「平移再平均」，$\chi=|\omega_{xy}|$（式 18）。

光圈有限时，4D 频谱先被光圈的傅里叶变换 $\hat\psi$ 模糊（式 14）。$\hat\psi$ 沿焦线段方向的切片与相位的内积记为 $\chi'$（式 19），最终的反卷积核变为 $\chi=|\omega_{xy}|/\chi'$。和空间域一样，焦点堆栈的斜率范围有限也会带来额外近似。

### §4 从稀疏视角合成

关键观察：上面的推导对任意光圈形状都成立，只要换掉 $\hat\psi$ 和 $\chi'$。一组稀疏视角可以看成一个「有孔的光圈」，即只在被拍到的视点处 $\psi=1$。做法是先用这些视角合成焦点堆栈（按式 2 沿斜率积分），再套用第 3 节的算法，只是 PSF 不同。

反卷积稳定的条件是 $|\chi'|$ 不能小。命题 3 给出 $\chi'$ 的显式形式：它等于光圈 $\psi$ 沿与 $(\omega_x,\omega_y)$ 垂直的方向做 1D 投影后，在某一点的取值（式 21–22），这是傅里叶切片定理的直接推论。所以好的采样图样要求在每个投影方向上投影都处处不为零。规则网格在某些方向（例如竖直方向）上投影有很多空隙，不好；伪随机图样或一圈视角更好。作者选了圆形，因为它的深度不变 PSF 与普通焦点堆栈的相同。

图 6(a) 画的是两种采样图样在不同方向上的投影，网格那一侧的竖直投影明显出现空隙；(b) 是重建结果，圆形采样优于网格。图 7 用经典的四线性光线插值处理同一组网格视角：参考平面上的物体清楚，离开参考平面就出现混叠。图 8 用 Stanford 光场库的 17×17 数据，只取外圈 64 个视角，就能渲染圈内任意视角。

### §5 空间分辨率提升

设真实光场空间带宽为 $k\Omega$，测量时空间方向欠采样 $k$ 倍。测得的频谱是 $k^2$ 个平移副本之和（式 24），这就定义了式 (8) 里的 $T$。在高斯先验下，贝叶斯重建把每个测得的系数按各副本的先验方差比例分配回去（式 25）：哪个副本方差最大，就几乎全部给它。

- 4D 先验：低频方差最大，所以所有能量都分给原始低频，新高频全为零，混叠里的信息白白浪费。图 10(a) 的误差在中间低、外圈高。
- 已知深度的 2D 先验：只要 $s\ne0$，各副本在频谱上互不重叠，可以完全分开（图 10b）。聚焦型全光相机的方法实质上就是这个性质的空间域版本。
- 本文 3D 先验：每个切片里，各副本是方向不同的焦线段，方向差得够大就能分开。但在谐波方向上分不开，例如 $\omega_x=0$ 时所有副本都是竖直线段，彼此重叠。图 10(c) 正是除谐波方向外误差都低。$\omega_{u,v}$ 方向分辨率越高、线段越细，谐波方向附近的敏感区域越窄。$s=0$ 时三种先验都恢复不了高频。
实现上为避免边界伪影，作者仍回到空间域：先合成焦点堆栈（对每个深度，这就是聚焦型全光相机的超分辨图像），再平均和深度不变反卷积。图 9 是该相机数据上的对比：(a) 混叠光场的频谱，能看到焦线段的副本；(b) 双三次插值，对应 4D 先验；(c)(d) 给定某一深度的超分辨率，该深度很清楚，其他深度模糊（树和车各模糊一次）；(e) 本文方法，各深度都有提升，但不如 (c)(d) 在各自深度上的效果。

### §6 讨论

结论只是重述：维度差给出一个主要在 3D 频率子集上有方差的高斯先验；三个自由度意味着 3D 测量就够；高斯性带来简单的深度不变重建。文中没有讨论未来工作或失效模式的系统分析，局限主要散见于第 3.1 节（遮挡）和第 5 节（谐波方向）。
