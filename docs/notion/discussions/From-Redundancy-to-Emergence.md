# From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws

> Notion 原页：https://www.notion.so/43951f3253a9818c9f02c56ef40fefcf

> 🔬 **专题主线｜Executive Synthesis**
> **中文主线**：本专题追踪一条横跨计算神经科学、统计物理学习理论与现代深度学习表征理论 65 年的深层主线——**为什么生物大脑与人工神经网络在早已具备足够表征容量无损保存输入之后，依然需要大规模扩张神经元数量与隐状态维度？**以 Horace Barlow 从 1961 年“压缩式冗余削减”向 2001 年“高维稀疏显性化与重叠削减”（[G06｜Barlow 2001｜Redundancy Reduction Revisited｜再论冗余削减](../papers/G-预测冗余与抽象理论/G06-Barlow-2001.md)）的范式转向为原点，我们系统贯通了统计计数效率极限（G18）、有限容量过完备稀疏编码（G19）、运动皮层冗余与学习加速（G20）、感官稀疏扩张权衡（G21）、非线性混合选择性与多刺激消歧（G22, G23）、贝叶斯高效编码统一框架（G24）、自监督去相关学习（D16）、真实 LLM 中的稀疏探测与特征分裂（D17），以及表征叠加诱导的普适神经缩放律与连续相变（D18, D19）。在此基础上，本专题与 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](讨论01-隐式表征如何涌现/README.md) 第 12–13 节的 **Jacobian Lens**、**Fisher 信息几何**与**预测等价**框架展开批判性对话，严格检验并修正不依赖预定义特征字典的几何标度假说。
>
> **English Thread**: This cross-paper synthesis investigates a foundational puzzle linking computational neuroscience, statistical physics of learning, and deep representation theory: *why do biological cortices and neural networks continue to gain substantial statistical, optimization, and generalization advantages from scaling up neurons and latent dimensions well beyond the minimal representational bottleneck?* Starting from Barlow's pivot from compressive redundancy reduction (1961) to overcomplete redundancy exploitation and overlap suppression (2001, G06), we unify twelve landmark works spanning counting efficiency limits (G18), limited-capacity overcomplete sparse coding (G19), motor learning speed maximization (G20), sensory expansion trade-offs (G21), nonlinear mixed selectivity and redundant disambiguation (G22, G23), Bayesian efficient coding (G24), self-supervised decorrelation (D16), sparse probing and feature splitting in LLMs (D17), and superposition scaling laws and emergent phase transitions (D18, D19). We then critically interrogate the dictionary-free Jacobian-metric and Fisher-information scaling hypotheses from Discussion 01 (§§12–13).
>

---

### 🧭 专题论文索引导航（Thematic Index: Tracks A–E）

> 📌 **索引与资料状态说明**：本页（[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](From-Redundancy-to-Emergence.md)）是面向 [涌现相关论文 113 篇｜解读与中英对照](../papers/README.md) 的跨论文专题综述索引，全部 12 篇核心论文仍严格归属其原有的 A–G 分组，不重复创建论文页。**文献核验状态**：本专题涉及的全部 12 篇核心论文（含 G06、G18–G24、D16–D19）均已下载原版全文 PDF 并逐页完成公式、图表与元数据核验（注：G21 主刊 14 页完整核验，在线补充图 Figs. S1–S8 按主刊正文引述）。

#### 脉络 A｜冗余观范式转向与统计学习容量极限

- [G06｜Barlow 2001｜Redundancy Reduction Revisited｜再论冗余削减](../papers/G-预测冗余与抽象理论/G06-Barlow-2001.md) — 提出“冗余利用（redundancy exploitation）”转向：新皮层大规模扩增神经元并非为了违背高效编码，而是通过高维稀疏表征消除事件重叠、令统计规律以低阶可学习形式显性化。
- [G18｜Gardner-Medwin & Barlow 2001｜The Limits of Counting Accuracy in Distributed Neural Representations｜分布式神经表征中计数精度的极限](../papers/G-预测冗余与抽象理论/G18-Gardner-Medwin-Barlow-2001.md) — 精确求解突触前投影模型（$\rho=\Phi_c/(Z-1)$，Eq. 4.3）与 Hebbian 内部支持模型（$\rho=\xi\Phi_c/Z^2$，最优稀疏度 $\alpha_{\mathrm{opt}}\approx 1/\sqrt{2Z}$，Eqs. 3.16–4.4），证明 50% Fisher 效率下的可计数事件数仅为 $<Z$ 或 $0.1\text{–}0.25\,Z^2$，远低于 $2^Z$ 表征容量，并提出非对称稀疏与皮层五大设计原则。
#### 脉络 B｜过完备抗噪编码、优化动力学加速与贝叶斯统一

- [G19｜Doi & Lewicki 2004｜Sparse Coding of Natural Images Using an Overcomplete Set of Limited Capacity Units｜用有限容量单元的过完备集合对自然图像做稀疏编码](../papers/G-预测冗余与抽象理论/G19-Doi-Lewicki-2004.md) — 证明在单单元通道噪声与固定方差约束下，过完备扩增（$1\times \to 8\times$）将重构误差从 $23.8\%$ 降至 $6.2\%$、自发涌现多尺度 Gabor 感受野，并服从“单元数扩大 $N$ 倍 $\approx$ 有效通道噪声降低 $N$ 倍”的群体容量等价律。
- [G20｜Takiyama & Okada 2012｜Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy｜运动皮层中由神经元冗余带来的学习速度最大化](../papers/G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md) — 证明运动皮层中神经元过完备冗余（$N \gg T$）通过解码器 Gram 矩阵 $L = N R Z Z^\top R^\top$ 的自平均化消除 $O(1/\sqrt{N})$ 特征值分裂，是最大化梯度学习速度的充要条件并同步赋予抗噪鲁棒性。
- [G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md) — 以 $(P(x), P(y\mid x,\theta), C(\theta), L(P(x\mid y,\theta)))$ 四要素统一高效编码与贝叶斯脑假说，揭示去相关白化仅是后验熵损失（$p \to 0$）的特例，惩罚大误差的 covtropy / $L_p$ 损失在高信噪比下反而保留乃至增强响应相关性。
#### 脉络 C｜感官高维扩张、非线性混合选择性与多刺激消歧

- [G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md) — 精确导出随机前馈稀疏扩张的奇异噪声放大律 $\Delta C \approx \sqrt{\frac{2}{\pi}|\log f|\Delta S}$（Eq. 1）、过剩重叠 $Q\approx 2f|\log f|$（Eq. 3）与扩张饱和上限 $N_C^{\mathrm{sat}}=N_S/Q^2$（Eq. 6），并证明无监督协方差 Hebb 结构化突触（Eq. 8）可令 $\Delta C$ 与 $Q$ 同步按 $1/(\alpha_S f)$ 指数衰减（Eqs. 9–10）。
- [G22｜Johnston, Palmer & Freedman 2020｜Nonlinear Mixed Selectivity Supports Reliable Neural Computation｜非线性混合选择性如何支撑可靠的神经计算](../papers/G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md) — 从有噪信道几何证明 $O$ 阶非线性混合选择性满足 $\Delta_O^2 / P_O = 2O/K$，在固定脉冲或总代谢能耗下将解码错误率压低数个数量级，并揭示最优混合阶数随能耗的阶梯相变及 $P_E$ 与 MSE 的内在张力。
- [G23｜Johnston & Freedman 2023｜Redundant Representations Are Required to Disambiguate Simultaneously Presented Complex Stimuli｜同时呈现复杂刺激时的消歧为何需要冗余表征](../papers/G-预测冗余与抽象理论/G23-Johnston-Freedman-2023.md) — 建立多刺激分布式表征的“分配问题”数学框架，证明跨脑区共享变量的冗余表征是特征绑定消歧的数学必要条件，并揭示局部 Fisher 信息与高维阈值/错配误差的权衡如何催生皮层模块化与“先升维绑定、再边缘化”的回路结构。
#### 脉络 D｜深度学习中的冗余削减与“野外”表征分化

- [D16｜Zbontar et al. 2021｜Barlow Twins: Self-Supervised Learning via Redundancy Reduction｜Barlow Twins：通过冗余削减进行自监督学习](../papers/D-涌现的边界/D16-Zbontar-et-al-2021.md) — 通过令孪生网络批互相关矩阵逼近单位阵自然根除自监督坍缩，并揭示固定 $2048$ 维主干下将非线性投影头持续扩张至 $16384$ 维仍单调提升主干表征的反直觉高维增益现象。
- [D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) — 用 $k$-sparse 稀疏探针在 Pythia 70M–6.9B 上首次“野外”实证早期层 $n$-gram 多义叠加、中间层单义上下文神经元，以及随规模并行的**量化涌现**与**特征分裂**双重表征动力学。
#### 脉络 E｜表征叠加的普适缩放律与涌现相变

- [D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律](../papers/D-涌现的边界/D18-Liu-Liu-Gore-2025.md) — 区分弱叠加（数据主导 $\alpha_m = \alpha - 1$）与强叠加（Welch 界 / ETF 与球面随机几何驱动的普适 $L \propto 1/m$），并在四个开源 LLM 家族（$\alpha_m = 0.91 \pm 0.04$）与 Chinchilla（$0.88 \pm 0.06$）中实现定量印证。
- [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) — 在大系统极限下发现表征叠加随宽度 $m$ 在临界值 $m^* \sim \bar E \log(n/\bar E)$ 处发生从部分表征相（$L \propto \bar E$）到完整表征相（$L \propto \bar E^2/m$）的连续相变，划定 D18 缩放律的相边界，并用 leverage score 揭示非均匀频率如何推迟相变却降低总损失。
---

### 第一部分：理论发展历史（Historical Lineage & Conceptual Map）

#### 1.1 十二节点谱系演进：严格区分【直接引用】与【概念同构】

过去六十余年间，关于“冗余、稀疏、扩张与涌现”的理论并非单一线性传承，而是神经科学、统计物理与深度学习三条支流在局部直接引用、全局平行演进中逐步合流的结果。以下严格按节点梳理其思想谱系，并明确区分**经核实的直接引用关系**与**概念同构/平行演进关系**。

```javascript
Barlow 1961 (压缩去冗余 / Factorial Code)
   │  [直接重构与反思]
   ▼
Barlow 2001 (G06: 冗余利用、过完备稀疏、消除重叠)
   ├── [直接引述 §2.7] ──► Statistical Counting Efficiency (G18: 表征容量 vs 统计计数容量)
   ├── [直接引用] ────────► Overcomplete Representations (G19: 有限容量通道噪声下 N× 过完备)
   ├── [直接引用] ────────► Redundancy & Learning Speed (G20: 运动皮层 N>>T 谱各向同性加速)
   ├── [直接引用] ────────► Self-Supervised Redundancy Reduction (D16: Barlow Twins 软白化 + 16384d 投影头)
   ├── [直接引用] ────────► Sparse Probing & Feature Splitting (D17: Pythia 早期叠加、中期单义、规模分裂)
   └── [直接衔接与推广] ──► Bayesian Efficient Coding (G24: Infomax 仅是 p→0 特例, covtropy/L_p 保留相关)

平行/交叉合流支线：
Expansion Coding (G21: 随机稀疏放大噪声 vs 结构化稀疏扩张)
   ├── [被 G22 直接引用, 同引 G18] ──► Mixed Selectivity (G22: Δ_O^2/P_O = 2O/K 与能耗相变)
   │                                       └── [直接继承, 同引 G06] ──► Redundant Disambiguation (G23: 共享冗余消歧分配)
   └── [被 D18 直接引用, 同引 Olshausen & Field 1996]
                                           └──► Superposition Scaling Laws (D18: 强叠加普适 1/m 缩放)
                                                    └── [直接继承] ──► Representation Phase Transitions (D19: 部分→完整相变 m*)
```

##### （一）经核实的直接引用链（Verified Direct Citation Links）

1. **G06 ⇄ G18**：[G06｜Barlow 2001｜Redundancy Reduction Revisited｜再论冗余削减](../papers/G-预测冗余与抽象理论/G06-Barlow-2001.md) 在 §2.7（pp. 245–246）直接引述其与 Gardner-Medwin 同期完成的 [G18｜Gardner-Medwin & Barlow 2001｜The Limits of Counting Accuracy in Distributed Neural Representations｜分布式神经表征中计数精度的极限](../papers/G-预测冗余与抽象理论/G18-Gardner-Medwin-Barlow-2001.md)，以“统计计数效率受重叠严重限制”作为解释新皮层神经元扩张的核心数学支柱。
2. **G06 → G19 / G20 / D16 / D17 / G24**：[G19｜Doi & Lewicki 2004｜Sparse Coding of Natural Images Using an Overcomplete Set of Limited Capacity Units｜用有限容量单元的过完备集合对自然图像做稀疏编码](../papers/G-预测冗余与抽象理论/G19-Doi-Lewicki-2004.md) 直接引用 G06 的有益冗余与 Olshausen & Field (1997) / Bell & Sejnowski (1997) 的经典稀疏编码/ICA；[G20｜Takiyama & Okada 2012｜Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy｜运动皮层中由神经元冗余带来的学习速度最大化](../papers/G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md) 直接引用 G06 以对照感觉信息最大化与运动下游约束；[D16｜Zbontar et al. 2021｜Barlow Twins: Self-Supervised Learning via Redundancy Reduction｜Barlow Twins：通过冗余削减进行自监督学习](../papers/D-涌现的边界/D16-Zbontar-et-al-2021.md) 直接引用 Barlow (1961, 2001 / G06) 提出自监督去相关损失；[D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) 直接引用 G06（[59]）将 LLM 神经元叠加与神经科学稀疏编码相连；[G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md) 直接衔接 Barlow (1961, 2001) 并将经典高效编码收编为后验熵特例。
3. **G18 + G21 → G22 → G23**：[G22｜Johnston, Palmer & Freedman 2020｜Nonlinear Mixed Selectivity Supports Reliable Neural Computation｜非线性混合选择性如何支撑可靠的神经计算](../papers/G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md) 直接引用 G18 与 [G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md)（Ref. [61]），从噪声信道纠错几何重新诠释混合选择性；[G23｜Johnston & Freedman 2023｜Redundant Representations Are Required to Disambiguate Simultaneously Presented Complex Stimuli｜同时呈现复杂刺激时的消歧为何需要冗余表征](../papers/G-预测冗余与抽象理论/G23-Johnston-Freedman-2023.md) 直接继承 G22 并直接引用 G06，把混合选择性与模块化推向多刺激绑定问题。
4. **G21 → D18 → D19**：[D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律](../papers/D-涌现的边界/D18-Liu-Liu-Gore-2025.md) 直接引用 G21（Ref. [55]）与 Olshausen & Field (1996)，在 Anthropic 叠加玩具模型中导出 $1/m$ 缩放律；[D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) 直接继承 D18，在大系统极限下刻画从部分表征相到完整表征相的连续相变。
##### （二）概念同构与平行演进关系（Conceptual Isomorphisms & Parallel Lineages）

以下配对并非直接文献继承，却在数学结构上高度同构——这恰恰说明它们共同指向表征几何的普适定律：

