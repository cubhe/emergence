# 涌现相关论文 113 篇｜解读与中英对照

> Notion 原页：https://www.notion.so/43851f3253a981c39ad9d69b8f0f2301

2026-12-16 整理，12-17 按主题重排并扩充到 46 篇，后增补 D04《涌现的世界表征》，再增补 A17–A20，随后收录 G10、G11、D05、D06。之后补齐 D07 的目录条目，新增 A21、B09–B10、C07–C10、D08–D11、G12–G17。围绕像素、视频预测与几何涌现增补 A22–A23、B11–B12、C11–C13、D12–D15 后共 84 篇；随后围绕冗余削减、过完备稀疏扩张、混合选择性与表征叠加缩放律增补 G18–G24、D16–D19 共 11 篇及跨论文专题《From Redundancy to Emergence》；随后围绕「关系何时成为表征：从统计依赖到可复用计算」增补 A24–A25、B13–B15、D20–D25、G25–G27 共 14 篇；随后围绕宽网络克隆冗余、神经元极化、固定参数神经元扩张与 JEPA 渐进扩容增补 G28、D26–D28 共 4 篇，现共 113 篇（A 25、B 15、C 13、D 28、E 2、F 2、G 28）。论文都和「表征里到底编码了什么、几何靠什么涌现、怎么度量涌现」有关，每篇一个子页，子页里有中文解读和 PDF。

### 怎么用

- 论文按 7 个主题分组（A–G），每组从 01 编号，以后新论文接在组末。编号写成「字母 + 两位数」，例如 C02 指 Chen et al. 2023，正文里互相引用也这样写，不会有两篇同号。
- **目录层级**：顶格条目为各组主干/奠基论文（共 24 篇），缩进条目为对应主干的直接后续、理论补充或专项分支（共 89 篇），初次阅读可先扫顶格主干。
- PDF 有两种：全文中英对照，或中文解读加逐节讲解。原文不是开放许可的新论文只做后一种。每个子页开头的「形式」一行写明是哪一种、共几页。
- 每篇解读的结构相同：一句话结论、在回答什么问题、核心想法和方法、关键结果、假设和局限、和「SMT / 涌现」课题的关系、可以动手的小实验或延伸解读、阅读指引、术语表。
- 译文和解读由 Claude 的子代理生成，经过另一个子代理对照原文审校。仍然可能有错，引用数字前请回原文核对。「和课题的关系」和小实验是模型的判断，不是论文的内容。
- 本地文件在 `Notion/output/smt-papers-bilingual/`，按主题分文件夹，文件名以 A01 这样的编号开头，和子页一致。
> 💬 **边读边问 · Reading discussions**
> [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../discussions/讨论01-隐式表征如何涌现/README.md)
>
> 从 A03 和 A17–A20 出发，推导预测、迁移与复用各自要求保留多少信息。第 9–10 节讨论容量充足时，冗余怎样改变可用信息，以及 J-space 与复用的关系。专题下还有谱坐标、变换复用、模型拼接与反例。
>
> [💭 讨论 02｜光场、几何与 3DGS：预测视角时，深度在哪里？](../discussions/讨论02-光场几何与3DGS/README.md)
>
> 从双目与光场导数到 3DGS，比较提前存储与按查询计算。用镜面、房间与平面照片检验可见几何。专题下有 LVSM、pixelSplat、SNAP 和 Light Field Networks 四篇笔记。
>
> [📚 从预测到抽象｜24 篇双语导读与 9 篇延伸阅读](../notes/从预测到抽象-24篇双语导读/README.md)
>
> 原有 24 篇的 PDF 下方均可展开「双语解读」，并保留原中文长解。合订本另收 9 篇延伸阅读。
>
> [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../discussions/From-Redundancy-to-Emergence.md)
>
> 串联 G06、G18–G24 与 D16–D19 共 12 篇论文，梳理从 Barlow 重叠削减、统计计数效率、过完备扩张与混合选择性到叠加干扰与表征相变的统一数学框架，并结合讨论 01 第 13 节检验无字典雅可比透镜与有效表征维度假说。
>

### 建议先读

- 入门：A01 Cadieu & Olshausen 2012、A03 von Kügelgen et al. 2021、B01 Le Roux et al. 2007、C01 Hénaff et al. 2019、D01 Vafa et al. 2024。
- A01–A03 之后的改进：先读 A08 Miyato et al. 2022（不预设群，从序列学出分块对角的变换）、A15 Mitchel et al. 2024（不要求变换成群）和 C05 Chau et al. 2022（李群稀疏编码，Chen 和 Olshausen 的工作）。
- **隐式表征路线**　A03 → A17 → A18 → A19 → A20。四篇增补的双语导读由 Opus 5.5 起草，Codex 对照原文校订，英文原文单独附在各页。
- **冗余与复用路线**　从 G06 的冗余削减读到 G10 的可用信息，再看 G11 的特征复用。D05 和 D06 分别问哪些方向影响答案、这种能力在训练中何时出现。四篇新导读由 Opus 5.5 起草，Codex 校订，第六节为延伸解读。[ **打开讨论 01 的推导**](../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a9817091d3eeee4202d49c)
- **表征与更新路线**　从 C07、C08 读到 D08–D11，区分表征的形状和更新操作。再从 B09、B10 转向 G12–G17，比较方向、时序学习和跨任务共享。见 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../discussions/讨论01-隐式表征如何涌现/README.md) 第 12 节末尾的 19 篇论文对照表。
- **像素与预测路线**　先读 B11–B12 区分像素分组与信息损失，再读 C11–C13，比较能读出运动、能预测运动和能复用运动操作。A22–A23 与 D12–D15 对照不同训练目标。[**讨论 01 第 13 节**](../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a98149810ad9c8396a45d3)　·　[**18 篇论文对照表**](../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981409ebbdd07837ad3e7)
- **冗余、扩张与缩放律路线**　从 G06 与 G18（计数方差与统计效率极限）出发，经 G19–G24、G28（有限容量过完备编码、运动皮层学习速度、稀疏扩张噪声权衡、非线性混合选择性、多刺激消歧、贝叶斯高效编码与宽网络克隆冗余），衔接 D16（Barlow Twins 高维投影头）、D17–D19（稀疏探针、叠加态神经缩放律与部分-完整表征相变）、D26–D27（30B/5B 神经元极化效应与固定参数神经元扩张）及 D28（JEPA 渐进容量增长）。统一推导与专题对比见 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../discussions/From-Redundancy-to-Emergence.md)。
- **关系到复用路线**　先读 D20–D22（可组合抽象程序表征、前瞻/回溯组合推理与多样性驱动符号涌现），再读 G25–G26（机械数据归因与共享梯度发现）及 D23–D25（因子化信念、反馈交互与大模型上下文信念几何），视觉与物理动力学对照读 A24–A25 与 B13，理论与神经科学读 G27（组合结构算法信息论定义）及 B14–B15（人类海马体因果推理与皮层-海马维度分工）。综合推导与 14 篇专题见 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../discussions/讨论01-隐式表征如何涌现/README.md) 末尾「关系何时成为表征？」章节。
### 目录和结论

#### A｜位移实验的前身：内容和变换能不能分开

[A｜位移实验的前身：内容和变换能不能分开](A-内容与变换/README.md)

