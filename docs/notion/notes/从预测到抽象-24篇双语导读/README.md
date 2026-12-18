# 📚 从预测到抽象｜24 篇双语导读与 9 篇延伸阅读

> Notion 原页：https://www.notion.so/43851f3253a981c1985ddc3755f317d4

> 🔎 **一份表征能保留什么，又能让谁用起来？**
> What does a representation preserve, and who can use it?
>
> 把三个实验分开看。只凭编码能恢复位移吗？换一块纹理，同一个读出器还能用吗？把表征中的位移增加一格，预测是否会随之改变？
>
> Start with three separate tests. Can the code alone recover a shift? Can the same readout transfer to a new texture? Does changing the encoded shift by one step change the prediction as expected?
>

### 先读这四篇 · Four starting points

1. [A02｜Memisevic 2013｜Learning to Relate Images｜学习图像之间的关系：映射单元、复杂细胞与共享特征空间](../../papers/A-内容与变换/A02-Memisevic-2013.md)　从随机点看内容与变化如何分开。How can a pair of images reveal a change that neither image shows alone?
2. [G08｜Johnston & Fusi 2023｜Abstract representations emerge naturally in neural networks trained to perform multiple tasks｜多任务训练如何使抽象表征自然涌现](../../papers/G-预测冗余与抽象理论/G08-Johnston-Fusi-2023.md)　比较随机超平面与网格标签。Which families of tasks support transfer across contexts?
3. [D01｜Vafa et al. 2024｜Evaluating the World Model Implicit in a Generative Model｜评估生成模型中隐含的世界模型](../../papers/D-涌现的边界/D01-Vafa-et-al-2024.md)　下一步预测很准，换一条历史试试。Can a predictor tell which histories allow the same futures?
4. [G09｜Wakhloo et al. 2026｜Neural population geometry and optimal coding of tasks with shared latent structure｜共享潜在结构的任务中，神经群体的几何与最优编码](../../papers/G-预测冗余与抽象理论/G09-Wakhloo-et-al-2026.md)　把下游样本量纳入考虑。How do a reader’s training examples change which geometry is useful?
### 合订本 · Collected readings

**33 篇，68 页**　目录可点击。01–24 保留原文库编号。A1–A5 对应另一组读本及两篇信息论延伸，B1–B4 来自下面的字典专题。每篇两页，按问题、方法、证据、补充发现、局限和实验设想对照阅读。末节均为拟议实验。原文档中的全文译本保留在各自页面。

Each two-page guide pairs Chinese with English and ends with a proposed test. PDF references distinguish the earlier Chinese guides, the bilingual editions and the source papers. Page numbers can differ across editions.

> 📎 *pdf: `Emergence-Reader.pdf`* （Notion 附件，未随仓库导出）

### 从这次提问出发 · Reading discussion

[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)

**先读 B2 图 6b，再读 B4 命题 1。** 前者在相同变化、不同起点下交换算子，后者从光场导数读出几何。一个检验模型能否用上一段序列的规律，另一个检验观察者能否从函数中取出深度。

Start with B2, Figure 6b and B4, Proposition 1. Reusing an operator across sequences is a different test from recovering depth through derivatives.

### 上次八篇的覆盖情况 · Original shortlist

原先列出的 8 篇现在均有独立页面。A02 按 2013 年正式发表的年份归档，2011 年为预印本。G05 当前版本作者为 Wang、Johnston 与 Fusi，PDF 为 2026 年修订版。

- G06　[G06｜Barlow 2001｜Redundancy Reduction Revisited｜再论冗余削减](../../papers/G-预测冗余与抽象理论/G06-Barlow-2001.md)
- G01　[G01｜Shalizi & Crutchfield 2001｜Computational Mechanics: Pattern and Prediction, Structure and Simplicity｜计算力学：模式与预测、结构与简约性](../../papers/G-预测冗余与抽象理论/G01-Shalizi-Crutchfield-2001.md)
- A02　[A02｜Memisevic 2013｜Learning to Relate Images｜学习图像之间的关系：映射单元、复杂细胞与共享特征空间](../../papers/A-内容与变换/A02-Memisevic-2013.md)
- G02　[G02｜Laflaquière & Garcia Ortiz 2019｜Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction｜从感觉运动预测中无监督涌现自我中心空间结构](../../papers/G-预测冗余与抽象理论/G02-Laflaquière-Garcia-Ortiz-2019.md)
- A2　[G08｜Johnston & Fusi 2023｜Abstract representations emerge naturally in neural networks trained to perform multiple tasks｜多任务训练如何使抽象表征自然涌现](../../papers/G-预测冗余与抽象理论/G08-Johnston-Fusi-2023.md)
- G03　[G03｜Fiquet & Simoncelli 2023｜Polar Prediction of Natural Videos｜自然视频的极坐标预测](../../papers/G-预测冗余与抽象理论/G03-Fiquet-Simoncelli-2023.md)
- G04　[G04｜Yao et al. 2024｜Multi-View Causal Representation Learning with Partial Observability｜部分可观测条件下的多视图因果表征学习](../../papers/G-预测冗余与抽象理论/G04-Yao-et-al-2024.md)
- G05　[G05｜Wang, Johnston & Fusi 2025｜A Mathematical Theory for Understanding When Abstract Representations Emerge in Neural Networks｜理解神经网络中抽象表征何时涌现的数学理论](../../papers/G-预测冗余与抽象理论/G05-Wang-Johnston-Fusi-2025.md)
### 问题索引 · Browse by question

