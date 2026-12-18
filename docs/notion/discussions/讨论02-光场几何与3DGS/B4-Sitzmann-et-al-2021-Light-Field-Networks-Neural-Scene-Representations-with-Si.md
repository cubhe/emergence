# B4｜Sitzmann et al. 2021｜Light Field Networks: Neural Scene Representations with Single-Evaluation Rendering｜光场网络如何从颜色变化中读出深度

> Notion 原页：https://www.notion.so/43951f3253a981c49bafcb574781b0c7

> 🧭 **作者与谱系**：Vincent Sitzmann 与 Semon Rezchikov 同等贡献，写作时 Sitzmann 在 MIT CSAIL（Tenenbaum、Freeman、Durand 组做博士后），Rezchikov 是哥伦比亚大学的数学家；Freeman 和 Durand 是计算摄影与光场方向的老将，Tenenbaum 代表「逆图形学 / 世界模型」的认知科学一脉。Sitzmann 此前做 SRN、SIREN、MetaSDF，这篇是他把「神经场 + 超网络先验」从三维坐标搬到光线空间的一步。
> **学术脉络**：它一头接经典光场（Levoy & Hanrahan、Gortler 的 Lumigraph，以及同为 Durand 合作的 Levin, Freeman & Durand 2008（E01）、Levin & Durand 2010（E02）），一头接 NeRF、SRN 这类三维结构的神经场景表征，主张不做光线行进、只用一次网络求值也能表示场景，并且几何藏在光场的导数里。后来不经三维中间量、直接由相机光线查询颜色的新视角合成路线（例如讨论 02 第 3 节提到的 LVSM）与它思路相近。在讨论 02 里，它是「只拟合颜色，能否从响应里读出深度」那条线的直接前人；和 Miyato et al. 2022（A08）对照看：A08 显式学转移算子，LFN 把视角变化交给网络的输入坐标，几何只能经导数间接读出。
>
> **引用数量**：481 次（OpenAlex，2026-12）
>

