# G｜预测等价性、冗余显性化与抽象涌现的数学理论

> Notion 原页：https://www.notion.so/43951f3253a981f7a9e6e2e359e1cadf

计算力学的因果态（G01），感觉运动预测中的空间结构（G02），极坐标预测（G03），多视图可辨识性（G04），抽象表征涌现的数学理论（G05），Barlow 的冗余削减（G06）。G07–G09 原在「从预测到抽象｜三篇论文的中英对照与实验解读」页：预测学习压出低维潜空间（G07），多任务训练出抽象表征（G08），群体几何与少样本读出（G09）。

本组论文编号为 G01、G02……，正文里互相引用也这样写。

G10 从受限读出器的角度衡量信息，G11 问什么样的训练偏好会促使模型复用特征。  推导见 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md) 第 10 节。

G18–G24 与 G28 沿 G06 的重叠削减与神经扩容线索展开：G18 证明分布式重叠对频率计数 Fisher 统计效率的硬约束，G19 与 G20 分别从有限容量过完备稀疏编码和运动皮层相关矩阵谱各向同性化解释神经元扩增收益，G21 给出随机稀疏扩张放大类内噪声的理论反例，G22 与 G23 从非线性混合选择性最小码距和多刺激分配消歧论证高维与冗余编码的必要性，G24 则用贝叶斯高效编码统一先验、资源约束与损失泛函；新增的 G28（NeurIPS 2022）在宽卷积网络中实证携带相同信息、噪声统计独立的“克隆”冗余群体驱动 $W^{-1/2}$ 泛化改善，可与 D26–D28 对读。跨组统一推导见 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) 及 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md) 第 12–13 节。

**训练动力学归因与组合结构定义**　G25–G27 从训练数据起源与算法信息论两端衔接上述理论：G25（机制性数据归因）与 G26（共享梯度发现与叠加）接续 G08 的多任务抽象与 G11 的特征复用偏置，同时回扣 G06 的叠加竞争，分别从样本因果删增与样本间梯度对齐突变解释可解释单元与电路的分阶段涌现；G27 则接续 G01 的预测简约性谱系，用算法信息论两段编码形式化定义新颖组合结构与多尺度剖面。