#### 视觉变化如何编码？ · Visual transformations

- [A01｜Cadieu & Olshausen 2012｜Learning Intermediate-Level Representations of Form and Motion from Natural Movies｜从自然影片中学习形状与运动的中层视觉表征](../../papers/A-内容与变换/A01-Cadieu-Olshausen-2012.md)　自然影片能否自行拆出形状与运动？
- [A03｜von Kügelgen et al. 2021｜Self-Supervised Learning with Data Augmentations Provably Isolates Content from Style｜基于数据增强的自监督学习可证明地把内容与风格分离](../../papers/A-内容与变换/A03-von-Kügelgen-et-al-2021.md)　仅靠数据增强能把内容与风格分开吗？
- [B01｜Le Roux et al. 2007｜Learning the 2-D Topology of Images｜从数据中学习图像的二维拓扑](../../papers/B-几何靠什么涌现/B01-Le-Roux-et-al-2007.md)　打乱像素后，相关性能找回图像网格吗？
- [B02｜Caselles-Dupré et al. 2019｜Symmetry-Based Disentangled Representation Learning requires Interaction with Environments｜基于对称性的解耦表征学习需要与环境交互](../../papers/B-几何靠什么涌现/B02-Caselles-Dupré-et-al-2019.md)　只看静态图像能学到世界的对称性吗？
- [C01｜Hénaff et al. 2019｜Perceptual Straightening of Natural Videos｜自然视频的知觉拉直](../../papers/C-SMT谱系/C01-Hénaff-et-al-2019.md)　知觉会把弯曲的视频轨迹拉直吗？
- [E01｜Levin, Freeman & Durand 2008｜Understanding Camera Trade-offs through a Bayesian Analysis of Light Field Projections｜用光场投影的贝叶斯分析理解相机设计的取舍](../../papers/E-光场和相机/E01-Levin-Freeman-Durand-2008.md)　换一个光场先验，最佳相机会变吗？
- [E02｜Levin & Durand 2010｜Linear View Synthesis using a Dimensionality Gap Light Field Prior｜利用「维度差」光场先验的线性视角合成](../../papers/E-光场和相机/E02-Levin-Durand-2010.md)　不估计深度，焦点堆栈能线性合成新视角吗？
#### 稀疏编码和神经表征 · Sparse codes and neural representations

- [B03｜Franzius et al. 2007｜Slowness and Sparseness Lead to Place, Head-Direction, and Spatial-View Cells｜慢性与稀疏性导出位置细胞、头朝向细胞和空间视野细胞](../../papers/B-几何靠什么涌现/B03-Franzius-et-al-2007.md)　运动统计怎样决定学出哪种空间细胞？
- [B04｜Whittington et al. 2020｜The Tolman-Eichenbaum Machine: Unifying Space and Relational Memory through Generalization in the Hippocampal Formation｜Tolman-Eichenbaum 机器：以泛化统一海马结构中的空间记忆与关系记忆](../../papers/B-几何靠什么涌现/B04-Whittington-et-al-2020.md)　只靠预测下一个刺激，能学出地图吗？
- [C02｜Chen et al. 2023｜Minimalistic Unsupervised Representation Learning with the Sparse Manifold Transform｜用稀疏流形变换做极简的无监督表征学习](../../papers/C-SMT谱系/C02-Chen-et-al-2023.md)　稀疏升维加谱嵌入能否媲美深度自监督？
- [C03｜Yun et al. 2021｜Transformer Visualization via Dictionary Learning: Contextualized Embedding as a Linear Superposition of Transformer Factors｜用字典学习可视化 Transformer：把上下文嵌入看作 transformer 因子的线性叠加](../../papers/C-SMT谱系/C03-Yun-et-al-2021.md)　一个无监督字典因子能读出词义吗？
- [C04｜Hillar & Sommer 2015｜When Can Dictionary Learning Uniquely Recover Sparse Data from Subsamples?｜字典学习何时能从子采样数据中唯一地恢复稀疏数据？](../../papers/C-SMT谱系/C04-Hillar-Sommer-2015.md)　学到的稀疏码何时只差置换与缩放？
#### 模型如何表示世界？ · World models and prediction

