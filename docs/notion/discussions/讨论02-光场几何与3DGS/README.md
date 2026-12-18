# 💭 讨论 02｜光场、几何与 3DGS：预测视角时，深度在哪里？

> Notion 原页：https://www.notion.so/43951f3253a981549b3bfdc7bbd01572

> 🔬 **先确认模型能做什么，再问它怎么做到。**
> 给两个模型同一对房间照片，它们都能画出从门口看到的书桌。一个可能已经形成了可复用的场景状态，另一个可能在收到目标相机后才逐块寻找对应。再把前一个模型的一部分特征接到后一个模型上，即使图像仍然清楚，接口本身学会了多少工作？
>
> Two models can render the same view while distributing the computation differently. What evidence would justify saying that they rely on the same representation?
>

**从讨论 01 的信息下界走向视觉实验。**同一个内部状态面对哪些新相机，才必须保留视差和遮挡信息？这里保留光场、3DGS、镜面与真实房间的实验。通用的表征推导、模型拼接和反例见 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../讨论01-隐式表征如何涌现/README.md)

### 1　四篇怎么读 · Reading route

| 阅读对象 | 模型拿到什么 | 最需要排除的解释 |
|---|---|---|
| 01　LVSM | 多视图和相机射线 | 目标相机到来后才匹配源图 |
| 02　pixelSplat | 多视图、相机和高斯渲染结构 | 架构已经指定三维基元 |
| 03　SNAP | 改变解码器与训练目标 | 读出位置改变，几何计算仍存在 |
| B4　Light Field Networks | 以射线为输入，预测颜色 | 从函数导数读出深度，内部未必有深度变量 |

先从 B4 的光场导数入手，再对比 LVSM 和 pixelSplat。用 SNAP 追问编码器要承担多少计算。相机射线提供了几何知识，解释涌现时应记入输入条件。

### 2　双目里的深度到底在哪里？ · Where does depth live?

若使用平行校正、焦距相同的针孔相机，在可见且匹配正确的点上，水平视差满足 $d=fB/Z$。焦距 $f$ 以像素计，基线 $B$ 已知。在匹配代价上优化 $d$，事后才换成深度 $Z$，属于变量重参数化。更强的情况是只拟合颜色随视点的变化。

$$
L(x,u)=T(x-u d),\qquad d=-\frac{\partial_u L}{\partial_x L}.
$$

这里 $u$ 是按基线归一化的视点，$d$ 在局部固定，坐标方向决定符号。只有纹理梯度非零、局部亮度一致时，导数比才给出视差。它刻画的是模型输出对视点的响应。能从响应读出几何，并不能说明模型内部有一个深度通道。

With calibrated stereo, disparity and depth are known reparameterizations. A stronger example fits only ray colors. On a locally translating textured patch, a derivative ratio recovers disparity from the fitted function. It does not identify which internal variables the network used.

### 3　先训练一个会做事的模型，再解释它 · Start from behavior

> 💬 **这次讨论提出了两个可以合起来做的问题。**
> 第一，先让一个有能力处理真实场景的模型自由学习。只有当我们确认它在做什么之后，再决定用哪种机制解释它。第二，同一个世界经过两条很不一样的学习路径，会不会留下某种共同结构？
>
> What can a model do before we prescribe an internal representation? Which parts of that ability survive a change of architecture or sensing modality?
>

#### 3.1　用一个模型解释另一个模型，需要什么证据？

让一个模型看真人拍摄的房间，再预测相机向右移动后的照片。训练阶段不要求它输出深度、稀疏码、傅里叶系数或某种确定的变换矩阵。相机运动信息是否已知要单列，给定相机射线本身已经提供了几何知识。

模型训练完成后先冻结。观察它怎样处理近处和远处的物体，哪里开始遮挡，什么时候会把反射当成另一个物体。再请一个简单理论去预测这个模型下一次会在哪里成功、在哪里犯错。**二者共享一个成功案例，解释力很弱。如果同一条规律还能提前预测一组有选择性的错误和干预效应，解释力就强得多。**