**原文**：Vincent Sitzmann, Semon Rezchikov, William T. Freeman, Joshua B. Tenenbaum, Frédo Durand, *Light Field Networks: Neural Scene Representations with Single-Evaluation Rendering*, NeurIPS 2021。[arXiv](https://arxiv.org/abs/2106.02634v2)

**形式**：中文解读 + 逐节讲解，PDF 共 7 页。原文不是开放许可（arXiv 非独占分发许可；NeurIPS 2021 论文集页面未标注任何开放许可），所以不收原文译文，读原文请点上面的链接。

> 📎 *pdf: `sitzmann-2021-light-field-networks.pdf`* （Notion 附件，未随仓库导出）

## 解读

### 一句话结论

这篇把场景表示成一个从「光线」直接映到「颜色」的网络（光场网络，LFN），渲染每条光线只需一次前向计算，不做光线行进。几何没有显式存储，但对朗伯场景可以用颜色对两条参考线坐标的导数之比算出深度（命题 1）。多视角一致性不是结构保证的，而是靠在许多场景上学到的先验；在 ShapeNet 单图重建上它平均优于 SRN 和 DVR（表 1），深度只在高置信光线上评估（图 7），证据对「表示能工作」够强，对「网络内部有几何」几乎不构成证据。

### 这篇在回答什么问题

NeRF、SRN 这类方法把场景存成三维坐标的函数，渲染时每条光线要查询几十到几百次（表 2：SRN 11 次、pixelNeRF 192 次）。作者问：能不能跳过三维，直接存四维光场，让渲染变成查表式的一次求值？随之而来两个问题。第一，任意一个四维函数一般不是任何三维场景的光场，多视角一致性从哪里来？第二，只存外观，几何还在不在、怎么取出来？

### 核心想法和方法

**1. 用 Plücker 坐标表示光线。** 一条过点 $p$、单位方向为 $d$ 的光线写成

$$
r = (d,\ m),\quad m = p \times d,\quad d \in S^2,\ p \in \mathbb{R}^3.
$$

$m$ 与 $p$ 在线上的位置无关，所以六个数唯一确定一条有向直线；它们满足 $d\cdot m=0$、$\lVert d\rVert=1$，落在一个四维曲面上。好处是 360 度无奇点，也不要求场景有界，这是传统双平面参数化做不到的（§4.1）。LFN 就是一个 MLP $\Phi_\phi: r \mapsto c(r)$。

**2. 从导数读深度（§4.2，命题 1）。** 对任意光线，取它上面两点，各过一点画一条与它不平行的平行直线 $a(s)$、$b(t)$，两线间距 $D$。连接 $a(s)$ 与 $b(t)$ 的光线构成一张二维切片 $c(s,t)$，即极平面图（EPI）。朗伯场景中，所有穿过同一表面点的光线颜色相同，在 EPI 里是一条直线，斜率由该点深度决定。于是沿光线从 $a(s)$ 到表面点的距离为

$$
d(r) = D\,\frac{\partial_t c}{\partial_s c + \partial_t c}.
$$

这里 $c$ 是颜色，$\partial_s c$、$\partial_t c$ 由网络的自动微分解析求出。分母为零（纹理平坦）或处在遮挡切线附近时公式失效，作者在小邻域内采样多条光线，梯度方差大就判为无效，所以只得到稀疏深度。

**3. 用超网络学一个光场先验（§4.3）。** 每个场景一个隐变量 $z_i\in\mathbb{R}^{256}$，超网络 $\Psi$ 把 $z_i$ 映成 LFN 的约 40 万个权重。训练目标是

$$
\min_{\{z_i\},\psi}\ \sum_i\sum_j \big\lVert \Theta_{E_j,K_j}\big(\Psi_\psi(z_i)\big) - I_j \big\rVert_2^2 + \lambda_{\mathrm{lat}}\lVert z_i\rVert_2^2 ,
$$

$\Theta_{E,K}$ 是按相机外参 $E$、内参 $K$ 逐像素求值的渲染算子，$I_j$ 是观测图像。测试时冻结 $\Psi$，只对一张新图像优化 $z$（自解码，无编码器）。作者的论点是：多视角一致的光场只占四维函数空间里很小的一部分，先验把解约束在那附近。

### 关键结果

- **类别无关的单图重建（表 1）。** 13 个 ShapeNet 类上训练一个模型，平均 PSNR：LFN 24.95 dB，SRN 23.28 dB，DVR 22.70 dB；SSIM 0.870 / 0.849 / 0.860。显示器类 LFN（20.64）低于 DVR（20.86），电话类 LFN（22.21）低于 DVR（24.18）。
- **局部条件化更强（图 6）。** pixelNeRF 在多类上 26.80 dB，比 LFN 高约 2 dB；单类（车、椅平均）23.45 对 22.34。
- **渲染成本（表 2，补充表 1）。** 256×256 图像 LFN 2.1 ms，SRN 120 ms，pixelNeRF 30e3 ms；一个 LFN 约 1.6 MB，同分辨率六面 Lumigraph 要 146 MB（§5）。
- **深度（图 7）。** 有效光线上的平均 L1 深度误差，车 0.059、椅 0.130，SRN 为 0.071、0.20；原文未给单位，且作者承认只评估高置信光线对 LFN 有利。
- **先验随数据量增长（补充表 3、4）。** 单图重建 PSNR 随训练实例数从 1 到全部单调上升（车 16.21→23.56）；每把椅子只给 5 个视角时，新视角 PSNR 从 10 个实例的 15.88 升到全部 4.5k 的 22.15。
- **没有先验就不一致（补充图 2）。** 单独拟合真实的 Fern 场景，训练视图几乎完美复现，中间视角接近随机图像。
### 假设和局限

- 深度公式只对朗伯表面、有纹理梯度、非遮挡切线的光线成立。镜面、平坦区和遮挡边界是盲区，恰好是几何最难的地方。
- 每条有向光线只存一个颜色，相机不能放进物体之间（作者在局限中承认）。
- 多视角一致性完全来自数据先验，只在简单物体和合成房间上展示；补充图 2 说明在真实场景上不借先验、单独拟合时，中间视角就不一致。
- 深度评估只覆盖网络自信的光线，没有报告覆盖率，也没有和专门的多视图立体方法比。
- 我认为最薄弱的是「LFN 编码了几何」这一表述：论文证明的是拟合好的光场在导数里蕴含几何，这对任何正确的光场都成立，并没有检查 $z$ 或隐藏层里有没有可读的深度变量。
### 和「SMT / 涌现」课题的关系

**它在讨论 02 里承担的问题。** 讨论第 2 节问「深度到底在哪里」，给出 $d=-\partial_u L/\partial_x L$ 并提醒：能从响应读出几何，不等于模型内部有深度通道。第 4.2 节又把这条读出路线当作比较光场网络和 3DGS 的共同接口，引了本文。本文正是这句话的实例：命题 1 是把讨论里的一维公式推广到任意 360 度光线的版本，而论文的所有几何证据都停在「输出的导数」这一层，没有任何内部探针或干预。所以它支持「行为层面可观测的几何」，不回答「网络用没用几何」。

**对位移实验的意义。** 在 LFN 里，视角变化不是被编码出来的，而是作为输入坐标直接交给网络；「哪条光线挨着哪条」也由 Plücker 坐标白送。按「what / where」的分法，where 在这里不需要涌现，what 全压在一个 256 维 $z$ 里，没有任何保证说 $z$ 把形状和纹理分开，也没有测试跨纹理互换。它补不上「where 能否跨内容复用」这个缺口；它提供的是一个反面基线：坐标给定时，位移等于视差这件事由导数自动满足，任何声称「位移表征涌现」的模型都应先和这个基线比。

**和光场设定的对接。** 读者的 5×5 像素 × 5×5 视角世界就是离散的双平面光场，命题 1 在那里退化成相邻视角之间的视差除以纹理梯度。补充表 4 的设计（每个物体只给 5 个视角，看一致性是否随实例数涌现）可以几乎原样搬到玩具世界，用来区分「几何来自单个场景的拟合」还是「来自跨场景的先验」。Levin & Durand 2010（E02）用手写的维度差先验做同样的事，本文换成学出来的先验；Levin, Freeman & Durand 2008（E01）把相机看成光场上的投影，与 $I=\Phi(\theta)L$ 一致，LFN 的渲染算子 $\Theta_{E,K}$ 就是最简单的投影：逐像素取一条光线。

**作为 measure 的候选。** 命题 1 是一种非线性、需要导数的读出，和「线性可读出」不同。可以把「从 $z$ 线性读出深度」与「从输出导数读出深度」并列报告，二者分离时恰好说明几何只在行为里、不在表征里。

### 可以动手的小实验

**实验 1：玩具光场上的导数深度与先验。** 输入：在 5×5×5×5 光场里生成两层朗伯平面（前景、背景各一张随机纹理，视差分别为 1 和 0 像素/视角）。对每个场景拟合一个坐标 MLP $L(x,y,u,v)$，用自动微分算 $-\partial_u L/\partial_x L$；同时用原始离散数据的有限差分做基线。测：有纹理像素上的视差误差、平坦像素上的无效率、在非整数视角 $u=0.5$ 处与真值的 PSNR。预期：训练视角处导数视差接近真值，中间视角在单场景拟合时会退化（对应 Fern）。若单场景拟合中间视角也很好，说明 MLP 的平滑偏置本身已带来一致性，先验的作用要重估。

**实验 2：先验涌现与坐标打乱。** 用同样的玩具场景训练一个自解码 LFN（共享超网络，每场景一个 $z$），实例数取 1、10、100、1000，每个场景只给 5 个视角。测留出视角 PSNR 和导数视差误差，再训练线性探针从 $z$ 读视差。对照组把每个场景的视角坐标 $(u,v)$ 随机重新分配（像素内容不变）。预期：正常组随实例数上升，打乱组停在低位；若探针能从 $z$ 读视差而打乱组不能，说明可读几何依赖坐标被正确告知，这直接回答「不告诉你谁挨着谁」时 LFN 式表示还剩什么。

### 阅读指引

先看 §4.2 和图 2（EPI 里一条直线对应一个表面点），再看补充材料第 1 节的命题 1 证明，只有一页，用相似三角形推出。然后看 §4.3 的式 (11)(12) 和表 1、图 6、图 7。§2 相关工作和 §4.1 的渲染公式可以快读。补充第 3 节的表 3、表 4 和 Fern 过拟合是判断「一致性从哪来」的关键，不要跳过。补充第 2 节是超参数与数据集细节，复现时再看。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| light field | 光场 | 每条有向光线上的辐射亮度，这里是四维 |
| Light Field Network (LFN) | 光场网络 | 本文提出的光线到颜色的 MLP |
| Plücker coordinates | Plücker 坐标 | 用方向和矩 $(d, m)$ 表示直线的六维坐标 |
| moment | 矩 | $m=p\times d$，与线上取点无关 |
| neural field | 神经场 | 用网络表示的坐标函数，也叫隐式表示 |
| 3D-structured representation | 三维结构表征 | NeRF、SRN 这类在三维空间参数化的表示 |
| ray marching / sphere tracing | 光线行进 / 球面追踪 | 沿光线多次查询网络找表面 |
| volumetric rendering | 体渲染 | 沿光线做 alpha 合成 |
| multi-view consistency | 多视角一致性 | 不同视角看到的是同一个三维场景 |
| Epipolar Plane Image (EPI) | 极平面图 | 光场的二维切片，表面点对应直线 |
| two-plane parameterization | 双平面参数化 | 用两张平面上的交点坐标表示光线 |
| Lambertian | 朗伯 | 各方向颜色相同的表面 |
| tangent ray | 切线光线 | 擦过物体边缘的光线，颜色在此跳变 |
| disocclusion | 去遮挡 | 被挡住的背景重新露出 |
| sparse depth map | 稀疏深度图 | 只在可信光线上给出的深度 |
| hypernetwork | 超网络 | 输出另一个网络权重的网络 |
| auto-decoder | 自解码器 | 无编码器，测试时直接优化隐变量 |
| meta-learning | 元学习 | 在多场景上学先验，以便少样本拟合 |
| global / local conditioning | 全局 / 局部条件化 | 整个场景一个隐变量 / 逐像素特征 |
| single-shot reconstruction | 单图重建 | 只给一张图推断整个场景 |
| PSNR / SSIM | 峰值信噪比 / 结构相似度 | 图像质量指标 |
| Lumigraph | Lumigraph | Gortler 等的经典光场表示，保留英文 |

## 逐节解读

### 摘要：主张有四层

作者提出光场网络：用一个网络把 360 度、四维的光场参数化，同时承载外观和几何。四层主张依次是：渲染一条光线只需一次求值；在简单场景上借元学习得到先验，单张图像即可重建多视角一致的光场；存储比 Lumigraph 低两个数量级；借助解析可微性和新的光线参数化，可以提取稀疏深度。读的时候注意，「承载几何」的证据只来自最后一层。

### §1 引言：问题出在渲染成本

- **背景。** 神经隐式表示把三维坐标映到局部属性，可微渲染让它只靠二维图像就能学，超网络或梯度元学习让它能学一类场景的分布。代价是渲染：每条光线要找表面，需要几十到几百次网络查询，一张 256×256 图像要几十秒。
- **本文的做法。** 直接把有向光线映到它看到的颜色，不在三维里找表面。作者声称渲染快三个数量级，几何藏在导数里。
- **代价被提前说明。** 三维结构的表示天然多视角一致，光线空间没有这个保证，多出来的自由度允许看同一点的光线换颜色。作者用学先验来补，并在「范围」一段把方法限定在单个物体和简单房间。
### §2 相关工作：两条线在这里汇合

- **神经场景表示。** 无三维结构的模型数据效率差；体素网格分辨率上不去；神经场靠可微渲染学，靠全局先验或局部特征做少样本重建。已有的加速工作要么不能泛化，要么不减训练成本。
- **光场。** 从 Adelson 的全光函数到 Levoy、Gortler 的四维光场，光场渲染就是取一个二维切片，但存储贵，双平面参数化难以覆盖 360 度。重建方面有手工先验（傅里叶、shearlet 稀疏，引用了 Levin & Durand 2010（E02））和 CNN 补全，都限于正面视角。作者要的是能推断整个场景的光场表示。
### §3 背景：三维结构表示的两件套

形式化地写出对照对象：一个三维坐标函数 $\Phi_{3D}:\mathbb{R}^3\to\mathbb{R}^n$，加一个可微渲染器 $m(r,\Phi_{3D})=c(r)$。渲染器分球面追踪和体渲染两类，都要沿光线多次求值，训练时还要穿过渲染器反传，所以训练和测试都慢。这一节的作用是给后面的「一次求值」立靶子。

### §4 光场网络表示

开头给出定义 $\Phi_\phi:\mathcal{L}\to\mathbb{R}^3$，$\mathcal{L}$ 是有向光线构成的四维空间。光场完整描述静态、固定光照、无遮挡空间中的光的流动，显式存的只有外观，但导数里含几何，引用了经典 EPI 和光场深度工作。

#### §4.1 360 度光场的隐式参数化

- **为什么能用六维。** 传统方法受存储所限只能用最小的四维参数化；神经场是连续函数，可以挑数学上方便的坐标。Plücker 坐标 $(d, p\times d)$ 是六个数，实际落在四维曲面上，对所有方向一视同仁。直观上，光线和原点张成一个平面，$m$ 是它的法向，长度是光线到原点的距离。
- **与其他参数化比较。** 正面双平面和柱面不能覆盖 360 度；立方体六面拼接不连续；双球面要求场景有界。
- **渲染。** 式 (5) 由像素坐标、内参逆矩阵和旋转算出方向，再与相机中心叉乘得到矩，整幅图就是逐像素求值一次。
- **容易误解。** 六维输入不意味着网络学到了光线的几何约束，约束 $d\cdot m=0$ 只体现在输入分布上。
#### §4.2 光场网络的几何

- **局部双平面。** 在给定光线上取两点，各画一条与光线不平行的平行线，参数分别是 $s$、$t$，两线距离 $D$。连接两线上的点得到一族光线，这样在任一光线附近都能把 LFN 当成传统双平面光场用。
- **EPI 的读法。** 图 2 左边是三维场景，中间是包含该光线的二维切面，右边是切面上全部光线的颜色图。物体表面一点对应 EPI 中一条颜色恒定的线段，线段在切线光线处终止，之后颜色变成被露出的背景。线段斜率由深度决定，因为不同深度视差不同。
- **命题 1。** 朗伯场景中深度 $d=D\,\partial_t c/(\partial_s c+\partial_t c)$，证明放在补充材料。梯度为零、或处在切线光线附近时无效；实现上在邻域内多采样几条光线，梯度方差大就丢弃。
- **作者的一句强论断。** 因为能从任意视角取 EPI，作者说 LFN 编码了完整三维几何，并类比为渲染所有视角再做多视图立体。注意这对任何正确的光场都成立，说的是光场本身，不是网络内部。
#### §4.3 用条件化光场网络做元学习

- **数据。** $N$ 个场景，每个有 $K$ 张带内外参的图像；每个场景由一组 LFN 权重完全描述。
- **一致性的来源。** 一般的四维函数不是三维场景的光场。三维方法靠光线行进强制一致，本文改为学一个集中在一致光场流形附近的先验。
- **框架。** 每个场景一个隐变量，超网络把它映成 LFN 权重；用自解码而非编码器求隐变量，隐变量有零均值、对角协方差的高斯先验。式 (11) 联合优化所有隐变量和超网络，式 (12) 在测试时只优化新场景的隐变量。作者明说不主张这种元学习方式最优。
- **全局与局部条件化。** 局部条件化（如 pixelNeRF）学的是图块从别的角度看起来怎样，测试时要带着上下文图像，表示不紧凑；全局条件化先推断一个和视图数无关的表示再丢掉观测。局部方法因卷积平移等变而泛化更好，在光场里怎么做局部条件化留作未来工作。
### §5 实验

- **设置。** LFN 是 6 层 ReLU MLP，超网络 3 层，都带层归一化，ADAM，步长 $10^{-4}$。
- **单物体与房间（图 3）。** 在 ShapeNet 车（每辆 50 个视角）和简单房间上拟合，展示 360 度新视角、横竖两个方向的 EPI 和稀疏深度。房间是从训练集重建的，不是测试推断。
- **多类单图重建（图 4、表 1）。** 沿用 Kato 等的评测协议，13 类一个模型，平均比 DVR、SRN 高 1 dB 以上，13 类里有 2 类不如 DVR；DVR 还额外用了前景掩码。
- **单类单图重建（图 5）。** 椅子 PSNR 22.26 低于 SRN 的 22.89，SSIM 0.90 高于 0.89；车 22.42 对 22.25，SSIM 持平。作者把单类比多类差归因于数据少导致的不一致。
- **与 pixelNeRF 比较（图 6）。** LFN 单类低约 1 dB、多类低约 2 dB，部分样本会认错物体类别。
- **成本（表 2）。** 每条光线求值次数 1 / 11 / 192，256×256 图像耗时 2.1 ms / 120 ms / 30 s。约 40 万参数，1.6 MB。
- **几何评估（图 7）。** 对单类重建的每个样本取四个视角的稀疏深度，反投影成点云，与 SRN 比有效深度上的平均 L1 误差。作者自己说明了两点偏向：只比 LFN 自信的深度；这些位置包括遮挡边界，正是 SRN 球面追踪容易出错的地方。
- **局限。** 一条光线一个颜色，相机不能放进遮挡物之间；不如 pixelNeRF；数据少时不一致。
### §6 讨论与结论

重申一次求值渲染和无需光线行进的稀疏深度。未来方向列了三个：与局部条件化结合、非朗伯场景、遮挡空间内的相机。社会影响一段提到少样本新视角合成可能被用于冒充。

### 补充 §1：命题 1 的证明

在 $(s,t)$ 平面上，穿过同一表面点 $p$ 的光线颜色不变，所以梯度 $\nabla c$ 垂直于这族光线的方向，把梯度转 90 度就得到沿这族光线的方向。再用 $p$ 到两条参考线的相似三角形，得到 $\partial_t c/\partial_s c = d/(D-d)$，整理即得命题。后半段说明怎样从一条 Plücker 光线出发构造局部两线：$x=d\times m$ 是光线上离原点最近的点，取一个辅助方向，沿光线前进 $D$ 得到第二条线。证明本身只用到朗伯和非切线两个条件。

### 补充 §2：复现细节

单卡 RTX 6000。LFN 每层 256 单元，层归一化不带仿射参数；超网络隐层 256；隐变量 256 维；$\lambda_{\mathrm{lat}}$ 取 100。房间数据集 10000 个，边长 7，相机只在中央 2×2 区域，物体只在外圈 1.5 的范围内，保证相机不进入被占据的空间，每个房间 30 张图。训练分 64×64 和 128×128 两阶段，约三天。多类实验的自解码约 200 次迭代收敛。超参数靠无结构搜索得到。

### 补充 §3：附加结果

- **更大图像的成本（补充表 1）。** 800×800 时 LFN 20.5 ms，其他方法数据取自 CO3D 的报告。
- **超网络对比拼接条件化（补充表 2）。** 把隐变量拼到输入光线上、用 pixelNeRF 式残差 MLP，13 类平均 PSNR 只有 20.64，比超网络低 4 dB 多。作者指出拼接是超网络的特例，即只输出第一层偏置的线性超网络。
- **训练集规模（补充表 3）。** 实例数 1、10、100、1k、全部，车 16.21→23.56，多类 18.03→24.95，持续上升。
- **分离一致性与物体先验（补充表 4）。** 每把椅子随机给 5 个视角，使表面点大多被看到但光线空间远未被覆盖，在训练椅子的新视角上评估。15.88、16.83、19.12、22.15，对应 10、100、1k、4.5k 个实例，作者说大致按对数增长。这是全文最接近「一致性作为抽象性质被学到」的证据，但评估对象仍是训练集里的椅子。
- **单场景过拟合（补充图 2）。** 加位置编码后拟合 Fern，训练视图几乎完美，中间视角基本随机。作者据此区分两种情形：观测完备时的过拟合，与观测不全时依赖先验的重建；后者才是本文的适用范围。
<details><summary>讨论 01 里的原摘要</summary>

> 📖 **只拟合光线颜色，能读出深度吗？**
> Can a network that maps rays to colors still know 3D shape?
>

**问题与直觉 · Question**　原文 PDF · Paper 2, 4

设想只凭一张汽车照片去看新视角。SRN或NeRF等方法要沿每条相机光线在三维网络里反复查询，作者则让网络直接接收光线本身，一次计算就给出颜色。他们主张这种360度光场仍在其导数中保存几何信息，并且一个从许多场景学到的先验能够弥补任意四维函数缺乏的多视角一致性。

Suppose you want a new view of a car from one photo. Methods such as SRNs or NeRF march along each camera ray and query a 3D network many times. The authors instead let a network take the ray itself and return its color in one evaluation. They claim this 360-degree light field still carries geometry in its derivatives, and that a prior learned across scenes restores the multi-view consistency a free 4D function lacks.

**方法 · Method**　原文 PDF · Paper 4, 7

每条光线用Plücker坐标 r = (d, m) 表示，d是单位方向，m = p × d 是光线上任一点p与方向的叉积。这六个数可以无奇点地覆盖所有有向光线。超网络Ψ把场景潜变量z映射成LFN权重φ。训练时用像素ℓ2误差加惩罚项λ‖z‖²联合拟合z与Ψ，测试时冻结Ψ，只优化z去拟合单张图像。

Each ray is written in Plücker coordinates r = (d, m), with unit direction d and moment m = p × d for any point p on the ray. These six numbers cover all oriented rays without special cases. A hypernetwork Ψ turns a scene latent z into the LFN weights φ. Training jointly fits z and Ψ with a pixel ℓ2 loss plus a penalty λ‖z‖². At test time Ψ is frozen and only z is optimized to fit one image.

**关键证据 · Evidence**　原文 PDF · Paper 8, 9

在ShapeNet最大的13个类别上做单图重建，用一个跨类别模型，LFN的平均PSNR为24.95 dB，SRN为23.28 dB，DVR为22.70 dB，平均SSIM分别为0.870、0.849和0.860，而LFN每条光线只需一次网络计算。这说明它平均优于全局条件化基线，但在显示器和电话类上低于DVR，局部条件化的pixelNeRF则达到26.80 dB。

In single-shot reconstruction on the 13 largest ShapeNet classes, with one model trained across classes, mean PSNR was 24.95 dB for LFNs versus 23.28 dB for SRNs and 22.70 dB for DVR, with mean SSIM of 0.870, 0.849 and 0.860. LFNs needed one network evaluation per ray. This shows an average advantage over globally conditioned baselines. LFNs still trailed DVR on display and phone, and the locally conditioned pixelNeRF scored 26.80 dB.

**再看一步 · A second result**　原文 PDF · Paper 6, 10

按命题1，对朗伯场景（各方向看去颜色相同的表面），光线上的深度为 d = D·∂t c / (∂s c + ∂t c)，c是局部两线参数化中的颜色，D是两条参考线的距离。借助解析导数，LFN稀疏深度的平均L1误差在汽车和椅子上为0.059和0.130，SRN为0.071和0.20，原文未给单位。只评估高置信光线，作者承认这对LFN有利。几何因此需经非线性的导数读出。

Under Proposition 1, for a Lambertian scene, which looks the same color from every direction, depth along a ray is d = D·∂t c / (∂s c + ∂t c), with c the color in a local two-line slice and D the gap between lines. LFN sparse depth had mean L1 error 0.059 for cars and 0.130 for chairs, versus 0.071 and 0.20 for SRNs, units unstated. Only confident rays were scored, which the authors note favors LFNs. Shape is thus reachable through a nonlinear derivative readout.

**结论边界 · Limits**　原文 PDF · Paper 18–19

四维光场未必对应任何三维场景。把一个LFN拟合到真实Fern场景的全部视图，训练图像几乎完美复现，中间视角却近乎随机。因此留出视角的高PSNR也可能来自习得的类别先验，并不需要内部三维模型。每把椅子仅5个视角的实验只部分排除这一点，随实例数从10增至全部4.5k，PSNR由15.88 dB升到22.15 dB。

A 4D light field need not come from any 3D scene. Fitting one LFN to all views of the real Fern scene reproduced training images almost perfectly, yet intermediate views were nearly random. High held-out PSNR could thus also come from a learned category prior without any internal 3D model. A five-view chair test only partly addresses this, with PSNR rising from 15.88 dB to 22.15 dB as instances grew from 10 to all 4.5k.

**实验设想 · Proposed test**

我们提议操纵几何与纹理是否共变，用ShapeNet渲染重训LFN，让每个形状搭配多种随机朗伯纹理。对照组为相同的LFN，z同为256维，λlat与200次自解码迭代不变，但沿用原始形状纹理配对。指标为由z线性预测命题1深度的留出集R²，以及交换该探针子空间后的深度L1变化。若交换后深度随供体定向变化，支持模型用到了这部分信息。若读出成功但交换无效，仍需排除干预选错子空间。

We vary whether shape and texture covary, training the LFN on ShapeNet renders where each shape gets several random Lambertian textures. The control is an identical LFN, with the same 256-dimensional z, λlat and 200 auto-decoding iterations, on original pairings. Metrics are held-out linear-probe R² for Proposition 1 depth from z, and the depth L1 shift after swapping that subspace. If depth follows the donor, this supports use of that subspace. A null result could also reflect a poorly targeted intervention.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

</details>