- **计数重叠方差（G18）**$\cong$ **几何叠加串扰（D18, D19）**：G18 的二值重叠平方和 $\sum_{s\neq r}(O_{rs}/k_r)^2 \lambda_s$ 与 D18/D19 的方向内积平方和 $\sum_{i\neq j}(v_j^\top v_i)^2 \sigma_i^2$ 共享同一二阶交叉干扰骨架（详见第二部分 2.3.1）。
- **有限容量群体降噪（G19）**$\cong$ **叠加宽度衰减（D18, D19）**：G19 的“过完备单元数增 $N$ 倍 $\approx$ 有效噪声降 $N$ 倍”与 D18/D19 的“强叠加态宽度 $m$ 使均方干扰按 $1/m$ 衰减”同属高维空间中以维度稀释噪声/干扰的 $O(1/\text{width})$ 机制。
- **运动解码器自平均化（G20）**$\cong$ **投影头软白化谱平坦化（D16）**：G20 中 $N \gg T$ 使下游有效 Gram 矩阵 $L = N R Z Z^\top R^\top$ 趋向各向同性以消除病态方向；D16 中将非线性投影头从 $2048$ 维扩至 $16384$ 维施加软白化，也在动力学上平坦化了主干表征的诱导度规谱。
- **稀疏扩张 vs 稀疏压缩的对偶（G21** $\leftrightarrow$ **D18）**：G21 研究从低维 $N$ 到高维 $M \gg N$ 的感官扩张，D18 研究从海量特征 $n$ 到瓶颈宽度 $m \ll n$ 的表征叠加压缩，两者互为几何对偶，且共同受制于编码稀疏度与相关性结构。
- **局部 Fisher 信息 vs 非局部灾难误差的张力（G22, G23** $\leftrightarrow$ **G24）**：G22/G23 揭示最大化局部 Fisher 信息未必最小化全局大误差（阈值跳跃/绑定错配）；G24 从贝叶斯后验损失泛函（$L_p$ / covtropy）独立证明，惩罚大误差会根本改变最优编码结构并打破白化教条。
---

#### 1.2 核心问题 1–3：为什么已有足够容量保存全部输入后，继续 Scale Up 仍然有用？

如果仅从经典香农信息论或无噪线性代数出发，一旦神经元数量达到 $N \ge \log_2 R$（可无歧义编码 $R$ 个离散状态）或 $M = D$（可无损线性重构 $D$ 维连续输入），继续增加神经元或隐状态维度似乎只会制造无用冗余。然而，神经皮层从视网膜到 V1 的数十倍神经元扩张，以及现代大模型在远超“记忆训练集”维度后持续遵循 Scaling Laws，共同否定了这一朴素直觉。

综合全部 12 篇论文，答案在于**必须严格区分四种本质完全不同的规模增益机制**——它们各自受不同的数学瓶颈支配，且在不同任务与阶段主导 Scaling 的边际收益：

| 增益维度 | 核心定义与数学对象 | 所需最小规模 | 为何超越最小容量后继续 Scale Up 仍有效？ | 核心代表文献 |
|---|---|---|---|---|
| **1. Representational Capacity（表征/编码容量）** | 无噪、理想全局解码条件下，将不同输入状态映射到可区分编码的能力（双射/单射性） | 离散：$N = \lceil \log_2 R \rceil$；连续线性：$M = D$ | 达到该阈值后，**纯粹的无噪可逆保存能力已饱和**；继续扩容不再增加理论香农互信息上限 $I(X; H)$（无噪时已达 $H(X)$）。 | G06, G18, G19 |
| **2. Statistical Learning Capacity / Estimation Efficiency（统计学习与估计效率）** | 在有限样本、局部突触可塑性、单单元噪声或特征叠加瓶颈下，准确估计统计规律与重构特征的效率（Fisher 统计效率 $E$、均方重构误差 MSE） | 离散局部计数需 $N \sim \Omega(R)$（突触级 $\sqrt{R}$）；叠加完整相需 $m > m^* \sim \bar E \log(n/\bar E)$ | 降低编码重叠，以 $O(1/N)$ 或 $O(1/m)$ 压低交叉干扰方差与通道噪声底；通过水填充阈值（G19）或跨过相变宽度 $m^*$（D19）解锁长尾/低方差精细特征，触发特征分裂与高阶概念量化涌现（D17）。 | G06, G18, G19, D17, D18, D19 |
| **3. Optimization Speed（优化动力学加速）** | 给定局部梯度下降（或神经可塑性规则），误差随训练步数收敛的速率，由有效 Hessian / Gram 矩阵条件数 $\kappa = \lambda_{\max}/\lambda_{\min}$ 控制 | 表达仅需 $N = T$，但小 $N$ 存在 $O(1/\sqrt{N})$ 随机特征值分裂导致慢模态 | 当 $N \gg T$ 时，下游映射 Gram 矩阵 $L = N R Z Z^\top R^\top$ 经自平均化趋向各向同性（$\lambda_{\min} \to \lambda_{\max}$），消除梯度优化的病态山谷；高维投影头去相关亦平坦化主干表征谱（D16）。 | G20, D16 |
| **4. Decoding Reliability & Disambiguation（抗噪信道可靠性与绑定消歧）** | 在加性通道噪声下抵抗全局阈值跳跃错误（$P_E$），以及在多对象并行表征时防止跨属性错配（assignment error） | 仅保存单特征仅需 $O=1$（纯选择性）或零共享维 $C=0$ | 非线性混合扩张将最小码距能量比提升为 $\Delta_O^2/P_O = 2O/K$，使错判率指数级下降（G22）；跨脑区共享冗余维数 $C \ge 1$ 将多刺激错配率从 $1 - 1/N!$ 压低数个数量级（G23）；结构化扩张同时抑制类内噪声与类间重叠（G21）。 | G21, G22, G23, G24 |

> 💡 **关键理论洞见（回应核心问题 1–3）**：
> 1. **“信息存在”** $\neq$ **“信息可被局部高效学习、快速优化与可靠读出”**。将“表征容量”与后三者混为一谈，是早期把冗余纯粹视为浪费的根源。
> 2. **冗余的本质分化**：无结构拷贝式冗余（如盲目复制特征、随机无结构过度稀疏扩张）浪费参数甚至放大噪声；而**结构化过完备冗余**（降低重叠、提升码距、自平均化优化谱、提供跨模块绑定锚点）则是涌现高样本效率与可靠泛化的几何前提。

---

### 第二部分：统一数学框架（Unified Mathematical Framework: Interference, Overlap & Scaling）

为了打通从 Barlow 计数模型（G18）、有限容量稀疏编码（G19）到现代神经网络叠加缩放律（D18, D19）的数学语言，本节从最简洁的线性叠加模型出发，**逐行严格推导**几何干扰的标度律，再系统剖析八个核心数学问题与反例边界。

#### 2.1 基础模型与严格逐行推导

考虑 $n$ 个特征（当 $n > d$ 时处于过完备/叠加态），每个特征由隐空间 $\mathbb{R}^d$ 中的单位方向向量 $v_i \in \mathbb{S}^{d-1}$（$\|v_i\|_2 = 1$）表征，其激活强度为标量 $a_i$。线性叠加编码与匹配滤波（线性投影）解码定义为：

$$
h = \sum_{i=1}^n a_i v_i, \qquad \hat a_j = v_j^\top h, \qquad \hat a_j - a_j = \sum_{i \neq j} a_i (v_j^\top v_i)
$$

其中 $\eta_j \equiv \hat a_j - a_j = \sum_{i \neq j} a_i (v_j^\top v_i)$ 称为第 $j$ 个特征所承受的**表征干扰（interference / crosstalk）**。

##### 推导 1：各向同性随机单位向量的期望平方内积 $\mathbb{E}[(v_i^\top v_j)^2] = \frac{1}{d}$

**精确假设 (A1)**：$v_1, \dots, v_n$ 相互独立，且均服从单位球面 $\mathbb{S}^{d-1}$ 上的旋转不变（各向同性）均匀分布（更一般地，只需满足 $v_i$ 独立、$\|v_i\|_2 = 1$ 且分布对所有正交变换 $Q \in O(d)$ 不变）。

- **第 1 步（由旋转不变性确定二阶矩结构）**：记二阶矩矩阵 $M_i \equiv \mathbb{E}[v_i v_i^\top] \in \mathbb{R}^{d \times d}$。对任意正交矩阵 $Q \in O(d)$，因 $Q v_i \overset{d}{=} v_i$，有：
$$
Q M_i Q^\top = \mathbb{E}\!\left[(Q v_i)(Q v_i)^\top\right] = \mathbb{E}[v_i v_i^\top] = M_i \implies Q M_i = M_i Q, \quad \forall Q \in O(d)
$$

因 $M_i$ 为实对称矩阵且与整个正交群 $O(d)$ 可交换，其所有特征值必相等，故存在标量 $c \in \mathbb{R}$ 使得 $M_i = c I_d$。

- **第 2 步（由单位范数与迹恒等式定出常数** $c$**）**：对 $M_i = c I_d$ 两边取迹：
$$
c d = \mathrm{tr}(c I_d) = \mathrm{tr}\!\left(\mathbb{E}[v_i v_i^\top]\right) = \mathbb{E}\!\left[\mathrm{tr}(v_i v_i^\top)\right] = \mathbb{E}\!\left[\|v_i\|_2^2\right] = 1 \implies c = \frac{1}{d}
$$

因此得到核心恒等式：

$$
\mathbb{E}[v_i v_i^\top] = \frac{1}{d} I_d
$$

- **第 3 步（利用** $v_i \perp v_j$ **计算交叉平方内积期望）**：对任意 $i \neq j$，将 $(v_i^\top v_j)^2 = v_j^\top (v_i v_i^\top) v_j$ 写为二次型，先固定 $v_j$ 对独立的 $v_i$ 取条件期望，再对 $v_j$ 取期望：
$$
\mathbb{E}\!\left[(v_i^\top v_j)^2\right] = \mathbb{E}_{v_j}\!\left[ v_j^\top \, \mathbb{E}_{v_i}[v_i v_i^\top] \, v_j \right] = \mathbb{E}_{v_j}\!\left[ v_j^\top \left(\frac{1}{d} I_d\right) v_j \right] = \frac{1}{d}\,\mathbb{E}_{v_j}\!\left[\|v_j\|_2^2\right] = \frac{1}{d}
$$

> **补充精确分布（对接 D18）**：在 $\mathbb{S}^{d-1}$ 均匀分布下，不仅期望严格等于 $1/d$，随机变量 $Z = (v_i^\top v_j)^2$ 还精确服从 Beta 分布 $Z \sim \mathrm{Beta}\!\left(\frac{1}{2}, \frac{d-1}{2}\right)$，其方差为 $\mathrm{Var}(Z) = \frac{2(d-1)}{d^2(d+2)} \approx \frac{2}{d^2}$，大 $d$ 极限下内积 $v_i^\top v_j$ 渐近服从 $\mathcal{N}(0, 1/d)$。

---

##### 推导 2：$k$ 个活跃特征下的单特征干扰 MSE 与非零均值 / ReLU 偏置抵消机制

**精确假设 (A2 — 零均值独立激活)**：给定某一输入样本的活跃特征集合 $S \subseteq \{1,\dots,n\}$，且 $|S| = k$、目标特征 $j \in S$；对所有 $i \in S$，激活值 $a_i$ 满足零均值 $\mathbb{E}[a_i] = 0$、同方差 $\mathrm{Var}(a_i) = \sigma_a^2$、两两不相关 $\mathbb{E}[a_i a_\ell] = \sigma_a^2 \delta_{i\ell}$，且与方向集合 $\{v_i\}$ 统计独立。

将干扰项展开并取平方期望：

$$
\mathbb{E}\!\left[(\hat a_j - a_j)^2 \mid S, j \in S\right] = \mathbb{E}\!\left[\left(\sum_{i \in S \setminus \{j\}} a_i (v_j^\top v_i)\right)^2\right] = \sum_{i \in S \setminus \{j\}} \sum_{\ell \in S \setminus \{j\}} \mathbb{E}[a_i a_\ell]\,\mathbb{E}\!\left[(v_j^\top v_i)(v_j^\top v_\ell)\right]
$$

由于 $\mathbb{E}[a_i a_\ell] = 0$（当 $i \neq \ell$），全部交叉项精确抵消，仅留对角项；代入推导 1 的 $\mathbb{E}[(v_j^\top v_i)^2] = 1/d$：

$$
\mathbb{E}\!\left[(\hat a_j - a_j)^2 \mid S, j \in S\right] = \sum_{i \in S \setminus \{j\}} \sigma_a^2 \cdot \frac{1}{d} = \frac{(k - 1)\sigma_a^2}{d}
$$

