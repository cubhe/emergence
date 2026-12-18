# G02｜Laflaquière & Garcia Ortiz 2019｜Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction｜从感觉运动预测中无监督涌现自我中心空间结构

> Notion 原页：https://www.notion.so/43951f3253a9819fb6ecec33bd14fd61

> 🧭 **作者与谱系**：Alban Laflaquière（SoftBank Robotics Europe / CNRS）、Michael Garcia Ortiz（ENSTA Paris / SoftBank Robotics，与 B02 同一通讯作者）。属「法国具身感知与感觉运动权变学派」。
> **学术脉络**：与 Caselles-Dupré et al.（B02）互为同组姐妹篇，承接庞加莱位移可补偿性思想，用极简孪生 MLP 感官预测清晰拆解拓扑涌现（MM）与仿射欧氏度量涌现（MME）的必要条件，为评估预测学习中的仿射规范自由度提供干净基准。
>
> **引用数量**：13 次（OpenAlex，2026-12）
>

**原文**：Alban Laflaquière, Michael Garcia Ortiz, *Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction*, NeurIPS 2019。[arXiv:1906.01401](https://arxiv.org/abs/1906.01401)

**形式**：中文解读 + 全文中英对照，PDF 共 16 页（基于公开原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页放深度解读。）

> 📎 *pdf: `G02-laflaquiere-2019-egocentric-spatial-structure.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 预测感觉能让机器人学会空间吗？</b></summary>

*Can predicting sensations teach a robot where its sensor is?*

**问题与直觉 · Question**　原文 PDF · Paper 1–2

作者追问，一个没有任何空间先验的智能体，能否仅靠学习预测下一刻的感觉输入，就学会传感器相对于自身基座的位置。这个直觉来自庞加莱。物体远离一米，主体向前走一米就能恢复原来的感觉，而且无论物体是什么都成立。作者认为，这种与环境内容无关的可补偿性正是空间变化的标志，并且可以锚定在运动指令上。

The authors ask whether an agent with no built-in notion of space can learn where its sensor sits relative to its own base, purely by learning to predict what it will sense next. Their intuition comes from Poincaré. If an object drifts one meter away, stepping one meter toward it restores the same view, whatever the object is. The authors argue that such content-independent compensation marks spatial change and can be grounded in motor commands.

**方法 · Method**　原文 PDF · Paper 4–5

一个共享编码器把每个运动状态m映射为三维编码h。预测器接收当前与下一时刻的编码以及当前感觉读数s，输出下一时刻的读数，只用均方误差训练。被操纵的变量是数据采集方式。环境在转移内部移动（MEM），始终不动（MM），或只在转移之间移动（MME）。Dtopo衡量h与真实传感器位置p的邻域保持程度，Dmetric衡量经仿射拟合后的距离偏差。

A shared encoder maps each motor state m to a three-dimensional code h. A predictor takes the current and next codes plus the current sensory reading s and outputs the next reading. It is trained only by mean squared error. The manipulated variable is how data are gathered. The environment moves within each transition (MEM), never moves (MM), or moves only between transitions (MME). Dtopo scores neighborhood preservation between h and true sensor position p. Dmetric scores distance mismatch after a fitted affine map.

**关键证据 · Evidence**　原文 PDF · Paper 6, 20

在离散世界中（10×10环面网格，4维平滑感觉输入，3个冗余运动维度），图2给出50次独立运行的均值。无量纲归一化差异Dtopo在MM和MME下低，在MEM下高且波动大。同样无量纲的Dmetric在MEM下高，在MM下居中，在MME下最低且离散度小。在该设定下，这表明只有当环境在一致转移之间移动时，表征才在仿射意义上获得度量规则性。

The Discrete world is a 10 × 10 toroidal grid with 4-dimensional smooth sensory input and a redundant 3-motor body. Figure 2 averages 50 independent runs in this setup. Dtopo, a unitless normalized dissimilarity, is low for MM and MME but high and variable for MEM. Dmetric, also unitless, is high for MEM, intermediate for MM, and lowest with small spread for MME. Within this setting, metric regularity up to an affine map appears only when the environment shifts between consistent transitions.

**再看一步 · A second result**　原文 PDF · Paper 8, 20

“房间中的机械臂”用三节机械臂替代网格，末端相机在杂乱的三维房间中输出768个数值（16×16 RGB像素）。同样规模的预测器无法很好地拟合未来图像，因此即使在MM和MME下损失也偏高。然而Dtopo与Dmetric在三种探索方式之间的排序大体重现。这一点很重要，因为它提示空间编码并不依赖近乎完美的预测，但存在下文讨论的例外。

The Arm in a room setup replaces the grid with a three-segment arm. Its camera returns 768 values (16 × 16 RGB pixels) inside a cluttered 3D room. Here the same predictor cannot fit future images well, so loss stays higher even for MM and MME. Yet the ordering of Dtopo and Dmetric across regimes broadly repeats. This matters because it suggests the spatial code does not require near-perfect prediction, with exceptions discussed below.

**结论边界 · Limits**　原文 PDF · Paper 8, 22

理论假设每个传感器位置对应独特的感觉读数。在机械臂房间中，相距很远的视角可能相似，此时MM训练使编码扭曲并抬高Dtopo。墙壁还提供了另一条通路。每个运动状态只看到部分图像分布，因此MEM即使没有可补偿的转移也能部分恢复拓扑。此外Dmetric依赖对真实位置拟合的回归，只说明位置可被仿射读出，并未证明预测器实际依赖位置。

The theory assumes every sensor position yields a distinct sensory reading. In the arm room this fails when distant views look alike, and MM training then twists the code and raises Dtopo. Walls offer a rival route to structure. Each motor state sees a different range of images, which lets MEM partly recover topology without compensable transitions. Dmetric also uses a regression fitted to true positions, so it shows affine readability while leaving open whether the predictor relies on position.

**实验设想 · Proposed test**

我们保留离散世界的MME采样流程，只改变转移之间发生的事，即整个网格刚性平移，或网格方块被非刚性重排，并使平均感觉变化幅度相匹配。两种条件都用150000次转移和50次运行。我们比较Dmetric，并沿拟合的仿射轴平移h，检验预测是否像真实位移那样变化。若只有平移降低Dmetric，则支持庞加莱的补偿观点。若两者相当，则更可能源于一般的环境变化。

We would keep the Discrete world MME schedule but vary what happens between transitions. The change is either a rigid grid translation or a non-rigid reshuffle of grid squares matched for mean sensory change. Both conditions use 150000 transitions and 50 runs. We compare Dmetric and also shift h along the fitted affine axis to test whether predictions move as they would for a real displacement. Lower Dmetric only under translation would support Poincaré compensation. Equal values would point to generic environmental variability.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/abs/1906.01401)

</details>

## 解读

### 一句话结论

这篇 NeurIPS 2019 论文表明：一个没有任何空间先验、未加任何显式几何正则项的朴素智能体，仅通过训练孪生多层感知机完成**一步感官预测**（纯 MSE 损失），就能够在运动编码空间中无监督地涌现出传感器自我中心位置的**拓扑结构**与**仿射意义下的欧氏度量规整性**。但这一涌现严格依赖探索协议中的两类时空不变量：仅当环境在单步运动转移期间保持静止（MM）时才涌现拓扑；只有当环境在各次一致转移之间发生刚体平移（MME）时，才涌现仿射欧氏度量。该结论在 2D 环面离散世界与 3 连杆相机房间两个仿真环境（各 50 次独立运行）中得到清晰实证，但证据边界仍局限于**固定朝向的 2D 平面平移**、仿真刚体环境与低维固定底座机构，尚未推广至 6-DoF 旋转耦合、真实机器人或他我中心（allocentric）物体表征。

### 这篇在回答什么问题

无模型强化学习难以将已有经验外推到新情境，需要从原始经验中抽象出“空间”这一世界模型；而既有空间表征学习大多依赖人工几何偏置或外部位姿监督。本文追问：**一个对外部世界毫无先验知识的朴素智能体，能否仅从原始感觉运动流** $(m, s)$ **中，无监督地涌现出自我中心空间表征？** 作者受庞加莱（Henri Poincaré）与感觉运动权变理论（SMCT）启发，假设外部欧氏空间在感觉运动流中诱导出的环境无关不变量，会作为预测学习的副产品自然涌现。

### 核心想法和方法

#### 1. 形式化设定与空间诱导的两类不变量

设静态电机配置为 $m \in \mathbb{R}^{N_m}$，感官状态为 $s \in \mathbb{R}^{N_s}$，环境状态为 $\epsilon \in \mathbb{R}^{N_\epsilon}$，传感器自我中心欧氏位置为 $p \in \mathbb{R}^{N_p}$，满足 $s = \phi_\epsilon(m)$：

1. **拓扑不变量（式 (1)）**：任意环境状态 $\epsilon$ 下，微小感官变化等价于微小外部位移：
$$
\forall \epsilon,\quad \|\phi_\epsilon(m_t) - \phi_\epsilon(m_{t+1})\| \le \mu \iff \|s_t - s_{t+1}\| \le \mu \iff \|p_t - p_{t+1}\| \le \mu
$$

对应**条件 I**：智能体需经历环境保持不变的时空一致转移 $(m_t, s_t) \to (m_{t+1}, s_{t+1})$。
2. **度量不变量（式 (2)）**：基于庞加莱的**位移可补偿性**——当环境整体发生刚体平移 $\epsilon \to \epsilon'$ 时，另一对电机状态 $m_{t'} \to m_{t'+1}$ 精确重现相同感官变化，对应等价欧氏位移向量 $\overrightarrow{p_t p_{t+1}} = \overrightarrow{p_{t'} p_{t'+1}}$：

$$
\forall \epsilon, \epsilon',\quad \begin{cases} \|\phi_\epsilon(m_t) - \phi_{\epsilon'}(m_{t'})\| \le \mu \\ \|\phi_\epsilon(m_{t+1}) - \phi_{\epsilon'}(m_{t'+1})\| \le \mu \end{cases} \iff \|(p_{t+1} - p_t) - (p_{t'+1} - p_{t'})\| \le \mu
$$

对应**条件 II**：不同次一致转移之间需经历环境刚体位移 $\epsilon \to \epsilon'$。由于 $m \mapsto p$ 独立于 $\epsilon$，稳定空间表征 $h$ 锚定在运动空间中。

#### 2. 孪生预测网络与纯 MSE 目标

权重共享的孪生编码器 $\text{Net}_{\text{enc}}$ 将 $m_t, m_{t+1}$ 映射为 $h_t, h_{t+1} \in \mathbb{R}^{N_h}$（默认 $N_h = 3$，另测 $N_h = 25$）；预测器 $\text{Net}_{\text{pred}}$ 输入 $[h_t, h_{t+1}, s_t]$ 输出 $\tilde{s}_{t+1}$，仅最小化纯 MSE 损失：

$$
\text{Loss} = \frac{1}{K} \sum_{k=1}^{K} \left\| \tilde{s}_{t+1}^{(k)} - s_{t+1}^{(k)} \right\|^2
$$

#### 3. 三种探索协议与两种几何指标

- **MEM**：转移中途环境随机移动（破坏条件 I 与 II）。
- **MM**：环境静止（满足条件 I，不满足 II）。
- **MME**：单步转移期间环境静止，转移之后环境随机刚体平移（同时满足 I 与 II）。
评估指标包括**拓扑差异度** $D_{\text{topo}}$（式 (4)）与扣除最优仿射变换 $h^{(p)} = A h + b$ 后的**度量差异度** $D_{\text{metric}}$（式 (5)）：

$$
D_{\text{topo}} = \frac{1}{N^2} \sum_{i,j=1}^{N} \frac{\|h_i - h_j\|}{\max_{k,l}\|h_k - h_l\|} \exp\!\left(-\alpha \frac{\|p_i - p_j\|}{\max_{k,l}\|p_k - p_l\|}\right)
$$

$$
D_{\text{metric}} = \frac{1}{N^2} \sum_{i,j=1}^{N} \frac{\left| \left\|h_i^{(p)} - h_j^{(p)}\right\| - \left\|p_i - p_j\right\| \right|}{\max_{k,l}\|p_k - p_l\|}
$$

### 关键结果

在两个仿真环境各 50 次独立运行中（Fig. 2–3）：

- **场景一（2D 环面离散世界，3D 冗余电机** $\to$ **2D 网格，4D 感官）**：MEM 预测损失始终偏高且隐空间杂乱；MM 与 MME 均收敛至低损失且 $D_{\text{topo}}$ 显著降低（折叠 5 对 1 运动冗余）；但仅 MME 取得极低 $D_{\text{metric}}$，经仿射投影后与规则 2D 网格几乎重合，而 MM 呈弯曲变形。
- **场景二（3 连杆相机机械臂探索 3D 房间，**$16 \times 16$ **RGB 图像）**：总体规律与场景一一致，且暴露出两项重要机制——(1) **MEM 中的边界效应**：房间墙壁限制使不同电机状态的边际感官分布随位置平滑变化，在无转移一致性时也间接泄漏部分拓扑；(2) **MM 中的感官歧义**：静态房间中远处相似图像导致 MM 流形扭结、拉高 $D_{\text{topo}}$，而 MME 的环境平移有效消歧。
- **鲁棒性（p.8，详述于附录 D、E）**：提升 $N_h = 25$ 及更换更复杂运动学形态均得到定性一致的结果。
### 假设和局限

1. **仅限固定朝向的 2D 纯平移**：未涉及 6-DoF 非交换旋转群 $SE(3)$ 与循环拓扑 $SO(3)$。
2. **全局刚体平移假设**：真实场景常含非刚体形变、独立运动物体与光照变化，式 (2) 全局可补偿性未必成立。
3. **架构内置运动-感官分工（读者推论）**：$\text{Net}_{\text{enc}}$ 只能看 $m$ 不看 $s$，本质上已施加了强架构归纳偏置。
4. $D_{\text{topo}}$ **的单向性隐患（读者推论）**：主要惩罚连续性破坏，对局部远处折叠敏感度有限，须结合 $D_{\text{metric}}$ 与可视化判断。
5. **未检验跨内容（新纹理/新房间）迁移与他我中心表征**：MME 仅平移同一环境，未测试固定 $h$ 后换全新纹理场景的泛化。
### 和「SMT / 涌现」课题的关系

*(以下对比与延展均属读者推论。)*

1. **与 SMT 的对偶与互补**：SMT 从纯感官流做稀疏编码 + 慢变池化，本文则锚定在环境无关的运动侧 $m \mapsto h$；更核心的是揭示了**拓扑 vs 度量的条件分化**——纯时间局部平滑（MM / 慢特征）原则上只锁拓扑，全局仿射欧氏度量需要跨环境状态的等价位移约束（MME）。
2. **与光场 / 3DGS 的可辨识性与规范自由度**：仅凭相对位移可补偿性，表征最多在仿射群 $h^{(p)} = A h + b$ 意义下可辨识；且 Arm in a room 中的感官歧义与边界效应，分别对应 3DGS 弱纹理几何多解性与有界相机轨迹导致的伪拓扑泄漏。
3. **与跨纹理位移互换实验（what/where 分离）**：网络拓扑天然分离了 where（$\text{Net}_{\text{enc}}(m)$）与 what（$s_t$），但原实验未在 MME 中切换场景纹理，可在课题中直接补做跨纹理零样本互换检验。
4. **表征涌现的度量方法论**：MM 与 MME 预测 MSE 相近但内部几何迥异，示范了必须用“扣除允许规范群后的商空间几何探针”而非单纯预测 Loss 来判定涌现。
### 可以动手的小实验

1. **无边界 2D 环面上的跨纹理 MME 与仿射剪切诊断**：在 2D 环面上增设 `MME-CrossTexture`（转移间同时换纹理）与 `MME-NonRigid`（转移间施加非刚体扭曲），测 $D_{\text{topo}}$、$D_{\text{metric}}$、双向 $k$-NN 保持率、仿射矩阵条件数 $\kappa(A)$ 及冻结编码器在新纹理上的预测 MSE。若 `MME-NonRigid` 仍得极低 $D_{\text{metric}}$，则证伪度量涌现源于刚体可补偿性。
2. $SE(2)$ **平面机械臂旋转耦合边界测试**：让 3 连杆机械臂同时改变位置 $(x,y)$ 与朝向 $\theta \in S^1$，测试 MME-SE2 下静态 Siamese 拼接是否能闭合 $S^1$ 圆环并维持低平移 $D_{\text{metric}}$。若出现角度撕裂，则明确划定本文架构在非交换群下的失效边界。
### 阅读指引

- **必读核心**：Abstract & §1（庞加莱直觉）→ §3（式 (1)–(2) 与条件 I/II）→ §4 & Fig. 1（Siamese 架构与 MEM/MM/MME）→ §5 & Fig. 2–3（重点读 p.7–8 边界效应与感官歧义分析）。
- **可跳读**：§2 Related work 可快速扫读；Appendices A–E 复现时再查。
### 术语表

| English | 中文 | 说明 |
|---|---|---|
| Egocentric spatial frame | 自我中心空间参考系 | 以智能体固定底座为原点的传感器位置坐标系 $p \in \mathbb{R}^{N_p}$。 |
| Allocentric representation | 他我中心表征 | 刻画外部物体相对空间配置的表征（未来工作）。 |
| SensoriMotor Contingencies Theory (SMCT) | 感觉运动权变理论 | 强调感知源于运动行动与感官变化间规律性依赖的理论。 |
| Compensability | （位移）可补偿性 | 环境位移引起的感官变化可被运动变化抵消且与内容无关。 |
| Sensorimotor invariants | 感觉运动不变量 | 外部空间在 $(m,s)$ 流中诱导出的环境无关约束。 |
| Topological invariants | 拓扑不变量 | 小感官变化等价于小外部位移的局部同胚约束（式 (1)）。 |
| Metric invariants | 度量不变量 | 跨环境刚体平移的等价位移相对距离约束（式 (2)）。 |
| Motor / Sensory state ($m, s$) | 运动 / 感官状态 | 电机配置向量与外部感受器读数向量。 |
| Redundant motor system | 冗余运动系统 | 多个不同电机状态映射到同一传感器位置的多对一机构。 |
| Siamese network | 孪生网络 | 权重共享的双份 $\text{Net}_{\text{enc}}$，将 $m_t, m_{t+1}$ 映射到同一空间。 |
| Affine transformation | 仿射变换 | $Ah+b$，本文度量不变量允许的最大规范等价自由度。 |
| MEM / MM / MME exploration | MEM / MM / MME 探索协议 | 按运动与环境移动顺序受控开关条件 I 与 II 的协议。 |
| Border effect | 边界效应 | 有界房间导致边际感官分布随位置变化而在 MEM 中间接泄漏拓扑。 |
| Sensory ambiguity | 感官歧义 | 远处不同位置产生相似观测，在 MM 中导致流形扭结，在 MME 中消歧。 |
