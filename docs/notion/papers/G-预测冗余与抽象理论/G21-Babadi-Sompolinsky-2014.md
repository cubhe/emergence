# G21｜Babadi & Sompolinsky 2014｜Sparseness and Expansion in Sensory Representations｜感官表征中的稀疏性与维度扩张

> Notion 原页：https://www.notion.so/43951f3253a981b2b2baf2247bcdc8b6

> 🧭 **将低维聚类感官输入经前馈突触扩张至高维稀疏皮层表征时，为何随机稀疏扩张反而会放大类内噪声、使扩张收益提前饱和于过剩类间重叠，而唯有匹配输入聚类结构的结构化稀疏突触才能同时指数级压制类内噪声与类间串扰？**  When low-dimensional clustered sensory inputs are mapped into a sparse, high-dimensional cortical representation, why does random feed-forward expansion amplify intracluster noise and saturate early due to excess intercluster overlap, whereas structured sparse synapses encoding input cluster statistics suppress both exponentially?

- **英文原始标题 · 期刊/年份**：Sparseness and Expansion in Sensory Representations · *Neuron*, 83(5): 1213–1226 (September 3, 2014; Published online August 21, 2014)
- **中文翻译标题**：感官表征中的稀疏性与维度扩张
- **作者**：Baktash Babadi（Harvard University），Haim Sompolinsky（Harvard University & Hebrew University）
- **原始链接**：[ScienceDirect / Neuron Official](https://www.sciencedirect.com/science/article/pii/S0896627314006461) · [PubMed (PMID: 25155954)](https://pubmed.ncbi.nlm.nih.gov/25155954/)
- **DOI / PMID**：`DOI: 10.1016/j.neuron.2014.07.035` · `PMID: 25155954`
- **形式与原文 PDF 状态**：14 页 *Neuron* 原刊全文（含 Experimental Procedures 全部解析方程 Eqs. 1–21 与 Figs. 1–8）已完整核验并逐页精读（本地存档：`SMT-emergence-papers/originals/G21-babadi-sompolinsky-2014-sparseness-expansion.pdf`）。注：文中引用的在线 Supplemental Information（Figs. S1–S8）未附于主刊 PDF 内，对其内容的讨论均严格依据主刊正文中的明确陈述。
- **全文中英双语对照**：本页末尾已附原文完整左英右中双栏对照（Summary、Introduction、Results、Discussion、Experimental Procedures Eqs. 1–21 与 Figs. 1–8，直接排版于 Notion 页内，未额外制作 PDF）。
**专题导航**　[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md)　·　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[G｜预测等价性、冗余显性化与抽象涌现的数学理论](README.md)

> 📎 *pdf: `G21-babadi-sompolinsky-2014-sparseness-expansion-bilingual.pdf`* — 中英双语精读 · Bilingual reading guide (11 pp.) （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper (14 pp.)</summary>

> 📎 *pdf: `G21-babadi-sompolinsky-2014-sparseness-expansion.pdf`* — Sparseness and Expansion in Sensory Representations （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

**1. Research Question / 研究问题**　pp. 1213–1214, Introduction, Fig. 1

Across sensory pathways—from rodent olfactory bulb glomeruli to piriform cortex ($\sim 10^3 \to 10^6$, $f \approx 10\%$), fly antennal lobe to mushroom body Kenyon cells ($50 \to 2500$, $59\% \to 6\%$), LGN to cat V1 ($\sim 25:1$, $f \approx 5\text{–}10\%$), and cerebellar mossy fibers to granule cells ($\sim 10^3 \to 2\times 10^5$, $f \approx 1\%$)—dense, low-dimensional primary representations undergo **massive dimensional expansion (**$N_C \gg N_S$**) accompanied by sparsification (**$f \ll 1$**)**. Classical Marr–Albus and Cover perceptron theories explain expansion via linear separability of generic point patterns, yet Gardner (1988) showed that for random noiseless patterns, input sparseness alone does not raise linear classification capacity. Real sensory inputs, however, are organized into *noisy clusters* (different clusters = distinct stimuli; intracluster variability = sensory/neuronal noise). Babadi and Sompolinsky ask: **when inputs are noisy clusters rather than isolated points, how do expansion ratio (**$N_C/N_S$**), cortical sparseness (**$f$**), and feed-forward synaptic structure (random vs. structured) jointly govern noise robustness, interstimulus overlap, and downstream linear readout performance?**

在众多感官通路中——从啮齿类嗅球肾小球到梨状皮层（约 $10^3 \to 10^6$，$f \approx 10\%$）、果蝇触角叶到蘑菇体 Kenyon 细胞（$50 \to 2500$，激活率 $59\% \to 6\%$）、猫 LGN 到 V1（约 $25:1$，$f \approx 5\text{–}10\%$），到小脑苔藓纤维与颗粒细胞（约 $10^3 \to 2\times 10^5$，$f \approx 1\%$）——稠密低维的初级表征普遍经历**大幅维度扩张（**$N_C \gg N_S$**）与稀疏化（**$f \ll 1$**）**。经典的 Marr–Albus 理论与 Cover 定理用孤立点的线性可分性解释扩张，但 Gardner (1988) 表明对无噪随机模式而言，输入稀疏度本身并不提高线性分类容量。而真实感官输入是以*含噪聚类*形式存在的（不同簇代表不同刺激，簇内变异代表感官或神经噪声）。Babadi 与 Sompolinsky 追问：**面对含噪聚类输入而非孤立点，扩张比（**$N_C/N_S$**）、皮层稀疏度（**$f$**）以及前馈突触结构（随机 vs. 结构化）如何共同决定抗噪鲁棒性、类间重叠与下游线性读出性能？**

**2. Intuition / 核心直觉**　pp. 1215–1220, Figs. 2D, 3A–B, 5C

Two opposite geometric forces collide under random sparse expansion:

1. **Unimodal threshold-tail noise amplification (Fig. 2D, p. 1215–1217)**: Under random weights $J$, the net input $\bar h$ to cortical neurons forms a single Gaussian centered at 0, and high sparseness pushes the firing threshold $T$ far into the upper tail ($f = H(T) \ll 1$). Because the Gaussian tail decays steeply, neurons sitting just above $T$ lie overwhelmingly close to the threshold; a tiny input perturbation $\Delta S$ flips a *large fraction* of the active neurons relative to $f$, inflating normalized cortical cluster size $\Delta C \gg \Delta S$!
2. **Inherited excess intercluster overlap (Fig. 3A–D, pp. 1215–1218)**: Because all $N_C$ cortical neurons filter the same $N_S$-dimensional stimuli through $J$, cortical patterns inherit an $O(1/N_S)$ excess overlap $Q^2/N_S$ that *cannot* be diluted by increasing $N_C$. Sparsification shrinks $Q$, enabling larger effective expansion—yet simultaneously worsens noise amplification $\Delta C$, trapping random expansion in an unavoidable trade-off with a finite optimal $f_{\mathrm{opt}}$.
3. **Bimodal separation via structured synapses (Fig. 5C, pp. 1219–1220)**: When feed-forward weights $J$ encode input cluster centers via an unsupervised Covariance Hebb rule (Eq. 8), the net-input distribution splits into **two separated Gaussians** (centered at $1-f$ for preferred neurons and $-f$ for null neurons) whose widths $\sigma = \sqrt{\alpha_S f(1-f)}$ *shrink* as $f$ decreases! Sparseness now pulls the two modes exponentially far apart, suppressing *both* intracluster noise $\Delta C$ and excess overlap $Q$ simultaneously.
随机稀疏扩张背后隐藏着两股相互掣肘的几何力量：

1. **单峰阈值尾部的噪声放大（Fig. 2D，第 1215–1217 页）**：随机权重 $J$ 使皮层神经元净输入 $\bar h$ 服从零均值单峰高斯分布，高稀疏度将发放阈值 $T$ 推向遥远的上尾（$f = H(T) \ll 1$）。由于高斯尾部陡峭衰减，原本处于激活态的神经元绝大多数紧贴阈值 $T$；微小的输入扰动 $\Delta S$ 就会使大量活跃神经元翻转，导致归一化皮层簇半径 $\Delta C \gg \Delta S$！
2. **继承自低维输入的过剩类间重叠（Fig. 3A–D，第 1215–1218 页）**：全部 $N_C$ 个皮层神经元通过同一投影矩阵 $J$ 滤波相同的 $N_S$ 维刺激，因而不可避免地继承了 $O(1/N_S)$ 量级的过剩类间重叠方差 $Q^2/N_S$，且**无法通过无限增大** $N_C$ **加以稀释**。提高稀疏度虽可压低 $Q$、拓宽有效扩张上限，却同时恶化噪声放大 $\Delta C$，使随机扩张陷入固有权衡，仅在有限最优稀疏度 $f_{\mathrm{opt}}$ 处取极小误差。
3. **结构化突触的双峰分离机制（Fig. 5C，第 1219–1220 页）**：当权重 $J$ 通过无监督协方差 Hebb 规则（Eq. 8）编码输入聚类中心时，净输入分布裂解为**两个分离的高斯峰**（偏好神经元均值 $1-f$，非偏好神经元均值 $-f$），且两峰宽度 $\sigma = \sqrt{\alpha_S f(1-f)}$ 随 $f$ 减小而**收窄**！稀疏度越高，双峰间隔相对宽度越悬殊，从而同时指数级压制类内噪声 $\Delta C$ 与过剩重叠 $Q$。
**3. Mathematical Framework / 数学框架**　pp. 1214–1217, 1224–1225, Experimental Procedures, Eqs. (1)–(21)

The 3-layer binary feed-forward network (Fig. 1, p. 1214) maps $N_S$ stimulus neurons $\to$ $N_C$ cortical neurons ($N_C > N_S$, sparseness $f$) $\to$ a binary linear readout neuron. Input patterns form $P$ clusters around i.i.d. Bernoulli($1/2$) centers $\bar S^m \in \{0,1\}^{N_S}$; noisy cluster members $S^m$ flip each bit independently with probability $\Delta S / 2$, giving normalized stimulus cluster size $\Delta S = \frac{2}{N_S}\langle \sum_{i=1}^{N_S}|S_i^m - \bar S_i^m|\rangle \in [0,1]$. Cortical responses are $C_j^m = \Theta(h_j^m - T)$ with centered net input $h_j^m = \sum_{i=1}^{N_S} J_{ji}(S_i^m - 1/2)$ and threshold $T$ tuned to maintain sparseness $f$. Normalized cortical cluster size (mean squared Euclidean distance relative to random $f$-sparse patterns) is (Eq. 11, p. 1224):

$$
\Delta C = \frac{\left\langle \sum_{j=1}^{N_C} |C_j^m - \bar C_j^m| \right\rangle}{2 N_C f(1-f)} = \frac{\Pr(C_j^m = 0,\, \bar C_j^m = 1)}{f(1-f)}
$$

For random clusters assigned random binary labels $L^m \in \{+1,-1\}$, the supervised Hebbian readout weights are $W_j = \sum_{m=1}^P (\bar C_j^m - f) L^m$ (Eq. 4, p. 1217), yielding misclassification error $\varepsilon = H(\sqrt{\mathrm{SNR}})$ where $H(x) = \int_x^\infty \frac{dt}{\sqrt{2\pi}} e^{-t^2/2}$ and (Eqs. 5, 20–21, pp. 1217, 1225):

$$
\mathrm{SNR} = \frac{(1 - \Delta C)^2}{\alpha_C + \alpha_S Q^2}, \qquad \alpha_C = \frac{P}{N_C}, \qquad \alpha_S = \frac{P}{N_S}
$$

Here $Q$ is the **amplitude of excess overlap** defined via the variance of intercluster overlap fluctuations $r^{m,n} = \frac{1}{N_C}\sum_j (\bar C_j^m - f)(\bar C_j^n - f)$ ($m \neq n$, Eq. 2, p. 1215):

$$
\left\langle (r^{m,n})^2 \right\rangle = f^2(1-f)^2 \left(\frac{1}{N_C} + \frac{Q^2}{N_S}\right)
$$

三层二值前馈网络（Fig. 1，第 1214 页）由 $N_S$ 维刺激层 $\to$ $N_C$ 维稀疏皮层（$N_C > N_S$，稀疏度 $f$）$\to$ 线性二分类读出层构成。输入由 $P$ 个簇构成，簇中心 $\bar S^m \in \{0,1\}^{N_S}$ 为独立均匀伯努利位，簇内样本 $S^m$ 以概率 $\Delta S/2$ 独立翻转各位，对应归一化刺激簇大小 $\Delta S \in [0,1]$。皮层响应为 $C_j^m = \Theta(h_j^m - T)$，净输入 $h_j^m = \sum_i J_{ji}(S_i^m - 1/2)$，阈值 $T$ 调控整体稀疏度为 $f$。归一化皮层簇大小 $\Delta C$（Eq. 11）衡量类内均方欧氏距离与随机稀疏模式间距之比。在监督 Hebbian 读出 $W_j = \sum_{m=1}^P (\bar C_j^m - f) L^m$（Eq. 4）下，分类误差精确满足 $\varepsilon = H(\sqrt{\mathrm{SNR}})$，其中核心信噪比方程 Eq. (5) 将分子中的类内信号保留 $(1-\Delta C)^2$ 与分母中的随机重叠噪声 $\alpha_C = P/N_C$ 及过剩重叠噪声 $\alpha_S Q^2 = (P/N_S)Q^2$ 完美分离。

**4. Methodology / 研究方法**　pp. 1214–1225, Results & Experimental Procedures

All analytical expressions are derived in the thermodynamic limit $N_S, N_C, P \to \infty$ with finite load ratios $\alpha_S = P/N_S$, $\alpha_C = P/N_C$, and $N_C f \gg 1$, invoking the Central Limit Theorem for both cortical inputs $h_j^m$ and readout inputs $g^m = \sum_j W_j (C_j^m - f)$ (p. 1224). Every analytical curve is cross-validated against large-scale numerical simulations (typical network $N_S=1000, N_C=10000, P=1000$, readout error averaged over 400 random label realizations; Figs. 2–7, and biological-scale $N_S=10^3, N_C=5\times 10^5$ in Fig. 8). Beyond the analytically tractable Hebbian readout, the authors verify qualitative universality across perceptron, pseudoinverse, and SVM linear classifiers (SI Figs. S1–S4), noisy-sample training (Fig. S4), intrinsically low-dimensional stimuli $M < N_S$ (Fig. S6), sparse/identification readout tasks $l \ll 1$ (Fig. S7), denoising reconstruction (Fig. S8), and online Hebbian learning on $16\times 16$ whitened natural image patches ($N_S=256 \to N_C=5000$, yielding Gabor-like RFs, Fig. S5, p. 1223).

所有解析结果均在热力学极限 $N_S, N_C, P \to \infty$（保持载荷比 $\alpha_S=P/N_S, \alpha_C=P/N_C$ 有限且 $N_C f \gg 1$）下利用中心极限定理导出（第 1224 页），并在全部主图（Figs. 2–8）中以大规模数值仿真逐点印证（典型规模 $N_S=1000, N_C=10000, P=1000$，400 组随机标签平均；生物尺度图 Fig. 8 取 $N_S=10^3, N_C=5\times 10^5$）。除可解析的 Hebbian 读出外，作者还系统检验了感知机、伪逆与 SVM 线性分类器（SI Figs. S1–S4）、含噪样本训练（Fig. S4）、内在低维流形输入 $M < N_S$（Fig. S6）、稀疏标签/目标识别任务 $l \ll 1$（Fig. S7）、去噪重构任务（Fig. S8）以及 $16\times 16$ 白化自然图像块上的在线 Hebbian 学习（$N_S=256 \to N_C=5000$，涌现 Gabor 感受野，Fig. S5，第 1223 页）。

**5. Key Derivations / 关键推导**　pp. 1215–1220, 1224–1225, Eqs. (1)–(3), (6)–(21)

**Part A: Random Projections (**$J_{ji} \sim \mathcal N(0, 2/\sqrt{N_S})$**, where** $2/\sqrt{N_S}$ **denotes standard deviation so** $\mathrm{Var}(\bar h_j^m) = N_S \cdot \frac{4}{N_S} \cdot \frac{1}{4} = 1$**)**:
The pair $(\bar h_j^m, h_j^m)$ is jointly standard Gaussian with covariance $\langle \bar h_j^m h_j^m \rangle = 1 - \Delta S$, giving exact cortical cluster size (Eq. 12, p. 1224):

$$
\Delta C = \frac{1}{f(1-f)} \int_T^\infty dh \, \frac{e^{-h^2/2}}{\sqrt{2\pi}}\, H\!\left(\frac{(1-\Delta S)h - T}{\sqrt{\Delta S(2-\Delta S)}}\right)
$$

Expanding for $\Delta S \ll 1$ and $f \ll 1$ ($T \approx \sqrt{2|\log f|}$) yields the **singular square-root noise amplification law (Eq. 1, p. 1215)**:

$$
\Delta C \approx \sqrt{\frac{2}{\pi}\,|\log f|\,\Delta S}
$$

Evaluating the four-point average for $j \neq j'$ in Eq. (15) yields the exact **excess overlap amplitude (Eq. 16, p. 1225)** and its small-$f$ limit (Eq. 3, p. 1215):

$$
Q = \frac{\exp(-T^2)}{2\pi f(1-f)} \approx 2 f |\log f| \qquad (f \ll 1)
$$

Balancing $\alpha_C = P/N_C$ against $\alpha_S Q^2 = (P/N_S)Q^2$ in Eq. (5) defines the **expansion saturation size (Eq. 6, p. 1217)**, while balancing $(1-\Delta C)^2$ against denominator noise yields the **finite optimal sparseness (Eq. 7, p. 1217)**:

$$
N_C^{\mathrm{sat}} = \frac{N_S}{Q^2} \propto N_S (f \log f)^{-2}, \qquad f_{\mathrm{opt}} \propto \left(\frac{N_S}{N_C}\right)^{1/2} (\Delta S)^{1/4}
$$

**Part B: Structured Projections (Unsupervised Covariance Hebb, Eq. 8, p. 1219)**:
Associating each center $\bar S^m$ with a random $f$-sparse cortical pattern $R^m$ via

$$
J_{ji} = \frac{1}{N_S} \sum_{m=1}^P \left(\bar S_i^m - \frac{1}{2}\right)\left(R_j^m - f\right)
$$

produces bimodal Gaussian net inputs with means $(R_j^m - f)$ (center) and $(R_j^m - f)(1-\Delta S)$ (noisy member), variance $\sigma^2 = \alpha_S f(1-f)$, and covariance $(1-\Delta S)\sigma^2$. Integrating the two-component Gaussian mixture gives exact $\Delta C$ (Eqs. 13–14, p. 1224) and exact $Q$ at $\Delta S=0$ (Eqs. 18–19, p. 1225: $Q = A\sqrt{\alpha_S A^2 + (\alpha_S A + 2B)^2}$). In the sparse regime $f \ll 1$ (provided $\alpha_S f \ll 1$), **both** $\Delta C$ and $Q$ decay **exponentially** (Eqs. 9–10, p. 1219):

$$
\Delta C \approx \frac{\sqrt{2\alpha_S f}}{\sqrt{\pi}(1-\Delta S)} \exp\!\left(-\frac{(1-\Delta S)^2}{8\alpha_S f}\right), \qquad Q \propto f^{-1}\exp\!\left(-\frac{1}{4\alpha_S f}\right)
$$

Consequently, the saturation width explodes exponentially as $N_C^{\mathrm{sat}} \propto f^2 \exp\!\big(\frac{1}{2\alpha_S f}\big)$, and readout error drops monotonically as $f \to 0$ (while $N_C f \gg 1$).

**第一部分：随机投影（**$J_{ji} \sim \mathcal N(0, 2/\sqrt{N_S})$**，注意第二参数为标准差，使净输入方差严格为 1）**：中心与含噪成员净输入 $(\bar h_j^m, h_j^m)$ 协方差为 $1-\Delta S$，代入二元高斯条件尾概率即得精确积分 Eq. (12)；在 $\Delta S \ll 1, f \ll 1$ 下导出**奇异平方根噪声放大律** $\Delta C \approx \sqrt{\frac{2}{\pi}|\log f|\Delta S}$（Eq. 1）。对跨神经元四点关联 Eq. (15) 求均值给出精确过剩重叠 $Q = e^{-T^2}/[2\pi f(1-f)] \approx 2f|\log f|$（Eqs. 16, 3）。由此由 Eq. (5) 立得扩张饱和阈值 $N_C^{\mathrm{sat}} = N_S/Q^2 \propto N_S(f\log f)^{-2}$（Eq. 6）与随机扩张的有限最优稀疏度 $f_{\mathrm{opt}} \propto (N_S/N_C)^{1/2}(\Delta S)^{1/4}$（Eq. 7）。
**第二部分：结构化投影（无监督协方差 Hebb，Eq. 8）**：将簇中心 $\bar S^m$ 与随机 $f$-稀疏目标态 $R^m$ 配对写入 $J$（无需类别标签 $L^m$！），使净输入呈双峰高斯分布、方差 $\sigma^2 = \alpha_S f(1-f)$。经 Eqs. (13)–(14) 与 Eqs. (18)–(19) 在 $f \ll 1$（且 $\alpha_S f \ll 1$）极限下展开，证明 $\Delta C$ 与 $Q$ **双双按** $1/(\alpha_S f)$ **指数衰减**（Eqs. 9–10），使饱和规模指数级跃升至 $N_C^{\mathrm{sat}} \propto f^2 \exp(1/(2\alpha_S f))$，误差随稀疏度单调下降（只要活跃神经元数 $f N_C \gg 1$）。

**6. Key Findings / 主要发现**　pp. 1215–1224, Figs. 2–8

1. **Random sparse expansion amplifies intracluster noise catastrophically (Eq. 1, Fig. 2)**: Under random weights, $\Delta C > \Delta S$ universally; for small $f$, even tiny stimulus noise $\Delta S > 1/|\log f|$ scatters a cluster across the entire sparse cortical space.
2. **Low-dimensional input imposes a hard saturation ceiling** $N_C^{\mathrm{sat}} = N_S/Q^2$ **(Eqs. 2–3, 6, Figs. 3–4)**: Expanding $N_C$ beyond $N_C^{\mathrm{sat}}$ yields negligible SNR gain because inherited excess overlaps scale as $Q^2/N_S$. This low-dimensional inheritance leaves a direct spectral signature in cortical PCA: the top $N_S$ eigenvalues rise above the Marchenko–Pastur bulk and split off across a spectral gap at large $\alpha_S = P/N_S$ (Fig. 3D).
3. **Random expansion has a non-monotonic optimal sparseness** $f_{\mathrm{opt}}$ **(Eq. 7, Fig. 4C)**, whereas **structured expansion improves monotonically with sparseness** until $f N_C$ becomes small (Fig. 7C)—provided the load remains below the breakdown regime $\alpha_S f \ll 1$ (if $\alpha_S f \gg 1$, structured synapses collapse back to random behavior, Fig. 5B bottom & Fig. 6 bottom).
4. **Quantitative biological contrast: piriform cortex vs. cerebellum (Fig. 8, p. 1223)**: At biological scale ($N_S=10^3, N_C=5\times 10^5$), moderate sparseness ($f=0.1$, piriform cortex) makes structured expansion roughly equal to—or slightly worse than—random expansion and saturates early at $N_C^{\mathrm{sat}} \approx 10^4$, suggesting piriform size serves functions beyond pure feed-forward cluster classification. At high sparseness ($f=0.01$, cerebellar granule layer), structured expansion massively outperforms random even at $P = 10 N_S$, and $N_C^{\mathrm{sat}} \approx 2\times 10^5$ matches actual cerebellar parallel-fiber expansion!
5. **Sharp experimental test (p. 1224)**: Binary 0/1 wiring tests (e.g., Caron et al. 2013 in fly mushroom body) cannot distinguish random from structured efficacies; structured expansion predicts a **bimodal intracellular distribution of net synaptic potentials** with firing threshold sitting between the two modes.
6. **随机稀疏扩张剧烈放大类内噪声（Eq. 1, Fig. 2）**：随机投影下恒有 $\Delta C > \Delta S$，高稀疏度时哪怕微小输入变异 $\Delta S > 1/|\log f|$ 也会把同一簇打散至整个稀疏皮层空间。
7. **低维输入强加扩张饱和上限** $N_C^{\mathrm{sat}} = N_S/Q^2$**（Eqs. 2–3, 6, Figs. 3–4）**：超过 $N_C^{\mathrm{sat}}$ 后继续扩容几乎不提升信噪比。该低维遗传在皮层协方差 PCA 谱上留下清晰指纹：前 $N_S$ 个特征值高于 Marchenko–Pastur 主体，且 $\alpha_S$ 较大时裂出明显谱隙（Fig. 3D）。
8. **随机扩张存在有限最优稀疏度** $f_{\mathrm{opt}}$**（Eq. 7, Fig. 4C），结构化扩张则随稀疏化单调增益（Fig. 7C）**：只要载荷满足 $\alpha_S f \ll 1$ 且活跃细胞数 $f N_C \gg 1$，结构化突触令误差随 $f \to 0$ 单调下降；一旦 $\alpha_S f \gg 1$（聚类过载），双峰合并，结构化模型退化回随机模型（Fig. 5B 下 & Fig. 6 下）。
9. **梨状皮层 vs. 小脑颗粒层的定量生理对照（Fig. 8，第 1223 页）**：在生物尺度（$N_S=10^3, N_C=5\times 10^5$）下，中等稀疏度 $f=0.1$（梨状皮层）时结构化突触并不优于随机突触且在 $N_C^{\mathrm{sat}} \approx 10^4$ 即告饱和；而在极高稀疏度 $f=0.01$（小脑颗粒层）下，结构化扩张在 $P = 10 N_S$ 时仍大幅领先，且理论饱和值 $N_C^{\mathrm{sat}} \approx 2\times 10^5$ 与浦肯野细胞接收的 20 万条平行纤维规模惊人吻合！
10. **可检验的电生理判据（第 1224 页）**：仅测 0/1 连接拓扑（如 Caron et al. 2013 对果蝇蘑菇体的解剖）不足以排除突触权重结构化；结构化扩张预言细胞内净突触电位应呈**双峰分布**且发放阈值位于两峰之间。
**7. Limitations / 局限性**　pp. 1222–1224, Discussion

1. **Single feed-forward binary threshold layer without recurrence or feedback (p. 1224)**: Real cortical layers (e.g., piriform cortex and V1) possess dense recurrent excitation, lateral inhibition, and top-down feedback that can perform attractor denoising (hybrid random feed-forward + recurrent Hebbian dynamics are left for future work).
2. **Discrete clustered inputs & stylized allocation mechanism (pp. 1214, 1224)**: The main theory models discrete i.i.d. clusters rather than continuous smooth physical manifolds (though $M < N_S$ low-dimensional subspaces are checked in Fig. S6 and whitened image patches in Fig. S5). Biologically, Eq. (8) requires an external allocation mechanism assigning each cluster to a random $R^m$ (the authors suggest basal-ganglia noise injection, hippocampal allocation, or random initialization + online Hebb, which achieves intermediate performance in Fig. S5).
3. **Exact analytics restricted to Hebbian readout**: Perceptron, pseudoinverse, and SVM classifiers are verified only numerically (SI Figs. S1–S4), though they share the qualitative saturation and optimal-sparseness phenomena.
4. **Notation note in printed text**: On p. 1215, $J_{ji} = \mathcal N(0, 2/\sqrt{N_S})$ uses the second argument for standard deviation (not variance), ensuring unit net-input variance $\mathrm{Var}(\bar h_j^m) = 1$; similarly on p. 1221, the sparse-label SNR scaling factor is written in prose as "increase by a factor of $4l(1-l)$", which physically corresponds to multiplying SNR by $[4l(1-l)]^{-1} > 1$ for $l \ll 1/2$.
5. **单层二值前馈阈值架构，未含循环与反馈连接（第 1224 页）**：真实梨状皮层与 V1 拥有丰富的皮层内循环兴奋、侧向抑制与自上而下反馈，后者可通过吸引子动力学弥补随机前馈扩张的噪声放大。
6. **离散聚类输入与理想化随机分配机制（第 1214, 1224 页）**：解析主模型聚焦离散独立簇而非连续平滑物理流形（仅在 SI Fig. S6 考察线性低维子空间、Fig. S5 考察白化图像块）。此外 Eq. (8) 依赖将每个输入簇配对至随机稀疏目标 $R^m$ 的分配机制（作者提出基底节噪声注入、海马概念分配或随机初始化+在线 Hebb，后者性能介于随机与理想结构化之间）。
7. **解析理论仅覆盖 Hebbian 读出**：感知机、伪逆与 SVM 仅在 SI Figs. S1–S4 中作数值验证（定性趋势一致）。
8. **原刊记号核对提醒**：第 1215 页 $J_{ji} = \mathcal N(0, 2/\sqrt{N_S})$ 中第二参数为标准差（对应方差 $4/N_S$）以保证净输入方差为 1；第 1221 页关于稀疏标签 $l \ll 1$ 的信噪比增益文字表述为 "factor of $4l(1-l)$"，按物理含义（稀疏读出任务提升性能）实为信噪比乘以 $[4l(1-l)]^{-1}$。
**8. Implications / 理论意义**　pp. 1221–1224, Discussion

Babadi and Sompolinsky deliver the **decisive theoretical boundary condition** on naive "wider + sparser = better" folklore in neuroscience and machine learning. First, they reveal that *normalized* cluster size $\Delta C$—not raw Hamming distance—governs generalization SNR, overturning the superficial argument that sparse codes suppress noise merely because two $f$-sparse patterns differ by at most $2 N_C f$ bits (pp. 1221–1222). Second, they unify Marr–Albus expansion coding with compressed sensing and dictionary learning (pp. 1223): random projections are optimal for *compressing* sparse signals into low dimensions, but *expanding* compressed signals into robust high-dimensional sparse representations fundamentally requires **learned, input-matched structure** (a dictionary). Third, their PCA spectral-gap prediction (Fig. 3D) provides a directly measurable signature for diagnosing when a high-dimensional representation is still bottlenecked by inherited low-dimensional excess overlaps.

Babadi 与 Sompolinsky 为神经科学与机器学习中“越宽越稀疏就越好”的朴素直觉立下了**最硬的理论边界条件**。首先，他们证明真正决定下游泛化信噪比的是*归一化*簇大小 $\Delta C$ 而非原始汉明距离，彻底推翻了“稀疏码最多翻转 $2N_C f$ 位所以天然抗噪”的浅层论点（第 1221–1222 页）。其次，他们打通了 Marr–Albus 扩张编码与压缩感知/稀疏字典学习（第 1223 页）：随机投影擅长将稀疏信号*压缩*到低维，但把低维信号*扩张*成鲁棒的高维稀疏表征，则本质上必须注入匹配输入统计结构的**习得权重（字典）**。最后，Fig. 3D 的 PCA 谱隙预言提供了一个可直接观测的几何诊断指标，用于判断高维表征何时仍受制于继承自低维输入的过剩重叠瓶颈。

**9. Connections to Our Research / 与当前研究的联系**　[Our Analysis & Working Hypotheses / 我们的解读与延伸假说]

- **Direct Citation Bridges in Our KB**: Directly cited by both `G22` (Johnston et al. 2020, Ref. [61]) and `D18` (Liu, Liu & Gore 2025, Ref. [55]). Together with `G18`, `G21` forms the critical counterweight to unbounded scaling optimism.
- **Answering Core Questions 1–5 (When does scaling fail vs. succeed?)**: `G21` directly answers *under what conditions adding neurons merely adds useless parameters*: when $N_C$ exceeds $N_C^{\mathrm{sat}} = N_S/Q^2$, further width expansion hits a hard floor set by inherited excess overlap $\alpha_S Q^2$! Conversely, when weights learn the input structure (Eq. 8), $N_C^{\mathrm{sat}} \propto f^2 \exp(1/(2\alpha_S f))$ expands exponentially, unlocking genuine scaling gains. Note also the crisp duality with `D18`/`D19`: `D18`/`D19` study *compression* ($n \gg m$, superposition interference $\propto 1/m$), whereas `G21` studies *expansion* ($N_C \gg N_S$, inherited excess overlap $\propto Q^2/N_S$ + threshold noise amplification $\Delta C$).
- **Working Hypothesis Linking to Discussion 01 (§13) & Participation Ratio** $d_{\mathrm{eff}}$: Look closely at Eq. (2) and Fig. 3D! For the cortical overlap/covariance matrix $G$ of $P$ patterns, the diagonal is $\sim 1$ while off-diagonal squared entries average $1/N_C + Q^2/N_S$, so the Participation Ratio of the cortical population geometry is directly bounded by:
$$
d_{\mathrm{eff}} = \frac{(\mathrm{tr}\,G)^2}{\mathrm{tr}(G^2)} \approx \frac{N_C}{1 + (N_C/N_S)\,Q^2} = \frac{N_C}{1 + N_C / N_C^{\mathrm{sat}}}
$$

When $N_C \ll N_C^{\mathrm{sat}}$, $d_{\mathrm{eff}} \approx N_C$ grows linearly with neuron count; once $N_C \gg N_C^{\mathrm{sat}}$, $d_{\mathrm{eff}}$ **saturates at** $N_C^{\mathrm{sat}} = N_S/Q^2$! Furthermore, under random expansion, pushing $f \to 0$ raises $d_{\mathrm{eff}}$ by shrinking $Q$, yet *destroys* task SNR by blowing up $\Delta C$—a textbook proof for Discussion 01's Question 6 that **increasing effective dimension** $d_{\mathrm{eff}}$ **does NOT automatically mean higher model capability** unless intraclass stability ($1-\Delta C$) is jointly preserved!

- **知识库中的直接引用枢纽**：本文被 `G22`（Johnston et al. 2020, Ref. [61]）与 `D18`（Liu, Liu & Gore 2025, Ref. [55]）直接引用，并与 `G18` 共同构成对“盲目扩宽/稀疏化”最硬核的理论反例。
- **直接回应核心问题 1–5（何时扩容有效、何时只是无效参数？）**：`G21` 精确给出了增加神经元失效的相界——一旦 $N_C > N_C^{\mathrm{sat}} = N_S/Q^2$，继续增加神经元就只剩无效参数，误差卡死在低维继承的过剩重叠 $\alpha_S Q^2$ 平台上；唯有结构化突触才能以指数级抬高 $N_C^{\mathrm{sat}}$。同时它与 `D18`/`D19` 形成优美对偶：后者研究**压缩叠加**（$n \gg m$，干扰 $\propto 1/m$），本文研究**稀疏扩张**（$N_C \gg N_S$，瓶颈来自 $Q^2/N_S$ 与阈值噪声放大 $\Delta C$）。
- **与讨论 01 第 13 节及有效维度** $d_{\mathrm{eff}}$ **的延伸假说**：由 Eq. (2) 与 Fig. 3D 立即得到皮层模式协方差矩阵的参与比近似式 $d_{\mathrm{eff}} \approx N_C / (1 + N_C/N_C^{\mathrm{sat}})$——当 $N_C$ 越过 $N_C^{\mathrm{sat}}$ 时 $d_{\mathrm{eff}}$ 同步饱和！更致命的反例在于：随机扩张中令 $f \to 0$ 虽能借缩小 $Q$ 无限抬高 $d_{\mathrm{eff}}$，却同时因噪声放大 $\Delta C \to 1$ 彻底毁掉分类信噪比——这为讨论 01「有效维度增加是否必然意味着模型能力增强？」提供了最干净的解析反例（本段映射属我们的延伸分析，非作者原文）。
</details>

## 中文深度解读

### 1. 一句话总结

Babadi & Sompolinsky (2014, *Neuron* 83:1213–1226) 建立了三层聚类感官输入的解析统计物理理论，证明前馈**随机稀疏扩张**存在两大硬伤——高稀疏度下按 $\Delta C \approx \sqrt{\frac{2}{\pi}|\log f|\Delta S}$ 剧烈放大类内噪声、且因继承低维输入而产生过剩类间重叠 $Q^2/N_S$ 使扩容在 $N_C^{\mathrm{sat}} = N_S/Q^2$ 处提前饱和；唯有通过无监督协方差 Hebb 规则习得输入聚类结构的**结构化稀疏突触**，才能同时令类内噪声与过剩重叠按 $1/(\alpha_S f)$ 指数级衰减，将有效扩容上限指数推高并大幅提升下游分类容量。

### 2. 研究背景和核心问题

从嗅觉（啮齿类嗅球→梨状皮层 $10^3 \to 10^6, f \approx 10\%$；果蝇触角叶→蘑菇体 $50 \to 2500, f \approx 6\%$）、视觉（猫 LGN→V1 约 $25:1, f \approx 5\text{–}10\%$）到小脑（苔藓纤维→颗粒细胞 $10^3 \to 2\times 10^5, f \approx 1\%$），生物感官通路普遍采用「稠密低维输入 → 稀疏高维扩张」的变换架构（Introduction，p. 1213）。

经典理论留下了两个未解缺口：

1. Marr–Albus（1969, 1971）与 Cover（1965）解释了维度扩张对孤立点线性可分性的好处，但 Gardner（1988）证明对无噪随机点而言，**输入稀疏度本身并不提高线性分类容量**（提高容量的是输出类别标签的稀疏度）。
2. 真实感官输入并非孤立无噪点，而是围绕原型刺激形成**含噪聚类（clustered stimuli）**——同一气味的不同浓度/杂味、同一物体的光照/视角抖动都落在同一簇内。
因此本文追问：**在输入存在显著类内变异（噪声）的聚类场景下，维度扩张（**$N_C > N_S$**）与稀疏性（**$f \ll 1$**）究竟何时有益、何时有害？随机前馈突触与结构化前馈突触的定量边界在哪里？**

### 3. 为什么这个问题值得研究

1. **检验“扩宽 + 稀疏”范式的硬性反例**：在 Barlow (2001, `G06`) 提出扩容与稀疏编码、以及机器学习界盛行随机特征映射（random feature expansion）的背景下，本文首次用精确解析方程指明：**不匹配输入结构的随机稀疏扩张会在高稀疏度下反噬泛化**。
2. **打通压缩感知、字典学习与神经环路解剖**：将小脑颗粒层（$f \approx 0.01$）与梨状皮层（$f \approx 0.1$）的真实细胞数量级放入同一套参数方程（Fig. 8），定量解释为何相同扩张比下两者对结构化突触的依赖截然不同。
3. **直指 Scaling Laws 的饱和机制**：明确给出了增加神经元数量何时产生收益（$N_C < N_C^{\mathrm{sat}}$）、何时沦为无效参数（$N_C \gg N_C^{\mathrm{sat}}$）的解析相界公式 Eq. (6)。
### 4. 论文的关键直觉

1. **为什么归一化距离** $\Delta C$ **才是真正的噪声度量（pp. 1215, 1221）**：人们常误以为“两个 $f$-稀疏向量最多只差 $2 N_C f$ 个比特，所以越稀疏噪声越小”。但两个不同类别的随机 $f$-稀疏向量平均也只差 $2 N_C f(1-f)$ 个比特！真正决定下游线性分类信噪比的，是**类内距离与类间距离之比** $\Delta C$（直接以 $1-\Delta C$ 进入 Eq. 5 分子）。
2. **单峰高斯尾部的敏感翻转（Fig. 2D）**：随机权重下，所有皮层神经元的净输入 $\bar h$ 构成单个零均值高斯分布。稀疏度越高，发放阈值 $T$ 越深入右尾。尾部概率密度骤降意味着：在仅存的 $f$ 比例活跃神经元中，绝大多数恰好擦着阈值 $T$ 的边！于是轻微输入抖动 $\Delta S$ 就能把极大比例的活跃细胞踢下阈值，造成严重噪声放大。
3. **低维起源无法被高维投影抹平（Fig. 3）**：不管 $N_C$ 扩得多大，所有皮层细胞看到的都是同一组 $N_S$ 维输入。两簇中心在 $N_S$ 维空间中原本就有 $O(1/\sqrt{N_S})$ 的偶然内积起伏，经同一矩阵 $J$ 传递后，会在 $N_C$ 维空间中留下 $Q^2/N_S$ 的**过剩类间重叠**——这是单靠堆高 $N_C$ 永远消除不了的噪声底。
4. **结构化突触把单峰劈成双峰（Fig. 5C）**：若权重 $J$ 用无监督协方差 Hebb 规则记住了输入簇中心，偏好神经元的净输入跃升至 $1-f$，非偏好神经元压低至 $-f$，而来自其他 $P-1$ 个簇的串扰高斯宽度仅为 $\sigma = \sqrt{\alpha_S f(1-f)}$。越稀疏（$f \downarrow$），噪声峰越窄，阈值 $T$ 稳居两峰正中，轻微输入抖动根本翻不动任何细胞！
### 5. 模型结构与基本假设

- **三层二值前馈架构（Fig. 1，p. 1214）**：
  - **刺激层（**$N_S$ **神经元）**：$P$ 个簇中心 $\bar S^m \in \{0,1\}^{N_S}$ 独立均匀取 $\{0,1\}$；簇内典型样本 $S^m$ 以概率 $\Delta S / 2$ 独立翻转各位，故归一化簇半径 $\Delta S = \frac{2}{N_S}\langle \sum_{i=1}^{N_S}|S_i^m - \bar S_i^m|\rangle \in [0,1]$（$\Delta S = 0$ 为无噪点，$\Delta S = 1$ 为完全随机）。
  - **皮层层（**$N_C > N_S$ **神经元，稀疏度** $f$**）**：去中心化净输入 $h_j^m = \sum_{i=1}^{N_S} J_{ji}(S_i^m - 1/2)$，经 Heaviside 阶跃 $C_j^m = \Theta(h_j^m - T)$ 输出二值激活，阈值 $T$ 经前馈/侧向抑制调节使总激活比例保持为 $f$。
  - **线性读出层（单二分类神经元）**：为每簇独立随机赋标签 $L^m \in \{+1,-1\}$，主分析采用无偏监督 Hebbian 权重 $W_j = \sum_{m=1}^P (\bar C_j^m - f) L^m$（Eq. 4），输出 $g^m = \sum_{j=1}^{N_C} W_j (C_j^m - f)$，以 $\mathrm{sign}(g^m)$ 判定类别。
- **两类前馈突触矩阵** $J \in \mathbb R^{N_C \times N_S}$：
  1. **随机扩张**：$J_{ji} \stackrel{\text{i.i.d.}}{\sim} \mathcal N(0, 2/\sqrt{N_S})$（原刊第二参数为标准差，方差为 $4/N_S$）。
  2. **结构化扩张（Eq. 8）**：无监督协方差 Hebb 规则 $J_{ji} = \frac{1}{N_S}\sum_{m=1}^P (\bar S_i^m - 1/2)(R_j^m - f)$，其中 $R^m \in \{0,1\}^{N_C}$ 为预先配对给簇 $m$ 的独立随机 $f$-稀疏皮层态（**不含任何类别标签** $L^m$）。
- **解析极限**：热力学极限 $N_S, N_C, P \to \infty$，载荷比 $\alpha_S = P/N_S$ 与 $\alpha_C = P/N_C$ 保持有限，且每模式活跃细胞数 $N_C f \gg 1$，使净输入与读出输入均服从高斯分布。
### 6. 核心数学公式和推导

#### 6.1 皮层簇大小 $\Delta C$ 的精确推导与噪声放大律（Eqs. 1, 9, 11–14）

由对称性（簇中心与含噪成员激活比例均为 $f$），归一化皮层簇大小化简为（Eq. 11，p. 1224）：

$$
\Delta C = \frac{\sum_{j=1}^{N_C}\big[\Pr(C_j^m=1,\bar C_j^m=0) + \Pr(C_j^m=0,\bar C_j^m=1)\big]}{2 N_C f(1-f)} = \frac{\Pr(h_j^m < T,\, \bar h_j^m > T)}{f(1-f)}
$$

1. **随机投影**：因 $S_i^m - 1/2 \in \{\pm 1/2\}$ 且翻转概率为 $\Delta S/2$，有 $\langle (S_i^m - 1/2)(\bar S_i^m - 1/2) \rangle = \frac{1}{4}(1 - \Delta S)$。配合 $\mathrm{Var}(J_{ji}) = 4/N_S$，净输入对 $(\bar h_j^m, h_j^m)$ 均值为 0、方差为 1、协方差为 $1 - \Delta S$。条件分布 $h_j^m \mid \bar h_j^m = h \sim \mathcal N\big((1-\Delta S)h,\; \Delta S(2-\Delta S)\big)$，于是立即得到**精确积分 Eq. (12)**（p. 1224）：
$$
\Delta C = \frac{1}{f(1-f)} \int_T^\infty dh \, \frac{\exp(-h^2/2)}{\sqrt{2\pi}}\, H\!\left(\frac{(1-\Delta S)h - T}{\sqrt{\Delta S(2-\Delta S)}}\right), \qquad f = H(T)
$$

其中 $H(x) = \int_x^\infty \frac{dt}{\sqrt{2\pi}} e^{-t^2/2}$。在 $\Delta S \ll 1$ 时，$H(\cdot)$ 仅在 $h - T = O(\sqrt{\Delta S})$ 窄带内非零，令 $h = T + u\sqrt{2\Delta S}$ 并利用 $f = H(T) \approx \frac{e^{-T^2/2}}{\sqrt{2\pi}T}$ 与 $T \approx \sqrt{2|\log f|}$：

$$
\Delta C \approx \frac{1}{f}\cdot \frac{e^{-T^2/2}}{\sqrt{2\pi}} \cdot \sqrt{2\Delta S} \int_0^\infty du\, H(u) = T\sqrt{2\Delta S} \cdot \frac{1}{\sqrt{2\pi}} \approx \sqrt{\frac{2}{\pi}\,|\log f|\,\Delta S} \qquad \text{(Eq. 1)}
$$

**物理惊奇**：$\Delta C$ 随 $\Delta S$ 呈**奇异平方根** $\sqrt{\Delta S}$ 增长（$\Delta S \to 0$ 时导数无穷大！），且系数随 $\sqrt{|\log f|}$ 发散，导致极稀疏下微小噪声即引发全面类内崩解。

1. **结构化投影（Eq. 8）**：将 $J_{ji}$ 代入净输入，目标项 $m$ 贡献均值 $\langle \bar h_j^m \rangle = R_j^m - f$ 与 $\langle h_j^m \rangle = (R_j^m - f)(1-\Delta S)$，其余 $P-1$ 项贡献独立零均值高斯串扰，方差 $\sigma^2 = \frac{P-1}{N_S} f(1-f) \approx \alpha_S f(1-f)$，协方差 $(1-\Delta S)\sigma^2$。按 $R_j^m \in \{1, 0\}$（概率 $f$ 与 $1-f$）混合积分即得**精确式 Eq. (13)** 与阈值维持方程 **Eq. (14)**（p. 1224）：
$$
\Delta C = \int_{T_0}^\infty dh\,\frac{f\exp\!\left(-\frac{(h-(1-f))^2}{2\sigma^2}\right) + (1-f)\exp\!\left(-\frac{(h+f)^2}{2\sigma^2}\right)}{\sqrt{2\pi}\,\sigma f(1-f)}\, H\!\left(\frac{(1-\Delta S)h - T}{\sqrt{\Delta S(2-\Delta S)}\,\sigma}\right)
$$

$$
f = (1-f)H\!\left(\frac{T + f(1-\Delta S)}{\sigma}\right) + f H\!\left(\frac{T - (1-f)(1-\Delta S)}{\sigma}\right) \qquad \text{(Eq. 14)}
$$

当 $f \ll 1$ 且 $\alpha_S f \ll 1$ 时，最优阈值落在两峰正中 $T \approx \frac{1}{2}(1-\Delta S)$，翻转概率被高斯尾指数压制，导出**指数抑噪律 Eq. (9)**（p. 1219）：

$$
\Delta C \approx \frac{\sqrt{2\alpha_S f}}{\sqrt{\pi}(1-\Delta S)}\exp\!\left(-\frac{(1-\Delta S)^2}{8\alpha_S f}\right)
$$

#### 6.2 过剩类间重叠 $Q$ 的推导（Eqs. 2–3, 10, 15–19）

两簇中心皮层模式的去均值重叠 $r^{m,n} = \frac{1}{N_C}\sum_{j=1}^{N_C}(\bar C_j^m - f)(\bar C_j^n - f)$（$m \neq n$）均值为 0，展开其二阶矩 $\langle (r^{m,n})^2 \rangle$ 时，同神经元对角项 $j = j'$ 贡献随机重叠 $f^2(1-f)^2/N_C$，而**跨神经元项** $j \neq j'$ 因共享同一刺激对 $(\bar S^m, \bar S^n)$（其内积涨落为 $O(1/\sqrt{N_S})$）贡献 $O(1/N_S)$ 的过剩重叠方差（Eq. 2, Eq. 15）：

$$
\left\langle (r^{m,n})^2 \right\rangle = f^2(1-f)^2 \left(\frac{1}{N_C} + \frac{Q^2}{N_S}\right)
$$

- **随机投影**：经条件于刺激内积 $c_{mn} \sim O(1/\sqrt{N_S})$ 对二元高斯正象限积分一阶展开（即一次 Hermite 系数 $\phi(T)^2$），精确得出（Eq. 16 & Eq. 3）：
$$
Q = \frac{\exp(-T^2)}{2\pi f(1-f)} \approx 2 f |\log f| \qquad (f \ll 1)
$$

- **结构化投影（**$\Delta S = 0$**，Eqs. 17–19，p. 1225）**：虽然目标态 $R^m$ 彼此独立，但经同一矩阵 $J$ 滤波后的实际中心 $\bar C^m$ 仍受其余模式串扰而存在微弱残留相关。精确四点平均给出 $Q = A\sqrt{\alpha_S A^2 + (\alpha_S A + 2B)^2}$（Eq. 18），其中 $A, B$ 由 Eq. (19) 给出；在 $f \ll 1$ 下导出**指数抑重叠律 Eq. (10)**（p. 1219）：
$$
Q \propto f^{-1}\exp\!\left(-\frac{1}{4\alpha_S f}\right)
$$

#### 6.3 线性读出信噪比、饱和规模与最优稀疏度（Eqs. 4–7, 20–21）

对监督 Hebbian 读出 $W_j = \sum_{n=1}^P (\bar C_j^n - f) L^n$，测试输入 $g^m = \sum_{j=1}^{N_C} W_j (C_j^m - f)$：

- **信号均值（Eq. 20）**：仅 $n=m$ 项非零，$\langle g^m \rangle = N_C f(1-f)(1 - \Delta C) L^m$。
- **噪声方差（Eq. 21）**：来自其余 $P-1$ 个簇的随机重叠与过剩重叠叠加，$\sigma_g^2 \approx N_C P f^2(1-f)^2 + N_C^2 P f^2(1-f)^2 Q^2 / N_S$。
两者相除即得全文**核心信噪比主方程 Eq. (5)**（p. 1217）：

$$
\mathrm{SNR} = \frac{\langle g^m \rangle^2}{\sigma_g^2} = \frac{(1 - \Delta C)^2}{\alpha_C + \alpha_S Q^2}, \qquad \varepsilon = H(\sqrt{\mathrm{SNR}})
$$

由此直接推出三大标度律：

1. **扩张饱和规模（Eq. 6）**：令分母两项相等 $\alpha_C = \alpha_S Q^2 \implies N_C^{\mathrm{sat}} = N_S / Q^2$。
  - 随机投影：$N_C^{\mathrm{sat}} \propto N_S (f \log f)^{-2}$。
  - 结构化投影：$N_C^{\mathrm{sat}} \propto f^2 \exp\!\left(\frac{1}{2\alpha_S f}\right)$（随 $1/f$ 指数增长！）。
2. **随机扩张的最优稀疏度（Eq. 7）**：对 $\mathrm{SNR}(f) \approx \frac{(1 - \sqrt{\frac{2}{\pi}|\log f|\Delta S})^2}{\frac{P}{N_C} + \frac{P}{N_S}(2f|\log f|)^2}$ 关于 $f$ 求极值，平衡分子噪声放大与分母过剩重叠，忽略对数修正后得：
$$
f_{\mathrm{opt}} \propto \left(\frac{N_S}{N_C}\right)^{1/2} (\Delta S)^{1/4}
$$

### 7. 每个变量的物理意义或统计意义

| 符号 | 物理 / 统计意义 |
|---|---|
| $N_S, N_C$ | 刺激层（初级感官区）与皮层层（扩张稀疏区）的二值神经元数量（$N_C > N_S$）。 |
| $P, \alpha_S, \alpha_C$ | 输入聚类总数；相对刺激层载荷 $\alpha_S = P/N_S$ 与相对皮层层载荷 $\alpha_C = P/N_C$。 |
| $\bar S^m, S^m; \bar C^m, C^m$ | 第 $m$ 簇的刺激中心与含噪成员；对应的皮层中心表征与含噪皮层表征。 |
| $\Delta S, \Delta C$ | 刺激层与皮层层的归一化簇大小（类内平均平方欧氏距离相对随机模式间距之比，$\in [0,1]$）。 |
| $f, T, T_0$ | 皮层激活稀疏度（活跃神经元比例）；维持稀疏度 $f$ 所需的发放阈值（含噪样本用 $T$，中心用 $T_0$）。 |
| $J_{ji}, R_j^m$ | 刺激层到皮层层的前馈突触权重；结构化投影中配对给第 $m$ 簇的随机 $f$-稀疏皮层态。 |
| $O^{m,n}, r^{m,n}$ | 皮层簇中心归一化内积 $O^{m,n} = f^2 + r^{m,n}$ 及其零均值波动 $r^{m,n}$。 |
| $Q$ | 过剩类间重叠振幅（Eq. 2），度量因共享 $N_S$ 维刺激与投影矩阵 $J$ 而继承的跨簇相关强度。 |
| $W_j, L^m, g^m, \varepsilon$ | 监督 Hebbian 读出权重、随机二分类标签 $\pm 1$、读出神经元净输入与平均分类错误率 $\varepsilon = H(\sqrt{\mathrm{SNR}})$。 |
| $N_C^{\mathrm{sat}}, f_{\mathrm{opt}}$ | 维度扩张收益饱和的特征皮层规模（Eq. 6）；随机扩张下使分类误差最小的有限最优稀疏度（Eq. 7）。 |

### 8. 关键实验、图表及其解释

全篇包含 8 组主图（解析曲线与大规模仿真点高度吻合，Figs. 1–8）以及主文引述的 8 组补充图（SI Figs. S1–S8）：

- **Fig. 1（p. 1214）**：三层前馈稀疏扩张与聚类映射架构示意图。
- **Fig. 2（pp. 1216–1217，随机投影的类内簇放大）**：$N_S=1000, N_C=10000, P=1000$。**2B** 显示对所有 $f$ 均有 $\Delta C > \Delta S$（曲线全在主对角线上方）；**2C** 显示 $\Delta C$ 随 $f$ 减小急剧攀升；**2D** 给出单峰高斯右尾翻转的直观机理图。
- **Fig. 3（p. 1218，随机投影的过剩类间重叠与 PCA 谱隙）**：**3B** 展示投射皮层模式的重叠分布显著宽于无关随机稀疏模式，且随 $N_S$ 增大而收窄；**3C** 展示 $Q(f)$ 随 $f \to 0$ 单调趋零；**3D**（$N_S=100, N_C=1000, f=0.1$）揭示**重大几何特征**：$P > N_S$ 时，皮层协方差矩阵前 $N_S$ 个主成分显著隆起于 Marchenko–Pastur 主体之上，大 $\alpha_S$ 时出现明确**特征值谱隙**，而降低 $f$（压低 $Q$）可弥合谱隙使谱重归随机 MP 形态。
- **Fig. 4（p. 1219，随机投影下的读出性能）**：**4A–4B** 展示随 $N_C$ 增大，SNR 上升、误差 $\varepsilon$ 下降，但均迅速进入平台期（饱和于 $N_C^{\mathrm{sat}}$）；**4C** 证实误差关于 $f$ 呈明显非单调 U 型曲线，极小值即 $f_{\mathrm{opt}}$（Eq. 7），但向右（增大 $f$）抬升较平缓。
- **Fig. 5（p. 1220，结构化投影的类内簇收缩）**：**5A** 与 Fig. 2B 完全反转——结构化突触下 $\Delta C \ll \Delta S$（曲线全在主对角线下方，实现去噪收缩！）；**5B** 显示 $\Delta C$ 随 $f \to 0$ 迅速趋零，但当 $\alpha_S$ 极大（$\alpha_S f \gg 1$，下图）时曲线退化回随机投影；**5C** 绘出双峰高斯净输入分布机理。
- **Fig. 6（p. 1221，结构化投影的过剩重叠抑制）**：低/中 $\alpha_S$ 时实线（结构化）在低 $f$ 处比虚线（随机）低数个数量级；随 $P$（即 $\alpha_S$）增大，结构化曲线逐步贴近随机虚线。
- **Fig. 7（p. 1222，结构化投影的读出性能）**：**7A–7B** 中高稀疏曲线（黑线）在 $N_C$ 整个扫描范围内持续爬升未见饱和，SNR 远超 Fig. 4A；**7C** 中误差关于 $f$ 单调递增（即越稀疏误差越低，无非零极小值）。
- **Fig. 8（p. 1223，生物尺度热力图对照）**：$N_S=10^3, N_C=5\times 10^5$（横轴 $\Delta S$，纵轴 $P$）：
  - 上排（$f=0.1$，类梨状皮层）：随机与结构化热力图几乎难分伯仲，甚至高 $P$ 时结构化略逊，且 $N_C^{\mathrm{sat}} \approx 10^4$。
  - 下排（$f=0.01$，类小脑颗粒层）：结构化扩张出现大片近零误差的深蓝优势区，即便 $P = 10 N_S$ 依然稳健，且 $N_C^{\mathrm{sat}} \approx 2\times 10^5$ 与真实小脑平行纤维数高度吻合。
- **主文报告的 SI 扩展结果（pp. 1220–1223）**：感知机/伪逆/SVM 定性行为与 Hebb 一致（Figs. S1–S4）；在线 Hebbian 学习于 $16\times 16$ 白化自然图像块涌现 Gabor 感受野（Fig. S5）；内在低维刺激 $M < N_S$（Fig. S6）、稀疏目标识别任务 $l \ll 1$（Fig. S7）与去噪重构任务（Fig. S8）均保持相同定性结论。
### 9. 最重要的发现

1. **随机稀疏扩张的内在悖论**：稀疏化虽能削减继承自低维输入的过剩重叠 $Q \approx 2f|\log f|$、拓宽有效扩容上限 $N_C^{\mathrm{sat}} \propto N_S(f\log f)^{-2}$，却必然按 $\sqrt{|\log f|\Delta S}$ 放大类内变异，迫使随机扩张停留在有限最优稀疏度 $f_{\mathrm{opt}} \propto (N_S/N_C)^{1/2}(\Delta S)^{1/4}$。
2. **维度扩张的硬饱和定理**：只要输入存在低维瓶颈 $N_S$，哪怕 $N_C \to \infty$，分类信噪比也受制于 $\alpha_S Q^2$ 无法无限增长；超过 $N_C^{\mathrm{sat}} = N_S/Q^2$ 的神经元在当前分类任务上沦为无效冗余。
3. **无监督结构化权重打破权衡**：无需任何下游任务标签 $L^m$，仅靠编码输入聚类结构的协方差 Hebb 权重即可在皮层净输入端制造双峰分离，同时指数级压低 $\Delta C$（Eq. 9）与 $Q$（Eq. 10），在 $\alpha_S f \ll 1$ 区间释放指数级有效扩张容量。
4. **过载退化相变（**$\alpha_S f \sim 1$**）**：结构化扩张的优势受限于每输入神经元承载的活跃聚类负荷 $\alpha_S f = P f / N_S$；一旦 $\alpha_S f \gg 1$，双峰高斯重新融合成单峰，结构化表征无缝退化为随机投影。
5. **跨脑区稀疏度分工的定量解释**：解释了为何极稀疏的小脑颗粒层（$f \approx 0.01$）高度受益于结构化大扩张（$2\times 10^5$），而中等稀疏度的梨状皮层（$f \approx 0.1$）仅靠随机前馈即接近结构化性能、其百万级规模必另负他责（如联想记忆或递归处理）。
### 10. 理论成立的条件

1. **大系统高斯极限**：$N_S, N_C, P \to \infty$，$\alpha_S, \alpha_C = O(1)$，且活跃细胞数 $f N_C \gg 1$（若 $f N_C = O(1)$，活跃细胞数的离散泊松涨落将破坏结构化扩张在 $f \to 0$ 时的单调增益，p. 1221）。
2. **聚类结构与中等载荷**：结构化扩张的指数优势严格依赖 $\alpha_S f \ll 1$（即 $P f \ll N_S$）以及输入确实呈可分聚类（$\Delta S < 1$）。
3. **全局阈值稳态调节**：假定前馈/侧向抑制能动态维持恒定稀疏度 $f$（特别在结构化投影中，中心与含噪成员需不同阈值 $T_0, T$ 满足 Eq. 14）。
4. **非极度重叠的二分类读出**：主解析公式依赖线性 Hebbian 读出与独立随机标签 $L^m$。
### 11. 局限性、反例和可能的替代解释

1. **深度非线性与端到端反向传播缺失**：本文只分析了一层固定/无监督前馈映射 + 一层线性读出；在多层深度网络中，端到端反向传播既能沿任务方向压缩类内变异（类比结构化权重），又能逐层重塑流形，突破单层前馈瓶颈。
2. **忽略皮层循环吸引子去噪**：作者在 Discussion 末尾（p. 1224）指出，随机前馈扩张若配合皮层内 Hebbian 循环连接，可在高维空间形成局部吸引子把被放大的类内噪声拉回中心——这可能正是梨状皮层在 $f \approx 0.1$ 下拥有百万神经元且近乎随机前馈连接（Caron et al. 2013）的真正原因。
3. **连续物理流形与泛化几何的差异**：离散聚类假设要求任意两类尽量正交（零重叠最优），但在需要跨情境泛化或连续变量插值的任务（如 `G05`/`G08`/`G12` 中的抽象几何）中，跨条件的有序共享重叠反而是有益的，不能一味追求正交化。
4. **随机目标** $R^m$ **的生物可实现性挑战**：Eq. (8) 要求无监督学习前先为每簇分配一个随机稀疏态 $R^m$；纯靠随机初始化权重 + 在线 Hebbian 修改（Fig. S5）虽然生物合理，但因初始映射自带过剩重叠，最终性能仅介于随机与理想结构化之间。
### 12. 与已有论文的联系

- **直接引用与被引用关系**：
  - **被** `D18`**（Liu, Liu & Gore 2025）直接引用（Ref. [55]）**：在讨论稀疏性与高维特征几何时作为经典神经科学扩张编码理论参照。
  - **被** `G22`**（Johnston, Palmer & Freedman 2020）直接引用（Ref. [61]）**：作为混合选择性与稀疏扩张提高线性可分性及噪声-维度权衡的前序理论基石。
  - **直接引用**：Marr (1969), Albus (1971), Cover (1965), Gardner (1988), Tsodyks & Feigelman (1988), Olshausen & Field (1996, 2004), Bell & Sejnowski (1997), Ganguli & Sompolinsky (2012), Barak, Rigotti & Fusi (2013), Caron et al. (2013)。
- **概念对照（非直接引用）**：
  - **与** `G06`**（Barlow 2001）&** `G18`**（Gardner-Medwin & Barlow 2001）**：`G06`/`G18` 强调高维稀疏扩容削减重叠以提升统计效率，本文精确补上了反面约束——**随机**稀疏扩容会放大类内噪声并受限于 $N_C^{\mathrm{sat}} = N_S/Q^2$，必须结合**结构化学习**才能兑现 Barlow 愿景。
  - **与** `G19`**（Doi & Lewicki 2004）**：`G19` 研究通道输出端噪声下的线性过完备编码，`G21` 研究输入端类内变异经过非线性阈值扩张后的噪声放大与去噪，二者互补覆盖了感觉通路的输入/内部两类噪声源。
  - **与** `D16`**（Barlow Twins）**：`D16` Fig. 4 在固定 2048 维主干下扩大非线性投影头至 16384 维仍能持续获益，恰是因为其投影头通过梯度反向传播学出了匹配数据增强簇结构的**结构化非线性扩张**，而非随机投影！
### 13. 与当前研究方向的关系

*(注：本节明确区分作者原始结论、我们的解读以及基于本文提出的延伸研究假说。)*

1. **直接约束核心问题 1–3（何时增加神经元有效、何时沦为无效参数？）**：【作者原始结论】维度扩张能否改善学习，取决于皮层规模 $N_C$ 是否小于饱和阈值 $N_C^{\mathrm{sat}} = N_S/Q^2$ 以及类内信号 $(1-\Delta C)^2$ 是否被噪声放大摧毁。随机扩张下 $N_C \gg N_C^{\mathrm{sat}}$ 仅增加无效参数；结构化学习把 $N_C^{\mathrm{sat}}$ 指数推高，使 Scale Up 持续释放泛化收益。
2. **与核心问题 4–5（压缩叠加 vs. 稀疏扩张的对偶性）**：【我们的理论综合】将 `G21` 与 `D18`/`D19` 并置，可见表征维度的两条相反路径共享同一枚几何硬币：
  - 压缩叠加（$m < n$，`D18`/`D19`）：瓶颈是特征间随机内积平方 $1/m$；
  - 稀疏扩张（$N_C > N_S$，`G21`）：瓶颈是低维继承过剩重叠 $Q^2/N_S$ 与阈值尾部噪声放大 $\Delta C$。
两者的共同结论是：**纯粹依赖几何随机性存在硬天花板，真正的高效表征必然结合稀疏性与习得的结构化权重几何**。
3. **对讨论 01 第 13 节无字典透镜与** $d_{\mathrm{eff}}$ **假说的关键反例验证（核心问题 6–7）**：【我们的延伸分析】由本文 Eq. (2) 与 Fig. 3D 可推知，皮层表征协方差矩阵的 Participation Ratio 为 $d_{\mathrm{eff}} \approx N_C / (1 + N_C/N_C^{\mathrm{sat}})$。这带来两个直接冲击我们工作假说 $L(N) - L_\infty \propto d_{\mathrm{eff}}(N)^{-\alpha}$ 的洞见：
  - 其一，当 $N_C > N_C^{\mathrm{sat}}$ 时，$d_{\mathrm{eff}}$ 与分类误差**同步饱和**，说明 $d_{\mathrm{eff}}$ 确实比裸神经元数 $N_C$ 更忠实地追踪有效扩容；
  - 其二（**决定性反例**），在随机扩张中不断压低 $f \to 0$ 可借压低 $Q$ 让 $d_{\mathrm{eff}}$ 单调暴涨，却同时因 $\Delta C \to 1$ 令分类能力彻底崩溃！这严格证明：**高有效维度** $d_{\mathrm{eff}}$ **只是必要非充分条件**，必须同时联合测量类内不变性（沿输入噪声方向的局部雅可比范数，即收缩类内变异）与跨类分离度（沿语义变化方向的雅可比有效维度）。
4. **与** `G10`**（**$\mathcal V$**-information）和核心问题 8**：【我们的延伸解读】对于线性读出族 $\mathcal V_{\mathrm{linear}}$，结构化稀疏扩张把原本纠缠在低维簇中的信息转化为高维双峰线性可分信号，直接大幅抬高了 $\mathcal V_{\mathrm{linear}}$-information；而当聚类负荷跨越 $\alpha_S f \sim 1$ 时发生的从双峰收缩态向单峰随机态的坍缩，也展示了一种无需改变参数量、仅由数据/任务负荷驱动的表征相变。
### 14. 推荐阅读顺序及重点章节

1. **第一轮（核心机制与三大图，20 分钟）**：Summary（p. 1213）→ Fig. 1 与 Model（pp. 1214–1215）→ 随机投影两节（Eqs. 1–7, Figs. 2D, 3C–D, 4C，pp. 1215–1218）→ 结构化投影（Eqs. 8–10, Figs. 5C, 7C，pp. 1218–1220）。
2. **第二轮（完整统计物理推导，30 分钟）**：Experimental Procedures 的 Analytical Calculations（pp. 1224–1225，逐行核对 Eqs. 11–21，重点看二元高斯条件积分 Eq. 12、双峰混合物 Eq. 13、跨神经元四点重叠 Eq. 15/16 以及 Hebbian SNR Eqs. 20–21）。
3. **第三轮（生理系统对照与前沿讨论，15 分钟）**：Discussion 与 Application to Biological Systems（pp. 1221–1224，重点读 Fig. 8 梨状皮层 vs. 小脑定量比较与细胞内双峰电位实验预言）。
### 15. 中英文术语表

| English Term | 中文术语 | 文中精确定义与说明 |
|---|---|---|
| Expansion coding | 扩张编码 | 将低维输入（$N_S$）映射至更高维下游群体（$N_C \gg N_S$）的感官表征变换（Introduction）。 |
| Clustered stimuli | 聚类刺激 | 围绕原型中心 $\bar S^m$ 伴随类内噪声/变异形成簇的感官输入集合（Fig. 1）。 |
| Normalized cluster size ($\Delta S, \Delta C$) | 归一化簇大小 | 类内样本到簇中心的平均平方欧氏距离相对两随机模式间距之比（Eq. 11）。 |
| Noise amplification | 噪声放大 | 随机稀疏前馈阈值变换使 $\Delta C \approx \sqrt{\frac{2}{\pi} |
| Excess intercluster overlap ($Q$) | 过剩类间重叠 | 因共享低维输入与前馈矩阵 $J$ 而在皮层模式间产生的 $O(1/N_S)$ 额外相关振幅（Eqs. 2–3, 15–19）。 |
| Marchenko–Pastur (MP) distribution | Marchenko–Pastur 分布 | 完全独立随机矩阵协方差特征值的理论分布；过剩重叠使其前 $N_S$ 特征值凸起并裂出谱隙（Fig. 3D）。 |
| Saturation size ($N_C^{\mathrm{sat}}$) | 扩张饱和规模 | $N_C^{\mathrm{sat}} = N_S/Q^2$，超过此规模后继续增大 $N_C$ 对读出 SNR 收益甚微（Eq. 6）。 |
| Optimal sparseness ($f_{\mathrm{opt}}$) | 最优稀疏度 | 随机扩张中平衡噪声放大与过剩重叠使分类误差最小的有限激活比例（Eq. 7, Fig. 4C）。 |
| Covariance Hebb rule | 协方差 Hebb 规则 | 将去均值输入中心与去均值目标稀疏态外积累加的无监督结构化权重规则（Eq. 8）。 |
| Bimodal synaptic potential distribution | 双峰突触电位分布 | 结构化扩张中偏好与非偏好神经元的净输入裂为两分离高斯峰的可检验电生理特征（Fig. 5C, p. 1224）。 |
| Intrinsic dimensionality ($M$) | 内在维度 | 刺激实际近似分布的低维流形维数，往往远小于环境像素/神经元数 $N_S$（p. 1220, Fig. S6）。 |
| Supervised Hebbian readout | 监督 Hebbian 读出 | $W_j = \sum_m (\bar C_j^m - f) L^m$，用于解析推导线性分类信噪比的基础读出器（Eq. 4）。 |

---

## 全文中英对照 · Full-Text Bilingual Edition

**Sparseness and Expansion in Sensory Representations**

Baktash Babadi¹ and Haim Sompolinsky¹,²,*

¹Swartz Program in Theoretical Neuroscience, Center for Brain Science, Harvard University, Cambridge, MA 02138, USA
²Edmond and Lily Safra Center for Brain Sciences, Hebrew University, Jerusalem 91904, Israel
*Correspondence: [haim@fiz.huji.ac.il](mailto:haim@fiz.huji.ac.il)
[http://dx.doi.org/10.1016/j.neuron.2014.07.035](http://dx.doi.org/10.1016/j.neuron.2014.07.035)

**感觉表征中的稀疏性与扩张**

Baktash Babadi¹ 与 Haim Sompolinsky¹,²,*

¹美国哈佛大学脑科学中心斯沃茨理论神经科学项目（马萨诸塞州剑桥市，邮编 02138）
²以色列希伯来大学埃德蒙与莉莉·萨夫拉脑科学中心（耶路撒冷，邮编 91904）
*[通讯作者：haim@fiz.huji.ac.il](mailto:%E9%80%9A%E8%AE%AF%E4%BD%9C%E8%80%85%EF%BC%9Ahaim@fiz.huji.ac.il)
[http://dx.doi.org/10.1016/j.neuron.2014.07.035](http://dx.doi.org/10.1016/j.neuron.2014.07.035)

### SUMMARY ｜ 摘要

In several sensory pathways, input stimuli project to sparsely active downstream populations that have more neurons than incoming axons. Here, we address the computational benefits of expansion and sparseness for clustered inputs, where different clusters represent behaviorally distinct stimuli and intracluster variability represents sensory or neuronal noise. Through analytical calculations and numerical simulations, we show that expansion implemented by feed-forward random synaptic weights amplifies variability in the incoming stimuli, and this noise enhancement increases with sparseness of the expanded representation. In addition, the low dimensionality of the input layer generates overlaps between the induced representations of different stimuli, limiting the benefit of expansion. Highly sparse expansive representations obtained through synapses that encode the clustered structure of the input reduce both intrastimulus variability and the excess overlaps between stimuli, enhancing the ability of downstream neurons to perform classification and recognition tasks. Implications for olfactory, cerebellar, and visual processing are discussed.

在多条感觉通路中，输入刺激会投射到稀疏活跃的下游神经元群体，而后者的神经元数量远多于传入轴突的数量。本文探讨了扩张与稀疏性对于成簇输入的计算优势，其中不同的簇代表在行为上彼此不同的刺激，而簇内变异性代表感觉噪声或神经元噪声。通过解析计算与数值模拟，我们表明由前馈随机突触权重实现的扩张会放大传入刺激中的变异性，且这种噪声增强效应会随着扩张表征的稀疏度提高而加剧。此外，输入层的低维特性会在不同刺激所诱发的表征之间产生重叠，从而限制了扩张带来的益处。通过编码输入成簇结构的突触所获得的高度稀疏的扩张表征，能够同时降低刺激内变异性以及刺激之间的过剩重叠，从而增强下游神经元执行分类和识别任务的能力。最后，我们讨论了这些结果对嗅觉、小脑和视觉信息处理的启示。

### INTRODUCTION ｜ 引言

Sensory processing in the brain is implemented through a sequence of representations. Often, transformations from a primary representation to a secondary representation are characterized as expansive, indicating that the number of neurons in the secondary representation is much larger than that in the primary one. This expansion in the dimensionality is often accompanied by a change in the firing activity levels from a dense pattern in the primary area to a sparse representation downstream, in which only a few neurons respond to any given stimulus, and each stimulus activates only a small fraction of the population.

大脑中的感觉处理是通过一系列表征来实现的。通常，从初级表征向次级表征的变换具有扩张性（expansive），即次级表征中的神经元数量远多于初级表征中的神经元数量。这种维度的扩张往往伴随着发放活动水平的变化：从初级脑区的稠密模式转变为下游的稀疏表征，在稀疏表征中，对于任何给定的刺激只有少数神经元做出响应，且每个刺激仅激活群体中的一小部分神经元。

The rodent olfactory bulb projects to the piriform cortex (Mombaerts et al., 1996), which hosts millions of pyramidal neurons, roughly three orders of magnitude more than the number of glomeruli in the bulb. While the response of the neurons in the olfactory bulb to odorant stimuli is quite dense (Vincis et al., 2012), only about 10% of the neurons in the piriform cortex show an evoked response to each odorant (Stettler and Axel, 2009; Poo and Isaacson, 2009). In the fly olfactory system, the antenna lobe consisting of 50 glomeruli projects to the mushroom body containing about 2,500 Kenyon cells. In response to an odorant stimulus, 59% of the projection neurons and only 6% of the Kenyon cells fire (Turner et al., 2008). In cat visual cortex, there is an approximate 25:1 expansion ratio between the number of axons leaving V1 and the axons that enter this area from lateral geniculate nucleus (LGN), but only 5%–10% of V1 neurons respond to any natural scene stimulus (Olshausen and Field, 2004). Similar ratios have been observed in the somatosensory system (Brecht and Sakmann, 2002), the auditory system (DeWeese et al., 2003), and the electrosensory system of electric fish (Chacron et al., 2011).

啮齿类动物的嗅球投射到梨状皮层（Mombaerts et al., 1996），后者包含数百万个锥体神经元，比嗅球中的嗅小球数量大约高出三个数量级。尽管嗅球神经元对气味刺激的响应相当稠密（Vincis et al., 2012），但梨状皮层中只有约 10% 的神经元对每种气味表现出诱发响应（Stettler and Axel, 2009; Poo and Isaacson, 2009）。在果蝇的嗅觉系统中，由 50 个嗅小球组成的触角叶投射到包含约 2,500 个凯尼恩细胞（Kenyon cells）的蘑菇体。面对气味刺激时，59% 的投射神经元会发放冲动，而凯尼恩细胞中只有 6% 发放（Turner et al., 2008）。在猫的视觉皮层中，离开 V1 区的轴突数量与从外侧膝状体（LGN）进入该区域的轴突数量之比约为 25:1，但对于任何自然场景刺激，仅有 5%–10% 的 V1 神经元做出响应（Olshausen and Field, 2004）。在体感系统（Brecht and Sakmann, 2002）、听觉系统（DeWeese et al., 2003）以及电鱼的电感觉系统（Chacron et al., 2011）中也观察到了类似的比例。

The ubiquity of this phenomenon suggests that sparse and expansive transformations entail a fundamental computational advantage for sensory processing. Indeed, one of the early brain theories in modern time, the Marr-Albus theory of the cerebellum (Marr, 1969, Albus, 1971), explained expansion in this system by the well-known relation between the maximum number of classifications of generic inputs implementable by a simplified neuron model, the perceptron, and the number of its input afferents (Cover, 1965). These early theories also propose that sparseness of the activity patterns of the cerebellar granule cell layer improves their separability. Models of associative memory in recurrent networks also show that sparseness increases memory capacity (Cortes and Vapnik, 1995; Tsodyks and Feigelman, 1988). However, a careful analysis reveals that, for large random patterns, capacity is improved by sparseness of their class membership but is unaffected by sparseness of the inputs to the classifier (Gardner, 1988; Gütig and Sompolinsky, 2006). Efficient coding theories of sensory processing have explained the emergence of sparse V1 (Gabor-like) representations as reflecting the sparse, statistically independent components of naturalistic images (Olshausen and Field, 1996, Bell and Sejnowski, 1997), and recent compressed sensing research has devised efficient sparse coding algorithms for recovering sparse signals that underwent linear compression (Ganguli and Sompolinsky, 2012, Rozell et al., 2008).

这一现象的普遍性表明，稀疏且扩张的变换为感觉处理带来了根本性的计算优势。事实上，现代早期的脑理论之一——Marr-Albus 小脑理论（Marr, 1969, Albus, 1971）——正是利用简化神经元模型（即感知机）所能实现的一般输入最大分类数与其传入输入数量之间的著名关系（Cover, 1965），解释了小脑系统中的扩张现象。这些早期理论还提出，小脑颗粒细胞层活动模式的稀疏性提高了它们的可分性。循环网络中的联想记忆模型同样表明，稀疏性可以增加记忆容量（Cortes and Vapnik, 1995; Tsodyks and Feigelman, 1988）。然而，仔细的分析揭示，对于大规模随机模式而言，容量的提升源于其类别归属的稀疏性，而不受分类器输入稀疏性的影响（Gardner, 1988; Gütig and Sompolinsky, 2006）。感觉处理的高效编码理论将稀疏 V1（类 Gabor）表征的涌现解释为反映了自然图像的稀疏、统计独立成分（Olshausen and Field, 1996, Bell and Sejnowski, 1997），而近期的压缩感知研究则设计了高效的稀疏编码算法，用于恢复经历过线性压缩的稀疏信号（Ganguli and Sompolinsky, 2012, Rozell et al., 2008）。

The purpose of this article is to address the computational benefits of expansion and sparseness in generic ensembles of clustered stimuli. We focus on relatively simple and biologically plausible architectures and dynamics. We examine the conditions under which the system can retain adequate functionality in the presence of substantial variability in the input responses to the same underlying stimulus. This variability may reflect natural variability in the sensory environment and/or noise present in upstream neuronal processing. The required robustness to variability yields surprising results regarding the role of both expansion and sparseness and yields insight into the character of neuronal computation across multiple sensory stages.

本文旨在探讨扩张与稀疏性在一般成簇刺激集合中的计算优势。我们聚焦于相对简单且具有生物学合理性的网络架构与动力学机制，考察当针对同一潜在刺激的输入响应存在显著变异性时，系统在何种条件下仍能保持充分的功能。这种变异性可能反映了感觉环境中的自然变化和/或上游神经处理过程中存在的噪声。对变异性鲁棒性的要求，使我们在扩张和稀疏性两者的作用上得到了出人意料的结果，并为理解跨越多个感觉阶段的神经计算特征提供了深入洞见。

### RESULTS ｜ 结果

#### Model of Sensory Layers ｜ 感觉层模型

Our model of early sensory processing is composed of three layers of neurons arranged in a feed-forward structure (Figure 1, right). The first layer (with $N_S$ neurons) is the “stimulus layer,” which stands for an early dense and relatively low dimensional neural representation of the sensory stimuli, such as the glomeruli layer in the olfactory bulb and the antenna lobe, the mossy fibers in the cerebellum, or the relay cells in LGN. The second layer (with $N_C$ neurons, $N_C > N_S$) is where the sparse and expansive representation takes place. We call it the “cortical layer,” as it often represents sensory cortices or cortical-like structures, such as piriform cortex, V1 area, or the mushroom body. The third layer is the “readout layer,” which represents a downstream neural population that receives input from the cortical layer and performs a specific computation, such as recognition of a specific stimulus or classification of stimuli. For concreteness, we will assume a single readout neuron that performs a binary classification of the stimuli. For simplicity, all neurons in the network are binary units, i.e., the activity level of each neuron is either $0$ (silent) or $1$ (firing).

我们的早期感觉处理模型由按前馈结构排列的三层神经元组成（图 1，右）。第一层（包含 $N_S$ 个神经元）为“刺激层”，代表感觉刺激的早期稠密且相对低维的神经表征，例如嗅球与触角叶中的嗅小球层、小脑中的苔藓纤维或 LGN 中的中继细胞。第二层（包含 $N_C$ 个神经元，且 $N_C > N_S$）是发生稀疏扩张表征的层级。我们称之为“皮层层”，因为它通常对应感觉皮层或类皮层结构，如梨状皮层、V1 区或蘑菇体。第三层是“读出层”，代表接收来自皮层层输入并执行特定计算（例如识别特定刺激或对刺激进行分类）的下游神经元群体。为具体起见，我们假设存在单个读出神经元，用于对刺激执行二元分类。为简化分析，网络中的所有神经元均为二值单元，即每个神经元的活动水平要么为 $0$（静息），要么为 $1$（发放）。

We further assume that the input patterns are organized as clusters so that the center of each cluster represents a prototypical representation of an underlying stimulus such as a specific odor (Figure 1, left). Other members of the cluster are noisy variants of the central pattern, representing natural variations in the stimulus representation due to changes in stimulus physical features, input noise, or neural noise in afferent stages. For example, in the olfactory system, cluster centers might represent the response of the olfactory bulb to a pure ethologically relevant odorant with a given concentration, while the other members of the cluster are responses to fluctuations in the odor’s concentration, contamination by other chemicals, or noise induced by the olfactory receptors. There are $P$ different clusters, and the activity of the $i$ th neuron in the stimulus layer ($i = 1, \dots, N_S$) corresponding to the center of the $m$ th cluster ($m = 1, \dots, P$) is denoted by $\bar{S}_i^m$, which are chosen as independent and identically distributed binary patterns, with $1/2$ probability for $\bar{S}_i^m = 1$. Other patterns in the cluster, denoted as $S^m$, are generated by flipping at random the state of the neurons in $\bar{S}^m$ with a probability that we denote as $\Delta S/2$. Thus, $\Delta S$ quantifies the size (or radius) of the clusters. This quantity also equals the average distance of patterns from their corresponding cluster center: $\Delta S = 2\langle \sum_{i=1}^{N_S} |S_i^m - \bar{S}_i^m| \rangle / N_S$, where the angular brackets denote average over all patterns $S^m$ belonging to the cluster $m$. This distance is normalized so that random patterns have distance $1$ from any cluster center. Thus, $\Delta S = 0$ corresponds to clusters that contain only the central patterns, and $\Delta S = 1$ corresponds to clusters so large that they encompass most of the patterns in the stimulus layer.

我们进一步假设输入模式组织成若干簇，使得每个簇的中心代表某一潜在刺激（例如特定气味）的原型表征（图 1，左）。簇中的其他成员则是中心模式的含噪变体，代表由刺激物理特征变化、输入噪声或传入阶段的神经噪声所引起的刺激表征自然变异。例如，在嗅觉系统中，簇中心可以表示嗅球对给定浓度的纯净且具有生态学意义气味剂的响应，而簇内的其他成员则是对气味浓度波动、其他化学物质污染或嗅觉受体引入噪声的响应。假设共有 $P$ 个不同的簇，刺激层中第 $i$ 个神经元（$i = 1, \dots, N_S$）在第 $m$ 个簇中心（$m = 1, \dots, P$）对应的活动记为 $\bar{S}_i^m$，它们被选为独立同分布的二值模式，且 $\bar{S}_i^m = 1$ 的概率为 $1/2$。簇内的其他模式记为 $S^m$，通过对 $\bar{S}^m$ 中神经元的状态以记作 $\Delta S/2$ 的概率随机翻转而生成。因此，$\Delta S$ 量化了簇的大小（或半径）。该量也等于模式到其对应簇中心的平均距离：$\Delta S = 2\langle \sum_{i=1}^{N_S} |S_i^m - \bar{S}_i^m| \rangle / N_S$，其中尖括号表示对属于簇 $m$ 的所有模式 $S^m$ 取平均。此距离经过归一化处理，使得随机模式到任意簇中心的距离为 $1$。因此，$\Delta S = 0$ 对应于仅包含中心模式的簇，而 $\Delta S = 1$ 对应于大到足以涵盖刺激层中绝大多数模式的簇。

Each neuron in the cortical layer receives a weighted sum of the inputs from the stimulus layer, with a synaptic weight matrix $J$, and compares it against a threshold $T$ (see Experimental Procedures). The cortical representation of the center of the $m$ th input cluster is denoted as $\bar{C}_j^m$, $j = 1, \dots, N_C$. The level of sparseness of the cortical layer, i.e., the fraction $f$ of cortical neurons that fire in response to each stimulus, is set by tuning the threshold $T$ (see Experimental Procedures). A number of possible mechanisms, such as feed-forward inhibition (Koulakov and Rinberg, 2011), lateral inhibition (Sachdev et al., 2012), or intrinsic properties of neurons (Demmer and Kloppenburg, 2009) might perform this function.

皮层层中的每个神经元接收来自刺激层输入的加权和（突触权重矩阵为 $J$），并将其与阈值 $T$ 进行比较（见实验步骤）。第 $m$ 个输入簇中心的皮层表征记为 $\bar{C}_j^m$，$j = 1, \dots, N_C$。皮层层的稀疏度——即响应每个刺激而发放冲动的皮层神经元比例 $f$——通过调节阈值 $T$ 来设定（见实验步骤）。多种可能的机制均可实现这一功能，例如前馈抑制（Koulakov and Rinberg, 2011）、侧抑制（Sachdev et al., 2012）或神经元的固有电生理特性（Demmer and Kloppenburg, 2009）。

A key question is what should be the “design principle” for the synaptic matrix $J$. The simplest scenario is to assume that each synaptic weight $J_{ji}$ is an independent and identically distributed (i.i.d.) random variable. We implement this scenario by choosing $J_{ji} = \mathcal{N}(0, 2/\sqrt{N_S})$. Later on, we also consider alternative schemes with more structured synapses.

一个关键问题是，突触矩阵 $J$ 的“设计原则”应当是什么。最简单的情形是假设每个突触权重 $J_{ji}$ 都是独立同分布（i.i.d.）的随机变量。我们通过选取 $J_{ji} = \mathcal{N}(0, 2/\sqrt{N_S})$ 来实现这一情形。下文我们还将考虑具有更强结构化突触的替代方案。

**Figure 1. Schematic Description of Sparse and Expansive Representation**
Neural activity patterns in the stimulus layer (top) are organized as $P$ clusters of size $\Delta S$, around central patterns $\bar{S}^m$, $m = 1, \dots, P$. Through feed-forward synaptic projections $J$, patterns in the stimulus layer are mapped onto patterns in the cortical layer (middle) that, in turn, become organized into clusters of size $\Delta C$, around central patterns $\bar{C}^m$. The size of the stimulus layer is $N_S$, and the size of cortical layer is $N_C$. While the representations in the stimulus layer are dense and low dimensional, cortical representations are expansive ($N_C > N_S$) and sparse, i.e., a small fraction $f$ of cortical neurons are active in each pattern. Each cluster of stimulus patterns belongs to a class, e.g., appetitive (dark) or aversive (light) in the olfactory context. A downstream readout neuron (bottom) learns the binary classification of the clusters through the synaptic weights $W$.

**图 1. 稀疏扩张表征的示意图**
刺激层（顶部）中的神经活动模式围绕中心模式 $\bar{S}^m$（$m = 1, \dots, P$）组织为 $P$ 个大小为 $\Delta S$ 的簇。通过前馈突触投射 $J$，刺激层中的模式被映射到皮层层（中部）中的模式，进而围绕中心模式 $\bar{C}^m$ 组织为大小为 $\Delta C$ 的簇。刺激层的规模为 $N_S$，皮层层的规模为 $N_C$。尽管刺激层中的表征是稠密且低维的，但皮层表征是扩张的（$N_C > N_S$）且稀疏的，即在每个模式中仅有很小比例 $f$ 的皮层神经元处于活跃状态。每个刺激模式簇都属于某一类别，例如在嗅觉情境中属于趋近性（深色）或厌恶性（浅色）。下游读出神经元（底部）通过突触权重 $W$ 学习对这些簇的二元分类。

#### Increased Cluster Sizes in Cortical Representation ｜ 皮层表征中簇大小的增大

Ideally, the transformation of the signals from the stimulus to the cortical layer should enhance the robustness to noise and variations of the input signal in order to facilitate unambiguous processing by downstream structures. Thus, in the cortical layer, distances between different clusters should be large, while distances among patterns belonging to the same cluster should shrink. In fact, with random projections to the cortical layer, distances between clusters are large ($\approx 1$) in both layers; therefore, we focus on the intracluster distances, or alternatively, on the cluster sizes (schematically shown in Figure 2A). The cortical cluster sizes are defined as: $\Delta C = \langle \sum_{j=1}^{N_C} |C_j^m - \bar{C}_j^m| \rangle / (2N_C f(1 - f))$, where $C^m$ is the cortical representation of $S^m$. Here again, the normalization is such that a random cortical pattern with sparseness $f$ is of distance $1$ from any cluster center. Thus, our measure of the cortical cluster size can be interpreted as the average squared Euclidean distance between cortical patterns and the center of their cluster, relative to the average distance between two cluster centers. Thus, if $\Delta C = 1$, the cluster structure is completely lost in the cortical representation. As we show later, this normalization of the squared Euclidean distances is also justified by the fact that the readout signal-to-noise ratio depends on these distances through the factor $1 - \Delta C$ (Equation 5).

理想情况下，信号从刺激层向皮层层的变换应当增强对输入信号噪声和变异的鲁棒性，以便下游结构进行无歧义的处理。因此，在皮层层中，不同簇之间的距离应当很大，而属于同一簇的模式之间的距离应当缩小。事实上，在向皮层层进行随机投射时，两层中不同簇之间的距离都很大（$\approx 1$）；因此，我们重点关注簇内距离，或者等价地，关注簇大小（如图 2A 所示）。皮层簇大小定义为：$\Delta C = \langle \sum_{j=1}^{N_C} |C_j^m - \bar{C}_j^m| \rangle / (2N_C f(1 - f))$，其中 $C^m$ 是 $S^m$ 的皮层表征。这里同样进行了归一化，使得稀疏度为 $f$ 的随机皮层模式到任意簇中心的距离为 $1$。因此，我们对皮层簇大小的度量可以解释为皮层模式与其所属簇中心之间的平均平方欧氏距离，相对于两个簇中心之间平均距离的比值。由此可见，如果 $\Delta C = 1$，皮层表征中的簇结构就完全丧失了。正如我们在下文中所展示的，这种对平方欧氏距离的归一化也具有合理性，因为读出信噪比正是通过因子 $1 - \Delta C$ 依赖于这些距离的（方程 5）。

We have evaluated analytically (and confirmed by simulations) the cortical cluster sizes. Notably, we found that $\Delta C > \Delta S$, namely, the transformation from the stimulus layer to the cortical layer, causes an increase in the size of the clusters (Figure 2B). For small stimulus clusters ($\Delta S \ll 1$) and sparse cortical representations ($f \ll 1$), the cortical cluster size can be approximated as follows (see Experimental Procedures):

我们通过解析方法评估了皮层簇大小（并由数值模拟加以证实）。值得注意的是，我们发现 $\Delta C > \Delta S$，也就是说，从刺激层到皮层层的变换导致了簇大小的增大（图 2B）。对于较小的刺激簇（$\Delta S \ll 1$）和稀疏的皮层表征（$f \ll 1$），皮层簇大小可以近似表示为（见实验步骤）：

$$
\Delta C \approx \sqrt{\frac{2}{\pi} |\log f| \Delta S}. \tag{1}
$$

This implies that, in the regime of small $\Delta S$, $\Delta C \gg \Delta S$ indicating that under random projections, the variability inherent in stimuli belonging to the same cluster is amplified in the cortical layer.

这意味着，在 $\Delta S$ 较小的区域内，$\Delta C \gg \Delta S$，表明在随机投射下，属于同一簇的刺激所固有的变异性在皮层层中被放大了。

Notably, our results reveal that sparseness of cortical representations increases the size of the cortical clusters, i.e., smaller $f$ leads to larger $\Delta C$ (Figures 2B and 2C). In fact, Equation 1 implies that, for high sparseness ($f \ll 1$), even small stimulus clusters, of sizes $\Delta S > 1/|\log f|$, are dispersed in cortex essentially across the entire space of sparse patterns. Figure 2D provides a schematic explanation of the adverse effect of sparseness. Let us denote by $\bar{h}$ the net inputs to cortical neurons induced by a central pattern $\bar{S}^m$. For large $N_S$, $\bar{h}$ obeys a Gaussian distribution (Figure 2D, solid curves). The area to the right of the threshold represents the fraction of active neurons in the cortical pattern $\bar{C}^m$, i.e., $f$ (Figure 2D, gray areas). For small $\Delta S$, a typical pattern $S^m$ induces a random change in the input that, in turn, causes some neurons with $\bar{h} \approx T$ to cross the threshold and change their state, yielding a cortical pattern $C^m$, which is slightly different from $\bar{C}^m$ (Figure 2D, shaded areas). $\Delta C$ is roughly the size of the area corresponding to neurons that changed their state from active to inactive, relative to the area of active neurons. As seen in Figure 2D, this relative area is larger in the sparse case (left) than in the dense case (right).

值得注意的是，我们的结果揭示皮层表征的稀疏性会增大皮层簇的大小，即更小的 $f$ 会导致更大的 $\Delta C$（图 2B 和 2C）。事实上，方程 1 意味着对于高稀疏度（$f \ll 1$），即使是大小仅为 $\Delta S > 1/|\log f|$ 的小刺激簇，在皮层中基本上也会弥散至整个稀疏模式空间。图 2D 给出了稀疏性这种不利效应的示意性解释。令 $\bar{h}$ 表示中心模式 $\bar{S}^m$ 所诱发的皮层神经元净输入。当 $N_S$ 较大时，$\bar{h}$ 服从高斯分布（图 2D，实线）。阈值右侧的面积代表皮层模式 $\bar{C}^m$ 中活跃神经元的比例，即 $f$（图 2D，灰色区域）。对于较小的 $\Delta S$，一个典型模式 $S^m$ 会引起输入的随机变化，进而使一些满足 $\bar{h} \approx T$ 的神经元跨越阈值并改变状态，产生一个与 $\bar{C}^m$ 略有不同的皮层模式 $C^m$（图 2D，斜线阴影区域）。$\Delta C$ 大致等于状态由活跃变为静息的神经元所对应的面积与活跃神经元面积之比。如图 2D 所示，该相对面积在稀疏情形（左）下大于稠密情形（右）。

**Figure 2. Size of Cortical Clusters in the Case of Random Projections**
(A) Schematic description of the cluster sizes. The cluster center stimulus $\bar{S}^m$ induces cortical pattern $\bar{C}^m$ (left). A typical stimulus $S^m$, which is slightly different from $\bar{S}^m$, induces cortical pattern $C^m$ that is, in turn, slightly different from $\bar{C}^m$ (right). The red neurons (right) are those that are active both in central and typical patterns; the blue neurons are those that are active in the typical but not in the central pattern; and the crossed neurons are those that are active in the central but not in the typical pattern. These variations of the typical patterns compared to the central patterns are quantified by cluster sizes $\Delta S$ and $\Delta C$.
(B) Increase of the size of cortical clusters, $\Delta C$, compared to the size of stimulus clusters, $\Delta S$. In this and all subsequent figures, the filled circles are results of numerical simulations, and the solid curves are analytical results. Different curves correspond to different activity levels, $f$, of the cortical layer. Other parameters of the network are $N_S = 1000$, $N_C = 10000$, and $P = 1000$.
(C) The size of cortical clusters, $\Delta C$, decreases as a function of the fraction of active cortical neurons, $f$. Different curves correspond to different stimulus cluster sizes, $\Delta S$. Other parameters of the network are the same as in (A).
(D) Schematic explanation of the effect of sparseness on the cortical cluster size. Solid curves show the distribution of the net input $\bar{h}$ received by cortical neurons in response to the central pattern of a stimulus cluster. The dashed vertical lines show the threshold of cortical neurons. Neurons that receive net inputs higher than the threshold fire (gray areas). Shaded areas show the fraction of neurons that cross the threshold and change their state in response to a typical pattern of the cluster. The shaded areas are large relative to the gray area when the representation is sparse (left), while they are relatively small when the representation is dense (right).

**图 2. 随机投射情形下皮层簇的大小**
(A) 簇大小的示意图。簇中心刺激 $\bar{S}^m$ 诱发皮层模式 $\bar{C}^m$（左）。与 $\bar{S}^m$ 略有不同的典型刺激 $S^m$ 进而诱发与 $\bar{C}^m$ 略有不同的皮层模式 $C^m$（右）。红色神经元（右）在中心模式与典型模式中均处于活跃状态；蓝色神经元仅在典型模式中活跃而在中心模式中不活跃；打叉的神经元仅在中心模式中活跃而在典型模式中不活跃。典型模式相对于中心模式的这些变异由簇大小 $\Delta S$ 和 $\Delta C$ 来量化。
(B) 与刺激簇大小 $\Delta S$ 相比，皮层簇大小 $\Delta C$ 的增大。在本图及后续所有图中，实心圆点代表数值模拟结果，实线代表解析结果。不同曲线对应皮层层的不同激活水平 $f$。网络的其他参数为 $N_S = 1000$、$N_C = 10000$ 和 $P = 1000$。
(C) 皮层簇大小 $\Delta C$ 随活跃皮层神经元比例 $f$ 的增加而减小。不同曲线对应不同的刺激簇大小 $\Delta S$。网络的其他参数与 (A) 相同。
(D) 稀疏性对皮层簇大小影响的示意性解释。实线表示皮层神经元响应刺激簇中心模式时所接收净输入 $\bar{h}$ 的分布。垂直虚线表示皮层神经元的阈值。接收到高于阈值净输入的神经元发放冲动（灰色区域）。斜线阴影区域表示在响应簇内典型模式时跨越阈值并改变状态的神经元比例。当表征稀疏时（左），斜线阴影区域相对于灰色区域很大；而当表征稠密时（右），其相对较小。

#### Excess Overlaps between Cortical Clusters ｜ 皮层簇之间的过剩重叠

While, on average, the distance between pairs of cortical clusters is $1$, there are important deviations in intercluster distances, which vary from one realization of $J$ to another and from one cluster pair to another (schematically shown in Figure 3A). To quantify this effect, we define the overlap between the central patterns of distinct cortical clusters $m$ and $n$ as the normalized dot product between them, i.e., $O^{m,n} = \sum_{j=1}^{N_C} \bar{C}_j^m \bar{C}_j^n / N_C$. For $m \neq n$, $O^{m,n} = f^2 + r^{m,n}$, where the first term represents the average overlap between two random sparse vectors and the second term is the deviations of $O^{m,n}$ from this value. As is shown later, overlaps between cluster centers are detrimental for the downstream readout, as they render the distinction of cortical patterns more difficult. When averaged over all realizations of $J$, $\langle r^{m,n} \rangle = 0$, but for any fixed $J$, it has a nonzero variance, which can be written as:

尽管平均而言成对皮层簇之间的距离为 $1$，但簇间距离存在显著偏差，这些偏差会随 $J$ 的不同实现以及不同簇对而变化（如图 3A 所示）。为了量化这一效应，我们将不同皮层簇 $m$ 与 $n$ 的中心模式之间的重叠定义为它们之间的归一化点积，即 $O^{m,n} = \sum_{j=1}^{N_C} \bar{C}_j^m \bar{C}_j^n / N_C$。对于 $m \neq n$，$O^{m,n} = f^2 + r^{m,n}$，其中第一项代表两个随机稀疏向量之间的平均重叠，第二项则是 $O^{m,n}$ 偏离该平均值的偏差。正如后文所示，簇中心之间的重叠对下游读出是不利的，因为它使皮层模式的区分变得更加困难。对 $J$ 的所有实现取平均时，$\langle r^{m,n} \rangle = 0$，但对于任意固定的 $J$，它具有非零方差，可写为：

$$
\left\langle \left(r^{m,n}\right)^2 \right\rangle = f^2 (1 - f)^2 \left( \frac{1}{N_C} + \frac{Q^2}{N_S} \right). \tag{2}
$$

Imagine that, instead of generating the cortical patterns via the connections $J$, they would be chosen randomly (i.e., each $\bar{C}_j^m$ is independently chosen to be $1$ with probability $f$). In this case, the fluctuations in their overlaps $O^{m,n}$ would yield $\langle (r^{m,n})^2 \rangle = f^2 (1 - f)^2 / N_C$, which is the same as the first term in the righthand side of Equation 2. Hence, we denote this contribution as the squared amplitude of the random overlap of clusters. The extra term in Equation 2 is the consequence of the feed-forward projections, i.e., the fact that the cortical patterns are generated not randomly but by filtering the random stimulus centers $\bar{S}^m$ and $\bar{S}^n$ through the same projection matrix $J$. It is important to note that this contribution scales as $1/N_S$, reflecting the square amplitude of the random overlap of the stimulus patterns, with a size-independent prefactor $Q^2$. We refer to $Q$ as the amplitude of the excess overlap between cortical clusters. The different scaling of the random overlap and the excess overlap (Figure 3B) implies that the excess overlap is particularly important when the stimuli undergo a large expansion, i.e., $N_S \ll N_C$. Figure 3C shows that $Q$ vanishes as $f \to 0$, i.e., sparser representations lead to smaller excess overlaps between clusters in the cortical layer. This is also implied by the analytical expression for $Q$ when $f \ll 1$ (see Experimental Procedures):

设想一下，如果不是通过连接 $J$ 生成皮层模式，而是随机选取它们（即每个 $\bar{C}_j^m$ 独立地以概率 $f$ 取 $1$）。在这种情况下，它们重叠 $O^{m,n}$ 的涨落将给出 $\langle (r^{m,n})^2 \rangle = f^2 (1 - f)^2 / N_C$，这与方程 2 右边的第一项完全相同。因此，我们将这一贡献称为簇随机重叠的平方幅度。方程 2 中的额外项则是前馈投射的结果，即皮层模式并非随机生成，而是通过同一投射矩阵 $J$ 对随机刺激中心 $\bar{S}^m$ 和 $\bar{S}^n$ 进行滤波而生成的。值得注意的是，这一贡献按 $1/N_S$ 标度，反映了刺激模式随机重叠的平方幅度，并带有一个与规模无关的前置因子 $Q^2$。我们将 $Q$ 称为皮层簇之间的过剩重叠幅度。随机重叠与过剩重叠的不同标度行为（图 3B）意味着，当刺激经历大幅扩张（即 $N_S \ll N_C$）时，过剩重叠尤为重要。图 3C 表明当 $f \to 0$ 时 $Q$ 趋于零，即更稀疏的表征会导致皮层层中簇之间的过剩重叠更小。这一点也由 $f \ll 1$ 时 $Q$ 的解析表达式所揭示（见实验步骤）：

$$
Q \approx 2 f |\log f|. \tag{3}
$$

An interesting signature of the excess overlaps between cortical representations of different stimuli is the eigenvalue spectrum of the covariance matrix of the cortical patterns. This can be done by principal-component analysis (PCA) of the matrix $O^{m,n}$. If the cortical patterns are random, the resulting spectrum obeys the well-known Marchenko-Pastur (MP) distribution. Because the individual excess overlaps are small (of order $1/\sqrt{N_S}$), the deviation from the MP distribution is pronounced when the dimensionality of the covariance matrix is large, i.e., the number of patterns $P$ is larger than $N_S$. In this case, the cortical spectrum shows an enhanced power in the first $N_S$ eigenvalues, whereas the rest of the spectrum has a profile similar to that of the MP spectrum (with a slightly smaller amplitude). An example is shown at the top of Figure 3D. It is interesting that, if $P$ is further increased, there is a discontinuity in the spectrum, signaling the existence of a gap between the first $N_S$ eigenvalues and the rest (Figure 3D, middle). The branch of the largest $N_S$ eigenvalues is a stark signature of the approximate low dimensional character of the cortical representations, inherited from its low dimensional stimulus origin. The shape of the spectrum also depends on the level of sparseness. As noted earlier, low values of $f$ also imply smaller $Q$ and, correspondingly, a spectrum that is similar to the MP shape (Figure 3D, bottom).

不同刺激的皮层表征之间存在过剩重叠的一个有趣特征，体现在皮层模式协方差矩阵的特征值谱中。这可以通过对矩阵 $O^{m,n}$ 进行主成分分析（PCA）来考察。如果皮层模式是随机的，所得特征值谱服从著名的 Marchenko-Pastur（MP）分布。由于单个过剩重叠很小（量级为 $1/\sqrt{N_S}$），只有当协方差矩阵的维度较大、即模式数量 $P$ 大于 $N_S$ 时，与 MP 分布的偏离才会变得显著。在这种情况下，皮层特征值谱在前 $N_S$ 个特征值上表现出增强的功率，而谱的其余部分则具有与 MP 谱相似的轮廓（幅度略小）。图 3D 顶部展示了一个示例。有趣的是，如果进一步增大 $P$，谱中会出现不连续性，标志着前 $N_S$ 个特征值与其余特征值之间存在能隙（图 3D，中部）。最大的 $N_S$ 个特征值所构成的这一分支，鲜明地标志着皮层表征继承自其低维刺激源头的近似低维特性。特征值谱的形状还取决于稀疏度水平。如前所述，较低的 $f$ 值也意味着较小的 $Q$，相应地，其特征值谱也更接近 MP 形状（图 3D，底部）。

**Figure 3. Overlaps between Cortical Representations in the Case of Random Projections**
(A) Schematic description of the variance of overlaps between cortical patterns. The red neurons on the left are active in both cortical patterns $\bar{C}^1$ and $\bar{C}^2$, while the blue neurons are active in $\bar{C}^2$ but not in $\bar{C}^1$. The same color code is used to denote the overlap between $\bar{C}^1$ and $\bar{C}^3$ on the right. Although the average overlap is $f^2$, it deviates from pair to pair, i.e., $r^{1,2}$ and $r^{1,3}$ are different.
(B) The bars show the distribution of the deviations of the overlaps $r^{m,n}$, $m \neq n$ between all pairs of cortical patterns $\bar{C}^m$ and $\bar{C}^n$ projected from corresponding patterns in the stimulus layer through feed-forward random synapses, obtained by numerical simulations. The dotted curves show the distribution of overlaps between putative uncorrelated random cortical patterns. The width of the distribution is larger for the projected cortical patterns; therefore, there exists an “excess overlap” induced by the feed-forward projections. The width of the distribution for projected patterns decreases as the size of the stimulus layer, $N_S$, increases (top to bottom). Other parameters are $N_C = 10000$, $P = 1000$, and $f = 0.05$.
(C) Amplitude of the excess overlap, $Q$, increases as a function of the fraction of active cortical neurons, $f$. Other parameters are $N_S = 1000$, $N_C = 10000$, and $P = 1000$.
(D) Red dots show the principal components of the cortical patterns $(\bar{C}^m - f)$, i.e., eigenvalues of the overlap matrix $r^{m,n}$ (including the diagonal elements), for $N_S = 100$, $N_C = 1000$, and $f = 0.1$. Blue dots show the principal components of putative random uncorrelated cortical patterns for comparison. The first $N_S$ eigenvalues are enhanced. When $\alpha_S = P/N_S$ is very large (middle), there is a gap in the spectrum. Sparser representations lead to a spectrum that is more similar to that of the random uncorrelated patterns (bottom).

**图 3. 随机投射情形下皮层表征之间的重叠**
(A) 皮层模式之间重叠方差的示意图。左侧的红色神经元在皮层模式 $\bar{C}^1$ 和 $\bar{C}^2$ 中均处于活跃状态，而蓝色神经元仅在 $\bar{C}^2$ 中活跃而在 $\bar{C}^1$ 中不活跃。右侧采用相同的颜色编码表示 $\bar{C}^1$ 与 $\bar{C}^3$ 之间的重叠。尽管平均重叠为 $f^2$，但不同模式对之间存在偏离，即 $r^{1,2}$ 与 $r^{1,3}$ 不同。
(B) 柱状图显示了由数值模拟得到的、通过前馈随机突触从刺激层相应模式投射而来的所有皮层模式对 $\bar{C}^m$ 与 $\bar{C}^n$（$m \neq n$）之间重叠偏差 $r^{m,n}$ 的分布。点线表示假设的互不相关随机皮层模式之间的重叠分布。投射皮层模式的分布宽度更大，因此存在由前馈投射诱发的“过剩重叠”。随着刺激层规模 $N_S$ 的增大（从上到下），投射模式的分布宽度减小。其他参数为 $N_C = 10000$、$P = 1000$ 和 $f = 0.05$。
(C) 过剩重叠幅度 $Q$ 随活跃皮层神经元比例 $f$ 的增加而增大。其他参数为 $N_S = 1000$、$N_C = 10000$ 和 $P = 1000$。
(D) 红点表示在 $N_S = 100$、$N_C = 1000$ 和 $f = 0.1$ 条件下，皮层模式 $(\bar{C}^m - f)$ 的主成分，即重叠矩阵 $r^{m,n}$（包含对角元素）的特征值。蓝点表示假设的随机不相关皮层模式的主成分以供对比。前 $N_S$ 个特征值被增强。当 $\alpha_S = P/N_S$ 非常大时（中部），谱中出现能隙。更稀疏的表征会导致与随机不相关模式更为相似的特征值谱（底部）。

#### Classification by a Readout Neuron ｜ 读出神经元的分类

With the aforementioned analyses, we are now equipped to address the effect of sparseness and expansion on the performance of a downstream readout neuron. The task of the readout neuron is to classify the clusters of the input patterns into two categories. For example, in the context of the olfactory system, the two categories can be appetitive and aversive odors (Figure 1). Here, we assume that each cluster $m$ is randomly associated with a label $L^m$, which is either $1$ (e.g., appetitive) or $-1$ (e.g., aversive), each with $1/2$ probability. As shown in Figure 1, we consider a readout neuron that performs a linear classification via a set of synapses $W$. In order to perform a given classification, these weights must be trained by a supervised learning rule that provides information about the desired categories of inputs. We concentrate on a simple Hebbian learning rule for training $W$, because of its biological plausibility and its amenability to exact analytical study. Qualitatively similar behavior is found in more elaborate linear classification schemes, i.e., perceptron, pseudoinverse rule, and support vector machine (SVM) (see Supplemental Information available online). In the Hebb scheme, the synaptic weight $W_j$ from neuron $j$ in the cortical layer to the readout neuron is given by

借助上述分析，我们现在可以探讨稀疏性与扩张对下游读出神经元性能的影响。读出神经元的任务是将输入模式的各个簇划分为两个类别。例如，在嗅觉系统的情境下，这两个类别可以是趋近性气味和厌恶性气味（图 1）。在此，我们假设每个簇 $m$ 随机关联一个标签 $L^m$，它以各 $1/2$ 的概率取 $1$（例如趋近性）或 $-1$（例如厌恶性）。如图 1 所示，我们考虑一个通过一组突触 $W$ 执行线性分类的读出神经元。为了执行给定的分类任务，这些权重必须由提供输入期望类别信息的监督学习规则加以训练。我们重点研究用于训练 $W$ 的简单 Hebb 学习规则，因为它既具有生物学合理性，又便于进行精确的解析研究。在更为精细的线性分类方案中——即感知机、伪逆规则和支持向量机（SVM）——也可观察到定性相似的行为（见在线补充信息）。在 Hebb 方案中，从皮层层第 $j$ 个神经元到读出神经元的突触权重 $W_j$ 由下式给出：

$$
W_j = \sum_{m=1}^{P} \left(\bar{C}_j^m - f\right) L^m. \tag{4}
$$

Each cluster contributes a term to this weight that is equal to the product of the desired label of this cluster and the activity of the presynaptic cortical neuron in this cluster (relative to the mean activity, $f$). We find that the average classification error, $\varepsilon$, of the Hebbian readout is given by $\varepsilon = H(\sqrt{\mathit{SNR}})$, where $H(\cdot)$ is the tail probability of the standard normal distribution (the $Q$ function), and $\mathit{SNR}$ denotes the signal-to-noise ratio of the synaptic input to the readout neuron (see Experimental Procedures):

每个簇对该权重贡献一项，等于该簇的期望标签与突触前皮层神经元在该簇中的活动（相对于平均活动 $f$）的乘积。我们发现，Hebb 读出的平均分类误差 $\varepsilon$ 由 $\varepsilon = H(\sqrt{\mathit{SNR}})$ 给出，其中 $H(\cdot)$ 是标准正态分布的尾概率（$Q$ 函数），而 $\mathit{SNR}$ 表示读出神经元突触输入的信噪比（见实验步骤）：

$$
\mathit{SNR} = \frac{(1 - \Delta C)^2}{(\alpha_C + \alpha_S Q^2)}, \tag{5}
$$

where $\alpha_C = P/N_C$ and $\alpha_S = P/N_S$. The numerator measures the square difference between the mean inputs $\sum_{j=1}^{N_C} W_j (C_j^m - f)$ induced by $+1$ and $-1$ clusters. Note that this term decreases as the mean cortical cluster size $\Delta C$ increases. The denominator measures the variance of the inputs to the readout neurons and consists of two contributions: the first one is generated by the random overlaps between the classified input cluster and other cluster centers, and the second one originates from the excess overlaps between them (see Equation 2 and Experimental Procedures). This expression allows us to analyze the effect of sparseness and expansion on the performance of the readout.

其中 $\alpha_C = P/N_C$ 且 $\alpha_S = P/N_S$。分子度量由 $+1$ 簇与 $-1$ 簇所诱发的平均输入 $\sum_{j=1}^{N_C} W_j (C_j^m - f)$ 之间的平方差。注意，随着平均皮层簇大小 $\Delta C$ 的增大，该项减小。分母度量读出神经元输入的方差，由两部分贡献组成：第一部分源于被分类输入簇与其他簇中心之间的随机重叠，第二部分源于它们之间的过剩重叠（见方程 2 与实验步骤）。该表达式使我们能够分析稀疏性与扩张对读出性能的影响。

Increasing the number of cortical neurons, $N_C$, causes the first term in the denominator of Equation 5 to decrease, thereby increasing the $\mathit{SNR}$ and improving the readout performance (Figures 4A and 4B; Figure S1). Nevertheless, the $\mathit{SNR}$ remains finite, even for arbitrarily large $N_C$, because the second term in the denominator, the contribution of the excess overlaps, is independent of $N_C$. Furthermore, there exists a characteristic size, $N_C^{\mathrm{sat}}$, beyond which further expansion yields negligible improvement in performance. This saturation occurs when the first term in the denominator of Equation 5 becomes smaller than the second term, yielding

增加皮层神经元的数量 $N_C$ 会使方程 5 分母中的第一项减小，从而提高 $\mathit{SNR}$ 并改善读出性能（图 4A 和 4B；图 S1）。然而，即使对于任意大的 $N_C$，$\mathit{SNR}$ 仍然保持有限，因为分母中的第二项（即过剩重叠的贡献）与 $N_C$ 无关。此外，存在一个特征规模 $N_C^{\mathrm{sat}}$，超过该规模后，进一步的扩张对性能的提升微乎其微。当方程 5 分母中的第一项小于第二项时即发生这种饱和，由此可得：

$$
N_C^{\mathrm{sat}} = \frac{N_S}{Q^2}. \tag{6}
$$

Since $Q$ decreases with $f$, expansion is more effective when the representation is sparse. Equation 3 implies that $N_C^{\mathrm{sat}} \propto N_S (f \log f)^{-2}$ for small $f$. Therefore, sparseness of cortical representations renders the expansion more effective (Figures 4 and S1).

由于 $Q$ 随 $f$ 的减小而减小，因此当表征稀疏时，扩张更为有效。方程 3 意味着当 $f$ 较小时，$N_C^{\mathrm{sat}} \propto N_S (f \log f)^{-2}$。因此，皮层表征的稀疏性使扩张变得更加有效（图 4 和图 S1）。

Despite the fact that $N_C^{\mathrm{sat}}$ increases with sparseness, the overall performance of the readout is nonmonotonic as a function of the fraction of active neurons, $f$. This is because decreasing $f$ decreases not only the noise (Equation 5, denominator) but also the signal (Equation 5, numerator), resulting in an optimal finite level of activity, $f_{\mathrm{opt}}$, for which the readout error is minimized (Figure 4C; Figure S3, left):

尽管 $N_C^{\mathrm{sat}}$ 随稀疏度的提高而增大，但读出的整体性能随活跃神经元比例 $f$ 的变化是非单调的。这是因为减小 $f$ 不仅会降低噪声（方程 5，分母），同时也会削弱信号（方程 5，分子），从而导致存在一个最优的有限激活水平 $f_{\mathrm{opt}}$，在此处读出误差达到最小（图 4C；图 S3，左）：

$$
f_{\mathrm{opt}} \propto \left(\frac{N_S}{N_C}\right)^{1/2} (\Delta S)^{1/4}. \tag{7}
$$

Note, however, that the increase in error is rather shallow as $f$ increases beyond $f_{\mathrm{opt}}$.

然而应当注意，当 $f$ 增大并超过 $f_{\mathrm{opt}}$ 时，误差的上升相当平缓。

**Figure 4. The Effect of Expansion and Sparseness on Readout Performance in the Case of Random Projections**

(A) SNR of the readout increases as a function of the size of cortical layer, $N_C$; however, it reaches a plateau. Different curves correspond to different activity levels, $f$, of the cortical layer.

(B) The error of the Hebb readout decreases as a function of the size of cortical layer, $N_C$; however, it reaches a plateau. Different curves correspond to different activity levels, $f$. The stimulus cluster size is fixed at $\Delta S = 0.1$. Other parameters are $N_S = 1000$ and $P = 1000$.

(C) The error of the Hebb readout is nonmonotonic as a function of the fraction of active cortical neurons, $f$. There is an optimal activity level, $f_{\text{opt}}$, for which the readout error is minimized. Different curves correspond to different stimulus cluster sizes, $\Delta S$. Other parameters are $N_S = 1000$, $N_C = 10000$, and $P = 1000$.

**图 4. 随机投影情形下扩展与稀疏性对读出性能的影响**

(A) 读出的信噪比（SNR）随皮层层规模 $N_C$ 的增大而提高，但最终会达到一个平台期。不同曲线对应皮层层的不同激活水平 $f$。

(B) Hebb 读出的误差随皮层层规模 $N_C$ 的增大而降低，但同样会达到一个平台期。不同曲线对应不同的激活水平 $f$。刺激簇大小固定为 $\Delta S = 0.1$。其他参数为 $N_S = 1000$ 和 $P = 1000$。

(C) Hebb 读出的误差随激活皮层神经元比例 $f$ 的变化呈非单调性。存在一个最优激活水平 $f_{\text{opt}}$，使得读出误差达到最小。不同曲线对应不同的刺激簇大小 $\Delta S$。其他参数为 $N_S = 1000$、$N_C = 10000$ 和 $P = 1000$。

#### Sparse Expansion through Structured Synapses ｜ 通过结构化突触实现的稀疏扩展

Our analysis of sparse and expansive cortical representations revealed some of the limitations of these representations: First, nearby patterns in stimulus layer are mapped into distal patterns in cortical layer, making the cortical representations sensitive to variations of the input. Second, excess overlaps between clusters, which are induced in the cortical layer, limit the benefit of expansion. Finally, increasing sparseness (i.e., decreasing $f$) improves the performance of the readout up to some finite levels, beyond which further sparseness degrades it.

我们对稀疏且扩展的皮层表征所作的分析揭示了这类表征的一些局限性：首先，刺激层中邻近的模式会被映射到皮层层中相距较远的模式，从而使皮层表征对输入的变化较为敏感。其次，在皮层层中诱发出的簇间过剩重叠限制了扩展所带来的收益。最后，提高稀疏度（即减小 $f$）只能在有限程度上改善读出性能，超过该限度后进一步提高稀疏度反而会使性能下降。

Some of these limitations are due to the randomness of the synaptic weights that implement the transformation from the stimulus to the cortical layer. As an alternative, it is reasonable to hypothesize that the synaptic weights encode information about the statistics of the inputs, which, in our case, is their clustered structure. Here, we propose a simple scheme based on associating the stimulus clusters with random $f$-sparse cortical patterns. These associations are encoded in the synaptic weights $J_{ji}$ through the following rule,

其中部分局限性源于实现刺激层到皮层层变换的突触权重具有随机性。作为替代方案，我们有理由假设突触权重编码了关于输入统计特性的信息——在我们的模型中，即输入的簇状结构。在此，我们提出一种简单方案，其基础是将各个刺激簇与随机的 $f$-稀疏皮层模式建立关联。这些关联通过如下规则编码在突触权重 $J_{ji}$ 中：

$$
J_{ji} = \frac{1}{N_S} \sum_{m=1}^{P} \left( \bar{S}_i^m - \frac{1}{2} \right) \left( R_j^m - f \right), \tag{Equation 8}
$$

where $R^m$ is a random $f$-sparse cortical state associated with the $m$th cluster center, $\bar{S}^m$. This rule can be interpreted as resulting from a sum of Covariance Hebb modifications (Tsodyks and Feigelman, 1988) induced by each pairing of $\bar{S}^m$ and $R^m$ (see Discussion). As in the random weight scenario, cluster center input patterns $\bar{S}^m$ and cluster members $S^m$ induce cortical cluster centers $\bar{C}^m$ and cluster members $C^m$, respectively, by linear summations with weights $J$ and thresholding with threshold $T$ to ensure the desired sparseness $f$. Note that, in contrast to the supervised Hebb rule of the output weights (Equation 4), $J$ of Equation 8 does not incorporate information about the behavioral efficacy of the stimuli, i.e., their labels $L^m$.

其中 $R^m$ 是与第 $m$ 个簇中心 $\bar{S}^m$ 相关联的随机 $f$-稀疏皮层状态。该规则可解释为由每一对 $(\bar{S}^m, R^m)$ 所诱发的协方差 Hebb 突触修饰（Tsodyks and Feigelman, 1988）之和（见讨论部分）。与随机权重情形相同，簇中心输入模式 $\bar{S}^m$ 和簇成员 $S^m$ 分别经由权重 $J$ 的线性加权求和以及阈值 $T$ 的阈值化处理，诱发出皮层簇中心 $\bar{C}^m$ 和皮层簇成员 $C^m$，从而保证达到所需的稀疏度 $f$。需要注意的是，与输出权重的有监督 Hebb 规则（方程 4）不同，方程 8 中的 $J$ 并不包含关于刺激行为效价的信息，即它们的标签 $L^m$。

In contrast to the random weights, the structured synapses (Equation 8) yield cortical clusters with mean size, $\Delta C$, which is significantly smaller than the stimulus cluster size $\Delta S$ (Figure 5A). Furthermore, $\Delta C$ decreases rapidly with decreasing $f$ (Figure 5B), as can be seen from the following expression (valid for finite $\Delta S$ and $f \ll 1$):

与随机权重相反，结构化突触（方程 8）产生的皮层簇平均大小 $\Delta C$ 显著小于刺激簇大小 $\Delta S$（图 5A）。此外，$\Delta C$ 随 $f$ 的减小而迅速下降（图 5B），这可由如下表达式（适用于有限 $\Delta S$ 且 $f \ll 1$）看出：

$$
\Delta C \approx \frac{\sqrt{2\alpha_S f}}{\sqrt{\pi}(1 - \Delta S)} \exp\left( - \frac{(1 - \Delta S)^2}{8\alpha_S f} \right) \tag{Equation 9}
$$

(see Experimental Procedures). In the asymptotic limit of $f \to 0$, the size of cortical clusters approaches zero as long as $\Delta S$ is smaller than 1.

（见实验方法）。在 $f \to 0$ 的渐近极限下，只要 $\Delta S$ 小于 1，皮层簇大小就会趋近于零。

A qualitative explanation for this result is presented in Figure 5C. Consider cortical neurons that receive inputs which are highly overlapping with one cluster center, say $\bar{S}^1$. According to Equation 8, the mean total synaptic inputs to neurons with $R_j^1 = 1$ will be positive (proportional to $1 - f$), whereas for those with $R_j^1 = 0$, it will be negative (proportional to $-f$). This results in a bimodal input distribution composed of two Gaussians (Figure 5C, solid curves), as opposed to the unimodal distribution of Figure 2D. The width of both Gaussians (which is proportional to $f(1 - f)$; see Experimental Procedures) decreases when the representation becomes sparser (Figure 5C, left versus right). Therefore, sparser representations lead to a better separation of the two Gaussians so that the area that contributes to $\Delta C$ is exponentially small when $f \ll 1$. This provides resilience to noise and variations in the input. As suggested by Equation 9, this structure depends not only on $f$ but also on the number of clusters per input neuron, $\alpha_S$. Thus, when $\alpha_S f \gg 1$, the overlap between the two Gaussians becomes larger than their widths and $\Delta C$ behaves similarly to the case of random synapses (Figure 5B, bottom).

图 5C 给出了这一结果的定性解释。考虑接收到与某一簇中心（例如 $\bar{S}^1$）高度重叠的输入的皮层神经元。根据方程 8，对于满足 $R_j^1 = 1$ 的神经元，其平均总突触输入为正（正比于 $1 - f$）；而对于满足 $R_j^1 = 0$ 的神经元，其平均总突触输入为负（正比于 $-f$）。这导致输入分布呈现为由两个高斯分布组成的双峰分布（图 5C，实线），与图 2D 中的单峰分布形成鲜明对比。两个高斯分布的宽度（均正比于 $f(1 - f)$；见实验方法）随着表征变得更加稀疏而减小（对比图 5C 左图与右图）。因此，更稀疏的表征使这两个高斯峰分离得更加充分，从而当 $f \ll 1$ 时贡献于 $\Delta C$ 的区域呈指数级缩小。这为系统提供了对输入噪声与变异的鲁棒性。如方程 9 所示，这种结构不仅取决于 $f$，还取决于每个输入神经元对应的簇数量 $\alpha_S$。因此，当 $\alpha_S f \gg 1$ 时，两个高斯分布之间的重叠大于它们各自的宽度，此时 $\Delta C$ 的行为便与随机突触情形相似（图 5B，下图）。

**Figure 5. Size of Cortical Clusters in the Case of Structured Projections**

(A) Shrinkage of the size of cortical clusters, $\Delta C$, compared to that of the stimulus clusters, $\Delta S$. Different curves correspond to different cortical activity levels, $f$. Other parameters of the network are $N_S = 1000$, $N_C = 10000$, and $P = 1000$.

(B) The size of cortical clusters, $\Delta C$, as a function of the fraction of active cortical neurons, $f$. $\Delta S$ is fixed at 0.1. When the number of clusters per input neuron, $\alpha_S$, is large, the behavior of structured synapses converges to the random case (bottom). Other parameters of the network are the same as in (A).

(C) Schematic explanation of the effect of sparseness on cortical cluster size. Solid curves show the distribution of the net input received by cortical neurons in response to a central pattern of a cluster in the stimulus layer. The dashed lines show the threshold of cortical neurons. Neurons that receive net inputs higher than the threshold fire (gray areas). Shaded areas show the fraction of neurons that cross the threshold and change their state in response to a typical pattern of the cluster. When the cortical activity is sparse (left), the two peaks of the distribution are well separated, and the shaded areas are very small relative to the gray area.

**图 5. 结构化投影情形下的皮层簇大小**

(A) 与刺激簇大小 $\Delta S$ 相比，皮层簇大小 $\Delta C$ 出现收缩。不同曲线对应不同的皮层激活水平 $f$。网络的其他参数为 $N_S = 1000$、$N_C = 10000$ 和 $P = 1000$。

(B) 皮层簇大小 $\Delta C$ 随激活皮层神经元比例 $f$ 的变化。$\Delta S$ 固定为 0.1。当每个输入神经元对应的簇数量 $\alpha_S$ 较大时，结构化突触的行为收敛至随机情形（下图）。网络的其他参数与 (A) 中相同。

(C) 稀疏性对皮层簇大小影响的示意图解释。实线表示皮层神经元在响应刺激层中某个簇的中心模式时所接收到的净输入分布。虚线表示皮层神经元的阈值。接收到高于阈值净输入的神经元发放脉冲（灰色区域）。阴影区域表示在响应簇内典型模式时跨越阈值并改变状态的神经元比例。当皮层活动稀疏时（左），分布的两个峰充分分离，阴影区域相对于灰色区域非常小。

Another advantage of the structured connections is the strong suppression of the excess overlaps between cortical clusters, in particular, for low $f$ (Figure 6, top). In the limit of sparse representations ($f \ll 1$), this overlap decreases exponentially with $1/\alpha_S f$:

结构化连接的另一项优势是能够强烈抑制皮层簇之间的过剩重叠，尤其是在 $f$ 较小时（图 6，上图）。在稀疏表征极限（$f \ll 1$）下，这种过剩重叠随 $1/\alpha_S f$ 呈指数级衰减：

$$
Q \propto f^{-1} \exp\left( - \frac{1}{4\alpha_S f} \right), \tag{Equation 10}
$$

in contrast to the approximately linear dependence in the case of random weights (Equation 3). The reason for the strong suppression in the overlap is that the cortical patterns $\bar{C}^m$ induced by structured connections are close to the random states $R^m$ (which have zero excess overlap). As before, in the limit of $\alpha_S f \gg 1$, the structured projections behave as random projections, destroying the relationship between individual cluster centers $\bar{C}^m$ and the paired random patterns $R^m$ and yielding a similar excess overlap as in random projections (Figure 6, bottom).

这与随机权重情形下的近似线性依赖（方程 3）形成对比。重叠之所以受到强烈抑制，是因为由结构化连接诱发的皮层模式 $\bar{C}^m$ 非常接近随机状态 $R^m$（而后者具有零过剩重叠）。与之前一样，在 $\alpha_S f \gg 1$ 的极限下，结构化投影的行为退化为随机投影，破坏了各个簇中心 $\bar{C}^m$ 与其配对随机模式 $R^m$ 之间的对应关系，并产生与随机投影类似的过剩重叠（图 6，下图）。

**Figure 6. Amplitude of Excess Overlap between Cortical Representations in the Case of Structured Projections**

Solid curves show the amplitude of excess overlap as a function of the fraction of active cortical neurons, $f$. Dashed curves show the amplitude of excess overlap in the case of random projections for comparison. The number of clusters ($P$ and, hence, $\alpha_S$) increases from top to bottom. Other parameters are $N_S = 1000$ and $N_C = 10000$. Note that the dashed curves do not change by changing the number of clusters.

**图 6. 结构化投影情形下皮层表征之间过剩重叠的幅度**

实线表示过剩重叠幅度随激活皮层神经元比例 $f$ 的变化；虚线表示作为对比的随机投影情形下的过剩重叠幅度。簇的数量（$P$，从而 $\alpha_S$）从上到下依次增加。其他参数为 $N_S = 1000$ 和 $N_C = 10000$。注意虚线不随簇数量的改变而变化。

As in the case of random projections, the SNR of the readout is given by Equation 5; hence, a finite saturation of performance with expansion, given by Equation 6, holds also for structured expansion. However, here, the saturation size of the cortical layer (calculated via Equation 10) increases exponentially with $f^{-1}$, as $N_C^{\text{sat}} \propto f^2 \exp(1/2\alpha_S f)$. Thus, for sparse representations, expansion is highly effective at improving the SNR (Figures 7A and 7B; Figure S3, right). Additionally, sparseness not only decreases the noise but also increases the signal (Figure 5); hence, the overall performance monotonically decreases with sparseness (Figure 7C; Figures S2, right, and S3, left).

与随机投影情形一样，读出的 SNR 由方程 5 给出；因此，方程 6 所描述的性能随扩展出现的有限饱和现象在结构化扩展中同样成立。然而在此情形下，皮层层的饱和规模（由方程 10 计算得到）随 $f^{-1}$ 呈指数级增长，即 $N_C^{\text{sat}} \propto f^2 \exp(1/2\alpha_S f)$。因此，对于稀疏表征而言，扩展在提升 SNR 方面极为有效（图 7A 和 7B；图 S3 右）。此外，稀疏性不仅降低了噪声，而且增强了信号（图 5）；因此，总体表现（即读出误差）随稀疏度的提高而单调下降（图 7C；图 S2 右和图 S3 左）。

**Figure 7. The Effect of Sparseness and Expansion on Readout Performance in the Case of Structured Projections**

(A) SNR of the readout increases as a function of the size of cortical layer, $N_C$; however, it reaches a plateau. Different curves correspond to different cortical activity levels, $f$.

(B) The error of the Hebb readout decreases as a function of the size of cortical layer, $N_C$; however, it reaches a plateau. Different curves correspond to different cortical activity levels, $f$. Sparser cortical representations lead to a higher SNR and lower readout error. Note that the SNR is considerably higher compared to random projections (Figure 4A), and in the case of highly sparse representations (black curve), it does not saturate in the given range. The stimulus cluster size is fixed at $\Delta S = 0.1$. Other parameters are $N_S = 1000$ and $P = 1000$.

(C) The error of the Hebbian readout is monotonically increasing as a function of the fraction of active cortical neurons, $f$, as opposed to the case of random projections (Figure 4C), i.e., sparseness decreases the error unboundedly. Different curves correspond to different stimulus cluster sizes, $\Delta S$. Other parameters are $N_S = 1000$, $N_C = 10000$, and $P = 1000$.

**图 7. 结构化投影情形下稀疏性与扩展对读出性能的影响**

(A) 读出的 SNR 随皮层层规模 $N_C$ 的增大而提高，但最终会达到平台期。不同曲线对应不同的皮层激活水平 $f$。

(B) Hebb 读出的误差随皮层层规模 $N_C$ 的增大而降低，但同样会达到平台期。不同曲线对应不同的皮层激活水平 $f$。更稀疏的皮层表征能够带来更高的 SNR 和更低的读出误差。注意与随机投影（图 4A）相比，此处的 SNR 要高得多，且在高度稀疏表征的情形下（黑色曲线），SNR 在给定范围内尚未饱和。刺激簇大小固定为 $\Delta S = 0.1$。其他参数为 $N_S = 1000$ 和 $P = 1000$。

(C) 与随机投影情形（图 4C）相反，Hebb 读出的误差随激活皮层神经元比例 $f$ 的增大而单调递增，即稀疏性能够无界地降低误差。不同曲线对应不同的刺激簇大小 $\Delta S$。其他参数为 $N_S = 1000$、$N_C = 10000$ 和 $P = 1000$。

#### Stimuli with Intrinsic Low Dimensionality ｜ 具有内在低维度的刺激

In our model, stimuli are distributed as random $N_S$ dimensional patterns so that different cluster centers are not correlated. However, many natural stimuli exhibit strong correlations, resulting in intrinsic dimensionality that is significantly lower than their dimensionality. By intrinsic dimensionality of a collection of stimulus representations, we mean the dimensionality of the manifold on which they (approximately) lie, whereas their dimensionality refers to the number of pixels or neurons participating in the representation. For instance, in vision, most of the power of natural images lies in the low Fourier components, reflecting the strong correlations between nearby pixels (Field, 1987). In olfaction, behavioral and neuronal data suggest that natural stimuli lie on a low dimensional manifold (Haddad et al., 2010; Koulakov et al., 2011). Intrinsic low dimensional representations may also emerge in association cortices that encode both stimulus and contextual information (Miller and Cohen, 2001). To study the effect of expansion and sparseness on stimulus representations with intrinsic low dimensional structure, we generated $N_S$ dimensional vectors $\bar{S}^m$ with intrinsic dimensionality $M$ with $M < N_S$ (Supplemental Information; Figure S6A). As before, expansion improves the performance with an asymptote to a nonzero error for large $N_C$ (Figure S6D). Random projections yield a performance that is optimal at a finite value of $f$ (example shown in Figure S6C). Sparseness considerably improves the performance in the case of structured projections (Figure S6E, right).

在我们的模型中，刺激分布为随机的 $N_S$ 维模式，因此不同簇中心之间互不相关。然而，许多自然刺激表现出强烈的相关性，导致其内在维度显著低于其表征维度。所谓一组刺激表征的内在维度，是指它们（近似）所处的流形的维度，而它们的维度则指参与该表征的像素或神经元数量。例如，在视觉中，自然图像的大部分能量集中在低频傅里叶分量中，反映了邻近像素之间的强相关性（Field, 1987）。在嗅觉中，行为学与神经学数据表明自然刺激位于一个低维流形上（Haddad et al., 2010; Koulakov et al., 2011）。内在低维表征也可能出现在同时编码刺激和语境信息的联合皮层中（Miller and Cohen, 2001）。为研究扩展与稀疏性对具有内在低维结构的刺激表征的影响，我们生成了内在维度为 $M$（满足 $M < N_S$）的 $N_S$ 维向量 $\bar{S}^m$（见补充材料；图 S6A）。与此前一致，扩展能够改善性能，且当 $N_C$ 较大时误差渐近收敛至一个非零值（图 S6D）。随机投影在某个有限的 $f$ 值处达到最优性能（示例见图 S6C）。在结构化投影情形下，稀疏性则显著提升了性能（图 S6E 右）。

#### Performance in Other Tasks ｜ 在其他任务中的表现

In the preceding text, we have analyzed the performance of readout in binary classification tasks in which the clusters are labeled as null or target at random with $1/2$ probability. The results of our analysis hold qualitatively for other tasks as well. For instance, consider the case where the number of target clusters (e.g., appetitive stimuli) is much smaller than the number of null stimuli. This can be modeled by assuming that the readout labels have a probability $l$ of being one and $1 - l$ of being zero, with small $l$. In the extreme case where $l = 1/P$, the task can be interpreted as an "identification" task, i.e., the readout neuron has to signal the presence (or absence) of one particular stimulus. We find that Equation 5 for the SNR holds also for these tasks, except for an overall increase by a factor of $4l(1 - l)$ (see Supplemental Information). Therefore, sparseness of the readout tasks improves the performance, while the effects of cortical sparseness, expansion, and structuring the input weights remain unchanged (Figure S7).

在前文中，我们分析了二分类任务中的读出性能，其中各簇以 $1/2$ 的概率被随机标记为空（null）或目标（target）。我们的分析结果在其他任务中也定性成立。例如，考虑目标簇（如奖赏性刺激）数量远少于空刺激数量的情形。这可以通过假设读出标签取 1 的概率为 $l$、取 0 的概率为 $1 - l$（其中 $l$ 很小）来建模。在 $l = 1/P$ 的极端情形下，该任务可解释为一种“识别”任务，即读出神经元必须指示某一个特定刺激的存在（或缺失）。我们发现，用于描述 SNR 的方程 5 在这些任务中同样成立，只是整体按因子 $4l(1 - l)$ 有所提升（见补充材料）。因此，读出任务的稀疏性会改善性能，而皮层稀疏性、扩展以及输入权重结构化的影响则保持不变（图 S7）。

Another interesting task is a reconstruction task. In this case, the readout layer consists of $N_S$ neurons that are required to reconstruct for each noisy stimulus pattern, $S^m$, its cluster center, $\bar{S}^m$. To perform this task, the cortical layer is connected to the readout layer by an $N_C \times N_S$ dimensional weight matrix $W$ (Figure S8A), with weights that are given by a Hebb rule, associating the cortical states $\bar{C}^m$ with the desired output states $\bar{S}^m$. The performance of this reconstruction task is, in general, superior to that of the classification task, particularly when the cortical representation is dense. The qualitative effect of sparseness and expansion remains the same as that of the classification task.

另一项有趣的任务是重构任务。在这种情形下，读出层由 $N_S$ 个神经元组成，要求为每一个带噪声的刺激模式 $S^m$ 重构出其对应的簇中心 $\bar{S}^m$。为执行该任务，皮层层通过一个 $N_C \times N_S$ 维的权重矩阵 $W$ 连接到读出层（图 S8A），其权重由 Hebb 规则给出，将皮层状态 $\bar{C}^m$ 与期望的输出状态 $\bar{S}^m$ 关联起来。总体而言，该重构任务的性能优于分类任务，尤其当皮层表征较稠密时更是如此。稀疏性与扩展的定性效应与分类任务中保持一致。

### DISCUSSION ｜ 讨论

Our analysis highlights the subtle effects of sparseness and expansion, two fundamental concepts in the theory of biological and artificial signal processing. It is often argued that sparseness suppresses noise because two $N$-bit patterns with sparseness level $f$ can deviate by, at most, $2Nf$ bits. We argue, however, that the relevant measure of noise is the distance between two sparse patterns belonging to the same stimulus or category, relative to the distance between two random sparse patterns with the same level of sparseness, a measure that is encapsulated in our normalized distances or cluster sizes $\Delta S$ and $\Delta C$. This normalization is ultimately justified by the analysis of the readout SNR, which depends on the cluster size through $1 - \Delta C$. As shown here, whether sparseness shrinks $\Delta C$ or not depends on the nature of the synaptic weights $J$. Random projections into sparse representations increase the normalized distances, thereby degrading the ability of the system to identify nearby input patterns as equivalent; as a consequence there is a nonzero optimal sparseness, $f_{\text{opt}}$ (cf. Equation 7). A finite optimal sparseness has been also found numerically in a model for processing inputs that lie in low dimensional subspace by projecting them with random weights (Barak et al., 2013).

我们的分析揭示了稀疏性与扩展——生物与人工信号处理理论中的两个核心概念——所具有的微妙效应。人们常常认为稀疏性能够抑制噪声，因为两个稀疏度为 $f$ 的 $N$ 比特模式至多相差 $2Nf$ 个比特。然而我们认为，真正相关的噪声度量应当是属于同一刺激或类别的两个稀疏模式之间的距离，相对于具有相同稀疏度的两个随机稀疏模式之间的距离之比；这一度量正体现在我们的归一化距离（即簇大小）$\Delta S$ 和 $\Delta C$ 中。这种归一化最终由读出 SNR 的分析所证明，因为 SNR 通过 $1 - \Delta C$ 依赖于簇大小。正如本文所示，稀疏性是否会缩小 $\Delta C$ 取决于突触权重 $J$ 的性质。向稀疏表征的随机投影会增大归一化距离，从而削弱系统将邻近输入模式识别为等价模式的能力；因此存在一个非零的最优稀疏度 $f_{\text{opt}}$（参见方程 7）。在通过随机权重投影来处理位于低维子空间中输入的模型里，数值研究也同样发现了有限的最优稀疏度（Barak et al., 2013）。

Sparse expansion via projections that incorporate the clustered structure of the inputs shrinks the distance between patterns belonging to the same cluster, conferring enhanced robustness to the system. In addition, by pairing input states with random cortical patterns, these connections greatly suppress correlations between cortical representations, especially when they are sparse. As a result, increasing the sparseness of the representation improves the readout performance, yielding error levels that are substantially lower than those achieved by random projections. Increasing sparseness is beneficial as long as the number of active neurons in the sparse patterns ($fN_C$) remains large. Otherwise, the fluctuations in the number of neurons that represent a cluster limit the performance of the system.

通过融入输入簇状结构的投影来实现稀疏扩展，可以缩小属于同一簇的模式之间的距离，从而赋予系统更强的鲁棒性。此外，通过将输入状态与随机皮层模式配对，这类连接极大地抑制了皮层表征之间的相关性，尤其是在表征稀疏时。因此，提高表征的稀疏度能够改善读出性能，达到远低于随机投影所能实现的误差水平。只要稀疏模式中激活神经元的数量（$fN_C$）仍然足够大，提高稀疏度便是有益的；否则，表征一个簇的神经元数量的涨落将会限制系统的性能。

It is well known that a nonlinear mapping of a set of low dimensional inputs into a high dimensional space enhances their linear separability, namely, the ability of classifying them by downstream linear classifier units. Similarly, in our case, the number of patterns that can be perfectly classified by a suitable linear readout unit increases with the dimensionality of the inputs to the readout, $N_C$, independent of their sparseness level. Surprisingly, however, we have found that when one considers classifications of the entire clusters (i.e., $\Delta S > 0$), there is a limit to the gain achieved by expansion (as demonstrated by our $N_C^{\text{sat}}$; Equation 6). This saturation stems from the excess overlaps between the cortical patterns inherited from the original low dimensional stimulus layer. These overlaps scale inversely with the input dimension, $N_S$, and are therefore not affected by the expansion dimension, $N_C$. This saturation occurs for both random and structured expansions; however, the saturation size for the structured expansion is substantially larger than that of the random expansion when the cortical representation is highly sparse. We have shown that the excess overlaps can be observed by a PCA of the covariance matrix of cortical activity patterns generated by distinct stimuli, provided that the number of stimuli is large compared to stimulus dimensionality, $N_S$. In such a case, the theory predicts a distinct band of enhanced power of the first $N_S$ modes, reflecting the source low dimensionality of the cortical representations (Figure 3D).

众所周知，将一组低维输入非线性映射到高维空间能够增强其线性可分性，即由下游线性分类器单元对其进行分类的能力。类似地，在我们的模型中，可由合适线性读出单元完美分类的模式数量随读出层输入维度 $N_C$ 的增加而增加，且与稀疏度水平无关。然而令人惊讶的是，我们发现当考虑对整个簇进行分类（即 $\Delta S > 0$）时，扩展所能带来的收益存在上限（正如我们的 $N_C^{\text{sat}}$ 所示；方程 6）。这种饱和现象源于从原始低维刺激层继承而来的皮层模式间的过剩重叠。这些重叠与输入维度 $N_S$ 成反比，因此不受扩展维度 $N_C$ 的影响。随机扩展与结构化扩展中均会出现这种饱和现象；然而，当皮层表征高度稀疏时，结构化扩展的饱和规模远大于随机扩展。我们已证明，只要刺激数量相对于刺激维度 $N_S$ 足够大，便可通过对不同刺激所诱发的皮层活动模式协方差矩阵进行主成分分析（PCA）来观测到这些过剩重叠。在此情形下，理论预测前 $N_S$ 个模态会出现一条显著的能量增强带，反映出皮层表征源自低维输入的本质（图 3D）。

Our conclusions about readout performance are based on the analysis of a supervised Hebb rule for readout weights, which is tuned to classify the central pattern of each cluster. As an alternative training scheme, the readout neuron can be trained to classify samples of the typical, noisy input patterns belonging to the clusters (Supplemental Information). Training the Hebb readout with these inputs reduces both the signal and the noise of the readout (numerator and denominator of Equation 5, respectively). For most parameter ranges, this results in degradation in performance compared to training with the cluster centers. Nevertheless, the qualitative behavior of the readout remains the same (Figure S4A).

我们关于读出性能的结论基于对读出权重有监督 Hebb 规则的分析，该规则针对每个簇的中心模式进行分类调优。作为另一种训练方案，读出神经元也可以被训练用于对属于各簇的典型带噪输入模式样本进行分类（见补充材料）。使用这些输入训练 Hebb 读出会同时减小读出的信号与噪声（分别为方程 5 的分子与分母）。在大多数参数范围内，与使用簇中心训练相比，这会导致性能有所下降。尽管如此，读出的定性行为保持不变（图 S4A）。

The supervised readout Hebb learning rule has the advantage of being amenable to systematic analytic study and is biologically plausible. Linear classifiers with more complex learning rules such as pseudoinverse, perceptron, and SVM, are more powerful in that they allow for perfect classification of noiseless patterns, up to their capacity limit, whereas the SNR of the Hebb rule is small but nonzero, even for $\Delta S = 0$ (compare Figure 4C with Figure S3, left). In addition, in the presence of noise, their performance is generally better than the simpler Hebb readout. Although a systematic analytical study of these classifiers is not available, our numerical simulations of a range of parameters suggest that the behavior of these linear classifiers is qualitatively similar to the Hebb rule (Figures S1–S3 and S4B). In particular, the error of all these classifiers saturates to a finite value as $N_C$ increases, and with random expansion, but not with structured expansion, there is an optimal sparseness level that minimizes the readout error.

有监督读出 Hebb 学习规则的优势在于便于进行系统的解析研究，并且具有生物学合理性。采用更复杂学习规则（如伪逆、感知机和支持向量机 SVM）的线性分类器则更为强大，因为在容量极限之内它们能够对无噪模式实现完美分类，而 Hebb 规则即便在 $\Delta S = 0$ 时其 SNR（实指误差）也仍为较小但非零的值（比较图 4C 与图 S3 左）。此外，在存在噪声的情况下，它们的性能通常也优于更简单的 Hebb 读出。尽管目前尚缺乏对这些分类器的系统解析研究，但我们在一定参数范围内的数值模拟表明，这些线性分类器的行为与 Hebb 规则在定性上相似（图 S1–S3 与图 S4B）。特别是，所有这些分类器的误差都会随着 $N_C$ 的增大而饱和至一个有限值；并且在随机扩展中（而非结构化扩展中）存在一个使读出误差最小化的最优稀疏度水平。

Our results are consistent with recent compressed sensing and sparse coding theories (for a review, see Ganguli and Sompolinsky, 2012). While random projections of sparse signals are effective in compressing them into low dimensions, generating an appropriate expanded sparse code requires a nonlinear computation that incorporates information about the hidden structure of the compressed signals (e.g., the "dictionary" of their sparse basis vectors). Our Hebbian model for $J$ plus the subsequent threshold nonlinearity can be viewed as a simple, biologically plausible approximation to the more complex machine learning algorithms for sparse reconstruction (Ganguli and Sompolinsky, 2012; Rozell et al., 2008). To demonstrate the relation of our work to sparse coding in vision, we have applied our scheme to inputs taken from natural images. The stimulus layer of size $N_S = 256$ consists of neurons that code the analog pixel values of $16 \times 16$ whitened patches of natural images. Mapping of these inputs to a cortical layer of size $N_C = 5000$ was implemented using online Hebb learning rule for the synaptic matrix $J$ (Supplemental Information; also discussed later). It is interesting that imposing a high degree of sparseness yields Gabor-like cortical receptive fields (Figure S5), which is the hallmark of sparse coding theory of early vision (Field, 1994; Bell and Sejnowski, 1997). Thus, the combined effect of averaging the input stream using the Hebb learning and competition at the cortical layer imposed by sparseness results in a synaptic matrix that encodes the hidden clustered structure of natural image patches, with Gabor-like cluster centers (Saxe et al., 2011).

我们的结果与近期的压缩感知和稀疏编码理论相一致（综述见 Ganguli and Sompolinsky, 2012）。虽然对稀疏信号进行随机投影可以有效地将其压缩至低维空间，但要生成恰当的扩展稀疏编码，则需要一种非线性计算，以融入有关压缩信号隐含结构的信息（例如其稀疏基向量的“字典”）。我们针对 $J$ 的 Hebb 模型加上随后的阈值非线性，可以被视为面向稀疏重构的更复杂机器学习算法的一种简单且具生物学合理性的近似（Ganguli and Sompolinsky, 2012; Rozell et al., 2008）。为了展示我们的工作与视觉稀疏编码之间的联系，我们将该方案应用于取自自然图像的输入。规模为 $N_S = 256$ 的刺激层由编码 $16 \times 16$ 白化自然图像块模拟像素值的神经元构成。通过针对突触矩阵 $J$ 的在线 Hebb 学习规则（见补充材料；后文亦将讨论），将这些输入映射到规模为 $N_C = 5000$ 的皮层层。有趣的是，施加高度的稀疏性会产生类 Gabor（Gabor-like）皮层感受野（图 S5），这正是早期视觉稀疏编码理论的标志性特征（Field, 1994; Bell and Sejnowski, 1997）。因此，利用 Hebb 学习对输入流进行平均以及由稀疏性施加的皮层层竞争，这两者的综合效应生成了一个编码自然图像块隐含簇状结构、且簇中心呈类 Gabor 形态的突触矩阵（Saxe et al., 2011）。

#### Application to Biological Systems ｜ 在生物系统中的应用

Comparing our results to specific neuronal systems requires an estimate of several key parameters, such as the sparseness level of the cortical layer, $f$; the number of behaviorally relevant distinct stimuli or objects represented in the system, $P$; and the magnitude of variability or noise in their primary sensory representation, i.e., $\Delta S$. To provide a concrete plausible setting, we show in Figure 8 the case of $N_S = 10^3$ and $N_C = 0.5 \times 10^6$, an expansion that is roughly the same order of magnitude as in rodent olfactory system (where roughly $10^3$ glomeruli project to $10^6$ neurons in the piriform cortex) and in cerebellum (where a single Purkinje cell receives input from roughly $10^3$ mossy fibers via an expanded layer of 200,000 parallel fibers). For the number of distinct stimuli, we take the range $N_S \le P \le 10N_S$. Figure 8 shows that, for a moderate sparseness level $f = 0.1$, which might characterize the activity level in piriform cortex, the performance of the structured expansion is equal or even slightly worse than the random case (Figure 8, top). In contrast, in the case of $f = 0.01$, which is similar to that of the granular layer in cerebellum (Chadderton et al., 2004; Galliano et al., 2013), the structured projections are superior even for a number of distinct stimuli ten times larger than the size of the input layer (Figure 8, bottom). Additionally, for $f = 0.1$, our theory predicts that the benefit of expansion saturates at $N_C^{\text{sat}} \approx 10^4$, suggesting that the size of the piriform cortex serves other computational purposes than those considered here. In contrast, for $f = 0.01$, $N_C^{\text{sat}} \approx 2 \times 10^5$, which is consistent with the expansion in the cerebellum.

将我们的结果与具体的神经系统进行比较，需要估计若干关键参数，例如皮层层的稀疏度水平 $f$、系统中表征的具有行为相关性的不同刺激或物体的数量 $P$，以及初级感觉表征中变异性或噪声的幅度 $\Delta S$。为提供一个具体且合理的设定，我们在图 8 中展示了 $N_S = 10^3$ 和 $N_C = 0.5 \times 10^6$ 的情形，这一扩展规模与啮齿类嗅觉系统（约 $10^3$ 个嗅小球投射至梨状皮层约 $10^6$ 个神经元）和小脑（单个浦肯野细胞经由 200,000 根平行纤维构成的扩展层接收来自约 $10^3$ 根苔藓纤维的输入）大致处于同一数量级。对于不同刺激的数量，我们取范围 $N_S \le P \le 10N_S$。图 8 显示，对于中等稀疏度水平 $f = 0.1$（该水平可能表征梨状皮层的活动水平），结构化扩展的性能与随机情形相当，甚至略逊一筹（图 8，上行）。相反，在 $f = 0.01$ 的情形下——这与小脑颗粒层的稀疏度相似（Chadderton et al., 2004; Galliano et al., 2013）——即便不同刺激的数量达到输入层规模的十倍，结构化投影仍表现出明显优势（图 8，下行）。此外，对于 $f = 0.1$，我们的理论预测扩展的收益在 $N_C^{\text{sat}} \approx 10^4$ 处即达到饱和，这表明梨状皮层的庞大规模服务于本文所考虑之外的其他计算目的。相比之下，对于 $f = 0.01$，$N_C^{\text{sat}} \approx 2 \times 10^5$，这与小脑中的扩展规模高度吻合。

**Figure 8. Comparison of Readout Performance between Random Projections, at Left, and Structured Projections, at Right, When the Fraction of Active Neurons is** $f = 0.1$**, in the Top Row, and** $f = 0.01$**, in the Bottom Row**

Horizontal and vertical axes indicate the stimulus cluster size, $\Delta S$, and the number of clusters, $P$, respectively. The color scale shows the readout error. The sizes of the stimulus and cortical layers are fixed at $N_S = 1000$ and $N_C = 500{,}000$, respectively. Note that the difference between the two modes of projections is more manifest when the cortical activity is sparse (bottom).

**图 8. 当激活神经元比例为** $f = 0.1$**（上行）与** $f = 0.01$**（下行）时，随机投影（左）与结构化投影（右）的读出性能比较**

横轴与纵轴分别表示刺激簇大小 $\Delta S$ 与簇数量 $P$。颜色标尺表示读出误差。刺激层与皮层层的规模分别固定为 $N_S = 1000$ 和 $N_C = 500{,}000$。注意当皮层活动稀疏时（下行），两种投影模式之间的差异更加显著。

Analyzing the projections from the glomeruli in the antenna lobe to the Kenyon cells in the mushroom body of the fly, Caron et al. (2013) concluded that the observed connectivity is indistinguishable from a random 0,1 matrix. It should be noted, however, that our structured projections may be built from a random 0,1 connectivity by appropriate modification of the magnitude of the nonsynaptic efficacies. Thus, a definitive test of the random versus structured scenarios must require data not only about connectivity but also about the synaptic strengths. An alternative experimental test is to measure intracellularly the distribution of the net synaptic potentials induced by a set of natural stimuli. In the case of structured projections, this distribution should be bimodal, with the firing threshold in between the two modes, separating the preferred from the null stimuli for each neuron.

通过分析果蝇触角叶嗅小球至蘑菇体肯扬细胞的投射，Caron 等人（2013）得出结论：观测到的连接性与随机 0,1 矩阵无法区分。然而应当指出，我们的结构化投影可以通过对非突触效能（原文作 nonsynaptic efficacies，应指非零突触效能）的幅度进行适当调节，从随机 0,1 连接性构建而来。因此，要对随机方案与结构化方案作出决定性检验，不仅需要关于连接性的数据，还需要关于突触强度的数据。另一种实验检验方法是采用细胞内记录测量一组自然刺激诱发的净突触电位分布。在结构化投影情形下，该分布应当呈双峰形态，且发放阈值位于两个峰之间，从而将每个神经元的偏好刺激与空刺激分隔开来。

Our model of structured projections (Equation 8) associates each stimulus cluster with a random sparse cortical pattern, raising the question of what might be the biological mechanism of this allocation process. One possible scenario is that, throughout learning or development, noise is injected to the cortical layer during stimulus presentation, resulting in random cortical activation patterns. A Hebbian plasticity will then associate these cortical patterns with the corresponding stimulus inputs. The notion that noise is injected to cortical neuronal responses during learning, presumably by basal ganglia structures, has gathered support from recent experiments in birdsong learning and motor association learning in primates (Ölveczky et al., 2005; Sheth et al., 2011). It is argued that this variability enhances exploratory behavior, which benefits reinforcement-like learning. Our results suggest that, in addition to this role, enhanced variability during learning is beneficial as an effective mechanism for forming associations between inputs and randomized cortical patterns. A recent theory proposes that the hippocampus plays a central role in the process of allocations of neurons in cortex to form new "concepts" (Valiant, 2012). Alternatively, the feed-forward connections may start initially as random projections and generate initial cortical representations, which are then subjected to online Hebbian modifications (see Supplemental Information). This scheme, which combines elements from our two models of $J$, results in a performance that is intermediate between the random and structured models studied earlier (see Figure S5). An alternative hybrid architecture is a combination of feed-forward random projections with Hebbian recurrent connectivity in the cortex. Thus, a fuller understanding of the computational principles of cortical sensory transformations will require extending our architecture to include both recurrent and feedback connections.

我们的结构化投影模型（方程 8）将每个刺激簇与一个随机稀疏皮层模式相关联，这引出了一个问题：这种分配过程的生物学机制可能是什么？一种可能的情景是，在整个学习或发育过程中，刺激呈现期间有噪声被注入到皮层层，从而产生随机的皮层激活模式。随后，Hebb 可塑性会将这些皮层模式与相应的刺激输入关联起来。在学习过程中有噪声注入皮层神经元响应（推测由基底节结构介导）的观点，已得到近期鸟鸣学习以及灵长类运动关联学习实验的支持（Ölveczky et al., 2005; Sheth et al., 2011）。有观点认为，这种变异性增强了探索行为，从而有利于类强化学习。我们的结果表明，除了这一作用之外，学习期间增强的变异性还作为一种有效机制，有助于在输入与随机化皮层模式之间建立关联。近期一项理论提出，海马体在皮层神经元分配以形成新“概念”的过程中发挥着核心作用（Valiant, 2012）。作为另一种可能，前馈连接最初可以作为随机投影起始并生成初始皮层表征，随后再接受在线 Hebb 修饰（见补充材料）。这种结合了我们两种 $J$ 模型要素的方案，所产生的性能介于前文研究的随机模型与结构化模型之间（见图 S5）。另一种混合架构则是将前馈随机投影与皮层内的 Hebb 循环连接相结合。因此，要更全面地理解皮层感觉变换的计算原理，还需要将我们的架构扩展至同时包含循环连接与反馈连接。

### EXPERIMENTAL PROCEDURES ｜ 实验方法

#### Numerical Simulations ｜ 数值模拟

##### Stimulus and Cortical Clusters ｜ 刺激簇与皮层簇

Central patterns of each cluster, $\bar{S}^m$, in the stimulus layer are generated as arrays of $N_S$ $\{0,1\}$ bits i.i.d. with equal probabilities. To generate other members of a cluster—say, $S^m$—the value of each element of $\bar{S}^m$ is independently flipped (zero to one or one to zero) with probability $\Delta S/2$. This guarantees that the cluster size is $\Delta S$.

刺激层中每个簇的中心模式 $\bar{S}^m$ 是由 $N_S$ 个等概率独立同分布（i.i.d.）的 $\{0,1\}$ 比特组成的数组。为了生成簇中的其他成员（例如 $S^m$），$\bar{S}^m$ 中每个元素的取值以概率 $\Delta S/2$ 独立翻转（从 0 变为 1 或从 1 变为 0）。这保证了刺激簇的大小为 $\Delta S$。

Cortical responses for each stimulus pattern—say, $S^m$—are calculated by evaluating the weighted sums $h_j^m = \sum_{i=1}^{N_S} J_{ji}(S_i^m - 1/2)$ for each cortical neuron $j$. Note that the offset $-1/2$ (which can be incorporated in the definition of the neuron's threshold) enhances the $SNR$ of the cortical neurons. The cortical pattern is obtained as $C_j^m = \Theta(h_j^m - T)$, where $\Theta(\cdot)$ denotes the Heaviside step function. The threshold $T$ is set so that a fraction $f$ of all $PN_C$ realizations of $h_j^m$ are larger than $T$. In order to calculate the cortical cluster sizes $\Delta S$ and $\Delta C$, one representative typical pattern is generated from each of the $P$ clusters, and the values are averaged over the $P$ clusters. The numerical results appear as filled circles in Figures 2, 3, 5, and 6.

每个刺激模式（例如 $S^m$）对应的皮层响应，是通过对每个皮层神经元 $j$ 计算加权和 $h_j^m = \sum_{i=1}^{N_S} J_{ji}(S_i^m - 1/2)$ 得到的。注意，偏移量 $-1/2$（可以并入神经元阈值的定义中）提高了皮层神经元的信噪比（$SNR$）。皮层模式由 $C_j^m = \Theta(h_j^m - T)$ 得到，其中 $\Theta(\cdot)$ 表示亥维赛阶跃函数（Heaviside step function）。阈值 $T$ 的设定使得在 $h_j^m$ 的全部 $PN_C$ 次实现中，有比例为 $f$ 的取值大于 $T$。为了计算皮层簇大小 $\Delta S$ 和 $\Delta C$，从 $P$ 个簇的每一个中各生成一个具有代表性的典型模式，并将所得结果在 $P$ 个簇上取平均。这些数值模拟结果在图 2、图 3、图 5 和图 6 中以实心圆表示。

##### Linear Readouts ｜ 线性读出

The synaptic weights of the Hebbian readout are obtained according to Equation 4. In addition, we studied the performance of alternative linear readouts (see Supplemental Experimental Procedures). In all cases, the readout error is calculated as:

赫布读出（Hebbian readout）的突触权重根据公式 4 获得。此外，我们还研究了其他线性读出的性能（见《补充实验方法》）。在所有情况下，读出误差均按如下公式计算：

$$
\varepsilon = \left\langle \left| L^m - \operatorname{sign}\!\left( \sum_{j=1}^{N_C} W_j (C_j^m - f) \right) \right| \right\rangle \Big/ 2.
$$

The average is over $P$ cortical pattern/label pairs $(C^m, L^m)$, with one representative typical pattern from each cluster. In Figures 4, 7, and S1–S7, the readout error averaged over 400 different realizations of the readout is shown, each with its own randomly chosen labeling of the clusters.

上述平均是在 $P$ 组皮层模式/标签对 $(C^m, L^m)$ 上进行的，其中每个簇各取一个具有代表性的典型模式。图 4、图 7 以及图 S1–S7 展示的是对 400 次不同读出实现取平均后的读出误差，每次实现都采用各自随机选取的簇标签分配。

#### Analytical Calculations ｜ 解析计算

All analytical results are derived in the limit of large $N_S$, $N_C$, and $P$, while $\alpha_S = P/N_S$ and $\alpha_C = P/N_C$ are finite. We also assume that $N_C f \gg 1$. Central limit theorem implies that the input potentials to cortical neurons, as well as to the readout neuron, are Gaussian. The first-order and second-order statistics is readily calculated from the statistics of the input patterns and synaptic weights.

所有解析结果均在 $N_S$、$N_C$ 和 $P$ 趋于无穷大的极限下推导得出，同时保持 $\alpha_S = P/N_S$ 与 $\alpha_C = P/N_C$ 为有限值。我们还假设 $N_C f \gg 1$。中心极限定理意味着，输入到皮层神经元以及读出神经元的输入电位均服从高斯分布。其一阶与二阶统计量可直接由输入模式和突触权重的统计性质计算得到。

##### Size of Cortical Clusters ｜ 皮层簇的大小

The cortical cluster size can be formulated as:

皮层簇的大小可以表述为：

$$
\begin{aligned}
\Delta C &= \frac{\sum_{j=1}^{N_C} \left( \operatorname{Pr}(C_j^m = 1, \bar{C}_j^m = 0) + \operatorname{Pr}(C_j^m = 0, \bar{C}_j^m = 1) \right)}{2 N_C f (1 - f)} \\
&= \frac{\operatorname{Pr}(C_j^m = 0, \bar{C}_j^m = 1)}{f (1 - f)}.
\end{aligned} \tag{11}
$$

The net input received by $j$ th cortical neuron from $m$ th stimulus cluster center is $\bar{h}_j^m = \sum_{i=1}^{N_S} J_{ji}(\bar{S}_i^m - 1/2)$. Similarly, the net input in response to a typical member of $m$ th cluster is $h_j^m = \sum_{i=1}^{N_S} J_{ji}(S_i^m - 1/2)$. The joint probability in Equation 11 can be written as $\operatorname{Pr}(h_j^m < T, \bar{h}_j^m > T)$. In the case of random projections, both $\bar{h}_j^m$ and $h_j^m$ have zero mean and unite variance, and their covariance is $\langle \bar{h}_j^m h_j^m \rangle = (1 - \Delta S)$. Therefore, the size of cortical clusters is:

第 $j$ 个皮层神经元从第 $m$ 个刺激簇中心接收到的净输入为 $\bar{h}_j^m = \sum_{i=1}^{N_S} J_{ji}(\bar{S}_i^m - 1/2)$。类似地，响应于第 $m$ 个簇中某个典型成员的净输入为 $h_j^m = \sum_{i=1}^{N_S} J_{ji}(S_i^m - 1/2)$。公式 11 中的联合概率可以写作 $\operatorname{Pr}(h_j^m < T, \bar{h}_j^m > T)$。在随机投射的情形下，$\bar{h}_j^m$ 与 $h_j^m$ 均具有零均值和单位方差，且它们的协方差为 $\langle \bar{h}_j^m h_j^m \rangle = (1 - \Delta S)$。因此，皮层簇的大小为：

$$
\Delta C = \frac{1}{f(1 - f)} \int_{T}^{\infty} dh \, \frac{\exp\!\left(-\dfrac{h^2}{2}\right)}{\sqrt{2\pi}} H\!\left(\frac{(1 - \Delta S)h - T}{\sqrt{\Delta S(2 - \Delta S)}}\right). \tag{12}
$$

Threshold $T$, which imposes sparseness, is obtained from the condition $f = H(T)$, where $H(x) = \int_x^\infty dx \, \exp(-x^2/2)/\sqrt{2\pi}$. The aforementioned exact form of $\Delta C$ is illustrated as solid curves in Figures 2B and 2C, while Equation 1 is its approximation in the limit of small $\Delta S$ and small $f$.

用于施加稀疏度的阈值 $T$ 由条件 $f = H(T)$ 确定，其中 $H(x) = \int_x^\infty dx \, \exp(-x^2/2)/\sqrt{2\pi}$。上述 $\Delta C$ 的精确形式在图 2B 和图 2C 中以实线曲线示出，而公式 1 则是其在小 $\Delta S$ 和小 $f$ 极限下的近似。

In the case of structured projections, the means of net inputs are $\langle \bar{h}_j^m \rangle = (R_j^m - f)$ and $\langle h_j^m \rangle = (R_j^m - f)(1 - \Delta S)$, respectively; their variance is $\sigma^2 = \alpha_S f(1 - f)$; and their covariance is $(1 - \Delta S)\sigma^2$. Therefore, the size of cortical clusters is:

在结构化投射的情形下，净输入的均值分别为 $\langle \bar{h}_j^m \rangle = (R_j^m - f)$ 和 $\langle h_j^m \rangle = (R_j^m - f)(1 - \Delta S)$；它们的方差为 $\sigma^2 = \alpha_S f(1 - f)$；协方差为 $(1 - \Delta S)\sigma^2$。因此，皮层簇的大小为：

$$
\begin{aligned}
\Delta C &= \int_{T_0}^{\infty} dh \, \frac{f \exp\!\left(-\dfrac{(h - (1 - f))^2}{2\sigma^2}\right) + (1 - f) \exp\!\left(-\dfrac{(h + f)^2}{2\sigma^2}\right)}{\sqrt{2\pi}\sigma f(1 - f)} \\
&\quad \times H\!\left(\frac{(1 - \Delta S)h - T}{\sqrt{\Delta S(2 - \Delta S)}\sigma}\right),
\end{aligned} \tag{13}
$$

where $T_0$ and $T$ are the threshold values in the case of responding to central and typical patterns, respectively. They are obtained from the condition of maintaining sparseness $f$ in the cortical layer:

其中 $T_0$ 和 $T$ 分别是响应于中心模式和典型模式时的阈值。它们由在皮层中维持稀疏度 $f$ 的条件确定：

$$
f = (1 - f) H\!\left(\frac{T + f(1 - \Delta S)}{\sigma}\right) + f H\!\left(\frac{T - (1 - f)(1 - \Delta S)}{\sigma}\right). \tag{14}
$$

Note that $T_0$ is obtained by setting $\Delta S = 0$ in the aforementioned condition. The exact form of $\Delta C$ is illustrated as solid curves in Figures 5A and 5B, while Equation 9 is its approximation in the limit of small $f$ and finite $\Delta S$.

注意，$T_0$ 是通过在上述条件中令 $\Delta S = 0$ 得到的。$\Delta C$ 的精确形式在图 5A 和图 5B 中以实线曲线示出，而公式 9 是其在小 $f$ 且有限 $\Delta S$ 极限下的近似。

##### Amplitude of Excess Overlap ｜ 过剩重叠的幅度

*Random Projections.* We define the overlap between a pair of cortical clusters as $r^{m,n} = \sum_{j=1}^{N_C} (\bar{C}_j^m - f)(\bar{C}_j^n - f)/N_C$, $m \neq n$. Its average over $J$ is zero. Its variance can be written as in Equation 2 with:

*随机投射。* 我们将一对皮层簇之间的重叠定义为 $r^{m,n} = \sum_{j=1}^{N_C} (\bar{C}_j^m - f)(\bar{C}_j^n - f)/N_C$（$m \neq n$）。它在 $J$ 上的平均值为零，其方差可以如公式 2 那样写出，其中：

$$
\begin{aligned}
Q^2 &= \frac{N_S}{(N_C P f(1 - f))^2} \times \sum_{j=1}^{N_C} \sum_{j'=1,\, j \neq j'}^{N_C} \sum_{m=1}^{P} \sum_{n=1,\, n \neq m}^{P} \Big\langle (\bar{C}_j^m - f) \\
&\quad \times (\bar{C}_j^n - f)(\bar{C}_{j'}^m - f)(\bar{C}_{j'}^n - f) \Big\rangle.
\end{aligned} \tag{15}
$$

The averaging is over stimulus patterns $(\bar{S}^m, \bar{S}^n)$ and also the feed-forward synaptic weights $J$, from which the cortical patterns $(\bar{C}^m, \bar{C}^n)$ originate. Note that the terms $j = j'$ contribute as $1/N_C$, which is the random overlap contribution to Equation 2; hence, they are not included in Equation 15. Thus, if the patterns $\bar{C}^m$ were independent random states, $Q = 0$. Nonzero $Q$ reflects the correlations induced to the cortical patterns by the filtering of the random input states through the same projection matrix $J$. The averaging yields the following expression for amplitude of excess overlap:

该平均是在刺激模式 $(\bar{S}^m, \bar{S}^n)$ 以及前馈突触权重 $J$ 上进行的，皮层模式 $(\bar{C}^m, \bar{C}^n)$ 即由此产生。注意，$j = j'$ 项的贡献为 $1/N_C$，这正是公式 2 中的随机重叠贡献；因此这些项未包含在公式 15 中。由此可见，如果模式 $\bar{C}^m$ 是相互独立的随机状态，则 $Q = 0$。非零的 $Q$ 反映了随机输入状态经由同一投射矩阵 $J$ 滤波后在皮层模式中所诱发的相关性。上述平均给出了过剩重叠幅度的如下表达式：

$$
Q = \frac{\exp(-T^2)}{2\pi f(1 - f)}. \tag{16}
$$

This exact form of $Q$ is illustrated as solid curves in Figure 3C, while Equation 3 is its approximation in the limit of small $f$.

$Q$ 的这一精确形式在图 3C 中以实线曲线示出，而公式 3 是其在小 $f$ 极限下的近似。

*Structured Projections.* In the case of the structured synapses and $\Delta S > 0$, the definition of the overlap between clusters must take into account the different statistics of cortical patterns $C^m$ induced by noisy inputs $S^m$, in addition to cluster centers $\bar{C}^m$, which appear in the expression of the readout synapses $W$ (Equation 4). Thus, the relevant definition of overlap between a pair of cortical clusters is $r^{m,n} = \sum_{j=1}^{N_C} (\bar{C}_j^m - f)(C_j^n - f)/N_C$, $m \neq n$, yielding

*结构化投射。* 在结构化突触且 $\Delta S > 0$ 的情形下，簇间重叠的定义除了需要考虑出现在读出突触 $W$ 表达式（公式 4）中的簇中心 $\bar{C}^m$ 之外，还必须考虑由含噪声输入 $S^m$ 所诱发的皮层模式 $C^m$ 的不同统计性质。因此，一对皮层簇之间重叠的相关定义为 $r^{m,n} = \sum_{j=1}^{N_C} (\bar{C}_j^m - f)(C_j^n - f)/N_C$（$m \neq n$），由此可得：

$$
\begin{aligned}
Q^2 &= \frac{N_S}{(N_C P f(1 - f))^2} \times \sum_{j=1}^{N_C} \sum_{j'=1,\, j \neq j'}^{N_C} \sum_{m=1}^{P} \sum_{n=1,\, n \neq m}^{P} \Big\langle (\bar{C}_j^m - f) \\
&\quad \times (C_j^n - f)(\bar{C}_{j'}^m - f)(C_{j'}^n - f) \Big\rangle.
\end{aligned} \tag{17}
$$

Note that here, even in the case of $\Delta S = 0$, $Q^2$ is nonzero. The reason is that, although the cortical states $R^m$ that appear in $J$ (Equation 8) are uncorrelated, the actual cluster centers $\bar{C}^m$ are correlated as they are affected by all random states $R^m$, through filtering of the random stimulus patterns through the same projection matrix $J$. The averaging in Equation 17 is performed over stimulus patterns $(\bar{S}^m, \bar{S}^n)$, the random states $(R^m, R^n)$ incorporated in the feed-forward synaptic weights $J$, and stimulus patterns $(S^m, S^n)$ from which the cortical patterns $(C^m, C^n)$ originate. In the case of $\Delta S = 0$, the averaging yields:

注意，在此情形下，即使当 $\Delta S = 0$ 时，$Q^2$ 也是非零的。原因在于，尽管出现在 $J$（公式 8）中的皮层状态 $R^m$ 彼此不相关，但实际的簇中心 $\bar{C}^m$ 会通过随机刺激模式经由同一投射矩阵 $J$ 的滤波而受到所有随机状态 $R^m$ 的影响，因而彼此相关。公式 17 中的平均是在刺激模式 $(\bar{S}^m, \bar{S}^n)$、嵌入在前馈突触权重 $J$ 中的随机状态 $(R^m, R^n)$ 以及产生皮层模式 $(C^m, C^n)$ 的刺激模式 $(S^m, S^n)$ 上进行的。当 $\Delta S = 0$ 时，该平均给出：

$$
Q = A \sqrt{\alpha_S A^2 + (\alpha_S A + 2B)^2}, \tag{18}
$$

where $A$ and $B$ are given as:

其中 $A$ 和 $B$ 由下式给出：

$$
\begin{aligned}
A &= \frac{f \exp\!\left(-\dfrac{(T_0 - (1 - f))^2}{2\alpha_S f(1 - f)}\right) + (1 - f) \exp\!\left(-\dfrac{(T_0 + f)^2}{2\alpha_S f(1 - f)}\right)}{\sqrt{2\pi \alpha_S f(1 - f)}} \\
B &= H\!\left(\frac{T_0 - (1 - f)}{\sqrt{\alpha_S f(1 - f)}}\right) - H\!\left(\frac{T_0 + f}{\sqrt{\alpha_S f(1 - f)}}\right)
\end{aligned}. \tag{19}
$$

The exact form of $Q$ (Equation 18) is illustrated as solid curves in Figure 6, while Equation 10 is its approximation in the limit of small $f$.

$Q$ 的精确形式（公式 18）在图 6 中以实线曲线示出，而公式 10 是其在小 $f$ 极限下的近似。

##### Readout Error ｜ 读出误差

The net input to the readout neuron in response to a pattern belonging to cluster $m$ is $g^m = \sum_{j=1}^{N_C} W_j (C_j^m - f)$. If $g^m > 0$, the readout classifies the pattern as belonging to class $1$, and otherwise belonging to class $-1$. Conditioned on the class label, the net input $g^m$ has a mean:

响应于属于簇 $m$ 的某个模式时，读出神经元接收到的净输入为 $g^m = \sum_{j=1}^{N_C} W_j (C_j^m - f)$。若 $g^m > 0$，则读出将该模式分类为类别 $1$，否则分类为类别 $-1$。在给定类别标签的条件下，净输入 $g^m$ 的均值为：

$$
\begin{aligned}
\langle g^m \rangle &= \left\langle \sum_{j=1}^{N_C} W_j (C_j^m - f) \right\rangle = \left\langle \sum_{j=1}^{N_C} \sum_{n=1}^{P} (\bar{C}_j^n - f)(C_j^m - f) L^n \right\rangle \\
&= N_C f(1 - f)(1 - \Delta C) L^m.
\end{aligned} \tag{20}
$$

The averaging is over all $P$ cluster center/label pairs $(\bar{C}^n, L^n)$. With a similar averaging, the variance of the synaptic input to the readout is:

上述平均是在全部 $P$ 组簇中心/标签对 $(\bar{C}^n, L^n)$ 上进行的。采用类似的平均方法，读出神经元突触输入的方差为：

$$
\sigma_g^2 = \left\langle (g^m)^2 \right\rangle - \langle g^m \rangle^2 \approx N_C P f^2 (1 - f)^2 + N_C^2 P f^2 (1 - f)^2 Q^2 / N_S. \tag{21}
$$

The first term in the aforementioned equation arises from random overlaps between cortical patterns, and the second term arises from excess overlaps; hence, it contains $Q^2$. Assuming that the synaptic input to the readout neuron obeys a normal distribution, the probability of misclassification of pattern $S^m$ is $\varepsilon = H(L^m \langle g^m \rangle / \sigma_g)$. The error $\varepsilon$ calculated in this way appears as solid curves in Figures 4 and 7 and the panels of Figure 8. In analogy with ideal observer theory, the square of the argument of $H$ represents the $SNR$ of the system.

上述公式中的第一项源于皮层模式之间的随机重叠，第二项源于过剩重叠，因此包含 $Q^2$。假设读出神经元的突触输入服从正态分布，则模式 $S^m$ 被错误分类的概率为 $\varepsilon = H(L^m \langle g^m \rangle / \sigma_g)$。按此方式计算得到的误差 $\varepsilon$ 在图 4、图 7 以及图 8 的各子图中以实线曲线示出。与理想观察者理论（ideal observer theory）相类比，$H$ 的自变量的平方代表系统的信噪比（$SNR$）。

### SUPPLEMENTAL INFORMATION ｜ 补充信息

Supplemental Information includes Supplemental Experimental Procedures and eight figures and can be found with this article online at [http://dx.doi.org/10.1016/j.neuron.2014.07.035](http://dx.doi.org/10.1016/j.neuron.2014.07.035).

补充信息包含《补充实验方法》以及八幅附图，可在本文在线版本处查阅：[http://dx.doi.org/10.1016/j.neuron.2014.07.035。](http://dx.doi.org/10.1016/j.neuron.2014.07.035%E3%80%82)

### ACKNOWLEDGMENTS ｜ 致谢

We acknowledge grants from the Gatsby Charitable Foundation, the Max Planck Hebrew University Center, the NIH, and the Human Frontier Science Program (Project RGP0015/2013). We thank an anonymous reviewer for his helpful comments.

我们感谢盖茨比慈善基金会（Gatsby Charitable Foundation）、马普-希伯来大学中心（Max Planck Hebrew University Center）、美国国立卫生研究院（NIH）以及人类前沿科学计划（Human Frontier Science Program，项目编号 RGP0015/2013）的资助。我们感谢一位匿名审稿人提出的宝贵意见。

Accepted: July 25, 2014

Published: August 21, 2014

接收日期：2014 年 7 月 25 日

发表日期：2014 年 8 月 21 日