**精确假设 (A2' — 非负稀疏激活与 ReLU 偏置抵消，精确对接** [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) **附录 A.2)**：

在生物神经网络和 ReLU 自编码叠加模型（D17, D18, D19）中，稀疏特征激活是非负的：$a_i = u_i \xi_i \ge 0$，其中 $u_i \in \{0, 1\}$ 为稀疏指示器（平均活跃特征数 $\bar E = \sum_i p_i$），非零幅值 $\xi_i \ge 0$ 具有非零均值 $\mathbb{E}[\xi_i] = \bar v > 0$ 与方差 $\mathrm{Var}(\xi_i) = \sigma_v^2$。此时线性投影读出 $\hat a_j^{\mathrm{lin}} = v_j^\top h$ 会遇到两个截然不同的新效应：

1. **均值-方差耦合与干扰方差膨胀**：即使随机各向同性向量满足 $\mathbb{E}[v_j^\top v_i] = 0$（从而对随机字典 $\mathbb{E}[\eta_j] = 0$），在 $k - 1$ 个其他活跃特征下，干扰的二阶矩不再由 $\sigma_v^2$ 单独决定，而是由 $\mathbb{E}[\xi_i^2] = \bar v^2 + \sigma_v^2$ 决定：
$$
\mathrm{Var}(\eta_j \mid |S| = k, j \in S) = \sum_{i \in S \setminus \{j\}} \mathbb{E}[\xi_i^2]\,(v_j^\top v_i)^2 \approx \frac{k - 1}{d}\left(\bar v^2 + \sigma_v^2\right)
$$

（若进一步对紧框架/ETF 满足 $\sum_{i=1}^n v_i = 0$，则对任意 $j$ 存在微弱负均内积 $\overline{v_j^\top v_i} = -\frac{1}{n-1}$，引入微小负偏移 $-\frac{k-1}{n-1}\bar v$。）更致命的是，对于占绝大多数的 $n - k$ 个**非活跃特征**（$u_j = 0$），线性读出会把 $\eta_j$ 全部泄露进总损失，使其单步累计误差高达 $(n - k) \cdot \frac{k}{d}(\bar v^2 + \sigma_v^2) \sim O\!\left(\frac{n k}{d}\right)$，在 $n \gg d$ 时彻底灾难性崩溃！

1. **非线性 ReLU 负偏置** $b$ **与范数缩放** $s$ **的协同抵消机制**：引入绑定权重的非线性解码器（如 D18/D19 中的 $w_i = s_i v_i$ 与可学习偏置 $b_i < 0$）：
$$
\hat a_j = \mathrm{ReLU}\!\left(s_j^2 a_j + s_j \sum_{i \neq j} s_i a_i (v_j^\top v_i) + b_j\right)
$$

将活跃幅值拆分为均值与涨落 $\xi_j = \bar v + \delta_j$（其中 $\mathbb{E}[\delta_j] = 0, \mathbb{E}[\delta_j^2] = \sigma_v^2$），可见 $(s_j, b_j)$ 承担了精妙的**双重分工**：

- **对** $n - \bar E$ **个非活跃特征**：设置负偏置 $b_j < 0$（量级 $|b_j| \sim \sigma_{\mathrm{int}} \sqrt{2 \log(n/\bar E)}$），将高斯串扰噪音 $\eta_j$ 的绝大部分正尾截断在零以下，把原本 $O(n \bar E / d)$ 的灾难性泄露指数级压缩至与活跃误差同阶。
- **对** $\bar E$ **个活跃特征**：若仅加负偏置 $b_j < 0$ 而不调节范数 $s_j$，会产生系统性向下偏差 $b_j$；通过同步抬升范数至 $s_j^2 > 1$ 使 $s_j^2 \bar v + b_j \approx \bar v$（即 $(s_j^2 - 1)\bar v \approx -b_j$），**固定均值** $\bar v$ **上的偏差被偏置** $b_j$ **与缩放** $s_j^2$ **精确抵消**！剩下的不可抵消重构误差主要来自两部分：(a) 放大后的幅值涨落误差 $(s_j^2 - 1)\delta_j$（方差 $\propto (s_j^2 - 1)^2 \sigma_v^2$），以及 (b) 穿过激活状态的残余串扰噪音。
这一 $\bar v, \sigma_v$ 分解直接解释了 [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) 的核心相变公式：

- 在**部分表征相**（$m < m^*$），被丢弃的特征同时丢失均值与方差，故损失正比于 $\bar v^2 + \sigma_v^2$：$L_{\mathrm{partial}} \approx \frac{\bar E}{n}(\bar v^2 + \sigma_v^2)$；
- 在**完整表征相**（$m > m^*$），所有特征均被表征，负偏置与缩放协同消去了 $\bar v$ 的一阶偏差，留下的最小化损失正比于幅值方差 $\sigma_v^2$（若 $\sigma_v = 0$，即恒定幅值二值特征，则完美阈值化可使误差指数趋零）：
$$
L_{\mathrm{full}} \approx \frac{2 \sigma_v^2 \bar E^2}{n m}\log\frac{n}{\bar E}
$$

---

#### 2.2 八大核心数学问题与反例剖析

##### 问题 1｜Barlow 计数干扰（G06, G18）与几何向量叠加（D18, D19）的统一与差异

在 [G18｜Gardner-Medwin & Barlow 2001｜The Limits of Counting Accuracy in Distributed Neural Representations｜分布式神经表征中计数精度的极限](../papers/G-预测冗余与抽象理论/G18-Gardner-Medwin-Barlow-2001.md) 的突触前计数原型中，设 $R$ 个离散事件各自激活由二值向量 $c_r \in \{0, 1\}^N$ 表示的 $k_r = \|c_r\|_1$ 个神经元，事件发生次数 $n_s \sim \mathrm{Poisson}(\lambda_s)$ 独立。神经元累积总响应为 $y = \sum_{s=1}^R n_s c_s$。对事件 $r$ 执行无偏匹配滤波计数估计（扣除已知背景均值偏移）：

$$
\hat n_r = \frac{1}{k_r} c_r^\top y - \sum_{s \neq r} \frac{O_{rs}}{k_r} \lambda_s, \qquad O_{rs} \equiv c_r^\top c_s
$$

尽管平均偏移可以被精确补偿，方差却因事件独立性严格相加而不可消除：

$$
\mathrm{Var}(\hat n_r) = \lambda_r + \sum_{s \neq r} \left(\frac{O_{rs}}{k_r}\right)^2 \lambda_s
$$

由此得到事件 $r$ 的 **Fisher 统计效率**（理论最优方差 $V_{\min}(r) = \lambda_r$ 与实际估计方差之比）：

$$
E_r = \frac{\lambda_r}{\mathrm{Var}(\hat n_r)} = \left[1 + \sum_{s \neq r} \left(\frac{O_{rs}}{k_r}\right)^2 \frac{\lambda_s}{\lambda_r}\right]^{-1}
$$

**统一（精确数学同构）**：定义归一化表征向量 $v_r = c_r / \sqrt{k_r}$（则 $\|v_r\|_2 = 1$）。若各事件具有相近稀疏度 $k_r = k$，则重叠比恰好等于方向内积 $O_{rs}/k = v_r^\top v_s$，上述方差膨胀项立刻改写为：

$$
\mathrm{Var}(\hat n_r) - \lambda_r = \sum_{s \neq r} (v_r^\top v_s)^2 \lambda_s
$$

这与线性叠加模型中的单特征干扰方差 $\sum_{i \neq j}(v_j^\top v_i)^2 \sigma_i^2$ **在数学形式上完全同构**！两者都揭示了同一本质：在局部内积读出下，表征空间中非正交方向之间的**平方重叠和**直接转化为不可逆的信噪比衰减，从而在 $N$ 维空间中严格限制了可无损并行学习/重构的特征容量。同时，G18 的效率公式还立刻推导出其惊人推论：为在常见事件高 $\lambda_s$ 背景下高效统计罕见事件（小 $\lambda_r$），必须压低 $\sum_{s\neq r}(O_{rs}/k_r)^2$——这要求罕见事件激活比常见事件更多的神经元（更大的 $k_r$）或更低重叠的专属群体。

**本质差异**：

1. **符号约束与均值偏移**：G18 的二值编码满足 $c_r \in \{0, 1\}^N \implies O_{rs} \ge 0$，交叉项恒正，无法像实值单位向量 $v_i \in \mathbb{S}^{d-1}$ 那样靠正负号抵消均值干扰（$\mathbb{E}[v_i^\top v_j] = 0$），因此必须严格依靠低稀疏度 $k/N \ll 1$ 与显式均值扣除（或 Hebbian 成对突触将有效空间从 $N$ 扩至 $S \sim N^2$）。
2. **非线性半波滤波利用**：在 D18/D19 中，实值方向不仅实现零均值，在有限 $m/n$ 下优化甚至主动构造**负偏态（negative skewness）**的串扰分布（D19 Figs. 13–14），以便与 ReLU 负偏置协同消除泄露；这在纯线性加性计数模型中是不存在的。
3. **统计目标维度**：G18 刻画的是跨时间泊松流上的**频率估计方差**（统计学习容量），D18/D19 刻画的是单样本上的**瞬时稀疏信号重构**（表征干扰损失）。
---

##### 问题 2｜单特征误差 $O(k/d)$ 与总重构误差 $O(k^2/d)$ 的标度联系

设 $n$ 个特征中每次输入平均同时活跃 $k \approx \bar E$ 个特征。如推导 2 所示，单个活跃特征承受来自其余 $\bar E - 1$ 个活跃特征的干扰方差为 $O(\bar E / d)$。

- **求和放大的二次标度**：计算整条输入向量的总均方重构误差 $\mathbb{E}[\|y - x\|_2^2] = \sum_{j=1}^n \mathbb{E}[(\hat a_j - a_j)^2]$ 时，仅对 $\bar E$ 个活跃特征求和即得到：
$$
\sum_{j \in S} \mathbb{E}\!\left[(\hat a_j - a_j)^2\right] \sim \bar E \cdot O\!\left(\frac{\bar E}{d}\right) = O\!\left(\frac{\bar E^2}{d}\right)
$$

- **非活跃特征经 ReLU 截断后的对数修正**：为了同时压制 $n - \bar E$ 个非活跃特征不发生误激活，ReLU 负偏置需满足 $|b| \sim \sqrt{\frac{\bar E}{d} \cdot 2\log\frac{n}{\bar E}}$，其导致的活跃特征缩放误差平方恰好也是 $O\!\left(\frac{\bar E}{d}\log\frac{n}{\bar E}\right)$，乘以 $\bar E$ 个活跃特征并除以特征总数 $n$（归一化均方误差），便严格还原出 [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) 完整表征相的解析标度：
$$
L_{\mathrm{full}} = \frac{1}{n}\mathbb{E}\|y - x\|_2^2 \approx \frac{2 \sigma_v^2 \bar E^2}{n m}\log\frac{n}{\bar E}
$$

- **与 D18、D17 的直接衔接**：固定输入统计量（即固定 $\bar E$ 与 $n$）而仅缩放模型宽度 $m = d$ 时，$O(\bar E^2/m)$ 直接给出 [D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律](../papers/D-涌现的边界/D18-Liu-Liu-Gore-2025.md) 的普适 $L \propto 1/m$ 缩放律；而固定 $m$ 考察激活概率 $p = \bar E / n$ 时，这一从 $O(\bar E)$ 到 $O(\bar E^2)$ 的区别也直接呼应 [D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) 对“交替干扰 $\Theta(p)$”与“同时共激活干扰 $\Theta(p^2)$”的机制划分（互斥 $n$-gram 因为 $u_i u_\ell = 0$ 彻底消除了同时干扰项，故得以在早期 MLP 层极限叠加）。
---

##### 问题 3｜特征相关时的后果：干扰放大 vs 结构化压缩

当特征激活不再独立，即协方差矩阵 $\Sigma_{i\ell} = \mathbb{E}[a_i a_\ell] \neq 0$（对 $i \neq \ell$，假定已去均值）时，单特征干扰均方误差出现显式交叉项：

$$
\mathbb{E}\!\left[(\hat a_j - a_j)^2\right] = \underbrace{\sum_{i \neq j} \Sigma_{ii} (v_j^\top v_i)^2}_{\text{独立方差项}} + \underbrace{\sum_{i \neq j}\sum_{\ell \neq j, i} \Sigma_{i\ell} (v_j^\top v_i)(v_j^\top v_\ell)}_{\text{相关性交叉项}}
$$

相关性并非单调地“变好”或“变坏”，而是呈现**两种截然相反的机制**：

1. **非结构化对齐下的干扰恶化与相变推迟**：
  - 在 [G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md) 中，低维聚类输入天然带有高相关性，经随机前馈扩张后向高维输出遗传了**过剩类间重叠（excess interstimulus overlap** $Q$**）**，其方差由 $\kappa(f)^2/N$ 控制，限制了高维随机扩张的线性分类容量。
  - 在 [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) 中，引入 Pólya–Eggenberger 瓮模型的可交换正相关激活后，瞬时活跃特征数的方差 $\sigma_E^2$ 超过泊松基准 $\bar E$，二阶涨落展开证明 $\sigma_E^2$ 线性抬高完整相重构损失并显著推高临界宽度 $m^*$。
2. **结构化对齐与负相关的建设性利用**：
  - **反相关/互斥压缩**：若特征互斥（如 D17 早期层中的海量单 token/双词 $n$-gram），$\Sigma_{i\ell} = -p_i p_\ell < 0$ 且 $u_i u_\ell \equiv 0$，同一时刻不存在共激活冲突，交叉干扰完全降维打击，允许极高压缩比。
  - **协方差谱对齐**：若编码权重能镜像输入相关性结构——如 [G19｜Doi & Lewicki 2004｜Sparse Coding of Natural Images Using an Overcomplete Set of Limited Capacity Units｜用有限容量单元的过完备集合对自然图像做稀疏编码](../papers/G-预测冗余与抽象理论/G19-Doi-Lewicki-2004.md) 的线性 Wiener 解码器 $A^* = \Sigma_x W^\top (W \Sigma_x W^\top + \sigma_n^2 I)^{-1}$、[G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md) 的聚类匹配结构化突触、以及 [G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md) 的 $W_p = (\alpha (RQ)^{p/(p+2)} - R)^{1/2} Q^{-1/2}$——则相关性反而是可被压缩或用于抗噪水填充的宝贵结构信号。在 [G20｜Takiyama & Okada 2012｜Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy｜运动皮层中由神经元冗余带来的学习速度最大化](../papers/G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md) 中，多目标学习收敛同样由目标特征协方差（泛化核 $f(\theta_{k_1} - \theta_{k_2}) = t_{k_1}^\top t_{k_2}$）与解码器 Gram 矩阵的谱耦合共同决定。
---

##### 问题 4｜长尾频率分布（Zipf / 幂律 $p_i \propto i^{-\alpha}$）时的缩放行为与相变偏移

真实自然语言词频与感官特征遵循显著的长尾幂律分布 $p_i \propto i^{-\alpha}$（自然语言 Zipf 律 $\alpha \approx 1$）。此时表征几何分化出两种本质迥异的缩放律（综合 [D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律](../papers/D-涌现的边界/D18-Liu-Liu-Gore-2025.md) 与 [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md)）：

1. **弱叠加态（Weak Superposition，数据主导的“幂律进、幂律出”）**：网络仅用近乎正交的维度精确表征频率最高的约 $m$ 个特征（强表征比例 $\phi_{1/2} \sim m/n$），直接丢弃尾部 $i > m$ 的特征。当 $\alpha > 1$ 时，损失由被丢弃尾部特征的频率和主导：
$$
L_{\mathrm{weak}}(m) \propto \sum_{i = m+1}^{n} i^{-\alpha} \approx \int_m^n x^{-\alpha}\,dx \propto m^{1 - \alpha} \quad (\alpha_m = \alpha - 1)
$$

此机制完全脆弱于数据分布细节：若特征呈指数衰减，损失也呈指数衰减；若 $\alpha \approx 1$，则几乎无法缩放。

1. **强叠加态（Strong Superposition，几何主导的普适** $1/m$ **缩放）**：当网络将全部 $n \gg m$ 个特征装填进 $m$ 维空间（$\phi_{1/2} \approx 1 \gg m/n$），只要特征分布较为平坦（涵盖自然语言 Zipf 律 $\alpha \approx 1$ 及均匀/缓衰减分布），特征向量自发趋近各向同性/类 ETF 球面装填，任意特征对的均方重叠普遍按 $\overline{(v_i^\top v_j)^2} \sim 1/m$ 衰减，从而在极其广泛的数据分布下涌现**不依赖数据细节的普适缩放律**：
$$
L_{\mathrm{strong}}(m) \propto \frac{1}{m} \quad (\alpha_m \approx 1)
$$

[D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律](../papers/D-涌现的边界/D18-Liu-Liu-Gore-2025.md) 在 OPT、GPT-2、Qwen2.5、Pythia 四个开源 LLM 家族上测得宽度缩放指数 $\alpha_m = 0.91 \pm 0.04$，与 Chinchilla 换算值 $0.88 \pm 0.06$ 高度吻合，证实真实 LLM 处于强叠加态（仅当数据极度偏斜、$\alpha$ 较大时，强叠加指数才偏离至 $\alpha_m \approx 2(\alpha - 1)$）。

1. **非均匀频率的 Leverage Score 微扰与相变瓦解（D19 附录 A.5）**：在 [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) 中，设 $p_i \propto i^{-\epsilon_p}$，定义归一化权重矩阵 $\tilde W$ 上第 $i$ 个特征的**杠杆分数（leverage score）**：
$$
h_i = s_i^{-2} w_i^\top (\tilde W \tilde W^\top)^+ w_i \in (0, 1], \qquad \sum_{i=1}^n h_i = m
$$

其中 $h_i$ 刻画了第 $i$ 个特征在 $m$ 维隐空间中独占的“有效维度份额”。D19 证明其重叠方差严格服从：

$$
\mathrm{Var}_{\mathrm{overlap}}(i) \approx \frac{1/h_i - 1}{n - 1}
$$

优化自动把更大的 $h_i$ 分配给高频特征——高频特征因而承受更小串扰，只需更小的权重范数 $s_i$ 与更弱的负偏置 $|b_i|$，从而**显著降低了总体期望损失**；但硬币的另一面是低频长尾特征被挤占了子空间份额，导致所有特征进入完整表征态所需的**临界宽度** $m^*$ **被推迟（增大）**。而当非均匀性过强（$\epsilon_p \gtrsim 1$，如 $\epsilon_p = 2$）时，特征重要性呈连续分层梯度，对称性自发破缺的双峰分布消失，锐利相变随之瓦解。

---

##### 问题 5｜经过学习的向量几何：Welch 下界、ETF 与优化动力学

真实训练出的特征向量 $v_1, \dots, v_n \in \mathbb{S}^{d-1}$ 并非随机采样，而是由梯度下降与正则化共同雕塑的球面装填（spherical packing）。一个关键的数学问题是：优化是否能打破随机向量的 $1/d$ 干扰律？**答案是：在** $n \gg d$ **时不能——Welch 下界给出了不可逾越的几何底线。**

- **Welch 下界的三行严格证明**：将 $n$ 个单位向量拼为矩阵 $V \in \mathbb{R}^{d \times n}$，其 Gram 矩阵 $K = V^\top V \in \mathbb{R}^{n \times n}$ 满足 $\mathrm{rank}(K) \le d$ 且对角元 $K_{ii} = 1$（故 $\mathrm{tr}(K) = n$）。记 $K$ 的非零特征值为 $\mu_1, \dots, \mu_r$（$r \le d$），由 Cauchy–Schwarz 不等式：
$$
\mathrm{tr}(K^2) = \sum_{a=1}^r \mu_a^2 \ge \frac{1}{r}\left(\sum_{a=1}^r \mu_a\right)^2 \ge \frac{n^2}{d}
$$

另一方面，$\mathrm{tr}(K^2) = \sum_{i=1}^n K_{ii}^2 + \sum_{i \neq j} (v_i^\top v_j)^2 = n + \sum_{i \neq j} (v_i^\top v_j)^2$。联立两式即得平均与最大平方重叠的 **Welch 下界**：

$$
\max_{i \neq j} (v_i^\top v_j)^2 \ge \frac{1}{n(n-1)} \sum_{i \neq j} (v_i^\top v_j)^2 \ge \frac{n - d}{d(n - 1)}
$$

- **等角紧框架（Equiangular Tight Frame, ETF）与普适** $1/d$ **的深层根源**：当所有成对重叠达到同一常数 $(v_i^\top v_j)^2 = \frac{n-d}{d(n-1)}$ 且 $V V^\top = \frac{n}{d} I_d$ 时，向量集构成 ETF（存在上界为 Gerzon 界 $n \le d(d+1)/2$）。最惊人的是，当 $n \gg d$ 时，**最优装填的 Welch 下界** $\frac{n-d}{d(n-1)} \to \frac{1}{d}$ **与各向同性随机向量的期望值** $\frac{1}{d}$ **在首阶渐近上完全一致**！这从第一性原理彻底解释了为何 $L \propto 1/m$ 缩放律对优化细节、初始化与数据分布如此惊人地稳健：无论是完全随机的球面向量，还是由权重衰减/AdamW 推向准正交紧框架的训练解（D18；D19 Fig. 13 证实等范数 EN 模型精确饱和 Welch 均值与方差下界），其均方干扰都不可避免地被锁定在 $\Theta(1/d)$。
---

##### 问题 6｜表征冗余何时真正改善泛化？（六大正向机制汇总）

1. **有限容量通道降噪与精细特征招募（**[G19｜Doi & Lewicki 2004｜Sparse Coding of Natural Images Using an Overcomplete Set of Limited Capacity Units｜用有限容量单元的过完备集合对自然图像做稀疏编码](../papers/G-预测冗余与抽象理论/G19-Doi-Lewicki-2004.md)**）**：在固定单单元 SNR（$80\%$ 通道噪声）下，$1\times \to 8\times$ 过完备扩增通过冗余平均把有效噪声按 $1/N$ 压低，使 8×@80% 噪声与 1×@10% 噪声的 PC 重构谱几乎完全重合，从而在频谱“水填充”中解锁高频精细 Gabor 特征。
2. **条件数改善与梯度收敛加速（**[G20｜Takiyama & Okada 2012｜Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy｜运动皮层中由神经元冗余带来的学习速度最大化](../papers/G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md)**）**：$N \gg T$ 消除解码器 Gram 矩阵 $L$ 的随机特征值分裂，同步最小化训练步数、活动/可塑性噪声方差与突触衰减下的残余误差。
3. **结构化稀疏扩张实现类内抗噪与类间解耦双赢（**[G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md)**）**：当扩张突触镜像输入聚类结构时，激活态与静息态之间拉开宏观信号间隙 $\mu_{\mathrm{on}} \gg \theta \gg 1$，同时指数级压制类内翻转噪声与类间过剩重叠，大幅提升线性分类泛化边界。
4. **非线性混合选择性压缩全局灾难性错判率（**[G22｜Johnston, Palmer & Freedman 2020｜Nonlinear Mixed Selectivity Supports Reliable Neural Computation｜非线性混合选择性如何支撑可靠的神经计算](../papers/G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md)**）**：通过非线性升维至 $D_O = \binom{K}{O} n^O$，将最小码距能量比提高至 $\Delta_O^2 / P_O = 2O/K$，使最近邻错判率 $P_E \approx N_\Delta(O)\, Q\!\left(\mathrm{SNR}/\sqrt{2K/O}\right)$ 呈数个数量级下降（甚至在单特征解码中亦优于纯选择性编码）。
5. **跨脑区共享冗余解决多物体特征绑定消歧（**[G23｜Johnston & Freedman 2023｜Redundant Representations Are Required to Disambiguate Simultaneously Presented Complex Stimuli｜同时呈现复杂刺激时的消歧为何需要冗余表征](../papers/G-预测冗余与抽象理论/G23-Johnston-Freedman-2023.md)**）**：对同时呈现的 $N$ 个复杂刺激，缺乏共享变量的无冗余模块化表征必然遭遇 $1 - 1/N!$ 的错配灾难；增加共享维数 $C$ 使互信息冗余 $R = \frac{C}{2}\log\frac{s^2}{D_X + D_Y}$ 线性增长，却令错配率指数级下降，并在高维刺激（$K=8$）下结合 2–3 模块化规避高维感受野覆盖诅咒。
6. **高维非线性软白化约束主干高阶独立性（**[D16｜Zbontar et al. 2021｜Barlow Twins: Self-Supervised Learning via Redundancy Reduction｜Barlow Twins：通过冗余削减进行自监督学习](../papers/D-涌现的边界/D16-Zbontar-et-al-2021.md)**）**：在固定 $2048$ 维 ResNet-50 主干上，将非线性 projector 扩至 $16384$ 维并施加二阶去相关，等效于在核特征空间中压制主干表征的高阶统计依赖并抬高线性下游的可用信息。
---

##### 问题 7｜增加维度何时只增加无效参数甚至有害？（五大反例与失效条件）

理论的严谨性取决于是否能明确划出失效边界。以下五个明确反例说明“盲目增维”绝不自动等价于“能力涌现”：

1. **反例 1｜无结构随机稀疏扩张的奇异噪声放大（G21）**：在 [G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md) 中，若仅采用随机前馈权重扩张至 $N_C \gg N_S$ 并盲目压低稀疏度 $f \to 0$，微小类内刺激簇大小 $\Delta S$ 经硬阈值非线性会诱发**奇异平方根放大**（原刊 Eq. 1, p. 1215：$\Delta C \approx \sqrt{\frac{2}{\pi}|\log f|\Delta S}$，等价于输入噪声标准差 $\sigma$ 下的 Hermite 展开）：
$$
1 - C_{\mathrm{out}}(1 - \sigma^2; f) \approx \sigma \sqrt{\frac{2}{\pi}\ln\frac{1}{f}} \gg \sigma^2
$$

导致噪声放大随稀疏度提高而急剧恶化；与此同时，低维输入继承的类间过剩重叠使有效维度饱和于 $d_{\mathrm{eff}} \approx \frac{M}{1 + (M/N)\kappa(f)^2} \to \frac{N}{\kappa(f)^2}$，继续无上限增大 $M$ 无法突破瓶颈。
2. **反例 2｜过完备优化速度的** $O(1/\sqrt{N})$ **饱和平台（G20）**：在 [G20｜Takiyama & Okada 2012｜Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy｜运动皮层中由神经元冗余带来的学习速度最大化](../papers/G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md) 中，一旦神经元数超过饱和尺标（低维任务约 $N \approx 100$），自平均化残余涨落 $O(1/\sqrt{N})$ 已微乎其微，继续扩增神经元不再提供可观的学习加速（在存在代谢成本时净收益转负）。
3. **反例 3｜叠加部分表征相的损失平台（D19）**：在 [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) 中，当模型宽度低于临界值 $m < m^* \sim \bar E \log(n/\bar E)$ 时，系统滞留在部分表征相，总损失由被丢弃特征主导（$L \approx \frac{\bar E}{n}(\bar v^2 + \sigma_v^2)$），对宽度 $m$ 呈弱依赖平台；只有跨越 $m^*$ 后才能兑现 $1/m$ 的高速缩放红利。
4. **反例 4｜固定被动能耗预算下的高阶扩张反噬（G22）与高维投影边际递减（D16）**：在 [G22｜Johnston, Palmer & Freedman 2020｜Nonlinear Mixed Selectivity Supports Reliable Neural Computation｜非线性混合选择性如何支撑可靠的神经计算](../papers/G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md) 中，计入神经元维持能耗 $E = \varepsilon V + D_O$ 后，当 $E < E_{\mathrm{mixed}} = n^2 K^2 - n^2 K - n K$ 时，盲目升维至高阶混合码会耗尽脉冲发放预算 $V$，使解码错误率与低能量 MSE **反劣于低阶纯选择性码**；而在 [D16｜Zbontar et al. 2021｜Barlow Twins: Self-Supervised Learning via Redundancy Reduction｜Barlow Twins：通过冗余削减进行自监督学习](../papers/D-涌现的边界/D16-Zbontar-et-al-2021.md) 中，BYOL 扩大 projector 反而使精度下降（Table 7: $72.3\%$），且 Barlow Twins 在 $D > 16384$ 时遭遇 $O(D^2)$ 互相关显存瓶颈与固定主干容量上限。
5. **反例 5｜规范冗余（Gauge / Linear Redundancy）**：对已有表征施加线性重复拷贝 $h' = [h; A h]$ 或在无非线性激活的线性网络中插入超宽中间层，只增加零空间与参数规范自由度，既不改变函数映射也不提升有效预测维度或抗噪距离。

---

##### 问题 8｜向真实深度神经网络（Transformer / ViT / 视频世界模型）推广的鸿沟

从单隐层叠加玩具模型（D18, D19）和单层感官模型（G18–G24）迈向真实深度架构（Transformer、ViT、自回归/扩散视频世界模型），存在四条必须正视的理论鸿沟：

1. **多层非线性复合与“表征受限 vs 解析受限”耦合**：D18 在概念上将总损失拆分为宽度受限的 $f_m(m)$ 与深度解析受限的 $f_\ell(\ell)$，但玩具模型完全忽略了深度 $\ell$ 的分层特征构造与误差传播。真实 Transformer 与视频世界模型的误差不仅来自末层投影的重叠干扰，更来自中间多层对长程时空因果关系的组合推理失败。
2. **注意力动态路由与上下文依赖的瞬时特征字典**：线性叠加模型假设静态固定的权重矩阵 $W$ 与独立静态激活 $a_i$；但在 Transformer / ViT 中，Self-Attention 依据当前上下文动态重构信息流，使得同一隐空间方向在不同语境下被不同注意力头动态读取或覆盖——等效于“特征字典与激活支撑集随上下文动态演化”。
3. **残差流多义叠加、跨层叠加与回路级计算**：[D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) 已证实早期 MLP 层（去分词化多义叠加）与中间层（单义上下文消歧神经元）遵循截然不同的编码机制，且指出单层探针无法捕捉跨层叠加（cross-layer superposition）与分布式电路计算；[D05｜Gurnee et al. 2026｜Verbalizable Representations Form a Global Workspace in Language Models｜语言模型中可言说的表征如何形成全局工作空间](../papers/D-涌现的边界/D05-Gurnee-et-al-2026.md) 进一步表明，核心计算发生在跨层雅可比耦合的全局工作空间几何中，而非孤立单层的字典编码里。
4. **交叉熵/预测分布损失与连续物理外推**：D18 附录 A.2 将 LLM 交叉熵与 $1/m$ 重叠联系起来时，依赖末层隐状态完美对齐 LM head 行向量、行范数与 $m$ 无关且跨 token 重叠严格满足 $|W_i \cdot W_j|/\|W_i\|_2 \ll 1$ 等强近似，并将“原子特征”简化为静态词表 token——这既忽略了多词复合概念与连续时空物理潜变量（视频世界模型的核心对象），也未能刻画分布外泛化（OOD extrapolation）中的失败模式。
---

### 第三部分：不依赖字典的表征分析（Dictionary-Free Analysis: Jacobian Lens, Participation Ratio & Fisher Information）

第二部分的线性叠加框架（D18, D19, D17）均隐含了一个强前提：**存在一组人类或上帝视角预先给定的离散“原子特征字典”** $\{v_i\}_{i=1}^n$。然而，在真实的大语言模型与视频世界模型中，我们既不知道“真实特征”是什么，也不知道它们是否离散正交。

为此，[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](讨论01-隐式表征如何涌现/README.md) 第 13 节及编者补记提出了一套**不依赖任何特征字典的微分几何探针框架（Jacobian Lens）**。本节将以下公式明确标注为**【未验证的研究假说（Unverified Working Hypothesis）】**，绝不冒充既定定理，而是以最严苛的数学与物理视角逐条拷问全部 9 个关键问题、揭露其潜在数学漏洞，并给出严格的坐标不变修正方案。

> ⚠️ **【未验证的研究假说｜Unverified Working Hypothesis】**
> 设隐状态 $h \in \mathbb{R}^d$ 经下游预测映射 $F: \mathbb{R}^d \to \mathbb{R}^q$ 生成预测输出，定义局部雅可比、拉回度规（pullback metric）、期望度规与参与率（Participation Ratio, PR）：
>
> $$
J(h) = \frac{\partial F(h)}{\partial h}, \qquad G(h) = J(h)^\top J(h), \qquad \bar G = \mathbb{E}[G(h)], \qquad d_{\mathrm{eff}} = \frac{(\mathrm{tr}\,\bar G)^2}{\mathrm{tr}(\bar G^2)}
$$
>
> **待检验缩放假说**：模型随规模 $N$ 增长的测试损失衰减由有效预测维度主导：
>
> $$
L(N) - L_\infty \propto d_{\mathrm{eff}}(N)^{-\alpha}
$$
>
> 以下第 1–9 节对这一假说进行严格的可证伪性审查与数学重构。
>

---

#### 3.1 问题 1｜Participation Ratio（PR）是否适合描述有效预测维度？

**优势**：设 $\bar G$ 的特征值为 $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d \ge 0$，则 $d_{\mathrm{eff}} = \frac{(\sum_k \lambda_k)^2}{\sum_k \lambda_k^2} \in [1, d]$。它平滑可微、无需人工截断阈值，在各向同性谱（$\lambda_k \equiv c$）时严格等于 $d$，且仅依赖前二阶矩，可通过随机投影（Hutchinson 迹估计器）在大模型上高效估算；在 G20 中它还直接刻画优化谱的各向同性化程度。

**致命数学局限（重尾幂律谱下的发散失效证明）**：真实深度网络的协方差谱与 Hessian/Fisher 谱普遍服从重尾幂律衰减 $\lambda_k = c k^{-\beta}$（经验上常见 $\beta \in (0.8, 1.5)$）。考察 $d \to \infty$ 时 PR 的渐近行为：

- **当** $\beta > 1$ **时（重尾但可和）**：分子 $\sum_{k=1}^d k^{-\beta} \to \zeta(\beta) < \infty$，分母 $\sum_{k=1}^d k^{-2\beta} \to \zeta(2\beta) < \infty$，因此：
$$
d_{\mathrm{eff}} = \frac{\left(\sum_{k=1}^d k^{-\beta}\right)^2}{\sum_{k=1}^d k^{-2\beta}} \xrightarrow{d \to \infty} \frac{\zeta(\beta)^2}{\zeta(2\beta)} = O(1)
$$

**灾难性后果**：即使随着模型规模 $N$ 扩大，越来越多的高阶尾部预测方向被解锁（真实可分辨维度随 $N$ 持续增长，测试损失 $L(N) - L_\infty$ 持续按幂律下降），PR 却早已**锁死在一个有限的** $O(1)$ **常数上**！此时假说 $L(N) - L_\infty \propto d_{\mathrm{eff}}(N)^{-\alpha}$ 必然彻底崩坏。

- **当** $\beta = 1$ **时**：分子 $\sim (\ln d)^2$，分母 $\to \pi^2/6$，故 $d_{\mathrm{eff}} \sim \frac{6}{\pi^2}(\ln d)^2$，仅呈极慢的对数平方增长。
- **当** $1/2 < \beta < 1$ **时**：分母依然收敛至 $\zeta(2\beta)$（完全被前几个最大特征值垄断），$d_{\mathrm{eff}} \sim \frac{d^{2(1-\beta)}}{(1-\beta)^2 \zeta(2\beta)}$，对尾部变化高度迟钝。
**修正建议**：绝不能孤立依赖 PR 检验缩放假说，必须同步报告四类互补谱统计量：

1. PR $d_{\mathrm{eff}} = (\sum \lambda_k)^2 / \sum \lambda_k^2$（反映头部主模态各向同性度）；
2. **谱熵有效秩（Shannon Effective Rank）** $d_{\mathrm{ent}} = \exp\!\left(-\sum_k \tilde\lambda_k \ln \tilde\lambda_k\right)$（其中 $\tilde\lambda_k = \lambda_k / \sum_j \lambda_j$，对中尾部更敏感）；
3. **核岭有效自由度（Regularized Effective Dimension）** $d_\gamma = \mathrm{tr}\!\left(\bar G (\bar G + \gamma I)^{-1}\right) = \sum_k \frac{\lambda_k}{\lambda_k + \gamma}$（精确对应噪声底 $\gamma$ 下水填充激活的模态数，直接对接 G19 与核缩放律）；
4. **尾谱衰减指数** $\beta$（$\lambda_k \propto k^{-\beta}$）与截断阈值，直接追踪高阶模态的招募速度。
---

#### 3.2 问题 2｜$d_{\mathrm{eff}}$ 对隐藏状态坐标变换 $h' = A h$ 与非线性微分同胚 $\phi(h)$ 的敏感性（头号数学漏洞证明）

**结论：直接对原始** $\bar G = \mathbb{E}[J(h)^\top J(h)]$ **计算的** $d_{\mathrm{eff}}$ **仅在正交变换** $A \in O(d)$ **下不变，对任意一般可逆线性变换** $A \in GL(d)$**（乃至 ReLU 网络的等价神经元缩放！）高度敏感，是该假说的头号数学漏洞。**

**显式证明**：考虑任意可逆线性坐标变换 $h' = A h$（$A \in GL(d)$），新坐标系下的预测函数为 $F'(h') = F(A^{-1} h')$。由链式法则：

$$
J'(h') = \frac{\partial F'(h')}{\partial h'} = J(h) A^{-1}
$$

于是拉回度规及其期望按**合同变换（congruence transformation）**而非相似变换（similarity transformation）演化：

$$
G'(h') = J'(h')^\top J'(h') = A^{-\top} G(h) A^{-1}, \qquad \bar G' = A^{-\top} \bar G A^{-1}
$$

