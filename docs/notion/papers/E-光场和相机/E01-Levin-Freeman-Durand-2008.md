# E01｜Levin, Freeman & Durand 2008｜Understanding Camera Trade-offs through a Bayesian Analysis of Light Field Projections｜用光场投影的贝叶斯分析理解相机设计的取舍

> Notion 原页：https://www.notion.so/43851f3253a9815aa318d4f56ec89ffc

> 🧭 **作者与谱系**：Anat Levin（MIT CSAIL 博士后 → Weizmann → Technion 教授，计算成像领军人物）、William T. Freeman（MIT CSAIL 教授）、Frédo Durand（MIT CSAIL 教授）。属「MIT CSAIL 计算摄影与光场先验学派」。
> **学术脉络**：首次把针孔、大光圈、双目、编码孔径与光场相机统一为对同一光场的线性投影算子，并用自然光场贝叶斯先验定量评价相机取舍；后续 Levin & Durand（E02）进一步发掘朗伯光场 3D 频谱“维度差”先验实现无深度线性视角合成。
>
> **引用数量**：120 次（OpenAlex，2026-12）
>

**原文**：Levin, Freeman, Durand, *Understanding camera trade-offs through a Bayesian analysis of light field projections*, ECCV 2008。[作者主页的 PDF](https://people.csail.mit.edu/billf/papers/lightfields-Levin-Freeman-Durand-ECCV08.pdf)

**形式**：中文解读 + 全文中英对照，PDF 共 15 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `E01-levin-2008-lightfield-camera-tradeoffs.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 换一个光场先验，最佳相机会变吗？</b></summary>

*Does changing the light-field prior change which camera wins?*

**问题与直觉 · Question**

据所提供的解读，作者把针孔、透镜、双目、全光、编码孔径和波前编码统一写成对同一光场的线性投影，并按给定先验下光场能恢复多准来打分。设想一个有三个不同深度物体的平面世界。用各向同性高斯先验时，全光相机最好。换成显式建模深度斜线的高斯混合先验后，全光场任务双目最好，单视角全清晰图则波前编码最好。证据全部来自二维合成模拟。

Levin, Freeman and Durand write pinhole, lens, stereo, plenoptic, coded aperture and wavefront coding cameras as linear projections of one light field. Each camera is scored by how well that light field can be recovered under a prior. Picture a flat world with three objects at different depths. With an isotropic Gaussian prior, the plenoptic camera ranks best. With their depth-aware mixture prior, stereo wins for the full light field and wavefront coding wins for one all-in-focus view. All evidence comes from 2D simulations.

**方法 · Method**

每个像素是对光线的加权积分，所以测量写成 y = T x + n。其中 x 是离散光场，T 的元素在0到1之间，n 是方差为 η² 的高斯噪声。漫反射物点在光场中形成斜线，斜率是深度倒数。给定斜率场 S，先验严厉惩罚沿局部斜率方向的变化，对 S 积分就得到高斯混合。期望误差因此拆成两部分，一是已知 S 时光场的恢复精度，二是 P(S | y) 是否集中在真实斜率上。

Each pixel is a weighted sum of rays, so measurements follow y = T x + n. Here x is the discretized light field, T has entries between 0 and 1, and n is Gaussian noise with variance η². A diffuse point traces a line in the light field whose slope is inverse depth. Given a slope field S, the prior heavily penalizes change along each local slope. Integrating over S yields a mixture of Gaussians. Expected error then splits into recovery accuracy given S and whether P(S | y) concentrates on the true slopes.

**关键证据 · Evidence**

最清楚的一组比较是深度辨别力，即测试光场上真值斜率场的平均后验概率。它是无量纲数，1表示完全辨别。报告值为双目0.95、离焦测深0.92、编码孔径0.84、单个普通透镜0.74。针孔和波前编码的斜率后验是均匀的。双目与离焦测深的比较假设两者物理尺寸相同。这个量衡量光学加先验保留了多少深度信息，不依赖具体解码器。

The clearest comparison is depth discrimination. This is the posterior probability of the true slope field, averaged over test light fields. It is a unitless number, and 1 means perfect discrimination. The reported values are 0.95 for stereo, 0.92 for depth from defocus, 0.84 for coded aperture and 0.74 for a single ordinary lens. Pinhole and wavefront coding give a uniform posterior over slopes. The stereo versus defocus comparison assumes equal physical size. The quantity measures depth information retained by optics plus prior, independent of any decoder.

**再看一步 · A second result**

补充结果来自单视角全清晰图。波前编码沿一条对所有斜率响应相同的抛物线积分光线，在这一模型下无法区分深度，在全光场任务上表现差。但在图5(b)的中央视角恢复上，它胜过所有其他相机。作者又在由6个关键点样条参数化的一大族积分曲线中搜索，抛物线仍是最优。这说明一个设计该保留哪个隐变量，取决于下游任务。

A complementary result concerns the single all-in-focus view. Wavefront coding integrates rays along a parabola that responds equally to every slope. In this model it cannot distinguish depths and does poorly on the full light field. Yet in Figure 5(b) it recovers the central view better than every other camera. The authors searched a large family of integration curves, parameterized by splines with 6 key points, and the parabola remained best. Which latent variable a design should preserve depends on the downstream task.

**结论边界 · Limits**

分析只用二维光场，取 σs = 0 假设漫反射，也不建模像差和衍射。遇到高光、半透明或复杂遮挡时，有向先验会变弱。期望误差只在真值斜率场附近的 K 个扰动上平均，因此看不到远离真值却同样能解释数据的斜率场。解读者还指出一处图文矛盾。正文称平面场景中编码孔径胜过双目，而他目测图5(a)无不连续档时，双目约1.5 × 10⁻³，仍低于编码孔径的约1.7 × 10⁻³。

The analysis uses only 2D light fields, assumes diffuse surfaces by setting σs = 0, and ignores aberration and diffraction. Specularity, transparency or complex occlusion would weaken the oriented prior. Expected error is averaged over K perturbations near the true slope field. A distant slope field that explains the data equally well would therefore go unseen. The guide's author also flags a mismatch. The text says coded aperture beats stereo in planar scenes, yet his eyeball reading of Figure 5(a) puts stereo near 1.5 × 10⁻³, below coded aperture near 1.7 × 10⁻³.

**实验设想 · Proposed test**

我们提议检验测量中存在的深度是否也能被线性读出。操纵变量是相机，在双目、离焦测深、编码孔径和透镜之间切换，同时固定像素预算 N、η = 0.01 和 −45° 到 45° 的斜率范围。以 ⟨P(S0 | y)⟩ 为信息上限，再训练从 y 预测局部斜率的线性探针，并用打乱标签作对照。若探针精度跟随后验排名，深度可线性读出。若编码孔径后验高而探针差，说明信息存在但需要非线性解码。

We propose testing whether depth that is present in the measurements is also linearly readable. The manipulated variable is the camera, switching among stereo, depth from defocus, coded aperture and lens. Pixel budget N, η = 0.01 and the slope range from −45° to 45° stay fixed. Using ⟨P(S0 | y)⟩ as the information ceiling, we train a linear probe to predict local slope from y, with a shuffled-label control. Probe accuracy that tracks the posterior ranking indicates linear access. High posterior with poor probe accuracy for coded aperture indicates information that needs nonlinear decoding.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://people.csail.mit.edu/billf/papers/lightfields-Levin-Freeman-Durand-ECCV08.pdf)

</details>

## 解读

### 一句话结论

这篇把各种相机（针孔、透镜、双目、全光、编码孔径、波前编码、离焦测深）统一写成对同一个光场的线性投影 $y = Tx + n$，再用「给定先验后能把光场恢复到多准」来给相机打分。核心论点是：先验决定结论。用各向同性高斯先验会得出「全光相机最好」的经典采样结论；换成作者提出的、显式建模光场斜线结构的高斯混合先验后，结论变成「要全光场选双目，要单视角全清晰图选波前编码」。证据全部来自二维（1D 图像 / 2D 光场）的合成光线追踪模拟，没有真实相机实验。

### 这篇在回答什么问题

计算相机记录的不再是最终图像，而是需要解码的测量。传统的 PSF 或傅里叶光学评价只看锐度和带宽，不管深度信息、不管解码、也不管自然场景的统计规律。作者想要一把统一的尺子：在固定的像素预算 $N$ 下，不同的光学投影 $T$ 到底保留了多少关于光场（以及深度）的信息？哪种设计在什么任务下更好？

### 核心想法和方法

第一步，把相机写成线性算子。光场 $x$ 离散化成向量，$T$ 每一行是一个像素对光线的积分权重，元素非负且不超过 1（固定最大曝光，保证噪声条件可比），噪声 $n \sim \mathcal{N}(0,\eta^2 I)$。$T$ 的行数远少于列数，所以必须依赖先验。

第二步，提出光场先验。漫反射场景里，同一个物点在不同视角下颜色相同，光场呈现斜线条纹，斜率等于深度倒数。给定斜率场 $S$（每个光场元素处的斜率），先验是一个有向高斯：

$$
x^\top \Psi_S^{-1} x = \sum_i \frac{1}{\sigma_s}\,|g_{S(i),i}^\top x|^2 + \frac{1}{\sigma_0}\,|g_{0,i}^\top x|^2
$$

其中 $g_{s,i}$ 是在第 $i$ 个元素处沿方向 $s$ 的导数滤波器，$g_{0,i}$ 是空间方向的导数，$\sigma_s \ll \sigma_0$（实际取 $\sigma_s = 0$，即把「沿斜率方向不变」当成硬约束，只对漫反射成立）。再给 $S$ 一个分段平滑的先验，对 $S$ 积分就得到无穷多分量的高斯混合（MOG）。

第三步，后验与评价指标。给定 $S$，后验是高斯：

$$
\Sigma_S^{-1} = \Psi_S^{-1} + \frac{1}{\eta^2} T^\top T,\qquad \mu_S = \frac{1}{\eta^2}\Sigma_S T^\top y
$$

相机得分是期望重建误差：每个分量贡献「均值偏差平方 + 方差迹」，再用 $P(S\mid y)$ 加权求和。$W$ 是对角权重，选择关心光场的哪些部分（全光场或单一行）。实际计算时只在真实斜率场附近取 $K$ 个扰动样本近似积分。这个分解把相机好坏拆成两件事：给定深度时光场能恢复多准（$\Sigma_S$ 小），以及深度本身能否被辨认（$P(S\mid y)$ 是否集中在真值）。

### 关键结果

- 各向同性高斯先验下，误差有闭式，正比于后验协方差 $(T^\top T/\eta^2 + \Psi_0^{-1})^{-1}$ 的对角元之和，最优投影就是 PCA：测低频，即全光相机式的均匀采样（第 5 节）。在图 2(c) 的经验重建里，高斯先验下全光相机误差最低；MOG 先验下双目误差更低，排名随先验翻转（第 3.4 节）。
- 深度辨别力（第 5.2 节，测试光场上平均的真值斜率后验概率 $\langle P(S^0\mid y)\rangle$，1 表示完全辨别）：双目 0.95，离焦测深 0.92（前提是两者物理尺寸相同，即双目基线不超过孔径宽度），编码孔径 0.84，普通透镜 0.74；针孔和波前编码的 $P(S\mid y)$ 对斜率均匀，即完全不含深度信息。
- 全光场重建（图 5(a)，MOG 先验，$\eta = 0.01$，斜率 $-45^\circ$ 到 $45^\circ$）：有深度不连续时双目误差最低；全光相机深度信息更好，但抵不过空间分辨率损失；透镜和编码孔径对深度复杂度最敏感。正文还说平面场景下编码孔径胜过双目，但我从图 5(a) 目测，无不连续那一档双目的柱（约 $1.5\times10^{-3}$）仍低于编码孔径（约 $1.7\times10^{-3}$），图文不一致，见「假设和局限」。
- 单视角全清晰图（图 5(b)）：波前编码的抛物线积分曲线最好。作者又在由 6 个关键点样条参数化的一大族积分曲线里搜索，仍是抛物线最优（第 5.3 节）。
- 视角数（图 6）：高斯先验需要稠密采样，MOG 先验在 2–3 个视角后误差已经很低，远少于奈奎斯特分析要求的视角数（第 5.4 节）。作者注明这个数字取决于深度复杂度和想覆盖的视角范围。
### 假设和局限

- 只做二维光场、只考虑漫反射（$\sigma_s = 0$），不建模像差和衍射。高光、半透明、遮挡复杂的场景下，有向高斯假设会削弱。
- 期望误差只在真实斜率场附近的扰动上近似，所以它衡量的是「局部可辨识性」，不是全局歧义；如果存在远离真值、同样能解释数据的斜率场，指标看不到。
- 测试光场是光线追踪的合成场景，数量和细节（深度范围、噪声变化、高斯先验下的完整评估）放在技术报告里，本文没给。
- 图 5 只有柱状图，正文没有给出具体误差数值，很多排序结论需要读者自己从图上读。两张图的纵轴都不从 0 开始（图 5(a) 大约从 $1.1\times10^{-3}$ 起），柱高差异看起来比实际夸张；针孔、波前编码等柱在图 5(a) 里直接顶出画框。正文「平面场景编码孔径胜过双目」一句在图 5(a) 上看不出来，可能是图或文有误，也可能指的是技术报告里的另一组设置，我无法核实。
- 我认为「双目最好」这个结论依赖像素预算和场景统计的具体设定，作者自己也说全光相机在复杂遮挡下更有优势；不宜当作普适结论。
### 和「SMT / 涌现」课题的关系

- 相机分解的世界模型（问题 4）：这篇几乎就是 $I = \Phi(\theta)L$ 的直接前身。$T$ 就是 $\Phi$，光场就是 $L$，非负、每元素不超过 1 的约束就是物理可实现性。可以直接借用它的「测到的 vs 推断的」分解：$\Sigma_S$ 对应给定世界结构后的残余不确定，$P(S\mid y)$ 对应结构本身是否可辨识。
- 显式 vs 隐式编码（问题 1）：作者没有把深度当作要编码的变量，而是让深度作为混合分量的索引隐式出现在先验里。这正好是一个「几何在先验结构里，而不在表征坐标里」的例子，可以和 SMT 里流形坐标显式化的做法对比。
- 有没有一个 measure（问题 6）：$\langle P(S^0\mid y)\rangle$ 和期望重建误差是两个现成的、对相机和先验都敏感的量，可以当作「几何是否从测量中涌现」的光学版指标。它们衡量的是信息上限，不依赖具体解码器，这和线性探针（依赖读出器）是不同层次的量。
- 玩具光场（问题 3）：读者的 5×5 像素 × 5×5 视角世界可以原样套这个框架。高斯先验下的最优误差只依赖协方差，像素被置换时协方差也跟着同样置换，所以只要协方差是从数据估出来的，性能不变；MOG 先验则把邻接和方向直接写进了有向导数滤波器。这给出一个清楚的对照：打乱像素顺序后，哪些先验还能工作。
- 差异：本文先验是手工设计的，不是学出来的；它回答「最好能做到多好」，不回答「学习系统会学到什么」。
### 可以动手的小实验

1. 在读者的玩具光场（或一个 1D 空间 × 1D 角度的小光场）上实现 $\mu_S$、$\Sigma_S$，对针孔、透镜、双目、全光四种 $T$ 计算期望误差，分别用各向同性高斯先验和真值斜率场下的有向高斯先验。要测的量：两种先验下四种相机的排名。预期：高斯先验下全光最好，有向先验下双目或透镜靠前。若排名不变，说明场景太简单（例如没有深度不连续）或像素预算太宽松。
2. 把像素顺序随机置换后重复实验，但不把置换告诉先验：先验只能从置换后的训练光场里估计（例如估一个协方差），不能预先知道谁挨着谁。要测的量：重建误差和 $\langle P(S^0\mid y)\rangle$。我预期：各向同性高斯（只依赖协方差）可以通过学协方差恢复同样性能，而有向先验在不知道邻接时退化。若置换后仍能用数据估出的协方差找回方向结构，就是「拓扑可以从统计中恢复」的一个正例。
### 阅读指引

先看图 1（各相机在光场里积分哪些光线），这是全文的直觉核心。然后读第 3.1–3.3 节和式 (1)(3)(6)，再读第 4 节式 (7)–(9) 的指标。第 5.1–5.2 节配图 4 是最有物理味道的部分。图 5 和第 5.3 节给出最终排名。第 3.3 节末尾的推断（Inference）段落、第 3.4 节和图 3 可以略读；第 1.1 节相关工作可以跳过。深度推断细节、更多结果和放大的图在技术报告 MIT CSAIL TR 2008-049 里，本文只给摘要。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| light field | 光场 | 本文用 1D 空间 × 1D 方向的二维切片 |
| projection matrix $T$ | 投影矩阵 | 每行对应一个像素的光线积分权重 |
| slope field | 斜率场 | 每个光场元素处的斜率，等于深度倒数 |
| mixture of Gaussians (MOG) | 高斯混合 | 以斜率场为索引的有向高斯混合先验 |
| isotropic Gaussian prior | 各向同性高斯先验 | 对应经典带限假设 |
| expected reconstruction error | 期望重建误差 | 相机评价指标 |
| coded aperture | 编码孔径 | 光圈内的二值掩模 |
| plenoptic camera | 全光相机 | 微透镜阵列多视角 |
| wavefront coding | 波前编码 | 立方相位板，抛物线积分曲线 |
| depth from defocus (DFD) | 离焦测深 | 两个对焦距离 |
| depth discrimination | 深度辨别力 | 平均真值斜率后验概率 |
| slope invariant | 斜率不变 | 对所有深度响应相同 |
| super-resolution | 超分辨率 | 多视角混叠下的恢复 |
| Nyquist limit | 奈奎斯特极限 |  |
| occlusion boundary | 遮挡边界 |  |

## 逐节解读

### 摘要与 §1 引言：为什么需要统一的尺子

作者指出计算成像从三方面改变了相机：传感器记录的不再是最终图像，需要解码；新设计可以提取光场和深度；自然场景先验可以补足测量。传统的 PSF 和傅里叶光学评价覆盖不了这三点。于是他们以光场作为公共底座：每个像素是光场上的一个内积，解码就是光场推断，相机好坏就是「给定先验时能把光场恢复到多准」。为了公平，所有相机共享同一个像素预算 $N$。为了算得动，全文只做二维版本（1D 图像、2D 光场），不建模像差和衍射，作者认为这些仍是线性投影，可以并入投影函数。

§1.1 相关工作只需知道一点：已有的光场采样理论建立在带限信号假设上，广义相机模型假设每个像素大约对应一条光线，因而都不涉及解码。

### §2 光场与相机构型

光场用双平面参数化：光线由它和两条平行线 a、b 的交点 $(a,b)$ 编码，相机孔径放在 a 线上。图 1(a) 是一个有三个物体的「平面世界」，图 1(b) 是对应光场。每一行是视点沿 a 移动时看到的一维图像。漫反射物体在光场里是一条条颜色几乎不变的斜线，斜率对应深度（斜率为深度倒数）。

图 1(c)–(i) 用颜色标出每个像素积分了哪些光线，这是全文最值得细看的图：

- 针孔：每个像素一条光线，相当于切出光场的一行，进光少、噪声大。
- 透镜：沿一条斜条带积分，条带斜率由对焦距离决定；物体斜率与之一致时清晰，否则离焦。
- 双目：两个视角，为保持像素预算，每个视角分辨率减半。
- 全光相机：每个微透镜覆盖 $k$ 个像素，得到 $k$ 个视角，空间分辨率降为 $1/k$（图中 $k=3$）。
- 编码孔径：透镜加二值掩模，离焦模糊按掩模形状，借此推断深度并反卷积。
- 波前编码：立方相位板让同一物点的光线不汇聚，在光场里积分一条抛物线；抛物线对斜率不变，于是各深度的离焦几乎一样，可以不知道深度就去卷积。
### §3 光场的贝叶斯估计

**§3.1 问题设定。** 成像写成 $y = Tx + n$，$n$ 为方差 $\eta^2$ 的独立高斯噪声。$T$ 的元素非负、最大为 1（固定最长曝光），每行元素之和就是该像素收到的光量。问题是：只能取 $N$ 个测量时，哪组投影最利于恢复光场？对角权重 $w$ 可以只关心光场的某一部分，例如波前编码只要中央一行。

**§3.2 经典先验。** 带限假设等价于一个各向同性高斯先验：在频域里协方差对角，高频方差近零。也可以在空间域写成对一组高通滤波响应的二次惩罚（式 2）。重尾的稀疏导数先验更现代，但同样是各向同性的，没有利用光场沿视差方向方差远小于空间方向这一事实。

**§3.3 高斯混合光场先验。** 这是本文的核心建模。若已知斜率场 $S$，就用有向高斯：沿局部斜率方向的导数惩罚极重（系数 $1/\sigma_s$，实际取 $\sigma_s=0$），空间方向导数惩罚较轻（式 3）。再给 $S$ 一个分段平滑先验，对 $S$ 积分得到无穷分量的高斯混合（式 4）。注意 $S$ 定义在光场空间，而不是图像或物体空间。后验同样是混合：对每个 $S$，条件后验是高斯，协方差和均值由式 (6) 给出；混合权重 $P(S\mid y)$ 由斜率先验 $P(S)$ 乘以边缘似然 $P(y\mid S)$（「这个 $S$ 能多好地解释 $y$」）再归一化得到（式 5 之后的推导）。

推断上，对 $S$ 积分不可行，所以先估计斜率场的 MAP，再取条件高斯均值 $\mu_S$ 作为光场估计。斜率推断在局部窗口里假设斜率恒定或只有一处跳变，再用 MRF 正则，细节在技术报告。一个容易忽略的点：传统双目只用多视角估深度，这里要求光场同时满足所有视角的投影，所以视角存在混叠时能得到超分辨率。

**§3.4 经验演示。** 图 2(a)(b) 是测试图像和含深度不连续的光场切片，图 2(c) 是各相机、各先验下的 SSD 误差柱状图（四种柱：各向同性高斯、各向同性稀疏、本文光场先验、带通假设，最后一种只适用于全光相机）。读图要点：除全光相机外，每个相机的 MOG 柱都明显低于两种各向同性先验；全光相机的四根柱高度接近。在各向同性先验下全光相机最好，在 MOG 下双目最好（它的 MOG 柱是全图最低的），排名会随先验变化。纵轴量级是 $10^{-3}$，几根柱顶出了画框。图 3 上行是 MOG 重建，中行是估计的斜率场叠在真值上，下行是各向同性高斯重建；斜率估错的地方往往伴随上行的振铃。

### §4 相机评价指标

指标是期望重建误差：在后验 $P(x\mid y;T)$ 下，加权误差 $|W(x-x_0)|^2$ 的期望（式 7）。对单个高斯分量，它等于均值到真值的距离平方加上加权方差的迹（式 8）；对混合，按 $P(S\mid y)$ 加权（式 9）。因为积分算不出来，作者用光线追踪生成真值斜率已知的光场，在真值附近取 $K$ 个扰动斜率场做离散平均（式 10），再对一组典型光场求和（式 11）。作者强调这个量只反映光学加先验所含的信息，不掺入具体推断算法的误差。

### §5 投影设计的取舍

**高斯先验。** 误差可以解析算出，结论就是 PCA：测方差最大的方向。先验平移不变，主成分是最低频，于是回到经典结论：低通后在空间和方向两个轴上都采样，也就是全光相机的做法。作者认为这个结论偏保守，因为方向轴比空间轴冗余得多，而二阶统计看不到这种高阶依赖。

**MOG 先验。** 最优投影没有闭式，但式 (9) 把相机质量拆成两件事：每个分量的方差 $\Sigma_S$ 要小（知道深度后光场能恢复多准），$P(S\mid y)$ 要尖锐地集中在真值（深度能否辨认）。

**§5.1 已知深度。** 图 4 每行一个相机，左为投影模型，中为估计光场，右为方差图（各相机同一灰度尺度）。读法：透镜在对焦物体处方差低、离焦处高；波前编码两处都低，因为抛物线覆盖所有斜率；针孔对所有深度一样，但光少、方差高；双目和全光因空间采样少而方差上升。光场中部的遮挡区只有全光相机花了测量，因此它在那里方差最小。作者承认这些结论符合常识，但强调朴素高斯模型推不出来。

**§5.2 深度估计。** 要让不同斜率场产生的投影分布尽可能可区分，一种方式是让它们落在不同子空间：双目要求两半测量互为平移，编码孔径要求某些频率为零且零点位置随深度移动。测得的平均真值后验概率：双目 0.95，编码孔径 0.84，离焦测深 0.92（前提是两者物理尺寸相同，即双目基线不超过孔径宽度；这与 Schechner 和 Kiryati 关于两者等价的预测一致），单个普通透镜 0.74。最后一个数说明单张透镜图也含一些离焦深度线索，这用子空间论证推不出，要靠完整概率里的奥卡姆剃刀效应。针孔和波前编码对斜率不敏感，$P(S\mid y)$ 是均匀的。

**§5.3 光场估计。** 用光线追踪生成的漫反射光场，比较针孔、透镜、双目、离焦测深、全光、编码孔径、波前编码，每个家族内部先优化参数（基线、孔径、对焦距离、掩模码）。设置为斜率在 $-45^\circ$ 到 $45^\circ$，噪声 $\eta=0.01$，场景分无、中等、大量深度不连续三档。图 5 是两张柱状图，只画 MOG 先验的结果（高斯先验的评估放在技术报告里），每个相机三根柱对应三档深度复杂度，纵轴为期望误差（量级 $10^{-3}$）。读图时注意纵轴不从 0 开始，针孔、波前编码（图 a）等柱直接顶出画框。

- 图 5(a) 全光场：有不连续时双目最低；全光的深度信息更好但赔掉太多空间分辨率，而且它的误差几乎不随深度复杂度上升；正文说平面场景里编码孔径超过双目，理由是空间分辨率翻倍、不规则采样能避开离焦带来的高频损失。但图上无不连续那一档仍是双目的柱更低，图文对不上，读者可以留意；透镜和编码孔径对深度复杂度最敏感；离焦测深的深度辨别接近双目，但大孔径模糊高频，总误差略高。这个排名和图 2(c) 一致，只是图 2(c) 还混入了推断误差。
- 图 5(b) 单视角：针孔不是最好，大孔径多收光更划算。波前编码虽然完全不测深度、全光场任务上很差，却在单行恢复上胜过所有相机。为了验证，作者在用 6 个关键点样条参数化的一大族积分曲线里搜索，包括斜率敏感和斜率不变两类，抛物线仍然最优，这与运动不变摄影中抛物线积分最优的分析相呼应。
**§5.4 全光采样需要几个视角。** 固定每个视角 $N$ 像素，问需要多少视角。图 6 横轴为视角数，纵轴为期望误差：高斯先验的曲线下降缓慢，需要稠密采样；MOG 曲线在 2 到 3 个视角后就很低；图上另标出奈奎斯特分析要求的视角数，明显更多。作者提醒他们的方向轴采样是带混叠的，这和原有采样理论先在方向轴上模糊的做法略有不同。

### §6 讨论

作者总结：所有相机都可写成光线到像素的线性映射，解读测量就是贝叶斯反演；合适的光场先验是解码成功的关键，能显著降低采样需求；对漫反射场景，单视角最优是波前编码，全光场最优是双目。他们承认为了覆盖所有设计而简化了光学和解码，定位是比较设计家族，而不是像 Zemax 那样比较细微差异。最后提出一个方向：在物理约束下搜索使光场推断最优的线性投影，尽管得分对物理参数高度非凸。我认为这正是后来端到端光学设计的雏形。