- **A01｜从自然影片中学习形状与运动的中层视觉表征**（*Learning Intermediate-Level Representations of Form and Motion from Natural Movies*，Cadieu & Olshausen 2012｜中英对照，25 页）：两层生成模型。第一层用复数稀疏编码把影片拆成振幅和相位，第二层分别对对数振幅和相位时间导数做稀疏编码。形状一路学出纹理边界和长边缘，运动一路学出平移、旋转、扩张等相移算子。定量证据只有一组合成平移影片，其余多为可视化。
  - **A06｜借助时间稀疏编码，走向自然数据上的非线性解耦**（*Towards Nonlinear Disentanglement in Natural Data with Temporal Sparse Coding*，Klindt et al. 2021｜解读，8 页）：自然视频里隐变量的一步变化尖峰重尾。作者据此假设转移服从稀疏分布，证明生成因子可辨识到置换加符号翻转。SlowVAE 在 dSprites 和 KITTI Masks 上领先，在其他数据集上与基线持平或落后。
  - **A14｜用共振器网络实现神经形态视觉场景理解**（*Neuromorphic visual scene understanding with resonator networks*，Renner et al. 2024｜解读，8 页）：把图像编码成复数相量超向量，平移等于逐元素乘位置向量，场景写成「模板 × 位置 × 颜色」之和，再用共振器网络迭代分解出每个物体的身份和位姿。分解是手工设计的，不学习；证据来自合成字母场景。
  - [**A18｜视频世界模型如何表征物理量**](A-内容与变换/A18-Joseph-et-al-2026.md)（Interpreting Physics in Video World Models，Joseph et al. 2026｜双语精读 2 页 + 全文双栏中英对照，原文 33 页）。视频编码器中的运动方向可以线性读出，可靠改变独立探针的读数却需要同时干预许多特征。
  - [**A24｜灵长类视觉揭示鲁棒动态 AI 缺失的计算原理**](A-内容与变换/A24-Dunnhofer-et-al-2026.md)（Primate vision reveals a missing principle for robust dynamic AI，Dunnhofer et al. 2026｜双语精读 4 页，英文原文 45 页）。对比人类、猕猴 IT 与 29 个视觉网络发现，常规视频模型难以跨外观泛化运动；V-JEPA2 在迁移与 IT 对齐上最佳，但仍缺失 IT 从外观主导渐进转向运动编码的重组。
  - [**A25｜无物理损失也能学出物理定律吗？通过受迫响应探测视频世界模型的习得动力学**](A-内容与变换/A25-Li-et-al-2026.md)（Physical Laws without Physics Loss? Probing Learned Dynamics in Video World Models through Forced Response，Li et al. 2026｜双语精读 4 页，英文原文 11 页）。用地震受迫响应与三阶泰勒探针测 6 个纯流匹配微调视频模型：6/6 学会线性共振，5/6 学会圆弧与仅占 0.74% 信号的非线性软化，但单帧初态估计与瞬态碰撞易失效。
- **A02｜学习图像之间的关系：映射单元、复杂细胞与共享特征空间**（*Learning to Relate Images*，Memisevic 2013｜中英对照，21 页）：编码两幅图之间的变换需要乘性交互或平方运算。当变换是一组可交换的正交矩阵时，训练这类模型等于对它们做同时对角化。证据是线性代数推导和玩具数据上的可视化，没有定量基准。
  - **A04｜学习交换李群的不可约表示**（*Learning the Irreducible Representations of Commutative Lie Groups*，Cohen & Welling 2014｜解读，6 页）：把「解耦」定义成按对称群的不可约表示拆分数据。对线性作用在像素上的环面群，变换参数的后验和梯度都有闭式解，循环平移下学到的基就是 DFT。实验只有两组小规模演示。
  - **A05｜习得视觉表征的变换性质**（*Transformation Properties of Learned Visual Representations*，Cohen & Welling 2015｜解读，6 页）：好的表征应在场景运动下做线性变换；紧群的酉表征可拆成不可约表示的直和，各分量彼此去相关。3D 旋转在像素上没有线性作用，所以把群作用放进隐空间，用 SO(3) 隐表示加解码器在 NORB 上演示，只有定性图。
  - **A07｜拓扑映射式 VAE 学到等变胶囊**（*Topographic VAEs learn Equivariant Capsules*，Keller & Welling 2021｜解读，8 页）：把拓扑学生 t 分布改写成能用 VAE 训练的形式，再让相邻时间步在胶囊内循环移位，模型就把序列里的变换编码成胶囊内的移位，不需要变换标签。等变是经验上的近似，没有形式保证。
  - **A09｜双谱神经网络：从数据中学出群、它的傅里叶变换和完备不变量**（*Bispectral Neural Networks*，Sanborn et al. 2023｜解读，7 页）：把双谱这个三阶傅里叶不变量做成网络。只告诉它哪些样本在同一条轨道上，权重就收敛到群的不可约表示，输出近似完备不变量，还能从权重读出凯莱表。只适用于紧致交换群，规模很小。
  - **A13｜学习的谐波：普适的傅里叶特征在不变网络中涌现**（*Harmonics of Learning: Universal Fourier Features Emerge in Invariant Networks*，Marchetti et al. 2024｜中英对照，22 页）：对有限群不变、参数只剩「每个神经元一个酉变换」自由度的模型，第一层权重必然是群的不可约表示；再加正交，整层就是群上的傅里叶变换。定理严格，实验只在阶不超过 8 的小群上做。
  - [**A17｜可辨识的等变网络具有逐层等变性**](A-内容与变换/A17-Shahverdi-et-al-2026.md)（Identifiable Equivariant Networks are Layerwise Equivariant，Shahverdi et al. 2026｜双语精读 2 页，原文 14 页）。精确的端到端等变性在弱可辨识等条件下可以约束逐层计算。这个结论不能保证普通训练会找到这样的解。
  - [**A21｜语言模型表征和变换概念时共享的几何结构**](A-内容与变换/A21-Hu-et-al-2026.md)（Language Models Represent and Transform Concepts with Shared Geometry，Hu et al. 2026｜双语精读 2 页，英文原文 15 页）。上下文对不同概念造成的位移具有可迁移的统计结构。用一个模型估出的位移关系，能帮助预测另一模型中留出的词如何移动。
- **A03｜基于数据增强的自监督学习可证明地把内容与风格分离**（*Self-Supervised Learning with Data Augmentations Provably Isolates Content from Style*，von Kügelgen et al. 2021｜中英对照，17 页）：假设每次增强只改动一部分风格隐变量，作者证明「对齐 + 最大熵」目标的全局最优解恰好是内容块的一个可逆函数。「什么是内容」由所选的增强隐式决定，而图像级增强常常不满足理论假设。
  - **A10｜把表征拆成不变与等变两部分的自监督学习**（*Self-Supervised Learning of Split Invariant Equivariant Representations*，Garrido et al. 2023｜解读，8 页）：把表征硬性切成不变和等变两半，等变的一半经一个由变换参数生成权重的线性预测器去对齐另一视图。3DIEBench 上读出相对旋转的 $R^2$ 从约 0.5 提到 0.73；方法需要每对视图的真实旋转。
  - **A11｜利用数据增强中的结构做自监督解耦**（*Self-Supervised Disentanglement by Leveraging Structure in Data Augmentations*，Eastwood et al. 2023｜解读，9 页）：在 von Kügelgen et al. 2021 的内容块之外，为每种增强加一个风格空间，证明内容块和各风格分量都可辨识。风格空间本身的可辨识性没有直接测；只发表在 NeurIPS 2023 研讨会。
  - [**A22｜PixelUMM 如何直接从像素统一图像与视频的理解和生成**](A-内容与变换/A22-Wei-et-al-2026.md)（PixelUMM: Encoder-Free Unified Image and Video Understanding and Generation，Wei et al. 2026｜双语精读 2 页，英文原文 31 页）。PixelUMM 用线性投影连接像素与多模态主干，取消独立视觉编码器，同时保留时空分组、位置编码和专家分工。
  - [**A23｜拆解多模态模型中视觉编码的作用**](A-内容与变换/A23-Brown-et-al-2026.md)（Unbundling Multimodal Vision Encoding，Brown et al. 2026｜双语精读 2 页，英文原文 53 页）。在控制训练开销的多模态比较中，视觉专用参数的配置会影响问答性能。更强的图像分类读出未必带来更好的视觉问答。