只有当 $A^\top = A^{-1}$（即 $A \in O(d)$）时，$A^{-\top} \bar G A^{-1} = A \bar G A^{-1}$ 才保谱；对任意非正交 $A$，特征值会被任意扭曲！

**破坏性反例（坐标任意操控）**：

- *人为压扁至* $1$：设原始模型完美各向同性 $\bar G = I_d$（$d_{\mathrm{eff}} = d$）。仅做对角缩放 $A = \mathrm{diag}(\varepsilon, 1, \dots, 1)$（在 ReLU / LayerNorm 架构中只需将第 1 个神经元输出权重乘以 $\varepsilon$、下游输入权重乘以 $\varepsilon^{-1}$，函数 $F$ 丝毫不变！），则 $\bar G' = \mathrm{diag}(\varepsilon^{-2}, 1, \dots, 1)$，得到：
$$
d_{\mathrm{eff}}' = \frac{(\varepsilon^{-2} + d - 1)^2}{\varepsilon^{-4} + d - 1} \xrightarrow{\varepsilon \to 0} 1
$$

- *人为拉满至* $d$：反之，对任意满秩但谱极度退化的模型 $\bar G = \mathrm{diag}(\lambda_1, \dots, \lambda_d)$（哪怕 $d_{\mathrm{eff}} \approx 1.01$），只需选取 $A = \mathrm{diag}(\sqrt{\lambda_1}, \dots, \sqrt{\lambda_d})$，立即可得 $\bar G' = I_d$，$d_{\mathrm{eff}}' = d$！
- *非线性微分同胚* $h' = \phi(h)$：此时 $G'(h') = (D\phi(h))^{-\top} G(h) (D\phi(h))^{-1}$，局部坐标伸缩因子随点 $h$ 变化，对期望 $\mathbb{E}[G'(h')]$ 更会破坏全局线性可比性。
---

#### 3.3 问题 3｜消除神经元尺度与跨模型坐标差异：协方差白化度量（严格 $GL(d)$ 不变性证明）

**核心物理直觉**：$G(h)$ 衡量的是“隐状态移动单位欧氏距离引起的输出变化”，但神经元的“单位欧氏距离”并无物理意义——真正有统计意义的步长单位是**隐状态在数据分布上的自然涨落尺度**，即由隐状态激活协方差矩阵 $\Sigma_h = \mathrm{Cov}(h) = \mathbb{E}[(h - \bar h)(h - \bar h)^\top]$ 诱导的 Mahalanobis 度规 $\Sigma_h^{-1}$。

**白化修正算子**：在 $\Sigma_h$ 满秩（若秩亏则限制在其像空间 $\mathrm{range}(\Sigma_h)$ 并取伪逆/白化投影）的前提下，定义**协方差归一化拉回度规**：

$$
\tilde G \equiv \Sigma_h^{1/2} \bar G \Sigma_h^{1/2}, \qquad M \equiv \Sigma_h \bar G
$$

注意到对称半正定矩阵 $\tilde G$ 与算子 $M = \Sigma_h \bar G$ 具有完全相同的非零特征值谱（因 $\tilde G = \Sigma_h^{-1/2} M \Sigma_h^{1/2}$）。

**定理（严格** $GL(d)$ **坐标不变性证明）**：对任意可逆仿射变换 $h' = A h + b$（$A \in GL(d)$），协方差与期望拉回度规分别按协变与逆变张量规律变换：

$$
\Sigma_{h'} = A \Sigma_h A^\top, \qquad \bar G' = A^{-\top} \bar G A^{-1}
$$

两者的乘积 $M' = \Sigma_{h'} \bar G'$ 恰好构成严格的**相似变换**：

$$
M' = \Sigma_{h'} \bar G' = \left(A \Sigma_h A^\top\right)\left(A^{-\top} \bar G A^{-1}\right) = A (\Sigma_h \bar G) A^{-1} = A M A^{-1}
$$

因此，对一切正整数 $p \ge 1$，谱矩严格不变：

$$
\mathrm{tr}\!\left(\tilde G'^p\right) = \mathrm{tr}\!\left((M')^p\right) = \mathrm{tr}\!\left(A M^p A^{-1}\right) = \mathrm{tr}(M^p) = \mathrm{tr}\!\left(\tilde G^p\right)
$$

