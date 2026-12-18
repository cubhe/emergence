# A｜位移实验的前身：内容和变换能不能分开

> Notion 原页：https://www.notion.so/43951f3253a9819e8865ec8c9f035b0d

这一组问的是：图像里的「内容」和「变换」能不能分开表示。A01–A03 是位移实验的直接前身：复数稀疏编码的振幅和相位、乘性交互、数据增强下内容块的可辨识性。

A04 起是之后沿这条线的工作。Cohen & Welling（A04、A05）先在已知群上把「解耦」定义成不可约表示；Miyato（A08）、Koyama（A12）、Mitchel（A15）、Schmidt（A16）不再预设群，从序列或成对样本里学出分块对角的表示；Sanborn（A09）和 Marchetti（A13）讨论完备不变量和傅里叶特征为什么会涌现；Klindt（A06）用时间上的稀疏先验，Garrido（A10）和 Eastwood（A11）利用增强的结构，Keller & Welling（A07）用地形 VAE，Renner（A14）用共振器网络把场景分解成「什么」和「在哪」。

**隐式表征**　A17 问整体对称性能否约束内部计算。A18 检验运动方向的分布式编码。A19 和 A20 把任务从示例中提取出来，测试换到新输入上是否仍然有效。推导与实验设计见 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)

**动态与物理表征**　可把 A24、A25 与 A01、A18 对照阅读：A01 给出自然影片中形状与运动双路分解的早期原型，A18 测视频编码器中运动方向的线性读出与分布式干预难度，A24 进一步对比人类、猕猴 IT 与 29 个视觉网络在跨外观运动泛化上的差距（指出即便 V-JEPA2 仍缺少 IT 从外观主导渐进转向运动编码的重组），A25 则用受迫响应与三阶泰勒探针检验视频世界模型是否在不加物理损失下学出线性共振与非线性动力学，并标出单帧初态估计与瞬态碰撞失效的边界。

本组论文编号为 A01、A02……，正文里互相引用也这样写。

- 📄 [A01｜Cadieu & Olshausen 2012｜Learning Intermediate-Level Representations of Form and Motion from Natural Movies｜从自然影片中学习形状与运动的中层视觉表征](A01-Cadieu-Olshausen-2012.md)
- 📄 [A02｜Memisevic 2013｜Learning to Relate Images｜学习图像之间的关系：映射单元、复杂细胞与共享特征空间](A02-Memisevic-2013.md)
- 📄 [A03｜von Kügelgen et al. 2021｜Self-Supervised Learning with Data Augmentations Provably Isolates Content from Style｜基于数据增强的自监督学习可证明地把内容与风格分离](A03-von-Kügelgen-et-al-2021.md)
- 📄 [A04｜Cohen & Welling 2014｜Learning the Irreducible Representations of Commutative Lie Groups｜学习交换李群的不可约表示](A04-Cohen-Welling-2014.md)
- 📄 [A05｜Cohen & Welling 2015｜Transformation Properties of Learned Visual Representations｜习得视觉表征的变换性质](A05-Cohen-Welling-2015.md)
- 📄 [A06｜Klindt et al. 2021｜Towards Nonlinear Disentanglement in Natural Data with Temporal Sparse Coding｜借助时间稀疏编码，走向自然数据上的非线性解耦](A06-Klindt-et-al-2021.md)
- 📄 [A07｜Keller & Welling 2021｜Topographic VAEs learn Equivariant Capsules｜拓扑映射式 VAE 学到等变胶囊](A07-Keller-Welling-2021.md)
- 📄 [A08｜Miyato et al. 2022｜Unsupervised Learning of Equivariant Structure from Sequences｜从序列中无监督地学习等变结构](A08-Miyato-et-al-2022.md)
- 📄 [A09｜Sanborn et al. 2023｜Bispectral Neural Networks｜双谱神经网络：从数据中学出群、它的傅里叶变换和完备不变量](A09-Sanborn-et-al-2023.md)
- 📄 [A10｜Garrido et al. 2023｜Self-Supervised Learning of Split Invariant Equivariant Representations｜把表征拆成不变与等变两部分的自监督学习](A10-Garrido-et-al-2023.md)
- 📄 [A11｜Eastwood et al. 2023｜Self-Supervised Disentanglement by Leveraging Structure in Data Augmentations｜利用数据增强中的结构做自监督解耦](A11-Eastwood-et-al-2023.md)
- 📄 [A12｜Koyama et al. 2024｜Neural Fourier Transform: A General Approach to Equivariant Representation Learning｜神经傅里叶变换：等变表征学习的一般框架](A12-Koyama-et-al-2024.md)
- 📄 [A13｜Marchetti et al. 2024｜Harmonics of Learning: Universal Fourier Features Emerge in Invariant Networks｜学习的谐波：普适的傅里叶特征在不变网络中涌现](A13-Marchetti-et-al-2024.md)
- 📄 [A14｜Renner et al. 2024｜Neuromorphic visual scene understanding with resonator networks｜用共振器网络实现神经形态视觉场景理解](A14-Renner-et-al-2024.md)
- 📄 [A15｜Mitchel et al. 2024｜Neural Isometries: Taming Transformations for Equivariant ML｜神经等距：把复杂变换驯服成潜空间里的等距映射](A15-Mitchel-et-al-2024.md)
- 📄 [A16｜Schmidt et al. 2025｜Equivariance by Contrast｜用对比学习求等变：从无标注的有限群作用中学到可辨识的等变嵌入](A16-Schmidt-et-al-2025.md)
- 📄 [A17｜Shahverdi et al. 2026｜Identifiable Equivariant Networks are Layerwise Equivariant｜可辨识的等变网络具有逐层等变性](A17-Shahverdi-et-al-2026.md)
- 📄 [A18｜Joseph et al. 2026｜Interpreting Physics in Video World Models｜视频世界模型如何表征物理量](A18-Joseph-et-al-2026.md)
- 📄 [A19｜Hojel et al. 2024｜Finding Visual Task Vectors｜寻找视觉任务向量](A19-Hojel-et-al-2024.md)
- 📄 [A20｜Todd et al. 2024｜Function Vectors in Large Language Models｜大语言模型中的函数向量](A20-Todd-et-al-2024.md)
- 📄 [A21｜Hu et al. 2026｜Language Models Represent and Transform Concepts with Shared Geometry｜语言模型表征和变换概念时共享的几何结构](A21-Hu-et-al-2026.md)
- 📄 [A22｜Wei et al. 2026｜PixelUMM: Encoder-Free Unified Image and Video Understanding and Generation｜PixelUMM 如何直接从像素统一图像与视频的理解和生成](A22-Wei-et-al-2026.md)
- 📄 [A23｜Brown et al. 2026｜Unbundling Multimodal Vision Encoding｜拆解多模态模型中视觉编码的作用](A23-Brown-et-al-2026.md)
- 📄 [A24｜Dunnhofer et al. 2026｜Primate vision reveals a missing principle for robust dynamic AI｜灵长类视觉揭示鲁棒动态 AI 缺失的计算原理](A24-Dunnhofer-et-al-2026.md)
- 📄 [A25｜Li et al. 2026｜Physical Laws without Physics Loss? Probing Learned Dynamics in Video World Models through Forced Response｜无物理损失也能学出物理定律吗？通过受迫响应探测视频世界模型的习得动力学](A25-Li-et-al-2026.md)