- **A08｜从序列中无监督地学习等变结构**（*Unsupervised Learning of Equivariant Structure from Sequences*，Miyato et al. 2022｜解读，9 页）：只用「序列内变换保持不变」的短序列，要求隐空间里用一个线性矩阵外推未来帧，再对各序列的转移矩阵做同时块对角化，得到彼此解耦的块。不需要知道群，也不需要变换标签。理论只证到同一轨道内一致，不可逆的 3D 旋转上失败。
  - **A12｜神经傅里叶变换：等变表征学习的一般框架**（*Neural Fourier Transform: A General Approach to Equivariant Representation Learning*，Koyama et al. 2024｜解读，8 页）：用任意编码器和解码器让群作用在隐空间里变成线性矩阵，再同时块对角化成不可约表示（「频率」）。证明紧群下线性等变特征存在当且仅当群不变核存在。合成 1D 信号上证据最扎实，图像和 3D 部分基本是定性展示。
  - **A16｜用对比学习求等变：从无标注的有限群作用中学到可辨识的等变嵌入**（*Equivariance by Contrast*，Schmidt et al. 2025｜中英对照，23 页）：只告诉模型「这几对样本经历了同一个未知变换」，用最小二乘估出变换矩阵，要求它能搬到另一个内容上。证明嵌入可恢复到一个线性变换、群表示可恢复到共轭。合成数据上 $R^2$ 约 99.7%，图像只做到 64×64 的 idSprites。
  - [**A19｜寻找视觉任务向量**](A-内容与变换/A19-Hojel-et-al-2024.md)（Finding Visual Task Vectors，Hojel et al. 2024｜双语精读 2 页，原文 32 页）。替换视觉模型中经过筛选的注意力头输出，可以在移除示例后引导模型完成任务。最容易分类的位置未必最适合干预。
  - [**A20｜大语言模型中的函数向量**](A-内容与变换/A20-Todd-et-al-2024.md)（Function Vectors in Large Language Models，Todd et al. 2024｜双语精读 2 页，原文 52 页）。从少数注意力头提取的函数向量能把部分任务迁移到新提示中。注入成功说明它能驱动行为，必要性仍待检验。
- **A15｜神经等距：把复杂变换驯服成潜空间里的等距映射**（*Neural Isometries: Taming Transformations for Equivariant ML*，Mitchel et al. 2024｜解读，9 页）：对一对相关的观测，在潜空间里解出一个保持学到的内积、与学到的算子对易的线性映射，不需要知道变换是什么，也不要求成群。单应 MNIST、共形 SHREC、CO3D 位姿回归上有效；跨内容互换、组合和遮挡都没测。
#### B｜几何靠什么涌现

[B｜几何靠什么涌现](B-几何靠什么涌现/README.md)

- **B01｜从数据中学习图像的二维拓扑**（*Learning the 2-D Topology of Images*，Le Roux et al. 2007｜中英对照，11 页）：把像素顺序按一个固定的未知置换打乱后，只用像素间的相关系数加 Isomap，就能恢复像素的二维相对位置。NORB 27×27 图像上 100 张训练图已能得到可用的排布。
  - [**B11｜一图抵 16×16 词？用于大规模图像识别的 Transformer**](B-几何靠什么涌现/B11-Dosovitskiy-et-al-2021.md)（An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale，Dosovitskiy et al. 2021｜双语精读 2 页，英文原文 22 页）。把图像切成不重叠的小块，再交给 Transformer 做分类。充分预训练后，位置嵌入中可以看到相邻关系与行列结构。
  - [**B12｜超越 16×16 图块，探索单像素 Transformer**](B-几何靠什么涌现/B12-Nguyen-et-al-2025.md)（An Image is Worth More Than 16x16 Patches: Exploring Transformers on Individual Pixels，Nguyen et al. 2025｜双语精读 2 页，英文原文 21 页）。直接把一个 RGB 像素当作一个词元也能完成视觉任务。输入粒度、序列长度和有效计算量会一起改变。
- **B02｜基于对称性的解耦表征学习需要与环境交互**（*Symmetry-Based Disentangled Representation Learning requires Interaction with Environments*，Caselles-Dupré et al. 2019｜中英对照，13 页）：只看无序静态图像，无法确定对称群在世界上怎么作用，所以学对称性解耦表征必须用带动作的转移数据。实验只在周期边界的 2D 网格世界上做。
  - **B05｜学习动态环境的解耦表征与群结构**（*Learning Disentangled Representations and Group Structure of Dynamical Environments*，Quessard et al. 2020｜解读，6 页）：不再规定哪个动作动哪个块，只假设动作矩阵是 SO(n) 旋转，再加「每个动作只转一个平面」的稀疏正则，分块结构自己长出来。仍然需要动作标签。
  - **B06｜线性解耦表征与无监督动作估计**（*Linear Disentangled Representations and Unsupervised Action Estimation*，Painter et al. 2020｜解读，7 页）：去掉动作标签。策略网络看前后两帧，从一组所有样本共享的旋转矩阵里挑一个，用 REINFORCE 训练。代价是假设每对图像之间只发生一个生成元动作。
  - **B08｜同态自编码器：从观测到的转移中学习群结构表征**（*Homomorphism Autoencoder — Learning Group Structured Representations from Observed Transitions*，Keurti et al. 2023｜中英对照，26 页）：动作信号经网络映到李代数再取矩阵指数，用两步隐空间预测逼出群同态；证明全局最优且转移覆盖整个群时，表示在编码张成的子空间上是群同态。仍然需要动作信号，但不要求按因子对齐。
  - [**B13｜三维物体感知可由预测学习涌现**](B-几何靠什么涌现/B13-Day-et-al-2026.md)（Three-Dimensional Object Perception Can Emerge From Predictive Learning，Day et al. 2026｜双语精读 4 页，英文原文 21 页）。提出无监督预测模型 OPPLE，仅用图像序列与自身运动预测下一帧，涌现单图分割（ARI-fg=0.58）、深度（r=0.92）与 3D 定位；放松刚体假设伤深度定位，保 2D 分割。
- **B03｜慢性与稀疏性导出位置细胞、头朝向细胞和空间视野细胞**（*Slowness and Sparseness Lead to Place, Head-Direction, and Spatial-View Cells*，Franzius et al. 2007｜中英对照，42 页）：层级慢特征分析加一层稀疏编码，从虚拟大鼠的视觉输入学出位置细胞、头朝向细胞和空间视野细胞。学出哪一种只取决于运动统计。
  - [**B09｜不同视觉场景中的稳定朝向表征如何形成**](B-几何靠什么涌现/B09-Kim-et-al-2019.md)（Generation of stable heading representations in diverse visual scenes，Kim et al. 2019｜双语精读 2 页，英文原文 21 页）。果蝇能根据经验重新校准视觉场景与内部朝向活动峰之间的对应关系，已有的方向回路为学习提供了基础。