从而**白化有效预测维度**对跨模型神经元尺度、归一化层增益与任意可逆线性重参数化**完全不变**：

$$
d_{\mathrm{eff}}^{\mathrm{whiten}} = \frac{\left(\mathrm{tr}(\Sigma_h \bar G)\right)^2}{\mathrm{tr}\!\left((\Sigma_h \bar G)^2\right)} = \frac{\left(\mathrm{tr}(\Sigma_h^{1/2} \bar G \Sigma_h^{1/2})\right)^2}{\mathrm{tr}\!\left((\Sigma_h^{1/2} \bar G \Sigma_h^{1/2})^2\right)}
$$

> **向非线性微分同胚的延伸**：若需比较经历非线性扭曲的两个网络，可用局域切空间协方差 $\Sigma_{\mathrm{loc}}(h)$ 构造逐点不变量 $\mathbb{E}_h[\mathrm{spec}(\Sigma_{\mathrm{loc}}(h) G(h))]$，或在数据流形上直接沿输入扰动 $\delta x$ 的诱导切向量计算拉回度量。

---

#### 3.4 问题 4｜引入 Fisher 信息 $\mathcal{I}(h)$ 消除输出坐标依赖（衔接 G24 与讨论 01 第 13 节）

即使通过 $\Sigma_h$ 彻底解决了**输入侧（隐状态 $h$）**的坐标不变性，原始 $G(h) = J(h)^\top J(h)$ 仍残留一个隐蔽漏洞：**输出侧的欧氏度规依赖**！例如，取 $F(h)$ 为未归一化 logits、softmax 概率、还是经过温度缩放的预测特征，都会改变 $J^\top J$ 的特征谱。

对于任意概率预测模型 $P_h(y) = p(y \mid h)$（如 LLM 的下一词元分布或视频世界模型的未来帧预测分布），引入信息几何中的 **Fisher 信息矩阵（Fisher Information Matrix, FIM）** 即可彻底消除输出侧坐标依赖：

$$
\mathcal{I}(h) = \mathbb{E}_{y \sim P_h}\!\left[\nabla_h \log P_h(y)\,\nabla_h \log P_h(y)^\top\right]
$$

严格呼应 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](讨论01-隐式表征如何涌现/README.md) 第 13 节编者补记，Fisher 信息正是预测分布空间上 KL 散度与 Jensen–Shannon（JS）散度的唯一内禀二阶黎曼度规（Chentsov 定理保证其对任意输出充分统计量重参数化严格不变）：

$$
D_{\mathrm{KL}}(P_h \,\|\, P_{h + \delta h}) = \frac{1}{2}\,\delta h^\top \mathcal{I}(h)\,\delta h + o(\|\delta h\|^2), \qquad D_{\mathrm{JS}}(P_h, P_{h + \delta h}) = \frac{1}{8}\,\delta h^\top \mathcal{I}(h)\,\delta h + o(\|\delta h\|^2)
$$

将输入侧协方差白化 $\Sigma_h$ 与输出侧 Fisher 度规 $\bar{\mathcal{I}} = \mathbb{E}_h[\mathcal{I}(h)]$ 结合，便得到本专题推荐的**双侧坐标不变广义特征值谱**：

$$
\mathrm{spec}\!\left(\Sigma_h \bar{\mathcal{I}}\right) = \mathrm{spec}\!\left(\Sigma_h^{1/2} \bar{\mathcal{I}} \Sigma_h^{1/2}\right)
$$

- **与** [G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md) **的精确理论桥接**：在 G24 的线性高斯编码模型 $y = W x + \epsilon$（$x \sim \mathcal{N}(0, Q), \epsilon \sim \mathcal{N}(0, R)$）中，后验精度矩阵为 $\Sigma^{-1} = W^\top R^{-1} W + Q^{-1} = \mathcal{I}_{\mathrm{enc}} + Q^{-1}$。用刺激先验协方差 $Q$ 进行白化后，后验信息增益完全由无量纲谱 $\mathrm{spec}(Q^{1/2} \mathcal{I}_{\mathrm{enc}} Q^{1/2})$ 决定——这正是 $\mathrm{spec}(\Sigma_h^{1/2} \bar{\mathcal{I}} \Sigma_h^{1/2})$ 的统计规范原型！
- **不可忽视的理论边界（来自 G22, G23）**：Fisher 信息本质上是**局部无穷小曲率**（$\|\delta h\| \to 0$），它精确刻画局部估计方差下界（Cramér–Rao 界 / 局部 MSE），却**对非局部的灾难性阈值错误（G22 的 Voronoi 边界跳跃）与多物体绑定错配（G23 的 swap error）视而不见**！因此完整评估表征几何必须将局部 $\mathrm{spec}(\Sigma_h \bar{\mathcal{I}})$ 与全局大扰动散度/错配率相结合。
---

#### 3.5 问题 5｜一阶 $\bar J$ 与二阶 $\bar G$ 的方差分解：共享表征 vs 语境特异性 / 多义叠加

在白化坐标系（已令 $\tilde h = \Sigma_h^{-1/2}(h - \bar h)$）下，令 $\bar J = \mathbb{E}[J(\tilde h)]$。二阶期望度规 $\bar G = \mathbb{E}[J(\tilde h)^\top J(\tilde h)]$ 满足精确的正交方差分解：

$$
\bar G = \underbrace{\bar J^\top \bar J}_{\text{跨语境共享线性效应 } \bar G_{\mathrm{shared}}} + \underbrace{\mathbb{E}\!\left[(J(\tilde h) - \bar J)^\top (J(\tilde h) - \bar J)\right]}_{\text{语境依赖涨落项 } \mathrm{Cov}(J)}
$$

对隐空间中任意单位方向 $v \in \mathbb{S}^{d-1}$，定义其**跨语境一致率（cross-context consistency ratio）**：

$$
\rho(v) \equiv \frac{v^\top \bar J^\top \bar J v}{v^\top \bar G v} = \frac{\left\|\mathbb{E}[J(\tilde h) v]\right\|_2^2}{\mathbb{E}\!\left[\|J(\tilde h) v\|_2^2\right]} \in [0, 1]
$$

这一完全不依赖特征字典的无量纲指标把隐空间方向清晰划分为两类截然不同的几何相态：

- **高一致率方向（**$\rho(v) \to 1$**）**：无论处于何种上下文 $\tilde h$，沿 $v$ 扰动隐状态都在输出空间产生高度一致的线性预测偏移。这正是**全局共享、单义且可直接跨语境复用的线性特征子空间**（高度呼应 [D05｜Gurnee et al. 2026｜Verbalizable Representations Form a Global Workspace in Language Models｜语言模型中可言说的表征如何形成全局工作空间](../papers/D-涌现的边界/D05-Gurnee-et-al-2026.md) 的共享工作空间轴与 [D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) 中间层的单义上下文神经元）。
- **低一致率强敏感方向（**$\rho(v) \to 0$ **且** $v^\top \bar G v \gg 0$**）**：沿 $v$ 扰动对预测影响巨大，但其输出方向随语境剧烈旋转或反号，导致均值 $\mathbb{E}[J(\tilde h)v]$ 相互抵消，能量全部沉积在 $\mathrm{Cov}(J)$ 中。其物理来源有二：(a) **真实的非线性语境门控/绑定计算**（如条件路由、逻辑异或、多刺激分配）；(b) **多义表征叠加（polysemantic superposition）**——同一隐空间方向在语境 $A$ 下编码语义特征 $f_1$、在语境 $B$ 下编码无关特征 $f_2$，导致局部输出梯度在不同激活簇中指向近乎正交或冲突的方向！
> **批判性警示**：仅凭 $\rho(v) \to 0$ 无法自动区分“有益的非线性上下文计算”与“有害的叠加串扰”——必须结合 3.8 节提出的跨语境分簇与二阶交互曲率检验加以剥离。

---

#### 3.6 问题 6｜有效维度 $d_{\mathrm{eff}}$ 增加是否必然意味着模型能力增强？（四大反例）