例如，一个局部相位外推模型和一个学到表面对应关系的模型，在纹理平移时都可能预测准确。切换到周期条纹、边缘刚刚显露和方向反转，两个解释给出的误差位置与误差方向就可能分开。可以用前一半场景选择理论，在后一半场景检验事先写下的预测。若两者都解释不了黑盒的行为，就保留差异。

A small model earns its role as an explanation by predicting the larger system’s selective errors and responses to interventions on new scenes. Agreement on easy images alone leaves multiple mechanisms viable.

#### 3.2　几何是提前存好的，还是有人问了才算？

训练时要求输出新视角，对中间计算至少留下三种可能。

| 候选机制 | 先观察什么 | 什么结果会让它受质疑 |
|---|---|---|
| 提前形成共享场景状态 | 给出目标相机之前，同一份冻结状态能否支持许多尚未指定的视角 | 很多查询都需要重新访问源图，或者读出只对固定查询有效 |
| 收到目标视角后才建立对应 | 保存同一组源图，只换目标相机，追踪何时出现针对特定遮挡边界的信号 | 目标相机给出前的同一局部干预已经稳定改变多个目标视角中同一表面的投影 |
| 借助类别与外观捷径 | 相同正面外观但不同侧面结构的场景中，预测是否稳定偏向常见形状 | 换上陌生纹理或反常几何后，仍准确利用微弱且正确的多视角证据 |

同一模型可以混用这些策略。不能从某一层线性探针失败直接推出几何缺失。还要检查探针容量、特征采样位置，以及后续层是否临时计算了某个变量。