- **B04｜Tolman-Eichenbaum 机器：以泛化统一海马结构中的空间记忆与关系记忆**（*The Tolman-Eichenbaum Machine: Unifying Space and Relational Memory through Generalization in the Hippocampal Formation*，Whittington et al. 2020｜中英对照，61 页）：TEM 把结构和感觉内容分开表征，再用海马的合取记忆绑在一起。训练后出现网格细胞和会重映射的位置细胞。「重映射保持与网格细胞的相位关系」这一预测在实验数据中得到中等强度的支持。
  - **B07｜网格细胞的路径积分：群表示与各向同性缩放**（*On Path Integration of Grid Cells: Group Representation and Isotropic Scaling*，Gao et al. 2021｜解读，8 页）：位置编码成高维向量，位移编码成作用在它上面的变换。「移 a 再移 b 等于移 a+b」的群表示条件是路径积分的必要条件；再加各向同性缩放，不预设傅里叶基就学出多尺度六边形网格。
  - [**B10｜局部学习规则的对称性如何影响预测表征与导航泛化**](B-几何靠什么涌现/B10-Keck-et-al-2025.md)（Impact of symmetry in local learning rules on predictive neural representations and generalization in spatial navigation，Keck et al. 2025｜双语精读 2 页，英文原文 37 页）。在文中的预测地图模型里，对称学习规则能在某些双向环境中改善换目标后的泛化，在不对称环境中却可能损失有用的方向信息。
  - [**B14｜人类海马体在关系结构学习与推理中的因果作用**](B-几何靠什么涌现/B14-Pan-et-al-2026.md)（Causal role of human hippocampus in relational structure learning and inference，Pan et al. 2026｜双语精读 5 页，英文原文 43 页）。结合行为建模、fMRI（N=36）、元 RL RNN 损毁与双侧海马经颅超声（N=20），首次在健康人类因果证明海马体表征潜关系结构并驱动结构推理（d=−0.89）。
  - [**B15｜海马体与新皮层在符号组合泛化中的差异化作用**](B-几何靠什么涌现/B15-Liang-et-al-2026.md)（Distinct roles of hippocampus and neocortex in symbolic compositional generalization，Liang et al. 2026｜双语精读 3 页，无开放原文 PDF）。据 Neuron 2026 摘要：人类组合形状与颜色推理时，海马以高维并行编码个体化属性，vmPFC 高维线性组合元素，PPC 与 V1 在低维响应对齐空间线性组合。
#### C｜SMT 自己的谱系

[C｜SMT 自己的谱系](C-SMT谱系/README.md)

- **C01｜自然视频的知觉拉直**（*Perceptual Straightening of Natural Videos*，Hénaff et al. 2019｜中英对照，21 页）：自然视频在知觉空间里的轨迹比在像素域更直，人工淡入淡出序列反而变弯。视网膜–V1 两级模型能定性复现，为物体识别训练的 CNN 不能。
  - **C06｜通过拉直图像序列学习可预测且鲁棒的神经表征**（*Learning predictable and robust neural representations by straightening image sequences*，Niu, Savin & Simoncelli 2024｜中英对照，23 页）：把知觉拉直变成自监督目标：相邻三帧的两段差分尽量同向，再加白化防止坍缩。学到的表征保留身份和位置、大小、朝向，能线性外推下一帧，鲁棒性优于同架构的不变性目标。只有小规模实验，没有可辨识性理论。
  - [**C08｜语言模型如何学会拉直句子的表征轨迹**](C-SMT谱系/C08-Hosseini-Fedorenko-2023.md)（Large language models implicitly learn to straighten neural sentence trajectories to construct a predictive representation of natural language，Hosseini & Fedorenko 2023｜双语精读 2 页，英文原文 20 页）。在所研究的语言模型中，句子沿词元序列形成的轨迹通常在深层更直。这个现象与下一词预测表现相关。
  - [**C09｜上下文结构如何重塑语言模型的表征几何**](C-SMT谱系/C09-Hosseini-et-al-2026.md)（Context Structure Reshapes the Representational Geometry of Language Models，Hosseini et al. 2026｜双语精读 2 页，英文原文 21 页）。在 Gemma 2 的连续预测任务里，更长上下文常伴随更直的轨迹。少样本任务中的拉直则依赖序列所在阶段。
  - [**C11｜用于视频预测和无监督学习的深层预测编码网络**](C-SMT谱系/C11-Lotter-et-al-2017.md)（Deep Predictive Coding Networks for Video Prediction and Unsupervised Learning，Lotter et al. 2017｜双语精读 2 页，英文原文 18 页）。PredNet 在逐层传递预测误差的网络中学习下一帧预测。其隐藏状态允许用少量转向标签拟合线性读出。
  - [**C12｜分层时间预测如何解释视觉通路中的运动加工**](C-SMT谱系/C12-Singer-et-al-2023.md)（Hierarchical temporal prediction captures motion processing along the visual pathway，Singer et al. 2023｜双语精读 2 页，英文原文 74 页）。逐层预测下一级活动的下一时刻，能产生部分近似视觉通路的运动调谐。神经响应拟合、方向选择性与下游使用仍需分开讨论。
  - [**C13｜用反事实世界建模统一机器视觉**](C-SMT谱系/C13-Bear-et-al-2023.md)（Unifying (Machine) Vision via Counterfactual World Modeling，Bear et al. 2023｜双语精读 2 页，英文原文 22 页）。对视频补全模型的输入做局部扰动，追踪输出如何变化，可以构造光流和共同运动区域的读出。
- **C02｜用稀疏流形变换做极简的无监督表征学习**（*Minimalistic Unsupervised Representation Learning with the Sparse Manifold Transform*，Chen et al. 2023｜中英对照，14 页）：两层模型，稀疏编码升维再用谱嵌入降维，闭式求解。无颜色增强或弱增强时优于同条件的 SimCLR/VICReg，加上完整颜色增强后被反超。和 VICReg 的对应是类比，不是严格等价。
  - **C03｜用字典学习可视化 Transformer：把上下文嵌入看作 transformer 因子的线性叠加**（*Transformer Visualization via Dictionary Learning: Contextualized Embedding as a Linear Superposition of Transformer Factors*，Yun et al. 2021｜中英对照，18 页）：把 BERT 各层的词向量放在一起学一个共享的稀疏字典，字典原子按层分成词级、短语级和长程模式三类。定量证据有限，主要是定性可视化。
  - **C04｜字典学习何时能从子采样数据中唯一地恢复稀疏数据？**（*When Can Dictionary Learning Uniquely Recover Sparse Data from Subsamples?*，Hillar & Sommer 2015｜中英对照，15 页）：只要生成矩阵满足 spark 条件且样本覆盖全部支撑集，任何能精确重建数据的稀疏字典解都只和真实解差一个置换加缩放。只覆盖无噪声情形，不涉及算法能否收敛。
  - **C05｜用李群变换和稀疏编码解耦图像**（*Disentangling Images with Lie Group Transformations and Sparse Coding*，Chau et al. 2022｜解读，8 页）：图像写成「标准姿态下用稀疏编码拼出的形状」再经一个可学的环面李群变换。只用不成对的单张图像，就在合成数据上学出数字模板和平移、旋转加缩放算子。属于概念验证，没有可辨识性定理，也没有和其他解耦方法比较。
  - [**C07｜稀疏流形变换**](C-SMT谱系/C07-Chen-et-al-2018.md)（The Sparse Manifold Transform，Chen et al. 2018｜双语精读 2 页，英文原文 12 页）。把稀疏编码按时间邻近关系重新组合，能让视频中一些非线性变化在低维坐标里近似直线，同时保留一定的重构能力。
  - [**C10｜稀疏自编码器能捕捉概念流形吗？**](C-SMT谱系/C10-Bhalla-et-al-2026.md)（Do Sparse Autoencoders Capture Concept Manifolds?，Bhalla et al. 2026｜双语精读 2 页，英文原文 33 页）。稀疏自编码器既可能用一组方向覆盖整个概念流形，也可能用许多局部特征拼起来。单看一个特征容易漏掉整体结构。
#### D｜涌现的边界

[D｜涌现的边界](D-涌现的边界/README.md)

