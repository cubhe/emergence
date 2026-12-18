# G05｜Wang, Johnston & Fusi 2025｜A Mathematical Theory for Understanding When Abstract Representations Emerge in Neural Networks｜理解神经网络中抽象表征何时涌现的数学理论

> Notion 原页：https://www.notion.so/43951f3253a9810aa29ac8d71c3e6dd2

> 🧭 **作者与谱系**：Bin Wang、W. Jeffrey Johnston（哥伦比亚大学 → 芝加哥大学）、Stefano Fusi（哥伦比亚大学 Zuckerman 研究所教授，抽象表征几何核心人物）。属「哥伦比亚大学 Fusi 神经群体几何学派」。
> **学术脉络**：Johnston & Fusi（2023，G08）的严格数学理论续篇，利用统计物理凸均值场精确证明白化/目标对齐输入下多任务必涌现 PS=1 抽象几何，并揭示单神经元模块化与否由激活函数对称性决定的规范破缺机制；与 Wakhloo & Chung（2026）互补。
>
> **引用数量**：8 次（OpenAlex，2026-12；2025 年底新作）
>

**原文**：Bin Wang, W. Jeffrey Johnston, Stefano Fusi, *A Mathematical Theory for Understanding When Abstract Representations Emerge in Neural Networks*, 2025。[arXiv:2510.09816](https://arxiv.org/abs/2510.09816)

**形式**：中文解读 + 全文中英对照，PDF 共 29 页（基于公开原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页放深度解读。）

> 📎 *pdf: `G05-wang-2025-mathematical-theory-abstraction.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 任务标签何时把隐藏层塑造成抽象几何？</b></summary>

*When do task labels force abstract geometry in hidden layers?*

**问题与直觉 · Question**　原文 PDF · Paper 2, 4

设想一个网络同时按奇偶和大小给手写数字分类。隐藏层可以把四类数字放在正方形的四个角上，此时奇偶方向在大数和小数之间保持一致。它也可以把四类数字放在四面体的顶点上。两种形状都能让线性解码器读出这两个变量。作者追问训练究竟会选中哪种几何，并论证在其任务模型下，所有全局最小值都对应前一种抽象几何。

Imagine a network that sorts handwritten digits by parity and by magnitude. Its hidden layer could place the four classes at the corners of a square, where the parity direction stays the same for small and large digits. It could also place them at the corners of a tetrahedron. A linear decoder reads both variables from either shape. The authors ask which geometry training selects, and argue that every global minimum of their task model gives the abstract, square-like one.

**方法 · Method**　原文 PDF · Paper 4–5

关键一步是用预激活替代权重。每个隐藏神经元由它对全部P个训练刺激的预激活模式h来描述。h被限制在输入核K_X的列空间内，K_X是输入两两相似度构成的矩阵。损失因此只依赖输入核与输出核。由于神经元可以互换，作者用h的分布ρ描述群体，再放宽到所有正测度，得到一个凸问题，其最优条件相当于单个神经元对平均场作出响应。

The key move replaces weights with preactivations. Each hidden neuron is summarized by its preactivation pattern h across all P training stimuli, restricted to the column space of the input kernel K_X, the matrix of pairwise input similarities. The loss then depends only on input and output kernels. Because neurons are interchangeable, the authors describe the population by a distribution ρ over h, relax it to all positive measures, and obtain a convex problem whose optimality conditions resemble one neuron responding to a mean field.

**关键证据 · Evidence**　原文 PDF · Paper 7

核心定理针对ReLU网络，条件是输入经过白化，即各输入彼此正交，隐藏神经元不少于2 × dᵧ 个，且ℓ₂正则化较弱。此时每个全局最小值的隐藏核都是b* (dᵧ · 11ᵀ + Kᵧ)，其平行性得分等于1。该得分是编码方向之间的余弦相似度，没有单位，取值在−1到1之间。梯度下降模拟达到零训练损失，得分趋近1，模拟核与理论核在不同输出维度下都吻合。

The central theorem covers a ReLU network with whitened inputs, meaning mutually orthogonal ones, at least 2 × dᵧ hidden neurons, and weak ℓ₂ regularization. Every global minimum then has hidden kernel b* (dᵧ · 11ᵀ + Kᵧ), whose parallelism score equals 1. This score is a unitless cosine similarity between coding directions, bounded between −1 and 1. Gradient-descent simulations reach zero training loss with the score approaching 1, and the simulated kernel matches the predicted one across output dimensions.

**再看一步 · A second result**　原文 PDF · Paper 11–12

第二项结果把群体几何与单个神经元的调谐区分开。对于ReLU或硬sigmoid这类阈值型非线性，隐藏神经元分成若干组，每组只与一个输出标签相连。对于tanh或线性这类奇函数非线性，最优预激活可以在一个子空间内旋转，从而出现混合选择性。两者给出的抽象核仅相差一个整体平移。因此，仅凭单细胞调谐曲线无法判断群体编码是否抽象。

A second result separates population geometry from single-neuron tuning. With threshold nonlinearities such as ReLU or hard sigmoid, hidden neurons split into groups, each connected to one output label. With odd nonlinearities such as tanh or linear units, optimal preactivations can rotate within a subspace, producing mixed selectivity. Both yield the same abstract kernel up to a global shift. Single-cell tuning curves alone therefore cannot tell whether a population code is abstract.

**结论边界 · Limits**　原文 PDF · Paper 7, 9

这一保证依赖几个前提，包括二元类别均衡、输出恰好等于潜变量，以及输入经过白化或与目标对齐。结论描述的是全局最小值，训练过程本身仍待研究。当输入中与输出正交的成分超过对齐成分时，最优核不再保持这一固定形式，模拟得到的得分也更低。对于大脑中测到的抽象编码，另一种可能是输入在学习之前就已与任务对齐。

The guarantee rests on several premises, including balanced binary classes, outputs that equal the latent variables, and inputs that are whitened or target-aligned. It describes global minima and leaves training dynamics open. When the output-orthogonal part of the input exceeds the aligned part, the optimal kernel loses this fixed form and simulations show lower scores. For abstract codes recorded in brains, another possibility is that the inputs were already aligned with the task before learning.

**实验设想 · Proposed test**

用白化输入训练两层 ReLU 网络。一组直接预测奇偶和大小，另一组预测奇偶及两个标签的异或。第二组的标签可逆，保留同样的信息。匹配宽度、正则化和训练误差，测原始两个变量的平行性与跨条件泛化。若仅大小轴的泛化变差，支持输出坐标影响抽象几何。若两组都高，需再检验输入结构与优化偏好。

Train two-layer ReLU networks on whitened inputs. One predicts parity and magnitude. The other predicts parity and the XOR of the two labels, an invertible recoding. Match width, regularization and training error. Measure parallelism and cross-condition transfer for each original variable. A selective drop on the magnitude axis would implicate output coordinates. High transfer in both groups would motivate checks on input structure and optimization bias.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/abs/2510.09816)

</details>

## 解读

### 一句话结论

本文建立了一套精确的统计物理与凸优化分析框架，将两层非线性前馈网络在权重空间中的非凸训练目标，严格映射为隐藏层神经前激活经验测度上的**凸均值场变分问题**（Eq. (13)–(19)）。基于该框架，作者在有限宽 ReLU 网络以及阈值类、奇对称类两大非线性激活族上证明：当监督多任务的输出直接对应均衡二元潜变量，且输入满足**白化（whitened）或目标对齐（target-aligned）**几何条件时，带小 $L_2$ 权重正则的损失函数的所有全局最优点都必然涌现低维抽象表征（平行度分数 $PS = 1$）。同时，作者揭示了一个关键的层级分化：种群层面的抽象几何由任务结构主导且对激活函数稳健，而单神经元层面究竟呈现模块化调谐还是混合选择性，则由激活函数的对称性决定（Fig. 7D–F）。两层网络在理想对称输入输出下的全局最优性为严格解析证明并配数值验证；深层网络（$L \ge 3$）与 RNN 因丧失凸性，仅证局部最优存在性并辅以仿真展示。

### 这篇在回答什么问题

神经科学反复观测到低维**抽象表征**（不同潜变量编码在近似正交子空间内），但**单纯的监督任务性能或高线性解码率无法解释抽象表征为何涌现**（四面体非抽象几何 $PS \sim 0$ 也能 100% 线性解码，Fig. 1A–B）。既有理论多困于无限宽核区或一维输出，无法刻画多维输出潜变量间的几何关系。本文追问：（1）怎样的输入几何、输出结构与正则条件保证多任务优化必然涌现 $PS=1$？（2）群体抽象与单神经元选择性（模块化 vs. 混合选择性）如何依赖激活函数？（3）结论能否推广到各向异性层级任务、深层网络与 RNN？

### 核心想法和方法

#### 1. 数据模型、网络与平行度分数（PS）

训练集 $\{(x_i, y_i)\}_{i=1}^P$ 中输出 $y_i \in \{\pm 1\}^{d_Y}$ 直接等同于 $d_Y$ 个二元潜变量，共 $2^{d_Y}$ 类、每类均衡 $n$ 样本（$P = n 2^{d_Y}$），输出核 $K_Y = Y^T Y$。两层网络优化带 $L_2$ 正则的 MSE（Eq. (5)）：

$$
E(W_1, W_2, b) = \|Y - W_2 \varphi(W X)\|_F^2 + \lambda_1 \|W\|_F^2 + \lambda_2 \|W_2\|_F^2
$$

隐藏层抽象度由**平行度分数** $PS$（Eq. (7)）衡量——即不同背景条件 $\alpha_1, \alpha_2$ 下改变同一潜变量所得表征位移向量的平均余弦相似度：

$$
PS_k(\alpha_1, \alpha_2) \equiv \frac{\Delta r(k; \alpha_1) \cdot \Delta r(k; \alpha_2)}{\|\Delta r(k; \alpha_1)\|_2 \|\Delta r(k; \alpha_2)\|_2}
$$

$PS$ 完全由隐藏表征核 $K_{ij} = r_i \cdot r_j$ 决定，且对加全局常数和平正缩放不变。

#### 2. 前激活测度映射与凸均值场方程

定义前激活矩阵 $H = X^T W^T = (h_1, \dots, h_M)$，消去 $W_2$ 与最小范数 $W$，得到对任意有限宽 $M$ 精确成立的有效能量（Eq. (13)）：

$$
E(h_1, \dots, h_M) = \lambda_1 \sum_{k=1}^M h_k^T K_X^+ h_k + \operatorname{tr}\!\left(\frac{\lambda_2}{\lambda_2 + \sum_{k=1}^M \varphi(h_k)\varphi(h_k)^T} K_Y\right)
$$

引入经验测度 $\rho_M = \sum_k \delta_{h_k}$ 并松弛到有限正测度空间 $\mathcal{M}_+(K_X)$，得到**凸泛函** $E[\rho]$（Eq. (15)–(16)），其充要全局最优 KKT 条件由**单神经元均值场能量**（Eq. (18)–(19)）给出：

$$
\mathcal{E}(h; \rho) \equiv \lambda_1 h^T K_X^+ h - \varphi(h)^T \frac{\lambda_2}{\lambda_2 + K[\rho]} K_Y \frac{1}{\lambda_2 + K[\rho]} \varphi(h)
$$

$$
\min_{h \in \operatorname{Range} K_X} \mathcal{E}(h; \rho^*) = 0, \qquad \operatorname{supp}(\rho^*) \subseteq \arg\min_{h \in \operatorname{Range} K_X} \mathcal{E}(h; \rho^*) \equiv \mathcal{A}(K_X, K_Y)
$$

对 ReLU 与阈值类激活，单神经元极小化归结为**协正规划**；对奇对称激活，退化为凸二次规划；一般饱和激活通过原点切线微扰 $\varphi^\delta$ 结合优超法取 $\delta \downarrow 0^+$ 极限求解。

### 关键结果

- **ReLU + 白化输入 +** $n=1$ **的唯一抽象核（§III.A, Fig. 4A–B）**：当 $\lambda_1\lambda_2 < \frac{P(P+1)}{P+2}$（原文第 7 页此处印作 $\frac{P+2}{P(P+1)}$，与同页 $b^*$ 表达式要求 $b^*>0$ 推出的条件相反；这里按 $b^*$ 的表达式写作 $\frac{P(P+1)}{P+2}$，两处必有一处是印刷错误）且宽度 $M \ge 2d_Y$ 时，所有全局最优点共享唯一表征核：
$$
K[\rho^*] = b^*(d_Y \mathbf{1}\mathbf{1}^T + K_Y), \qquad b^* = \sqrt{\frac{\lambda_2}{\lambda_1}\frac{P+1}{P(P+2)}} - \frac{\lambda_2}{P}
$$

即 $PS = 1$；最优前激活坍缩为 $2d_Y$ 条离散射线（量子化），权重秩为 $d_Y + 1$。

- **多样本类（**$n \ge 2$**）的类内神经坍缩（§III.B, Fig. 5）**：最优核呈 $b^*(d_Y \mathbf{1}\mathbf{1}^T + K_Y^0) \otimes \mathbf{1}\mathbf{1}^T$，同类样本在隐藏层坍缩到同一点。
- **目标对齐输入的不变性与竞争边界（§III.C, Fig. 4C）**：当输入核谱分解满足 $c_0 > c_Y \ge c_j > 0$ 时，最优核完全不受正交噪声 $c_j$ 影响（$PS=1$）；一旦 $c_j > c_Y$，无关输入分量引发竞争，$PS$ 明显下降。
- **两类激活函数的群体一致 vs. 单神经元分叉（§IV, Fig. 6–7）**：
  - **第一类（阈值非负，如 ReLU、HardSigmoid）**：$K = b^*(d_Y\mathbf{1}\mathbf{1}^T + K_Y)$，$PS=1$，单神经元呈**模块化调谐**（分成 $2d_Y$ 组，仅连单一输出）。
  - **第二类（奇对称，如 Tanh、Linear）**：$K = b^* K_Y$，$PS=1$，但最优支撑为连续旋转子空间，单神经元呈**混合选择性**。
- **推广（§V, Fig. 8）**：最优核集具有凸单连通模式连通性；各向异性输出核在梯度下降中诱发显著**阶段式跃迁**（Fig. 8B）；深层网络（$L \ge 3$）与 RNN 丧失凸性，但可构造出每层均呈抽象核的**严格局部极小解**（$M \ge 2d_Y$）。
### 假设和局限

1. **输出直接等于二元潜变量的强监督假设**：未处理输出与潜变量复杂非线性耦合或自监督预测损失。
2. **类别完全均衡（全部** $2^{d_Y}$ **象限齐备）与强对称输入核前提**：一旦 $c_j > c_Y$ 或类不平衡，全局最优不再保证 $PS=1$。
3. **静态全局最优分析，不覆盖 SGD 动力学**：有限宽原始权重空间仍非凸，且移除 $L_2$ 正则（$\lambda=0$）时公式失效。
4. **深层/RNN 仅证局部极小；光滑饱和激活严格收敛依赖** $M \propto \delta^{-1} \to \infty$**；不直接覆盖 GELU/Swish 等原点零斜率激活**。
5. **常见误解**：群体抽象（$PS=1$）不等于单神经元模块化；“白化输入”是高维正交化前提而非低维随机噪声。
### 和「SMT / 涌现」课题的关系

*(以下对应与延伸属读者推论。)*

1. **与 SMT 的对话**：§V 指出 $K_X^+$ 为逆 M-矩阵时两层 ReLU 等价于非负字典学习；且即使无 $L_1$ 稀疏惩罚，非负阈值激活 + $L_2$ 正则也能自动诱发离散轴对齐射线（量子化）。同时，“白化输入（消除 $c_j > c_Y$）”恰好解释了 SMT 第一阶段高维稀疏去相关为何有助于第二阶段低维流形对齐。
2. **与光场 / 3DGS 的可辨识性与规范自由度**：表征核 $K[\rho^*]$ 对应观测量不变量，测度 $\rho^*$ 对应微观规范实现；奇对称激活保留连续旋转规范自由度（单神经元不可辨识），而阈值非负截断将其破缺为离散置换+缩放（单神经元可辨识）。类比到 3DGS，物理非负约束（体密度/不透明度）与多视角正交激励共同决定了微观基元的可辨识度。
3. **与跨纹理位移互换实验（what/where 分离）**：像素空间中纹理方差常远大于微位移变化（$c_j \gg c_Y$），按 §III.C 边界，端到端两层网络不会自动涌现高 $PS$ 的 what/where 分离，除非前端先做白化/相位分解或稀疏去相关。
4. **表征涌现的三级标尺**：任务解码率（最弱）→ 表征核对齐度 & $PS$ & 权重低秩坍缩 → 单神经元射线模块化；且 Fig. 8B 为训练中“阶梯状涌现”提供了谱分离解释。
### 可以动手的小实验

1. **输入几何** $c_j / c_Y$ **竞争相变与留一象限组合泛化**：在 $d_Y=2, n=4, P=16$ 上按 Eq. (28) 扫描干扰比 $\eta = c_j/c_Y \in [0.1, 10]$ 训练两层 ReLU 网络，并测试留出 `(what=+1, where=+1)` 象限的零样本准确率。若 $\eta \ge 5$ 时线性解码率仍高但 $PS$ 与留一组合泛化同步骤降，即直接验证竞争相变边界。
2. **激活函数规范对称性破缺实验**：在 $d_Y=3$ 白化数据上对比 `ReLU`/`HardSigmoid` 与 `Tanh`/`Linear`，同步测量群体 $PS$ 与单神经元输出权重单维集中度 $\bar{S}$。若 `Tanh` 也自发收敛到 $\bar{S}>0.95$ 或 `ReLU` 未形成离散射线簇，则证伪单神经元对称性分叉预测。
### 阅读指引

- **精读主线**：§I & Fig. 1–2 → §II.B–D & Fig. 3 & Eq. (13)–(19)（方法心脏）→ §III.A, III.C–D & Fig. 4 → §IV.C & Fig. 7D–F（群体 vs 单神经元分叉）→ §VI Discussion。
- **可跳读**：§III.B 张量积细节、§IV.A–B 的 $\varphi^\delta$ 优超推导以及 §V 推广细节（记住 Fig. 8B 阶段跃迁与深层仅保局部最优即可）。
### 术语表

| English | 中文 | 说明 |
|---|---|---|
| Abstract representation | 抽象表征 | 潜变量编码在近似正交低维子空间、方向对背景不变的表征。 |
| Parallelism score (PS) | 平行度分数 | 不同背景条件下同一潜变量表征位移向量的平均余弦相似度。 |
| Representation kernel matrix | 表征核矩阵 | $K_{ij} = r_i \cdot r_j$，完全决定 $PS$。 |
| Preactivation matrix | 前激活矩阵 | $H = X^T W^T \in \mathbb{R}^{P \times M}$。 |
| Empirical measure | 经验测度 | $\rho_M = \sum_k \delta_{h_k}$，将有限宽神经元编码为序参量。 |
| Single-neuron mean-field energy | 单神经元均值场能量 | KKT 变分条件中的 $\mathcal{E}(h; \rho)$。 |
| Whitened input | 白化输入 | $X_{\text{data}}^T X_{\text{data}} = I_P$ 的高维正交化输入。 |
| Target-aligned input | 目标对齐输入 | 满足 $c_0 > c_Y \ge c_j > 0$ 的输入核谱结构。 |
| Within-class collapse | 类内坍缩 | 多样本类中同类样本在隐藏层坍缩至同一点（$\otimes \mathbf{1}\mathbf{1}^T$）。 |
| Quantization phenomenon | 量子化现象 | 神经元前激活聚集到 $2d_Y$ 条离散射线的现象。 |
| Threshold nonlinearity | 阈值非线性 | 第一类激活（负半轴为零、正半轴斜率非增，如 ReLU）。 |
| Odd-symmetric nonlinearity | 奇对称非线性 | 第二类激活（$\varphi(-z)=-\varphi(z)$，如 Tanh、Linear）。 |
| Modular tuning | 模块化调谐 | 单神经元仅响应单一潜变量并连单一输出的纯选择性。 |
| Mixed selectivity | 混合选择性 | 单神经元同时依赖多个潜变量组合的混杂调谐。 |
| Copositive programming | 协正规划 | 非负象限上的二次型非负性判定优化问题。 |
| Mode connectivity | 模式连通性 | 最优表征核集合凸且单连通的性质。 |
