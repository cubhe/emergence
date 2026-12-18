# G18｜Gardner-Medwin & Barlow 2001｜The Limits of Counting Accuracy in Distributed Neural Representations｜分布式神经表征中计数精度的极限

> Notion 原页：https://www.notion.so/43951f3253a98166ba50ec4630f2d071

> 🧭 **分布式神经表征明明能用** $Z$ **个神经元无歧义编码** $2^Z$ **个事件，为何在同时统计这些事件的发生频率时，50% Fisher 统计效率下可计数的事件数却少于神经元数** $Z$**，且在 Hebbian 内部支持模型下仅为突触数** $Z^2$ **的** $0.1\text{–}0.25$**？**  Why can a distributed neural representation of $Z$ binary cells unambiguously distinguish up to $2^Z$ events, yet fail to count more than fewer than $Z$ events (presynaptic model) or $0.1\text{–}0.25\,Z^2$ events (Hebbian model) simultaneously at 50% Fisher statistical efficiency?

- **英文原始标题 · 期刊/年份**：The Limits of Counting Accuracy in Distributed Neural Representations · *Neural Computation*, 13(3): 477–504 (2001)
- **中文翻译标题**：分布式神经表征中计数精度的极限
- **作者**：A. R. Gardner-Medwin（Department of Physiology, University College London），H. B. Barlow（Physiological Laboratory, University of Cambridge）
- **原始链接**：[MIT Press / PubMed (PMID: 11244552)](https://pubmed.ncbi.nlm.nih.gov/11244552/)
- **DOI / PMID**：`DOI: 10.1162/089976601300014420` · `PMID: 11244552`
- **形式与原文 PDF 状态**：28 页 *Neural Computation* 原刊全文已完整核验并逐页精读（本地存档：`SMT-emergence-papers/originals/G18-gardner-medwin-barlow-2001-counting-accuracy.pdf`；Communicated by David Field，Received July 28, 1999; accepted June 14, 2000）。正文所有公式号（Eqs. 1.1–4.4）、表（Tables 1–2）与图（Figs. 1–6）均已对照原刊精确核对。
- **全文中英双语对照**：本页末尾已附原文完整左英右中双栏对照（Abstract、§§1–7、Tables 1–2、Figs. 1–6 与全部公式 Eqs. 1.1–4.4，直接排版于 Notion 页内，未额外制作 PDF）。
**专题导航**　[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md)　·　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[G｜预测等价性、冗余显性化与抽象涌现的数学理论](README.md)

> 📎 *pdf: `G18-gardner-medwin-barlow-2001-counting-accuracy-bilingual.pdf`* — 中英双语精读 · Bilingual reading guide (11 pp.) （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper (28 pp.)</summary>

> 📎 *pdf: `G18-gardner-medwin-barlow-2001-counting-accuracy.pdf`* — The Limits of Counting Accuracy in Distributed Neural Representations （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

**1. Research Question / 研究问题**　pp. 477–481, Sections 1–2, Table 1

Higher animals survive by learning local, transient, stochastic statistical associations in their environment—comparing the observed frequency of a joint occurrence against the frequency expected from its separate constituents. Any such associative learning therefore presupposes *counting*: forming a quantitative measure of how many times a discrete event $E_c$ has occurred during a counting epoch. If an event has a *direct representation* (at least one cell active in one-to-one correspondence with $E_c$, Table 1, p. 479), counting is physiologically trivial. Yet neural systems widely employ *distributed representations*, where $Z$ binary cells can unambiguously distinguish up to $2^Z$ patterns, and compact codes require only $Z \approx \log_2 N$ cells for $N$ events (illustrated by the 7-bit ASCII code for 127 characters in Section 2, pp. 481–482). Gardner-Medwin and Barlow pose the foundational question: **how severely does overlap in distributed representations inflate the variance of event-frequency estimates, how does this degrade Fisher's statistical efficiency of learning, and what structural principles allow distributed neural networks to sustain high counting accuracy?**

高等动物依赖学习环境中的局部、瞬态、随机统计关联来提升预测精度——这要求将联合事件的实际发生频率与由其组成成分预测的独立频率加以比较。因此，一切关联学习都以*计数*（counting）为先决条件：在给定计数周期内定量估计离散事件 $E_c$ 发生的次数。若事件拥有*直接表征*（direct representation，即至少存在一个与 $E_c$ 一一对应发放的神经元，Table 1，第 479 页），计数在生理上轻而易举。然而神经系统广泛采用*分布式表征*（distributed representation），$Z$ 个二值细胞可无歧义区分多达 $2^Z$ 个模式，紧凑编码区分 $N$ 个事件仅需 $Z \approx \log_2 N$ 个细胞（第 2 节以 7 比特 ASCII 码编码 127 个字符为例，第 481–482 页）。Gardner-Medwin 与 Barlow 提出奠基性问题：**分布式表征中的重叠究竟会在多大程度上放大事件频率估计的方差、拉低学习的 Fisher 统计效率？又需要遵循哪些表征与架构原则才能维持高计数精度？**

**2. Intuition / 核心直觉**　pp. 478–482, Sections 1.1 & 2

In a distributed representation, every cell active in target event $E_c$ also participates in other interfering events $E_j$ ($j \neq c$). Using the 7-bit ASCII analogy (Section 2, pp. 481–482), 7 bit-usage totals simply cannot solve an underdetermined system for 127 individual letter counts. Even when the neural algorithm accurately subtracts the *expected* mean interference from overlapping events—making the count estimator $\hat m_c$ strictly unbiased—two irreducible stochastic fluctuations remain: (i) the trial-to-trial Poisson variability of the interfering event counts $\{m_j\}$, and (ii) the random realization of overlaps $\{U_{jc}\}$ across patterns unless the system adapts to fixed overlaps. Because this internal algorithmic variance $V$ adds independently to the environmental Poisson sampling variance $\mu$, it directly shrinks Fisher's statistical efficiency $e = \mu / (\mu + V)$ (Eq. 1.2, p. 481). If $V > \mu$ ($e < 50\%$), the animal needs more than twice as much experience to learn reliably. Hence **representing an event unambiguously is exponentially easier than counting it statistically efficiently**.

在分布式表征中，目标事件 $E_c$ 激活的每一个细胞同时参与其他干扰事件 $E_j$（$j \neq c$）。正如第 2 节的 7 比特 ASCII 码类比（第 481–482 页）：仅凭 7 个比特的总使用次数，显然无法精确反解出 127 个字符各自的出现次数。即便神经算法能够精确扣除重叠事件带来的*平均*干扰，使计数估计量 $\hat m_c$ 严格无偏，仍有两类不可消除的随机涨落残存：（i）干扰事件真实计数 $\{m_j\}$ 围绕其期望的泊松样本起伏；（ii）各事件表征之间随机重叠量 $\{U_{jc}\}$ 的不确定性（除非神经系统能针对固定的重叠结构完成适应）。由于算法引入的内部方差 $V$ 与环境的固有泊松方差 $\mu$ 相互独立并直接叠加，Fisher 统计效率被压低至 $e = \mu/(\mu+V)$（Eq. 1.2，第 481 页）。一旦 $V > \mu$（$e < 50\%$），生物体就需要两倍以上的经验样本才能达到同样可靠的学习效果。因此，**无歧义地表征事件与以高统计效率对事件计数之间存在指数级鸿沟**。

**3. Mathematical Framework / 数学框架**　pp. 480–483, Sections 1.1 & 3, Table 2

Consider a network of $Z$ binary cells encoding $N$ distinct events $\{E_1, \dots, E_N\}$ by independent random binary patterns $\{P_1, \dots, P_N\}$, where $P_i = (x_{i1}, \dots, x_{iZ}) \in \{0,1\}^Z$ has exactly $W_i$ active cells and activity ratio $\alpha_i = W_i/Z$ (Table 2, p. 481; Section 3, p. 482). The overlap between $P_i$ and $P_j$ is the hypergeometric random variable $U_{ij} = \sum_{k=1}^Z x_{ik} x_{jk}$. Over a counting epoch, actual event counts $\{m_i\}$ are independent Poisson variables with expectations $\{\mu_i\}$, total count $M = \sum_i m_i$, and weighted mean activity ratio (Eq. 3.1, p. 483):

$$
\bar{\alpha} = \frac{\sum_i m_i \alpha_i}{M}
$$

An unbiased counting algorithm introduces internal variance $V$ on top of intrinsic Poisson variance $\mu$. Defining **relative variance** $\rho = V/\mu$ (Eq. 1.1, p. 480), **Fisher's statistical efficiency** (Fisher, 1925) is the effective fraction of the sample utilized (Eq. 1.2, p. 481):

$$
\rho = \frac{V}{\mu}, \qquad e = \frac{\mu}{\mu + V} = (1 + \rho)^{-1}
$$

Crucially, for both neural models analyzed under uniform activity ratios, $\rho$ factorizes into a network-geometry factor and a universal **interference ratio** $\Phi_c$ (Eq. 4.2, p. 489):

$$
\Phi_c = \frac{\mu_I}{\mu_c}\,\big[\times(1 + \bar{\mu}_i)\big], \qquad \mu_I = \sum_{j \neq c} \mu_j, \qquad \bar{\mu}_i = \frac{\sum_{j \neq c} \mu_j^2}{\mu_I}
$$

where the bracketed factor $[\times(1+\bar{\mu}_i)]$ captures unadapted overlap variance and drops out if the network adapts to fixed overlaps $\{U_{jc}\}$ or if interfering events rarely repeat ($\bar{\mu}_i \ll 1$).

考虑由 $Z$ 个二值细胞组成的网络，用相互独立的随机二值模式 $\{P_1,\dots,P_N\}$ 表征 $N$ 个离散事件 $\{E_1,\dots,E_N\}$，其中 $P_i = (x_{i1},\dots,x_{iZ}) \in \{0,1\}^Z$ 恰好包含 $W_i$ 个激活细胞，激活率为 $\alpha_i = W_i/Z$（Table 2，第 481 页；第 3 节，第 482 页）。两模式的重叠 $U_{ij} = \sum_{k=1}^Z x_{ik} x_{jk}$ 服从超几何分布。在一个计数周期内，事件真实次数 $\{m_i\}$ 为期望 $\{\mu_i\}$ 的独立泊松变量，总次数 $M = \sum_i m_i$，平均激活率由 Eq. (3.1) 给出。无偏计数算法在固有泊松方差 $\mu$ 之上叠加内部方差 $V$，定义**相对方差** $\rho = V/\mu$（Eq. 1.1），**Fisher 统计效率**为 $e = \mu/(\mu+V) = (1+\rho)^{-1}$（Eq. 1.2）。核心发现是：在等激活率情形下，两类神经模型的 $\rho$ 均可精确因式分解为「网络架构因子 × 普适**干扰比** $\Phi_c$」（Eq. 4.2，第 489 页），其中方括号项 $[\times(1+\bar\mu_i)]$ 对应未适应固定重叠时的重叠不确定性，若系统能适应固定重叠 $\{U_{jc}\}$ 或干扰事件很少重复（$\bar\mu_i \ll 1$）则该项消失。

**4. Methodology / 研究方法**　pp. 483–488, 490–492, Sections 3.1–3.2 & 4, Figs. 1–2, 4

To ground the statistical bounds in biologically plausible hardware, the authors formulate and analytically solve **two concrete neural counting models** (and validate both with LABVIEW Monte Carlo simulations, Fig. 4, pp. 490–492):

1. **The Projection Model (Presynaptic Modification, Section 3.1, Fig. 1, p. 483)**: All $Z$ cells project to a single accumulator neuron $X$ via $Z$ synapses whose efficacies grow proportionally to presynaptic usage ($\sum_j x_{jk} m_j$). Presenting test event $E_c$ sums the accumulated usage across its $W_c$ active cells. Auxiliary circuitry tracks $W_c$, $M$, and $\bar{\alpha}$ to remove mean overlap bias.
2. **The Internal Support Model (Hebbian Modification, Section 3.2, Fig. 2, p. 487)**: Full recurrent connectivity ($Z^2$ excitatory synapses, including autapses) stores pairwise pre- and postsynaptic co-occurrence counts via Hebbian potentiation. Upon test presentation of $E_c$, total autoassociative excitatory support $Q_c$ stabilizing $P_c$ is read out by probing the population with fluctuating diffuse inhibition—representing an upper bound on Hebbian counting performance.
为使统计上界建立在生物可实现的神经机制之上，作者构造并解析求解了**两类具体神经计数模型**，并以 LABVIEW 蒙特卡洛仿真加以检验（Fig. 4，第 490–492 页）：

1. **投影模型（突触前可塑性，§3.1，Fig. 1，第 483 页）**：全部 $Z$ 个细胞投射到单个累积神经元 $X$，共 $Z$ 条突触，突触强度正比于突触前细胞使用次数（$\sum_j x_{jk} m_j$）。测试呈现 $E_c$ 时汇总其 $W_c$ 个激活细胞的累积强度，并借助辅助回路记录的 $W_c, M, \bar\alpha$ 扣除平均重叠偏差。
2. **内部支持模型（Hebbian 可塑性，§3.2，Fig. 2，第 487 页）**：网络内部全连接（$Z^2$ 条兴奋性突触，含自突触），通过 Hebbian 增强记录每对细胞的共激活次数。测试呈现 $E_c$ 时，通过施加波动的弥散性抑制探测维持模式 $P_c$ 的内部兴奋支持总量 $Q_c$——该理想读出代表了 Hebbian 计数性能的理论上界。
**5. Key Derivations / 关键推导**　pp. 484–489, Sections 3.1–3.2 & 4, Eqs. (3.2)–(4.4)

**Projection Model (Eqs. 3.2–3.10, pp. 484–486)**: The raw accumulator activation is $S_c = \sum_k x_{ck} \sum_j x_{jk} m_j = m_c W_c + \sum_{j \neq c} m_j U_{jc}$ (Eq. 3.2). Subtracting mean interference $M W_c \bar{\alpha}$ gives $S'_c = m_c W_c (1-\alpha_c) + \sum_{j \neq c} m_j (U_{jc} - \alpha_j W_c)$ (Eqs. 3.3–3.4), yielding the unbiased estimator $\hat m_c = S'_c / [W_c (1-\alpha_c)]$ (Eq. 3.5). Since $U_{jc}$ is hypergeometric with mean $\alpha_j W_c$ and exact variance $\mathrm{Var}(U_{jc}) = \alpha_j(1-\alpha_j)(1-\alpha_c)(1-1/Z)^{-1} W_c$, and $m_j \sim \mathrm{Poisson}(\mu_j)$ independently, $\mathrm{Var}(S'_c) = \sum_{j \neq c} (\mu_j^2 + \mu_j)\mathrm{Var}(U_{jc})$ (Eqs. 3.6–3.7), while conditioning on fixed overlaps $\{U_{jc}\}$ removes the $\mu_j^2$ terms (Eqs. 3.8–3.9). Dividing by $[W_c(1-\alpha_c)]^2 \mu_c$ yields the exact general relative variance (Eq. 3.10, p. 486):

$$
\rho(\hat m_c) = \frac{1}{Z-1} \cdot \frac{\sum_{j \neq c} \alpha_j(1-\alpha_j)\big(\mu_j\,[+\mu_j^2]\big)}{\alpha_c(1-\alpha_c)\mu_c}
$$

When all events share an equal activity ratio $\alpha_j \equiv \alpha$, the factor $\alpha(1-\alpha)$ **cancels identically**, giving (Eqs. 4.1, 4.3, pp. 488–489):

$$
\rho_{\mathrm{projection}}(\hat m_c) = \frac{\Phi_c}{Z - 1}
$$

**Internal Support Model (Eqs. 3.11–3.17, 4.4, pp. 487–489)**: Under uniform $\alpha = W/Z$, total internal excitation is $Q_c = m_c W^2 + \sum_{j \neq c} m_j U_{jc}^2$ (Eq. 3.11). Subtracting the exact hypergeometric second-moment mean $M\alpha W(\alpha W + 1 - 2\alpha)(1-1/Z)^{-1}$ gives $Q'_c$ (Eq. 3.12) and unbiased estimator $\hat m_c = Q'_c / [W^2(1-\alpha)(1+\alpha-2/Z)(1-1/Z)^{-1}]$ (Eq. 3.13). Expanding $\mathrm{Var}(U_{jc}^2)$ via falling-factorial moments $F_{(r)} = [W!/(W-r)!]^2 (Z-r)!/Z!$ gives $\mathrm{Var}(U_{jc}^2) = F_{(4)} + 6F_{(3)} + 7F_{(2)} + F_{(1)} - (F_{(2)}+F_{(1)})^2$ (Eq. 3.15), yielding (Eqs. 3.16–3.17, 4.4):

$$
\rho_{\mathrm{support}}(\hat m_c) = \xi \cdot \frac{\Phi_c}{Z^2}, \qquad \xi = \frac{F_{(4)} + 6F_{(3)} + 7F_{(2)} + F_{(1)} - (F_{(2)} + F_{(1)})^2}{W^4 Z^{-2}(1-W/Z)^2(1+(W-2)/Z)^2(1-1/Z)^{-2}}
$$

Minimizing $\xi(W, Z)$ yields optimal active count $W_{\mathrm{opt}} \approx \sqrt{Z/2}$, i.e., **optimal sparsity** $\alpha_{\mathrm{opt}} \approx 1/\sqrt{2Z}$, where $\xi_{\min}$ grows only weakly with $Z$: $\xi_{\min} = 3.9\ (Z=10)$, $6.7\ (Z=100)$, $8.7\ (Z=1000)$, and $9.9\ (Z=10^5)$ (p. 488).

**投影模型（Eqs. 3.2–3.10，第 484–486 页）**：累积器原始总激活为 $S_c = m_c W_c + \sum_{j \neq c} m_j U_{jc}$（Eq. 3.2）；减去平均重叠项 $MW_c\bar\alpha$ 后得 $S'_c = m_c W_c(1-\alpha_c) + \sum_{j \neq c} m_j(U_{jc}-\alpha_j W_c)$（Eqs. 3.3–3.4）及无偏估计 $\hat m_c = S'_c / [W_c(1-\alpha_c)]$（Eq. 3.5）。利用 $U_{jc}$ 的超几何方差 $\alpha_j(1-\alpha_j)(1-\alpha_c)(1-1/Z)^{-1}W_c$ 与泊松独立性，即得全方差 Eq. (3.7) 与固定重叠期望方差 Eq. (3.9)，相除得到主方程 Eq. (3.10)。令人意外的是，当所有事件激活率相同（$\alpha_j \equiv \alpha$）时，分子分母中的 $\alpha(1-\alpha)$ **完全消去**，得到 $\rho_{\mathrm{projection}} = \Phi_c/(Z-1)$（Eq. 4.3）——也就是说，在均匀激活率下，单纯提高稀疏度对投影模型毫无增益。
**内部支持模型（Eqs. 3.11–3.17, 4.4，第 487–489 页）**：在等激活率 $\alpha = W/Z$ 下，内部兴奋总量为 $Q_c = m_c W^2 + \sum_{j \neq c} m_j U_{jc}^2$（Eq. 3.11），扣去超几何二阶矩均值后由 Eq. (3.13) 得无偏估计。利用下降阶乘矩 $F_{(r)}$ 精确展开四阶超几何方差 $\mathrm{Var}(U_{jc}^2)$（Eq. 3.15），最终得 $\rho_{\mathrm{support}} = \xi \Phi_c / Z^2$（Eq. 4.4）。极小化 $\xi(W,Z)$ 给出**最优稀疏度** $\alpha_{\mathrm{opt}} \approx 1/\sqrt{2Z}$（即 $W_{\mathrm{opt}} \approx \sqrt{Z/2}$），此时 $\xi_{\min}$ 在 $Z=10$ 到 $10^5$ 间仅从 $3.9$ 缓增至 $9.9$（第 488 页）。

**6. Key Findings / 主要发现**　pp. 489–498, Sections 4–6.2, Figs. 3–6

1. **Exponential gap between representational capacity and counting capacity (§4, §6.1, Figs. 3–4)**: While $Z$ binary cells distinguish $2^Z$ patterns, achieving $e \ge 50\%$ ($\rho \le 1$) requires $\Phi_c < Z - 1$ (projection model) or $\Phi_c < Z^2/\xi_{\min} \approx (0.1\text{–}0.25)Z^2$ (support model)—scaling only as $Z$ or $Z^2$, never $2^Z$. Reaching 75% efficiency requires $3\times$ as many cells/synapses, and 90% requires $9\times$ (§6.1, p. 496). Even for $N=101$ equiprobable events ($\Phi_c=100$), 7 cells suffice for unambiguous representation, yet $Z=100$ gives only 50% (projection) and 93.3% (support) efficiency (Figs. 3–4, pp. 490–491), implying 93% redundancy for $n=100$ and 99.9% for $n=10^4$ (§6.1, p. 497).
2. **Sparsity helps Hebbian counting directly, but helps presynaptic counting only asymmetrically (§4–5, Figs. 5–6)**: Under uniform $\alpha$, the projection model is completely insensitive to $\alpha$ (Fig. 5A), whereas the support model improves dramatically as $\alpha$ approaches $1/\sqrt{2Z}$ because paired overlap scales as $\alpha^2 \ll \alpha$ (Fig. 5B). Crucially, raising thresholds on a fixed $Z$ loses representational capacity (e.g., $Z=30, W=12 \to 4$ drops distinct patterns from $10^8$ to $10^4$, points $a \to b$ in Fig. 5), whereas expanding $Z$ ($30 \to 100 \to 300$, points $c, d$) preserves $10^8$ patterns while pushing efficiency from $22\%/45\%$ to $75\%/98\%$ (pp. 492–493).
3. **Rare important events must recruit MORE active cells (§5, Fig. 6, pp. 493–495)**: Because $\Phi_c \propto 1/\mu_c$, rare events suffer severe variance swamping under uniform $\alpha$. Eq. (3.10) shows that counting accuracy for $E_c$ benefits from making *interfering common events* sparser ($\alpha_j \downarrow$) while making *rare important events* engage more active cells ($\alpha_c \uparrow$). Setting $\alpha_c \propto \mu_c^{-n}$ with $n \in [1.0, 1.3]$ (Fig. 6, $Z=400$, mean $\alpha=0.02$) yields nearly uniform counting efficiency across widely varying event frequencies.
4. **Five Cortical Design Principles (§6.2, p. 497)**: (i) Highly redundant population expansion ($Z \gg \log_2 N$); (ii) sparse coding for common/unimportant events (habituation) and elevated activity ratios for rare/important events (attention/alerting); (iii) active overlap reduction below chance levels (repulsion/after-effects); (iv) hierarchical small modules; (v) semantically aligned trigger features so overlap mirrors shared external associations.
5. **表征容量与计数容量的指数鸿沟（§4, §6.1, Figs. 3–4）**：$Z$ 个细胞可无歧义区分 $2^Z$ 个模式，但要维持 $e \ge 50\%$（$\rho \le 1$），干扰比必须满足 $\Phi_c < Z-1$（投影模型）或 $\Phi_c < Z^2/\xi_{\min} \approx (0.1\text{–}0.25)Z^2$（支持模型）——仅按 $Z$ 或 $Z^2$ 而非 $2^Z$ 增长。达到 75% 效率需 3 倍资源，90% 需 9 倍（第 496 页）。对 $N=101$ 个等概率事件，仅 7 个细胞就足以表征，而 $Z=100$ 时两模型效率仅分别为 50% 与 93.3%（Figs. 3–4）；对应 $n=100$ 时需 93% 冗余，$n=10^4$ 时高达 99.9%（第 497 页）。
6. **稀疏性的差异化作用与“扩容而非硬提阈值”（§4–5, Figs. 5–6）**：等激活率下投影模型对 $\alpha$ 完全不敏感（Fig. 5A），而支持模型因共享细胞对比例为 $\alpha^2 \ll \alpha$ 在 $\alpha \approx 1/\sqrt{2Z}$ 处获巨大增益（Fig. 5B）。固定 $Z=30$ 强提阈值虽可把支持模型效率从 45% 提至 63%，却使可区分模式数从 $10^8$ 暴跌至 $10^4$（Fig. 5 点 $a \to b$）；唯有扩容至 $Z=100, 300$（点 $c, d$）才能在不损失 $10^8$ 信息容量的同时把两模型效率推至 75%/98%（第 492–493 页）。
7. **罕见重要事件须激活更多神经元（§5, Fig. 6，第 493–495 页）**：因 $\Phi_c \propto 1/\mu_c$，等激活率下罕见事件会被常见干扰事件淹没。Eq. (3.10) 表明，提升 $E_c$ 计数精度靠的是压低*常见干扰事件*的激活率（习惯化）并抬高*罕见重要事件*的激活率（注意/警觉）。令 $\alpha_c \propto \mu_c^{-n}$（$n \in [1.0, 1.3]$）可在跨数量级频率差异下恢复近似一致的统计效率（Fig. 6）。
8. **皮层表征五大设计原则（§6.2，第 497 页）**：（1）高度冗余的细胞扩容；（2）常见事件稀疏、罕见重要事件增活；（3）低于随机水平的重叠削减（排斥/后效）；（4）分层小模块化；（5）使表征重叠对齐外部世界关联相似性的语义触发特征。
**7. Limitations / 局限性**　pp. 482, 486–487, 494–495, 499–500, Sections 2, 3.2, 6, 6.4–6.5

1. **Random unstructured binary codes & independent Poisson events (§2, §6, pp. 482, 494)**: The analysis assumes binary neurons, random unstructured patterns, and mutually exclusive independent Poisson events presented one at a time, ignoring continuous graded firing rates, temporal correlations, and structured semantic overlap that aids generalization.
2. **Simple additive local readouts without global deconvolution (§3.1–3.2, p. 486)**: Both models use local matched-filter summation ($Z$ cell weights or $Z^2$ pairwise weights) rather than global linear-algebraic inversion/deconvolution; moreover, the support model assumes full $Z^2$ connectivity (including autapses) and ideal diffuse-inhibition readout without dynamical noise, representing a performance upper bound rather than a biophysically detailed circuit.
3. **Serial bottleneck of distributed codes (§6.4, p. 500)**: Unlike direct representations that can count multiple co-occurring events in parallel, overlapping distributed patterns cannot be simultaneously represented on the same cell set without destructive confusion—forcing serial attention.
4. **Minor printed typo noted in original verification**: On p. 485, Eq. (3.9) prints $(1 - 1/Z)$ in place of $(1 - 1/Z)^{-1}$ (carried from Eq. 3.7's hypergeometric variance), though Eq. (3.10) on p. 486 uses the exact $(Z-1)^{-1}$ factor correctly.
5. **随机无结构二值码与独立泊松事件假设（§2, §6，第 482, 494 页）**：将神经元简化为二值单元、事件表征假定为随机无关模式且逐一互斥呈现、计数服从独立泊松分布，未显式建模连续发放率、时序相关性以及有利于跨类泛化的结构化语义重叠。
6. **局部加性读出而非全局反卷积（§3.1–3.2，第 486 页）**：两模型均仅依赖局部匹配滤波求和（$Z$ 个细胞权重或 $Z^2$ 个突触权重），未考察全局矩阵求逆或迭代稀疏推断；同时支持模型假设全连接（含自突触）与无动态噪声的理想弥散抑制读出，属于理论性能上界。
7. **分布式表征的串行注意瓶颈（§6.4，第 500 页）**：与可并行检测多个同时发生事件的直接表征不同，同一群细胞上无法同时无干扰地承载两个重叠的分布式模式，迫使系统串行分配注意力。
8. **原刊排版勘误记录**：第 485 页 Eq. (3.9) 末尾将超几何方差因子 $(1-1/Z)^{-1}$ 误印为 $(1-1/Z)$，但第 486 页主公式 Eq. (3.10) 正确使用了 $(Z-1)^{-1}$。
**8. Implications / 理论意义**　pp. 498–501, Sections 6.3–6.5 & 7

Gardner-Medwin and Barlow resolve a long-standing mystery in cortical neuroanatomy: why does $1\,\text{deg}^2$ of the human fovea expand from $\sim 10^4$ retinal cones (Nyquist limit at 50 cycles/deg) to $\sim 10^8$ primary visual cortex cells—a $10^4$-fold expansion (§6.3, p. 498)? Rather than being wasteful, massive cortical redundancy is an evolutionary necessity for **statistical learning efficiency** under distributed coding. Equally deep is their reconciliation of localist ("grandmother cell") and distributed coding (§6.4–6.5, pp. 499–501): distributed codes do *not* solve the combinatorial counting bottleneck on a single flat layer (since countable events scale only as $Z$ or $Z^2$), yet they offer irreplaceable **nonstationary versatility**—allowing an organism to unambiguously represent and count unforeseen, transiently frequent events (e.g., learning that nettles sting on a summer walk) when paired with synaptic decay, habituation, selective attention, and hierarchical modular decomposition.

Gardner-Medwin 与 Barlow 为皮层神经解剖学的一个核心谜题提供了定量解答：人类中央凹 $1\,\text{deg}^2$ 区域仅需约 $10^4$ 个视锥细胞（对应 50 cycles/deg 奈奎斯特采样），为何初级视皮层 V1 却为此投入约 $10^8$ 个神经元（$10^4$ 倍扩张，§6.3，第 498 页）？这并非生物浪费，而是分布式编码下维持**统计学习效率**的演化刚需。更深远的是，作者在 §6.4–6.5（第 499–501 页）调和了「祖母细胞（局部表征）」与「分布式表征」之争：在单层网络上分布式编码并不能绕开组合计数瓶颈（可计数上限仍仅为 $Z$ 或 $Z^2$），但它赋予了非平稳环境下的**通用适应力**——配合突触衰减、习惯化、选择性注意与层级模块化，使大脑无需预先设定检测器即可对意外出现、短期内高频发生的全新事件完成高效计数与学习。

**9. Connections to Our Research / 与当前研究的联系**　[Our Analysis & Working Hypotheses / 我们的解读与延伸假说]

- **Direct Citation Link to G06 (Barlow 2001)**: This paper is the exact quantitative companion cited in Barlow (2001, `G06` §2.7, pp. 245–246) that forced Barlow to abandon his 1961 compressive-coding thesis in favor of overcomplete expansion, economy of impulses, and overlap reduction.
- **Answering Core Questions 1–5**: It establishes the sharpest formal separation between **Representational Capacity** ($2^Z$ states) and **Statistical Learning Capacity** ($\sim Z$ or $0.1\text{–}0.25\,Z^2$ events at $e \ge 50\%$). Notice the exact structural isomorphism with modern neural superposition interference (`D18` Liu et al. 2025; `D19` Guo et al. 2026): Eq. (3.8)'s variance $\sum_{j \neq c} (U_{jc} - \alpha_j W_c)^2 \mu_j$ maps directly onto the squared-overlap crosstalk $\sum_{i \neq j} (v_j^\top v_i)^2 \sigma_i^2 \propto (k-1)/d$! Even when a model already has enough parameters to memorize/represent all inputs ($Z \gg \log_2 N$), scaling up $Z$ continues to reduce interference variance as $1/(Z-1)$ (presynaptic) or $\xi/Z^2$ (Hebbian), directly explaining why scaling past the representational threshold improves sample efficiency and loss.
- **Working Hypothesis Linking to Discussion 01 (§13)**: Writing centered event patterns as rows of $\tilde X \in \mathbb R^{N \times Z}$ with Gram matrix $G = \tilde X \tilde X^\top$ (or feature pullback metric $\bar G = \mathbb E[J(h)^\top J(h)]$), the off-diagonal squared overlaps $\sum_{j \neq c} G_{cj}^2$ govern both counting variance $\rho$ and the denominator $\mathrm{tr}(G^2)$ of the Participation Ratio $d_{\mathrm{eff}} = (\mathrm{tr}\,G)^2 / \mathrm{tr}(G^2)$. Under uniform frequencies and norms, the harmonic mean of Fisher counting efficiency across events satisfies a clean algebraic link to $d_{\mathrm{eff}}$—turning Barlow's overlap reduction into a dictionary-free spectral condition.
- **与 G06（Barlow 2001）的直接引用关系**：本文正是 Barlow (2001, `G06` §2.7 第 245–246 页) 直接引用的定量姊妹篇，也是促使其放弃 1961 年“压缩神经元数量”假说、转向高维扩容与重叠削减的直接数学依据。
- **直接回应核心问题 1–5**：本文首次在数学上严格切分了**表征容量**（$2^Z$）与**统计学习容量**（50% 效率下仅 $\sim Z$ 或 $0.1\text{–}0.25\,Z^2$）。更值得注意的是，Eq. (3.8) 的重叠计数方差 $\sum_{j \neq c}(U_{jc}-\alpha_j W_c)^2\mu_j$ 与现代神经网络叠加干扰（`D18`、`D19`）中的交叉串扰 $\sum_{i \neq j}(v_j^\top v_i)^2\sigma_i^2 \propto (k-1)/d$ 具有精确的数学同构性！即便 $Z$ 早已超过保存全部输入所需的 $\log_2 N$，继续 Scale Up 仍能以 $1/(Z-1)$ 或 $\xi/Z^2$ 压低干扰方差，这为“超越表达容量后继续扩大规模仍能改善学习”提供了经典统计根基。
- **与讨论 01 第 13 节的延伸假说**：将去均值事件模式写为矩阵 $\tilde X \in \mathbb R^{N \times Z}$ 的行，其 Gram 矩阵 $G = \tilde X \tilde X^\top$ 的非对角平方和同时决定计数相对方差 $\rho$ 与参与比 $d_{\mathrm{eff}} = (\mathrm{tr}\,G)^2 / \mathrm{tr}(G^2)$ 的分母 $\mathrm{tr}(G^2)$。在均匀频次与等范数条件下，全事件调和平均 Fisher 统计效率与 $d_{\mathrm{eff}}/N$ 直接相连，从而把 Barlow 的重叠削减翻译成无字典谱平坦化条件（此为我们的延伸假说，非作者原论）。
</details>

## 中文深度解读

### 1. 一句话总结

Gardner-Medwin & Barlow (2001, *Neural Computation* 13:477–504) 构建了突触前（投影模型）与 Hebbian（内部支持模型）两类分布式神经计数模型并给出精确超几何方差解析解，证明尽管 $Z$ 个二值细胞可无歧义编码 $2^Z$ 个事件，但表征重叠引入的不可消除频率估计方差使 50% Fisher 统计效率下可同时计数的事件数仅为 $< Z$（投影模型）或 $0.1\text{–}0.25\,Z^2$（支持模型），由此从统计学习第一性原理揭示了「表征容量 vs. 统计学习容量」的指数级落差以及皮层大幅扩容、稀疏编码、模块化、习惯化与选择性注意的演化必然性。

### 2. 研究背景和核心问题

在 1980–90 年代连接主义浪潮（Hinton & Anderson 1981；Rumelhart & McClelland 1986；Churchland 1986）中，分布式表征因能以极少细胞（最少约 $\log_2 N$ 个细胞）无歧义区分海量事件、且在稀疏条件下实现接近突触数上界的联想记忆（Willshaw et al. 1969；Gardner-Medwin 1976）而被普遍推崇。但正如作者在第 1 节（pp. 477–480）指出的，生物体学习因果或统计关联的本质，是将联合事件的实际发生频率与由组成成分独立预测的频率做定量比较——一切学习都离不开对事件发生频率的**计数（counting）**。

如果每个重要事件拥有专属神经元（**直接表征 / direct representation**，Table 1，p. 479），细胞内机制即可精确计数；但在分布式表征中，同一细胞为多个不同事件反复激活，导致计数相互干扰。本文核心回答三个层层递进的问题：

1. 在分布式表征下，事件表征间的重叠究竟会造成多大的频率估计方差膨胀与 Fisher 统计效率损失？
2. 分别利用细胞级突触前可塑性（$Z$ 个变量）与成对 Hebbian 突触可塑性（$Z^2$ 个变量）时，稀疏度 $\alpha$、网络规模 $Z$ 与事件相对频率 $\{\mu_i\}$ 如何共同决定可同时高效计数的事件数上限？
3. 面对这一硬性统计极限，大脑皮层通过何种表征与环路组织策略兼顾「统计效率」与「应对未知罕见事件的灵活性」？
### 3. 为什么这个问题值得研究

1. **打破“信息保真 = 易于学习”的经典误区**：信息论和压缩编码只关心从表征中理论上能否无歧义恢复输入（需 $Z \approx \log_2 N$），却忽视了下游神经回路在有限样本下进行低方差统计推断所需的表征几何（需 $Z \sim N$ 或 $\sqrt{10N}$）。这是整个「冗余 → 涌现」研究纲领中**最锋利的第一块基石**。
2. **直击视觉皮层扩容之谜**：人类中央凹 $1\,\text{deg}^2$ 仅约 $10^4$ 个视锥细胞，而 V1 却有约 $10^8$ 个神经元（$10^4$ 倍扩张，§6.3，p. 498）。若没有统计效率约束，这种极度冗余（$n=10^4$ 时高达 99.9%，p. 497）显得极其奢侈；本文证明它正是快速、低方差统计学习的代价。
3. **直接预言了现代深度学习的叠加缩放律**：24 年后 Liu, Liu & Gore (2025, `D18`) 与 Guo, Liu & Gore (2026, `D19`) 在大模型中研究的 superposition interference，在数学结构上正是本文重叠方差的连续向量版本。
### 4. 论文的关键直觉

1. **ASCII 码类比（§2，pp. 481–482）**：7 比特 ASCII 码足以无歧义区分 127 个字符，但如果你只记录每个比特被置 1 的总次数（7 个计数器），绝对无法精确反推出 127 个字母各自出现了多少次。欠定系统只能给出带巨大方差的统计估计。
2. **平均偏差可扣，随机方差难消（§1.1, §3.1，pp. 480, 484–485）**：即便大脑精准知道总事件数 $M$ 和平均激活率 $\bar\alpha$，能够完美扣去重叠带来的平均偏移（使估计量严格无偏），只要干扰事件的实际出现次数 $m_j$ 存在泊松随机起伏、或各事件的重叠量 $U_{jc}$ 存在随机波动，这些涨落就会经由重叠乘积叠加到目标事件的估计方差 $V$ 上。
3. **Fisher 统计效率直译样本代价（§1.1，pp. 480–481）**：由于内部方差 $V$ 独立于环境的泊松方差 $\mu$，总方差为 $\mu + V$，等价于有效样本量缩水为原来的 $e = \mu/(\mu+V)$。若 $e = 10\%$，动物需要积累 10 倍的经验才能学到同样可靠的关联——在充满捕食者的自然界中足以致命。
4. **成对共激活为何大幅胜过单细胞计数（§3.2, §4，pp. 486, 490）**：在稀疏度为 $\alpha$ 的编码中，两个随机事件共享活跃细胞的比例约为 $\alpha$，但共享**活跃细胞对（突触）**的比例降至 $\alpha^2 \ll \alpha$，因此利用 $Z^2$ 条 Hebbian 突触可把干扰压低一个量级以上。
### 5. 模型结构与基本假设

作者在第 3 节（pp. 482–488）建立了一套简洁、可精确解析的理想化模型：

- **网络与编码**：$Z$ 个二值细胞；$N$ 个离散事件 $\{E_1,\dots,E_N\}$ 逐一互斥呈现，对应模式 $P_i = (x_{i1},\dots,x_{iZ}) \in \{0,1\}^Z$ 为相互独立地从 $Z$ 个细胞中随机无放回抽取 $W_i$ 个激活细胞（激活率 $\alpha_i = W_i/Z$）。
- **事件到达过程**：在固定计数周期内，各事件实际出现次数 $\{m_i\}$ 服从相互独立的泊松分布，$m_i \sim \mathrm{Poisson}(\mu_i)$，总事件数 $M = \sum_i m_i$，总期望 $\mu_T = \sum_i \mu_i$。
- **辅助全局统计假设**：系统可准确获取本周期总事件数 $M$、加权平均激活率 $\bar\alpha = \sum_i (m_i \alpha_i)/M$（Eq. 3.1）以及测试呈现 $E_c$ 时的激活细胞数 $W_c$。
- **两类神经计数机制**：
  1. **投影模型（Projection Model，§3.1，Fig. 1，p. 483）**：全部 $Z$ 个细胞向单个累积细胞 $X$ 发出突触，突触权重按突触前细胞在本周期内的总激活次数线性增长（突触前可塑性），共有 $Z$ 个独立存储变量。
  2. **内部支持模型（Internal Support Model，§3.2，Fig. 2，p. 487）**：$Z$ 个细胞间全连接（$Z^2$ 条兴奋性突触，含自突触），每条突触权重按突触前、后细胞共激活次数线性增长（Hebbian 可塑性）。测试 $E_c$ 时，施加可调的弥散性抑制以测量维持该活动模式的内部兴奋支持总量 $Q_c$。为便于解析，支持模型假设所有事件等激活率 $\alpha_j \equiv \alpha, W_j \equiv W$。
### 6. 核心数学公式和推导

#### 6.1 相对方差与 Fisher 统计效率（§1.1，pp. 480–481）

设环境固有泊松方差为 $\mathrm{Var}(m_c) = \mu_c$，无偏神经计数算法引入的独立内部方差为 $V$。定义相对方差 $\rho$ 与 Fisher 统计效率 $e$：

$$
\rho = \frac{V}{\mu}, \qquad e = \frac{\mu}{\mu + V} = (1 + \rho)^{-1} \qquad \text{(Eqs. 1.1, 1.2)}
$$

临界点 $\rho = 1$ 恰好对应 $e = 50\%$（所需样本量翻倍）；达到 $e = 75\%$ 需 $\rho = 1/3$（资源为 $50\%$ 时的 3 倍），达到 $e = 90\%$ 需 $\rho = 1/9$（资源为 9 倍，§6.1，p. 496）。

#### 6.2 投影模型（突触前学习）的精确推导（§3.1，pp. 484–486）

测试呈现 $E_c$ 时，累积细胞 $X$ 收到的总激活为（Eq. 3.2）：

$$
S_c = \sum_{k=1}^Z x_{ck} \left(\sum_{j=1}^N x_{jk} m_j\right) = m_c W_c + \sum_{j \neq c} m_j U_{jc}
$$

其中重叠数 $U_{jc} = \sum_{k=1}^Z x_{jk} x_{ck}$ 服从超几何分布：从 $Z$ 个细胞中已知 $W_c$ 个属于 $E_c$，再无放回抽取 $W_j$ 个细胞，其精确均值与方差为：

$$
\langle U_{jc} \rangle = \alpha_j W_c, \qquad \mathrm{Var}(U_{jc}) = \alpha_j (1-\alpha_j)(1-\alpha_c)\left(1 - \frac{1}{Z}\right)^{-1} W_c
$$

扣除平均干扰 $M W_c \bar{\alpha} = W_c \sum_j m_j \alpha_j$，得修正量 $S'_c$（Eqs. 3.3–3.4）：

$$
S'_c = S_c - M W_c \bar{\alpha} = m_c W_c (1-\alpha_c) + \sum_{j \neq c} m_j (U_{jc} - \alpha_j W_c)
$$

因 $m_j$ 与 $U_{jc}$ 相互独立且 $\langle U_{jc} - \alpha_j W_c \rangle = 0$，无偏估计量为（Eq. 3.5）：

$$
\hat{m}_c = \frac{S'_c}{W_c(1-\alpha_c)}
$$

接下来作者严格区分了**两种方差情形**：

- **情形 A：全方差（未适应固定重叠，Eqs. 3.6–3.7）**。利用独立随机变量乘积方差恒等式 $\mathrm{Var}(m_j \Delta U_{jc}) = \langle m_j \rangle^2 \mathrm{Var}(U_{jc}) + \mathrm{Var}(m_j)\mathrm{Var}(U_{jc}) = (\mu_j^2 + \mu_j)\mathrm{Var}(U_{jc})$：
$$
\mathrm{Var}(S'_c) = W_c \sum_{j \neq c} \alpha_j(1-\alpha_j)(1-\alpha_c)\left(1 - \frac{1}{Z}\right)^{-1}(\mu_j + \mu_j^2) \qquad \text{(Eq. 3.7)}
$$

- **情形 B：固定重叠下的条件方差期望（系统已适应固定重叠，Eqs. 3.8–3.9）**。对给定神经系统，$\{U_{jc}\}$ 是固定常数，仅 $\{m_j\}$ 随泊松起伏，条件方差为 $\mathrm{Var}_m(S'_c) = \sum_{j \neq c}(U_{jc}-\alpha_j W_c)^2 \mu_j$（Eq. 3.8），对其在随机表征系综上取期望，恰好消去了 $\mu_j^2$ 项（Eq. 3.9；注：原刊 p. 485 印成 $(1-1/Z)$，实应为 $(1-1/Z)^{-1}$）。
将 $\mathrm{Var}(S'_c)$ 除以 $[W_c(1-\alpha_c)]^2 \mu_c$（并注意 $W_c(1-1/Z) = \alpha_c(Z-1)$），得到**投影模型一般相对方差公式（Eq. 3.10，p. 486）**：

$$
\rho(\hat{m}_c) = \frac{1}{Z-1} \cdot \frac{\sum_{j \neq c} \alpha_j(1-\alpha_j)\big(\mu_j\,[+\mu_j^2]\big)}{\alpha_c(1-\alpha_c)\mu_c}
$$

当所有事件等激活率 $\alpha_j \equiv \alpha$ 时，$\alpha(1-\alpha)$ 精确消去，得（Eqs. 4.1, 4.3）：

$$
\rho_{\mathrm{projection}}(\hat{m}_c) = \frac{1}{Z-1}\cdot \frac{\mu_I}{\mu_c}\,[\times(1+\bar{\mu}_i)] = \frac{\Phi_c}{Z-1}
$$

其中 $\mu_I = \sum_{j \neq c} \mu_j$，$\bar{\mu}_i = (\sum_{j \neq c}\mu_j^2)/\mu_I$，**干扰比（interference ratio）**定义为（Eq. 4.2，p. 489）：

$$
\Phi_c = \frac{\mu_I}{\mu_c}\,\big[\times(1+\bar{\mu}_i)\big]
$$

#### 6.3 内部支持模型（Hebbian 学习）的精确推导（§3.2，pp. 486–488）

全连接（含自突触）Hebbian 突触权重为 $w_{kl} = \sum_{j=1}^N x_{jk} x_{jl} m_j$。测试呈现 $E_c$ 时，其活跃细胞间内部兴奋总和为（Eq. 3.11）：

$$
Q_c = \sum_{k,l} x_{ck} x_{cl} w_{kl} = m_c W^2 + \sum_{j \neq c} m_j U_{jc}^2
$$

超几何变量 $U_{jc}$ 的二阶矩为 $\langle U_{jc}^2 \rangle = \mathrm{Var}(U_{jc}) + \langle U_{jc} \rangle^2 = \alpha W(\alpha W + 1 - 2\alpha)(1 - 1/Z)^{-1}$，而当 $j=c$ 时 $U_{cc}^2 = W^2$，故扣去 $M \langle U_{jc}^2 \rangle$ 后（Eq. 3.12）：

$$
Q'_c = Q_c - M \alpha W(\alpha W + 1 - 2\alpha)\left(1 - \frac{1}{Z}\right)^{-1}
$$

其期望中目标项系数为 $W^2 - \langle U_{jc}^2 \rangle = W^2 (1-\alpha)(1 + \alpha - 2/Z)(1-1/Z)^{-1}$，因此无偏估计为（Eq. 3.13）：

$$
\hat{m}_c = \frac{Q'_c}{W^2 (1-\alpha)(1 + \alpha - 2/Z)(1-1/Z)^{-1}}
$$

全方差为 $\mathrm{Var}(Q'_c) = \mathrm{Var}(U_{jc}^2) \sum_{j \neq c}(\mu_j + \mu_j^2)$（Eq. 3.14）。为求四阶超几何矩 $\mathrm{Var}(U_{jc}^2) = \langle U_{jc}^4 \rangle - \langle U_{jc}^2 \rangle^2$，作者引入超几何下降阶乘矩 $F_{(r)} = \langle U_{jc}(U_{jc}-1)\cdots(U_{jc}-r+1)\rangle = [W!/(W-r)!]^2 (Z-r)!/Z!$，利用第二类 Stirling 数展开 $U^2 = U_{(2)} + U_{(1)}$ 与 $U^4 = U_{(4)} + 6U_{(3)} + 7U_{(2)} + U_{(1)}$，精确得到（Eq. 3.15）：

$$
\mathrm{Var}(U_{jc}^2) = F_{(4)} + 6F_{(3)} + 7F_{(2)} + F_{(1)} - (F_{(2)} + F_{(1)})^2
$$

代入相对方差定义并除以无偏分母平方与 $\mu_c$，即得**支持模型主方程（Eqs. 3.16–3.17, 4.4）**：

$$
\rho_{\mathrm{support}}(\hat{m}_c) = \xi \cdot \frac{\Phi_c}{Z^2}, \qquad \xi = \frac{F_{(4)} + 6F_{(3)} + 7F_{(2)} + F_{(1)} - (F_{(2)} + F_{(1)})^2}{W^4 Z^{-2}(1-W/Z)^2(1+(W-2)/Z)^2(1-1/Z)^{-2}}
$$

**最优稀疏度的直观解释**：当 $W$ 过大（稠密）时，$\langle U_{jc}^2 \rangle$ 随 $W^4/Z^2$ 剧增导致串扰方差大；当 $W$ 过小（极稀疏，如 $W=1$）时，成对突触数退化为单细胞自突触，$Q_c$ 退回 $O(1/Z)$ 标度！两者平衡于 $W_{\mathrm{opt}} \approx \sqrt{Z/2}$（即 $\alpha_{\mathrm{opt}} \approx 1/\sqrt{2Z}$），此时每个随机干扰事件与目标事件平均仅共享约 $W^2/Z \approx 1/2$ 个活跃细胞（成对重合概率极低），使 $\xi$ 达到极小值 $\xi_{\min} \in [3.9, 9.9]$（$Z = 10 \to 10^5$），对应 50% 效率的容量上界 $\Phi_c < Z^2/\xi_{\min} \approx (0.1\text{–}0.25)Z^2$。

### 7. 每个变量的物理意义或统计意义

对照原刊 Table 2（p. 481）与正文定义：

| 符号 | 原文定义与统计/神经生理意义 |
|---|---|
| $Z$ | 网络中的二值神经元总数（也是投影模型的独立突触存储变量数）。 |
| $P_i, x_{ik}$ | 事件 $E_i$ 诱发的二值活动向量 $\{x_{i1},\dots,x_{iZ}\} \in \{0,1\}^Z$。 |
| $N$ | 在一个计数周期内以有限概率可能发生的不同离散事件种类数。 |
| $W_i, \alpha_i$ | 事件 $E_i$ 激活的神经元数与激活率 $\alpha_i = W_i/Z$（稀疏编码对应 $\alpha_i \ll 1$）。 |
| $U_{ij}$ | 事件 $P_i$ 与 $P_j$ 共享的激活细胞数（重叠度），$U_{ij} = \sum_k x_{ik} x_{jk}$，服从超几何分布。 |
| $m_i, \mu_i$ | 计数周期内事件 $E_i$ 的实际泊松发生次数与其数学期望（$\langle m_i\rangle = \mathrm{Var}(m_i) = \mu_i$）。 |
| $M, \bar{\alpha}$ | 周期内所有事件的总发生次数 $M = \sum_i m_i$ 与频次加权平均激活率 $\bar{\alpha} = \sum_i m_i \alpha_i / M$。 |
| $V, \rho$ | 计数算法引入的内部方差 $V$ 与相对方差 $\rho = V/\mu$（内部噪声与环境固有泊松噪声之比）。 |
| $e$ | Fisher 统计效率 $e = \mu/(\mu+V) = (1+\rho)^{-1}$，表征有效利用的样本比例。 |
| $\Phi_c$ | 计数事件 $E_c$ 时的干扰比（Eq. 4.2）：$\Phi_c = (\mu_I/\mu_c)[\times(1+\bar{\mu}_i)]$，衡量 $E_c$ 被干扰事件淹没的程度。 |
| $\mu_I, \bar{\mu}_i$ | 所有干扰事件的期望总发生次数 $\mu_I = \sum_{j \neq c}\mu_j$ 及频次加权平均重复次数 $\bar{\mu}_i = \sum_{j \neq c}\mu_j^2/\mu_I$。 |
| $F_{(r)}, \xi$ | 超几何重叠 $U_{jc}$ 的 $r$ 阶下降阶乘矩；$\xi$ 为支持模型相对方差的无量纲几何系数（最优时 $\xi_{\min} \in [3.9, 9.9]$）。 |

### 8. 关键实验、图表及其解释

论文虽以解析推导为主，但包含 2 张架构图、2 张定义/符号表以及 4 组严密的理论与 LABVIEW 蒙特卡洛数值实验图（pp. 483–495）：

- **Fig. 1（p. 483）与 Fig. 2（p. 487）**：分别给出**投影模型**（$Z$ 个细胞投射到单个累积器 $X$）与**内部支持模型**（$Z^2$ 条内部 Hebbian 兴奋性突触 + 弥散性抑制探针）的神经环路示意图。
- **Fig. 3（p. 490，效率 vs. 神经元数** $Z$**）**：在 $\Phi_c = 100$ 下绘制三条曲线：投影模型（$\alpha=0.1$，粗实线）、支持模型（$\alpha=0.1$，细实线）与最优稀疏支持模型（$\alpha=1/\sqrt{2Z}$，虚线）。核心对比：101 个等概率事件仅需 7 个细胞就能无歧义区分，但要获得高效计数至少需要 10 倍以上细胞（$Z=100$ 时投影模型仅 50%，支持模型达 93%）。
- **Fig. 4（p. 491，LABVIEW 蒙特卡洛仿真验证）**：设 $Z=100, W=10, \alpha=0.1, \mu=10$，各子图 100 个独立模拟点绘制 $\hat m_c$ vs. $m_c$，实测效率与 Eqs. (4.3, 4.4, 1.2) 理论值在 5 次重复中无显著差异：
  - **4A**（投影模型，已适应固定重叠，$N=101, \Phi_c=100$）：理论效率 **50%**，散点紧绕对角线分布、回归线贴近恒等线（证实无偏）。
  - **4B**（支持模型，已适应，$N=101, \Phi_c=100$）：理论效率高达 **93.3%**，垂直偏差极窄。
  - **4C**（投影模型，未适应重叠，$N=101, \Phi_c = 100 \times (1+10) \approx 1089$，含 $\mu_j^2$ 项）：效率暴跌至 **8.3%**，凸显固定重叠适应与罕见重复（$\bar\mu_i \ll 1$）的重要性。
  - **4D**（投影模型，未适应，但事件数降至 $N=10$）：$\Phi_c$ 降回 100，效率重新恢复至 **50%**。
- **Fig. 5（p. 493，等效率等高线图）**：横轴 $\alpha$，纵轴 $\log_{10}(Z/\Phi_c)$（以 $\Phi_c=100$ 计）：
  - **5A（投影模型）**：等高线完全水平——证明均匀激活率下稀疏度 $\alpha$ 对投影模型效率毫无影响（除 $W \ge 1$ 下界截断）。
  - **5B（支持模型）**：等高线呈明显下凹 U 形谷，谷底精准落在最优稀疏轨迹 $\alpha \approx 1/\sqrt{2Z}$。
  - **经典四点数值算例** $a \to b \to c \to d$**（pp. 492–493）**：
    - 点 $a$（$Z=30, W=12, \alpha=0.4$）：投影 22%，支持 45%，可区分模式约 $10^8$。
    - 点 $b$（$Z=30, W=4, \alpha=0.13$，原地提阈值稀疏化）：投影仍为 22%，支持升至 63%，但可区分模式暴跌至 $10^4$（信息丢失）。
    - 点 $c$（$Z=100, W=5$，3.3× 扩容）：保持 $10^8$ 模式无损，效率跃升至 **50% / 93%**。
    - 点 $d$（$Z=300, W=4$，10× 扩容）：保持 $10^8$ 模式无损，效率达 **75% / 98%**。
- **Fig. 6（p. 495，非均匀事件频率下的自适应激活率）**：$Z=400$、投影模型全方差（Eq. 3.10）、7 个平均次数跨数量级变化的事件，频次加权平均激活率固定为 $0.02$。若等激活率 $\alpha=0.02$（方块），罕见事件效率急剧崩塌；若令激活细胞数反比于事件概率（$\alpha \propto \mu^{-n}, n \approx 1.0\text{–}1.3$，叉号），所有 7 个事件获得近似均匀的高统计效率。
### 9. 最重要的发现

1. **表征容量（**$2^Z$**）与统计计数容量（**$Z$ **或** $0.1\text{–}0.25\,Z^2$**）存在指数级代差**：紧凑分布式码（$Z \approx \log_2 N$）在学习频率时效率趋近于零；分布式编码要用于高效统计学习，几乎需要与直接表征同等数量级的细胞（或通过 Hebbian 突触降至 $\sim \sqrt{10N}$ 级细胞）。
2. **投影模型与支持模型对稀疏性的根本分化**：等激活率下，稀疏编码**不提升**突触前投影模型的计数效率，但对 Hebbian 内部支持模型至关重要（最优稀疏度 $\alpha_{\mathrm{opt}} \approx 1/\sqrt{2Z}$），且固定细胞数强行稀疏化会牺牲信息容量，必须配合**神经元数量扩张**。
3. **非均匀频率下的非对称稀疏原则**：单个事件计数精度的真正敌人是*其他常见干扰事件*的高激活率。对常见/无关事件实施稀疏编码（习惯化），同时对罕见/重要事件提高激活细胞数（选择性注意，$\alpha_c \propto \mu_c^{-1\sim-1.3}$），才能保障重要罕见事件的学习效率。
4. **局部表征与分布式表征的功能互补（§6.4–6.5）**：直接表征统计效率 100% 且支持并行计数，但无法预先覆盖未预见事件；分布式表征虽受串行注意约束与 $Z/Z^2$ 计数上限限制，却能在非平稳环境中对 $2^Z$ 空间中任意短期内高频涌现的新事件即时计数（如“夏日散步学会荨麻会蜇人”）。
5. **皮层五大设计原则（§6.2）**：冗余扩容、非对称稀疏、主动重叠排斥、层级小模块化与语义触发特征。
### 10. 理论成立的条件

1. **离散互斥事件与独立泊松计数**：各事件逐一呈现、计数服从独立泊松分布；若干扰事件多次重复（$\bar\mu_i \gg 1$）且神经系统无法适应固定重叠 $\{U_{jc}\}$，干扰比将额外放大 $(1+\bar\mu_i)$ 倍（Eq. 4.2）。
2. **随机无结构二值模式**：假设任意两事件表征的重叠服从独立随机无放回抽样的超几何分布；若引入有意识的重叠排斥（低于随机重叠，原则 3）或语义聚类（原则 5），实际计数效率可超越本界。
3. **全局统计量可知与线性不饱和突触**：假定辅助回路能准确测得 $M, \bar\alpha, W_c$ 以实现无偏修正，且突触权重在线性区间内无饱和、无突触噪声。
4. **支持模型的大规模全连接假设**：$\Phi_c < (0.1\text{–}0.25)Z^2$ 依赖全连接（$Z^2$ 条突触）与无动态噪声的理想弥散抑制读出；实际皮层稀疏连接（每细胞约 $10^3\text{–}10^4$ 条突触）下，有效上界按实际突触数 $S$ 缩减为 $(0.1\text{–}0.25)S$。
### 11. 局限性、反例和可能的替代解释

1. **未考察全局反卷积/迭代推断读出**：两模型本质都是匹配滤波（$X^\top y$ 式局部累加）。理论上，若下游允许线性最小二乘求逆 $(X^\top X)^{-1} X^\top y$ 或压缩感知 $\ell_1$ 稀疏恢复，当 $N \le Z$ 且列满秩时甚至可在无噪声下零误差反解——但这需要非局部的全局逆矩阵计算，且在 $N > Z$ 时同样受限；这恰恰把问题引向了 `G10`（计算受限下的 $\mathcal V$-information）。
2. **忽视结构化有益重叠（泛化）**：作者在 §2（p. 482）和 §6.2（原则 5，p. 497）坦承，若事件表征的重叠反映了外部世界关联的真实相似性，则重叠不再是“噪声”，反而能合并样本、加速泛化——这与 `G08`/`G05` 的抽象表征及 `G21` 的结构化扩张直接呼应。
3. **未涵盖连续潜变量与多刺激并行绑定**：真实感官输入常含同时呈现的多个复杂对象；多对象如何借由冗余表征消歧而不必完全退化为串行注意，后续由 `G23`（Johnston & Freedman 2023）给出系统解答。
4. **高皮层冗余的替代解释**：如 `G06`（Barlow 2001）与后续文献所指出的，V1 的 $10^4$ 倍扩张除服务统计计数外，还服务于通道噪声抑制（`G19` Doi & Lewicki 2004）、多下游脑区投射路由、特征绑定（`G23`）以及非线性混合选择性纠错（`G22`）。
5. **原刊公式排版细节**：p. 485 Eq. (3.9) 将 $(1-1/Z)^{-1}$ 误印为 $(1-1/Z)$，推导中应以 Eq. (3.7) 与 Eq. (3.10) 的精确因子 $(1-1/Z)^{-1}$ 与 $(Z-1)^{-1}$ 为准。
### 12. 与已有论文的联系

- **直接引用与同源文献**：
  - `G06`**（Barlow 2001）**：与本文同年发表的姊妹篇。`G06` §2.7（pp. 245–246）直接引用本文核心结论（无歧义压缩只需 $\log_2 R$，高效计数在简单模型需 $\sim R$、在带可修改连接模型仍远大于 $\log_2 R$），作为推翻 1961 年神经元压缩假说的核心定量依据。
  - **被** `G22`**（Johnston et al. 2020）直接引用（Ref. [5]）**：作为稀疏编码与分布式表征几何约束的经典起点。
  - **引用早期联想记忆与稀疏编码经典**：Willshaw et al. (1969)、Gardner-Medwin (1976, 1989)、Hopfield (1982)、Olshausen & Field (1997)、Field (1994)、Földiák (1990)。
- **概念同构与理论延伸（非直接引用）**：
  - **与** `G19`**（Doi & Lewicki 2004）&** `G20`**（Takiyama & Okada 2012）**：三者从三种不同瓶颈（频率计数方差、通道噪声重构 MSE、运动适应特征值谱）共同证明“神经元数远超输入/任务维度（高度冗余）”的功能必要性。
  - **与** `G21`**（Babadi & Sompolinsky 2014）**：`G18` 指出随机分布式重叠拖累学习效率、`G21` 则指出随机稀疏扩张还会放大类内噪声，两者共同导向“结构化稀疏扩张”。
  - **与** `D18`**（Liu et al. 2025）&** `D19`**（Guo et al. 2026）**：本文 Eq. (3.8) 的离散重叠方差与现代神经网络强叠加态下的均方内积 $\overline{(w_i \cdot w_j)^2} \sim 1/m$ 完全同构；甚至 `G18` 中 $\rho = \Phi_c/(Z-1) \propto 1/Z$ 已提前呈现了反比于宽度的 $1/Z$ 标度律！
### 13. 与当前研究方向的关系

*(注：本节严格区分作者原始结论与我们基于当前研究问题提出的解读和延伸假说。)*

1. **直接回答核心问题 1–3（表征容量 vs. 统计学习容量）**：【作者原始结论】$Z$ 个细胞可无歧义编码 $2^Z$ 个事件，但仅能以 50% Fisher 效率同时统计约 $Z$（突触前）或 $0.1\text{–}0.25\,Z^2$（Hebbian）个事件。这给出了“为何模型已有足够容量保存全部输入后，继续 Scale Up 仍然能大幅改善学习”的最经典数学机制：扩大 $Z$ 持续按 $1/(Z-1)$ 或 $\xi/Z^2$ 压低表征重叠引起的内部估计方差。
2. **直接回答核心问题 4–5（Barlow 重叠削减与现代叠加干扰的统一）**：【我们的数学解读】把 `G18` 的二值向量去均值并归一化为 $v_i = (\mathbf x_i - \alpha \mathbf 1)/\sqrt{Z\alpha(1-\alpha)}$，则 $(U_{jc} - \alpha W_c)^2 / [W_c(1-\alpha)]^2 = (v_j^\top v_c)^2$，其系综期望恰好是 $1/(Z-1) \approx 1/Z$！因此，`G18` 的投影模型计数相对方差 $\rho_{\mathrm{projection}} = \frac{1}{Z-1}\sum_{j \neq c}(\mu_j/\mu_c)$ 与连续叠加模型 $h = \sum_i a_i v_i$ 中的单特征干扰方差 $\mathbb E[(\hat a_j - a_j)^2] = (k-1)\sigma_a^2/d$ 是**同一个高维球面/超立方体随机内积平方几何定理的离散与连续孪生版**。
3. **回应核心问题 6–7 与讨论 01 第 13 节（无字典表征分析与** $\mathcal V$**-information）**：【我们的延伸假说】在 `G10`（$\mathcal V$-information）视角下，局部突触累加器属于计算受限预测器族 $\mathcal V_{\mathrm{local}}$，高重叠表征虽然保留了全部香农互信息，却严重压低了 $\mathcal V_{\mathrm{local}}$ 可提取的可用统计信息。进一步，若将事件表征构成 Gram 矩阵 $G = \tilde X \tilde X^\top$（或特征空间雅可比拉回度量 $\bar G = \mathbb E[J(h)^\top J(h)]$），对角线代表信号而离对角平方和代表干扰，Participation Ratio $d_{\mathrm{eff}} = (\mathrm{tr}\,G)^2/\mathrm{tr}(G^2)$ 与平均 Fisher 统计效率直接单调挂钩，为不预定义特征字典分析表征干扰提供了谱桥梁。
4. **回应核心问题 8（阶段性能力涌现）**：【我们的延伸假说】`G18` §5 指出，在非均匀事件频率下，满足 $\alpha_i \mu_i$ 最大的前 $\sim Z$ 个高频事件率先跨越 $e \ge 50\%$ 可计数阈值，而长尾低频事件随着 $Z$ 增加（或注意力抬高其 $\alpha_c$）依次进入高效率区间——这与 `D17` 的特征量化涌现和 `D19` 的部分→完整表征相变形成了清晰的跨时代呼应。
### 14. 推荐阅读顺序及重点章节

1. **第一轮（核心直觉与主结论，15 分钟）**：Abstract（p. 477）→ Table 1 & Table 2（pp. 479, 481）→ §1.1 相对方差与 Fisher 效率（Eqs. 1.1–1.2）→ §2 ASCII 码类比（pp. 481–482）→ §4 主方程 Eqs. (4.1)–(4.4) 与 Figs. 3–5（pp. 488–493）。
2. **第二轮（逐行数学精读，30 分钟）**：§3.1 投影模型超几何方差完整推导（Eqs. 3.2–3.10，特别关注全方差 vs. 固定重叠方差的区别）→ §3.2 内部支持模型下降阶乘四阶矩推导与最优稀疏度 $\alpha_{\mathrm{opt}} \approx 1/\sqrt{2Z}$（Eqs. 3.11–3.17）→ §5 非均匀频率与 Fig. 6（pp. 493–495）。
3. **第三轮（神经科学与研究纲领综合，15 分钟）**：§6.1–6.5 五大设计原则、中央凹到 V1 的 $10^4$ 倍扩容论证、局部 vs. 分布式表征的串行注意权衡（pp. 496–501）。
### 15. 中英文术语表

| English Term | 中文术语 | 文中精确定义与说明 |
|---|---|---|
| Direct representation | 直接表征 | 至少包含一个与该事件呈一一对应激活关系的细胞（Table 1）。 |
| Distributed representation | 分布式表征 | 每个激活细胞同时参与多个事件，识别事件需多细胞交互（Table 1）。 |
| Compact distributed representation | 紧凑分布式表征 | 用接近最小细胞数 $Z \approx \log_2 N$ 区分 $N$ 个事件的低冗余编码（Table 1）。 |
| Activity ratio ($\alpha_i = W_i/Z$) | 激活率 | 事件 $E_i$ 激活的细胞占总细胞数的比例（Table 1–2）。 |
| Overlap ($U_{ij}$) | 重叠度 | 两个事件表征共享的激活细胞数 $\sum_k x_{ik} x_{jk}$（Table 1–2）。 |
| Relative variance ($\rho = V/\mu$) | 相对方差 | 计数算法引入的内部方差 $V$ 与固有泊松方差 $\mu$ 之比（Eq. 1.1）。 |
| Statistical efficiency ($e$) | Fisher 统计效率 | $e = \mu/(\mu+V) = (1+\rho)^{-1}$，衡量有效利用的样本比例（Eq. 1.2）。 |
| Interference ratio ($\Phi_c$) | 干扰比 | 干扰事件期望总次数与目标事件期望次数之比（含未适应重复因子 $1+\bar\mu_i$，Eq. 4.2）。 |
| Projection model | 投影模型（突触前模型） | $Z$ 个细胞以突触前使用频次权重投射至单一累积细胞 $X$ 的计数模型（§3.1, Fig. 1）。 |
| Internal support model | 内部支持模型（Hebbian 模型） | 利用 $Z^2$ 条内部 Hebbian 兴奋突触记录成对共激活并以弥散抑制探测的计数模型（§3.2, Fig. 2）。 |
| Autapses | 自突触 | 神经元连向自身的突触，在支持模型全连接假设下等价于记录单细胞使用次数（§3.2）。 |
| Counting epoch | 计数周期 | 统计事件发生频次的时间窗口，与突触衰减时间尺度匹配可适应非平稳环境（§3, §6.4）。 |
| Trigger features | 触发特征 | 引起皮层神经元强烈响应的特定行为相关模式（原则 5，§6.3）。 |
| Habituation & attention | 习惯化与注意 | 分别通过提高阈值压低常见事件激活率、降低阈值抬高罕见重要事件激活率的动态机制（§6.3）。 |

---

## 全文中英对照 · Full-Text Bilingual Edition

**The Limits of Counting Accuracy in Distributed Neural Representations**

**A. R. Gardner-Medwin**
*Department of Physiology, University College London, London WC1E 6BT, U.K.*

**H. B. Barlow**
*Physiological Laboratory, Cambridge CB2 3EG, U.K.*

*Communicated by David Field*

**分布式神经表征中计数精度的极限**

**A. R. Gardner-Medwin**
*英国伦敦大学学院生理学系，伦敦 WC1E 6BT*

**H. B. Barlow**
*英国剑桥大学生理学实验室，剑桥 CB2 3EG*

*由 David Field 推荐发表*

### Abstract ｜ 摘要

Learning about a causal or statistical association depends on comparing frequencies of joint occurrence with frequencies expected from separate occurrences, and to do this, events must somehow be counted. Physiological mechanisms can easily generate the necessary measures if there is a direct, one-to-one relationship between significant events and neural activity, but if the events are represented across cell populations in a distributed manner, the counting of one event will be interfered with by the occurrence of others. Although the mean interference can be allowed for, there is inevitably an increase in the variance of frequency estimates that results in the need for extra data to achieve reliable learning. This lowering of statistical efficiency (Fisher, 1925) is calculated as the ratio of the minimum to actual variance of the estimates. We define two neural models, based on presynaptic and Hebbian synaptic modification, and explore the effects of sparse coding and the relative frequencies of events on the efficiency of frequency estimates. High counting efficiency must be a desirable feature of biological representations, but the results show that the number of events that can be counted simultaneously with 50% efficiency is fewer than the number of cells or 0.1–0.25 of the number of synapses (on the two models)—many fewer than can be unambiguously represented. Direct representations would lead to greater counting efficiency, but distributed representations have the versatility of detecting and counting many unforeseen or rare events. Efficient counting of rare but important events requires that they engage more active cells than common or unimportant ones. The results suggest reasons that representations in the cerebral cortex appear to use extravagant numbers of cells and modular organization, and they emphasize the importance of neuronal trigger features and the phenomena of habituation and attention.

学习因果关联或统计关联取决于将联合出现的频率与根据各自单独出现所预期的频率进行比较，而要做到这一点，就必须以某种方式对事件进行计数。如果重要事件与神经活动之间存在直接的一一对应关系，生理机制便能轻易产生所需的度量；但如果事件是以分布式方式在细胞群体中表征的，那么对一个事件的计数就会受到其他事件出现的干扰。尽管平均干扰量可以被校正扣除，但频率估计的方差仍不可避免地增大，从而导致需要额外的数据才能实现可靠的学习。这种统计效率（Fisher, 1925）的降低被计算为估计的最小方差与实际方差之比。我们基于突触前修饰和赫布突触修饰定义了两种神经模型，并探讨了稀疏编码以及事件相对频率对频率估计效率的影响。高计数效率必然是生物表征的一项理想特性，但结果表明，在两种模型下能够以 50% 效率同时计数的事件数量少于细胞总数，或仅为突触总数的 0.1–0.25——远少于能够无歧义表征的事件数量。直接表征能够带来更高的计数效率，但分布式表征具有检测并计数许多未预见或罕见事件的通用性。要对罕见但重要的事件进行高效计数，就需要它们比常见或不重要的事件动员更多的激活细胞。这些结果提示了大脑皮层中的表征为何似乎使用了极其庞大的细胞数量以及模块化组织的原因，并强调了神经元触发特征以及习惯化与注意现象的重要性。

### 1 Introduction ｜ 1 引言

The world we live in is highly structured, and to compete in it successfully, an animal has to be able to use the predictive power that this structure makes possible. Evolution has molded innate genetic mechanisms that help with the universal basics of finding food, avoiding predators, selecting habitats, and so forth, but much of the structure is local, transient, and stochastic rather than universal and fully deterministic. Higher animals greatly improve the accuracy of their predictions by learning about this statistical structure through experience: they learn what sensory experiences are associated with rewards and punishments, and they also learn about contingencies and relationships between sensory experiences even when these are not directly reinforced.

我们所生活的世界具有高度的结构性，为了在其中成功竞争，动物必须能够利用这种结构所提供的预测能力。进化塑造了先天的遗传机制，有助于应对觅食、躲避捕食者、选择栖息地等普遍的基础问题，但世界中的大部分结构是局部的、瞬时的和随机的，而非普遍且完全确定性的。高等动物通过经验学习这种统计结构，从而极大地提高了预测的准确性：它们不仅学习哪些感觉经验与奖赏和惩罚相关联，而且即使在没有直接强化的情况下，也会学习不同感觉经验之间的依存关系与关联。

Sensory inputs are graded in character and may provide weak or strong evidence for identification of a discrete binary state of the environment such as the presence or absence of a specific object. Such classifications are the data on which much simple inference is built and about which associations must be learned. Learning any association requires a quantitative step in which the frequency of a joint event is observed to be very different from the frequency predicted from the probabilities of its constituents. Without this step, associations cannot be reliably recognized, and inappropriate behavior could result from attaching too much importance to chance conjunctions or too little to genuine causal ones. Estimating a frequency depends in its turn on counting, using that word in the rather general sense of marking when a discrete event occurs and forming a measure of how many times it has occurred during some epoch.

感觉输入本质上是连续分级的，可为识别环境的离散二元状态（例如特定物体的存在或缺失）提供强弱不等的证据。这类分类正是许多简单推理赖以建立、且必须围绕其学习关联的数据基础。学习任何关联都需要一个定量步骤，即观察到联合事件的发生频率与根据其组成成分的概率所预测的频率存在显著差异。没有这一步，就无法可靠地识别关联，而对偶然巧合赋予过多重视或对真正因果联系重视不足，都可能导致不恰当的行为。频率估计反过来又依赖于计数——这里是在相当广义的意义上使用“计数”一词，即标记离散事件何时发生，并形成对其在某一周期内发生次数的度量。

Counting is thus a crucial prerequisite for all learning, but the form in which sensory experiences are represented limits how accurately it can be done. If there is at least one cell in a representation of the external world that fires in one-to-one relation to the occurrence of an event (i.e., if that event is directly represented according to our definitions—see Table 1), then there is no difficulty in seeing how physiological mechanisms within such a cell could generate an accurate measure of the event frequency. On the other hand, there is a problem when the events correspond to patterns on a set of neurons (i.e., with a distributed representation; see Table 1). In a distributed representation, a particular event causes a pattern of activity in several cells, but even when this pattern is unique, there is no unique element in the system that signals when the particular event occurs and does not signal at other times. Each cell active in any pattern is likely to be active for several different events during a counting epoch, so no part of the system is reliably active when, and only when, the particular event occurs.

因此，计数是一切学习的关键前提，但感觉经验的表征形式限制了计数所能达到的精度。如果在外部世界的表征中至少存在一个细胞，其放电与某一事件的发生呈一一对应关系（即按照我们的定义，该事件是直接表征的——见表 1），那么不难理解这类细胞内部的生理机制如何能够产生对该事件频率的精确度量。另一方面，当事件对应于一组神经元上的活动模式时（即采用分布式表征；见表 1），问题就出现了。在分布式表征中，特定事件会在若干细胞中引起一种活动模式，但即便该模式本身是唯一的，系统中也没有任何一个唯一元件会在该特定事件发生时发出信号而在其他时候不发出信号。在任意模式中激活的每一个细胞，在一个计数周期内都可能对多个不同事件保持激活，因此系统中没有任何部分能可靠地做到“当且仅当该特定事件发生时才激活”。

The interference that results from this overlap in distributed representations can be dealt with in two ways: (1) cells and connections can be devoted to identifying directly in a one-to-one manner when the patterns occur (i.e., a direct representation can be generated), or (2) the interference can be accepted and the frequency of occurrence of the distributed patterns estimated from the frequency of use of their individual active elements. The second procedure is likely to increase the variance of estimated counts, and distributed representation would be disadvantageous when this happens because the speed and reliability of learning would be impaired.

对于分布式表征中这种重叠所导致的干扰，可以通过两种方式加以应对：（1）专门投入细胞和连接，以一一对应的方式直接识别这些模式何时出现（即生成直接表征）；或者（2）接受这种干扰，并根据各个激活元件的使用频率来估计分布式模式的出现频率。第二种做法很可能会增大计数估计的方差，而一旦出现这种情况，分布式表征就会处于劣势，因为学习的速度与可靠性都将受到损害。

**Table 1: Definitions. ｜ 表 1：定义。**

| English Definition | 中文定义 |
|---|---|
| The *network* is a set of $Z$ binary cells. An *event*, relative to the network, is any stimulation that causes a specific activity vector (pattern of $W$ active and $Z - W$ inactive cells). This vector is the *representation* of the event. Repeated occurrence of a representation implies repetition of the same event, even if the external stimulus is different. | **网络**（*network*）是指由 $Z$ 个二元细胞组成的集合。相对于该网络而言，**事件**（*event*）是指任何引起特定活动向量（包含 $W$ 个激活细胞与 $Z - W$ 个非激活细胞的模式）的刺激。该向量即该事件的**表征**（*representation*）。某一表征的重复出现意味着同一事件的重复，即使外部刺激有所不同。 |
| A *direct* representation of an event contains at least one active cell that is active in no other event. The cells that directly represent an event in this way have a one-to-one relation between their activity and occurrences of the event. | 事件的**直接表征**（*direct* representation）至少包含一个在其他任何事件中均不激活的激活细胞。以这种方式直接表征某事件的细胞，其活动与该事件的发生之间存在一一对应关系。 |
| All other representations are *distributed* representations. Each active cell is active also in other events, and identification of an event requires interaction with more than one cell. *Compact* distributed representations employ relatively few cells to distinguish a given number ($N$) of events, close to the minimum $Z = \log_2(N)$. | 所有其他表征均为**分布式表征**（*distributed* representations）。每个激活细胞在其他事件中也会激活，且识别某一事件需要与不止一个细胞发生相互作用。**紧凑分布式表征**（*Compact* distributed representations）使用相对较少的细胞来区分给定数量（$N$）的事件，接近最小细胞数 $Z = \log_2(N)$。 |
| The *activity ratio* of a representation is the fraction of cells ($\alpha = W / Z$) that are active in it. A *sparse* representation has a low activity ratio. Direct representations are not necessarily sparse, though they must have extreme sparseness ($W = 1$) to represent the greatest possible number of distinct events ($Z$) on a network. | 表征的**激活率**（*activity ratio*）是指其中处于激活状态的细胞比例（$\alpha = W / Z$）。**稀疏表征**（*sparse* representation）具有较低的激活率。直接表征未必是稀疏的，但要在网络上表征尽可能多的不同事件（$Z$ 个），它必须具有极端稀疏性（$W = 1$）。 |
| Overlap between two representations is the number of shared active cells ($U$). | 两个表征之间的**重叠**（Overlap）是指它们共同激活的细胞数量（$U$）。 |
| *Counting* of an event means estimating how many times it has occurred during a *counting epoch*. Counting accuracy is limited by overlap and by the *interference ratio* (see equation 4.2), which in simple cases is the total number of occurrences of *interfering events* (i.e., events different from the counted event) divided by occurrences of the counted event. | 对事件的**计数**（*Counting*）是指估计它在一个**计数周期**（*counting epoch*）内发生了多少次。计数精度受限于重叠以及**干扰比**（*interference ratio*，见式 4.2）；在简单情形下，干扰比等于**干扰事件**（*interfering events*，即不同于被计数事件的其他事件）的总出现次数除以被计数事件的出现次数。 |

On the other hand, distributed representation is often regarded as a desirable feature of the brain because it brings the capacity to distinguish large numbers of events with relatively few cells (see, for instance, Hinton & Anderson, 1981; Rumelhart & McClelland, 1986; Hinton, McClelland, & Rumelhart, 1986; Churchland, 1986; Farah, 1994). With sparse distributed representations, networks can also operate as content-addressable memories that store and retrieve amounts of information approaching the maximum permitted by their numbers of modifiable elements (Willshaw, Buneman, & Longuet-Higgins, 1969; Gardner-Medwin, 1976).

另一方面，分布式表征常被视为大脑的一项优良特性，因为它赋予了系统用相对较少的细胞区分大量事件的能力（例如参见 Hinton & Anderson, 1981; Rumelhart & McClelland, 1986; Hinton, McClelland, & Rumelhart, 1986; Churchland, 1986; Farah, 1994）。借助稀疏分布式表征，网络还可以作为内容可寻址记忆来运作，其存储与提取的信息量接近于可修饰元件数量所允许的理论上限（Willshaw, Buneman, & Longuet-Higgins, 1969; Gardner-Medwin, 1976）。

Recently Page (2000) has emphasized some disadvantages of distributed representations and argued that connectionist models should include a “localist” component, but we are not aware of any detailed discussion of the potential loss of counting accuracy that results from overlap, so our goal in this article is to analyze this quantitatively. To give the analysis concrete meaning, we formulated two specific neural models of the way frequency estimates could be made. Neither is intended as a direct model of the way the brain actually counts, nor do we claim that counting is the sole function of any part of the brain, but the models help to identify issues that relate more to the nature of representations than to specific mechanisms. Counting is a necessary part of learning, and representations that could not support efficient counting could not support efficient learning.

近来 Page（2000）强调了分布式表征的一些缺点，并主张联结主义模型应当包含一个“局域主义”组分，但据我们所知，目前尚无针对重叠所导致的计数精度潜在损失的详细讨论，因此本文的目标就是对此进行定量分析。为了赋予分析以具体含义，我们构建了两种关于如何进行频率估计的具体神经模型。这两种模型均不旨在直接刻画大脑实际进行计数的方式，我们也不声称计数是大脑任何部位的唯一功能，但这些模型有助于识别更多关乎表征本质而非具体机制的问题。计数是学习不可或缺的组成部分，无法支持高效计数的表征也就不可能支持高效的学习。

We express our results in terms of the reduction in statistical efficiency (Fisher, 1925) of these models, since this reveals the practical consequences of the loss of counting accuracy in terms of the need for more experience before an association or contingency can be learned reliably. We do not know of any experimental measures of the statistical efficiency of a learning task, but it has a long history in sensory and perceptual psychology where, for biologically important tasks, the efficiencies are often surprisingly high (Rose, 1942; Tanner & Birdsall, 1958; Jones, 1959; Barlow, 1962; Barlow & Reeves, 1979; Barlow & Tripathy, 1997).

我们用这些模型的统计效率（Fisher, 1925）下降来表述结果，因为这揭示了计数精度损失的实际后果——即在可靠地学会一种关联或依存关系之前需要积累更多的经验。我们尚不知晓有关学习任务统计效率的实验测量，但这一概念在感觉与知觉心理学中有着悠久的历史；在那些具有重要生物学意义的任务中，统计效率往往高得令人惊讶（Rose, 1942; Tanner & Birdsall, 1958; Jones, 1959; Barlow, 1962; Barlow & Reeves, 1979; Barlow & Tripathy, 1997）。

From our analysis we conclude that compact distributed representations (i.e., ones with little redundancy) enormously reduce the efficiency of counting and must therefore slow reliable learning, but this is not the case if they are redundant, having many more cells than are required simply for representation. The analysis enables us to identify principles for sustaining high efficiency in distributed representations, and we have confirmed some of the calculations through simulation. We think these results throw light on the complementary advantages of distributed and direct representation.

通过分析，我们得出结论：紧凑分布式表征（即几乎没有冗余的表征）会极大地降低计数效率，因而必然拖慢可靠学习的速度；但如果分布式表征是冗余的——即拥有的细胞数量远超单纯用于表征所需的数量——则不会如此。这一分析使我们能够识别出在分布式表征中维持高效率的原则，并且我们通过仿真验证了其中的部分计算结果。我们认为，这些结果阐明了分布式表征与直接表征之间的互补优势。

#### 1.1 The Statistical Efficiency of Counting ｜ 1.1 计数的统计效率

The events we experience are often determined by chance, and it is their probabilities that matter for the determination of optimal behavior. Probability estimates must be based on finite samples of events, with inherent variability, and accurate counting is advantageous insofar as it helps to make the most efficient use of such samples. For simplicity, we analyze the common situation in which the numbers of events follow (at least approximately) a Poisson distribution about the mean, or expected, value. The variance is then equal to the mean ($\mu$), and the coefficient of variation (i.e., standard deviation divided by mean) is $1/\sqrt{\mu}$.

我们所经历的事件往往受偶然性支配，而对于确定最优行为而言，真正重要的是它们的发生概率。概率估计必须基于具有固有变异性的有限事件样本，而精确计数的优势正在于它有助于最有效地利用这些样本。为简便起见，我们分析这样一种常见情形：事件发生次数（至少近似地）围绕均值（即期望值）服从泊松分布。此时方差等于均值（$\mu$），而变异系数（即标准差除以均值）为 $1/\sqrt{\mu}$。

A good algorithm for counting is unbiased; on average it gives the actual number within the sample, but it may nevertheless introduce a variance $V$. (See Table 2 for a listing of the symbols used in this article.) This variance arises within the nervous system, in a manner quite distinct from the Poisson variance whose origin is in the environment; we assume they are independent and therefore sum to a total variance $V + \mu$. It is convenient to consider the fractional increase of variance, caused by the algorithm in a particular context, which we call the *relative variance* ($\rho$):

一个良好的计数算法应当是无偏的：在平均意义上它给出样本中的实际次数，但即便如此，它仍可能引入一个方差 $V$。（本文所使用的符号清单见表 2。）这种方差产生于神经系统内部，与源于环境的泊松方差截然不同；我们假定二者相互独立，因此相加得到总方差 $V + \mu$。考察算法在特定情境下所引起的方差相对增量会非常方便，我们将其称为**相对方差**（*relative variance*，$\rho$）：

$$
\rho = V / \mu. \tag{1.1}
$$

Adding variance to a probability estimate has a similar effect to making do with a smaller sample, with a larger coefficient of variation. Following Fisher (1925) we define efficiency $e$ as the fraction of the sample that is effectively made use of:

向概率估计中引入额外方差的效果，类似于被迫使用更小的样本，从而导致更大的变异系数。沿用 Fisher（1925）的定义，我们将统计效率 $e$ 定义为样本中被有效利用的比例：

$$
e = \mu / (\mu + V) = (1 + \rho)^{-1}. \tag{1.2}
$$

Efficiency is a direct function of $\rho$, and if $\rho > 1$, then $e < 50\%$, which means that the time and resources required to gather reliable data will be more than two times greater than is in principle achievable with an ideal algorithm. If $\rho \ll 1$, then efficiency is nearly 100% and there would be little to gain from a better algorithm in the same situation.

统计效率是 $\rho$ 的直接函数：如果 $\rho > 1$，则 $e < 50\%$，这意味着收集可靠数据所需的时间和资源将是理想算法在原则上所能达到的最小需求的两倍以上。如果 $\rho \ll 1$，则效率接近 100%，在相同情境下采用更好的算法也几乎无利可图。

**Table 2: Principal Symbols Employed. ｜ 表 2：主要符号表。**

| Symbol ｜ 符号 | Meaning (English) | 含义（中文） |
|---|---|---|
| $Z$ | number of binary cells in the network | 网络中二元细胞的数量 |
| $P_i$ | a binary pattern (or vector) of activity on the network | 网络上的二元活动模式（或向量） |
| $E_i$ | an event causing the pattern $P_i$ (its representation) | 引起模式 $P_i$（其表征）的事件 |
| $N$ | the number of such distinct events that may occur with finite probability during a counting epoch | 在一个计数周期内可能以有限概率发生的此类不同事件的数量 |
| $W_i$ | number of active cells in the representation of $E_i$ | 事件 $E_i$ 表征中的激活细胞数 |
| $\alpha_i = W_i / Z$ | activity ratio for the representation of $E_i$ | 事件 $E_i$ 表征的激活率 |
| $U_{ij}$ | overlap (i.e., number of shared active cells) between $P_i, P_j$ | 模式 $P_i$ 与 $P_j$ 之间的重叠（即共同激活细胞数） |
| $\mu_i$ | expectation of the number of occurrences of $E_i$ in a counting epoch | 事件 $E_i$ 在一个计数周期内出现次数的期望值 |
| $m_i$ | actual number of occurrences of $E_i$ | 事件 $E_i$ 的实际出现次数 |
| $M = \sum_i m_i$ | total number of event occurrences within the counting epoch | 计数周期内事件出现的总次数 |
| $V$ | variance introduced in estimating a count $m$ | 估计计数 $m$ 时引入的方差 |
| $\rho = V / \mu$ | relative variance, that is, the variance of the estimate of $m$ relative to the intrinsic Poisson variance of $m$ ($= \mu$) | 相对方差，即 $m$ 的估计方差相对于 $m$ 固有泊松方差（$= \mu$）的比值 |
| $e = \mu / (\mu + V)$ | efficiency in estimating $\mu$, given the variance $V$ in counting a sample | 在对样本计数存在方差 $V$ 时估计 $\mu$ 的统计效率 |
| $\Phi_c$ | interference ratio while counting $E_c$ (see equation 4.2) | 计数事件 $E_c$ 时的干扰比（见式 4.2） |
| $\langle y \rangle$ | the statistical expectation of any variable $y$ | 任意变量 $y$ 的统计期望 |
| $\{y_i\}$ | the set of $y_i$ for all possible values of $i$ | $i$ 取所有可能值时的 $y_i$ 集合 |
| $\hat{y}$ | an estimate of $y$ | $y$ 的估计值 |

### 2 A Simple Illustration ｜ 2 简单示例

As an illustration of the problem, consider how to count the occurrences of a particular letter (e.g., *A*) in a sequence of letters forming some text. If *A* has a direct representation in the sense that an element is active when and only when *A* occurs (as on a keyboard), then it is easy to count the occurrences of *A* with precision. But if *A* is represented by a distinctive pattern of active elements (as in the ASCII code), then the problem is to infer from counts of usage of individual elements whether and how often *A* has occurred. The ASCII code is compact, with 127 keyboard and control characters distinguished on just 7 bits. Obviously 7 usage counts cannot in general provide enough information to infer 127 different counts precisely. The result is underdetermined except for a few simple cases. In general there is only a statistical relation between the occurrence of letters and the usage of their representational elements, and our problem is to calculate, for cases ranging from direct representations to compact codes, how much variance is added when inferring these frequencies.

为了直观说明这一问题，考虑如何在构成一段文本的字母序列中计数某一特定字母（例如 *A*）的出现次数。如果 *A* 具有直接表征——即某个元件当且仅当 *A* 出现时才处于激活状态（如同键盘上的按键那样）——那么就能轻松而精确地统计 *A* 的出现次数。但如果 *A* 是由激活元件的一种独特模式来表征的（如同 ASCII 码那样），问题就变成了如何根据各个单独元件的使用次数计数来推断 *A* 是否出现以及出现了多少次。ASCII 码是紧凑的，仅用 7 个比特就区分了 127 个键盘字符与控制字符。显然，7 个使用次数计数通常无法提供足够的信息来精确反推出 127 个不同的计数结果。除少数简单情形外，该问题是欠定的。一般而言，字母的出现与其表征元件的使用之间仅存在统计关系，而我们的任务就是计算在从直接表征到紧凑编码的各类情形下，推断这些频率时会增加多少方差。

Note that seven specific subsets of characters have a one-to-one relation to activity on individual bits in the code. For example, the least significant bit is active for a set including the characters *ACEG* as well as many others. Such subsets have special significance because the summed occurrences of events in them are easily computed on the corresponding bit. In the ASCII code, they are generally not subsets of particular interest, but in the brain, it would be advantageous for them to correspond to categories of events that can be grouped together for learning. This would improve generalization, increase the sample size for learning about the categories, and reduce the consequences of overlap errors. Our analysis ignores the benefit from such organization and assumes that the representations of different events are randomly related, though we discuss this further in section 6.2.

请注意，有七个特定的字符子集与该编码中单个比特的活动呈一一对应关系。例如，最低有效位对一个包含字符 *ACEG* 以及许多其他字符的集合处于激活状态。这类子集具有特殊意义，因为其中事件的总出现次数可以很容易地在对应的比特上计算出来。在 ASCII 码中，它们通常并不是特别受关注的子集，但在大脑中，若它们能对应于可以归为一类进行学习的事件类别，则会非常有利。这样做能够改善泛化能力、增大用于学习这些类别的样本量，并减轻重叠误差的后果。我们的分析忽略了此类组织方式带来的益处，而是假定不同事件的表征之间是随机相关的，不过我们会在第 6.2 节中对此作进一步讨论。

The conversion of directly represented key presses into a distributed ASCII code is certainly not advantageous for the purpose of counting characters. The events that the brain must count, however, are not often directly represented at an early stage, nor do they occur one at a time in a mutually exclusive manner, as do typed characters. Each event may arouse widespread and varied activity that requires much neural computation before it is organized in a consistent form, suitable for counting and learning. We assume here that perceptual mechanisms exploit the redundancy of sensory messages and generate suitable inputs for our models as outlined below and discussed later (in section 6). These simplifications enable us to focus on the limitations of counting accuracy that arise even under relatively ideal conditions.

就字符计数而言，将直接表征的按键动作转换为分布式的 ASCII 码当然毫无优势。然而，大脑必须计数的事件在早期阶段往往并非直接表征的，也不像键入的字符那样以互斥的方式一次只发生一个。每个事件都可能引发广泛而多样的神经活动，需要经过大量神经计算，才能被组织成适合计数和学习的一致形式。我们在此假定，知觉机制利用感觉信息的冗余性，为我们的模型生成合适的输入，具体如下文所述并在后文（第 6 节）中进一步讨论。这些简化使我们能够聚焦于即便在相对理想条件下依然会出现的计数精度局限。

### 3 Formal Definition of the Task ｜ 3 任务的形式化定义

Consider a set of $Z$ binary cells (see Figure 1) on which is generated, one at a time, a sequence of patterns of activity belonging to a set $\{P_1, \dots, P_N\}$ that correspond to $N$ distinct categorizations of the environment described as events $\{E_1, \dots, E_N\}$. The patterns (binary vectors) are said to represent the events. Each pattern $P_i$ is an independent random selection of $W_i$ active cells out of the $Z$ cells, with the activity ratio $\alpha_i = W_i / Z$. The corresponding vector $\{x_{i1}, \dots, x_{iZ}\}$ has elements $1$ or $0$ where cells are active or inactive in $P_i$. The active cells in two different patterns $P_i, P_j$ overlap by $U_{ij}$ cells ($U_{ij} \ge 0$), where

考虑一组由 $Z$ 个二元细胞组成的集合（见图 1），其上每次生成一个活动模式，形成属于集合 $\{P_1, \dots, P_N\}$ 的活动模式序列，分别对应于描述为事件 $\{E_1, \dots, E_N\}$ 的 $N$ 种不同的环境分类。这些模式（二元向量）被称为这些事件的**表征**。每个模式 $P_i$ 是从 $Z$ 个细胞中独立随机选取的 $W_i$ 个激活细胞，其激活率为 $\alpha_i = W_i / Z$。对应的向量 $\{x_{i1}, \dots, x_{iZ}\}$ 在细胞于 $P_i$ 中激活或未激活的位置上分别取元素 $1$ 或 $0$。两个不同模式 $P_i, P_j$ 中的激活细胞有 $U_{ij}$ 个细胞发生重叠（$U_{ij} \ge 0$），其中

$$
U_{ij} = \sum_{k=1, Z} (x_{ik} x_{jk}).
$$

**Figure 1:** Outline of the projection model. Sets of binary cells (for example, those marked by ellipses) are activated when there are repeatable sensory or neural events. The frequency of occurrence of a particular event $E_c$ (with its active cells black) is estimated from activation of an accumulator cell $X$ when $E_c$ is represented at the time of testing. Synaptic weights onto $X$ are proportional to the usage of individual cells. Additional circuitry (not shown) counts the number of active cells $W_c$ and estimates both the average number of active cells and the total number of events ($M$) during the counting period.

**图 1：** 投射模型示意图。当出现可重复的感觉事件或神经事件时，若干组二元细胞（例如图中椭圆所标示的集合）会被激活。特定事件 $E_c$（其激活细胞以黑色标出）的出现频率，通过在测试时呈现 $E_c$ 的表征并测量累加器细胞 $X$ 的激活程度来估计。投射至 $X$ 的突触权重与各个细胞的使用次数成正比。额外的神经回路（图中未示出）负责统计激活细胞数 $W_c$，并估计计数期间的平均激活细胞数以及事件总次数（$M$）。

Note that two different events may occasionally have identical representations, since these are assigned at random.

请注意，由于表征是随机分配的，两个不同的事件偶尔可能具有完全相同的表征。

Consider an epoch during which the total number of occurrences $\{m_i\}$ of events $\{E_i\}$ can be treated as independent Poisson variables with expectations $\{\mu_i\}$. The totals $M$ and $\mu_T$ are defined as $M = \sum_i (m_i)$ and $\mu_T = \sum_i (\mu_i)$. The task we define is to estimate, using only plausible neural mechanisms, the actual number of occurrences ($m_c$) of representations of an individual event $E_c$ when this event is identified by a test presentation after the counting epoch. We suppose that the system can employ an accurate count of the total occurrences ($M$) summed over all events during the epoch, and also the average activity ratio $\bar{\alpha}$ during the epoch:

考虑这样一个计数周期：在此期间，事件 $\{E_i\}$ 的出现次数 $\{m_i\}$ 可视为以 $\{\mu_i\}$ 为期望的相互独立的泊松随机变量。总次数 $M$ 与总期望 $\mu_T$ 分别定义为 $M = \sum_i (m_i)$ 与 $\mu_T = \sum_i (\mu_i)$。我们所定义的任务是：在计数周期结束后通过一次测试呈现来指明某一特定事件 $E_c$，要求仅利用合理的神经机制来估计该事件 $E_c$ 的表征在周期内的实际出现次数（$m_c$）。我们假设系统能够利用整个周期内所有事件出现次数的精确总和（$M$），以及该周期内的平均激活率 $\bar{\alpha}$：

$$
\bar{\alpha} = \sum_i (m_i \alpha_i) / M. \tag{3.1}
$$

We require specific and neurally plausible models of the way the task is done, and these are described in the next two sections. The first model (in section 3.1) is based on modifiable projections from the cells of a representation. They support counting by increasing effectiveness in proportion to presynaptic usage, though associative changes or habituation might alternatively support learning or novelty detection with similar constraints. The second model (in section 3.2) is based on changes of internal support for a pattern of activation. This greatly adds to the number of variables available to store relevant information by involving modifiable synapses between elements of a distributed representation, analogous to the rich interconnections of the cerebral cortex.

我们需要针对完成该任务的方式构建具体且符合神经生物学合理性的模型，这将在接下来的两节中加以阐述。第一个模型（第 3.1 节）基于从表征细胞发出的可修饰投射。它们通过使突触效能与突触前使用次数成比例地增强来支持计数，不过联想性变化或习惯化也可在类似约束下替代性地支持学习或新异性检测。第二个模型（第 3.2 节）基于对某一激活模式的内部支持强度的变化。该模型通过在分布式表征的各元件之间引入可修饰突触（类似于大脑皮层中丰富的内部互连），大大增加了可用于存储相关信息的变量数量。

Readers wishing to skip the mathematical derivations in sections 3.1 and 3.2 should look at their initial paragraphs with Figures 1 and 2 and proceed to section 4.

希望跳过第 3.1 节与第 3.2 节数学推导的读者，可以浏览这两节的开头段落以及图 1 和图 2，然后直接跳至第 4 节。

#### 3.1 The Projection Model ｜ 3.1 投射模型

This model (see Figure 1) estimates $m_c$ by obtaining a sum $S_c$ of the usage, during the epoch, of all those cells that are active in the representation of $E_c$. This computation is readily carried out with a single accumulator cell $X$ (see Figure 1) onto which project synapses from all the $Z$ cells.

该模型（见图 1）通过求取在统计时期内 $E_c$ 表征中所有激活细胞的使用次数之和 $S_c$ 来估计 $m_c$。这一计算可方便地由单个累加器细胞 $X$（见图 1）完成，所有 $Z$ 个细胞的突触均投射到该细胞上。

The strengths of these synapses increase in proportion to their usage. When the event $E_c$ is presented in a test situation after the end of an epoch of such counting, the summed activation onto $X$ gives the desired total:

这些突触的强度与其使用次数成正比地增强。在此类计数的统计时期结束后，于测试情境下呈现事件 $E_c$ 时，投射到 $X$ 上的总激活量即给出所需的总和：

$$
\begin{aligned}
S_c &= \sum_{\text{cells } k} \left( x_{ck} \sum_{\text{events } j} (x_{jk} m_j) \right) \\
&= m_c W_c + \sum_{\text{events } j \neq c} (m_j U_{jc}).
\end{aligned} \tag{3.2}
$$

If there were no interference from overlap between active cells in $E_c$ and in any other events occurring during the epoch (i.e., if $m_j = 0$ for all $j$ for which $U_{jc} > 0$), then $S_c = m_c W_c$. In this situation, $S_c / W_c$ gives a precise estimate of $m_c$ and is easily computed since $W_c$ is the number of cells active during the test presentation of $E_c$. In general, $S_c$ will be larger than $m_c W_c$ due to overlap between event representations. An adjustment for this can be made on the basis of the total number of events $M$ and the average activity ratio $\bar{\alpha}$, yielding a revised sum $S'_c$:

如果在统计时期内，$E_c$ 中的激活细胞与任何其他发生事件中的激活细胞之间均不存在重叠干扰（即对于所有满足 $U_{jc} > 0$ 的 $j$ 均有 $m_j = 0$），则 $S_c = m_c W_c$。在此情形下，$S_c / W_c$ 给出了 $m_c$ 的精确估计，并且由于 $W_c$ 是测试呈现 $E_c$ 时处于激活状态的细胞数，因而易于计算。一般情况下，由于事件表征之间的重叠，$S_c$ 会大于 $m_c W_c$。可以依据总事件数 $M$ 和平均激活率 $\bar{\alpha}$ 对此进行校正，得到修正后的总和 $S'_c$：

$$
S'_c = S_c - M W_c \bar{\alpha}. \tag{3.3}
$$

Expansion using equations 3.1 and 3.2 yields:

利用式 (3.1) 和式 (3.2) 展开可得：

$$
S'_c = m_c W_c (1 - \alpha_c) + \sum_{\text{events } j \neq c} (m_j (U_{jc} - \alpha_j W_c)). \tag{3.4}
$$

The expectation of each term in the sum in equation 3.4 is zero, since $\langle U_{jc} \rangle = \alpha_j W_c$ and the covariance for variations of $m_j$ and $U_{jc}$ is zero since they are determined by independent processes. An unbiased estimate $\hat{m}_c$ of $m_c$ is therefore given by:

式 (3.4) 求和中的每一项期望均为零，因为 $\langle U_{jc} \rangle = \alpha_j W_c$，且 $m_j$ 与 $U_{jc}$ 由相互独立的过程决定，它们变动的协方差为零。因此，$m_c$ 的无偏估计 $\hat{m}_c$ 由下式给出：

$$
\hat{m}_c = S'_c / (W_c (1 - \alpha_c)). \tag{3.5}
$$

To calculate the reliability and statistical efficiency of this estimate $\hat{m}_c$, we need to know the variance of $S'_c$ due to the interference terms in equation 3.4. This is simplified by the facts that $m_j$ and $U_{jc}$ vary independently and that $\langle U_{jc} \rangle = \alpha_j W_c$:

为了计算这一估计值 $\hat{m}_c$ 的可靠性和统计效率，我们需要求得由式 (3.4) 中干扰项引起的 $S'_c$ 的方差。由于 $m_j$ 与 $U_{jc}$ 相互独立地变化，且 $\langle U_{jc} \rangle = \alpha_j W_c$，该计算得以简化：

$$
\mathrm{Var}(S'_c) = \sum_{j \neq c} (\langle m_j \rangle^2 \mathrm{Var}(U_{jc}) + \mathrm{Var}(U_{jc}) \mathrm{Var}(m_j)). \tag{3.6}
$$

$U_{jc}$ has a hypergeometric distribution, close to a binomial distribution, with expectation $\alpha_j W_c$ and variance $\alpha_j (1 - \alpha_j)(1 - \alpha_c)(1 - 1/Z)^{-1} W_c$. Substituting these values and $\langle m_j \rangle = \mathrm{Var}(m_j) = \mu_j$ for the Poisson distribution of $m_j$ we obtain:

$U_{jc}$ 服从超几何分布（接近二项分布），其期望为 $\alpha_j W_c$，方差为 $\alpha_j (1 - \alpha_j)(1 - \alpha_c)(1 - 1/Z)^{-1} W_c$。将这些值以及 $m_j$ 泊松分布所满足的 $\langle m_j \rangle = \mathrm{Var}(m_j) = \mu_j$ 代入上式，可得：

$$
\mathrm{Var}(S'_c) = W_c \sum_{j \neq c} (\alpha_j (1 - \alpha_j)(1 - \alpha_c)(1 - 1/Z)^{-1} (\mu_j + \mu_j^2)). \tag{3.7}
$$

Note that this analysis includes two sources of uncertainty in estimates of $m_c$: variation of the frequencies of interfering events around their means and uncertainty of the overlap of representations of individual interfering events. The overlaps between different representations are strictly fixed quantities for a given nervous system, so this source of variation does not contribute if the nervous system can adapt appropriately. Results of calculations are therefore given for both the full variance (see equation 3.7) and the expectation value of $\langle \mathrm{Var}_m(S'_c) \rangle$ when $\{U_{jc}\}$ is fixed—that is, for variations of $\{m_j\}$ alone. This modified result is obtained as follows. Instead of equation 3.6, we have the variance of $S'_c$ (see equation 3.4) due to variations of $\{m_j\}$ alone:

请注意，这一分析包含了 $m_c$ 估计中的两个不确定性来源：干扰事件频次围绕其均值的波动，以及各个干扰事件表征重叠的不确定性。对于给定的神经系统而言，不同表征之间的重叠量是严格固定的量，因此如果神经系统能够进行适当适应，这一变异来源便不会产生贡献。因此，计算结果既给出了完整方差（见式 3.7），也给出了 $\{U_{jc}\}$ 固定时——即仅考虑 $\{m_j\}$ 波动时——$\langle \mathrm{Var}_m(S'_c) \rangle$ 的期望值。这一修正结果的推导如下。替代式 (3.6)，仅由 $\{m_j\}$ 波动引起的 $S'_c$（见式 3.4）的方差为：

$$
\mathrm{Var}_m(S'_c) = \sum_{j \neq c} ((U_{jc} - \alpha_j W_c)^2 \mu_j). \tag{3.8}
$$

This depends on the particular (fixed) values of $\{U_{jc}\}$, but we can calculate its expectation for randomly selected representations:

这取决于 $\{U_{jc}\}$ 的具体（固定）取值，但我们可以计算其在随机选取表征下的期望：

$$
\begin{aligned}
\langle \mathrm{Var}_m(S'_c) \rangle &= \sum_{j \neq c} ((\langle U_{jc}^2 \rangle - 2\alpha_j W_c \langle U_{jc} \rangle + \alpha_j^2 W_c^2) \mu_j) \\
&= W_c \sum_{j \neq c} (\alpha_j (1 - \alpha_j)(1 - \alpha_c)(1 - 1/Z) \mu_j).
\end{aligned} \tag{3.9}
$$

This expression is similar to equation 3.7, omitting the terms $\mu_j^2$. Note that if $\mu_j \ll 1$ for all events that might occur, the difference between the two expressions is negligible. This corresponds to a situation where there may be many possible interfering events, but each one has a low probability of occurrence. The variance does not then depend on whether individual overlaps are fixed and known, since the events that occur are themselves unpredictable.

该表达式与式 (3.7) 相似，只是略去了 $\mu_j^2$ 项。需要注意的是，如果所有可能发生的事件均满足 $\mu_j \ll 1$，则这两个表达式之间的差异可以忽略不计。这对应于存在大量潜在干扰事件、但每个事件发生概率都很低的情形。此时，方差并不取决于单个重叠量是否固定且已知，因为实际发生的事件本身就是不可预测的。

The relative variance $\rho$ (see equation 1.1) for an estimate $\hat{m}_c$ of a desired count is obtained by dividing the results in equations 3.7 and 3.9 first by the square of the divisor in equation 3.5 $(W_c (1 - \alpha_c))^2$ and then by the expectation of the count $\mu_c$. Square brackets are used to denote the terms in equation 3.7 due to overlap variance that are omitted in equation 3.9:

目标计数的估计值 $\hat{m}_c$ 的相对方差 $\rho$（见式 1.1），可通过将式 (3.7) 和式 (3.9) 的结果先除以式 (3.5) 中除数的平方 $(W_c (1 - \alpha_c))^2$，再除以计数的期望 $\mu_c$ 而得到。方括号用于表示式 (3.7) 中由重叠方差引起、而在式 (3.9) 中被略去的项：

$$
\rho(\hat{m}_c) = \frac{1}{(Z - 1)} \times \frac{\sum_{j \neq c} (\alpha_j (1 - \alpha_j)(\mu_j [+\mu_j^2]))}{\alpha_c (1 - \alpha_c)\mu_c}. \tag{3.10}
$$

#### 3.2 The Internal Support Model ｜ 3.2 内部支持模型

In the projection model, the stored variables correspond to the usage of individual cells. The number of such variables is restricted to the number of cells $Z$, and this is a limiting factor in inferring event frequencies. The second model takes advantage of the greater number of synapses connecting cells, which in the cerebral cortex can exceed the number of cells by factors of $10^3$ or more. The numbers of pairings of pre- and postsynaptic activity can be stored by Hebbian mechanisms and yield substantially independent information at separate synapses (Gardner-Medwin, 1969). The number of stored variables for a task analogous to counting is greatly increased, though at the cost of more complex mechanisms for handling the information.

在投射模型中，所存储的变量对应于单个细胞的使用次数。这类变量的数量受限于细胞总数 $Z$，这是推断事件频次的一个制约因素。第二种模型利用了连接细胞的更大量突触——在大脑皮层中，突触数量可超过细胞数量 $10^3$ 倍甚至更多。突触前与突触后活动配对的次数可通过赫布（Hebbian）机制加以存储，并在不同突触处产生基本相互独立的信息（Gardner-Medwin, 1969）。用于类似计数任务的存储变量数量因此大幅增加，尽管代价是需要更复杂的信息处理机制。

The support model (see Figure 2) employs excitatory synapses that acquire strengths proportional to the number of times the pre- and postsynaptic cells have been active together during events experienced in a counting epoch. Full connectivity ($Z^2$ synapses counting all possible pairings of activity) is assumed here in order to establish optimum performance, though the same principles would apply in a degraded manner with sparse connectivity. During test presentation of the counted event $E_c$, the potentiated synapses between its active cells act in an autoassociative manner to give excitatory support for maintenance of the representation (Gardner-Medwin, 1976, 1989). The extent of this internal excitatory support depends substantially on whether, and how often, $E_c$ has been active during the epoch. Interference is caused by overlapping events, just as with the projection model, though with less impact because the shared fraction of pairings of cell activity is, with sparse representations, much less than the shared fraction of active cells.

支持模型（见图 2）采用兴奋性突触，其突触强度与在一个计数时期内所经历的事件中突触前与突触后细胞共同激活的次数成正比。为确立最优性能，此处假定为全连接（即 $Z^2$ 个突触对所有可能的活动配对进行计数），不过在稀疏连接条件下相同的原理亦适用，只是性能会有所下降。在测试呈现待计数事件 $E_c$ 期间，其激活细胞之间得到增强的突触以自联想（autoassociative）方式发挥作用，为维持该表征提供兴奋性支持（Gardner-Medwin, 1976, 1989）。这种内部兴奋性支持的程度在很大程度上取决于 $E_c$ 在该时期内是否激活过以及激活了多少次。与投射模型一样，干扰来自重叠事件，但其影响更小，因为在稀疏表征下，细胞活动配对的共享比例远小于激活细胞的共享比例。

Measurement of internally generated excitation requires appropriate external handling of the cell population (see Figure 2). In principle, the whole histogram of internal excitation onto different cells can be established by imposing fluctuating levels of diffuse inhibition along with activation of the pattern representing $E_c$. Our analysis requires just the total (or average) excitation onto the cells of $E_c$ (see Equation 3.11). The neural dynamics may introduce practical limitations on the accuracy of such a measure in a given period of time, so our results represent an upper bound on performance employing this model.

测量内部产生的兴奋需要对该细胞群体进行适当的外部调控（见图 2）。原则上，在激活表征 $E_c$ 的模式的同时施加波动水平的弥散性抑制，便可以测得投射到不同细胞上的内部兴奋的完整直方图。我们的分析仅需要投射到 $E_c$ 细胞上的总兴奋量（或平均兴奋量，见式 3.11）。神经动力学可能会对给定时间内这种测量的精度带来实际限制，因此我们的结果代表了采用该模型时所能达到的性能上界。

**Figure 2:** Outline of the internal support model. Internal excitatory synapses within the network measure the frequency of co-occurrences of activity in pairs of cells by a Hebbian mechanism. On a test representation of the event $E_c$ to be counted (indicated by the hatched active cells), the total of the internal activation stabilizing the active pattern is estimated by testing the effect of a diffuse inhibitory influence on the number of active cells.

**图 2：** 内部支持模型示意图。网络内部的兴奋性突触通过赫布机制度量细胞对共同激活的频次。当测试呈现待计数事件 $E_c$ 的表征（以斜线阴影激活细胞表示）时，通过检验弥散性抑制作用对激活细胞数量的影响，来估计稳定该激活模式的内部激活总量。

We restrict the analysis for simplicity to situations with equal activity ratios for all events ($\alpha_j \equiv \alpha$; $W_j \equiv W$) and full connectivity. Each of $Z$ cells is connected to every other cell with Hebbian synapses counting pre- and postsynaptic coincidences, including autapses that effectively count individual cell usage. Analysis follows the same lines as for the projection model (see section 3.1), and only the principal results are stated here, with some steps omitted.

为简便起见，我们将分析限定于所有事件具有相等激活率（$\alpha_j \equiv \alpha$；$W_j \equiv W$）且网络为全连接的情形。$Z$ 个细胞中的每一个均通过赫布突触与其他所有细胞相连，以计数突触前与突触后的同时激活，其中也包括实质上对单个细胞使用次数进行计数的自突触（autapses）。分析思路与投射模型（见第 3.1 节）相同，此处略去部分推导步骤，仅陈述主要结果。

When $E_c$ is presented as a test stimulus, the total excitation $Q_c$ from one cell to another within $E_c$ is given, analogous to equation 3.2, by:

当 $E_c$ 作为测试刺激呈现时，与式 (3.2) 类似，$E_c$ 内部细胞之间相互传递的总兴奋量 $Q_c$ 由下式给出：

$$
Q_c = m_c W^2 + \sum_{\text{events } j \neq c} (m_j U_{jc}^2). \tag{3.11}
$$

A corrected value $Q'_c$ is calculated to allow for average levels of interference:

计算校正值 $Q'_c$ 以扣除平均干扰水平：

$$
Q'_c = Q_c - M \alpha W (\alpha W + 1 - 2\alpha)(1 - 1/Z)^{-1}. \tag{3.12}
$$

This has expectation equal to $m_c W^2 (1 - \alpha)(1 + \alpha - 2/Z)(1 - 1/Z)^{-1}$ so we can obtain an unbiased estimate of $m_c$ as follows:

其期望等于 $m_c W^2 (1 - \alpha)(1 + \alpha - 2/Z)(1 - 1/Z)^{-1}$，因此我们可以如下获得 $m_c$ 的无偏估计：

$$
\hat{m}_c = Q'_c / (W^2 (1 - \alpha)(1 + \alpha - 2/Z)(1 - 1/Z)^{-1}). \tag{3.13}
$$

The full variance of $Q'_c$ is calculated as for $S'_c$ (see equation 3.6), taking account of the independent Poisson distributions for the numbers of interfering events $\{m_j\}$ and hypergeometric distributions for the overlaps $\{U_{jc}\}$:

$Q'_c$ 的完整方差的计算方式与 $S'_c$（见式 3.6）相同，其中考虑了干扰事件发生次数 $\{m_j\}$ 的独立泊松分布以及重叠量 $\{U_{jc}\}$ 的超几何分布：

$$
\mathrm{Var}(Q'_c) = \mathrm{Var}(U_{jc}^2) \sum_{j \neq c} (\mu_j + \mu_j^2). \tag{3.14}
$$

The algebraic expansion of $\mathrm{Var}(U_{jc}^2)$ is complex, but is simplified with the terminology $F_{(r)} = (W! / (W - r)!)^2 (Z - r)! / Z!$:

$\mathrm{Var}(U_{jc}^2)$ 的代数展开式较为复杂，但借助记号 $F_{(r)} = (W! / (W - r)!)^2 (Z - r)! / Z!$ 可得以简化：

$$
\mathrm{Var}(U_{jc}^2) = (F_{(4)} + 6 F_{(3)} + 7 F_{(2)} + F_{(1)} - (F_{(2)} + F_{(1)})^2). \tag{3.15}
$$

The relative variance for the frequency estimate $\hat{m}_c$ (see equation 3.13) can then be written as:

频次估计值 $\hat{m}_c$（见式 3.13）的相对方差于是可写作：

$$
\rho(\hat{m}_c) = \frac{\xi}{Z^2} \times \frac{\mu_I}{\mu_c} [\times (1 + \bar{\mu}_i)], \tag{3.16}
$$

where $\mu_I = \sum_{j \neq c} \mu_j$ is the expected total number of occurrences of interfering events, $\bar{\mu}_i = \sum_{j \neq c} \mu_j^2 / \mu_I$ is the average number of repeats of individual interfering events, weighted according to their frequencies, and $\xi$ is given by:

其中 $\mu_I = \sum_{j \neq c} \mu_j$ 是干扰事件发生的期望总次数，$\bar{\mu}_i = \sum_{j \neq c} \mu_j^2 / \mu_I$ 是按各自频次加权的单个干扰事件的平均重复次数，而 $\xi$ 由下式给出：

$$
\xi = \frac{F_{(4)} + 6 F_{(3)} + 7 F_{(2)} + F_{(1)} - (F_{(2)} + F_{(1)})^2}{W^4 Z^{-2} (1 - W/Z)^2 (1 + (W - 2)/Z)^2 (1 - 1/Z)^{-2}}. \tag{3.17}
$$

$\xi$ depends on both $W$ and $Z$, but for networks of different size ($Z$), it has a minimum value for an optimal choice of $W$ ($\approx \sqrt{Z/2}$) that is only weakly dependent on $Z$: $\xi_{\min} = 3.9$ for $Z = 10$, $6.7$ for $Z = 100$, $8.7$ for $Z = 1000$, $9.9$ for $Z = 10^5$. The corresponding optimal activity ratio, to give minimum variance and maximum counting efficiency with this model, is therefore $\alpha \approx 1/\sqrt{2Z}$.

$\xi$ 同时取决于 $W$ 和 $Z$，但对于不同规模（$Z$）的网络，当选取最优的 $W$（$\approx \sqrt{Z/2}$）时，其最小值仅微弱地依赖于 $Z$：$Z = 10$ 时 $\xi_{\min} = 3.9$，$Z = 100$ 时为 $6.7$，$Z = 1000$ 时为 $8.7$，$Z = 10^5$ 时为 $9.9$。因此，在该模型中能够使方差最小且计数效率最大的对应最优激活率为 $\alpha \approx 1/\sqrt{2Z}$。

### 4 Results for Events Represented with Equal Activity Ratios ｜ 4 相等激活率事件表征的结果

Analysis for the support model was restricted, for simplicity, to cases where all activity ratios are equal. In this section we also apply this restriction to the projection model to assist initial interpretation and comparisons. The relative variance for the projection model (see equation 3.10) becomes:

为简便起见，前文对支持模型的分析仅限于所有激活率均相等的情形。本节我们也将这一限定应用于投射模型，以便于初步解释与比较。投射模型的相对方差（见式 3.10）变为：

$$
\rho(\hat{m}_c) = \frac{1}{(Z - 1)} \times \frac{\mu_I}{\mu_c} [\times (1 + \bar{\mu}_i)]. \tag{4.1}
$$

Both this and the corresponding equation 3.16 for the support model can be broken down as products of a representation-dependent term ($(Z - 1)^{-1}$ or $\xi Z^{-2}$) and a term that depends on only the expected frequencies of the counted and interfering events. The latter term is the same for both models, and we call it the *interference ratio* ($\Phi_c$) for a particular event $E_c$:

该式与支持模型中对应的式 (3.16) 均可分解为一个依赖于表征的项（$(Z - 1)^{-1}$ 或 $\xi Z^{-2}$）与一个仅依赖于待计数事件及干扰事件期望频次的项的乘积。后一项在两个模型中完全相同，我们称其为特定事件 $E_c$ 的*干扰比*（interference ratio，$\Phi_c$）：

$$
\Phi_c = \frac{\begin{array}{c}\text{Expected occurrences of events} \\ \text{other than the counted event}\end{array}}{\begin{array}{c}\text{Expected occurrences} \\ \text{of counted event}\end{array}} [\times (1 + \bar{\mu}_i)]. \tag{4.2}
$$

The interference ratio expresses the extent to which a counted event is likely to be swamped by interfering events during the counting epoch. The principal determinant is the ratio of occurrences of interfering and counted events: $\mu_I / \mu_c$. The term in square brackets expresses the added uncertainty that can be introduced when interfering events occur with multiple repetitions ($\bar{\mu}_i \gg 1$), because overlaps that are above and below expectation do not then average out so effectively. As described after equation 3.7, stable conditions may allow the nervous system to adapt to compensate for a fixed set of overlaps, corresponding to omission of this term; it is in any case negligible if interfering events seldom repeat ($\bar{\mu}_i \ll 1$).

干扰比表达了在计数时期内待计数事件被干扰事件淹没的可能性程度。其主要决定因素是干扰事件与待计数事件发生次数之比：$\mu_I / \mu_c$。方括号中的项反映了当干扰事件多次重复发生（$\bar{\mu}_i \gg 1$）时可能引入的额外不确定性，因为此时高于和低于期望值的重叠量无法同样有效地相互抵消。正如式 (3.7) 之后所述，稳定的环境条件可能使神经系统通过适应来补偿一组固定的重叠量，这对应于略去该项；而且无论如何，只要干扰事件很少重复（$\bar{\mu}_i \ll 1$），该项都可以忽略不计。

We can see how $\Phi_c$ governs the relative variance of the count by substituting in equations 4.1 and 3.16 for the two models:

将 $\Phi_c$ 代入两个模型的式 (4.1) 和式 (3.16)，即可看出它如何决定计数的相对方差：

$$
\rho_{\mathrm{projection}}(\hat{m}_c) = \frac{\Phi_c}{Z - 1} \tag{4.3}
$$

$$
\rho_{\mathrm{support}}(\hat{m}_c) = \xi \times \frac{\Phi_c}{Z^2}. \tag{4.4}
$$

If the number of cells (or synapses, for the support model) is much less than the interference ratio ($Z \ll \Phi_c$ or $Z^2 \ll \xi \Phi_c$), then $\rho \gg 1$ and counting efficiency is necessarily very low. High efficiency ($> 50\%$) requires $\rho < 1$, and networks that are correspondingly much larger and very redundant from an information-theoretic point of view (see section 6.1). For a particular number of cells $Z$, 50% efficiency for an event $E_c$ requires that $\Phi_c < Z$ or $Z^2 / \xi$ on the two models. For the support model, the highest levels of interference are tolerated with sparse representations giving minimum $\xi$, with $\alpha$ approximately $1/\sqrt{2Z}$ and $\Phi_c < 0.1\text{--}0.25 Z^2$ (see section 3.2).

如果细胞数量（对于支持模型而言则是突触数量）远小于干扰比（$Z \ll \Phi_c$ 或 $Z^2 \ll \xi \Phi_c$），则 $\rho \gg 1$，计数效率必然非常低。高效率（$> 50\%$）要求 $\rho < 1$，从而需要规模大得多且从信息论角度看高度冗余的网络（见第 6.1 节）。对于给定的细胞数 $Z$，在这两个模型下使事件 $E_c$ 达到 50% 效率分别要求 $\Phi_c < Z$ 或 $\Phi_c < Z^2 / \xi$。对于支持模型，当采用使 $\xi$ 最小化的稀疏表征时可容忍最高水平的干扰，此时 $\alpha$ 约为 $1/\sqrt{2Z}$ 且 $\Phi_c < 0.1\text{--}0.25 Z^2$（见第 3.2 节）。

If we set a given criterion of efficiency, the maximum interference ratio $\Phi_c$ scales in proportion to $Z$ for the projection model and approximately $Z^2$ for the support model. This is consistent with what one might expect given that the numbers of underlying variables used to accumulate counts are, respectively, $Z$ and $Z^2$ in the two models, though the performance per cell in the projection model is up to 10 times greater than the performance per synapse in the support model.

如果我们设定一个给定的效率标准，则投射模型所能承受的最大干扰比 $\Phi_c$ 与 $Z$ 成正比，而支持模型近似与 $Z^2$ 成正比。这与人们基于两模型用于累加计数的底层变量数目分别为 $Z$ 和 $Z^2$ 所作的预期相一致，不过投射模型中单个细胞的性能最高可达支持模型中单个突触性能的 10 倍。

Figure 3 illustrates the dependence of efficiency on the number of cells $Z$, for an interference ratio $\Phi_c = 100$ and $\alpha = 0.1$. When $Z$ exceeds 100 ($= \Phi_c$), the efficiency exceeds about 50% on the projection model and 93% on the internal support model. The advantage of the second model (based on counts of paired cellular activity) results from the fact that the proportion of pairings shared with a typical interfering event ($\alpha^2$) is less than the proportion of shared active cells ($\alpha$). Efficiency with the projection model is independent of $\alpha$, while with the support model, it is maximized by choosing $\alpha$ to minimize $\xi$ in equation 4.4 (see above).

图 3 展示了在干扰比 $\Phi_c = 100$ 且 $\alpha = 0.1$ 时效率对细胞数 $Z$ 的依赖关系。当 $Z$ 超过 100（$= \Phi_c$）时，投射模型的效率超过约 50%，而内部支持模型的效率超过约 93%。第二种模型（基于成对细胞活动的计数）的优势源于这样一个事实：与典型干扰事件共享的细胞配对比例（$\alpha^2$）小于共享的激活细胞比例（$\alpha$）。投射模型的效率与 $\alpha$ 无关，而支持模型的效率则通过选取 $\alpha$ 使式 (4.4) 中的 $\xi$ 最小化来达到最大（见上文）。

**Figure 3:** Counting efficiency as a function of the number of cells ($Z$) used for distributed representations assumed to have the same activity ratio ($\alpha$) for all events. Calculations are for $\Phi_c = 100$ (i.e., 100 times more total occurrences of interfering events than of the counted event). The full lines are for $\alpha = 0.1$ with the projection model (heavy line) and support model (thin line) and for $\alpha = 1/\sqrt{2Z}$ for maximum efficiency using the support model (dotted line). Note that if all events are equiprobable, implying that there is a total of just 101 different event types occurring, then seven cells would suffice to represent them distinctly if there were no need for counting. High counting efficiency requires 10 times this number, and the corresponding ratio would be higher for larger numbers of events.

**图 3：** 假定所有事件具有相同激活率（$\alpha$）的分布式表征中，计数效率随所用细胞数（$Z$）的变化曲线。计算取 $\Phi_c = 100$（即干扰事件的总发生次数为待计数事件的 100 倍）。实线表示 $\alpha = 0.1$ 时投射模型（粗线）和支持模型（细线）的结果，点线表示采用支持模型并取 $\alpha = 1/\sqrt{2Z}$ 以获得最大效率时的结果。请注意，如果所有事件等概率发生（这意味着总共只有 101 种不同的事件类型），那么在不需要计数的情况下，仅 7 个细胞便足以将它们彼此区分地表征。实现高计数效率则需要这一数目的 10 倍，且随着事件数量增大，相应的倍数还会更高。

Simulations were performed using LABVIEW (National Instruments) to confirm some of the results in the foregoing analysis. Figures 4A and 4B show simulation results for conditions for which Figure 3 gives the theoretical expectations ($N = 101$ equiprobable events, $\mu = 10$, $\Phi_c = 100$, $\alpha = 0.1$, $Z = 100$). The observed efficiencies are in agreement (see the legend to Figure 4), and the graphs illustrate the extent of correspondence between estimated and true counts. The horizontal spread on these graphs shows the Poisson variation of the true counts about their mean ($\mu = 10$), while the vertical deviation from the (dashed) lines of equality shows the added variance due to the algorithms. The closeness of the regression lines and the lines of equality (ideal performance) shows that the algorithms are unbiased, while the efficiency is the mean squared error divided by $\mu$ (almost equivalent to the squared correlation coefficient $r^2$). Performance is better for the support model (see Figure 4B) than the projection model (see Figure 4A) and is worse (see Figure 4C) if adaptation to fixed stochastic conditions and overlaps is not employed. The interference ratio ($\Phi_c$: see equation 4.2) rose for Figure 4C to $\Phi_c = 1089$ with the same number of events handled by the network. With just 10 events (substantially fewer than the number of cells), $\Phi_c$ was restored to 100 and the efficiency to 50%, as predicted (see Figure 4D).

我们使用 LABVIEW（National Instruments）进行了仿真，以验证前述分析中的部分结果。图 4A 和图 4B 展示了对应于图 3 理论预期条件（$N = 101$ 个等概率事件，$\mu = 10$，$\Phi_c = 100$，$\alpha = 0.1$，$Z = 100$）下的仿真结果。观测到的效率与理论一致（见图 4 图注），图像直观展示了估计计数与真实计数之间的吻合程度。图中的水平分布反映了真实计数围绕其均值（$\mu = 10$）的泊松波动，而相对于（虚线所示）等值线的垂直偏离则反映了由算法引入的额外方差。回归线与等值线（理想性能）的紧密贴合表明这些算法是无偏的，而效率等于均方误差除以 $\mu$（几乎等价于相关系数的平方 $r^2$）。支持模型（见图 4B）的性能优于投射模型（见图 4A）；若不采用对固定随机条件与重叠量的适应，性能则会变差（见图 4C）。在网络处理相同数量事件的情况下，图 4C 的干扰比（$\Phi_c$，见式 4.2）升至 $\Phi_c = 1089$。当事件数量减至仅 10 个（远少于细胞数）时，$\Phi_c$ 恢复至 100，效率也如预期那样恢复至 50%（见图 4D）。

**Figure 4:** Estimated counts plotted against actual counts, obtained by simulation with the projection model (A, C, D) and the support model (B). The network had 100 cells ($Z = 100$) with 10 active during events ($W = 10$, $\alpha = 0.1$), selected at random for each of 101 different events for A, B, C and 10 for D. The numbers of occurrences of each event were independent Poisson variables with mean $\mu = 10$. New sets of representations and counts were generated to calculate each point. Estimated counts used the algorithms either with (A, B) or without (C, D) adaptation to the actual overlapping of representations of interfering events with the counted event. Interference ratios ($\Phi_c$: equation 4.2) were therefore 100 for A, B, D and 1089 for C. Perfect estimates would lie on the line of equality (dashed). The solid line shows the linear regression of estimates on actual counts. Efficiency $e$ is shown, calculated as the mean squared error for the 100 points, divided by $\mu$. This was not significantly different (in five repeats of such simulations) from efficiencies expected from the theoretical analysis (equations 4.3, 4.4, 1.2), which were A: 50%, B: 93.3%, C: 8.3%, D: 50%.

**图 4：** 通过投射模型（A、C、D）与支持模型（B）仿真得到的估计计数与实际计数的散点图。网络包含 100 个细胞（$Z = 100$），每个事件发生时有 10 个细胞激活（$W = 10$，$\alpha = 0.1$）；在 A、B、C 中为 101 种不同事件各自随机选取激活细胞，在 D 中为 10 种事件随机选取。每种事件的发生次数均为均值 $\mu = 10$ 的独立泊松变量。计算每个数据点时均重新生成一组表征与计数。估计计数分别采用带适应（A、B）或不带适应（C、D）干扰事件表征与待计数事件实际重叠量的算法。因此，A、B、D 的干扰比（$\Phi_c$，见式 4.2）为 100，C 为 1089。完美估计应落在等值线（虚线）上。实线表示估计值对实际计数的线性回归线。图中标出了效率 $e$，其计算方法为 100 个点的均方误差除以 $\mu$。在五次重复仿真中，所得结果与理论分析（式 4.3、4.4、1.2）预期的效率（A：50%，B：93.3%，C：8.3%，D：50%）无显著差异。

The theoretical dependence of efficiency on $\alpha$, $Z$, and $\Phi_c$ for representations having uniform $\alpha$ is shown in contour plots in Figures 5A and 5B for the projection and support models, respectively. Contours of equal efficiency (for $\Phi_c = 100$) are plotted against $\alpha$ and $\log(Z/\Phi_c)$. For the projection model (see Figure 5A) the efficiency is independent of $\alpha$ and depends on only the ratio $Z/\Phi_c$ (or, more strictly, $(Z - 1)/\Phi_c$: see equation 4.3). This graph would not be significantly different for any larger value of $\Phi_c$. For the support model (see Figure 5B) the efficiency is higher than for the projection model (see Figure 5A) for all combinations of $Z/\Phi_c$ and $\alpha$, especially if $\alpha$ is close to the optimum level of sparseness corresponding to the contour minima ($\alpha \approx 1/\sqrt{2Z}$). Higher interference ratios ($\Phi_c > 100$) yield even greater efficiencies with a given value of $Z/\Phi_c$, while the benefits of sparse coding with the support model become more pronounced.

对于具有均匀 $\alpha$ 的表征，效率对 $\alpha$、$Z$ 和 $\Phi_c$ 的理论依赖关系分别由图 5A（投射模型）和图 5B（支持模型）中的等高线图给出。等效率线（取 $\Phi_c = 100$）以 $\alpha$ 和 $\log(Z/\Phi_c)$ 为坐标绘制。对于投射模型（见图 5A），效率与 $\alpha$ 无关，仅取决于比值 $Z/\Phi_c$（更严格地说是 $(Z - 1)/\Phi_c$，见式 4.3）。对于任何更大的 $\Phi_c$ 取值，该图均不会有显著变化。对于支持模型（见图 5B），在所有 $Z/\Phi_c$ 与 $\alpha$ 的组合下，其效率均高于投射模型（见图 5A），尤其是当 $\alpha$ 接近对应于等高线极小值的最优稀疏度水平（$\alpha \approx 1/\sqrt{2Z}$）时。在给定的 $Z/\Phi_c$ 值下，更高的干扰比（$\Phi_c > 100$）会带来更高的效率，同时支持模型下稀疏编码的优势也变得更加显著。

Some of the implications of these plots are illustrated here with an example. Suppose initially that events are represented by 12 active cells on a population of 30 ($\alpha = 0.4$, $Z = 30$). With an interference ratio $\Phi_c = 100$, the counting efficiency would be 22% on the projection model and 45% on the support model (points marked *a* on Figures 4A and 4B). These are modest efficiencies, but changing the representations with the same event statistics can improve the efficiency.

下面用一个例子说明这些图所蕴含的部分启示。假定最初在 30 个细胞的群体中用 12 个激活细胞来表征事件（$\alpha = 0.4$，$Z = 30$）。当干扰比 $\Phi_c = 100$ 时，投射模型的计数效率为 22%，支持模型为 45%（图 4A 和图 4B［原文如此，实指图 5A 和图 5B］中标记为 *a* 的点）。这些效率都较为有限，但在事件统计特性不变的情况下改变表征方式即可提高效率。

Representing events with more sparse activity on the same number of cells, as might be achieved by simply raising activation thresholds, can improve counting efficiency with the support model, though not with the projection model. Representation with 4 instead of 12 active cells out of 30 ($\alpha = 0.13$) gives efficiencies of 22%, 63% on the two models (points *b*). Though efficiency is improved with the support model, information may be lost by this encoding since there are only about $10^4$ distinct patterns with 4 active cells out of 30, compared with $10^8$ having 12 active. A better strategy is to use more cells. For example, recoding to 5 active cells on 100, we get 50%, 93% efficiency on the two models (points *c*), and with 4 active on 300 we get 75%, 98% (points *d*). Each of these encodings retains about $10^8$ distinguishable patterns, so incurs no loss of information. The improvement in counting efficiency is achieved at the cost of extra redundancy, with, in this example, a tenfold increase of the number of cells.

在相同数量的细胞上以更稀疏的活动来表征事件（例如仅通过提高激活阈值即可实现），可以提高支持模型的计数效率，但无法提高投射模型的效率。用 30 个细胞中的 4 个而非 12 个激活细胞进行表征（$\alpha = 0.13$），在两个模型上分别得到 22% 和 63% 的效率（点 *b*）。尽管支持模型的效率有所提高，但这种编码可能会造成信息损失，因为 30 个细胞中取 4 个激活细胞仅有约 $10^4$ 种不同模式，而取 12 个激活细胞时则有 $10^8$ 种。更好的策略是使用更多细胞。例如，重新编码为 100 个细胞中激活 5 个，两个模型的效率分别达到 50% 和 93%（点 *c*）；而 300 个细胞中激活 4 个则达到 75% 和 98%（点 *d*）。这些编码各自均保留了约 $10^8$ 种可区分模式，因此不会造成信息损失。计数效率的提升是以额外的冗余为代价实现的——在本例中，细胞数量增加了十倍。

**Figure 5:** Plots showing counting efficiency (indicated on contours) as a function of activity ratio $\alpha$ on the horizontal axis (assumed equal for all events) and $\log_{10}$ of the factor by which the number of cells $Z$ exceeds the interference ratio $\Phi_c$ (vertical axis). Plots are for the projection model (A) and the support model (B), calculated for $\Phi_c = 100$, though plot A is essentially identical for all larger values of $\Phi_c$, apart from the cut-off at low $\alpha$ corresponding to the requirement $W \ge 1$. Points *a*–*d* are referred to in the text.

**图 5：** 计数效率（标注于等高线上）随横轴激活率 $\alpha$（假定所有事件相等）和纵轴细胞数 $Z$ 超出干扰比 $\Phi_c$ 之倍数的以 10 为底对数（$\log_{10}(Z/\Phi_c)$）变化的等高线图。两图分别对应投射模型（A）与支持模型（B），均在 $\Phi_c = 100$ 下计算；不过除低 $\alpha$ 处对应于 $W \ge 1$ 要求的截断外，图 A 对于所有更大的 $\Phi_c$ 值基本完全相同。点 *a*–*d* 在正文中有提及。

These levels of efficiency fall short of the 100% efficiency that can be achieved if cells are assigned to direct representations for each event of interest. One hundred cells would be enough (without duplication or spare capacity) to provide direct representations for 100 events, which is the largest number that can simultaneously have interference ratios $\Phi_c = 100$. If these 100 cells are used instead for a distributed representation for these 100 events, then there would be a moderate loss of efficiency to 50% or 93% on the two models. The merits of distributed and direct representation are considered further in the discussion, but these results suggest that if distributed representations are to be used for efficient counting, then just as many cells may be required as for direct representations. However, their ability to represent rare and novel events unambiguously gives them greater flexibility even in relation to counting.

这些效率水平仍不及为每个感兴趣事件分配直接表征细胞所能达到的 100% 效率。在没有重复或备用容量的情况下，100 个细胞足以对 100 个事件提供直接表征，而 100 正是可以同时具有干扰比 $\Phi_c = 100$ 的最大事件数。如果将这 100 个细胞改用于这 100 个事件的分布式表征，则两个模型的效率都会有中等程度的下降，分别降至 50% 或 93%。分布式表征与直接表征的优劣将在讨论部分进一步探讨，但这些结果表明，如果要用分布式表征来进行高效计数，所需的细胞数可能与直接表征一样多。然而，分布式表征无歧义地表征罕见事件和新奇事件的能力，使其即使在计数方面也具有更大的灵活性。

### 5 Events with Different Probabilities and Different Activity Ratios ｜ 5 具有不同概率和不同激活率的事件

The interference ratio $\Phi_c$ is higher for rare events than for common events, since the factor that varies most in proportionate terms in equation 4.2 is the denominator $\mu_c$. If, as assumed in the last section, all event representations have the same activity ratio $\alpha$, this means that rare events (with probability less than about $1/Z$ on the projection model) are counted inefficiently because the overlap errors act like a source of intrinsic noise. Although only relatively few events (at most $Z$ or $Z^2/\xi$) can simultaneously be counted with $\ge 50\%$ efficiency, many of the huge number with distinct representations on a network may occur, but too rarely to be countable. Since the relative frequencies of different events are not stable features of an animal's environment, however, an infrequent event in one epoch may be counted efficiently in different epochs when it occurs more frequently (see section 6.4).

稀有事件的干扰比 $\Phi_c$ 高于常见事件，因为在式 4.2 中按比例变化幅度最大的因子是分母 $\mu_c$。如果如上一节所假设的那样，所有事件表征都具有相同的激活率 $\alpha$，那么这意味着稀有事件（在投影模型中即发生概率低于约 $1/Z$ 的事件）的计数效率很低，因为重叠误差的作用就像一种内在噪声源。尽管能够同时以 $\ge 50\%$ 的效率进行计数的事件相对较少（至多为 $Z$ 或 $Z^2/\xi$ 个），但在网络上拥有互异表征的庞大事件集合中，许多事件都可能发生，只是发生得过于稀少而无法有效计数。然而，由于不同事件的相对频率并非动物所处环境中的稳定特征，在某一时段内罕见的事件，在发生更频繁的其他时段内可能得到高效计数（见第 6.4 节）。

The poor counting efficiency for rare events may also be boosted if they are represented with higher activity ratios than other events. This requires that particular events be identified as worthy of such amplification, through being recognized as important, or simply novel. Conversely, lowering $\alpha$ for common or unimportant events will be beneficial. The mechanisms that may vary activity ratios are discussed in section 6.3. The results are illustrated in Figure 6 for a simple example using the projection model, based on equation 3.10. Calculations are for 7 events with different frequencies—first with equal activity ratios $\alpha = 0.02$ (squares) and then with activity ratios inversely proportional to frequency (crosses), giving more uniform efficiency. The way in which rare events benefit from higher $\alpha$ is that the high probability that individual cells will be active for other interfering events is compensated by the pooling of information from more active cells. Experimentation with different power law relationships $\alpha = k\mu^{-n}$ required $n$ in the range 1.0 to 1.3 to give approximately uniform efficiency over a range of conditions, with $n \sim 1.0$ when all values of $\alpha$ are $\ll 1$. Although these results are presented only for the projection model, it is clear that qualitatively similar conclusions must apply for the support model.

如果用高于其他事件的激活率来表征稀有事件，其低下的计数效率也能得到提升。这要求特定事件能够因被识别为重要或仅仅因为新颖而被判定值得加以放大。相反，降低常见或不重要事件的 $\alpha$ 将是有益的。可能用于调节激活率的机制将在第 6.3 节中讨论。图 6 展示了一个基于式 3.10 的投影模型简单示例的结果。该计算针对 7 个具有不同频率的事件进行——首先采用相等的激活率 $\alpha = 0.02$（方框），然后采用与频率成反比的激活率（叉号），后者给出了更加均匀的计数效率。稀有事件从更高的 $\alpha$ 中获益的方式在于：单个细胞因其他干扰事件而被激活的高概率，通过汇总来自更多活跃细胞的信息得到了补偿。对不同幂律关系 $\alpha = k\mu^{-n}$ 的数值实验表明，在多种条件下要获得近似均匀的效率，需要 $n$ 处于 1.0 到 1.3 的范围内，而当所有 $\alpha$ 值均满足 $\alpha \ll 1$ 时，$n \sim 1.0$。尽管这些结果仅针对投影模型给出，但显然定性上相似的结论也必然适用于支持模型。

**Figure 6:** Effect of nonuniform event frequencies on counting efficiency. The number of active cells (A) and the counting efficiency (B) are shown for seven events with widely differing average counts during a counting epoch (horizontal axes). Two different assumptions are made: events are represented each with the same number of active cells ($\square$), or with a number inversely proportional to the event probability ($\times$). In each case the mean value of $\alpha$ (weighted with probabilities of occurrence) is 0.02. Calculations are for the projection model with $Z = 400$ cells and full variances (see equation 3.10). Rare events have lower counting efficiency when all representations have equal activity ratios, but approximately uniform efficiency is achieved ($\times$) when more active cells are used to represent rare events.

**图 6：** 非均匀事件频率对计数效率的影响。图中展示了在一个计数时段内平均出现次数差异很大的七个事件（横轴）的活跃细胞数 (A) 和计数效率 (B)。计算采用了两种不同的假设：每个事件均以相同数量的活跃细胞表征（$\square$），或以与事件概率成反比的活跃细胞数表征（$\times$）。在两种情况下，$\alpha$ 的均值（按发生概率加权）均为 0.02。计算基于具有 $Z = 400$ 个细胞的投影模型并采用完整方差（见式 3.10）。当所有表征具有相同的激活率时，稀有事件的计数效率较低；而当使用更多活跃细胞来表征稀有事件时，则可实现近似均匀的效率（$\times$）。

### 6 Discussion ｜ 6 讨论

Counting events, or determining their frequencies, is necessary for learning and for appropriate control of behavior. This article analyzes the uncertainty in estimating frequencies that arises from sharing active elements between the distributed representations of different events.

对事件进行计数或确定其频率，对于学习以及恰当地控制行为都是必不可少的。本文分析了由于不同事件的分布式表征之间共享活跃单元而在估计频率时产生的不确定性。

To analyze this problem, we make substantial simplifying assumptions. We treat neurons as binary, with different events represented by randomly related selections of active cells. We treat the frequencies of interfering events as independent Poisson variables. And we employ just two simple models as counting algorithms, with numbers of physiological variables equal to the numbers of cells in one case and synapses in the other.

为了分析这一问题，我们作出了大幅度的简化假设。我们将神经元视为二元的，不同事件由随机关联的活跃细胞子集加以表征；我们将干扰事件的频率视为相互独立的泊松变量；并且我们仅采用两种简单模型作为计数算法，其中生理变量的数量在一种情况下等于细胞数，在另一种情况下等于突触数。

Sensory information contains a great deal of associative statistical structure that is absent from the representations we model. Our results would require modification for structured data, but it has long been argued, with considerable supporting evidence (Attneave, 1954; Barlow, 1959, 1989; Watanabe, 1960; Atick, 1992), that a prime function of sensory and perceptual processing is to remove much of the associative statistical structure of the raw sensory input by using knowledge of what is predictable. The resulting less structured input would be closer to what we have assumed for our analysis. Notice, however, that inference-like processes are involved in unsupervised learning and perceptual coding, and that these will be influenced by errors of counting in ways similar to those analyzed here.

感觉信息包含大量在我们所建模的表征中并不存在的关联统计结构。对于结构化数据，我们的结果需要进行修正；但长期以来已有大量支持证据表明（Attneave, 1954; Barlow, 1959, 1989; Watanabe, 1960; Atick, 1992），感觉与知觉加工的一项首要功能正是利用关于可预测成分的知识，去除原始感觉输入中的大部分关联统计结构。由此得到的较弱结构化输入将更接近我们在分析中所作的假设。但需注意，无监督学习与知觉编码中涉及类推断过程，而这些过程也将以与本文分析类似的方式受到计数误差的影响。

Our aim in the discussion is to identify simple insights and principles that are likely to apply to all processes of adaptation and learning that depend on counting. There are five sections: the counting problem in general, five principles for reducing the interference problem, possible applications of these principles in the brain, relative merits of direct and distributed representations, and the problem of handling the huge numbers of representable events on a distributed network.

我们在本节讨论中的目标是提炼出可能适用于所有依赖计数的适应与学习过程的简洁洞见和原则。讨论分为五个部分：一般的计数问题、减轻干扰问题的五项原则、这些原则在大脑中的可能应用、直接表征与分布式表征的相对优劣，以及如何在分布式网络上处理海量可表征事件的问题。

#### 6.1 The Counting Problem in Distributed Representations ｜ 6.1 分布式表征中的计数问题

Counting with distributed representations nearly always leads to errors, but the loss of efficiency need not be great if the representations follow principles outlined in the next section. We shall see that the capacity of a network to count different events (and therefore to learn about them) is generally enormously less than its capacity to represent different events.

使用分布式表征进行计数几乎总是会导致误差，但如果表征遵循下一节概述的原则，效率损失未必很大。我们将看到，网络对不同事件进行计数（并因此学习这些事件）的容量，通常远远小于其表征不同事件的容量。

The interference ratio $\Phi_c$, defined in equation 4.2, gives direct insight into what limits counting efficiency. At its simplest, this is the ratio of the total number of interfering events (of any type) to the number of events being counted over a defined counting epoch. In our first (projection) model, the number of cells employed in the representations ($Z$) must exceed $\Phi_c$ if the efficiency is to remain above 50%; in the second (internal support) model, fewer cells may suffice for equivalent performance, provided the number of synapses ($Z^2$) is at least four to ten times $\Phi_c$ (see equation 4.4). Increasing the number of cells increases efficiency, and with either model, three times as many cells or synapses are required to achieve 75% efficiency and nine times as many for 90% efficiency. Multiple repetitions of individual interfering events tend to amplify the errors due to overlap and raise these requirements further (see equation 4.2).

式 4.2 所定义的干扰比 $\Phi_c$ 直接揭示了限制计数效率的因素。在最简单的情况下，它是规定计数时段内（任何类型的）干扰事件总数与被计数事件数之比。在我们的第一个（投影）模型中，若要使效率保持在 50% 以上，用于表征的细胞数（$Z$）必须超过 $\Phi_c$；在第二个（内部支持）模型中，只要突触数（$Z^2$）至少为 $\Phi_c$ 的四到十倍（见式 4.4），较少的细胞即可达到同等性能。增加细胞数会提高效率，在任一模型中，达到 75% 的效率需要三倍于此的细胞或突触数，而达到 90% 的效率则需要九倍于此。单个干扰事件的多次重复往往会放大重叠所导致的误差，并进一步提高上述需求（见式 4.2）。

In a situation where all events are equally frequent, the interference ratio is just the number of different events, and this number is limited, as above, to roughly $Z$ or $Z^2/10$ for 50% efficiency. In the more general case where events have different probabilities or activate different numbers of cells, their counting efficiencies will vary; roughly speaking, it is those with the largest products of activity ratio and expected frequency ($\alpha_i\mu_i$) that have the greatest counting efficiency (see section 5), and the number that are simultaneously countable is again limited to roughly $Z$ or $Z^2/10$. Events that are rare and sparsely represented cannot be efficiently counted, though if their probability rises, they may become countable in a different epoch (see section 6.4).

在所有事件发生频率相等的情形下，干扰比就是不同事件的数目，如上所述，在 50% 效率下这一数目受限于大约 $Z$ 或 $Z^2/10$。在事件具有不同概率或激活不同数量细胞的更一般情形下，它们的计数效率各不相同；粗略地说，激活率与期望频率之乘积（$\alpha_i\mu_i$）最大的那些事件具有最高的计数效率（见第 5 节），而能够同时被计数的事件数目仍然受限于大约 $Z$ 或 $Z^2/10$。既稀少又采用稀疏表征的事件无法被高效计数，不过如果它们的发生概率上升，它们可能会在另一时段内变得可计数（见第 6.4 节）。

The number of simultaneously countable events is dramatically fewer than the $2^Z$ distinct events that can be unambiguously represented on $Z$ cells, and it scales with only the first or second power of $Z$ not exponentially. This parallels long-established results on the storage and recall of patterns using synaptic weight changes, where the number of retrievable patterns scales between the first and second power of the number of cells, with the retrievable information (in bits) ranging from 8% to 69% (with extreme assumptions) of the number of synapses involved for different models (e.g., Willshaw et al., 1969; Gardner-Medwin, 1976; Hopfield, 1982). Huge levels of redundancy are required in order simultaneously to count or learn about a large number ($n$) of events, compared with the minimum number of cells ($\log_2(n)$) on which these events could be distinctly represented. For $Z = n$, as required either for direct representations or for distributed representations with 50% counting efficiency on our projection model, the redundancy defined in this way is 93% for $n = 100$, rising to 99.9% for $n = 10^4$. This problem will reemerge in various guises in the following sections.

能够同时计数的事件数目远远少于 $Z$ 个细胞上可以无歧义表征的 $2^Z$ 个互异事件，且其仅随 $Z$ 的一次方或二次方标度，而非呈指数增长。这与长期确立的基于突触权重变化进行模式存储与提取的研究结果相平行：在那些研究中，可提取模式的数目介于细胞数的一次方与二次方之间，不同模型下可提取的信息量（以比特计）约占所涉突触数的 8% 至 69%（在极端假设下）（例如 Willshaw et al., 1969; Gardner-Medwin, 1976; Hopfield, 1982）。与能够互异地表征大量（$n$ 个）事件所需的最少细胞数（$\log_2(n)$）相比，为了同时对这些事件进行计数或学习，需要极高程度的冗余。对于 $Z = n$（无论是直接表征，还是在我们的投影模型中达到 50% 计数效率的分布式表征都要求如此），按此定义的冗余度在 $n = 100$ 时为 93%，在 $n = 10^4$ 时则上升至 99.9%。这一问题将在后续各节中以不同形式反复出现。

#### 6.2 Principles for Minimizing Counting Errors ｜ 6.2 最小化计数误差的原则

Our results lead to the following principles for achieving effective counting in distributed representations:

我们的分析结果引出了在分布式表征中实现有效计数的以下原则：

**1.** Where many events are to be counted on a net, use highly redundant codes with many times the number of cells needed simply to distinguish these events.

**1.** 当需要在一个网络上对许多事件进行计数时，应采用高度冗余的编码，所使用的细胞数应为仅用于区分这些事件所需细胞数的许多倍。

**2.** Use sparse coding for common and unimportant events, but raise the activity ratio for events that can be identified as likely to have useful associations, especially if the events are rare.

**2.** 对常见和不重要的事件采用稀疏编码，但对可被识别为可能具有有用关联的事件提高其激活率，尤其是在这些事件较为稀有时。

**3.** Minimize overlap between representations, aiming for overlaps less than those of the random selections of active cells that we have assumed for analysis.

**3.** 最小化表征之间的重叠，力求使重叠度低于我们在分析中所假设的随机选取活跃细胞时的重叠水平。

These principles arise directly from the analysis of the problem as we have defined it: to count particular reproducible events on a network in the context of interfering events represented on the same network. Two more principles arise from considering how representations can economically permit counting that is effective for learning:

这三条原则直接源于对我们所定义问题的分析：即在表征于同一网络上的干扰事件的背景下，对该网络上的特定可重复事件进行计数。若进一步考虑表征如何能够经济地支持对学习行之有效的计数，还可以得出另外两条原则：

**4.** Representations should be organized so that counting can occur in small modules, each being a focus of information likely to be relevant to a particular type of association. Large numbers of events would then be grouped for counting into subsets (those that have the same representation in a module).

**4.** 表征应当被组织成使计数能够在小型模块中进行，每个模块都是可能与特定类型关联相关的信息汇集中心。如此一来，大量事件便会被归类为若干子集来进行计数（即在同一模块中具有相同表征的那些事件）。

**5.** The special subsets that activate individual cells should, where possible, be ones that resemble each other in their associations. Overlap between representations should ideally mirror similarities in the implications of events in the external world.

**5.** 激活单个细胞的特定事件子集，在可能的情况下应当是在其关联关系上彼此相似的事件。理想情况下，表征之间的重叠应当反映外部世界中事件含义上的相似性。

These extra principles can help to avoid the necessity of counting large numbers of individual events, making learning depend on the counting of fewer categorizations of the environment, and therefore manageable on fewer cells. They can lead to appropriate generalization of learning and can make learning faster since events within a subset obviously occur more often than the individual events.

这两条补充原则有助于避免对大量单个事件逐一计数的必要性，使学习依赖于对数量更少的环境类别进行计数，从而能够在较少的细胞上加以应对。它们能够促成恰当的学习泛化，并且由于同一子集内的事件显然比单个事件发生得更频繁，还可以使学习变得更快。

#### 6.3 Does the Brain Follow These Principles? ｜ 6.3 大脑是否遵循这些原则？

One of the puzzles about the cortical representation of sensory information lies in the enormous number of cells that appear to be devoted to this purpose. A region of $1\text{ deg}^2$ at the human fovea contains about 10,000 sample points at the Nyquist interval (taking the spatial frequency limit as 50 cycles per degree), and the number of retinal cones sampling the image is quite close to this figure. But the number of cells in the primary visual cortex devoted to that region is of order $10^8$. Some of the $10^4$-fold increase may be explained by the role of the primary visual cortex in distributing information to many destinations, but this cannot account for all of it, and one must conclude that this cortical representation is grossly redundant. The selective advantage that has driven the evolution of cortical redundancy may be the necessity for efficient counting and learning, as encapsulated in our first principle.

关于感觉信息的皮层表征，一个令人困惑之处在于似乎有数量极其庞大的细胞被投入于此。人眼中央凹 $1\text{ deg}^2$ 的区域在奈奎斯特间隔下包含约 10,000 个采样点（取空间频率上限为每度 50 周），对该图像进行采样的视网膜视锥细胞数目也十分接近这一数字。然而，初级视皮层中专门用于处理该区域的细胞数目却在 $10^8$ 量级。这种 $10^4$ 倍的扩张中，有一部分或许可以由初级视皮层向多个目标区域分发信息的作用来解释，但这并不能解释全部，因此人们不得不得出结论：这种皮层表征是高度冗余的。正如我们的第一条原则所概括的，驱动皮层冗余演化的选择优势，可能正是实现高效计数与学习的必要性。

In relation to the second principle, evidence for sparse coding was put forward by Legéndy and Salcman (1985), and it was clear from the earliest recordings from single neurons in the cerebral cortex that they are hard to excite vigorously and must spend most of their time firing at very low rates, with only brief periods of strong activity when they happen to be excited by their appropriate trigger feature. Field (1994), Baddeley (1996), Baddeley et al. (1997), Olshausen and Field (1997), van Hateren and van der Schaaf (1998), Smyth, Tolhurst, Baker, and Thompson (1998), Tolhurst, Smyth, Baker, and Thompson (1999), Tadmor and Tolhurst (in press), and others have now quantitatively substantiated this impression.

关于第二条原则，Legéndy 和 Salcman（1985）曾提出稀疏编码的证据；而且从最早的大脑皮层单神经元记录中便已清楚地看到，这些神经元很难被强烈激发，其绝大部分时间必定以极低的放电率活动，只有在恰好受到与其相匹配的触发特征激发时，才会出现短暂的强烈活动。Field（1994）、Baddeley（1996）、Baddeley 等（1997）、Olshausen 与 Field（1997）、van Hateren 与 van der Schaaf（1998）、Smyth、Tolhurst、Baker 与 Thompson（1998）、Tolhurst、Smyth、Baker 与 Thompson（1999）、Tadmor 与 Tolhurst（待发表）以及其他研究者现已定量地证实了这一印象。

Counting accuracy for a particular event benefits from the sparse coding of other events (reducing their overlap and interference), not from its own sparse coding. Sparseness is especially important for common events because of the extent of interference they can cause, and because it can be afforded with little impact on their own counting, which is already quick and efficient. The benefits of sparseness are greatest for counting based on Hebbian synaptic modification (as in our support model and a related model for direct detection of associations: Gardner-Medwin & Barlow, 1992). Significant events (particularly rare ones) may need higher activity ratios to boost their counting efficiency at the expense of others. We envisage that this might be achieved if selective attention to important and novel events favors the representation of more features of the environment through lowering of cell thresholds and the acquisition of more detailed sensory information. Adaptation and habituation, on the other hand, can raise thresholds, favoring the required sparse representation of common events. This flexibility of distributed representations is attractive, for in biological circumstances, the probability and significance of individual events are highly context dependent.

某一特定事件的计数准确性得益于其他事件的稀疏编码（这减少了它们的重叠与干扰），而非得益于其自身的稀疏编码。稀疏性对于常见事件尤为重要，一方面因为它们可能造成广泛的干扰，另一方面因为常见事件本身的计数已经既快又高效，采用稀疏编码对其自身计数几乎没有影响。对于基于赫布突触修饰的计数（如我们的支持模型以及用于直接检测关联的相关模型：Gardner-Medwin & Barlow, 1992），稀疏性带来的益处最为显著。重要事件（尤其是稀有事件）可能需要更高的激活率，以牺牲其他事件为代价来提升自身的计数效率。我们设想，如果对重要和新颖事件的选择性注意能够通过降低细胞阈值和获取更细致的感觉信息，从而促进环境中更多特征的表征，那么这一效果便可能得以实现。另一方面，适应与习惯化可以提高阈值，从而有利于形成常见事件所需的稀疏表征。分布式表征的这种灵活性颇具吸引力，因为在生物学情境下，单个事件的概率和重要性都高度依赖于上下文。

Overlap reduction, as advocated in our third principle, follows to some extent from any mechanism achieving sparse coding. But there are also indications that well-known phenomena like the waterfall illusion and other after-effects of pattern adaptation involve a "repulsion" mechanism (Barlow, 1990) that would directly reduce overlap between representations following persistent coactivation of their elements (Barlow & Földiák, 1989; Földiák, 1990; Carandini, Barlow, O'Keefe, Poirson, & Movshon, 1997). Similar after-effects offer possible mechanisms for improving the long-term recall of overlapping representations of events, through processing during sleep (Gardner-Medwin, 1989).

正如我们的第三条原则所倡导的，减少重叠在某种程度上会伴随任何实现稀疏编码的机制而自然出现。但同时也有迹象表明，诸如瀑布错觉等广为人知的现象以及模式适应的其他后效，涉及一种“排斥”机制（Barlow, 1990），它会在表征单元持续共激活后直接降低不同表征之间的重叠（Barlow & Földiák, 1989; Földiák, 1990; Carandini, Barlow, O'Keefe, Poirson, & Movshon, 1997）。类似的后效也为通过在睡眠期间进行信息加工来改善重叠事件表征的长期提取提供了可能的机制（Gardner-Medwin, 1989）。

The fourth principle fits rather well with the organization of the cortex in modules at several scales. The great majority of interactions between cortical cells are with other cells that are close by (Braitenberg & Schüz, 1991), so the smallest module might be a mini-column or column, such as are found in sensory areas (Edelman & Mountcastle, 1978). These would be the focus of the statistical structure comprising local correlations. Each pyramidal cell receives many (predominantly local) inputs that effectively define its module, as the connections to the accumulator cell define the network in our projection model (see Figure 1). The outputs then go to other areas of specialization, for example, area MT, as a focus for the spatiotemporal correlations of motion information. Optimal organization of a large system must involve mixing diverse forms of information to find new types of association (Barlow, 1981), as well as concentrating information that has revealed associations in the past, and this seems broadly consistent with cortical structure.

第四条原则与大脑皮层在多个尺度上的模块化组织十分契合。皮层细胞之间的绝大多数相互作用都发生在邻近细胞之间（Braitenberg & Schüz, 1991），因此最小的模块可能是微柱或功能柱，正如在感觉皮层区所发现的那样（Edelman & Mountcastle, 1978）。这些模块将成为包含局部相关性的统计结构的汇集中心。每个锥体细胞都接收大量（主要为局部的）输入，这些输入有效地界定了它所属的模块，正如连接至累加器细胞的输入在我们的投影模型中界定了网络一样（见图 1）。随后，输出被投射到其他专门化脑区，例如 MT 区，作为运动信息时空相关性的汇集中心。大型系统的最优组织既必须混合多种形式的信息以发现新类型的关联（Barlow, 1981），又必须汇集过去已展现出关联的信息，而这一点似乎与皮层结构大体一致。

The trigger features of cortical neurons often make sense in terms of behaviorally important objects in the world surrounding an animal, suggesting that the brain exploits the advantages expressed in the fifth principle. For instance, complex cells in V1 respond to the same spatiotemporal pattern at several places in the receptive field, effectively generalizing for position. The same is true for motion selectivity in MT, and perhaps for cells that respond to faces or hands in inferotemporal cortex (Gross, Desimone, Albright, & Schwarz, 1985). Such direct representation of significant features (Barlow, 1972, 1995) assists in making distributed representations workable.

皮层神经元的触发特征往往在动物周围世界中具有行为重要性的物体层面上富有意义，这表明大脑利用了第五条原则所阐述的优势。例如，V1 中的复杂细胞对感受野内多个位置上的相同空时模式作出反应，从而有效地实现了对位置的泛化。MT 区中的运动选择性同样如此，颞下皮层中对面孔或手部作出反应的细胞或许也是如此（Gross, Desimone, Albright, & Schwarz, 1985）。这种对重要特征的直接表征（Barlow, 1972, 1995）有助于使分布式表征变得切实可行。

#### 6.4 The Relative Merits of Counting with Direct and Distributed Representations ｜ 6.4 直接表征与分布式表征计数的相对优劣

Maximum counting efficiencies for events represented within a network or counting module would be achieved with direct representations, but this requires prespecification of the patterns to be detected and counted. In contrast, a distributed network has the flexibility to represent and count, without modification, events that have not been foreseen. Our results show that provided these unforeseen representations have no more than chance levels of overlap with those of other events (as in our models), good performance can be achieved on a network of $Z$ cells with almost any limited selection (numbering of order $Z$ or $Z^2/10$) of frequent events out of the very large number (of order $2^Z$) that can be represented. Infrequent but important events can be included within this selection by raising their activity ratios.

在网络或计数模块内表征事件时，采用直接表征可获得最高的计数效率，但这要求预先指定待检测和计数的模式。相比之下，分布式网络具有无需修改即可表征并对未曾预见的事件进行计数的灵活性。我们的结果表明，只要这些未曾预见的表征与其他事件表征之间的重叠不超过随机水平（正如我们的模型所假设的那样），那么在由 $Z$ 个细胞组成的网络上，从其所能表征的极大量事件（数量级为 $2^Z$）中几乎任意选取有限的一组常见事件（数量级为 $Z$ 或 $Z^2/10$），都能取得良好的性能。不常见但重要的事件则可以通过提高其激活率而被纳入这一选择之中。

The potential for unambiguous representation of a huge number of rare and unforeseen events means that distributed networks can be very versatile for counting purposes in a nonstationary environment. Learning often takes place in short epochs during which some type of experience is frequent—for example, learning on a summer walk that nettles sting or enlarging one's vocabulary in a French lesson. A system in which there is gradual decay of interference from previous epochs, reasonably matched in its time course to the duration of a significant counting epoch, can in principle allow efficient counting of any transiently frequent event that is represented by any one of the patterns that the network can generate. This can assist in learning associations from short periods of intense and novel experience, though, of course, there may be hazards in generalizing such associations to other periods.

能够无歧义地表征海量稀有且未曾预见的事件，意味着分布式网络在非平稳环境中进行计数时具有极强的通用性。学习往往发生在某些类型经验频繁出现的短暂时期内——例如，在夏日散步时学会荨麻会蛰人，或在法语课上扩充词汇量。如果一个系统中来自先前时段的干扰会逐渐衰减，且其衰减时间进程与某个重要计数时段的持续时间合理匹配，那么原则上它就能对由网络所能生成的任意一种模式所表征的任何暂时高频事件进行高效计数。这有助于从短暂而密集的新颖经验中学习关联，当然，将此类关联泛化到其他时期可能会存在风险。

Once direct representations are set up for significant events, many such events might in principle be simultaneously detected and counted, through parallel processing. This cannot occur where events have overlapping distributed representations. One cannot have two different patterns simultaneously on the same set of cells. Thus, there is a trade-off between the flexibility of distributed representations in handling unforeseen events and the constraint that they can handle them only one at a time. Since events of importance at the sensory periphery are not generally mutually exclusive, it seems necessary to use distributed representations in a serial rather than a parallel fashion by attending to one aspect of the environment at a time. This is a significant cost to be paid for the versatility of distributed representations, but it resembles in some degree the way we handle novel and complex experience.

一旦为重要事件建立了直接表征，原则上便可以通过并行处理同时检测并对许多此类事件进行计数。然而，当事件采用相互重叠的分布式表征时，这种情况便无法发生。同一组细胞上不可能同时呈现两种不同的模式。因此，在分布式表征处理未曾预见事件的灵活性与其一次只能处理一个事件的限制之间，存在着一种权衡。由于感觉外周的重要事件通常并不互斥，看来有必要以串行而非并行的方式使用分布式表征，即每次只关注环境的某一个方面。这是为分布式表征的通用性所付出的重大代价，但它在某种程度上与我们处理新颖而复杂经验的方式颇为相似。

#### 6.5 Managing the Combinatorial Problem ｜ 6.5 应对组合爆炸问题

Huge numbers of high-level feature detectors are required by some models of sensory coding based on direct representations—the so-called grandmother cell or yellow volkswagen problem (Harris, 1980; Lettvin, 1995). The ability of distributed representations to represent a vastly greater number of events than is possible with direct representation is often thought to permit a way around this problem, but our results show that economy is not so simply achieved. For counting and learning, distributed representations have no advantage (or with our support model, rather limited advantage) over direct representations, because the maximum number that can be efficiently counted scales only with $Z$ or $Z^2$ rather than $2^Z$. Where distributed networks are used for representing larger numbers of significant events, counting on subsets of events (our fourth principle) may permit an economy of cells. This economy relies, however, on being able to separate off into a relatively small module the information that is needed to establish one type of association about an event, while other modules receive information relevant to other associations. A combination of economical representation of events on distributed networks with the more extravagant use of cells required for counting may depend for success on a property of the represented events: that their associations can be learned and generalized from a separable fraction of the information they convey.

一些基于直接表征的感觉编码模型需要数量极其庞大的高层特征检测器——即所谓的祖母细胞或黄色大众汽车问题（Harris, 1980; Lettvin, 1995）。人们常常认为，分布式表征能够表征比直接表征多得多的事件，从而可以绕开这一问题；然而我们的结果表明，细胞资源的节省并非如此轻易就能实现。就计数和学习而言，分布式表征相对于直接表征并无优势（或者在我们的支持模型下仅有相当有限的优势），因为能够高效计数的最大事件数仅随 $Z$ 或 $Z^2$ 标度，而非 $2^Z$。当分布式网络被用于表征数量更为庞大的重要事件时，对事件子集进行计数（我们的第四条原则）或许能够实现细胞的经济利用。然而，这种经济性依赖于能够将建立关于某事件的某一类关联所需的信息分离到一个相对较小的模块中，而其他模块则接收与其他关联相关的信息。将分布式网络上事件的经济表征与计数所需的较为奢侈的细胞消耗结合起来能否成功，可能取决于被表征事件自身的一项性质：即它们的关联能够从其所传递信息中一个可分离的部分里被学习并加以泛化。

The combinatorial problem arises in an acute form at a sensory surface such as the retina, since impossibly large numbers of patterns can (and do) occur on small numbers of cells. Receptors that are not grouped close together experience states that are largely independent in a detailed scene, and for just 50 receptors, many of the $10^{15}$ distinct events may be almost equally likely (even considering just two states per cell). This means that it is out of the question to count peripheral sensory events separately, and it would probably be impossible to identify even the correlations due to image structure without the topographic organization that allows this to be done initially on small sets of cells. The considerable (10,000-fold) expansion in cell numbers from retina to cortex (see section 6.3) allows for the counting of many subsets of events, but it would not go far toward efficient counting of useful events without using a hierarchy of small modules each analyzing different forms of structure to be found in the image.

组合问题在视网膜等感觉表面上表现得尤为尖锐，因为少量细胞上就能够（并且确实会）出现数量大到不可思议的模式。在细节丰富的场景中，并未紧密聚集在一起的感受器所经历的状态在很大程度上是相互独立的；仅就 50 个感受器而言（即便只考虑每个细胞具有两种状态），那 $10^{15}$ 个互异事件中的许多事件都可能几乎等概率出现。这意味着根本不可能对外周感觉事件逐一单独计数；而且，若没有允许最初在小型细胞集合上完成此类处理的拓扑组织，甚至连由图像结构引起的相关性恐怕也无法识别。从视网膜到皮层的细胞数大幅（10,000 倍）扩张（见第 6.3 节）使得对众多事件子集进行计数成为可能，但如果不借助由多个小型模块构成的层级结构——每个模块各自分析图像中存在的不同形式的结构——这仍远远不足以实现对有用事件的高效计数。

### 7 Conclusion ｜ 7 结论

Our analysis suggests ways in which distributed and direct representations should be related, and it has implications for understanding many features of the cortex. These include the expansion of cell numbers involved in cortical sensory representations, the extensive intracortical connectivity and its modular organization, the tendency for trigger features to correspond to behaviorally meaningful subsets of events, phenomena of habituation to common events, alerting to rare events, and attention to one thing at a time. Distributed representation is unavoidable in the brain but may cause serious errors in counting and inefficiency in learning unless it is guided by the principles that we have identified.

我们的分析指明了分布式表征与直接表征应当如何相互关联，并对理解大脑皮层的诸多特征具有重要启示。这些特征包括：皮层感觉表征所涉及的细胞数目扩张、广泛的皮层内连接及其模块化组织、触发特征倾向于对应具有行为意义的事件子集、对常见事件的习惯化现象、对稀有事件的警觉反应，以及一次只注意一件事的注意机制。分布式表征在大脑中是不可避免的，但除非受到我们所识别出的这些原则的引导，否则它可能会导致严重的计数误差和低下的学习效率。