- **D01｜评估生成模型中隐含的世界模型**（*Evaluating the World Model Implicit in a Generative Model*，Vafa et al. 2024｜中英对照，22 页）：下一步几乎总合法、探针能读出状态，都不能证明模型学到了世界模型。曼哈顿导航模型的下一步合法率约 100%，但按 Myhill-Nerode 定理设计的压缩指标只有 0.05–0.50，重建出的地图里有不可能存在的街道。
  - **D02｜基础模型究竟学到了什么？用归纳偏置探测世界模型**（*What Has a Foundation Model Found? Using Inductive Bias to Probe for World Models*，Vafa et al. 2025｜中英对照，25 页）：归纳偏置探针。轨道预测近乎完美的模型，微调到新任务时并没有用上牛顿力学；在 Othello 上模型按「合法下一步集合」外推，而不是按棋盘状态。
  - [**D12｜SAM 如何根据提示分割图像中的对象**](D-涌现的边界/D12-Kirillov-et-al-2023.md)（Segment Anything，Kirillov et al. 2023｜双语精读 2 页，英文原文 30 页）。SAM 通过大量掩码监督和可提示的分割任务学习对象边界。跨数据集泛化可用于研究对象表征如何迁移。
  - [**D13｜Depth Anything 如何利用大规模无标注数据学习深度**](D-涌现的边界/D13-Yang-et-al-2024.md)（Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data，Yang et al. 2024｜双语精读 2 页，英文原文 18 页）。Depth Anything 结合教师伪标签、强扰动和特征对齐，改善跨数据集的单目相对深度估计。
  - [**D14｜自监督视觉 Transformer 中涌现的性质**](D-涌现的边界/D14-Caron-et-al-2021.md)（Emerging Properties in Self-Supervised Vision Transformers，Caron et al. 2021｜双语精读 2 页，英文原文 21 页）。DINO 通过跨视图自蒸馏学习图像表征。部分 ViT 注意力图呈现对象区域，训练中无需提供分割标签。
  - [**D15｜用联合嵌入预测架构进行图像自监督学习**](D-涌现的边界/D15-Assran-et-al-2023.md)（Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture，Assran et al. 2023｜双语精读 2 页，英文原文 17 页）。I-JEPA 利用可见图像区域预测隐藏区域的教师表征。预测目标和遮挡方式都会显著影响类别的线性可读性。
  - [**D16｜Barlow Twins：通过冗余削减进行自监督学习**](D-涌现的边界/D16-Zbontar-et-al-2021.md)（Barlow Twins: Self-Supervised Learning via Redundancy Reduction，Zbontar et al. 2021｜双语精读 13 页，英文原文 13 页）。令孪生网络互相关矩阵逼近单位阵可无需负样本与非对称结构避免坍缩；即使 ResNet-50 主干固定为 2048 维，将非线性投影头扩至 16,384 维仍持续改善主干表征。
  - [**D28｜渐进式容量增长：JEPA 世界模型中由任务复杂度驱动的视觉 Transformer 编码器宽度与深度扩张**](D-涌现的边界/D28-Berenz-2026.md)（Successive Capacity Growth: Task-Complexity-Driven Width and Depth Expansion for Vision Transformer Encoders in JEPA World Models，Berenz 2026｜双语精读 6 页，英文原文 12 页）。在 LeWM-JEPA 世界模型中提出渐进容量增长（SCG），从 283K 参数起步用保函数试错扩容，在 60D 任务上减损 20.3% 且参数效率达固定大模型的 56 倍。
- **D03｜Transformer 在残差流中表征信念状态几何**（*Transformers Represent Belief State Geometry in Their Residual Stream*，Shai et al. 2024｜中英对照，14 页）：小型 transformer 的残差流可以用仿射映射读出最优观察者的信念状态，包括分形的信念几何。实验都在 3–5 个状态的玩具过程上完成。
  - [**D23｜Transformer 学习因子化表征**](D-涌现的边界/D23-Shai-et-al-2026.md)（Transformers learn factored representations，Shai et al. 2026｜双语精读 4 页，英文原文 31 页）。基于 GHMM 证明条件独立多因子可无损线性投影至正交子空间直和，并证实 Transformer 即使在噪声破缺下也率先塌缩至低维因子吸引子。
  - [**D24｜反馈中的信念：Transformer 对交互智能体的因子化表征**](D-涌现的边界/D24-Ehrlich-et-al-2026.md)（Beliefs in feedback: Factored representations of interacting agents in transformers，Ehrlich et al. 2026｜双语精读 5 页，英文原文 38 页）。证明闭环反馈交互智能体联合信念保持张量积因子化；证实 Transformer 以线性维度编码并支持约 98% 单智能体信念修补，而粗粒化引发维度反转。
  - [**D25｜大语言模型在上下文中形成信念状态几何**](D-涌现的边界/D25-Balcells-et-al-2026.md)（Large Language Models Develop Belief State Geometry In-Context，Balcells et al. 2026｜双语精读 6 页，英文原文 80 页）。在 6 个开源 LLM 与 40 个 HMM 上证明，模型上下文预测收敛后在残差流线性编码信念状态几何（峰值 R² 0.83–0.99），且引导与替换干预因果操控预测。