- 📄 [G01｜Shalizi & Crutchfield 2001｜Computational Mechanics: Pattern and Prediction, Structure and Simplicity｜计算力学：模式与预测、结构与简约性](G01-Shalizi-Crutchfield-2001.md)
- 📄 [G02｜Laflaquière & Garcia Ortiz 2019｜Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction｜从感觉运动预测中无监督涌现自我中心空间结构](G02-Laflaquière-Garcia-Ortiz-2019.md)
- 📄 [G03｜Fiquet & Simoncelli 2023｜Polar Prediction of Natural Videos｜自然视频的极坐标预测](G03-Fiquet-Simoncelli-2023.md)
- 📄 [G04｜Yao et al. 2024｜Multi-View Causal Representation Learning with Partial Observability｜部分可观测条件下的多视图因果表征学习](G04-Yao-et-al-2024.md)
- 📄 [G05｜Wang, Johnston & Fusi 2025｜A Mathematical Theory for Understanding When Abstract Representations Emerge in Neural Networks｜理解神经网络中抽象表征何时涌现的数学理论](G05-Wang-Johnston-Fusi-2025.md)
- 📄 [G06｜Barlow 2001｜Redundancy Reduction Revisited｜再论冗余削减](G06-Barlow-2001.md)
- 📄 [G07｜Recanatesi et al. 2021｜Predictive learning as a network mechanism for extracting low-dimensional latent space representations｜预测学习如何提取低维潜在空间表征](G07-Recanatesi-et-al-2021.md)
- 📄 [G08｜Johnston & Fusi 2023｜Abstract representations emerge naturally in neural networks trained to perform multiple tasks｜多任务训练如何使抽象表征自然涌现](G08-Johnston-Fusi-2023.md)
- 📄 [G09｜Wakhloo et al. 2026｜Neural population geometry and optimal coding of tasks with shared latent structure｜共享潜在结构的任务中，神经群体的几何与最优编码](G09-Wakhloo-et-al-2026.md)
- 📄 [G10｜Xu et al. 2020｜A Theory of Usable Information Under Computational Constraints｜计算约束下的可用信息理论](G10-Xu-et-al-2020.md)
- 📄 [G11｜Lippl & Lindsey 2024｜Inductive biases of multi-task learning and finetuning: multiple regimes of feature reuse｜多任务学习与微调的归纳偏置：特征如何复用](G11-Lippl-Lindsey-2024.md)
- 📄 [G12｜Bernardi et al. 2020｜The Geometry of Abstraction in the Hippocampus and Prefrontal Cortex｜海马与前额叶皮层中的抽象几何](G12-Bernardi-et-al-2020.md)
- 📄 [G13｜Tafazoli et al. 2025｜Building compositional tasks with shared neural subspaces｜利用共享神经子空间组合认知任务](G13-Tafazoli-et-al-2025.md)
- 📄 [G14｜Mill & Cole 2025｜Dynamically shifting from compositional to conjunctive brain representations supports cognitive task learning｜认知练习中从组合式表征到特定组合的整体编码](G14-Mill-Cole-2025.md)
- 📄 [G15｜Bi & Poo 1998｜Synaptic Modifications in Cultured Hippocampal Neurons: Dependence on Spike Timing, Synaptic Strength, and Postsynaptic Cell Type｜脉冲时序、突触强度与细胞类型如何影响可塑性](G15-Bi-Poo-1998.md)
- 📄 [G16｜Fisher et al. 2017｜Reinforcement determines the timing dependence of corticostriatal synaptic plasticity in vivo｜强化信号如何影响皮层纹状体突触可塑性的时间依赖性](G16-Fisher-et-al-2017.md)
- 📄 [G17｜Gerstner et al. 2018｜Eligibility Traces and Plasticity on Behavioral Time Scales: Experimental Support of NeoHebbian Three-Factor Learning Rules｜资格迹与行为时间尺度上的三因子学习规则](G17-Gerstner-et-al-2018.md)
- 📄 [G18｜Gardner-Medwin & Barlow 2001｜The Limits of Counting Accuracy in Distributed Neural Representations｜分布式神经表征中计数精度的极限](G18-Gardner-Medwin-Barlow-2001.md)
- 📄 [G19｜Doi & Lewicki 2004｜Sparse Coding of Natural Images Using an Overcomplete Set of Limited Capacity Units｜用有限容量单元的过完备集合对自然图像做稀疏编码](G19-Doi-Lewicki-2004.md)
- 📄 [G20｜Takiyama & Okada 2012｜Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy｜运动皮层中由神经元冗余带来的学习速度最大化](G20-Takiyama-Okada-2012.md)
- 📄 [G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](G21-Babadi-Sompolinsky-2014.md)
- 📄 [G22｜Johnston, Palmer & Freedman 2020｜Nonlinear Mixed Selectivity Supports Reliable Neural Computation｜非线性混合选择性如何支撑可靠的神经计算](G22-Johnston-Palmer-Freedman-2020.md)
- 📄 [G23｜Johnston & Freedman 2023｜Redundant Representations Are Required to Disambiguate Simultaneously Presented Complex Stimuli｜同时呈现复杂刺激时的消歧为何需要冗余表征](G23-Johnston-Freedman-2023.md)
- 📄 [G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](G24-Park-Pillow-2026.md)
- 📄 [G25｜Chen et al. 2026｜Mechanistic Data Attribution: Tracing the Training Origins of Interpretable LLM Units｜机制性数据归因：追溯大语言模型可解释单元的训练数据起源](G25-Chen-et-al-2026.md)
- 📄 [G26｜Mircea et al. 2026｜Shared Gradient Discovery and Superposition: Learning Dynamics of Generalization in LLMs｜共享梯度发现与叠加：大语言模型泛化的学习动力学](G26-Mircea-et-al-2026.md)
- 📄 [G27｜Elmoznino et al. 2026｜Defining and Generating Compositional Structure｜定义与生成组合结构](G27-Elmoznino-et-al-2026.md)
- 📄 [G28｜Doimo et al. 2022｜Redundant representations help generalization in wide neural networks｜冗余表征如何助力宽神经网络泛化](G28-Doimo-et-al-2022.md)