[LVSM · ICLR 2025](https://arxiv.org/abs/2410.17242) 提供编码器–解码器和仅解码器两种结构。前者可以缓存源图的场景表示，后者让输入和目标视图一起参与计算。二者都使用相机射线。它们适合提出差异假说。要把差异归因于某一个设计，还得自己训练匹配的对照组。

[Less Decoder is More Encoder · 2026 预印本](https://arxiv.org/abs/2610.03717) 研究了新视角合成中空间解码能力与学习目标如何影响几何迁移。由此得到一个实验提醒，只在编码器出口找几何可能会错过解码阶段发生的计算。

A scene representation can be cached before the target camera is known, or computed selectively after the query arrives. Test where observations are available, what the frozen state supports, and whether the same edit affects the same surface across queries.

#### 3.3　这时再把 SMT 放回来

冻结黑盒，采集同一场景不同视角、不同光照、不同局部内容在各层的激活。用相同维数和样本量比较三种读出。第一种直接读原始激活，第二种先做 PCA 或随机投影，第三种在激活上学稀疏字典和谱坐标。只用训练场景估计变换与邻接规则，到新场景全部冻结。

若 SMT 让位移更容易线性读出，可说它提供了一个有用的分析坐标系。若要进一步说黑盒使用了这一结构，需要把候选变化映回原模型，测试它是否引起特定、可逆的行为改变，并排除随机同范数扰动。谱降维通常没有唯一逆。映回去的方法本身也要有独立验证。

**一个很容易漏掉的对照。** 若分析者用真实相机位姿来建邻接图，最后当然更容易画出几何。要同时比较由冻结激活建图、由外部位姿建图，以及保留度数但打乱连接的图。只有外部图取得好结果时，几何可能由分析过程引入。

Use SMT first as an analysis of a frozen network. Compare it with matched baselines. If camera labels define the graph, the analysis itself can introduce geometry. A more readable coordinate system alone does not establish the network’s internal mechanism.

### 4　两种表征会发现同一个几何吗？ · What could be shared?

光场描述从不同位置和方向收到的光，3D Gaussian Splatting 用空间中的高斯基元和渲染规则表示场景。同一批 RGB 多视图既能用于拟合光场，也能用于训练 3DGS。这个比较首先检验**跨表征**一致性。如果让另一路只接收独立测得的距离、点云或触觉，再检验迁移，才进一步检验**跨感知模态**的一致性。

#### 4.1　“同一个集合”可以有一个严格的定义

给定观察历史 $h$，让 $q$ 表示一个可执行的查询，例如下一次相机位置，$Y$ 表示将实际观测的结果。对一组允许的查询 $\mathcal Q$，定义

$$
h_1\sim_{\mathcal Q}h_2\quad\Longleftrightarrow\quad
p(Y\mid h_1,q)=p(Y\mid h_2,q)\quad\text{对每个 }q\in\mathcal Q.
$$

把所有无法靠这些查询分开的历史放成一类，就得到预测等价类的集合。两个模型内部可以一个是几千个 token，另一个是几十万个高斯。只要它们保留了相同的可区分关系，就有可能给同一组等价类不同的坐标。这延伸了 [G01｜Shalizi & Crutchfield 2001｜Computational Mechanics: Pattern and Prediction, Structure and Simplicity｜计算力学：模式与预测、结构与简约性](../../papers/G-预测冗余与抽象理论/G01-Shalizi-Crutchfield-2001.md) 关于预测状态的思想。这里加入了可选择的相机查询，是本讨论的建模选择。

**集合和几何之间还差一步。** 任意置换标签都能保留等价类。要谈几何，还要说明什么叫相邻，以及同一种移动能否在两套表示下以兼容的方式组合。若只关心几何，可以把 $Y$ 选成固定表面在新照片中的位置与可见性。若把 $Y$ 选成整张 RGB，表面颜色也会影响分组。必须说明观察者选择了哪一种判别标准。

There are three distinct claims. Two models may distinguish the same cases, preserve similar neighborhoods, or support compatible transformations. Each claim needs its own test. Changing the allowed queries changes what the observer can distinguish.

#### 4.2　用相机运动比较，避开不同网络的坐标系

第 2 节的等式还能换个读法。相机横移一点 $du$，像素位置应该跟着移动多少 $dx$，才能继续看到同一块纹理？在局部亮度恒定、表面可见的条件下，

$$
dL=L_x\,dx+L_u\,du=0,\qquad (dx,du)\ \propto\ (d,1).
$$

同一个表面换了纹理，梯度强度可以完全不同。可观测且不退化时，使外观局部不变的移动方向仍由视差决定。实际可以在小窗口内寻找让两幅图匹配的位移，同时报告匹配置信度。对光场网络和 3DGS 都只查询渲染结果，沿同一标定相机轨迹做有限差分，不要求两边的隐藏特征同维，也不依赖光栅器处处可微。

这条读出思路有明确前身，可对照 [Wanner 与 Goldluecke 的光场视差工作](https://publications.lightfield-analysis.net/WG12_cvpr.pdf) 和 [B4｜Sitzmann et al. 2021｜Light Field Networks: Neural Scene Representations with Single-Evaluation Rendering｜光场网络如何从颜色变化中读出深度](B4-Sitzmann-et-al-2021-Light-Field-Networks-Neural-Scene-Representations-with-Si.md)。纹理平坦、重复纹理、遮挡突变与镜面反射要分别分析。普通非平行相机先做局部校正，或直接按标定投影计算对应，不能把一维公式套到任意视角。

**一个会让实验变得平凡的陷阱。** 若两个可微模型在一片连续相机区域上输出完全相同，它们在那里的一阶导数自然也一致。导数相同能证明行为一致，不能证明内部机制相同。要用训练中未观察的相机位置、外观变化和受控干预，再让第三方几何测量裁决。若只在同一批训练图上比较，很容易把共同的拟合目标误认为共同的发现。

#### 4.3　一面镜子可以把两种几何分开

房间里有一面平面镜，镜子上贴着一小块印刷图案，镜中映出远处书架。相机移动时，贴纸的视差对应镜面，书架反射的视差对应镜后的虚像。沿着这条光线，光首先碰到镜面。仅靠特征对应追踪到的深度却可能在镜后。两种回答服务于不同问题。

如果两个模型都把书架稳定地放在镜后，它们可能共同捕捉了可见图样的运动规律。要检验是否还表示镜面，可以给同一块镜子加几个可移除的表面标记，在标记之外评价反射区。用镜框和实测平面定位镜面，不把反射区域的无效测距当成真值。可对照 [Mirror-NeRF](https://arxiv.org/abs/2308.03280) 对镜像虚拟场景的讨论。

A sticker lies on a mirror, while a reflected bookshelf appears behind it. Matching the apparent motion of the shelf and locating the first physical surface are different tasks. Agreement on the former leaves the latter open.

#### 4.4　从相似性到作用相同

[F01｜Huh et al. 2024｜The Platonic Representation Hypothesis｜立场论文：柏拉图表征假说](../../papers/F-立场文章/F01-Huh-et-al-2024.md) 提出不同模型的表征可能趋同。这里可以进一步问，趋同的是颜色、身份、相机姿态、表面次序，还是移动带来的变化？[Kutlu 2026 预印本](https://arxiv.org/abs/2612.08354) 提出按内容分解对齐，实证对象包括图像与语言，不能直接当作光场与 3DGS 的结论。

在能够取得两套模型内部状态时，只在训练场景拟合低容量、全场景共享的映射 $P$。比较“先在 A 中做改变再映射”和“先映射再在 B 中做相应改变”是否产生一致的可见后果。

$$
P(T_A^a z_A)\ \approx\ T_B^a(P z_A).
$$

这里 $a$ 必须是有物理含义的操作，例如把同一前景物体从近处移到远处。固定场景、只换观察相机，通常改变的是读取查询，并不移动 3DGS 的场景参数。若模型根本没有相应更新接口，就只报告行为层面的检验。式子在能构造并验证两边干预时才有内容。常数映射也可能满足空洞的一致性，所以还要预测正确的动作方向、大小和未受影响的背景。参见 [Bansal 等的模型拼接研究](https://arxiv.org/abs/2106.07682) 以及 [Smith 等对拼接证据的反例](https://proceedings.mlr.press/v267/smith25a.html)。

A map that connects two models is useful evidence only if it preserves task-relevant distinctions on unseen scenes and predicts the effects of meaningful interventions. A camera query changes the readout of a static scene. Moving an object changes the scene itself.

### 5　第一项真实场景实验 · A photograph and a real room

> 📷 **能分辨一张房间的照片和房间本身吗？**
> 在参考相机看来，两者可以极为相似。相机绕光心旋转时，共同视域内的对应关系几乎不依赖深度。相机向一旁平移时，近处椅子和远处书架才会出现不同的相对运动。这个差异让我们可以在真实图像上区分两种解释。
>
> Can a predictor distinguish a physical room from a flat reproduction of the same view? Rotation about the optical center provides a control. Translation reveals differential parallax.
>

#### 5.1　先确定信号确实存在

用一个有书架、椅子和纹理背景的真实空间。固定焦距、曝光与白平衡，标定内外参。在同一位置拍下参考图，再把这张图做成平面照片，调整尺寸和位置，使它从参考点看去尽量接近原景。另拍一个不同纹理、位置相同的版本。裁掉边框，记录印刷色差、反光和残余畸变。单一正面图仍可能泄露纸张线索，因此加一个把同一张中心图映到平面的精确数字对照。

**把可见证据当作实验变量。** 先给模型同一张中心图，再给同中心的纯旋转视图，最后给小基线平移视图。三种情况下都让它预测相同的一组留出相机。单幅输入完全相同时，模型无从判定哪个世界真的存在。要观察的是一旦给出足以区分二者的旁视证据，预测会不会随之改变。若用仅支持双图输入的模型，采用双图旋转与双图平移作为主比较，重复中心图只作单独的压力测试。

#### 5.2　把变量和读数对上

在中心图上预先圈出几对共同可见的前景、背景特征，不选遮挡边界。沿水平方向校正后，计算相机移动 $b$ 时，前景与背景沿极线的相对位移 $r(b)$。按相机方向统一正负号，理想针孔模型下有

$$
r(b)=f b\left(Z_{\rm near}^{-1}-Z_{\rm far}^{-1}\right).
$$

对于与参考成像面平行的平面照片，两点等深，$r(b)$ 接近零。真实场景中，$r(b)$ 随基线增大。若照片倾斜，先减去标定平面单应性预测的运动。实际真值优先用留出照片测量，理论公式用于交叉核对。

| 操作 | 保持不变 | 最值得观察的分歧 |
|---|---|---|
| 在平面照片和真实房间之间切换 | 中心视图的构图与语义 | 真实场景和照片的相对视差是否被拉开 |
| 纯旋转换成平移 | 输入张数、视场重叠和目标相机尽量匹配 | 模型是否随有效几何证据更新判断 |
| 替换纹理，另行改变光照 | 物体位置、相机轨迹 | 空间预测是否稳定，材料与光照分别报告 |
| 把真实物体前移 | 背景和相机固定 | 哪些预测位置应改变，哪些背景点应保持不动 |
| 加镜子与表面标记 | 镜面和相机位置 | 表观视差与物理第一接触面的分离 |

主读数是各模型在留出视角上的相对视差误差，以及同一模型对“实景减照片”的预测差与实测差之间的误差。加报新显露边界、有效跟踪覆盖率和每个场景的失败案例。纹理不足时保留缺测，不能把所有失败点悄悄删除。按场景划分校准和测试，按场景统计不确定性，不把同一场景的上万个像素当成独立重复。

#### 5.3　如何走到现有的大模型

- **能力基线。** 在可获得的预训练模型上先做冻结评测。可用 [LVSM](https://arxiv.org/abs/2410.17242) 代表直接预测，用 [pixelSplat](https://arxiv.org/abs/2312.12337) 代表从图像对生成 3D 高斯。两条路线给相同源视图和相机查询。LVSM 与神经光场并不等同，若要对“光场 vs. 3DGS”本身下结论，还要用真正的光场模型与 3DGS 做配对。
- **表示对照。** 对同一组密集标定照片，分别拟合射线到颜色的神经光场与逐场景 3DGS。严格保留同一组测试相机。若 3DGS 需要运动恢复结构得到的初始点云，重建与初始化只能使用训练视图，且要记录这项额外信息。跨场景预训练和逐场景拟合分开报告。
- **独立裁判。** [DTU MVS](https://roboimagedata.compute.dtu.dk/?page_id=36) 有标定视点、七种照明及结构光扫描。先选择有可靠扫描的区域，检验几何固定而光照变化时两种系统是否仍接近独立测量。DTU 不能替代上面的实景与照片配对，也不把换光照当换纹理。
- **真正跨模态。** 再增加只接收距离或点云的第三条路径，用同一组未见视点查询表面在哪里、哪里会被挡住。保留独立的测量作评估。同一份扫描若作为输入，就不能同时充当这一路独立的真值。这样能问 RGB 与测距是否保留了相同的空间关系，以及哪些反射信息只在 RGB 中可见。
#### 5.4　提前约定什么算反证

1. 两个模型都能产生漂亮图像，却把平面照片预测成立体房间。它们可能共享相似的场景先验。共同犯错无法独立证明二者恢复了物理场景。
2. 两者在未见基线和新外观下都符合实测相对视差，但内部干预不能跨场景复用。此时只保留“可观测几何一致”的结论。
3. 冻结状态上一个在别处确定的干预，既能改变该动的投影，又能保留不该动的背景，并且规律能跨模型迁移。这才支持两边共享某种可操作的结构。仍需和随机方向、错误动作及同架构不同种子比较。
4. 若两种系统对镜像给出相同的表观深度，却都偏离已测镜面，就把结论限定为观察者可见的对应关系。这个结果本身值得研究。
**建议第一张论文图。** 横轴是输入相机的平移基线，纵轴是模型在固定留出视角所预测的“实景与照片的相对视差之差”。实测差画成水平参考线。比较模型需要多少旁视证据才会从相似的先验预测转向正确、彼此不同的答案。再把相同颜色的两条曲线分别换成原纹理和新纹理。第一轮不需要大规模重训。

The first plot should show when a model changes its mind. Vary the input baseline, keep the evaluation camera fixed and measure the predicted parallax gap between the room and its photograph. Compare each model with measurements, then repeat after changing appearance. Similar outputs, shared observable geometry and a shared mechanism are separate conclusions.

第 3–5 节为本次讨论提出的研究设计。上文引用的已发表结果及预印本各自链接至原文。这里没有报告新训练的模型或新采集的实验数据。

方法对照　[B5｜Bansal et al.｜把两个模型拼起来，怎样比较表征？](../讨论01-隐式表征如何涌现/B5-Bansal-et-al-把两个模型拼起来，怎样比较表征.md) 与 [B6｜Smith et al.｜拼接成功，为什么仍可能用着不同的信息？](../讨论01-隐式表征如何涌现/B6-Smith-et-al-拼接成功，为什么仍可能用着不同的信息.md)。一个接口能接通，还要检查反向迁移和接口自身的计算能力。

Compare what each model can predict before testing whether an intervention transfers. The room, photograph and mirror separate three kinds of evidence.

### 6　两种场景模型怎样比较 · Levels of evidence

1. **行为一致。** 对同一批留出场景，比较成功率、误差位置和失败类型。两条平均分相近的曲线可能掩盖完全不同的错误。
2. **信息可读。** 固定训练样本量和探针容量，分别从两边恢复同一个变量。若探针很强，它有可能重新完成了任务。
3. **功能可替换。** 把 A 的前半段接给 B 的后半段，再反向做一次。只训练接口，报告参数量、数据量和相对原模型的损失。
4. **干预可迁移。** 在留出样本上，事先指定改变一个变量应该影响哪里、哪些部分应该保持不变。比较两个模型的响应方向、幅度和恢复结果。
每往下走一步，都多问了一个可检验的问题。即便四项都通过，结论仍受任务、样本和干预范围限制。

### 6.1　椅子移位实验 · A falsifiable comparison

先从同架构、不同随机种子的模型做正对照，再测试不同训练目标的模型，最后才跨架构。接口从最简单的线性映射开始，分别报告直接匹配激活与优化最终任务损失的结果。跨架构只连接空间位置和处理阶段可比的特征。没有自然对应关系的中间层，先停在行为比较。

| 对照 | 如果同样成功，该怎样解释？ |
|---|---|
| 打乱场景配对，同时保持相机条件一致 | 需要排查是否只用了相机或类别信息 |
| 保留类别，换成同类别另一个实例 | 分类可能继续正确，但实例细节可能已丢失 |
| 与标签相关的分簇噪声，另加独立噪声 | 两种噪声要分开。前者可以带有类别结构，后者用来检查泄漏 |
| 线性接口换成大网络 | 若只有大接口成功，可能是接口自己完成了关键计算 |

一个可行的实验是让同一把椅子在两个位置各拍一遍。只用一组场景估计位置变化对应的特征干预，在新房间里检验它能否使另一个冻结模型把椅子移到正确位置，同时保留椅子纹理和静止背景。拿错误方向、随机同幅度干预和未干预输出作对照。若只恢复类别，背景或实例细节随之改变，就要收窄对共享机制的主张。

A proposed test is to transfer a change in object position between frozen models. Success requires the right displacement and preservation of both object identity and the unaffected background. A new room must stay out of adapter fitting and model selection.

### 延伸阅读 · What content is shared?

[Kutlu · What Do Converging Representations Share?](https://arxiv.org/abs/2612.08354)（2026 年 12 月预印本）把问题推进到“相似性究竟来自哪些内容”。先分别控制身份、颜色与位置，再检查对齐分数怎样改变。论文研究图像与语言，迁移到场景表征是这里的延伸问题。

### 专题阅读 · Four reading notes

01–03 是新视角合成相关笔记，B4 是从讨论 01 迁入的光场论文，沿用原编号。

- 📄 [讨论 02 · 01｜LVSM｜尽量少规定三维结构，能预测新视角吗？](讨论-02-01-LVSM-尽量少规定三维结构，能预测新视角吗.md)
- 📄 [讨论 02 · 02｜pixelSplat｜从两张图生成可渲染的三维高斯](讨论-02-02-pixelSplat-从两张图生成可渲染的三维高斯.md)
- 📄 [讨论 02 · 03｜SNAP｜限制解码器，几何信息会留在编码器里吗？](讨论-02-03-SNAP-限制解码器，几何信息会留在编码器里吗.md)
- 📄 [B4｜Sitzmann et al. 2021｜Light Field Networks: Neural Scene Representations with Single-Evaluation Rendering｜光场网络如何从颜色变化中读出深度](B4-Sitzmann-et-al-2021-Light-Field-Networks-Neural-Scene-Representations-with-Si.md)