- **D04｜涌现的世界表征：在合成任务上探究序列模型**（*Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task*，Li et al. 2023｜[双语精读 4 页，英文原文 17 页](D-涌现的边界/D04-Li-et-al-2023.md)）。Othello-GPT 只读落子序列，隐层却能读出棋盘。改写一格的内部表征，预测也会跟着改变。导读第 3 页用两盘棋说明，当前合法走法完全相同，走同一步后仍可能出现不同的未来。
  - [**D05｜语言模型中可言说的表征如何形成全局工作空间**](D-涌现的边界/D05-Gurnee-et-al-2026.md)（Verbalizable Representations Form a Global Workspace in Language Models，Gurnee et al. 2026｜双语精读 2 页，原文 117 页）。某些能用词元方向读出的中间概念也能左右模型答案。一个概念是否参与当前任务，必须结合任务和干预效果判断。
  - [**D06｜在语言模型中，可言说的表征先于工作空间功能出现**](D-涌现的边界/D06-Dabir-et-al-2026.md)（Verbalizable Representations Emerge Before Workspace Functions in Language Models，Dabir et al. 2026｜双语精读 2 页，原文 12 页）。在作者追踪的 Pythia 检查点中，中间概念较早就能被读出。消融效应出现较晚，写入、报告等能力则一直很弱。
  - [**D07｜思维语言究竟有多像语言？**](D-涌现的边界/D07-Murillo-Vargas-2026.md)（How Language-Like is the Language of Thought?，Murillo Vargas 2026｜导读 + 全文双栏中英对照）。证伪自然语言到思维语言的一对一映射与“心智语仅含真值命题”的保守主义，结合疑问/祈使推理、程序归纳模型与婴儿句类习得证据辩护兼含探究性与指令性表征的自由主义，并以能否参与推论后果关系（弱智识主义）划定话语式表征的边界。
  - [**D08｜语言模型中的特征可以是多维的**](D-涌现的边界/D08-Engels-et-al-2025.md)（Not All Language Model Features Are One-Dimensionally Linear，Engels et al. 2025｜双语精读 2 页，英文原文 32 页）。星期和月份等特征可以分布在多维平面里。改变某些平面内的激活能按预期改变模型的答案。
  - [**D09｜Llama 如何用十进制加法推理周期概念**](D-涌现的边界/D09-Feucht-et-al-2026.md)（Arithmetic in the Wild: Llama uses Base-10 Addition to Reason About Cyclic Concepts，Feucht et al. 2026｜双语精读 2 页，英文原文 62 页）。在文中考察的 Llama 模型和任务中，某些周期问题先借助十进制加法得到中间和，再把和映回月份等周期标签。
  - [**D10｜重新审视语言模型的星期流形**](D-涌现的边界/D10-Gupta-et-al-2026.md)（Spokes, not a Ring: Revisiting the Weekday Manifold in Language Models，Gupta et al. 2026｜双语精读 2 页，英文原文 23 页）。在作者考察的星期任务上，激活虽围成一圈，沿圆移动时的行为却更像在七个离散状态间切换。
  - [**D11｜操作不匹配如何限制回路复用共享表征**](D-涌现的边界/D11-Desai-Pendharkar-2026.md)（Artificial Unintelligence? Operation Mismatch Limits Circuits' Use of Shared Representational Structure，Desai & Pendharkar 2026｜双语精读 2 页，英文原文 10 页）。跨周期任务移植激活时，供体和目标的位移方向与步数是否一致，比论文所测的连续算子相似度更能区分恢复效果。
  - [**D17｜大海捞针找神经元：基于稀疏探针的案例研究**](D-涌现的边界/D17-Gurnee-et-al-2023.md)（Finding Neurons in a Haystack: Case Studies with Sparse Probing，Gurnee et al. 2023｜双语精读 15 页，英文原文 40 页）。在 Pythia 70M–6.9B 上用 $k$-sparse 探针实证早期 MLP 层的 $n$-gram 多义叠加与中间层单义上下文神经元，并揭示随规模并行的特征量化涌现与特征分裂。
  - [**D18｜表征叠加产生稳健的神经缩放律**](D-涌现的边界/D18-Liu-Liu-Gore-2025.md)（Superposition Yields Robust Neural Scaling，Liu, Liu & Gore 2025｜双语精读 16 页，英文原文 37 页）。通过权重衰减调控叠加强度，证明弱叠加服从依赖数据幂律的缩放，而强叠加下类 ETF 与随机向量的 $1/m$ 均方重叠几何催生跨分布稳健的 $L \propto 1/m$ 宽度缩放律。
  - [**D19｜表征叠加的涌现相变：从部分表征到完整表征**](D-涌现的边界/D19-Guo-Liu-Gore-2026.md)（Emergent Phases of Superposition: From Partial to Full Representation，Guo, Liu & Gore 2026｜双语精读 17 页，英文原文 35 页）。在叠加玩具模型中刻画随宽度 $m$ 跨过临界值 $m^* \sim \bar{E}\log(n/\bar{E})$ 时从部分表征相到完整表征相的连续相变，划定 $1/m$ 缩放律成立的相边界。
  - [**D20｜大语言模型使用可复用且可组合的抽象表征进行编程**](D-涌现的边界/D20-Christensen-et-al-2026.md)（LLMs program using Reusable and Composable Abstract Representations，Christensen et al. 2026｜双语精读 3 页，英文原文 40 页）。证明强代码大模型在共享后缀形成编译态表征，将函数、语言与策略可加解耦并支持跨语言组合操控与微调泛化，并在窗口注意力玩具模型中复现其起源。
  - [**D21｜大语言模型同时使用前瞻与回溯机制进行组合推理**](D-涌现的边界/D21-Han-et-al-2026.md)（Language models use both proactive and retroactive mechanisms to make compositional inferences，Han et al. 2026｜双语精读 3 页，英文原文 20 页）。通过因果抽象与残差流激活修补证明，Llama 3.1 405B 同时运行独立的前瞻与回溯双组合推理机制，并按预期效用调度前瞻计算以突破单步深度限制。
  - [**D22｜是什么驱动了大语言模型中符号机制的涌现？**](D-涌现的边界/D22-Li-Webb-2026.md)（What drives the emergence of symbolic mechanisms in large language models?，Li & Webb 2026｜双语精读 3 页，英文原文 20 页）。在从零训练的抽象序列与实体-属性绑定任务上系统消融四维数据多样性与四种架构变体（含纯 MLP），证明数据多样性而非 Transformer 架构偏置才是符号机制涌现的主导驱动力。
  - [**D26｜神经元群体随规模呈现分化的选择性**](D-涌现的边界/D26-Dravid-et-al-2026.md)（Neuron Populations Exhibit Divergent Selectivity with Scale，Dravid et al. 2026｜双语精读 6 页，英文原文 53 页）。在最大 30B 语言与 5B 视觉模型中发现跨模型共享 Rosetta 神经元呈亚线性幂律增长（$\alpha \approx 0.5\text{–}0.7$），且与非共享群体发生选择性极化，并给出容量分配解析模型。
  - [**D27｜扩张神经元，而非参数**](D-涌现的边界/D27-Kong-et-al-2026.md)（Expand Neurons, Not Parameters，Kong et al. 2026｜双语精读 6 页，英文原文 33 页）。提出固定参数扩张（FPE），证明在不增加非零参数下仅增加神经元数量即可大幅削减特征碰撞与叠加干扰，在布尔任务及视觉基准上显著提升精度。
#### E｜光场和相机

[E｜光场和相机](E-光场和相机/README.md)

- **E01｜用光场投影的贝叶斯分析理解相机设计的取舍**（*Understanding Camera Trade-offs through a Bayesian Analysis of Light Field Projections*，Levin, Freeman & Durand 2008｜中英对照，15 页）：把各种相机都写成对同一光场的线性投影，用给定先验下的期望重建误差给相机打分。先验决定排名。证据全部来自二维合成光场模拟。
- **E02｜利用「维度差」光场先验的线性视角合成**（*Linear View Synthesis using a Dimensionality Gap Light Field Prior*，Levin & Durand 2010｜中英对照，14 页）：朗伯场景的 4D 光场频谱能量几乎都集中在一个 3D 子集上。把这一点写成高斯先验，就能不估计深度而线性地重建光场。
#### F｜两篇立场性的文章

[F｜两篇立场性的文章](F-立场文章/README.md)

- **F01｜立场论文：柏拉图表征假说**（*The Platonic Representation Hypothesis*，Huh et al. 2024｜中英对照，29 页）：不同架构、目标、模态训练的网络，表征的相似度结构正在趋同。证据是相关性的，对齐的绝对值很低，作者自己也把「这算强还是算弱」列为开放问题。
- **F02｜以重建为目标的学习产生对感知无信息的特征**（*Learning by Reconstruction Produces Uninformative Features for Perception*，Balestriero & LeCun 2024｜中英对照，30 页）：像素重建损失按方差分配容量，而分类需要的信息更多落在低方差子空间。线性理论下加性高斯噪声的去噪对下游任务没有作用，掩码有用但要按数据集调。
#### G｜预测等价性、冗余显性化与抽象涌现的数学理论

[G｜预测等价性、冗余显性化与抽象涌现的数学理论](G-预测冗余与抽象理论/README.md)