**明确回答：否！** $d_{\mathrm{eff}}$（即便经过白化与 Fisher 修正）衡量的是“模型对多少独立隐方向在预测分布上保持敏感”，它只是能力扩张的**必要通道条件之一，绝非充分条件**。反例清晰如下：

1. **高频过拟合与噪声记忆**：一个在有限训练集上记忆随机标签噪声的模型，其决策边界高度锯齿化，局部梯度 $J(h)$ 在大量高频正交方向上剧烈振荡，导致 $\bar G$ 谱被人为拉平、$d_{\mathrm{eff}}$ 虚高，但测试集泛化损失 $L_{\mathrm{test}}$ 严重恶化。
2. **无结构随机稀疏扩张（G21 反例）**：盲目提高随机前馈扩张维数并过度稀疏化，通过奇异噪声放大制造出大量随机翻转比特，拉高表征空间的表观方差维度，却破坏下游线性可分性。
3. **无意义的细节拟合 vs 任务对齐预测（G24 反例）**：[G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md) 表明，若编码器为了最大化信息白化（infomax）而把资源分散给极低方差高频噪声，虽提高了表征有效维，但在 $L_p$ / covtropy 等惩罚大误差的下游任务中反而表现更差。
4. **局部可探测但未融入因果计算（D06 & D17 反例）**：若某些高敏感方向仅服务于局部表层统计（如复制词表频次或可言说但未驱动规划的旁路表征，见 [D06｜Dabir et al. 2026｜Verbalizable Representations Emerge Before Workspace Functions in Language Models｜在语言模型中，可言说的表征先于工作空间功能出现](../papers/D-涌现的边界/D06-Dabir-et-al-2026.md) 与 [D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) A.16 阴性消融），它们会抬高短期单步预测的 $d_{\mathrm{eff}}$，却不转化为稳健的泛化与组合推理能力。
---

#### 3.7 问题 7｜五个极易混淆的维度概念严格对照

文献与讨论中常把以下五个概念混为一谈，导致对 Scaling Laws 的误判。下表给出其严格数学定义、坐标不变性与层级不等式：

| 维度概念 | 记号 | 严格数学定义 | 坐标不变性 | 典型关系与混淆后果 |
|---|---|---|---|---|
| **1. 神经元数量 / 参数规模** | $N$ | 网络中计算单元（如 MLP 神经元）或可训练参数总数 | 架构绑定 | 决定非线性计算预算与优化自平均化（G20）；与隐层宽度的关系随架构而异（如 Chinchilla 中 $N \propto m^{2.52}$，D18）。 |
| **2. 表征/嵌入维度** | $d$ 或 $m$ | 隐状态向量 $h \in \mathbb{R}^d$ 所处的环境欧氏空间维数（残差流宽度 / 瓶颈维度） | 固定架构常数 | 决定静态线性叠加的几何装填上限（Welch 界 $\sim 1/d$，D18/D19）；存在规范冗余时 $d$ 可远大于真实活跃维度。 |
| **3. 数据/表征内在维度（ID）** | $d_{\mathrm{ID}}$ | 隐状态激活流形 $\mathcal{M}_h \subset \mathbb{R}^d$ 的局部拓扑/豪斯多夫维数（常以 TwoNN、Levina–Bickel 估计） | 微分同胚不变 | 反映输入数据经编码后占据的流形自由度；若流形高度弯曲，其线性协方差秩可远大于 $d_{\mathrm{ID}}$，而无预测价值的噪声也会抬高 $d_{\mathrm{ID}}$。 |
| **4. 有效预测维度** | $d_{\mathrm{eff}}^{\mathrm{inv}}$ | 双侧坐标不变谱 $\mathrm{spec}(\Sigma_h \bar{\mathcal{I}})$ 的有效维数（结合 PR、谱熵 $d_{\mathrm{ent}}$ 与岭自由度 $d_\gamma$） | 输入 $GL(d)$ 且输出重参数化严格不变 | 剥离了预测无关的零空间 $\ker(\mathcal{I})$ 与坐标缩放伪影；衡量预测分布真正依赖的隐方向数目，受限于 $\mathrm{rank}(\Sigma_h \bar{\mathcal{I}}) \le d$（但可同时包含 $\bar G_{\mathrm{shared}}$ 与 $\mathrm{Cov}(J)$）。 |
| **5. 可复用能力/变换维度** | $d_{\mathrm{reuse}}$ | 在不同语境/下游任务下保持高一致率 $\rho(v) \approx 1$ 且经因果干预验证可组合复用的独立功能轴数目（如 J-space 共享子空间维数） | 功能/因果不变 | 最严格的核心指标：通常满足 $d_{\mathrm{reuse}} \le d_{\mathrm{eff}}^{\mathrm{inv}} \le d$；正是它直接关联“从表征涌现到真正跨任务泛化能力涌现”的跃迁。 |

---

#### 3.8 问题 8｜不预先定义语义特征字典，能否分析 Representation Interference？

**可以！** 放弃人工语义标签后，“特征干扰”可以严格重新定义为**同一隐空间子空间在不同语境或不同预测功能之间的梯度冲突与二阶非线性串扰**。以下是三条完全不依赖字典、可直接在大模型与世界模型上落地的数学路径：

1. **路径 1｜跨语境 Jacobian 核与一致性谱** $\rho(v)$ **分解**：
  - 将 $\bar{\mathcal{I}}$（白化后）分解为 $\bar J^\top \bar J + \mathrm{Cov}(J)$，并构造样本间雅可比对齐核：
$$
K_J(h_1, h_2) = \mathrm{tr}\!\left(\Sigma_h^{1/2} J(h_1)^\top J(h_2) \Sigma_h^{1/2}\right)
$$

- 对同一高敏感方向 $v$，考察局部输出响应向量 $\{J(h) v\}_{h \sim \mathcal{D}}$ 的方向分布。若 $v$ 在不同样本簇上指向多个近乎正交或反号的输出子空间（呈现多峰低内积聚类，且 $\rho(v) \ll 1$），便在完全无字典条件下捕捉到了**多义叠加的几何指纹**；随着宽度 $m$ 扩大，观察能量如何从 $\mathrm{Cov}(J)$ 迁移至 $\bar J^\top \bar J$（$\rho(v)$ 上升），即可字典无关地量化“去叠加化（de-superposition）”与“特征分裂（D17）”。
1. **路径 2｜随机/主切向量的二阶交互曲率（Bilinear Directional Interference）**：
  - 在固定语境 $h$ 上，取当前 Fisher 矩阵 $\mathcal{I}(h)$ 的两条正交主特征方向 $u, v$（即当前样本最敏感的两个无字典局部因子）。测量沿 $u$ 与 $v$ 联合微扰时，预测分布散度或对数似然的**非加性交互残差**：
$$
\Delta_{\mathrm{int}}(u, v; h) \equiv \left.\frac{\partial^2}{\partial \epsilon_1 \partial \epsilon_2} D_{\mathrm{KL}}\!\left(P_h \,\|\, P_{h + \epsilon_1 u + \epsilon_2 v}\right)\right|_{\epsilon_1=\epsilon_2=0} \quad \text{及} \quad \mathcal{C}_{uv}(h) = \left\| \nabla_u \!\left(J(h) v\right) \right\|_2
$$

- 若 $u, v$ 对应解耦的独立预测因子，扰动 $u$ 不应剧烈扭曲沿 $v$ 的局部预测雅可比；若存在表征瓶颈下的强叠加干扰或阈值泄露（如 ReLU 门控互相触发），则非零交叉曲率 $\mathcal{C}_{uv}(h)$ 会系统性放大，且其均值应随模型宽度 $m$ 按幂律衰减。
1. **路径 3｜多步/多模态自监督预测头的诱导子空间主角度与因果泄露**：
  - 无需任何人工语义概念，直接利用模型自身的自监督预测任务族——例如语言模型预测未来 $t+1$ 步 vs $t+k$ 步（$k=4, 16, 64$），或视频世界模型预测不同空间尺度/光流/未来帧的预测头 $F_1(h), F_2(h)$——分别导出其白化 Fisher 度量 $\tilde{\mathcal{I}}_1, \tilde{\mathcal{I}}_2$。
  - 计算两者的**算子重叠（subspace interference index）**：
$$
\Omega(\tilde{\mathcal{I}}_1, \tilde{\mathcal{I}}_2) = \frac{\mathrm{tr}\!\left(\tilde{\mathcal{I}}_1 \tilde{\mathcal{I}}_2\right)}{\|\tilde{\mathcal{I}}_1\|_F \,\|\tilde{\mathcal{I}}_2\|_F} \in [0, 1]
$$

- 并结合主角度（principal angles）与**跨头因果泄露**（沿 $\tilde{\mathcal{I}}_1$ 的主方向施加零影响于 $F_1$ 或定向干预时，测量对 $F_2$ 预测分布 $D_{\mathrm{JS}}(P^{(2)}_h, P^{(2)}_{h+\delta h})$ 的意外扰动）。这直接把“预定义特征间的向量重叠”推广为“内生预测功能间的子空间干扰”。
---

#### 3.9 问题 9｜与 V-information、SMT、J-space 及预测等价/因果态的统一理论映射

将上述字典无关几何框架与知识库中已有核心理论严密对接，可形成一张贯通信息论、流形几何与因果机制的统一蓝图：

| 理论框架 | 核心数学对象 | 与 Jacobian / Fisher 几何的精确映射 | 对“冗余 $\to$ 涌现”的核心解释力 |
|---|---|---|---|
| **V-information**<br>（[Untitled](../papers/G-预测冗余与抽象理论/G10-Xu-et-al-2020.md)） | 预测家族 $\mathcal{V}$ 受限下的可用信息 $I_{\mathcal{V}}(H \to Y) = H_{\mathcal{V}}(Y) - H_{\mathcal{V}}(Y \mid H)$ | 线性预测族 $\mathcal{V}_{\mathrm{lin}}$ 仅能提取高一致率 $\rho(v) \to 1$ 的 $\bar J^\top \bar J$ 子空间信息；而沉积在 $\mathrm{Cov}(J)$ 中的信息虽在香农意义下存在，却需高阶非线性读出（如 G22 混合选择性、G23 联合绑定层）才具备正的 $\mathcal{V}$-information。 | 精确解释为何无噪香农互信息饱和后，继续 Scale Up（或经过高维非线性展开）仍能把“隐含信息”转化为下游低复杂度读出器可用的 $\mathcal{V}$-information。 |
| **Sparse Manifold Transform (SMT)**<br>（C02, C07） | 稀疏编码 + 流形平滑算子，将弯曲数据流形展平为高维准线性空间 | 在流形高度弯曲时，切空间 $J(h)$ 随位置剧烈转动导致 $\mathrm{Cov}(J)$ 巨大、$\rho(v) \to 0$；SMT 式的过完备稀疏展平（呼应 G06, G19, G21）本质上是把局部 Fisher 度量平坦化、把能量从 $\mathrm{Cov}(J)$ 搬运到全局一致的 $\bar J^\top \bar J$。 | 揭示了“维度扩张 + 稀疏性”之所以促进泛化，是因为它把非线性弯曲流形转化为可用简单线性插值泛化的平坦几何。 |
| **J-space 全局工作空间与可言说分离**<br>（[Untitled](../papers/D-涌现的边界/D05-Gurnee-et-al-2026.md)；[Untitled](../papers/D-涌现的边界/D06-Dabir-et-al-2026.md)） | 跨层雅可比 $J_{\ell_1 \to \ell_2}$ 诱导的共享子空间；可言说线性可读性 vs 因果工作空间使用 | D05 的跨层雅可比几何直接对应本框架中层间拉回度规与高 $\rho(v)$ 共享工作空间；D06 发现“可言说/线性可探测表征”早于“工作空间因果功能”，正对应局部 $I_{\mathcal{V}_{\mathrm{lin}}} > 0$（探针可读）但该方向对下游决策预测头的 Fisher 敏感度 $\mathcal{I}_{\mathrm{policy}}(h)$ 仍近乎为零。 | 严格界定“表征出现 $\neq$ 因果使用 $\neq$ 能力涌现”（与 D17 A.16 事实神经元单点消融阴性结果完全一致），避免被静态探针准确率误导。 |
| **预测等价与因果态**<br>（Causal States / $\varepsilon$-machine, G01） | 等价类 $h_1 \sim_{\mathrm{pred}} h_2 \iff P(\text{future} \mid h_1) = P(\text{future} \mid h_2)$ | 预测分布的 Fisher 信息矩阵 $\mathcal{I}(h)$ 正是商流形（因果态空间 $\mathcal{H} / \sim_{\mathrm{pred}}$）上的无穷小黎曼度规：$\ker \mathcal{I}(h)$ 精确刻画了预测等价的**冗余规范方向**，而 $\mathrm{range}(\mathcal{I}(h))$ 刻画了最小充分因果态的局部切空间！ | 给“冗余削减”以最深刻的现代定义：压缩 $\ker \mathcal{I}(h)$ 中无益噪声冗余，同时以过完备低重叠几何（$d_{\mathrm{eff}}^{\mathrm{inv}} \uparrow$）清晰展开 $\mathrm{range}(\mathcal{I}(h))$ 上的预测因果态。 |

---

### 第四部分：研究空白与 12 篇论文全景对比表（Research Gaps & Master Comparison Table）

#### 4.1 批判性总结：尚未被现有理论解决的六大核心研究空白

综合全部 12 篇经典与前沿论文以及讨论 01 的几何重构，当前“从冗余到涌现”的理论版图仍存在六块关键拼图亟待突破：