- [D01｜Vafa et al. 2024｜Evaluating the World Model Implicit in a Generative Model｜评估生成模型中隐含的世界模型](../../papers/D-涌现的边界/D01-Vafa-et-al-2024.md)　下一步全都合法，就算学会了地图吗？
- [D02｜Vafa et al. 2025｜What Has a Foundation Model Found? Using Inductive Bias to Probe for World Models｜基础模型究竟学到了什么？用归纳偏置探测世界模型](../../papers/D-涌现的边界/D02-Vafa-et-al-2025.md)　预测得准，就学到世界模型了吗？
- [D03｜Shai et al. 2024｜Transformers Represent Belief State Geometry in Their Residual Stream｜Transformer 在残差流中表征信念状态几何](../../papers/D-涌现的边界/D03-Shai-et-al-2024.md)　下一个词元预测会学到隐藏信念吗？
- [F01｜Huh et al. 2024｜The Platonic Representation Hypothesis｜立场论文：柏拉图表征假说](../../papers/F-立场文章/F01-Huh-et-al-2024.md)　不同模型正在逼近同一个世界吗？
- [F02｜Balestriero & LeCun 2024｜Learning by Reconstruction Produces Uninformative Features for Perception｜以重建为目标的学习产生对感知无信息的特征](../../papers/F-立场文章/F02-Balestriero-LeCun-2024.md)　重建得越好，表征就越能用于识别吗？
#### 预测与读出 · Prediction and readout

- [G07｜Recanatesi et al. 2021｜Predictive learning as a network mechanism for extracting low-dimensional latent space representations｜预测学习如何提取低维潜在空间表征](../../papers/G-预测冗余与抽象理论/G07-Recanatesi-et-al-2021.md)　预测下一刻输入能让隐藏地图变得可读吗？
- [G09｜Wakhloo et al. 2026｜Neural population geometry and optimal coding of tasks with shared latent structure｜共享潜在结构的任务中，神经群体的几何与最优编码](../../papers/G-预测冗余与抽象理论/G09-Wakhloo-et-al-2026.md)　哪种神经几何能让读出从少量样本中学会？
- [A4｜Schaefer, Khisti & Poor 2018｜使用独立密钥的安全广播](A4-Schaefer-Khisti-Poor-2018-使用独立密钥的安全广播.md)　两把独立密钥该怎样保护同一条广播？
- [A5｜Xu et al. 2020｜计算约束下的可用信息理论](A5-Xu-et-al-2020-计算约束下的可用信息理论.md)　算力有限时，计算能创造可用信息吗？
#### 一定需要字典吗？ · Are explicit dictionaries necessary?

- [B1｜Deng et al. 2022｜Neural Eigenfunctions Are Structured Representation Learners｜用神经网络直接学习谱坐标](../../discussions/讨论01-隐式表征如何涌现/B1-Deng-et-al-2022-Neural-Eigenfunctions-Are-Structured-Representation-Learners.md)　只保留前几维特征，检索还能准吗？
- [B2｜Miyato et al. 2022｜Unsupervised Learning of Equivariant Structure from Sequences｜从序列中无监督学习等变结构](../../discussions/讨论01-隐式表征如何涌现/B2-Miyato-et-al-2022-Unsupervised-Learning-of-Equivariant-Structure-from-Sequenc.md)　只学预测未来，能否自己找出对称结构？
- [B3｜Marchetti et al. 2024｜Harmonics of Learning: Universal Fourier Features Emerge in Invariant Networks｜不变网络何时会学出傅里叶特征](../../discussions/讨论01-隐式表征如何涌现/B3-Marchetti-et-al-2024-Harmonics-of-Learning-Universal-Fourier-Features-Emerge.md)　何时能从不变性推出傅里叶结构？
- [B4｜Sitzmann et al. 2021｜Light Field Networks: Neural Scene Representations with Single-Evaluation Rendering｜光场网络如何从颜色变化中读出深度](../../discussions/讨论02-光场几何与3DGS/B4-Sitzmann-et-al-2021-Light-Field-Networks-Neural-Scene-Representations-with-Si.md)　只拟合光线颜色，能读出深度吗？
---

### 资料来源 · Source collections

[涌现相关论文 113 篇｜解读与中英对照](../../papers/README.md)

[从预测到抽象｜三篇论文的中英对照与实验解读](../从预测到抽象-三篇论文的中英对照与实验解读.md)

- 📄 [A4｜Schaefer, Khisti & Poor 2018｜使用独立密钥的安全广播](A4-Schaefer-Khisti-Poor-2018-使用独立密钥的安全广播.md)
- 📄 [A5｜Xu et al. 2020｜计算约束下的可用信息理论](A5-Xu-et-al-2020-计算约束下的可用信息理论.md)