- **G06｜再论冗余削减**（*Redundancy Reduction Revisited*，Barlow 2001｜中英对照，20 页）：Barlow 修正 1961 年冗余削减假说：大脑并非通过压缩神经元来消除冗余，而是借由神经元扩容、脉冲经济性与最小重叠的稀疏因子表征，将隐藏冗余显性化以支撑贝叶斯概率推断。全文属概念重构而非新增实证。
  - [**G10｜计算约束下的可用信息理论**](G-预测冗余与抽象理论/G10-Xu-et-al-2020.md)（A Theory of Usable Information Under Computational Constraints，Xu et al. 2020｜双语精读 2 页，原文 24 页）。一段确定性计算可以让原本难以利用的信息变得易读。可用信息的变化取决于要预测什么，以及允许谁来预测。
  - [**G15｜脉冲时序、突触强度与细胞类型如何影响可塑性**](G-预测冗余与抽象理论/G15-Bi-Poo-1998.md)（Synaptic Modifications in Cultured Hippocampal Neurons: Dependence on Spike Timing, Synaptic Strength, and Postsynaptic Cell Type，Bi & Poo 1998｜双语精读 2 页，英文原文 9 页）。在培养的海马神经元中，成对脉冲的先后关系可以影响突触改变的方向，效应还依赖原始强度和突触后细胞类型。
  - [**G16｜强化信号如何影响皮层纹状体突触可塑性的时间依赖性**](G-预测冗余与抽象理论/G16-Fisher-et-al-2017.md)（Reinforcement determines the timing dependence of corticostriatal synaptic plasticity in vivo，Fisher et al. 2017｜双语精读 2 页，英文原文 13 页）。在体皮层纹状体记录表明，强化信号相对皮层活动和脉冲配对的时间，会改变所观察到的突触可塑性。
  - [**G17｜资格迹与行为时间尺度上的三因子学习规则**](G-预测冗余与抽象理论/G17-Gerstner-et-al-2018.md)（Eligibility Traces and Plasticity on Behavioral Time Scales: Experimental Support of NeoHebbian Three-Factor Learning Rules，Gerstner et al. 2018｜双语精读 2 页，英文原文 16 页）。这篇综述梳理了局部神经活动如何先留下暂时痕迹，再由延迟到来的第三个信号影响长期突触改变。
  - [**G18｜分布式神经表征中计数精度的极限**](G-预测冗余与抽象理论/G18-Gardner-Medwin-Barlow-2001.md)（The Limits of Counting Accuracy in Distributed Neural Representations，Gardner-Medwin & Barlow 2001｜双语精读 11 页，英文原文 28 页）。精确求解突触前与 Hebbian 两类分布式计数模型，证明 50% Fisher 效率下可同时计数的事件数仅为 $<Z$ 或 $0.1\text{–}0.25\,Z^2$（远低于 $2^Z$ 表征容量），且等激活率下稀疏度仅助 Hebbian 模型（最优 $\alpha_{\mathrm{opt}}\approx 1/\sqrt{2Z}$），罕见重要事件须激活更多细胞。
  - [**G19｜用有限容量单元的过完备集合对自然图像做稀疏编码**](G-预测冗余与抽象理论/G19-Doi-Lewicki-2004.md)（Sparse Coding of Natural Images Using an Overcomplete Set of Limited Capacity Units，Doi & Lewicki 2004｜双语精读 13 页，英文原文 8 页）。单单元存在通道噪声与固定方差上限时，有益冗余与过完备扩增（1x→8x）显著压低自然图像重构误差、自发涌现多尺度 Gabor 感受野，并呈现「单元数增 $N$ 倍 ≈ 通道噪声降 $N$ 倍」的群体容量等价性。
  - [**G20｜运动皮层中由神经元冗余带来的学习速度最大化**](G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md)（Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy，Takiyama & Okada 2012｜双语精读 15 页，英文原文 12 页）。神经元数远大于任务维度（$N \gg T$）使解码器相关矩阵特征值通过自平均趋于各向同性，从而最大化运动适应学习速度，并以 $O(1/\sqrt{N})$ 有限样本涨落解释学习速度的饱和。
  - [**G21｜感官表征中的稀疏性与维度扩张**](G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md)（Sparseness and Expansion in Sensory Representations，Babadi & Sompolinsky 2014｜双语精读 11 页，英文原文 14 页）。随机前馈稀疏扩张按 $\Delta C\approx\sqrt{\frac{2}{\pi}|\log f|\Delta S}$ 剧烈放大类内噪声并在 $N_C^{\mathrm{sat}}=N_S/Q^2$ 处提前饱和；唯有无监督协方差 Hebb 结构化稀疏突触才能在 $\alpha_S f\ll 1$ 下令类内噪声与过剩类间重叠同步指数衰减。
  - [**G24｜贝叶斯高效编码**](G-预测冗余与抽象理论/G24-Park-Pillow-2026.md)（Bayesian Efficient Coding，Park & Pillow 2026｜双语精读 15 页，英文原文 26 页）。以先验、编码族、资源约束与后验损失泛函四要素统一高效编码与贝叶斯推断，证明白化仅是后验熵特例，惩罚大误差的损失在高信噪比下亦保留乃至增强相关性，并大幅改善丽蝇 LMC 数据拟合。
  - [**G28｜冗余表征如何助力宽神经网络泛化**](G-预测冗余与抽象理论/G28-Doimo-et-al-2022.md)（Redundant representations help generalization in wide neural networks，Doimo et al. 2022｜双语精读 6 页，英文原文 19 页）。发现在正则化且达到零训练误差的宽网络末层中，随机神经元子块形成携带相同信息、残差统计独立的“克隆”冗余表征，通过隐式集成驱动泛化误差按 $W^{-1/2}$ 衰减。
- **G01｜计算力学：模式与预测、结构与简约性**（*Computational Mechanics: Pattern and Prediction, Structure and Simplicity*，Shalizi & Crutchfield 2001｜中英对照，34 页）：将具有相同条件未来分布的历史归为因果态并构造 ε-机，证明其是兼具最大预测力、最小统计复杂度与最小转移随机性的唯一最优表示，并给出其对超额熵的上界。证据为已知精确联合分布下的纯理论证明，不含有限样本重构实验。
  - [**G27｜定义与生成组合结构**](G-预测冗余与抽象理论/G27-Elmoznino-et-al-2026.md)（Defining and Generating Compositional Structure，Elmoznino et al. 2026｜双语精读 4 页，英文原文 48 页）。用算法信息论两段编码定义新颖组合结构 C = K(m_x | m_xa, m_xb) 与多尺度剖面，证明与互信息及最大分解树定理，并经反演演化出深层嵌套字符串与统一主题图像。
- **G07｜预测学习如何提取低维潜在空间表征**（*Predictive learning as a network mechanism for extracting low-dimensional latent space representations*，Recanatesi et al. 2021｜中英对照，30 页）：直接对比「预测未来」和「重建当前」两种目标。预测训练的循环网络，内部表征更容易对齐到低维的潜在变量（如格子世界里的位置）。
  - **G02｜从感觉运动预测中无监督涌现自我中心空间结构**（*Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction*，Laflaquière & Garcia Ortiz 2019｜中英对照，16 页）：基于庞加莱位移可补偿性，用纯 MSE 一步感官预测训练孪生 MLP（无显式几何正则），验证静态一致转移仅捕获拓扑、叠加环境刚体平移则在仿射意义下涌现欧氏度量；证据限于固定朝向的 2D 平移仿真。
  - **G03｜自然视频的极坐标预测**（*Polar Prediction of Natural Videos*，Fiquet & Simoncelli 2023｜中英对照，19 页）：提出无显式光流的极坐标预测器（PP/deepPP），将卷积通道配对为复数并通过隐式线性相位外推预测下一帧。仅用像素 MSE 便在 DAVIS 与 UCF-101 上优于运动补偿和线性外推，且涌现 90° 正交滤波对；实证限于单步确定性预测与匀速假设。