1. **空白 1｜预定义原子特征叠加（D18, D19）无法解释自然数据中的自主“特征发现（Feature Discovery）”**
这是对当前叠加 Scaling 理论最尖锐的批判：在 D18 与 D19（以及 Anthropic 原始玩具模型）中，全部 $n$ 个正交特征在输入端已被外生预设为基向量 $e_1, \dots, e_n$，网络所做的仅是“压缩编码与阈值检索”，**从未自己发现过任何一个新特征**！因此，D19 的“部分相 $\to$ 完整相”跃迁只能解释为何已有低频特征跨过阈值 $m^*$ 后突然被分配非零权重，却完全无法解释：真实深度网络如何从连续像素或词元共现流中**自发构造出原本不存在于输入基中的抽象概念、层次化组合特征与物理守恒量**，也无法解释 [D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) 中粗粒度概念随规模裂解为细粒度子概念的**特征分裂（feature splitting）**动力学。
2. **空白 2｜“表征四阶段”与连续缩放下离散表观涌现的统一动力学**
现有理论分别刻画了不同切面：D19 给出叠加连续相变（$m^*$），G22 给出代谢能耗阶梯跃迁（$E_{O \to O+1}$），D17 观察到事实神经元的量化涌现，D06 证明可言说表征先于工作空间功能。然而，尚无统一动力学理论能端到端刻画一个隐式概念如何依次经历：**（1）压缩编码出现** $\to$**（2）线性可读（**$I_{\mathcal{V}_{\mathrm{lin}}} > 0$**）**$\to$**（3）因果接入预测/决策回路（下游** $\mathcal{I}(h)$ **敏感）**$\to$**（4）跨语境可复用变换（**$\rho(v) \to 1$ **与 J-space 共享）**，并解释为何前两阶段平滑演化而第四阶段常表现为离散的能力跃迁。
3. **空白 3｜多层非线性复合、注意力动态路由与跨层叠加理论的缺失**
D18/D19 局限于单隐层恒等重构，G19/G20/G21/G24 局限于单层/浅层前馈映射。在深度 Transformer 与视频世界模型中，宽度 $m$ 的叠加干扰与深度 $\ell$ 的分层解析（$f_\ell(\ell)$）强耦合，注意力机制还引入了依赖上下文的动态稀疏子空间路由，且表征往往以跨层叠加形式存在（D17 明确承认的盲区）。构建涵盖动态路由与跨层雅可比耦合的深度叠加理论仍是空白。
4. **空白 4｜统计样本效率（G18/G19）、优化动力学（G20）与叠加容量几何（D18/D19）的联合 Scaling Law**
D18 与 D19 均采用无限在线采样（只刻画模型近似/容量误差，忽略数据量 $D$）；G18 聚焦静态离散计数；G20 聚焦线性梯度收敛速度。真实大模型同时受计算预算 $C$、参数量 $N$、宽度 $m$、数据量 $D$ 与步数 $T$ 联合约束（如 Chinchilla 最优配比）。如何把“统计学习效率 + 优化谱条件数 + 强叠加几何干扰”纳入同一偏微分/统计物理缩放方程，尚未实现。
5. **空白 5｜局部 Fisher 几何与非局部灾难性/绑定误差的统一测度**
[G22｜Johnston, Palmer & Freedman 2020｜Nonlinear Mixed Selectivity Supports Reliable Neural Computation｜非线性混合选择性如何支撑可靠的神经计算](../papers/G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md) 与 [G23｜Johnston & Freedman 2023｜Redundant Representations Are Required to Disambiguate Simultaneously Presented Complex Stimuli｜同时呈现复杂刺激时的消歧为何需要冗余表征](../papers/G-预测冗余与抽象理论/G23-Johnston-Freedman-2023.md) 清晰证明，表征的局部精度（由 Fisher 信息控制）与全局抗错配/抗跳跃可靠性（由 Voronoi 最小距离与共享冗余维数控制）之间存在深刻权衡。当前讨论 01 第 13 节的 Jacobian/Fisher 框架天然局限于二阶局部展开，亟需发展能够同时检测“局部灵敏度”与“全局绑定崩塌/幻觉跳跃”的多尺度几何指标。
6. **空白 6｜规范性损失的不可辨识性与真实预测任务中的最优冗余结构**
[G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md) 揭示了规范性理论的深刻困境：改变后验损失泛函（如 $p \to 0$ 的 infomax vs $p > 2$ 的 covtropy）可以彻底翻转“去相关白化”与“保留/增强相关性”的最优结论，且先验、约束与损失之间存在不可辨识性。在自回归语言建模、具身控制与视频世界模型等非重构预测任务中，究竟应当在哪些层级保留冗余、在哪些层级施加正交化，仍缺乏可证伪的理论与受控实验判据。
---

#### 4.2 12 篇核心论文全景对比表（Master Comparison Table）

| 编号与论文 | 基本假设 | 数学模型 | 优化目标 | 核心结论 | 证据类型 | 主要局限 | 与本研究的关系 |
|---|---|---|---|---|---|---|---|
| [Untitled](../papers/G-预测冗余与抽象理论/G06-Barlow-2001.md) | 感官输入蕴含丰富统计冗余；生物神经系统需通过局部可塑性检测统计规律与可疑巧合（suspicious coincidences），而非仅执行香农信道压缩。 | 概念性神经信息论框架：从 1961 年因子编码压缩转向高维稀疏过完备表征、降低事件表征重叠（§2.7 援引 G18 统计效率界）。 | 将环境统计冗余转化为显性、低重叠、易于局部神经机制学习和推理的表征结构（redundancy exploitation）。 | 正式修正 1961 年“压缩式冗余削减”假说：大脑皮层大规模扩张神经元旨在通过过完备稀疏编码消除表征重叠，在保持信息的同时令统计规律以低阶形式显性化。 | 理论综述、历史实验再诠释（视觉皮层扩展、稀疏编码、动物条件反射）与 G18 理论定量引述。 | 主体为规范性与概念综合框架，未给出多层非线性网络端到端学习算法或精确几何缩放律。 | 全专题思想总源头：直接确立“从压缩去冗余到高维低重叠显性化”的核心范式转向，被 G19、G20、G23、G24、D16、D17 直接引用/衔接。 |
| [Untitled](../papers/G-预测冗余与抽象理论/G18-Gardner-Medwin-Barlow-2001.md) | $Z$ 个二值神经元、随机抽取 $W_i$ 激活细胞（激活率 $\alpha_i=W_i/Z$）；$N$ 个离散互斥事件独立泊松到达 $m_i\sim\mathrm{Poisson}(\mu_i)$；已知全局 $M,\bar\alpha,W_c$；比较突触前（$Z$ 变量）与全连接 Hebbian（$Z^2$ 变量）局部计数。 | 投影模型 $\rho=\frac{1}{Z-1}\frac{\sum_{j\neq c}\alpha_j(1-\alpha_j)(\mu_j[+\mu_j^2])}{\alpha_c(1-\alpha_c)\mu_c}$（Eq. 3.10）与等 $\alpha$ 下 $\rho=\Phi_c/(Z-1)$（Eq. 4.3）；支持模型四阶超几何方差与 $\rho=\xi\Phi_c/Z^2$（Eqs. 3.15–3.17, 4.4）；Fisher 效率 $e=(1+\rho)^{-1}$（Eq. 1.2）。 | 量化分布式表征重叠如何放大频率估计方差、压低 Fisher 统计效率，并确定网络规模 $Z$、稀疏度 $\alpha$ 与事件频次分布对高效计数上限的约束。 | 表征容量（$2^Z$）与 50% 效率计数容量（$<Z$ 或 $0.1\text{–}0.25\,Z^2$）存在指数鸿沟；等 $\alpha$ 下稀疏度不助投影模型却使支持模型在 $\alpha_{\mathrm{opt}}\approx 1/\sqrt{2Z}$ 达最优；罕见重要事件须增大激活率（$\alpha\propto\mu^{-1\sim-1.3}$）；导出皮层五大设计原则。 | 精确超几何方差解析推导（Eqs. 1.1–4.4）+ LABVIEW 蒙特卡洛仿真（Fig. 4：$Z=100,W=10$ 验证 50%/93.3%/8.3% 理论效率）+ 等效率等高线与四点扩容算例（Fig. 5）+ 非均匀频率仿真（Fig. 6）。 | 限于二值随机无结构码、独立泊松互斥事件与局部加性匹配滤波读出，未含全局反卷积、有益语义重叠、连续流形与并行多刺激；原刊 Eq. (3.9) 有 $(1-1/Z)$ 印误。 | 奠定核心问题 1–5 与数学框架基石：Eq. (3.8) 离散重叠方差与 D18/D19 叠加干扰精确同构，为 G06 §2.7 定量核心并被 G22 直接引用，亦呼应 G10 与 $d_{\mathrm{eff}}$。 |
| [Untitled](../papers/G-预测冗余与抽象理论/G19-Doi-Lewicki-2004.md) | 线性编码 $r = Wx + n$ 与线性解码 $\hat x = Ar$；加性各向同性高斯通道噪声 $n \sim \mathcal{N}(0, \sigma_n^2 I)$；单单元干净方差固定为 $\sigma_t^2$；仅施边际稀疏先验而不强制统计独立；允许 $M \ge D$。 | $C(A, W) = \langle \|e\|^2 \rangle - \lambda_1 \sum_i \langle \ln p(u_i)\rangle + \lambda_2 \sum_i (\ln(\langle u_i^2\rangle/\sigma_t^2))^2$；最优解码器为线性 Wiener 滤波 $A^* = \Sigma_x W^\top(W\Sigma_x W^\top + \sigma_n^2 I)^{-1}$。 | 在单单元有限信息容量约束下，平衡边际稀疏性与抗噪有益冗余以最小化重构误差并解释 V1 过完备扩增。 | 80% 通道噪声下 1× 模型误差 $23.8\%$（白化 ICA 为 $82.7\%$）；过完备扩增 $1\times \to 8\times$ 使误差单调降至 $6.2\%$ 并涌现多尺度 Gabor 感受野；8×@80% 与 1×@10% PC 谱重合，揭示“单元增 $N$ 倍 $\approx$ 噪声降 $N$ 倍”标度律。 | 2D 拉普拉斯合成数据（Fig. 1）+ 62 幅自然图像 $5\times 10^6$ 个 $8\times 8$ 图像块（$D=63$，Fig. 2–4 的 1×–8× 与 10%–80% 噪声 MSE 及 PC 重构谱）。 | 编解码全线性、无侧抑制与输入噪声；8×8 图像块仅覆约 1 个倍频程且频率呈钟形而非 V1 低频占优；未给 $\lambda_1,\lambda_2$ 与 $p(u_i)$ 显式形式。 | 直接引用 G06；展示 $M \ge D$ 后继续 Scale Up 以 $O(1/N)$ 压低通道噪声并借水填充招募尾部精细特征（实测 $\mathrm{MSE} \propto M^{-0.65}$），线性 Fisher 矩阵 $W^\top W/\sigma_n^2$ 直接对接讨论 01。 |
| [Untitled](../papers/G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md) | 线性前馈发放率网络 $A_t = W_t t + \sigma_a \xi_t$、输出 $x = R Z A_t$；解码器按 $O(1/N)$ 缩放、学习率 $\eta = N B$；含突触衰减与活动/可塑性噪声；仿真拓展至循环、非线性与随机梯度。 | 权值更新 $W_{t+1} = A W_t + N B Z^\top R^\top e_t t^\top + \sigma_p \zeta_t$；误差收敛由解码器 Gram 矩阵 $L = N R Z Z^\top R^\top \in \mathbb{R}^{T\times T}$ 的最小特征值 $\lambda_{\min}$ 主导。 | 最小化手部运动目标与扰动输出间的平方误差 $E^t = \frac{1}{2}\|t_{k(t)} - x_{k(t)}^t\|^2$，探究最大化学习速度与抗噪稳定性的冗余条件。 | 充分神经元冗余（$N \gg T$）经自平均化使 $L$ 谱各向同性化（消除 $O(1/\sqrt{N})$ 分裂），是最大化学习速度的充要条件；解释学习速度随 $N$ 饱和（$N \approx 100$ 后收益极小）；同步降低噪声误差与衰减残差。 | 解析特征值与多目标递推证明（Eqs. 1–35）+ 1000 组蒙特卡洛仿真（Figs. 2–7, S1–S5），涵盖可适应解码器、偏态 PD 分布、非线性/循环网络与随机梯度。 | 解析证明仅限线性前馈与固定解码器；未计入代谢能耗故最优在 $N \to \infty$；高维任务对照仅用单目标 $K=1$；原文个别方程存在印刷笔误。 | 直接引用 G06；确立“优化动力学加速”独立于表征容量的核心机制，其 $L = N R Z Z^\top R^\top$ 各向同性化与讨论 01 拉回度规谱平坦化及 $d_{\mathrm{eff}}$ 最大化高度同构。 |
| [Untitled](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md) | 三层二值前馈网络（$N_S \to N_C > N_S \to$ 读出）；$P$ 个离散聚类输入（簇大小 $\Delta S$）；热力学极限 $N_S,N_C,P\to\infty$ 且 $N_C f \gg 1$；比较随机权重 $J$ 与无监督协方差 Hebb 结构化权重（Eq. 8）。 | 随机投影：$\Delta C \approx \sqrt{\frac{2}{\pi} | \log f | \Delta S}$（Eqs. 1, 12），$Q \approx 2f | \log f | $（Eqs. 3, 16），$\mathrm{SNR}=(1-\Delta C)^2/(\alpha_C+\alpha_S Q^2)$（Eq. 5），$N_C^{\mathrm{sat}}=N_S/Q^2$（Eq. 6），$f_{\mathrm{opt}}\propto(N_S/N_C)^{1/2}(\Delta S)^{1/4}$（Eq. 7）；结构化投影：$\Delta C, Q$ 按 $1/(\alpha_S f)$ 指数衰减（Eqs. 9–10, 13–19）。 | 定量揭示扩张比 $N_C/N_S$、稀疏度 $f$ 与前馈突触结构如何共同决定类内噪声 $\Delta C$、过剩重叠 $Q$ 与下游线性分类容量。 |
| [Untitled](../papers/G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md) | $K$ 个离散特征（各 $n$ 取值）经 $O$ 阶完全组合指示编码与线性变换 $\beta$ 归一化能量 $V$；加性高斯信道噪声（扩展至泊松/输入噪声/连续刺激）；最大似然解码；总能耗 $E = \varepsilon V + D_O$。 | $D_O = \binom{K}{O}n^O$、$P_O = \binom{K}{O}$、$\Delta_O^2 / P_O = 2O/K$；Union Bound $P_E \approx N_\Delta(O)Q(\mathrm{SNR}/\sqrt{2K/O})$；总能耗相变阈值 $E_{O\to O+1} = (nK - (n+1)O)D_O$。 | 在固定脉冲能量 $V$、神经元数 $N$ 或总代谢能耗 $E$ 下最小化解码错误率 $P_E$ 与均方失真 MSE。 | 非线性混合选择性靠有效维扩张将 $\Delta_O^2/P_O$ 线性提升至 $2O/K$，使错判率降数个数量级（源于维度而非稀疏度）；随总能耗 $E$ 增长最优阶数在 $E_{O\to O+1}$ 处阶梯跃迁；揭示 $P_E$ 与低能 MSE 张力；猕猴 LIP 区 31/61 神经元呈任务无关混合选择性。 | 完整解析推导 + Python 通道数值模拟（5k–10k trials，Fig. 2–3, S1–S7）+ 猕猴 LIP 区电生理重分析（61 神经元 LASSO + 5000 次置换检验，Fig. 4）。 | 完全组合覆盖导致 $D_O$ 组合爆炸，未建模随机欠完备连接与神经可实现读出电路；连续刺激下感受野宽度对 MSE 效应与离散情形相反。 | 直接引用 G18 与 G21；清晰分离无噪保存与有噪信道可靠性，揭示局部 Fisher/MSE 与全局灾难阈值误差的根本张力，为能耗驱动的离散阶梯相变提供精确原型。 |
| [Untitled](../papers/G-预测冗余与抽象理论/G23-Johnston-Freedman-2023.md) | 多刺激 i.i.d. 采样自 $K$ 维均匀特征空间；双脑区共享 $C$ 个冗余特征并执行平衡一对一分配；特征局部误差为独立无偏高斯；神经网络采用随机高斯 RF 或斜坡混合编码且多刺激线性叠加。 | 贝叶斯最小迹分配 + $C=1$ 闭式错配率与互信息冗余 $R = \frac{C}{2}\log\frac{s^2}{D_X+D_Y}$  • 高斯 RF 局部 Fisher 误差 $\sim 2w^2/\mathrm{SNR}^2$ 与球堆积阈值误差联合模型 + “整合-边缘化”前馈网。 | 在固定神经元与总脉冲能量预算下，同时最小化局部估计 MSE 与灾难性分配错配/阈值误差，并揭示最优绑定回路。 | 跨脑区共享变量的冗余是解决多刺激分配的数学必要条件（否则错配率 $1 - 1/N!$）；增加 $C$ 以线性冗余换取错配率指数下降；高维（$K=8$）下 2–3 模块化优于单区联合编码；前馈网需经显式高维联合绑定层（先升维整合再边缘化）逼近最优界。 | 严格贝叶斯解析推导 + SciPy 线性分配与 MLD 蒙特卡洛仿真（Fig. 3–4）+ Keras/TF 前馈网络训练（含跨格式 RF+斜坡输入，Fig. 5）+ 人类工作记忆交换误差文献定性吻合。 | 限于数量相等的一对一平衡分配；忽略侧抑制、归一化与前序物体分割；局部 MSE 用均值近似与经验因子 $\lambda=2$；未深入剖析端到端 BP 的内部几何。 | 直接继承 G22 并引用 G06；给出高效编码“最小冗余原则”的刚性结构修正（绑定必需冗余），强化“先非线性升维整合、再任务边缘化读出”的核心论点。 |
| [Untitled](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md) | 已知先验 $P(x)$、参数编码 $P(y\mid x,\theta)$、资源约束 $C(\theta) \le c$ 与精确贝叶斯后验读取；线性解析解假设同维方阵与共特征基；LMC 非线性解假设无噪量化与对数逻辑先验。 | 四要素框架 $(P(x), P(y\mid x,\theta), C(\theta), L(\cdot))$；后验协方差 $\Sigma = (W^\top R^{-1} W + Q^{-1})^{-1}$；covtropy $L = \mathrm{Tr}[\Sigma^{p/2}]$；闭式解 $W_p = (\alpha(RQ)^{p/(p+2)} - R)^{1/2} Q^{-1/2}$ 与 Beta-CDF 翘曲。 | 在资源约束下最小化广义后验期望损失 $\mathbb{E}_{P(y\mid\theta)}[L(P(x\mid y,\theta))]$，以 $p \in (0,\infty)$ 连续插值于 infomax、MMSE 与 minimax。 | 经典高效编码（infomax/白化）仅是后验熵损失（$p \to 0$）特例；惩罚大误差的 covtropy/$L_p$ 损失即使在高信噪比下也保留乃至增强相关性；重分析丽蝇 LMC 数据显示 $p=1/2$ 较 infomax 将拟合 RMSE 降低约 $70\%$（$0.051 \to 0.015$）。 | 2D/离散思维实验（Fig. 2）+ 100 神经元 $1/f^2$ 高斯解析与数值解（Fig. 3–4）+ 丽蝇 LMC（Laughlin 1981，Fig. 5）与 H1 神经元（van Steveninck 1997，Fig. 6）实证重分析。 | 自由度高导致规范性不可辨识；假设理想贝叶斯解码而忽略计算复杂度；限于静态编码；微分熵与 covtropy 依赖刺激坐标；解析解未涵盖过完备深度网。 | 直接衔接 Barlow (1961/2001, G06) 并破除“白化普适最优”迷思；其后验精度 $\Sigma^{-1} = \mathcal{I}_{\mathrm{enc}} + Q^{-1}$ 直接桥接讨论 01 的白化 Fisher 谱 $\mathrm{spec}(\Sigma_h \bar{\mathcal{I}})$。 |
| [Untitled](../papers/D-涌现的边界/D16-Zbontar-et-al-2021.md) | 语义保持数据增强分布 $\mathcal{T}$ 生成视图对；批归一化二阶统计量近似总体；信息瓶颈推导假设确定性编码 $H(Z\mid Y)=0$ 且 $Z$ 服从高斯分布，以 Frobenius 损失作软白化代理。 | 对称孪生编码器+投影器输出 $Z^A, Z^B \in \mathbb{R}^{N\times D}$，批互相关矩阵 $\mathcal{C}_{ij} = \frac{\sum_b z^A_{b,i} z^B_{b,j}}{\|z^A_{\cdot,i}\|_2 \|z^B_{\cdot,j}\|_2}$；对应高斯 IB 的 Frobenius 代理。 | 最小化 $\mathcal{L}_{\mathcal{BT}} = \sum_i (1 - \mathcal{C}_{ii})^2 + \lambda \sum_{i\neq j} \mathcal{C}_{ij}^2$，令互相关矩阵逼近单位阵（不变性 + 去相关）。 | 仅靠对称目标即可自然避免自监督坍缩，无需负样本、大 batch、stop-grad 或动量编码器；ImageNet 1% 半监督达 $55.0\%$ Top-1（线性 $73.2\%$）；反直觉地，固定 $2048$ 维主干下将非线性投影头扩至 $16384$ 维仍持续单调提升主干表征。 | ImageNet-1K 预训练（ResNet-50, 1000 epochs）与全套消融（Tables 1–7, Figs. 2–5：线性/半监督/迁移检测、batch size 256、增强移除、projector 16→16384 维度扫描）。 | 强依赖手工增强组合；仅显式约束二阶线性相关；IB 到 Frobenius 损失有多步代理缺口且无动力学证明；$D > 16384$ 遇 $O(D^2)$ 显存开销；未分离 $(D-1)\lambda$ 随维耦合。 | 直接引用 G06；目标源于 Barlow 1961 去相关，却在 Fig. 4 高维投影头持续增益上意外回归 Barlow 2001 过完备显性化，对应平坦化主干拉回度规谱与提升线性 $I_{\mathcal{V}}$。 |
| [Untitled](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) | 线性表征假说；MLP post-GeLU 激活因逐元素非线性构成特权基；二分类探针标签近似内部本体；叠加理想模型假设互斥 one-hot 特征经 ReLU 与强负偏置恢复。 | MLP 激活上的 $k$-sparse 探针（OSP 割平面 SVM、自适应阈值剪枝、MMD/L1-LR）；圆周叠加模型推导出 $\|w_i\|_2 \sim n/(\sqrt{2}\pi)$、$b \sim -n^2/(2\pi^2)$ 与代理指纹 $b\|w\|_2$，区分 $\Theta(p)$ 与 $\Theta(p^2)$ 干扰。 | 在真实大语言模型中系统定位人类可解释特征的稀疏神经元子集，实证检验叠加、单义性及跨规模稀疏度动力学。 | 早期层（前 25% MLP）借大权重范数与强负偏置以多义叠加压缩海量互斥 $n$-gram；中间层涌现因果有效的单义上下文神经元；从 70M 到 6.9B 同步出现**量化涌现**（高阶特征获专属神经元）与**特征分裂**（粗粒度概念裂解降稀疏度）。 | Pythia 70M–6.9B（7 规模）× 10 大类 157 项二值特征系统探测（Table 4 比较 MMD/OSP/L1-LR；Fig. 2–4, 7–8, 13–14, 18 含 $b\|w\|_2$ 指纹、法语神经元因果消融与跨规模分化）。 | 单层探针无法刻画跨层叠加与组合电路；单靠 $k$-sparse 准确率混淆叠加与并/交集组合；仅测单一模型家族二值特征；部分事实神经元单点消融无因果效应（A.16）。 | 直接引用 G06；为 D18/D19 提供真实 LLM“野外”实证锚点，并与同团队后续 D05（J-space）及 D06（可言说 vs 因果使用）形成从单层基到跨层几何的直接演进。 |
| [Untitled](../papers/D-涌现的边界/D18-Liu-Liu-Gore-2025.md) | $n \gg m$ 个独立稀疏原子特征 $x_i = u_i v_i$（$p_i \propto i^{-\alpha}$ 等）；无限在线采样；单隐层绑定权重 ReLU 自编码器；LLM 交叉熵推导假设隐状态对齐行向量、行范数与 $m$ 无关且重叠极小。 | $h = W^\top x,\ y = \mathrm{ReLU}(W h + b)$ 配合解耦权重衰减/增长 $\gamma \in [-1,1]$ 调控叠加度 $\phi_{1/2}$；球面 Beta 分布 + Welch 界 / ETF（$\kappa^2 \approx 1/m$）+ 交叉熵二阶泰勒展开。 | Toy model 最小化均方重构误差 $L = \langle \|y - x\|_2^2\rangle$；真实 LLM 为因果语言建模交叉熵损失。 | 弱叠加服从数据主导的 $\alpha_m = \alpha - 1$；强叠加在平坦/Zipf（$\alpha \approx 1$）分布下由 Welch/随机几何涌现跨分布普适的 $L \propto 1/m$ 缩放；四开源 LLM 家族经验宽度指数 $\alpha_m = 0.91 \pm 0.04$、Chinchilla 换算 $0.88 \pm 0.06$ 定量吻合。 | 大/小尺度 Toy model（$n=10240, 1000$，扫描 $\gamma, \alpha, E$）+ OPT/GPT-2/Qwen2.5/Pythia 四家族在 4 语料上的 LM head 重叠统计与损失拟合 + Chinchilla 换算检验。 | 未解析求解强叠加非线性优化；将 LLM 特征简化为词表 token，忽略多词概念、特征相关、深度解析损失 $f_\ell(\ell)$ 与有限样本泛化；交叉熵展开未严格控高阶项。 | 直接引用 G21 与 Olshausen & Field (1996)；构成第二部分 $1/m$ 几何缩放律核心支柱，将 Barlow 重叠削减正式推进至现代 Neural Scaling Laws。 |
| [Untitled](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md) | 预定义正交线性特征字典；稀疏激活 $\bar E \ll n$、等权重；均匀或幂律 $p_i \propto i^{-\epsilon_p}$ 与 Pólya–Eggenberger 可交换相关激活；大系统极限 $1 \ll \bar E \ll m < n$；均值场 Partial RP + 近紧框架；无限在线采样。 | $h = W x,\ y = [W^\top h + b]_+$；序参量范数参与比 $r = (\sum s_i^2)^2/\sum s_i^4$；Partial RP 变分与 Welch 紧框架高斯串扰模型；$\sigma_E^2$ 展开；leverage score $h_i = s_i^{-2} w_i^\top(\tilde W \tilde W^\top)^+ w_i$ 线性响应。 | 最小化归一化重构 MSE $L = \frac{1}{n}\mathbb{E}\|y - x\|_2^2$，刻画宽度 $m$ 与输入统计特性如何共同决定叠加几何相态与损失标度。 | 发现宽度 $m^* \sim \bar E \log(n/\bar E)$ 处的连续相变：部分相（$m<r<n,\ L \approx \frac{\bar E}{n}(\bar v^2+\sigma_v^2)$）$\to$ 完整相（$r=n,\ L \approx \frac{2\sigma_v^2 \bar E^2}{nm}\log\frac{n}{\bar E}$）；$\sigma_E^2$ 抬高损失与 $m^*$；非均匀频率凭 leverage score 降低总损失却推迟相变，强非均匀时相变瓦解。 | 大规模 PyTorch 实验（$n \in [1000, 65536], m \in [10, 16384]$，10 种子，Figs. 2–7, 9–25）+ 等范数 EN / 随机投影 RP 对照证实 EN 达 Welch 界并揭示负偏态串扰 + leverage score 精确拟合（Figs. 24–25）。 | 强依赖预定义正交字典与恒等 MSE 任务（无法解释自主特征发现）；无限采样忽略泛化；高斯近似忽略有限 $m/n$ 负偏态；弱非均匀微扰仅预测符号，强非均匀（$\epsilon_p \gtrsim 1$）相变消失；未及深度网。 | 直接继承并严格划定 D18 $1/m$ 标度律的相边界（仅在 $m > m^*$ 成立）；其 $\bar v, \sigma_v$ 分解、Welch 下界与 leverage score 为第二、三部分提供精确数学标尺，亦是第四部分“特征发现”批判的关键靶点。 |

