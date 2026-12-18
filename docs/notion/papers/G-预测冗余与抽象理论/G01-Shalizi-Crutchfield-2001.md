# G01｜Shalizi & Crutchfield 2001｜Computational Mechanics: Pattern and Prediction, Structure and Simplicity｜计算力学：模式与预测、结构与简约性

> Notion 原页：https://www.notion.so/43951f3253a9813e839bfee21a796f33

> 🧭 **作者与谱系**：Cosma Rohilla Shalizi（圣塔菲研究所博士，现 CMU 统计学教授）、James P. Crutchfield（圣塔菲研究所，现 UC Davis 物理系教授 & 复杂性科学中心主任）。属「圣塔菲 / UC Davis 计算力学学派」。
> **学术脉络**：计算力学奠基理论篇，证明按未来分布等价类定义的因果态与 ε-机是预测全未来的唯一最小充分统计量，区分表观预测信息 E 与真实内部记忆 C_μ；直接催生了 Crutchfield 门生 Shai/Marzen/Riechers（D03）的 Transformer 信念状态几何研究，并与 Vafa（D01）的 Myhill-Nerode 世界模型评估高度同源。
>
> **引用数量**：673 次（OpenAlex，2026-12；原 24 篇中引用 Top 3）
>

**原文**：Cosma Rohilla Shalizi, James P. Crutchfield, *Computational Mechanics: Pattern and Prediction, Structure and Simplicity*, Journal of Statistical Physics 104(3–4):817–879, 2001。[作者主页 PDF](https://bactra.org/research/cmppss.pdf)

**形式**：中文解读 + 全文中英对照，PDF 共 34 页（基于公开原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页放深度解读。）

> 📎 *pdf: `G01-shalizi-crutchfield-2001-computational-mechanics.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 预测未来最少需要记住多少过去？</b></summary>

*How little of the past must you remember to predict optimally?*

**问题与直觉 · Question**　原文 PDF · Paper 17, 25

本文是信息论的理论研究，因此本导读关注其对表征学习的意义。设想两段不同的观看历史让你对之后的画面抱有完全相同的预期。作者主张应把这类历史归为一类，称为因果态，由此构成ε机器。他们证明，在与完整过去预测得一样好的表征中，它所需记忆最少，并且除重新命名和零概率历史外唯一。

This paper is a theoretical study in information theory, so the guide reads it for representation learning. Imagine two different viewing histories that leave you expecting exactly the same future frames. Shalizi and Crutchfield argue such histories should be lumped together. The resulting classes, called causal states, form the ε-machine, which they prove needs the least memory among representations that predict as well as the full past, and is unique apart from relabeling and histories of zero probability.

**方法 · Method**　原文 PDF · Paper 15, 17

作者把所有可能的过去划分成若干类，每一类称为有效态R。若在给定R时接下来L个符号的熵低于单个符号熵的L倍，就说R捕获了模式。统计复杂度Cμ = H[R]以比特计，衡量状态类保留的记忆量。因果态只在两段历史对所有未来的条件分布（称为形态）完全一致时把它们归为一类。目标是在预测最准的前提下使Cμ最小。

The authors partition all possible pasts into classes, each class an effective state R. A state captures a pattern if it lowers the entropy of the next L symbols below L times the single-symbol entropy. Statistical complexity Cμ = H[R], in bits, measures the memory a state class keeps. Causal states group two histories exactly when their conditional distributions over all futures, called morphs, coincide. The goal is the least Cμ at maximal predictive accuracy.

**关键证据 · Evidence**　原文 PDF · Paper 25, 29

定理1表明，对任意未来长度L，以因果态为条件时后续L个符号的条件熵等于以完整过去为条件的最小值。定理2表明，任何预测同样准确的竞争表征，其统计复杂度（以比特计）都不低于因果态的Cμ。前提是离散取值、离散时间、平稳性以及已知精确分布。这以证明方式确立了最小充分性，不涉及经验数据。

Theorem 1 shows that, for every future length L, the conditional entropy of the next L symbols given causal states equals the minimum reachable from the whole past. Theorem 2 shows any rival that predicts equally well has statistical complexity at least Cμ of the causal states, measured in bits. The conditions are discrete values, discrete time, stationarity and exact knowledge of the distribution. This establishes minimal sufficiency by proof, with no empirical data involved.

**再看一步 · A second result**　原文 PDF · Paper 33–34

定理5比较统计复杂度与过剩熵E，即过去与未来之间以比特计的互信息。它证明E ≤ Cμ，且仅当因果态可由未来完全确定时取等号。对于块马尔可夫源，例如作用范围为R的自旋系统，有Cμ = E + R·hμ，其中hμ为每符号熵率。周期为p的过程满足Cμ = E = log2 p。因此可观测的过去未来信息可能低估预测者实际需要保存的记忆。

Theorem 5 compares statistical complexity with excess entropy E, the mutual information in bits between past and future. It proves E ≤ Cμ, with equality only when the causal state is fully determined by the future. For block-Markovian sources such as range-R spin systems, Cμ = E + R·hμ, where hμ is the entropy rate per symbol. Periodic processes reach Cμ = E = log2 p for period p. So observable past-future information can underestimate the memory a predictor must actually hold.

**结论边界 · Limits**　原文 PDF · Paper 8, 30, 38

最优性只针对预测所有长度的未来。定理2的注2指出，若两段历史在长度L以内的未来分布相同、之后才不同，合并二者的状态预测后续L个符号同样准确且所需记忆更少。文中列出的假设还排除了有限数据估计、连续取值、非平稳性和外部信息。这里的因果仅指休谟意义上的规律性先后，因果态未必对应干预层面的机制。

The optimality holds only for predicting futures of every length. Remark 2 to Theorem 2 notes that if two histories agree on futures up to length L but differ later, a state merging them predicts the next L symbols equally well with less memory. The listed assumptions also exclude finite-data estimation, continuous values, nonstationarity and outside information. Causality here means regular succession in Hume's sense, so a causal state need not reflect an intervention-level mechanism.

**实验设想 · Proposed test**

我们提议在一个构造的过程上训练循环网络，该过程中不同因果态的下一符号分布相同，只在更长时程上不同。操纵损失的预测时程L，固定单元数、数据和训练步数。测量隐藏状态与真实因果态的互信息（比特）及线性探针准确率。若仅长时程网络能区分这些状态，表明时程决定存储内容。若短时程网络也能区分，表明其保有多余记忆，但探针不能证明这些信息被使用。

We propose training size-matched recurrent networks on a designed process whose distinct causal states share identical next-symbol distributions and differ only at longer horizons. Manipulate the prediction horizon L in the loss, fixing units, data and training steps. Measure mutual information in bits between hidden states and true causal states, plus linear-probe accuracy. If only long-horizon networks separate the states, horizon governs stored latents. If short-horizon networks also separate them, they keep surplus memory, which a probe alone cannot show is used.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://bactra.org/research/cmppss.pdf)

</details>

## 解读

### 一句话结论

Shalizi 与 Crutchfield（2001）为「计算力学（computational mechanics）」补齐了严格的数学基础：对于任意离散值、离散时间的平稳随机过程，若将具有完全相同条件未来分布的半无限历史归为同一等价类（**因果态**），由此诱导的状态转移结构（$\epsilon$**-机**）在所有可能的历史划分中，是同时实现**最大预测力、最小记忆开销（统计复杂度** $C_\mu$**）与最小状态转移随机性**的**几乎必然唯一最优表示**。本文还从信息论上厘清了「表观预测信息」与「内部存储记忆」的本质差异，证明了超额熵 $\mathbf{E} \le C_\mu$ 以及单步熵率缩减上界 $H[S] - h[\overrightarrow{S} \mid \widehat{\mathcal{R}}] \le C_\mu$。就证据强度而言，全文是一篇高度严谨的纯数学与信息论证明论文（含 Proposition 1、Lemmas 1–8、Theorems 1–6），所有结论均建立在「过程精确联合分布已知」与严格平稳的理想前提下，**不含任何数值仿真、实证数据集实验或有限样本重构误差理论**。

### 这篇在回答什么问题

统计力学用热力学熵与自由能非常成功地刻画了「无序度」，也在相变与对称性破缺框架下分析了部分规则模式，但往往依赖人工猜测序参量、小参数微扰展开或预设空间基函数，始终缺乏一套**无须先验假设、直接让过程自我描述其内在结构与模式**的普适理论。

作者在 Section II 系统梳理了此前「什么是模式（pattern）」的几条研究脉络及其根本缺口：

- **代数路径**（Whitehead–Russell 关系算术、Krohn–Rhodes 半群分解、Grenander 生成元-键模型）：擅长刻画对称性与组合结构，但没有将其自然嵌入随机系综的统计预测框架。
- **算法信息论 / 图灵力学路径**（Kolmogorov–Chaitin 复杂度，以及 Bennett 逻辑深度、Koppel 精致度等扩展）：要求通用图灵机对单一离散序列作无误差精确复现，面临四大局限——因停机问题而**不可计算**、将**纯随机序列判为复杂度最高**（把随机性与结构混为一谈）、仅针对单条序列而非概率系综、且对噪声零容忍。
- **允许误差的模式路径**（Dennett 的「真实模式」哲学论述）：敏锐指出模式对应于「比独立假设更准的预测」以及「预测精度与模型简约性之间的权衡」（并将涌现理解为以极小精度损失换取大幅复杂度下降的模式），但停留在非形式化哲学层面，缺乏系综概率与信息论的定量刻画。
在此背景下，尽管 Crutchfield 与 Young 早在十年前就提出了因果态与 $\epsilon$-机并在动力系统、元胞自动机、湍流、滴水龙头等领域得到应用，但**核心理论缺口一直没有公开发表过严格证明**：

1. **最优性**：$\epsilon$-机是否确实是达到最大预测力的最简约表示？
2. **唯一性**：如果它是最优的，它是否是唯一的最优表示？
3. **度量关系**：$\epsilon$-机给出的内部结构复杂度 $C_\mu$，与遍历论和信息论中常见的超额熵 $\mathbf{E}$、熵率 $h_\mu$ 等度量究竟存在何种定量界限？
### 核心想法和方法

作者在 Section IIF 明确提出理想模式表示必须同时满足五项标准：**代数的**、**计算的**、**可计算的**、**因果的**以及**内在随机的**。具体形式化路径如下：

#### 1. 系综中的模式与「奥卡姆池（Occam's Pool）」

考虑取值于可数符号集 $\mathcal{A}$ 的双无限离散时间平稳随机过程 $\overleftrightarrow{S} = \dots S_{-1} S_0 S_1 \dots$（Definitions 1–2），切分为半无限过去 $\overleftarrow{S}$ 与半无限未来 $\overrightarrow{S}$。任何试图利用过去预测未来的模型，本质上都是对历史集合 $\overleftarrow{\mathbf{S}}$ 做一个互斥且完备的划分 $\mathcal{R}$，即定义可测映射 $\eta: \overleftarrow{\mathbf{S}} \to \mathcal{R}$（Fig. 1），称每个子集 $r \in \mathcal{R}$ 为**有效态（effective state）**。所有可能划分构成的集合称为**奥卡姆池（Occam's pool）**。

- **捕获模式（Definition 3）**：有效态划分 $\mathcal{R}$ 捕获了模式，当且仅当存在某个长度 $L \in \mathbb{Z}^+$，使得 $H[\overrightarrow{S}^L \mid \mathcal{R}] < L H[S]$。
- **历史教训引理（Old Country Lemma, Lemma 1）**：任何有效态划分对未来的条件熵都不可能低于直接条件化于完整半无限历史：$H[\overrightarrow{S}^L \mid \mathcal{R}] \ge H[\overrightarrow{S}^L \mid \overleftarrow{S}]$。
- **定量奥卡姆剃刀（Definition 4）**：记忆资源开销由状态类的**统计复杂度（statistical complexity）**度量：
$$
C_\mu(\mathcal{R}) \equiv H[\mathcal{R}] = -\sum_{r \in \mathcal{R}} P(\mathcal{R}=r)\log_2 P(\mathcal{R}=r)
$$

建模目标随之转化为：在所有达到 Lemma 1 预测极限的划分中，寻找 $C_\mu(\mathcal{R})$ 最小的「池中最浅点」。

#### 2. 因果态、Morph 与 $\epsilon$-机

通过等价关系 $\sim_\epsilon$ 定义**因果态映射** $\epsilon: \overleftarrow{\mathbf{S}} \to 2^{\overleftarrow{\mathbf{S}}}$（Definition 5, Fig. 2）：将对**一切**可测未来事件 $F \in \mathfrak{m}(\overrightarrow{S})$ 拥有相同条件分布的历史归入同一等价类：

$$
\epsilon(\overleftarrow{s}) \equiv \left\{ \overleftarrow{s}' \in \overleftarrow{\mathbf{S}} \;\middle|\; P(\overrightarrow{S} \in F \mid \overleftarrow{S} = \overleftarrow{s}) = P(\overrightarrow{S} \in F \mid \overleftarrow{S} = \overleftarrow{s}'),\ \forall F \in \mathfrak{m}(\overrightarrow{S}) \right\}
$$

每个因果态 $\mathcal{S}_i \in \mathcal{S}$ 对应独一无二的条件未来分布 $P(\overrightarrow{S} \mid \mathcal{S}_i)$，称为该状态的 **morph**（「未来的形状」）。过去与未来在给定因果态下条件独立（Lemma 2）；因果态是关于所有长度未来**严格齐次**的最大历史子集（Definitions 6–7, Lemma 3）。定义带观测符号标签的因果态转移概率（Definition 8, Lemma 4）：

$$
T_{ij}^{(s)} \equiv P(\mathcal{S}' = \mathcal{S}_j, \overrightarrow{S}^1 = s \mid \mathcal{S} = \mathcal{S}_i) = P(\overleftarrow{S} s \in \mathcal{S}_j \mid \overleftarrow{S} \in \mathcal{S}_i)
$$

二元组 $\{\epsilon, \mathbf{T}\}$ 即定义为该过程的 $\epsilon$**-机**（Definition 9）。当前因果态与下一个观测符号唯一决定后继因果态（Lemma 5，单丝性），且转移算子集合生成一个**幺半群（monoid）**（Proposition 1）。

#### 3. 最优性与唯一性的证明枢纽

论文将所有在任意未来长度 $L$ 上都与因果态同样预测精准的竞争划分称为**先见竞争者（prescient rivals）** $\widehat{\mathcal{R}}$（Definition 11）。核心证明支点是**细化引理（Refinement Lemma, Lemma 7, Fig. 4）**：任意先见竞争者 $\widehat{\mathcal{R}}$ 几乎处处必为因果态划分 $\mathcal{S}$ 的细化，从而存在确定性函数 $g: \widehat{\mathcal{R}} \to \mathcal{S}$ 使得 $\mathcal{S} = g(\widehat{\mathcal{R}})$ 几乎必然成立（$H[\mathcal{S} \mid \widehat{\mathcal{R}}] = 0$）。由此经数据处理不等式与链式法则，最小复杂度、几乎必然唯一性与最小转移随机性一气呵成。

### 关键结果

- **因果态的最大预测力与严格齐次性（Lemma 1–3, Theorem 1）**：因果态使过去与未来条件独立，是关于全部长度未来严格齐次的最大历史子集，且在所有 $L \in \mathbb{Z}^+$ 上达到预测不确定性下界，是预测全未来的**充分统计量**。
- **最小统计复杂度与最小充分统计量（Lemma 7, Fig. 4, Theorem 2, Definition 12）**：对一切先见竞争者 $\widehat{\mathcal{R}}$ 均有：
$$
C_\mu(\widehat{\mathcal{R}}) = H[\widehat{\mathcal{R}}] \ge H[g(\widehat{\mathcal{R}})] = H[\mathcal{S}] = C_\mu(\mathcal{S})
$$

这证明因果态是预测全未来的**最小充分统计量**，使 $C_\mu(\mathcal{P}) \equiv C_\mu(\mathcal{S})$ 成为过程固有的内在记忆度量。

- **几乎必然唯一性（Theorem 3）**：若先见竞争者同时达到 $C_\mu(\widehat{\mathcal{R}}) = C_\mu(\mathcal{S})$，则 $H[\widehat{\mathcal{R}} \mid \mathcal{S}] = 0$，除零测集外与因果态划分完全等价。
- **确定性与最小转移随机性（Lemma 5, Proposition 1, Theorem 4）**：因果态满足 $H[\mathcal{S}' \mid \mathcal{S}, \overrightarrow{S}^1] = 0$，且对所有先见竞争者满足：
$$
H[\widehat{\mathcal{R}}' \mid \widehat{\mathcal{R}}] \ge H[\mathcal{S}' \mid \mathcal{S}]
$$

- **统计复杂度严格上界于超额熵（Definition 13, Theorem 5, Corollary 3）**：定义超额熵 $\mathbf{E} \equiv I[\overrightarrow{S}; \overleftarrow{S}]$，证明：
$$
\mathbf{E} \le C_\mu
$$

等号成立当且仅当 $H[\mathcal{S} \mid \overrightarrow{S}] = 0$。在一维有限程 $R$ 块马尔可夫源中满足 $C_\mu = \mathbf{E} + R h_\mu$。

- **条件化不改变渐近熵率与控制定理（Lemma 8, Theorem 6）**：$h[\overrightarrow{S}] = h[\overrightarrow{S} \mid \widehat{\mathcal{R}}]$，且单步不确定性缩减受内部记忆硬上限约束：
$$
H[S] - h[\overrightarrow{S} \mid \widehat{\mathcal{R}}] \le C_\mu
$$

### 假设和局限

1. **论文显式依赖的六大强前提（Section VIIB）**：已知所有长度序列块的精确联合分布（不含有限样本统计推断）、离散值观测（可数符号集）、离散时间、纯一维时间序列（无空间延展）、严格平稳性、仅基于过程自身历史预测（被动自治过程，排除外部动作输入）。
2. **仅刻画「零预测损失」极端端点，尚未覆盖精度-复杂度权衡前沿**：最优性严格依赖「预测所有长度未来」。若只预测有限视界 $\overrightarrow{S}^L$ 或允许微小预测损失以换取大幅压缩（「预测前沿」，Section VIIC），本文定理尚未刻画该前沿的几何形态。
3. **隐含** $C_\mu < \infty$ **与状态空间拓扑病态性**：因果态集合 $\mathcal{S}$ 可以是可数无穷、连续统乃至 Cantor 集（Section IVA），一般非单丝隐马尔可夫模型的精确 $\epsilon$-机可能状态无限多。
4. **常见误解辨析**：「因果态」的因果是休谟式概率继起而非 Pearl 式干预因果；「确定性（Lemma 5）」指自动机单丝性而非过程无随机性；切勿把超额熵 $\mathbf{E}$ 当作系统真实存储的内部记忆 $C_\mu$。
### 和「SMT / 涌现」课题的关系

*(以下严格区分论文定理结论与面向本课题组的理论推论。)*

- **与稀疏流形变换（SMT）的关系**：$\epsilon$-机死守零预测误差、不约束状态空间的几何光滑性；SMT 则在连续高维感知流上主动引入稀疏性与局部低维光滑流形先验，相当于在「有损预测前沿」（Section VIIC）上施加几何正则化，放弃像素级高频随机细节以换取低维可微的几何坐标。
- **与光场 / 3DGS 的可辨识性及规范自由度**：Theorem 3 将规范自由度压到几乎处处唯一，严格依赖全长度未来匹配与最小状态熵 $C_\mu$。类比到 3DGS：有限训练视角等价于截断未来视界，过参数化高斯基元对应高 $C_\mu$ 的冗余先见竞争者 $\widehat{\mathcal{R}}$——它们在训练集渲染精准却违背最小复杂度约束，剪枝与多视角一致性正是在逼近多视角预测的极小充分统计量。
- **与跨纹理位移互换实验（what / where 分离）**：若模型只是对不同纹理分别记忆各自位置状态的高 $C_\mu$ 竞争者，单纹理内预测精准但跨纹理互换必然失败；只有合并同构位移算子、逼近因子化幺半群结构（Proposition 1）的表征才能通过互换测试。但纯被动最小 $C_\mu$ 在纹理-位移相关时未必自动正交解耦，仍需群等变或动作条件化约束。
- **与预测学习及表征涌现的度量**：评估表征涌现不能只看预测损失（$h_\mu$ 代理），需联合监测预测误差、隐码状态熵 $H[\mathcal{R}]$ 与单丝性残差 $H[\mathcal{R}' \mid \mathcal{R}, x_t]$，并在 $H[\mathcal{S} \mid \overrightarrow{S}] > 0$ 任务中区分表观互信息 $\mathbf{E}$ 与真实内部记忆 $C_\mu$。
### 可以动手的小实验

1. **离散隐马尔可夫过程上的「先见竞争者 vs.** $\epsilon$**-机」与** $\mathbf{E} < C_\mu$ **验证**：在黄金均值过程与偶过程（$N=10^5$）上并列对比真实因果态 $\mathcal{S}$、按无关奇偶性分裂的先见竞争者 $\widehat{\mathcal{R}}_{\text{split}}$ 以及滑窗历史块 $\mathcal{R}_L$，测量多步条件熵 $H[\overrightarrow{S}^k \mid \mathcal{R}]$、$\widehat{C}_\mu$、转移熵、单丝性残差与有限块超额熵 $\widehat{\mathbf{E}}_L$。若不依赖未来信息的划分能同时保持预测无损且 $\widehat{H}[\mathcal{R}] < \widehat{C}_\mu(\mathcal{S})$，即说明实现违背 Theorem 2 前提。
2. **周期纹理循环平移序列上的「预测前沿」与跨纹理互换测试**：构造 $K=8$ 种随机周期纹理（周期 $P=16$）与随机位移序列，训练带离散瓶颈的序列预测器 $\min \mathcal{L}_{\text{pred}} + \beta H[Z_t]$，扫描 $\beta$ 绘出经验预测前沿并测跨纹理位移互换误差。若前沿拐点处 $\widehat{H}[Z_t] \approx \log_2(KP)$ 且预测近乎无损，但跨纹理互换仍崩塌，则证伪「仅靠被动预测 + 最小统计复杂度就能自动实现 what/where 解耦」的强假说。
### 阅读指引

- **精读主线**：从 **Section IIF** 切入，依次精读 **Section IIIA–B, IIID–F**（Fig. 1, Def. 3–4, Lemma 1）→ **Section IVA–C**（Def. 5, Fig. 2, Lemma 2–5, Prop. 1）→ **Section V**（Lemma 7, Fig. 4, Theorems 1–4 及 Theorem 2 Remark 2–3）→ **Section VI**（Theorem 5–6, Lemma 8）→ **Section VIIB–C**（六大前提与预测前沿）。
- **可跳读**：Section IIA–E（哲学与跨学科铺垫）、Section IIIC（基础香农熵复习）以及 Appendices A–H（测度论与幺半群补充细节）。
### 术语表

| English | 中文 | 说明 |
|---|---|---|
| Computational Mechanics | 计算力学 | 以计算理论视角从随机过程行为中发现内在模式、信息存储与变换结构的理论框架。 |
| Causal State | 因果态 | 具有完全相同条件未来分布（morph）的半无限历史等价类 $\mathcal{S}_i \in \mathcal{S}$。 |
| Morph | 未来分布形态 | 给定因果态或历史时未来全部观测的条件概率分布 $P(\overrightarrow{S} \mid \mathcal{S}_i)$。 |
| $\epsilon$-Machine | $\epsilon$-机 | 由因果态映射 $\epsilon$ 与带标签转移概率 $\mathbf{T} = \{T_{ij}^{(s)}\}$ 组成的唯一最简最优因果模型。 |
| Effective State | 有效态 | 对历史空间做任意可测划分 $\mathcal{R}$ 所得的状态子集。 |
| Occam's Pool | 奥卡姆池 | 所有可能有效态划分构成的候选表示集合。 |
| Statistical Complexity ($C_\mu$) | 统计复杂度 | 状态分布香农熵 $H[\mathcal{S}]$，衡量过程固有的平均内部历史记忆（比特）。 |
| Prescient Rival | 先见竞争者 | 在所有未来长度 $L$ 上与因果态同样预测精准的竞争划分 $\widehat{\mathcal{R}}$。 |
| Refinement | 细化（划分） | 竞争划分几乎每个状态完全落入单一因果态内（Lemma 7）。 |
| Strict / Weak Homogeneity | 严格 / 弱齐次性 | 集合任意可测子集（或剔除零测集后）对未来具有相同条件分布。 |
| Determinism (Unifilarity) | 确定性（单丝性） | 给定当前因果态与下一观测符号，后继因果态唯一确定（$H[\mathcal{S}' \mid \mathcal{S}, \overrightarrow{S}^1] = 0$）。 |
| Minimal Sufficient Statistic | 最小充分统计量 | 可由其他一切充分统计量经确定性函数映射得到的充分统计量。 |
| Excess Entropy ($\mathbf{E}$) | 超额熵 | 半无限过去与半无限未来的互信息 $I[\overrightarrow{S}; \overleftarrow{S}]$，满足 $\mathbf{E} \le C_\mu$。 |
| Entropy Rate ($h_\mu$) | 熵率 | $\lim_{L\to\infty} \frac{1}{L} H[\overrightarrow{S}^L]$，过程固有的不可约随机性。 |
| Monoid | 幺半群 | 含单位元的半群；$\epsilon$-机转移算子生成幺半群，刻画广义对称性。 |
| Prediction Frontier | 预测前沿 | 连接零复杂度单态机与零预测损失 $\epsilon$-机的复杂度-预测力最优权衡曲线。 |
