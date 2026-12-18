# B04｜Whittington et al. 2020｜The Tolman-Eichenbaum Machine: Unifying Space and Relational Memory through Generalization in the Hippocampal Formation｜Tolman-Eichenbaum 机器：以泛化统一海马结构中的空间记忆与关系记忆

> Notion 原页：https://www.notion.so/43851f3253a9817eb972f9a53caae41f

> 🧭 **作者与谱系**：James C. R. Whittington（牛津大学 / 斯坦福，现牛津 PI）、Timothy Muller、Neil Burgess（UCL）、Timothy E. J. Behrens（牛津 / UCL 认知神经科学领军人物）等。属「牛津/UCL 海马计算与结构泛化学派」。
> **学术脉络**：将海马空间导航与抽象关系记忆统一为“结构转移（网格细胞）× 感觉内容（外积合取绑定）”的预测机器（TEM），承接 Franzius（B03）等空间细胞理论，并成为连接生物记忆、what/where 分解与大模型世界模型（D01、D03）的里程碑文献。
>
> **引用数量**：834 次（OpenAlex，2026-12；原 24 篇中最高引）
>

**原文**：Whittington, Muller, Mark, Chen, Barry, Burgess, Behrens, *The Tolman-Eichenbaum Machine: Unifying Space and Relational Memory through Generalization in the Hippocampal Formation*, Cell 183(5):1249–1263, 2020。[PMC 页面](https://pmc.ncbi.nlm.nih.gov/articles/PMC7707106/)

**形式**：中文解读 + 全文中英对照（含 STAR Methods），PDF 共 61 页。**许可**：CC BY 4.0。全文中英对照在 PDF 里，本页只放解读。

> 📎 *pdf: `B04-whittington-2020-tem.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 只靠预测下一个刺激，能学出地图吗？</b></summary>

*Can predicting the next sensation alone teach a map?*

**问题与直觉 · Question**　对照 PDF · Reading edition 1, 9

论文主张，空间导航与关系记忆可以归为同一个问题，即在转移规则相同、节点上物体不同的图上预测下一个感觉观测。设想一棵家族树，只被告知 Emily 是 Bob 的女儿，你就能推出她是 Alice 的孙女、Cat 的侄女。导读概括的核心主张是，把结构与内容分开，再在海马记忆里绑定，就能实现这类推断，并出现熟悉的细胞类型。

The paper proposes that spatial navigation and relational memory are one problem. In both, the task is to predict the next sensation on graphs that share transition rules but carry different objects. Consider a family tree. Told only that Emily is Bob's daughter, you can infer she is Alice's granddaughter and Cat's niece. The guide summarizes the core claim. Separating structure from content, then binding them in hippocampal memory, yields such inference along with familiar cell types.

**方法 · Method**　对照 PDF · Reading edition 1–2

每一步，智能体只看到 45 类独热物体中的一个 x 和所走动作 a。抽象位置 g 对应内侧内嗅皮层，按 gₜ = f_g(gₜ₋₁ + Wₐgₜ₋₁) 做路径积分，动作权重 Wₐ 在所有环境间共享。海马变量 p 用外积把 g 与 x 绑定。赫布权重 M 在共同激活时快速写入，每进新环境清零。网络权重靠随时间反向传播慢慢学会如何使用 M。

At each step the agent sees one of 45 object classes x, coded one-hot, and the action a it took. Abstract location g, mapped to medial entorhinal cortex, updates by path integration, gₜ = f_g(gₜ₋₁ + Wₐgₜ₋₁). The action weights Wₐ are shared across environments. Hippocampal p binds g and x through an outer product. Hebbian weights M strengthen between co-active units and are reset in each new environment. Slow backpropagation through time teaches the network how to use M.

**关键证据 · Evidence**　对照 PDF · Reading edition 2

导读报告，重映射并非随机。指标 gridAtPlace 是网格细胞在位置细胞峰值处的发放率，在两个环境间求相关。数据集 1 含 7 只大鼠，严格标准下 115 对，r = 0.322，p < 0.01。数据集 2 含 4 只小鼠，比较真实与虚拟环境，64 对，r = 0.273，p < 0.05。模型给出 r = 0.31。这说明存在中等强度的非随机关联，不能证明网格输入决定位置野。

The guide reports that remapping is nonrandom. The metric gridAtPlace is a grid cell's firing rate at a place cell's peak, correlated across two environments. Dataset 1 had 7 rats, and under strict criteria 115 pairs gave r = 0.322, p < 0.01. Dataset 2 had 4 mice and compared real with virtual environments, and 64 pairs gave r = 0.273, p < 0.05. The model gave r = 0.31. This shows a moderate nonrandom association and does not show that grid input sets place fields.

**再看一步 · A second result**　对照 PDF · Reading edition 2, 7

图 1H–1I 给出行为层面的结构判据。示例图中，若已知结构，只需 18 步访问全部节点，就能推断全部 42 条连接。导读报告，在没见过的传递性推理、家族树和二维图上，TEM 第二次访问某节点即可预测其内容，即使经由新边返回。准确率跟随已访问节点比例上升，比跟随已走边比例更紧密。这把结构推断与死记转移区分开来。

Figure 1H–1I offers a behavioral test of learned structure. On an example graph, an agent that knows the structure can infer all 42 links after only 18 steps, once every node has been seen. The guide reports that on unseen transitive, family-tree and 2D graphs, TEM predicts a node's content on a second visit, even when it returns via a new edge. Accuracy tracks the fraction of nodes visited more closely than the fraction of edges traversed. This separates structural inference from rote memory of transitions.

**结论边界 · Limits**　对照 PDF · Reading edition 2

感觉输入是逐节点独立抽取、无噪声的随机标签，动作也直接给定，因此模型从未自行从统计中发现位移。外积合取、通路层级和吸引子设置都写进了架构，导读认为网格涌现只对这套设计成立。导读还指出，六边形网格有时会学成方形，取决于正则化。重映射分析只有 7 只大鼠和 4 只小鼠，配对细胞不一定同时记录，个体差异可能扭曲相关。

Sensory inputs are noise-free random labels drawn independently for each node, and actions are supplied, so the model never discovers displacement from raw statistics. Outer-product binding, stream hierarchy and attractor settings are built into the architecture, so the guide argues that emergent grids are shown only for this design. It also notes that hexagonal grids sometimes become square, depending on regularization. The remapping analysis used only 7 rats and 4 mice, and paired cells were not always recorded simultaneously, so animal-level differences could distort the correlation.

**实验设想 · Proposed test**

我们提议在四连通二维图上训练 TEM，操纵相邻节点物体是独立随机标签还是空间相关。对照固定图大小、45 类物体、动作和训练步数。指标是留出环境中线性与非线性探针从 g 读坐标的 R²，及 g 跨环境移植后的预测准确率。若仅独立标签下移植准确率高，g 携带可用结构。若相关输入抬高 R² 却压低移植准确率，g 依赖感觉捷径。

We propose training TEM on 4-connected 2D graphs while manipulating whether neighboring nodes carry independent labels or spatially correlated objects. The control fixes graph size, the 45 object classes, actions and training steps. Metrics are held-out linear and nonlinear probe R² for node coordinates from g, plus prediction accuracy after transplanting g across environments. If transplant accuracy is high only with independent labels, g carries usable structure. If correlated input raises R² but lowers transplant accuracy, g leans on sensory shortcuts.

页码依中英对照读本的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7707106/)

</details>

## 解读

### 一句话结论

TEM 把空间导航和关系记忆统一成同一个问题：在共享结构、感觉内容各不相同的图上，做下一步感觉预测。模型把「结构（where，$\mathbf{g}$，对应 MEC）」和「内容（what，$\mathbf{x}$，对应 LEC）」分开编码，再用海马的合取记忆（$\mathbf{p}$）把两者绑在一起。训练之后，$\mathbf{g}$ 里自发出现网格、条带、边界、物体向量细胞，$\mathbf{p}$ 里出现会重映射的位置细胞。模型还预测重映射并不随机，这一点在两组真实数据里得到了中等强度的支持（相关 $r\approx0.27$–$0.32$，置换检验 $p<0.05$）。

### 这篇在回答什么问题

海马既管空间（位置细胞、网格细胞），也管非空间的关系记忆（传递性推理、社会层级）。作者问的是：有没有一个统一的计算原理，既能解释这些看似「专门为空间定制」的细胞类型，又能解释动物在新环境里只看一眼就能推断的能力？他们给出的回答是结构泛化：不同环境共享同一套转移规则（图结构），只是每个节点上的感觉内容不同。学会了规则，新环境就只剩下记住「什么在哪里」。

### 核心想法和方法

任务（STAR Methods「Task details」）：智能体在图上被动游走，每步只看到当前节点的感觉对象 $\mathbf{x}_t$（45 类之一，独热编码）和所走的动作 $\mathbf{a}_t$，要预测下一个 $\mathbf{x}$。每个节点的感觉对象是有放回随机抽取的，所以相邻节点之间没有感觉相关。作者有意这样设计，好让学到的表征只能来自转移结构。

生成模型按时间分解为（Method Details「Generative architecture」）：

$$
p_\theta(\mathbf{x}_{\le T},\mathbf{p}_{\le T},\mathbf{g}_{\le T})=\prod_{t=1}^{T}p_\theta(\mathbf{x}_t\mid\mathbf{p}_t)\,p_\theta(\mathbf{p}_t\mid\mathbf{M}_{t-1},\mathbf{g}_t)\,p_\theta(\mathbf{g}_t\mid\mathbf{g}_{t-1},\mathbf{a}_t)
$$

- $\mathbf{g}_t$：抽象位置，是一个 RNN 状态。转移为 $\mathbf{g}_t=f_g(\mathbf{g}_{t-1}+\mathbf{W}_a\mathbf{g}_{t-1})$，其中 $\mathbf{W}_a$ 是每个动作各一套的可学习权重，所有环境共用。
- $\mathbf{p}_t$：海马的合取表征。推断时它的均值是 $f_p(\tilde{\mathbf{g}}_t\odot\tilde{\mathbf{x}}_t)$。两个固定矩阵 $\mathbf{W}_{\text{repeat}}$ 和 $\mathbf{W}_{\text{tile}}$ 的安排，使这个逐元素乘积恰好等于 $\mathbf{g}$ 与压缩后 $\mathbf{x}$ 的外积再拉平成向量（图 S4 左下）。
- $\mathbf{M}_t$：海马内的赫布权重，每进一个新环境就清零，按下式快速写入：
$$
\mathbf{M}_t=\lambda\mathbf{M}_{t-1}+\eta(\mathbf{p}_t-\hat{\mathbf{p}}_t)(\mathbf{p}_t+\hat{\mathbf{p}}_t)^\top
$$

其中 $\hat{\mathbf{p}}_t$ 是由推断出的 $\mathbf{g}$ 生成的预测，$\lambda,\eta$ 分别控制遗忘和写入。读出时用吸引子迭代 $\mathbf{h}_\tau=f_p(\kappa\mathbf{h}_{\tau-1}+\mathbf{M}_{t-1}\mathbf{h}_{\tau-1})$，迭代 5 次。输入既可以是 $\tilde{\mathbf{g}}$（由位置回忆内容），也可以是 $\tilde{\mathbf{x}}$（由内容回忆位置，用来校正路径积分的漂移）。

训练分两层。网络权重（$\mathbf{W}_a$、各 MLP）在许多环境上用 BPTT 慢慢学，截断长度 25 步。赫布权重 $\mathbf{M}$ 在每一步前向计算里快速更新，梯度穿过它回传，所以反向传播学会的是「怎样用赫布记忆」。概率版的目标是 ELBO；实际实现只用均值，损失为 $L=\sum_t L_{x_t}+L_{p_t}+L_{g_t}$，即交叉熵加上推断变量与生成变量之间的平方误差（「Optimization」一节）。模型有 5 个并行通路（stream），每个通路的感觉输入用各自学到的指数核做时间平滑，近似 LEC 中报道的拉普拉斯变换，由此形成多尺度层级。

### 关键结果

1. **结构泛化**（图 3）：在没见过的传递性推理、家族树、二维图上，TEM 第二次访问某个节点就能预测其内容，即使这次是从一条新边回来的（图 3D）。预测表现随「已访问节点比例」上升，而不是随「已走过的边」上升（图 3F，对照图 1H–1I 中的节点智能体与边智能体）。
2. **网格与条带细胞**（图 4A–4D）：二维随机游走下，$\mathbf{g}$ 出现多模块、多相位的网格样单元和条带单元。跨环境时网格分数高度相关（图 4F 图例为 0.92）。单元两两之间的空间相关结构也跨环境保持（图 4G：模型约 0.86，真实数据集 1/2 为 0.55/0.95）。$\mathbf{p}$ 的这种保持弱得多（图 4H：模型约 0.53，数据 0.31/0.16）。这些数字读自图 4F–4H 的图例；数据的两组数与 STAR Methods 正文给出的 r = 0.55/0.95、0.31/0.16 一致。
3. **行为统计决定细胞类型**（图 5）：智能体偏好接近物体时，$\mathbf{g}$ 出现对所有物体都成立的物体向量细胞，$\mathbf{p}$ 出现只对特定物体成立的地标细胞；偏好贴边时出现边界细胞。
4. **重映射不随机**（图 6，正文与 STAR「Quantification」）：gridAtPlace 指标跨环境相关。数据集 1（Barry 2012，7 只大鼠）严格标准下 115 对，$r=0.322$，$p<0.01$；宽松标准下 255 对，$r=0.63$。数据集 2（Chen 2018，4 只小鼠，真实环境对虚拟环境）64 对，$r=0.273$，$p<0.05$；148 对，$r=0.544$。模型本身给出 $r=0.31$。另一指标 minDist 在数据集 1 显著，在数据集 2 只是接近显著（$p=0.0524$）。
5. **非空间任务**（图 7）：在 Sun et al. (2020) 的「每 4 圈奖励一次」任务里，TEM 的海马层出现空间细胞、圈特异的 chunking 细胞和计数细胞。MEC 层出现编码「4 圈」任务结构的细胞，这一点是模型给出的预测，原实验没有记录 MEC。两个感觉不同的环境之间，ESR 相关集中在高值一侧并显著高于打乱对照，空间相关的分布则更均匀，即「空间重映射、圈特异性保持」，模型和小鼠数据的结果一致（图 7F–7G）。
### 假设和局限

- 感觉输入是独立同分布的随机标签，没有噪声，动作也直接给定。因此模型面对的是「带标签的位移」，而不是从像素统计里自己发现位移。作者明说这是有意的控制（「Task details」）。
- 主要细胞类型的结论都是定性的，靠展示发放率图，没有给出像「多少比例单元的网格分数超过阈值」这样的统计。作者也承认六边形网格并不总出现，有时会学成方形，是六边形还是方形取决于正则化（「Hexagons versus squares」）。
- 架构里写进了很强的先验：外积式的合取、按通路分层、$\mathbf{M}$ 的上三角块结构、吸引子迭代次数随通路递减。我认为「网格从两条约束中涌现」这个说法，应当理解为「在这套架构下涌现」，不能看成对一般网络的结论。
- 重映射分析：动物数很少（7 只加 4 只），配对的位置细胞和网格细胞不一定同时记录，效应量也中等。作者给出的解释是，相关不完美是因为存在多个网格模块（正文「看似随机的海马重映射之下，结构知识得以保留」一节，以及 STAR Methods 中的「Note」段）。这个解释合理，但本文没有直接检验。
- 原文有一处图号笔误：「A Mechanistic Understanding…」一节写 Figure 5C bottom，按内容应为图 7C。补充表 S1–S4 不在 PMC 页面上。
### 和「SMT / 涌现」课题的关系

- **位移实验的直接前人工作。** TEM 正是「what 与 where 分开编码，位移编码在不同纹理之间复用」：$\mathbf{W}_a$ 在所有感觉配置之间共享，内容只存进每个环境各自的 $\mathbf{M}$。你推导的互换成功率下界，可以拿 TEM 的「首次呈现、经新边回访的预测准确率」（图 3D）作为实验对照量。区别在于 TEM 的动作是给定的独热向量，你的设定里位移需要从观测中推断。
- **规范自由度与商空间。** 我认为：同一通路内把 $\mathbf{g}$ 的单元重新排列，同时相应地排列 $\mathbf{W}_a$ 和后续权重，模型的行为不变；换一个随机种子，单元的编号和各自的网格相位也会不同。由于 $f_g$ 的截断和外积式合取都是逐元素的，可容许的变换比「任意可逆线性变换」窄，但单个单元的身份和绝对相位仍然不可辨识。论文实际拿来检验泛化的，是二阶量：单元两两之间的相关结构（图 4G），以及网格与位置细胞之间的相位关系（gridAtPlace）。这正好是「去掉坐标选择之后剩下的量」。我认为这是「Splats are measurements」一个很好的神经科学类比：位置细胞像载体，网格相位关系才是可辨识的结构。
- **相机分解。** 我认为可以这样类比：$\mathbf{p}=\text{vec}(\mathbf{g}\otimes\mathbf{x}_c)$ 是一个双线性的「变换 × 内容」模型，形式上接近 $I=\Phi(\theta)L$：$\mathbf{g}$ 对应 $\theta$，记忆 $\mathbf{M}$ 存的是 $L$。TEM 也明确区分了「由路径积分推断」和「由记忆检索」两条来源，对应你的「推断的」和「测到的」。
- **度量候选。** 论文给出三种现成的测量。可迁移：跨环境的网格分数相关、单元两两相关结构的保持程度。节点曲线对边曲线：表现应当跟着已访问节点走，而不是跟着已走过的边走，这是一个行为层面的「结构已涌现」判据。线性可读：作者没有做探针，这正好可以补上。
- **与 Othello-GPT 的对照。** 两者都是靠下一步预测得到世界状态。区别在于 TEM 的因子化写在架构里，Othello-GPT 的表征是从通用 Transformer 里涌现的。据我所知，作者后来的 TEM-t（Whittington et al., ICLR 2022）把 TEM 改写成带循环位置编码的 Transformer，可以作为连接两边的桥梁。
### 可以动手的小实验

1. **玩具光场上的 TEM-lite。** 世界取 5×5 视角，每个视角对应一块随机纹理（即 $\mathbf{x}$），动作为上下左右四个方向的视角移动。用 PyTorch 写一个最小版本：$\mathbf{g}_t=\mathrm{ReLU}(\mathbf{W}_a\mathbf{g}_{t-1})$；$\mathbf{p}=\text{vec}(\mathbf{g}\otimes\mathbf{x})$；$\mathbf{M}$ 用上面的赫布规则；用 $\mathbf{g}$ 检索 $\mathbf{p}$ 再读出 $\mathbf{x}$。在纹理集 A 上训练，在纹理集 B 上测量两样东西：首次经新边回访的预测准确率，以及「准确率对已访问节点比例」和「准确率对已走边比例」两条曲线。预期在 B 上，准确率紧跟节点比例。如果准确率只跟边比例走，说明 $\mathbf{W}_a$ 没有学到可迁移的结构，位移编码不能跨纹理互换。
2. **规范自由度检验。** 用不同随机种子训练两次，比较两次的 $\mathbf{g}$。单元之间一一对应的相关应当很低，但两次的「位置 × 位置」表征相似矩阵（RSA）应当接近，CCA 的典型相关也应当高。再对 $\mathbf{g}$ 做线性探针读出 $(i,j)$ 坐标。如果 RSA 一致而单元不一致，就支持「可辨识的是商空间」；如果连 RSA 都不一致，说明结构本身没学稳。
### 阅读指引

先看图 1 和图 2，再读 Results 的前三小节，弄清任务和架构。接着看图 3（泛化）、图 4（网格与位置细胞）、图 6（重映射检验）。图 5 和图 7 可按兴趣选读。STAR Methods 中最值得读的是「Generative architecture」「Inference architecture」「Memories」「Optimization」，以及「Summary of model key points」这一节，它像一份 FAQ，澄清了常见误解。数据分析部分（Quantification）只在关心统计细节时读。

本 PDF 没有翻译的部分：Key Resources Table（软件为 MATLAB 2016b、Python 3.6.1、TensorFlow 1.9 等），资源与数据可得性（代码在 [github.com/djcrw/generalising-structural-knowledge](https://github.com/djcrw/generalising-structural-knowledge) ），作者贡献，利益声明。补充表 S1–S4（权重清单、各变量维度、各动物细胞数、重映射统计在所有参数组合下的稳健性）只在 Cell 的补充 PDF 里，PMC 页面没有收录，本文也未译。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| Tolman-Eichenbaum machine (TEM) | Tolman-Eichenbaum 机器 | 本文模型 |
| structural generalization | 结构泛化 | 把共享的转移规则迁移到新环境 |
| factorization | 因子分解 | 结构与感觉内容分开表征 |
| conjunction / conjunctive code | 合取 / 合取编码 | $\mathbf{p}$ 绑定 $\mathbf{g}$ 与 $\mathbf{x}$ |
| abstract location | 抽象位置 | $\mathbf{g}$，对应 MEC |
| grounded variable | 落地变量 | $\mathbf{p}$，对应海马 |
| path integration | 路径积分 | 由动作序列更新位置 |
| loop closure | 闭环 | 经新路径回到旧节点仍能认出 |
| first presentation inference | 首次呈现推断 | 第一次遇到就推断正确 |
| Hebbian weights | 赫布权重 | $\mathbf{M}$，快速写入 |
| network weights | 网络权重 | 反向传播慢速学习 |
| attractor network | 吸引子网络 | 记忆检索 |
| remapping | 重映射 | 位置细胞在新环境中位置改变 |
| realignment | 重新对齐 | 网格相位或朝向改变 |
| grid module | 网格模块 | 同尺度的网格细胞群 |
| object vector cell | 物体向量细胞 | 在物体某方向某距离处发放 |
| landmark cell | 地标细胞 | 海马中只对特定物体的向量细胞 |
| gridAtPlace | gridAtPlace | 网格细胞在位置细胞峰值处的发放率 |
| event specific rate (ESR) | 事件特异发放率 | 衡量圈特异性 |
| stream | 通路 | 不同时间尺度的并行模块 |
| evidence lower bound (ELBO) | 证据下界 | 训练目标 |
| backpropagation through time (BPTT) | 随时间反向传播 | 截断 25 步 |
| place field | 位置野 | 位置细胞的发放区域 |
| lap specificity | 圈特异性 | 4 圈任务中只在某一圈发放 |
| latent state | 隐状态 | 感觉相同、任务位置不同的状态 |