- **G04｜部分可观测条件下的多视图因果表征学习**（*Multi-View Causal Representation Learning with Partial Observability*，Yao et al. 2024｜中英对照，19 页）：提出部分可观测多视图因果表征统一框架，证明每视图单编码器配合对比对齐、辅助投影熵正则与内容选择器，可在光滑双射意义下同时块辨识任意视图子集共享潜变量，并给出「可辨识代数」图判据；实验限于合成及受控基准。
- **G08｜多任务训练如何使抽象表征自然涌现**（*Abstract representations emerge naturally in neural networks trained to perform multiple tasks*，Johnston & Fusi 2023｜中英对照，42 页）：训练网络同时完成多个依赖同一组潜变量的任务，表征会变得抽象，可以跨情境线性泛化。换成随机网格标签，任务数同样增加，却不能同样有效地诱发抽象。
  - **G05｜理解神经网络中抽象表征何时涌现的数学理论**（*A Mathematical Theory for Understanding When Abstract Representations Emerge in Neural Networks*，Wang, Johnston & Fusi 2025｜中英对照，29 页）：将两层非线性网络权重优化映射为前激活分布的凸均值场问题，证明白化或目标对齐输入与小 L2 正则下，多任务全局最优必涌现抽象几何（PS=1），且单神经元模块化与否取决于激活对称性。核心证明限于输出即潜变量的两层全局解，深层仅证局部最优。
  - [**G11｜多任务学习与微调的归纳偏置：特征如何复用**](G-预测冗余与抽象理论/G11-Lippl-Lindsey-2024.md)（Inductive biases of multi-task learning and finetuning: multiple regimes of feature reuse，Lippl & Lindsey 2024｜双语精读 2 页，原文 32 页）。在论文分析的模型里，同一个特征能为多个任务服务时，某些参数惩罚会鼓励复用它。预训练后微调还有机会只保留旧特征中的一小部分。
  - [**G13｜利用共享神经子空间组合认知任务**](G-预测冗余与抽象理论/G13-Tafazoli-et-al-2025.md)（Building compositional tasks with shared neural subspaces，Tafazoli et al. 2025｜双语精读 2 页，英文原文 36 页）。猴子切换任务时，部分神经群体可以重新使用与共同感觉或动作成分有关的子空间。
  - [**G14｜认知练习中从组合式表征到特定组合的整体编码**](G-预测冗余与抽象理论/G14-Mill-Cole-2025.md)（Dynamically shifting from compositional to conjunctive brain representations supports cognitive task learning，Mill & Cole 2025｜双语精读 2 页，英文原文 24 页）。人类学习复杂任务时，组合式编码与特定规则组合的整体编码会随练习改变。后者的增强与干扰减少和表现改善有关。
  - [**G22｜非线性混合选择性如何支撑可靠的神经计算**](G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md)（Nonlinear Mixed Selectivity Supports Reliable Neural Computation，Johnston, Palmer & Freedman 2020｜双语精读 15 页，英文原文 37 页）。证明 $O$ 阶非线性混合选择性通过有效维度扩张使平方最小码距与能量比满足 $\Delta_O^2/P_O = 2O/K$，在固定脉冲或总能耗下大幅降低解码错误率，并以猕猴 LIP 数据证实其抗噪纠错作用独立于线性可分任务需求。
  - [**G23｜同时呈现复杂刺激时的消歧为何需要冗余表征**](G-预测冗余与抽象理论/G23-Johnston-Freedman-2023.md)（Redundant Representations Are Required to Disambiguate Simultaneously Presented Complex Stimuli，Johnston & Freedman 2023｜双语精读 14 页，英文原文 31 页）。证明跨脑区共享变量的冗余表征是多刺激特征绑定的数学必要条件，揭示局部 Fisher 误差与灾难性错配/阈值误差权衡下的模块化优势，以及前馈网络先高维整合再边缘化的消歧机制。
  - [**G25｜机制性数据归因：追溯大语言模型可解释单元的训练数据起源**](G-预测冗余与抽象理论/G25-Chen-et-al-2026.md)（Mechanistic Data Attribution: Tracing the Training Origins of Interpretable LLM Units，Chen et al. 2026｜双语精读 5 页，英文原文 33 页）。提出子空间 EK-FAC 机制性数据归因框架 MDA，因果验证删增 ≤10% 高重复结构样本即可双向调控 Pythia 感应头与 ICL 同步涌现。
  - [**G26｜共享梯度发现与叠加：大语言模型泛化的学习动力学**](G-预测冗余与抽象理论/G26-Mircea-et-al-2026.md)（Shared Gradient Discovery and Superposition: Learning Dynamics of Generalization in LLMs，Mircea et al. 2026｜双语精读 4 页，无开放原文 PDF）。提出共享梯度发现与叠加假说，展示样本间梯度对齐突变与 IOI 等电路分阶段涌现同步发生。（基于官方主页与 Workshop Poster）
- **G09｜共享潜在结构的任务中，神经群体的几何与最优编码**（*Neural population geometry and optimal coding of tasks with shared latent structure*，Wakhloo et al. 2026｜中英对照，32 页）：多个任务共享潜在结构时，下游读出器只见几个样本，什么样的群体几何最有用：何时应把资源集中在任务相关维度，何时应扩展表征维数。
  - [**G12｜海马与前额叶皮层中的抽象几何**](G-预测冗余与抽象理论/G12-Bernardi-et-al-2020.md)（The Geometry of Abstraction in the Hippocampus and Prefrontal Cortex，Bernardi et al. 2020｜双语精读 2 页，英文原文 36 页）。海马与前额叶的群体活动可以同时支持跨条件的抽象读出和大量具体条件的区分。
G07–G09 原在「从预测到抽象｜三篇论文的中英对照与实验解读」页，那一页保留了三篇的综合分析和实验提案。

### 还没解决的事

- A02 Memisevic 2013：解读依据的是 arXiv 预印本，TPAMI 正式版可能多了章节。
- D02 Vafa 2025：arXiv HTML 版缺了第 4 节引用的迁移结果表，相关数字没能核实。
- C04 Hillar & Sommer 2015：解读认为第 IV 节的样本数推导有误，这是模型自己核算的判断，没有查过期刊勘误。
- A13 Marchetti 2024 和 A16 Schmidt 2025 的中英对照只译了正文，附录（证明、实验细节）只在解读里概述。Schmidt 2025 是 CC BY-SA 4.0，转发译文要用同样的许可。
- A06 Klindt 2021 的「作者与谱系」有两处凭记忆写成，没有对照来源；C06 Niu 2024 解读里和原始 SMT 的类比标了「请核实」。
- 原 24 篇里「合集引用 Top k」的排名是按原 24 篇算的，没有按当前 95 篇重排。
- G21 Babadi & Sompolinsky 2014 主刊 14 页 PDF（Eqs. 1–21, Figs. 1–8）已完整核验并挂载，仅在线补充材料（SI Figs. S1–S8）未单附，对其内容严格按主刊正文陈述引述。
- D19 Guo, Liu & Gore 2026（arXiv:2609.36455v1）基于 2026 年 9 月预印本整理，后续正式发表版若有修订需同步复核。
- G26 Mircea et al. 2026（ICLR 2026 Sci4DL Workshop）：OpenReview PDF 返回 403 无法自动抓取，当前双语解读严格基于作者官方主页与 ICLR 2026 官方高清 Workshop Poster，待手动补挂原版 PDF。
- B15 Liang et al. 2026（Neuron 114(23)）：ScienceDirect 与 bioRxiv 均无法自动获取完整全文 PDF，当前双语解读严格基于 PubMed 正式摘要（PMID: 42330957）与 bioRxiv 元数据，保留原文链接待补全文。
- B13 Day et al. 2026（Developmental Science, DOI 10.1111/desc.70218）：因期刊站点下载受限，所附英文原文与全文核验基于作者公开的 arXiv:2403.03730 预印本 21 页全文 + PubMed 正式摘要，正式刊出排版细节可能略有差异。
### 主题

- 📄 [A｜位移实验的前身：内容和变换能不能分开](A-内容与变换/README.md)
- 📄 [B｜几何靠什么涌现](B-几何靠什么涌现/README.md)
- 📄 [C｜SMT 自己的谱系](C-SMT谱系/README.md)
- 📄 [D｜涌现的边界](D-涌现的边界/README.md)
- 📄 [E｜光场和相机](E-光场和相机/README.md)
- 📄 [F｜两篇立场性的文章](F-立场文章/README.md)
- 📄 [G｜预测等价性、冗余显性化与抽象涌现的数学理论](G-预测冗余与抽象理论/README.md)
- 📄 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../discussions/讨论01-隐式表征如何涌现/README.md)
- 📄 [💭 讨论 02｜光场、几何与 3DGS：预测视角时，深度在哪里？](../discussions/讨论02-光场几何与3DGS/README.md)
- 📄 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../discussions/From-Redundancy-to-Emergence.md)