---

### 🔗 底部双向导航（Bidirectional Navigation）

- **返回知识库总目录**：[涌现相关论文 113 篇｜解读与中英对照](../papers/README.md)
- **关联深度讨论页**：[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](讨论01-隐式表征如何涌现/README.md)
- **本专题锚点页**：[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](From-Redundancy-to-Emergence.md)
- **关联理论与实证支点**：[G10｜Xu et al. 2020｜A Theory of Usable Information Under Computational Constraints｜计算约束下的可用信息理论](../papers/G-预测冗余与抽象理论/G10-Xu-et-al-2020.md) · [D05｜Gurnee et al. 2026｜Verbalizable Representations Form a Global Workspace in Language Models｜语言模型中可言说的表征如何形成全局工作空间](../papers/D-涌现的边界/D05-Gurnee-et-al-2026.md) · [D06｜Dabir et al. 2026｜Verbalizable Representations Emerge Before Workspace Functions in Language Models｜在语言模型中，可言说的表征先于工作空间功能出现](../papers/D-涌现的边界/D06-Dabir-et-al-2026.md)
- **按原知识库分组快速跳转（D 组与 G 组专题收录 12 篇）**：
  - **G 组（理论框架、信息论与神经计算基础）**：[G06｜Barlow 2001｜Redundancy Reduction Revisited｜再论冗余削减](../papers/G-预测冗余与抽象理论/G06-Barlow-2001.md) · [G18｜Gardner-Medwin & Barlow 2001｜The Limits of Counting Accuracy in Distributed Neural Representations｜分布式神经表征中计数精度的极限](../papers/G-预测冗余与抽象理论/G18-Gardner-Medwin-Barlow-2001.md) · [G19｜Doi & Lewicki 2004｜Sparse Coding of Natural Images Using an Overcomplete Set of Limited Capacity Units｜用有限容量单元的过完备集合对自然图像做稀疏编码](../papers/G-预测冗余与抽象理论/G19-Doi-Lewicki-2004.md) · [G20｜Takiyama & Okada 2012｜Maximization of Learning Speed in the Motor Cortex Due to Neuronal Redundancy｜运动皮层中由神经元冗余带来的学习速度最大化](../papers/G-预测冗余与抽象理论/G20-Takiyama-Okada-2012.md) · [G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张](../papers/G-预测冗余与抽象理论/G21-Babadi-Sompolinsky-2014.md) · [G22｜Johnston, Palmer & Freedman 2020｜Nonlinear Mixed Selectivity Supports Reliable Neural Computation｜非线性混合选择性如何支撑可靠的神经计算](../papers/G-预测冗余与抽象理论/G22-Johnston-Palmer-Freedman-2020.md) · [G23｜Johnston & Freedman 2023｜Redundant Representations Are Required to Disambiguate Simultaneously Presented Complex Stimuli｜同时呈现复杂刺激时的消歧为何需要冗余表征](../papers/G-预测冗余与抽象理论/G23-Johnston-Freedman-2023.md) · [G24｜Park & Pillow 2026｜Bayesian Efficient Coding｜贝叶斯高效编码](../papers/G-预测冗余与抽象理论/G24-Park-Pillow-2026.md)
  - **D 组（表征动力学、自监督、机制可解释性与缩放律）**：[D16｜Zbontar et al. 2021｜Barlow Twins: Self-Supervised Learning via Redundancy Reduction｜Barlow Twins：通过冗余削减进行自监督学习](../papers/D-涌现的边界/D16-Zbontar-et-al-2021.md) · [D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](../papers/D-涌现的边界/D17-Gurnee-et-al-2023.md) · [D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律](../papers/D-涌现的边界/D18-Liu-Liu-Gore-2025.md) · [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](../papers/D-涌现的边界/D19-Guo-Liu-Gore-2026.md)
- **后续延伸增补（宽网络克隆冗余、神经元极化、固定参数神经元扩张与 JEPA 渐进扩容）**：[G28｜Doimo et al. 2022｜Redundant representations help generalization in wide neural networks｜冗余表征如何助力宽神经网络泛化](../papers/G-预测冗余与抽象理论/G28-Doimo-et-al-2022.md) · [D26｜Dravid et al. 2026｜Neuron Populations Exhibit Divergent Selectivity with Scale｜神经元群体随规模呈现分化的选择性](../papers/D-涌现的边界/D26-Dravid-et-al-2026.md) · [D27｜Kong et al. 2026｜Expand Neurons, Not Parameters｜扩张神经元，而非参数](../papers/D-涌现的边界/D27-Kong-et-al-2026.md) · [D28｜Berenz 2026｜Successive Capacity Growth: Task-Complexity-Driven Width and Depth Expansion for Vision Transformer Encoders in JEPA World Models｜渐进式容量增长：JEPA 世界模型中由任务复杂度驱动的视觉 Transformer 编码器宽度与深度扩张](../papers/D-涌现的边界/D28-Berenz-2026.md)
