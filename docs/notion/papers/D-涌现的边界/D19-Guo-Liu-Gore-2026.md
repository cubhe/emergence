# D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征

> Notion 原页：https://www.notion.so/43951f3253a981a09435d0c8990177df

> 🧭 **当特征总数与隐藏宽度都很大时，模型宽度与数据统计特性如何共同决定哪些特征在叠加中被表征、以及损失函数为何会在临界宽度处发生标度律转折？**  When both the number of features and hidden width are large, how do model width and data statistics jointly determine which features are represented in superposition and why does the loss scaling change across a critical width?

- **英文标题 · 期刊/年份**：Emergent Phases of Superposition: From Partial to Full Representation · Preprint (MIT, Sep 2026)
- **作者**：Lihao Guo, Yizhou Liu, Jeff Gore（Massachusetts Institute of Technology）
- **原文链接**：[https://arxiv.org/abs/2609.36455](https://arxiv.org/abs/2609.36455)
- **DOI / arXiv**：`arXiv:2609.36455v1`（2026-09-29）
- **形式与 PDF 状态**：35 页英文原版预印本 PDF（含正文 Sec. 1–5、完整理论附录 A.1–A.5 与实验附录 B–C），已完整通读并逐公式核验（本地存档：`SMT-emergence-papers/originals/D19-guo-liu-gore-2026-emergent-phases-superposition.pdf`）
- **全文中英双语对照**：本页末尾已附原文完整左英右中双栏对照（Abstract、§§1–5、AI Use Statement 与完整附录 A.1–A.5 / B / C.1–C.3、Eqs. 1–149 与 Figs. 1–25，直接排版于 Notion 页内，未额外制作 PDF）。
- **专题导航**：**专题导航**　[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md)　·　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[D｜涌现的边界](README.md)
> 📎 *pdf: `D19-guo-liu-gore-2026-emergent-phases-superposition-bilingual.pdf`* — 中英双语精读 · Bilingual reading guide (17 pp.) （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper (35 pp.)</summary>

> 📎 *pdf: `D19-guo-liu-gore-2026-emergent-phases-superposition.pdf`* — Emergent Phases of Superposition: From Partial to Full Representation （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

**1. Research Question / 研究问题**　Sec. 1 (pp. 1–2)

Existing analyses of neural superposition largely operate in two opposite regimes: either small-scale geometric regimes ($m, \bar{E} \sim O(1)$) where vectors crystallize into antipodal pairs or polytopes (Elhage et al., 2022; Chen et al., 2023), or thermodynamic-limit statistical analyses that *assume* every feature is already assigned a nearly orthogonal representation vector, predicting inverse-width loss scaling $L \propto 1/m$ (Cowsik et al., 2025; Liu et al., 2025). Guo, Liu & Gore ask a foundational missing question: in the large-$n$, large-$m$ regime, does an optimizing model always represent all features, or can it spontaneously sacrifice a subset of features even when all features are identically distributed? Precisely, how do model width $m$ and data statistics (sparsity $\bar{E}$, activation-count variance $\sigma_E^2$, strength variance $\sigma_v^2$, and frequency heterogeneity $\epsilon_p$) jointly determine *which* features are represented, their vector configurations, and the resulting loss scaling?

已有的神经网络表征叠加研究主要聚焦于两个极端区间：一是极小规模的几何区间（$m,\bar E\sim O(1)$），其中表征向量排列成对跖点或多胞体（Elhage et al., 2022; Chen et al., 2023）；二是热力学极限下的统计理论，但这些工作预先*假定*所有特征都已被赋予近正交的非零表征向量，从而推导出反比于宽度的损失标度律 $L\propto 1/m$（Cowsik et al., 2025; Liu et al., 2025）。Guo、Liu 与 Gore 提出了一个此前被忽视的基础问题：在大特征数 $n$、大宽度 $m$ 极限下，经过优化的模型是否总会表征全部特征？即使所有特征完全同分布，模型是否也会自发丢弃一部分特征？更具体地说，模型宽度 $m$ 与数据统计特性（稀疏度 $\bar E$、活跃特征数涨落 $\sigma_E^2$、激活幅值方差 $\sigma_v^2$ 及激活概率非均匀性 $\epsilon_p$）如何共同决定哪些特征获得表征、它们的向量几何构型以及最终的损失标度？

**2. Intuition / 核心直觉**　Sec. 3.1–3.3 & Sec. 5 (pp. 3–9)

The phase transition originates from a clean economic trade-off between **representing** and **discarding** a feature. Discarding feature $i$ incurs a fixed per-feature error $L_{\mathrm{unrep}} \approx (\bar{v}^2+\sigma_v^2)p_i$ that depends purely on data statistics and is independent of model width $m$. Representing feature $i$ eliminates this discarding error, but exposes both feature $i$ and all other represented features to superposition crosstalk noise whose variance scales as $\sigma_\eta^2 \propto \bar{E}_r / m$. When $m$ is small, trying to pack all $n$ features produces overwhelming crosstalk; the network minimizes total MSE by spontaneously splitting identical features into a represented subset of size $r \in (m, n)$ (still in superposition since $r > m$) and a discarded subset of size $n-r$ with vanishing norms. As $m$ widens, crosstalk decays as $1/m$, pulling more features into the represented group continuously until $r$ hits $n$ at a critical width $m^* \sim \bar{E}\log(n/\bar{E})$. Under power-law firing probabilities $p_i \propto i^{-\epsilon_p}$, rare tail features have tiny discarding cost and therefore wait until larger $m$ to be represented (delaying $m^*$), while frequent features claim more effective hidden dimensions (higher leverage score $h_i$), cutting their crosstalk and lowering total loss.

这一相变的物理根源是一个极其清晰的“权衡”：表征某个特征与直接丢弃它之间的成本竞争。丢弃第 $i$ 个特征会带来固定的单特征重构误差 $L_{\mathrm{unrep}}\approx (\bar v^2+\sigma_v^2)p_i$，该成本仅由数据统计决定，与模型宽度 $m$ 无关；而表征该特征虽能消除丢弃误差，却会使它自己以及所有其他已表征特征承受叠加串扰（crosstalk）噪音，其方差标度为 $\sigma_\eta^2\propto \bar E_r/m$。当 $m$ 较小时，强行塞入全部 $n$ 个特征会导致灾难性串扰，因此即使所有特征完全对称，模型也会在优化中自发破缺对称性：只选出 $r\in(m,n)$ 个特征以叠加态表征（注意 $r>m$，因此仍处于叠加中），并将剩余 $n-r$ 个特征的向量范数压至零。随 $m$ 增大，串扰按 $1/m$ 下降，已表征特征数 $r$ 连续增加，直至在临界宽度 $m^*\sim \bar E\log(n/\bar E)$ 处触及上限 $r=n$。在非均匀幂律频率 $p_i\propto i^{-\epsilon_p}$ 下，尾部罕见特征的丢弃代价极低，故最晚进入表征组（推迟 $m^*$）；同时高频特征占据更多隐空间有效维度（更大的 leverage score $h_i$），大幅削减自身串扰，从而压低整体损失。

**3. Mathematical Framework / 数学框架**　Sec. 2, Sec. 3.1, App. A.1–A.5 (pp. 2–8, 13–24)

The authors study Anthropic's tied-weight ReLU autoencoder toy model: $h = Wx \in \mathbb{R}^m$, $y = [W^\top h + b]_+ \in \mathbb{R}^n$, minimizing $L = \frac{1}{n}\mathbb{E}_x\|y-x\|^2$ with uniform feature importance and sparse activations $x_i = u_i v_i$, $u_i \sim \mathrm{Bernoulli}(p_i)$, $v_i \sim \mathcal{D}(\bar{v}, \sigma_v^2)$, and active count $E = \sum_i u_i$ ($\bar{E} \ll n$). Denoting representation norms $s_i = \|w_i\|$, the effective number of represented features is defined via the participation ratio $r \equiv (\sum_i s_i^2)^2 / \sum_i s_i^4 \in [1,n]$, with order parameter $r/n$. Analytically, the authors construct the **partial random projection (partial RP) approximation**: $r$ features form an equal-norm tight frame achieving the Welch lower bound $\sigma_c^2 = \frac{r-m}{m(r-1)}$ with equal bias $b$, while $n-r$ features vanish, giving $L(\bar{E}, m, n) = \min_{r\in[m,n]} \frac{1}{n}[r L_{\mathrm{rep}} + (n-r) L_{\mathrm{unrep}}]$. For non-uniform firing probabilities $p_i = p_0 + \delta p_i$, they introduce the per-feature **leverage score** $h_i \equiv s_i^{-2} w_i^\top (\tilde{W}\tilde{W}^\top)^+ w_i$ ($\sum_i h_i = m$) and develop a constrained Lagrange-multiplier perturbation theory around the uniform tight-frame baseline.

作者采用 Anthropic 绑定权重的 ReLU 自编码叠加玩具模型：$h = Wx\in\mathbb R^m$，$y = [W^\top h + b]_+\in\mathbb R^n$，在所有特征等权重下最小化总体均方误差 $L=\frac{1}{n}\mathbb E_x\|y-x\|^2$；输入激活 $x_i=u_i v_i$ 满足 $u_i\sim\mathrm{Bernoulli}(p_i)$、$v_i\sim\mathcal D(\bar v,\sigma_v^2)$，活跃特征总数 $E=\sum_i u_i$ 且 $\bar E\ll n$。记特征向量范数 $s_i=\|w_i\|$，用范数参与比 $r\equiv (\sum_i s_i^2)^2/\sum_i s_i^4\in[1,n]$ 定义有效已表征特征数，并以 $r/n$ 作为相变序参量。理论上，作者构建了**部分随机投影（Partial RP）近似**：假设 $r$ 个特征构成达到 Welch 下界 $\sigma_c^2=\frac{r-m}{m(r-1)}$ 的等范数紧框架并共享偏置 $b$，其余 $n-r$ 个特征范数为零，从而通过变分优化 $L(\bar E,m,n)=\min_{r\in[m,n]}\frac{1}{n}[r L_{\mathrm{rep}}+(n-r)L_{\mathrm{unrep}}]$ 决定最优表征规模与相边界。对于非均匀概率 $p_i=p_0+\delta p_i$，作者引入单特征 **leverage score** $h_i\equiv s_i^{-2}w_i^\top(\tilde W\tilde W^\top)^+ w_i$（满足归一化约束 $\sum_i h_i=m$），并在均匀紧框架基态附近建立带拉格朗日乘子的二阶微扰线性响应理论。

**4. Methodology / 研究方法**　Sec. 3, App. B–C (pp. 3–9, 24–35)

The study combines three mutually reinforcing methodologies: (i) **Direct large-scale toy-model training** in PyTorch (FP32 on Nvidia L40S) across $n \in [1000, 65536]$ (main text $n=10000$) and $m \in [10, 16384]$, using online fresh-batch sampling (batch size $=n$, $3\times 10^4$ Adam steps with cosine LR decay, verified up to $5\times 10^4$ steps and 10 seeds) to isolate population-loss geometry from finite-sample noise; (ii) **Diagnostic constrained models**—an Equal-Norm (EN) model forcing all norms equal while freeing directions, and a Random Projection (RP) model freezing unit-sphere directions—to separately audit the Welch bound, mean-field decoupling, Gaussianity/skewness of crosstalk noise, and finite-size scaling in the double limit $n\to\infty$ then $\bar{E}/n\to 0$; and (iii) **Controlled statistical ensembles** via the Pólya–Eggenberger urn (delta, hypergeometric, binomial, beta-binomial) to tune $\sigma_E^2$ independently of $\bar{E}$, alongside power-law $p_i \propto i^{-\epsilon_p}$ sweeps to test the leverage-score perturbation theory.

本研究结合了三种相互印证的方法：（i）**大规模在线玩具模型训练**：在 PyTorch（FP32，Nvidia L40S）上扫描 $n\in[1000,65536]$（主文 $n=10000$）与 $m\in[10,16384]$，每步从真实分布重采样新批次（批大小 $=n$，Adam 训练 $3\times 10^4$ 步配合余弦学习率衰减，并验证至 $5\times 10^4$ 步与 10 随机种子），从而剥离有限样本噪音、纯粹刻画总体损失景观；（ii）**受限诊断对照模型**：构造等范数模型（EN，锁定等范数而自由优化方向）与随机投影模型（RP，冻结球面随机方向仅优化标量 $s,b$），逐项拆解 Welch 紧框架条件、均值场解耦、串扰噪音的非高斯偏度以及 $n\to\infty$ 再 $\bar E/n\to 0$ 双重极限下的有限尺寸效应；（iii）**可控数据统计系综**：利用 Pólya–Eggenberger 瓮模型（退化分布、超几何、二项、Beta-二项）在固定 $\bar E$ 下连续调节激活数方差 $\sigma_E^2$，并结合幂律 $p_i\propto i^{-\epsilon_p}$ 扫描检验 leverage score 微扰理论。

**5. Key Derivations / 关键推导**　App. A.1–A.5 (pp. 13–24)

Five analytical derivations form the backbone of the paper:

1. **Suboptimality of non-superposition (App. A.1.1 & A.4.2)**: Adding one antipodal feature to $m$ orthonormal features yields gain $O(\bar{E}/n)$ against interference cost $O(\bar{E}^2/n^2)$; similarly, in weak superposition $r=m+\Delta r$, gain $\sim \Delta r \bar{E}/n$ dominates cost $\sim \Delta r \bar{E}^2/n^2$, proving $r_{\mathrm{opt}} > m$ always for $\bar{E}\ll n$.
2. **Large-width asymptotic loss (App. A.4.1, Eqs. 65–79)**: With ansatz $b = -\beta\sigma_\eta(\bar{E})$ and $s = 1 + \Delta s\sigma_\eta(\bar{E})$, optimizing $\Delta s$ gives $\Delta s_{\mathrm{opt}} = \frac{\beta\bar{v}}{2(\sigma_v^2+\bar{v}^2)}$, and balancing the inactive-leakage function $F(\beta/\sqrt{2}) \sim \frac{e^{-\beta^2/2}}{\sqrt{2\pi}(\beta/\sqrt{2})^3}$ against active distortion yields $\beta \approx \sqrt{2\log(n/\bar{E})}$. Crucially, $(\bar{v}^2+\sigma_v^2)$ cancels out, yielding $L_{\mathrm{pRP}} = \frac{2\sigma_v^2\bar{E}^2}{nm}\log\frac{n}{\bar{E}}$ (Eq. 14/79).
3. **Critical width with externality factor of 2 (App. A.4.1, Eqs. 80–84)**: Substituting $L_{\mathrm{rep}} \propto r$ into $L_{\mathrm{pRP}}(r) = \frac{r}{n}L_{\mathrm{rep}} + \frac{n-r}{n}L_{\mathrm{unrep}}$ makes total loss quadratic in $r$; minimizing over $r$ gives $r_{\mathrm{opt}} = \min\!\left(\frac{mn(\bar{v}^2+\sigma_v^2)}{4\bar{E}\sigma_v^2\log(n/\bar{E})}, n\right)$ and $m^* = \frac{4\sigma_v^2}{\bar{v}^2+\sigma_v^2}\bar{E}\log\frac{n}{\bar{E}}$—twice the naive single-feature breakeven width because adding a feature also degrades all other represented features.
4. **Activation-count fluctuation correction (App. A.4.3, Eqs. 93–98)**: Expanding $F\!\left(\frac{\beta}{\sqrt{2}}\sqrt{\frac{\bar{E}_r}{E_r}}\right)\frac{E_r}{\bar{E}_r}$ to second order in $\delta E_r$ produces strictly positive corrections (since $F'<0, F''>0$), so $L_{\mathrm{rep}}$ grows linearly in $\sigma_E^2$ and shifts $m^*$ upward.
5. **Leverage-score SVD identity and non-uniform perturbation (App. A.5, Eqs. 99–135)**: Using $\tilde{W}=U\Sigma V^\top$, the authors prove the exact identity $\sum_{j\neq i} c_{ij}^2 = h_i\big[(\mathrm{Mean}_{V_i}\sigma_j^2)^2 + \mathrm{Var}_{V_i}\sigma_j^2\big]-1$ with $\mathrm{Mean}_{V_i}\sigma_j^2 = 1/h_i$, yielding $\sum_{j\neq i} c_{ij}^2 \approx 1/h_i$ for nearly tight frames ($m\ll n$). Expanding the Lagrangian $\tilde{L} = nL + A(\sum_i h_i - m)$ to second order gives $L = L|_0 - c\sum_i \delta p_i^2$ with $c = \frac{1}{2n}(V'|_0)^\top (H'|_0)^{-1} V'|_0 > 0$ (as $H'|_0 \succ 0$ and $H_{pp}|_0 = 0$), and linear response signs $\delta h_i/\delta p_i > 0,\ \delta b_i/\delta p_i > 0,\ \delta s_i/\delta p_i < 0$.
全文由五项核心解析推导支撑：

1. **无叠加构型的严格次优性（App. A.1.1 & A.4.2）**：在 $m$ 个正交向量上增加 1 个对跖特征，收益为 $O(\bar E/n)$ 而干扰代价仅 $O(\bar E^2/n^2)$；在弱叠加极限 $r=m+\Delta r$ 下同样有收益 $\sim\Delta r\bar E/n$ 远大于代价 $\sim\Delta r\bar E^2/n^2$，严格证明只要 $\bar E\ll n$ 必有 $r_{\mathrm{opt}}>m$。
2. **大宽度渐近损失（App. A.4.1，Eqs. 65–79）**：取拟设 $b=-\beta\sigma_\eta(\bar E)$、$s=1+\Delta s\sigma_\eta(\bar E)$，解析优化得 $\Delta s_{\mathrm{opt}}=\frac{\beta\bar v}{2(\sigma_v^2+\bar v^2)}$；再平衡非活跃特征泄露函数 $F(\beta/\sqrt{2})\sim \frac{e^{-\beta^2/2}}{\sqrt{2\pi}(\beta/\sqrt{2})^3}$ 与活跃特征失真，得鞍点 $\beta\approx\sqrt{2\log(n/\bar E)}$。巧妙的是因子 $(\bar v^2+\sigma_v^2)$ 恰好消去，得出 $L_{\mathrm{pRP}}=\frac{2\sigma_v^2\bar E^2}{nm}\log\frac{n}{\bar E}$（Eq. 14/79）。
3. **含外部性因子 2 的临界宽度（App. A.4.1，Eqs. 80–84）**：将 $L_{\mathrm{rep}}\propto r$ 代入 $L_{\mathrm{pRP}}(r)=\frac{r}{n}L_{\mathrm{rep}}+\frac{n-r}{n}L_{\mathrm{unrep}}$，总损失成为 $r$ 的二次凸函数；求极小得 $r_{\mathrm{opt}}=\min\!\left(\frac{mn(\bar v^2+\sigma_v^2)}{4\bar E\sigma_v^2\log(n/\bar E)},n\right)$ 与 $m^*=\frac{4\sigma_v^2}{\bar v^2+\sigma_v^2}\bar E\log\frac{n}{\bar E}$——该临界宽度是单特征朴素收支平衡点的 2 倍，因为新增一个表征特征不仅自身产生串扰损失，还对所有其他已表征特征施加负外部性。
4. **活跃特征数涨落** $\sigma_E^2$ **修正（App. A.4.3，Eqs. 93–98）**：将 $F\!\left(\frac{\beta}{\sqrt{2}}\sqrt{\frac{\bar E_r}{E_r}}\right)\frac{E_r}{\bar E_r}$ 围绕 $\bar E_r$ 做二阶展开，因 $F'<0$ 且 $F''>0$，所有修正项严格为正，证明 $L_{\mathrm{rep}}$ 在最低阶随 $\sigma_E^2$ 线性增长，并推动 $m^*$ 右移。
5. **Leverage Score 的 SVD 恒等式与非均匀微扰（App. A.5，Eqs. 99–135）**：借助 $\tilde W=U\Sigma V^\top$ 严格证明 $\sum_{j\neq i} c_{ij}^2 = h_i\big[(\mathrm{Mean}_{V_i}\sigma_j^2)^2+\mathrm{Var}_{V_i}\sigma_j^2\big]-1$ 且 $\mathrm{Mean}_{V_i}\sigma_j^2=1/h_i$，从而在近紧框架与 $m\ll n$ 下得 $\sum_{j\neq i} c_{ij}^2\approx 1/h_i$。将拉格朗日量 $\tilde L=nL+A(\sum_i h_i-m)$ 展至二阶，利用均匀解局域极小（$H'|_0\succ 0$）及 $L_f$ 对 $p_i$ 仿射（$H_{pp}|_0=0$），严格证明 $L=L|_0-c\sum_i\delta p_i^2$（$c>0$），并数值验证线性响应符号 $\delta h_i/\delta p_i>0,\ \delta b_i/\delta p_i>0,\ \delta s_i/\delta p_i<0$。
**6. Key Findings / 主要发现**　Sec. 3.1–3.3 & App. C (pp. 3–9, 25–35)

- **Continuous phase transition in representation completeness**: As width $m$ increases, the $(s_i, b_i)$ distribution transitions from bimodal (partial representation, $m < r < n$) to unimodal (full representation, $r = n$) continuously at $m^* \sim \bar{E}\log(n/\bar{E})$, matching the classical compressed-sensing threshold (Figs. 2, 4). Even in the partial phase, $r/m > 1$ always, peaking near $m^*$.
- **Regime change in loss scaling**: For $m \ll m^*$, $L \approx \frac{\bar{E}}{n}(\bar{v}^2+\sigma_v^2)$ scales linearly with $\bar{E}$ and weakly with $m$; for $m^* \ll m \ll n$, $L \approx \frac{2\sigma_v^2\bar{E}^2}{nm}\log(n/\bar{E})$ scales quadratically with $\bar{E}$ (up to $\log$) and inversely with $m$ (Figs. 2c, 5).
- **Fine-grained geometry of trained frames**: Trained EN frames saturate both the mean ($-\frac{1}{n-1}$) and variance ($\frac{n-m}{m(n-1)}$) Welch bounds (Fig. 13), yet beat Gaussian RP at finite $m/n$ by sculpting **negatively skewed** crosstalk noise to suppress positive-tail ReLU leakage; this skewness vanishes as $m/n \to 0$, confirming asymptotic exactness of partial RP in $1\ll \bar{E}\ll n$ (Figs. 14–18).
- **Sensitivity to higher-order data statistics**: Increasing activation variance $\sigma_v$ raises $L$ while *lowering* $m^*$ (Fig. 11); increasing active-count variance $\sigma_E^2$ raises full-phase $L$ linearly and increases $m^*$ (Figs. 20–21); increasing power-law frequency skew $\epsilon_p$ (for $\epsilon_p \lesssim 1$) delays $m^*$ while lowering $L$ via anisotropic leverage-score allocation (Figs. 6–7, 22–25).
- **表征完备性的连续相变**：随宽度 $m$ 增加，$(s_i, b_i)$ 分布从双峰（部分表征相，$m<r<n$）连续过渡到单峰（完整表征相，$r=n$），临界宽度满足 $m^*\sim\bar E\log(n/\bar E)$，与经典压缩感知阈值吻合（Figs. 2, 4）。即使在部分表征相内，$r/m$ 也始终大于 1 且在相变点附近达到峰值。
- **损失标度律的跨相变切换**：在 $m\ll m^*$ 区间，$L\approx\frac{\bar E}{n}(\bar v^2+\sigma_v^2)$ 随 $\bar E$ 线性增长且对 $m$ 依赖极弱；在 $m^*\ll m\ll n$ 区间，$L\approx\frac{2\sigma_v^2\bar E^2}{nm}\log(n/\bar E)$ 随 $\bar E$ 近似二次增长且按 $1/m$ 衰减（Figs. 2c, 5）。
- **训练紧框架的精细几何**：训练出的 EN 框架精确饱和均值（$-\frac{1}{n-1}$）与方差（$\frac{n-m}{m(n-1)}$）Welch 界（Fig. 13），但仍在有限 $m/n$ 下略优于高斯 RP——原因在于模型主动塑形出**负偏态**的串扰分布以压制正尾部通过 ReLU 泄露；该偏度随 $m/n\to 0$ 消失，证实 Partial RP 在 $1\ll\bar E\ll n$ 双重极限下渐近精确（Figs. 14–18）。
- **对高阶数据统计的敏感性**：增大激活幅值方差 $\sigma_v$ 会抬高 $L$ 却*降低* $m^*$（Fig. 11）；增大活跃特征数方差 $\sigma_E^2$ 使完整相损失线性上升并推高 $m^*$（Figs. 20–21）；在中等幂律区间 $\epsilon_p\lesssim 1$ 内，增大非均匀指数 $\epsilon_p$ 通过各向异性的 leverage score 分配推迟 $m^*$ 同时降低总损失 $L$（Figs. 6–7, 22–25）。
**7. Limitations / 局限性**　Sec. 5, App. A.4.1, A.5.3, C.3 (pp. 9, 19, 24, 33–35)

The model relies completely on the linear representation hypothesis and a predefined, orthogonal ground-truth feature basis with a pure MSE identity-reconstruction objective under infinite online sampling (ignoring finite-sample generalization). Theoretically, the Gaussian crosstalk approximation misses the finite-$m/n$ negative skewness; the large-width asymptotic formula for $m^*$ (Eq. 84) actually predicts the *wrong* monotonicity in $\sigma_v$ compared to exact numerical partial RP and experiments (Fig. 11a); the non-uniform perturbation theory requires $\epsilon_p \log n \ll 1$ (violated even at $\epsilon_p=0.2, n=10000$), neglects spectral variance $h_i\mathrm{Var}_{V_i}\sigma_j^2$ and frequency-correlated overlaps (such as ETF-like frequent clusters in Liu et al., 2025), and the sharp partial/full phase boundary dissolves altogether at strong heterogeneity ($\epsilon_p \gtrsim 1$, e.g., $\epsilon_p=2$ in Fig. 22). Correlations are restricted to exchangeable urn ensembles, and extensions to deep attention/MLP architectures or cross-entropy tasks remain unverified.

该工作完全建立在线性表征假设与预定义正交真实特征基之上，目标函数仅为无限在线采样下的恒等重构 MSE 损失（完全剥离了有限样本泛化与统计学习复杂度）。在理论层面，高斯串扰近似忽略了有限 $m/n$ 下的负偏态；大宽度渐近临界宽度公式 Eq. (84) 对 $\sigma_v$ 的单调性预测甚至与实验和精确数值 Partial RP 相反（Fig. 11a）；非均匀微扰展开要求 $\epsilon_p\log n\ll 1$（即便在 $\epsilon_p=0.2, n=10000$ 时也已严重超界），且忽略了奇异值谱方差项 $h_i\mathrm{Var}_{V_i}\sigma_j^2$ 与频率相关的结构化重叠（如 Liu et al., 2025 中高频特征趋近 ETF 构型）；当非均匀度过强（$\epsilon_p\gtrsim 1$，如 Fig. 22 中 $\epsilon_p=2$）时，双峰合并、相变定义本身失效。特征相关性也仅限于可交换瓮模型，对多层 Transformer 架构、交叉熵目标与自然数据的推广尚待检验。

**8. Implications / 理论意义**　Sec. 3.2, 4, 5 (pp. 6–9)

D19 unifies three previously separate threads—superposition geometry (Elhage et al., 2022), compressed-sensing phase transitions (Donoho, 2006; Amelunxen et al., 2014), and inverse-width neural scaling laws (Liu et al., 2025, D18)—into a single phase diagram. It reveals that compressed sensing's $m \sim \bar{E}\log(n/\bar{E})$ threshold is not merely a decoding bound for fixed random dictionaries, but an **optimization phase boundary** below which trained networks actively abandon features. Practically, it explains why narrow distilled student LLMs hit a loss floor below a critical width (Sarkar & Deka, 2026) and suggests that measuring critical width transitions and loss-scaling prefactors in real LLMs (e.g., via SAEs) could indirectly infer latent feature counts $n$ and sparsity statistics $\bar{E}$ of natural language.

D19 将此前相对割裂的三条理论线索——表征叠加几何（Elhage et al., 2022）、压缩感知相变阈值（Donoho, 2006; Amelunxen et al., 2014）与反比宽度神经标度律（Liu et al., 2025, D18）——统一进同一张相图之中。它揭示了压缩感知的 $m\sim\bar E\log(n/\bar E)$ 界不仅是对固定随机字典的可解码下界，更是一条**优化相边界**：低于该宽度时，训练中的神经网络会主动放弃部分特征。在应用层面，该理论解释了窄宽度蒸馏学生模型在临界宽度以下撞上损失地板的现象（Sarkar & Deka, 2026），并提示我们或许可以通过测量真实 LLM 的相变宽度与损失标度系数（结合 SAE），反推出自然语言中潜在特征总数 $n$ 与稀疏度 $\bar E$ 等隐统计量。

**9. Connections to Our Research / 与当前研究的联系**　Synthesis with KB & Discussion 01

- **Authors' claim**: In Anthropic's toy model of superposition, increasing width $m$ drives a continuous partial-to-full representation phase transition at $m^*\sim\bar{E}\log(n/\bar{E})$, shifting loss scaling from $\propto \bar{E}$ to $\propto \bar{E}^2/m$, while power-law frequency skew delays $m^*$ and reduces $L$ via anisotropic leverage-score allocation.
- **Our interpretation**: D19 directly delineates the validity boundary of D18's $1/m$ scaling law and provides an exact toy-model answer to Core Questions 1 & 2: below $m^*$, scaling width expands *which* features are represented ($r\uparrow$); above $m^*$—even after every feature is already stored ($r=n$)—scaling width remains useful because it suppresses superposition overlap interference (connecting directly to Barlow 2001, G06) at rate $1/m$. Crucially, however, D19 studies **predefined orthogonal feature allocation**, NOT **autonomous feature discovery from entangled natural data**, so its phase transition must not be naively equated with compositional capability emergence in real LLMs.
- **Proposed hypothesis**: In deep predictive models without predefined dictionaries (Core Questions 6 & 7), the decoder's local Jacobian metric $G(h)=J(h)^\top J(h)=WD(h)W^\top$ and expected metric $\bar{G}=\mathbb{E}[G(h)]$ play the structural role of D19's frame operator $S=\tilde{W}\tilde{W}^\top$. Tracking the spectral participation ratio $d_{\mathrm{eff}}=\mathrm{tr}(\bar{G})^2/\mathrm{tr}(\bar{G}^2)$, per-concept leverage scores, and V-information (G10) across width scaling should allow us to distinguish *allocation transitions* (newly unmasked features entering $\mathrm{range}(\bar{G})$) from *interference-reduction scaling* (isotropic flattening of nonzero eigenvalues of $\bar{G}$).
- **Authors' claim（作者原始结论）**：在 Anthropic 叠加玩具模型中，增大宽度 $m$ 在 $m^*\sim\bar E\log(n/\bar E)$ 处驱动从部分表征到完整表征的连续相变，使损失标度从 $\propto\bar E$ 切换为 $\propto\bar E^2/m$；而幂律非均匀频率通过各向异性的 leverage score 分配推迟相变并降低损失。
- **Our interpretation（本文解读）**：D19 直接划定了 D18 的 $1/m$ 标度律的相边界，并在玩具模型中精确回应了核心问题 1 与 2：在 $m^*$ 之下，加宽模型扩充的是“哪些特征被保存”（$r\uparrow$）；在 $m^*$ 之上，即便全部 $n$ 个特征已被完整表征（$r=n$），继续加宽依然按 $1/m$ 削减叠加重叠干扰（与 Barlow 2001, G06 的 overlap reduction 同构）。但必须保持高度批判性：D19 解决的是**预定义正交特征的资源分配阈值**，而非**从纠缠自然数据中自主发现全新特征**，因此不能简单将此相变等同于真实大模型的组合能力涌现。
- **Proposed hypothesis（延伸研究假说）**：在无预定义字典的深度预测模型中（核心问题 6 与 7），解码器的局部 Jacobian 度规 $G(h)=J(h)^\top J(h)=W D(h) W^\top$ 及其期望 $\bar G=\mathbb E[G(h)]$ 在数学结构上直接对应 D19 的框架算子 $S=\tilde W\tilde W^\top$。若沿宽度缩放同时追踪谱参与比 $d_{\mathrm{eff}}=\mathrm{tr}(\bar G)^2/\mathrm{tr}(\bar G^2)$、概念级 leverage score 与 V-information（G10），有望在自然数据模型中区分“表征分配相变”（新特征跨过阈值进入 $\bar G$ 的值域）与“干扰削减标度”（$\bar G$ 非零特征值谱趋于各向同性扁平化）。
</details>

## 深度中文解读

### 1. 一句话总结

在 Anthropic 叠加玩具模型的大特征数与大宽度极限下，增大隐藏宽度 $m$ 会在临界宽度 $m^*\sim \bar{E}\log(n/\bar{E})$ 处驱动表征从**部分表征相**（$m<r<n$，对称特征自发分裂为表征与丢弃两组，损失 $\propto \bar{E}$ 且弱依赖 $m$）到**完整表征相**（$r=n$，全部特征均被表征，损失 $\propto \bar{E}^2/m$）的连续相变，从而划定了 D18（Liu et al. 2025）反比宽度标度律的相边界，并揭示了非均匀激活频率如何通过 leverage score 空间重分配推迟相变却降低总损失。

### 2. 研究背景和核心问题

在可解释性与神经标度律的交叉领域，**线性表征假说（Linear Representation Hypothesis）**与**叠加假说（Superposition Hypothesis）**构成了理解大语言模型内部表征的主流图景：隐藏层状态 $h\in\mathbb{R}^m$ 近似是活跃特征方向向量 $w_i\in\mathbb{R}^m$ 的线性组合；当特征总数 $n$ 远大于模型宽度 $m$ 且输入足够稀疏时，非线性层（如 ReLU + 偏置）能够滤除向量间非正交重叠带来的串扰，使网络在 $m$ 维空间中塞入超过 $m$ 个特征（Elhage et al., 2022）。

然而，在 D19 之前，关于表征叠加的理论刻画存在一道明显的结构断层：

1. **极小规模几何区间（**$m, \bar{E}\sim O(1)$**）**：Elhage et al. (2022) 与 Chen et al. (2023) 揭示了少量向量在极低维隐空间中会结晶为精确的多胞体（如正三角形、正四面体、对跖点等），但这类精细离散几何在 $n, m \gg 1$ 时无法推广。
2. **热力学统计极限区间（**$1\ll \bar{E}\ll m\ll n$**）**：Cowsik et al. (2025) 与 Liu, Liu & Gore (2025, **D18**) 采取了统计学视角——**预先假定所有** $n$ **个特征都已经获得了非零且近正交的表征向量**，并在此前提下推导出了叠加损失按反比宽度衰减 $L\propto 1/m$ 的神经标度律。
由此引出 D19 直击要害的核心问题（Sec. 1, p. 2）：

> **在大特征数与大宽度的热力学极限下，“全部特征都被表征”这一前提是否始终成立？模型宽度** $m$ **与输入数据统计特性（稀疏度** $\bar{E}$**、激活数涨落** $\sigma_E^2$**、幅值方差** $\sigma_v^2$**、频率非均匀性** $\epsilon_p$**）究竟如何共同决定哪些特征获得表征、它们的向量几何构型是什么，以及损失函数在不同表征相态下的标度律如何切换？**

### 3. 为什么这个问题值得研究

1. **补齐叠加理论与神经标度律之间的关键缺环**：D18（Liu et al., 2025）用强叠加解释了 $L\propto 1/m$ 的宽度标度律，但如果模型宽度不够大，这一标度律会不会崩溃？D19 证明它确实会在临界宽度 $m^*$ 以下崩溃为“特征丢弃地板”，直接解释了窄宽度蒸馏学生模型的性能饱和现象（Sarkar & Deka, 2026）。
2. **打通压缩感知与优化动力学**：经典压缩感知理论（Donoho, 2006; Candes et al., 2006; Amelunxen et al., 2014）指出，从 $m$ 个随机线性测量中恢复 $k$-稀疏的 $n$ 维信号需要 $m = O(k\log(n/k))$。D19 证明，这一信息论/几何阈值不仅适用于固定随机字典的解码，更作为一条**端到端优化相边界**自发涌现：低于 $m^*$ 时，即使允许模型自由优化编码与解码矩阵 $W$ 和偏置 $b$，最优策略依然是主动放弃部分特征。
3. **揭示“连续缩放导致阶段性表征涌现”的极简物理机制**：即便在所有特征完全对称、损失函数平滑可微的玩具系统中，优化解也会自发破缺置换对称性（把同分布特征一分为二）；而在非均匀幂律数据下，特征会严格按频率从高到低依次跨过表征阈值。这为理解深度网络中特征随规模逐步解锁提供了清晰可解的理论原型。
### 4. 论文的关键直觉

D19 的全部理论结果可以浓缩为三个高度透明的物理直觉：

1. **表征与丢弃的边际成本竞争（相变起源）**：对单个特征而言，不表征它（$s_i=0$）的代价是其二阶矩决定的固定丢弃误差 $L_{\mathrm{unrep}}\approx (\bar{v}^2+\sigma_v^2)p_i$，完全不随宽度 $m$ 变化；表征它（$s_i\sim O(1)$）则把丢弃误差替换为叠加串扰误差 $L_{\mathrm{rep}}\propto \frac{\bar{E}_r}{m}p_i\log(n/\bar{E})$，它随活跃特征数增长得更快，却随宽度 $m$ 衰减。当 $m$ 很小时，表征全部特征的串扰代价远大于丢弃代价，模型宁可“断尾求生”只保住 $r<n$ 个特征；随着 $m$ 增大，串扰压低，可容纳的特征数 $r$ 连续增加，直至 $r=n$ 发生连续相变。
2. **“部分表征”不等于“无叠加”，且存在负外部性**：即使在部分表征相（$m<m^*$），已表征特征数 $r$ 也**始终严格大于** $m$（Fig. 2d），因为把第 $m+1$ 个特征塞入对跖位置的收益是 $O(\bar{E}/n)$ 而干扰仅 $O(\bar{E}^2/n^2)$。同时，每多表征一个特征不仅自身产生 $L_{\mathrm{rep}}$，还会给已有的 $r$ 个特征增加串扰（外部性），使得真实临界宽度 $m^*$ 恰好是朴素单特征盈亏平衡点的 **2 倍**。
3. **非均匀频率的“马太效应”与空间重分配**：当特征频率服从幂律 $p_i\propto i^{-\epsilon_p}$ 时，出现最少的尾部特征丢弃代价极低，因此必须等到大得多的宽度才值得表征，导致**完整表征相变被推迟（**$m^*$ **增大）**；但另一方面，总隐藏维度 $\sum_i h_i = m$ 是守恒资源，模型把更多有效维度（更高的 leverage score $h_i$）倾斜给高频特征，由于高频特征贡献了绝大部分期望损失，降低它们的串扰（$\propto 1/h_i$）反而使**全局总损失严格下降**。
### 5. 模型结构与基本假设

#### 5.1 模型结构（Sec. 2, pp. 2–3）

采用 Anthropic 绑定权重（tied-weight）的单隐藏层 ReLU 自编码器（Elhage et al., 2022）：

$$
h \equiv Wx \in \mathbb{R}^m, \qquad y \equiv \left[W^\top h + b\right]_+ \in \mathbb{R}^n
$$

其中 $W = (w_1, w_2, \dots, w_n) \in \mathbb{R}^{m\times n}$ 为嵌入/特征字典矩阵（$m < n$，$m$ 称为模型宽度），$b\in\mathbb{R}^n$ 为偏置向量，$[z]_+ \equiv \max(z, 0)$ 为逐元素 ReLU 算子。与 Elhage et al. (2022) 不同，本文赋予**所有特征完全相等的重要性权重**，优化总体均方误差（Eq. 2）：

$$
L \equiv \frac{1}{n}\mathbb{E}_x \|y - x\|^2
$$

#### 5.2 输入数据生成假设（Sec. 2, pp. 2–3 & App. C.2–C.3）

输入向量 $x\in\mathbb{R}^n$ 表示 $n$ 个预定义稀疏特征的激活值：

$$
x_i = u_i v_i, \qquad i = 1, \dots, n
$$

- **激活开关** $u_i$：边际分布为 $u_i \sim \mathrm{Bernoulli}(p_i)$。活跃特征总数 $E \equiv \sum_{i=1}^n u_i$，其均值 $\bar{E} = \sum_{i=1}^n p_i \ll n$ 刻画稀疏度。文中考察三种统计系综：
  1. **均匀独立特征**（Sec. 3.1–3.2）：$u_i$ 相互独立且 $p_i \equiv p = \bar{E}/n$，此时 $E\sim\mathrm{Binomial}(n, \bar{E}/n)$。
  2. **可交换相关特征**（App. C.2）：先由 Pólya–Eggenberger 瓮分布 $\{P_E\}$ 采样总数 $E$（可独立调节方差 $\sigma_E^2$，覆盖退化分布、超几何、二项、Beta-二项四个区间），再从 $n$ 个特征中均匀随机抽取 $E$ 个激活。
  3. **非均匀独立特征**（Sec. 3.3 & App. C.3）：$u_i$ 相互独立，激活概率服从幂律 $p_i = A i^{-\epsilon_p}$（$A = \bar{E}/H_n(\epsilon_p)$，$H_n(\epsilon_p) = \sum_{i=1}^n i^{-\epsilon_p}$，要求 $p_1 < 1$ 且中等非均匀度 $\epsilon_p \lesssim 1$）。
- **激活强度** $v_i$：与 $u_i$ 相互独立且 i.i.d. 服从分布 $\mathcal{D}$（均值 $\bar{v}$，方差 $\sigma_v^2$）。主文取均匀分布 $v_i \sim U[\bar{v}-\sqrt{3}\sigma_v, \bar{v}+\sqrt{3}\sigma_v]$，默认 $\bar{v}=1,\ \sigma_v = 1/\sqrt{3}$（即 $v_i\sim U[0,2]$，与 D18 一致）；App. C.1.2 证明 $\bar{v}$ 仅是平凡缩放因子（$L\to C^2 L$），故不失一般性固定 $\bar{v}=1$。
#### 5.3 表征完备性与序参量（Sec. 2, Eq. 5）

记第 $i$ 个特征向量的欧氏范数为 $s_i \equiv \|w_i\|$。定义**有效已表征特征数**为范数的参与比（participation ratio）：

$$
r \equiv \frac{\left(\sum_{i=1}^n s_i^2\right)^2}{\sum_{i=1}^n s_i^4} \in [1, n]
$$

- 若恰有 $k$ 个特征共享相同非零范数、其余 $n-k$ 个范数为 $0$，则精确有 $r = k$。
- **三个表征区间**：$r \le m$ 为无叠加区间（可正交排列）；$m < r < n$ 为**部分表征相**（存在叠加，但部分特征被牺牲）；$r = n$ 为**完整表征相**。
- 比例 $r/n \in (0, 1]$ 充当相变的**序参量**：$m < m^*$ 时 $r/n < 1$，$m \ge m^*$ 时 $r/n = 1$，在热力学极限 $1\ll \bar{E}, m \ll n$ 下于 $m^*$ 处连续触顶。
### 6. 核心数学公式和推导

以下完整还原原文正文及附录 A.1–A.5 的全部关键数学推导，并明确标出每一步所依赖的假设与近似。

#### 6.1 无叠加基准损失及其严格次优性（App. A.1 & A.1.1, Eqs. 20–33）

**假设**：仅表征前 $m$ 个特征且完全正交，$W = (I_m, 0_{m\times(n-m)})$，前 $m$ 个偏置 $b_1=\dots=b_m=0$，后 $n-m$ 个偏置自由优化。

此时前 $m$ 个特征重构误差严格为零；对第 $i > m$ 个未表征特征，输出恒为 $[b_i]_+$，期望损失为：

$$
L_{\mathrm{NS}} = \frac{1}{n}\sum_{i=m+1}^n \mathbb{E}_{u_i, v_i}\left([b_i]_+ - u_i v_i\right)^2 = \frac{1}{n}\sum_{i=m+1}^n \left([b_i]_+^2 - 2p_i[b_i]_+\bar{v} + p_i(\bar{v}^2+\sigma_v^2)\right)
$$

对 $[b_i]_+$ 求极小得最优偏置 $b_i = p_i \bar{v} > 0$（Eq. 31），代入即得无叠加最小损失（Eq. 30）：

$$
L_{\mathrm{NS}} = \frac{1}{n}\sum_{i=m+1}^n \left[p_i(\bar{v}^2+\sigma_v^2) - p_i^2 \bar{v}^2\right]
$$

**次优性构造证明（App. A.1.1）**：保持前 $m$ 个特征正交，额外令第 $m+1$ 个特征与第 $m$ 个特征成对跖向量（$w_{m+1} = -w_m$）。新增特征消除自身丢弃误差，带来损失**收益**（Eq. 32）：

$$
\Delta L_{\mathrm{gain}} = \frac{1}{n}\left[p_{m+1}(\bar{v}^2+\sigma_v^2) - p_{m+1}^2\bar{v}^2\right] \sim O\!\left(\frac{\bar{E}}{n^2}\right)
$$

而仅当特征 $m$ 与 $m+1$ **同时激活**（联合概率 $p_{m,m+1}$）时才产生干扰代价（Eq. 33）：

$$
\Delta L_{\mathrm{cost}} = \frac{p_{m,m+1}}{n}\,\mathbb{E}_{v_m,v_{m+1}}\left[\left([v_m-v_{m+1}]_+ - v_m\right)^2 + \left([v_{m+1}-v_m]_+ - v_{m+1}\right)^2\right] \sim O\!\left(\frac{\bar{E}^2}{n^3}\right)
$$

在稀疏独立条件 $\bar{E}/n \ll 1$ 下，$\Delta L_{\mathrm{cost}}/\Delta L_{\mathrm{gain}} \sim O(\bar{E}/n) \ll 1$，因此**无叠加构型永远严格次优**。

#### 6.2 等范数紧框架与随机投影（RP）近似（App. A.2, Eqs. 34–51）

针对可交换均匀特征（全表征 $r=n$），基于置换对称性构造**等范数框架（Equal-Norm Frame）**：所有 $s_i = s$、$b_i = b$。定义余弦相似度 $c_{ij} \equiv (w_i\cdot w_j)/s^2$。固定输入中有 $E$ 个活跃特征 $\{a_1,\dots,a_E\}$，总损失拆分为活跃与非活跃两项（Eq. 36）：

$$
L_{\mathrm{EN}}(E, m, n; s, b) = \frac{1}{n\binom{n}{E}}\sum_{a_1,\dots,a_E}\int \mathrm{D}v_{a_1}\cdots\mathrm{D}v_{a_E} \left\{\sum_{i=1}^E \left(\left[s^2 v_{a_i} + \sum_{j\neq i} s^2 c_{a_i a_j} v_{a_j} + b\right]_+ - v_{a_i}\right)^2 + \sum_{i\notin\{a_k\}} \left[\sum_{j=1}^E s^2 c_{i a_j} v_{a_j} + b\right]_+^2\right\}
$$

引入**两步核心近似**（在 $1\ll E$ 极限下）：

1. **均值场近似（Mean-Field Approximation）**：将各特征承受的串扰噪音 $\eta_i = \sum_{j\in\{a_k\}\setminus i} c_{ij} v_j$ 视为与特征指标 $i$ 及自身幅值 $v_i$ 独立的同分布随机变量 $\eta = \sum_{k=1}^E c_{(k)} v_{(k)}$（Eqs. 38–39），损失解耦为（Eqs. 41–42）：
$$
L_{\mathrm{EN}} \approx \frac{E}{n}\,\mathbb{E}_{v,\eta}\left[\left([s^2 v + s^2\eta + b]_+ - v\right)^2\right] + \frac{n-E}{n}\,\mathbb{E}_\eta\left[[s^2\eta + b]_+^2\right] \equiv \frac{E}{n}L_A + \frac{n-E}{n}L_I
$$

1. **高斯 + 紧框架 Welch 下界近似**：将 $\eta$ 近似为高斯分布。由于均值的平移可被偏置 $b\to b - s^2\langle\eta\rangle$ 吸收（且紧框架下 $\langle c_{ij}|_{i\neq j}\rangle \ge -\frac{1}{n-1}$，当 $m\ll n$ 时相对标准差可忽略），取 $\langle\eta\rangle = 0$。其方差满足 Welch 下界（Welch, 1974; Eqs. 43–45）：
$$
\sigma_\eta^2 = E \sigma_c^2 (\bar{v}^2 + \sigma_v^2) \ge E(\bar{v}^2 + \sigma_v^2)\frac{n-m}{m(n-1)}
$$

下界当且仅当归一化向量构成**紧框架（tight frame）**时取到（实验 Fig. 13 证实训练模型精确达到此界）。高斯约束下最小损失对应最小方差，故取等号（Eq. 46）：

$$
\eta \sim \mathcal{N}\!\left(0,\ E(\bar{v}^2+\sigma_v^2)\frac{n-m}{m(n-1)}\right)
$$

当 $m\ll n$ 时，$\frac{n-m}{m(n-1)}\to \frac{1}{m}$，恰与单位球面随机投影向量的重叠方差一致，这就是**随机投影（RP）近似**的由来。

在高斯分布下，非活跃特征的 ReLU 泄露积分 $L_I = \mathbb{E}_\eta[[s^2\eta + b]_+^2]$ 可解析积出（Eqs. 47–48）：

$$
L_I = F\!\left(-\frac{b}{\sqrt{2s^4\sigma_\eta^2}}\right) s^4 \sigma_\eta^2, \qquad F(\beta) \equiv \frac{2\beta^2 + 1}{2}(1 - \mathrm{erf}\,\beta) - \frac{\beta}{\sqrt{\pi}}e^{-\beta^2}
$$

再对随机的活跃特征数分布 $\{p_E\}$ 求期望并优化 $(s, b)$，即得 RP 近似损失（Eq. 51）：

$$
L_{\mathrm{RP}}(\{p_E\}, m, n) = \min_{s, b} \sum_{E=0}^n p_E \left\{\frac{n-E}{n} F\!\left(-\frac{b}{\sqrt{2s^4\sigma_\eta^2(E)}}\right) s^4 \sigma_\eta^2(E) + \frac{E}{n}\mathbb{E}_{v,\eta(E)}\left[\left([s^2 v + s^2\eta + b]_+ - v\right)^2\right]\right\}
$$

#### 6.3 部分随机投影（Partial RP）近似与相变点定义（Sec. 3.1 & App. A.3, Eqs. 6–12, 52–64）

根据实验观察（Fig. 2a–b），将部分表征理想化为**部分等范数框架**：$r\in[m, n]$ 个特征共享范数 $s$ 与偏置 $b$ 并组成 $m$ 维空间中的紧框架，其余 $n-r$ 个特征 $s_i=0$。总损失拆分为（Eq. 6 / Eq. 52）：

$$
L_{\mathrm{pRP}}(\{p_E\}, m, n; r) = \frac{r}{n} L_{\mathrm{rep}} + \frac{n-r}{n} L_{\mathrm{unrep}}
$$

- **已表征组**：直接套用 RP 近似，$L_{\mathrm{rep}} = L_{\mathrm{RP}}(\{p_{E_r}\}, m, r)$，其中 $E_r$ 是落入 $r$ 个已表征特征中的活跃特征数，噪声方差为 $\sigma_\eta^2(E_r) = E_r(\bar{v}^2+\sigma_v^2)\frac{r-m}{m(r-1)}$（Eq. 10）。对于均匀独立特征，$p_{E_r} = \binom{r}{E_r}(\bar{E}/n)^{E_r}(1-\bar{E}/n)^{r-E_r}$（Eq. 54）；对于一般可交换均匀特征，由超几何卷积给出 $p_{E_r} = \sum_{E=E_r}^n p_E \binom{r}{E_r}\binom{n-r}{E-E_r}/\binom{n}{E}$（Eq. 55）。
- **未表征组**：与 App. A.1 完全相同，均匀情况下取极小值为（Eq. 7 / Eq. 60）：
$$
L_{\mathrm{unrep}} = (\bar{v}^2 + \sigma_v^2)\frac{\bar{E}}{n} - \bar{v}^2\frac{\bar{E}^2}{n^2}
$$

（注：训练模型中未表征特征的偏置常停留在负值而非最优值 $p_i\bar{v}$，因为 $b_i<0$ 时 ReLU 梯度消失，但多出的损失 $p_i^2\bar{v}^2 \sim O(\bar{E}^2/n^2)$ 可忽略，p. 17。）

最后对表征规模 $r\in[m, n]$ 做变分优化，并定义临界宽度 $m^*$（Eqs. 12, 62–64）：

$$
L_{\mathrm{pRP}}(\{p_E\}, m, n) = \min_{r\in[m,n]} L_{\mathrm{pRP}}(\{p_E\}, m, n; r), \qquad r_{\mathrm{opt}} = \arg\min_{r\in[m,n]} L_{\mathrm{pRP}}(\{p_E\}, m, n; r)
$$

$$
m^* \equiv \inf\left\{m : r_{\mathrm{opt}}(\{p_E\}, m, n) = n\right\}
$$

#### 6.4 渐近分析：大宽度极限、临界宽度、弱叠加极限与 $\sigma_E^2$ 涨落修正（App. A.4.1–A.4.3, Eqs. 65–98）

##### （1）大宽度极限 $1\ll \bar{E}\ll m < n$ 与损失标度律（App. A.4.1, Eqs. 65–81）

在此极限下，串扰方差 $\sigma_\eta^2(\bar{E}) \sim \frac{\bar{E}r}{mn}\frac{r-m}{r-1}(\bar{v}^2+\sigma_v^2) \ll 1$。因此抵消非活跃噪音所需的偏置很小（$b \sim -\sigma_\eta$），且活跃特征几乎不被 ReLU 截断（$s^2 v + s^2\eta + b > 0$ 几乎处处成立），活跃项可直接去掉 ReLU（Eqs. 65–66）：

$$
\mathbb{E}_{v,\eta}\left[\left([s^2 v + s^2\eta + b]_+ - v\right)^2\right] \approx (s^2 - 1)^2\sigma_v^2 + \left[(s^2 - 1)\bar{v} + b\right]^2 + s^4\sigma_\eta^2
$$

采用一阶标度拟设（Eqs. 67–68）：

$$
b = -\beta\sigma_\eta(\bar{E}) + O(\sigma_\eta^2(\bar{E})), \qquad s = 1 + \Delta s\,\sigma_\eta(\bar{E}) + O(\sigma_\eta^2(\bar{E}))
$$

利用 $s^2 - 1 \approx 2\Delta s\,\sigma_\eta(\bar{E})$、$E_r/r \sim \bar{E}/n \ll 1$ 及 $\bar{E}_r = r\bar{E}/n$，保留至 $\sigma_\eta^2(\bar{E})$ 主导阶，得到（Eq. 69）：

$$
L_{\mathrm{rep}} \approx \sum_{E_r} p_{E_r} F\!\left(\frac{\beta}{\sqrt{2}}\sqrt{\frac{\bar{E}}{E_r}}\right)\frac{E_r}{\bar{E}}\sigma_\eta^2(\bar{E}) + \frac{\bar{E}}{n}\left[4\Delta s^2\sigma_v^2 + (2\Delta s\bar{v} - \beta)^2 + \frac{r}{n} + \frac{r\sigma_{E_r}^2}{n\bar{E}_r^2}\right]\sigma_\eta^2(\bar{E})
$$

该式关于 $\Delta s$ 为精确二次函数，求导令零即得最优范数修正（Eq. 71）：

$$
\Delta s_{\mathrm{opt}} = \frac{\beta\bar{v}}{2(\sigma_v^2 + \bar{v}^2)}
$$

代回消去 $\Delta s$ 后得（Eq. 70）：

$$
L_{\mathrm{rep}} = \left\{\sum_{E_r} p_{E_r} F\!\left(\frac{\beta}{\sqrt{2}}\sqrt{\frac{\bar{E}}{E_r}}\right)\frac{E_r}{\bar{E}} + \frac{\bar{E}}{n}\left(\frac{\beta^2\sigma_v^2}{\sigma_v^2 + \bar{v}^2} + \frac{r}{n} + \frac{r\sigma_{E_r}^2}{n\bar{E}_r^2}\right)\right\}\sigma_\eta^2(\bar{E})
$$

当 $r=n$ 时即为 Eq. (72)，立即可见当 $m\ll n$ 时 $L_{\mathrm{pRP}}\propto \sigma_\eta^2(\bar{E})\propto 1/m$（Eq. 73）。进一步在 $\sigma_E \ll \bar{E}$（例如均匀独立特征 $1\ll \bar{E}$ 时 $\sigma_E/\bar{E} \approx 1/\sqrt{\bar{E}} \ll 1$）下，$p_E$ 高度集中于 $\bar{E}$，简化为（Eq. 74）：

$$
L_{\mathrm{pRP}}(\bar{E}, m, n) = \min_\beta \left\{F\!\left(\frac{\beta}{\sqrt{2}}\right) + \frac{\bar{E}}{n}\left(\frac{\beta^2\sigma_v^2}{\sigma_v^2+\bar{v}^2} + 1\right)\right\}\sigma_\eta^2(\bar{E})
$$

对 $\beta$ 求一阶最优条件（Eq. 75）：

$$
\frac{1}{\sqrt{2}}F'\!\left(\frac{\beta}{\sqrt{2}}\right) + \frac{\bar{E}}{n}\frac{2\sigma_v^2\beta}{\sigma_v^2+\bar{v}^2} = 0
$$

由于 $\bar{E}/n \ll 1$，最优 $\beta$ 很大。代入大宗量渐近式 $F(x) \sim \frac{e^{-x^2}}{2\sqrt{\pi}x^3}$（$x\to\infty$，Eq. 76），指数项主导给出鞍点解（Eq. 77）：

$$
\beta \approx \sqrt{2\log\frac{n}{\bar{E}}}
$$

将 $\beta^2 = 2\log(n/\bar{E})$ 与 $\sigma_\eta^2(\bar{E}) = \bar{E}(\bar{v}^2+\sigma_v^2)\frac{n-m}{m(n-1)}$ 代入 Eq. (74)，注意到**$(\bar{v}^2+\sigma_v^2)$ 项精确相消**，直接得到完整表征相的渐近损失（Eqs. 78–79 & Eq. 14）：

$$
L_{\mathrm{pRP}} = 2\sigma_v^2 \frac{\bar{E}^2}{nm}\frac{n-m}{n-1}\log\frac{n}{\bar{E}} \xrightarrow{m\ll n} \frac{2\sigma_v^2 \bar{E}^2}{nm}\log\frac{n}{\bar{E}}
$$

同样地，对部分表征组（条件 $1\ll r\bar{E}/n \ll m < r$），可得（Eqs. 80–81 & Eq. 13）：

$$
L_{\mathrm{rep}} = 2\sigma_v^2 \frac{\bar{E}^2 r}{n^2 m}\frac{r-m}{r-1}\log\frac{n}{\bar{E}} \xrightarrow{m\ll r} \frac{2\sigma_v^2 \bar{E}^2 r}{n^2 m}\log\frac{n}{\bar{E}}
$$

##### （2）临界宽度 $m^*$ 与外部性因子 2（App. A.4.1, Eqs. 82–84）

将 Eq. (81) 代入部分表征总损失，保留 $L_{\mathrm{unrep}}$ 主导项 $\frac{\bar{E}}{n}(\bar{v}^2+\sigma_v^2)$，得到关于 $r$ 的显式二次凸函数（Eq. 82）：

$$
L_{\mathrm{pRP}}(\bar{E}, m, n; r) = \frac{2\sigma_v^2 \bar{E}^2 r^2}{n^3 m}\log\frac{n}{\bar{E}} + \frac{n-r}{n}\frac{\bar{E}}{n}(\bar{v}^2 + \sigma_v^2)
$$

对 $r$ 求导置零并截断于 $n$，给出最优表征特征数与临界宽度（Eqs. 83–84）：

$$
r_{\mathrm{opt}} = \min\!\left(\frac{mn(\bar{v}^2 + \sigma_v^2)}{4\bar{E}\sigma_v^2 \log(n/\bar{E})},\ n\right), \qquad m^* = \frac{4\sigma_v^2}{\bar{v}^2 + \sigma_v^2}\,\bar{E}\log\frac{n}{\bar{E}}
$$

**极其关键的物理注记**：正文 Sec. 3.2 的启发式论证通过令单特征代价相等 $L_{\mathrm{rep}} = L_{\mathrm{unrep}}$ 估算临界宽度，得到系数为 $2\sigma_v^2/(\bar{v}^2+\sigma_v^2)$；而精确变分推导给出的系数是 $4\sigma_v^2/(\bar{v}^2+\sigma_v^2)$**（恰好是 2 倍）**。因为 $\frac{\partial}{\partial r}(r L_{\mathrm{rep}}) = L_{\mathrm{rep}} + r\frac{\partial L_{\mathrm{rep}}}{\partial r} = 2 L_{\mathrm{rep}}$——多表征 1 个特征除了产生自身串扰外，还抬高了其余所有 $r$ 个特征的串扰方差（负外部性）。同时，作者坦承 Eq. (84) 在 $\sigma_v$ 变化上存在局限：Eq. (84) 预言 $m^*$ 随 $\sigma_v$ 增大，但数值 Partial RP 与实验均显示 $m^*$ 随 $\sigma_v$ **减小**（Fig. 11a），这是因为在相变点附近 $\sigma_\eta$ 并非无穷小，ReLU 非线性破坏了大宽度渐近展开（App. A.4.1 p. 19 & C.1.2 p. 26）。

##### （3）弱叠加极限 $r - m \ll m$（App. A.4.2, Eqs. 85–92）

设 $r = m + \Delta r$（$\Delta r \ll m$，且 $m\gg n/\bar{E}$ 保证 $\bar{E}_r \gg 1$），此时噪声方差 $\sigma_\eta^2(\bar{E}_r) \approx \frac{\bar{E}\Delta r}{nm}(\bar{v}^2+\sigma_v^2) \ll 1$（Eq. 86）。采用与 A.4.1 相同的拟设 $b=-\beta\sigma_\eta(\bar{E}_r)$、$s=1+\Delta s\sigma_\eta(\bar{E}_r)$，得已表征损失 $L_{\mathrm{rep}}(r) \sim \frac{\bar{E}}{n}\sigma_\eta^2(\bar{E}_r)$，因此额外表征 $\Delta r$ 个特征的串扰总代价为 $r L_{\mathrm{rep}}(r) \sim \frac{\bar{E}^2 \Delta r}{n^2}$（Eq. 91），而减少未表征误差的收益为 $-\Delta r L_{\mathrm{unrep}} \approx -\Delta r \frac{\bar{E}}{n}$（Eq. 92）。因 $\bar{E}/n \ll 1$，收益压倒代价，在 Partial RP 理论内再次证实无叠加（$\Delta r=0$）永非最优。

##### （4）活跃特征数涨落 $\sigma_E^2$ 的最低阶修正（App. A.4.3, Eqs. 93–98）

当 $\sigma_{E_r} \ll \bar{E}_r$ 且 $1\ll \bar{E}_r \ll m < r \le n$ 时，将 Eq. (95) 中的 $g(E_r) \equiv F\!\left(\frac{\beta}{\sqrt{2}}\sqrt{\frac{\bar{E}_r}{E_r}}\right)\frac{E_r}{\bar{E}_r}$ 围绕 $E_r = \bar{E}_r$ 做泰勒二阶展开。因 $\mathbb{E}[E_r-\bar{E}_r]=0$、$\mathbb{E}[(E_r-\bar{E}_r)^2]=\sigma_{E_r}^2$，直接算出二阶导系数，得（Eq. 96）：

$$
L_{\mathrm{rep}} = \min_\beta \left\{F\!\left(\frac{\beta}{\sqrt{2}}\right) - F'\!\left(\frac{\beta}{\sqrt{2}}\right)\frac{\beta\sigma_{E_r}^2}{8\sqrt{2}\bar{E}_r^2} + F''\!\left(\frac{\beta}{\sqrt{2}}\right)\frac{\beta^2\sigma_{E_r}^2}{16\bar{E}_r^2} + \frac{\bar{E}}{n}\left(\frac{\beta^2\sigma_v^2}{\sigma_v^2+\bar{v}^2} + 1 + \frac{\sigma_{E_r}^2}{\bar{E}_r^2}\right)\right\}\sigma_\eta^2(\bar{E}_r)
$$

验证辅助函数导数符号：$F'(x) = 2x(1-\mathrm{erf}\,x) - \frac{2}{\sqrt{\pi}}e^{-x^2} < 0$，$F''(x) = 2(1-\mathrm{erf}\,x) > 0$。因此括号中与 $\sigma_{E_r}^2$ 成正比的三项**全部严格为正**！记 $\sigma_{E_r}=0$ 时的最优偏置参数为 $\beta_0$，由包络定理（一阶变分为零），$\beta = \beta_0 + \Delta\beta\,\sigma_{E_r}^2 + O(\sigma_{E_r}^4)$（Eqs. 97–98）对损失的修正从 $O(\sigma_{E_r}^4)$ 才开始出现，故最低阶上 $L_{\mathrm{rep}}$ **随** $\sigma_E^2$ **严格线性增长**，从而抬高 $m^*$。

#### 6.5 非均匀激活概率的微扰理论与 Leverage Score 有效维度（App. A.5, Eqs. 99–135）

设特征独立激活，激活概率在均值附近做弱微扰：$p_i = p_0 + \delta p_i$（$|\delta p_i|\ll p_0$，$\sum_i \delta p_i = 0$）。在完整表征相中，纯各向同性的 Partial RP 近似只依赖均值 $p_0$，无法解释为何 $L$ 随非均匀度 $\epsilon_p$ 下降。为此，作者引入各向异性的空间分配度量——**Leverage Score**。

##### （1）Leverage Score 与 SVD–Gram 精确恒等式（App. A.5.1, Eqs. 100–118）

定义归一化字典矩阵 $\tilde{W} = (w_1/s_1, \dots, w_n/s_n) \in \mathbb{R}^{m\times n}$，Gram 矩阵 $G = \tilde{W}^\top \tilde{W}\in\mathbb{R}^{n\times n}$（$G_{ij} = c_{ij},\ G_{ii}=1$），框架算子 $S = \tilde{W}\tilde{W}^\top \in \mathbb{R}^{m\times m}$。第 $i$ 个特征的 **leverage score** 定义为（Eq. 17 / Eq. 101）：

$$
h_i \equiv \frac{1}{s_i^2} w_i^\top (\tilde{W}\tilde{W}^\top)^+ w_i = \left[\tilde{W}^\top (\tilde{W}\tilde{W}^\top)^+ \tilde{W}\right]_{ii}
$$

它满足四条作为“特征所占有效维度”的理想公理（p. 21）：（a）**归一化**：若列向量张成 $\mathbb{R}^m$，则 $\sum_{i=1}^n h_i = m$（Eq. 102）；（b）**全局正交不变性**：$W\to RW$（$R\in O(m)$）时 $h_i$ 不变；（c）**子空间可分性**：若子集 $A$ 张成 $d$ 维子空间且与补集正交，则 $\sum_{i\in A} h_i = d$；（d）**有界性**：$h_i \in [0, 1]$（正交独占一维时为 1，零向量约定为 0）。

对 $\tilde{W}$ 做奇异值分解 $\tilde{W} = U\Sigma V^\top$（奇异值 $\sigma_1,\dots,\sigma_m$），同时计算两式（Eqs. 108–113）：

$$
h_i = \left[V \Sigma^\top \Sigma (\Sigma\Sigma^\top)^+ \Sigma^\top \Sigma \cdots\right]_{ii} = \sum_{j=1}^m V_{ij}^2
$$

$$
\sum_{j\neq i} \left(\frac{w_i\cdot w_j}{s_i s_j}\right)^2 = (GG^\top)_{ii} - 1 = (\tilde{W}^\top \tilde{W}\tilde{W}^\top \tilde{W})_{ii} - 1 = \sum_{j=1}^m V_{ij}^2 \sigma_j^4 - 1
$$

将权重 $V_{ij}^2/\sum_{k\le m} V_{ik}^2 = V_{ij}^2/h_i$ 视为关于奇异值平方 $\sigma_j^2$ 的概率分布，立刻得如下**精确恒等式**（Eqs. 114–116）：

$$
\sum_{j\neq i} c_{ij}^2 = h_i \left[\left(\mathrm{Mean}_{V_i}\,\sigma_j^2\right)^2 + \mathrm{Var}_{V_i}\,\sigma_j^2\right] - 1
$$

而均值恰好等于单位范数归一化常数除以 $h_i$（Eq. 115）：

$$
\mathrm{Mean}_{V_i}\,\sigma_j^2 = \frac{\sum_{j=1}^m V_{ij}^2 \sigma_j^2}{\sum_{j=1}^m V_{ij}^2} = \frac{G_{ii}}{h_i} = \frac{1}{h_i}
$$

**核心近似**：假设弱非均匀下最优框架仍**近似紧（nearly tight）**，即谱方差 $\mathrm{Var}_{V_i}\,\sigma_j^2 \ll 1/h_i^2 \sim (n/m)^2$；再结合 $m\ll n$（$1/h_i \gg 1$），即得 leverage score 控制串扰重叠的优雅关系（Eq. 18 / Eq. 117，已在 Fig. 24 获高精度实验验证）：

$$
\sum_{j\neq i}\left(\frac{w_i\cdot w_j}{s_i s_j}\right)^2 \approx \frac{1}{h_i} - 1 \approx \frac{1}{h_i}
$$

结合均值场近似（假设特征 $i$ 的重叠均匀分布在其他特征上），第 $i$ 个特征的串扰噪音方差为（Eq. 118）：

$$
\sigma_{s^2\eta, i}^2 \equiv \mathbb{E}_x\left[\left(s_i \sum_{j\in\{a_k\}\setminus i} \frac{w_i\cdot w_j}{s_i s_j} v_j s_j\right)^2\right] \approx \frac{s_i^2 \langle s^2 p \rangle}{h_i}(\bar{v}^2 + \sigma_v^2), \qquad \langle s^2 p \rangle \equiv \frac{1}{n}\sum_{k=1}^n s_k^2 p_k
$$

##### （2）拉格朗日约束二阶微扰与线性响应（App. A.5.2–A.5.3, Eqs. 119–135）

在大宽度极限 $1\ll \bar{E} = p_0 n \ll m \ll n$ 且忽略 $\sigma_E$ 涨落下，总损失写成单特征贡献平均 $L = \frac{1}{n}\sum_{i=1}^n L_f(s_i, b_i, h_i, p_i, \langle s^2 p\rangle)$（Eqs. 119–120）：

$$
L_f = (1-p_i)\,F\!\left(-\frac{b_i}{\sqrt{2\sigma_{s^2\eta,i}^2}}\right)\sigma_{s^2\eta,i}^2 + p_i\left[(s_i^2-1)^2\sigma_v^2 + (s_i^2 - 1 + b_i)^2 + \sigma_{s^2\eta,i}^2\right]
$$

引入拉格朗日乘子 $A$ 施加维度守恒约束 $\sum_{i=1}^n h_i = m$（Eq. 121）：

$$
\tilde{L} \equiv nL + A\left(\sum_{i=1}^n h_i - m\right)
$$

在均匀基线 $h_0 = m/n$、$(s_0, b_0) = \arg\min_{s,b} L_f(s, b, h_0, p_0, s^2 p_0)$ 附近展开 $s_i=s_0+\delta s_i,\ b_i=b_0+\delta b_i,\ h_i=h_0+\delta h_i$。因均匀解满足一阶驻点条件且 $\sum_i \delta p_i = \sum_i \delta h_i = 0$，所有一阶项精确消去；而全局平均项 $\langle s^2 p\rangle$ 的展开产生 $\frac{\partial L_f}{\partial \langle s^2 p\rangle}\big|_0 (p_0\delta s_i^2 + 2s_0\delta s_i \delta p_i)$ 的额外二次耦合项，整理为（Eqs. 128–130）：

$$
\tilde{L} = nL|_0 + \frac{1}{2}\sum_{i=1}^n \left[(\delta s_i,\delta b_i,\delta h_i)\, H'|_0\, (\delta s_i,\delta b_i,\delta h_i)^\top + 2(\delta s_i,\delta b_i,\delta h_i)\, V'|_0\, \delta p_i + H_{pp}|_0\,\delta p_i^2\right]
$$

其中修正 Hessian $H'$ 与耦合向量 $V'$ 为（Eq. 130）：

$$
H' \equiv \begin{pmatrix} H_{ss} + 2p\frac{\partial L_f}{\partial\langle s^2 p\rangle} & H_{sb} & H_{sh} \\ H_{bs} & H_{bb} & H_{bh} \\ H_{hs} & H_{hb} & H_{hh} \end{pmatrix}, \qquad V' \equiv \begin{pmatrix} H_{sp} + 2s\frac{\partial L_f}{\partial\langle s^2 p\rangle} \\ H_{bp} \\ H_{hp} \end{pmatrix}
$$

解二阶最优性条件，直接得出**线性响应公式**与**损失修正公式**（Eqs. 131–133）：

$$
\begin{pmatrix} \delta s_i \\ \delta b_i \\ \delta h_i \end{pmatrix} = -\left(H'|_0\right)^{-1} V'|_0\,\delta p_i, \qquad L(\{p_i\}, m, n) = L|_0 - c\sum_{i=1}^n \delta p_i^2
$$

其中系数 $c$ 为：

$$
c \equiv \frac{1}{2n}\left[(V'|_0)^\top (H'|_0)^{-1} V'|_0 - H_{pp}|_0\right]
$$

**严格符号定理（App. A.5.3）**：

1. 固定 $\langle s^2 p\rangle$ 时，$L_f$（Eq. 120）关于 $p_i$ 是**精确仿射（线性）函数**，故二阶导 $H_{pp}|_0 \equiv 0$。
2. 均匀解在 $\delta p_i=0$ 处为局域极小（实验中均匀特征范数/偏置收敛到单点簇，Fig. 2a–b），保证修正 Hessian $H'|_0$ **严格正定**。
3. 因此只要 $V'|_0 \neq 0$，必有 $c = \frac{1}{2n}(V'|_0)^\top (H'|_0)^{-1} V'|_0 > 0$（Eq. 134）——**任意弱非均匀性都严格降低总损失**！
4. 对所有测试参数数值求解 Eq. (131)，一致得出响应符号（Eq. 135）：
$$
\frac{\delta h_i}{\delta p_i} > 0, \qquad \frac{\delta b_i}{\delta p_i} > 0, \qquad \frac{\delta s_i}{\delta p_i} < 0
$$

其物理含义极具洞察力：高频特征（$\delta p_i > 0$）被分配更多隐维度（$h_i\uparrow$）$\to$ 承受更少串扰噪音（$\sigma_{s^2\eta,i}^2 \propto 1/h_i\downarrow$）$\to$ 不需要那么负的偏置去过滤噪音（$b_i$ 趋近 $0$，即 $\delta b_i > 0$）$\to$ 也不需要靠拉长范数 $s_i$ 去补偿负偏置造成的幅值削减（$s_i$ 趋近 $1$，即 $\delta s_i < 0$）。

### 7. 每个变量的物理意义或统计意义

| 符号 | 含义 | 物理/统计意义 |
|---|---|---|
| $n$ | 总特征数 / 输入维度 | 待编码的预定义稀疏特征字典规模；大系统极限要求 $n\gg m \gg \bar{E}\gg 1$ |
| $m$ | 隐藏层维度 / 模型宽度 | 信息瓶颈容量；决定总可用隐空间维度预算（$\sum_i h_i = m$） |
| $m^*$ | 临界宽度（critical width） | 从部分表征相进入完整表征相的相变阈值；渐近标度为 $m^*\sim \bar{E}\log(n/\bar{E})$ |
| $W = (w_1,\dots,w_n)$ | 嵌入与绑定解嵌入矩阵（$m\times n$） | 列向量 $w_i\in\mathbb{R}^m$ 为第 $i$ 个特征的表征方向与幅值；$\tilde{W}$ 为其列归一化版本 |
| $s_i = \|w_i\|$, $b_i$ | 第 $i$ 个特征的范数与偏置 | $s_i\approx 0$ 标志特征被丢弃；$b_i<0$ 起 ReLU 噪声门控阈值作用，$s_i>1$ 用于补偿负偏置截断 |
| $x_i = u_i v_i$ | 第 $i$ 个特征的输入激活 | $u_i\sim\mathrm{Bernoulli}(p_i)$ 控制激活稀疏性，$v_i\sim\mathcal{D}(\bar{v},\sigma_v^2)$ 控制激活强度 |
| $E$, $\bar{E}$, $\sigma_E^2$ | 单样本活跃特征数及其均值、方差 | $\bar{E}\ll n$ 量化输入稀疏度；$\sigma_E^2$ 反映特征间协同/排斥涨落（Pólya–Eggenberger 瓮控制） |
| $r$, $r/n$ | 范数参与比与表征完备度序参量 | $r=(\sum_i s_i^2)^2/\sum_i s_i^4\in[1,n]$ 计数有效表征特征数；$r/n$ 为连续相变序参量 |
| $c_{ij}$ | 归一化特征向量余弦相似度 | $c_{ij} = (w_i\cdot w_j)/(s_i s_j)$；紧框架下其方差达到 Welch 下界 $\frac{r-m}{m(r-1)}$ |
| $\eta_i$, $\sigma_\eta^2$ | 叠加串扰噪音及其方差 | $\eta_i = \sum_{j\in\{a_k\}\setminus i} c_{ij}v_j$；完整相核心误差源，标度 $\sigma_\eta^2 \propto \bar{E}/m$ |
| $F(\beta)$ | 高斯截断二次泄露辅助函数 | $F(\beta)=\frac{2\beta^2+1}{2}(1-\mathrm{erf}\,\beta)-\frac{\beta}{\sqrt{\pi}}e^{-\beta^2}$，度量非活跃特征经 ReLU 泄露的归一化噪音能量 |
| $\beta$, $\Delta s$ | 无量纲偏置门控比与范数修正系数 | 拟设 $b=-\beta\sigma_\eta$、$s=1+\Delta s\sigma_\eta$；大宽度鞍点解 $\beta\approx\sqrt{2\log(n/\bar{E})}$ |
| $\epsilon_p$ | 激活概率幂律指数 | $p_i\propto i^{-\epsilon_p}$；控制特征频率非均匀度（中等范围 $\epsilon_p\lesssim 1$ 保持清晰相变） |
| $h_i$ | 第 $i$ 个特征的 Leverage Score | $h_i = s_i^{-2} w_i^\top(\tilde{W}\tilde{W}^\top)^+ w_i \in [0,1]$，度量特征独占的有效隐维度，$\sum_i h_i = m$ 且 $\sum_{j\neq i} c_{ij}^2 \approx 1/h_i$ |
| $G$, $S$ | 归一化 Gram 矩阵与框架算子 | $G=\tilde{W}^\top\tilde{W}\in\mathbb{R}^{n\times n}$ 编码特征间重叠，$S=\tilde{W}\tilde{W}^\top\in\mathbb{R}^{m\times m}$ 的奇异值谱刻画紧框架偏离度 |

### 8. 关键实验、图表及其解释

所有实验均基于 PyTorch（FP32，Nvidia L40S），采用在线重采样批次（批大小 $=n$，每步独立采样输入分布）、Adam 优化器（$\beta_1=0.9,\ \beta_2=0.999$，无 weight decay）、余弦学习率衰减（$t_1=2000,\ t_2=20000,\ l_{\mathrm{fnl}}=0.0002,\ l_{\max}=0.004$，总步数 $3\times 10^4$，已验证至 $5\times 10^4$ 步收敛且 10 种子方差极小，见 App. B & C.1.1，Figs. 9–10，pp. 24–26）。以下按逻辑梳理全部关键图表：

1. **Fig. 2（p. 4）｜宽度驱动的部分到完整表征连续相变**（$n=10000,\ \bar{E}=50$）：
  - **Fig. 2a–b**：小宽度 $m$ 下，范数 $s_i$ 呈清晰双峰分布（一组逼近 $0$，一组 $\sim O(1)$），$(s_i, b_i)$ 散点形成两个紧致点簇；大宽度 $m$ 下合并为单一单峰/单簇，临界宽度 $m^*$ 定义为 $s_i$ 转为单峰的最小宽度。
  - **Fig. 2c**：序参量 $r/n$ 随 $m$ 连续上升至 $1$ 后锁定为 $1$；同时损失 $L(m)$ 在 $m^*$ 附近发生明显弯折（$m<m^*$ 衰减缓慢，$m>m^*$ 按 $1/m$ 衰减）。
  - **Fig. 2d**：$r/m$ 始终大于 $1$ 并在 $m^*$ 附近达峰，直接反驳“部分表征即无叠加”的误解。
2. **Fig. 3（p. 5）｜Partial RP 近似对相变与损失的定量预测**（$n=10000,\ \bar{E}=50$）：
  - **Fig. 3b**：展示理论损失 $L(r)$ 随 $r$ 的曲线如何随 $m$ 增大将其极小值点 $r_{\mathrm{opt}}$ 从区间内部 $(m, n)$ 连续推至边界 $r=n$。
  - **Fig. 3c–d**：理论 $r_{\mathrm{opt}}(m)$ 与 $L_{\mathrm{pRP}}(m)$ 与训练模型高度吻合；仅在完整表征相中，理论损失略高于实验损失（后由 Figs. 14–18 证实源于有限 $m/n$ 下的非高斯负偏态）。
3. **Fig. 4 & Fig. 5（pp. 6–7）｜稀疏度** $\bar{E}$ **决定相边界与跨相变损失标度**（$n=10000$）：
  - **Fig. 4a–b**：$(\bar{E}, m)$ 平面上的 $r/n$ 相图与红色虚线理论相边界高度贴合；按 $m / [\bar{E}\log(n/\bar{E})]$ 重标度横轴后，不同 $\bar{E}$ 下的相变点完美塌缩（collapse），证实 Eq. (15) 压缩感知标度律。
  - **Fig. 5a–b**：固定 $n=10000$ 分别取相变前后的两个宽度 $m$，绘制 $L(\bar{E})$ 双对数曲线，清晰展现部分表征相斜率为 $1$（$L\propto \bar{E}$）与完整表征相近似斜率为 $2$（$L\propto \bar{E}^2\log(n/\bar{E})$）的标度律切换。
4. **Fig. 6 & Fig. 7（pp. 8–9）与 Figs. 22–25（pp. 33–35）｜非均匀激活概率** $\epsilon_p$ **的效应与微扰验证**（$n=10000,\ \bar{E}=10$ 或 $1$）：
  - **Fig. 6a–b**：$\epsilon_p=0.2$ 时仍存在双峰到单峰的相变，高频特征先被表征且范数呈带状展宽；$(\epsilon_p, m)$ 相图证实 $m^*$ 随 $\epsilon_p$ 增大而右移，且改进的 Partial RP 准确追踪相边界。
  - **Fig. 7a–b**：随 $\epsilon_p$ 增大，$L(m)$ 整体下移；在 $\epsilon_p=0.2,\ m=1000$ 下，已表征特征的范数 $s_i$ 随 $p_i$ 递增而**单调递减**，围绕均匀解红叉按微扰预言方向偏转。
  - **Fig. 22 & Fig. 23（pp. 33–34）**：在 $\bar{E}=1$ 下扫描 $\epsilon_p \in \{0.2, 0.5, 1.0, 2.0\}$，发现 $\epsilon_p\lesssim 1$ 时双峰分明，而 $\epsilon_p=2.0$ 时即便在极小 $m$ 下两带也完全融合，相变消失；$(s_i, b_i)$ 簇沿负斜率方向拉长（与 $\delta s_i/\delta p_i < 0,\ \delta b_i/\delta p_i > 0$ 一致）。
  - **Fig. 24 & Fig. 25（pp. 34–35）**：在 $\bar{E}=10,\ n=10000,\ \sigma_v=1/3,\ \epsilon_p=0.2,\ m=1000$ 下，逐特征实测重叠方差 $\mathrm{Var}_{j\neq i}(c_{ij})$ 与理论式 $(1/h_i - 1)/(n-1)$ 几乎完美落在 $y=x$ 对角线上（Fig. 24），验证了 Eq. (117)！Fig. 25 展示不同 $m$ 下 $s_i, b_i, h_i$ 对 $p_i$ 的响应：符号 100% 吻合 Eq. (135)，但由于 $\epsilon_p\log n \approx 1.8$（$p_1 \approx 5 p_0$）超出了线性微扰区，线性斜率高估了响应幅度。
5. **Fig. 11（p. 26）｜激活幅值方差** $\sigma_v$ **的非平凡效应**（$\bar{E}=16,\ n=10000$）：
  - 增大 $\sigma_v\in[0, 1/\sqrt{3}]$ 使损失 $L$ 增大（Fig. 11b），但使临界宽度 $m^*$ **减小**（Fig. 11a）——精确数值 Partial RP（红虚线）捕捉到了这一趋势，而大宽度渐近式 Eq. (84) 未能捕捉。
6. **Figs. 12–18（pp. 27–31）｜EN/RP 对照、负偏态噪音机制与大系统双重极限收敛**：
  - **Fig. 12**（$\bar{E}=50,\ n=10000$）：在完整相（$m\gtrsim 350$）内，EN 模型与原始玩具模型的 $L$、均值 $s$、均值 $b$ 几乎重合。
  - **Fig. 13**（$\bar{E}=10,\ n=10000$）：EN 模型中 $\langle c_{ij}|_{i\neq j}\rangle$ 精确贴合 $-\frac{1}{n-1}$，$\mathrm{Var}(c_{ij}|_{i\neq j})$ 精确贴合 Welch 紧框架下界 $\frac{n-m}{m(n-1)}$。
  - **Fig. 14–16**（$\bar{E}=10,\ n=10000$）：RP 模型的 $\eta$ 精确服从方差 $\frac{\bar{E}}{m}(\bar{v}^2+\sigma_v^2)$ 的高斯分布（Fig. 16）；但 EN 模型在大 $m$ 下呈现出**负偏态（negative skewness）**（Fig. 14），以轻正尾抑制 ReLU 泄露！将实测 $\eta$ 分布代入均值场 Eq. (41) 算出的损失与 EN 训练损失完全重合（Fig. 15b），一锤定音地证明 Partial RP 与实验的微小偏差源自**高斯近似而非均值场近似**。且偏度仅依赖 $m/n$ 并在 $m/n\to 0$ 时趋零（Fig. 15a）。
  - **Fig. 17–18**：通过固定 $\bar{E}/n=1/2048$ 对 $L_{\mathrm{EN}}(n)=A+Bn^\alpha$ 外推 $n\to\infty$（Fig. 17），再令 $\bar{E}/n\to 0$（Fig. 18），证实实验渐近损失收敛至 Partial RP 的极限曲线。
7. **Figs. 19–21（pp. 32–33）｜可交换相关特征与** $\sigma_E^2$ **涨落验证**（$\bar{E}=20,\ n=10000,\ \sigma_E^2\le 200$）：
  - 证实相变在相关激活下依然稳健（Fig. 19），$m^*$ 随 $\sigma_E^2$ 单调上升（Fig. 20），且完整相（$m=500$）损失随 $\sigma_E^2$ 近似线性增长（Fig. 21b），精准印证 App. A.4.3 理论预言。
### 9. 最重要的发现

1. **发现并证明叠加表征的连续相变**：即使在所有特征完全同分布、等重要性的极简系统中，宽度 $m$ 增加也会在 $m^*\sim \bar{E}\log(n/\bar{E})$ 处驱动表征从部分表征相（$m<r<n$，自发对称性破缺）连续相变到完整表征相（$r=n$）。
2. **确立跨相变的双标度律转换**：界定了反比宽度标度律（D18）的适用区间——仅在 $m>m^*$ 的完整表征相成立（$L\approx \frac{2\sigma_v^2 \bar{E}^2}{nm}\log\frac{n}{\bar{E}}$）；低于 $m^*$ 时进入特征丢弃主导的部分表征相（$L\approx \frac{\bar{E}}{n}(\bar{v}^2+\sigma_v^2)$），损失对宽度 $m$ 迟钝且线性于活跃特征数 $\bar{E}$。
3. **揭示有限尺寸叠加几何的“负偏态塑形”机制**：在重叠方差被 Welch 界锁死的前提下，梯度下降会利用高阶矩（负偏态）主动削薄串扰分布的正尾部，从而配合 ReLU + 负偏置进一步压低非活跃特征泄露；且该效应随 $m/n\to 0$ 消失。
4. **建立非均匀特征分配的 Leverage Score 微扰理论**：首次把 $h_i = s_i^{-2}w_i^\top(\tilde{W}\tilde{W}^\top)^+ w_i$ 严格联结到单特征串扰方差 $\propto 1/h_i$，从解析上证明任意弱非均匀性必严格降低总损失（$c>0$），并同时解释了高频特征为何占据更多维度（$\delta h_i>0$）、更弱负偏置（$\delta b_i>0$）与更短范数（$\delta s_i<0$），而尾部罕见特征为何推迟完整表征相变。
### 10. 理论成立的条件

严格核查正文与附录 A.1–A.5，D19 的解析结论依赖以下分层条件：

1. **热力学双重极限（相变尖锐化与 Partial RP 渐近精确）**：要求 $1 \ll \bar{E} \ll m \ll n$（先取 $n\to\infty$ 固定 $\bar{E}/n$，再取 $\bar{E}/n\to 0$）。唯有在 $m/n\to 0$ 时串扰负偏态消失、高斯近似精确，且连续变量 $m$ 下的相变才严格尖锐。
2. **弱涨落条件（大宽度闭式标度律 Eqs. 14, 79, 84）**：额外要求 $\sigma_E \ll \bar{E}$（独立特征自动满足 $\sigma_E/\bar{E}\approx 1/\sqrt{\bar{E}}$）且 $\sigma_\eta \ll 1$（活跃特征不被 ReLU 截断）。当接近 $m^*$ 且 $\sigma_\eta\sim O(1)$ 时，Eq. (84) 的解析渐近式失效（如 $\sigma_v$ 单调性反号），需回到完整数值 Partial RP Eq. (61)。
3. **中等非均匀度（相变存在性）与极弱非均匀度（线性微扰定量性）**：实验表明双峰相变仅在 $\epsilon_p \lesssim 1$ 且 $H_n(\epsilon_p)>\bar{E}$ 时清晰存在；而 App. A.5 的线性响应公式定量成立需满足极其严苛的条件 $|\delta p_i|\ll p_0 \iff \epsilon_p \log n \ll 1$，且假设框架近紧（$\mathrm{Var}_{V_i}\sigma_j^2 \ll 1/h_i^2$）与重叠跟频率无关（均值场）。
4. **架构与优化假设**：绑定权重 $W^\top W$、非负稀疏输入 $x_i\ge 0$、ReLU 非线性（提供单侧门控滤噪能力）、全局等重要性 MSE 损失以及无限在线数据流（无过拟合与样本复杂度限制）。
### 11. 局限性、反例和可能的替代解释

#### 11.1 理论与模型层面的明确局限

1. **“预定义特征获得表征” vs. “从自然数据中自主发现新特征”的本质鸿沟（核心批判）**：
  - 这是评估 D19 与真实智能涌现关系时**最必须警惕的概念混淆**。在 D19 中，全部 $n$ 个原子特征在输入 $x\in\mathbb{R}^n$ 中已经以**正交单热坐标**的形式被“喂到嘴边”，模型要完成的任务仅仅是恒等压缩与解压（$y\approx x$）。因此，D19 中的“表征涌现”本质上是**已知特征的准入分配问题（allocation / admission of predefined coordinates）**——即一个已经存在于输入基中的坐标何时跨过信噪比阈值、获得非零范数 $s_i>0$。
  - 反观真实神经网络（LLM、视觉世界模型）面对自然数据时，输入是高度纠缠的像素或词元流，并不存在预定义的正交语义特征坐标；模型必须依靠非恒等预测目标（下一词预测、掩码预测等）从有限样本中**自主发现（discover）**原本不存在于输入坐标中的潜在抽象特征、多维概念流形（如 D08 Engels et al. 2025 的环状/多维特征，C10 Bhalla et al. 2026 的概念流形）以及组合计算电路。把 D19 的“特征准入相变”直接外推为“智能能力涌现”，会严重低估特征发现、抽象形成与组合泛化的非线性难度。
2. **仅刻画表征容量，完全忽略统计学习与泛化**：训练每步从总体分布在线采新样本（无限数据），故损失曲线纯粹反映**逼近/表征瓶颈误差**。在真实有限数据集上，随宽度 $m$ 增大还会涉及隐式正则化、双下降、样本复杂度与特征记忆/泛化竞争（即核心问题 3 所区分的 Representational Capacity 与 Statistical Learning Capacity）。
3. **非均匀极端区间与强相关性下的反例**：
  - 当频率极度长尾（$\epsilon_p = 2.0$，Fig. 22）——而自然语言的 Zipf 律往往恰恰落在 $\epsilon_p \gtrsim 1$ 附近！——双峰彻底融合成连续递减的范数谱，**“部分表征相 vs 完整表征相”的锐利相变本身就不再存在**！这构成对“真实 LLM 中是否一定存在单一全局临界宽度 $m^*$”的重要反例/警示。
  - 当激活相关性极强（如 App. C.2.2 提到的 $\sigma_E$ 达上界、所有特征同步共激活且 $\sigma_v=0$），只需 $m=1$ 即可无损重构全部输入，与 Partial RP 的“$\sigma_E$ 越大 $m^*$ 越大”的微扰外推完全相反。
  - 此外，如果允许非均匀特征重要性（Elhage et al. 2022 中的 $I_i$），或允许非负/反相关结构化共现（如互斥特征对可以共享同一维度而无串扰），特征空间分配与临界宽度将高度依赖特征间的相关图拓扑，而非仅由边际稀疏度 $\bar{E}$ 决定。
4. **可能的替代解释与架构差异**：
  - 在真实 LLM 中，窄宽度学生模型出现损失平台（Sarkar & Deka, 2026）除了可能来自叠加特征丢弃外，也可能源于低秩注意力瓶颈（attention head dimension bottleneck）、优化动力学鞍点停滞或词表 softmax 瓶颈，不一定纯粹由 tied-weight ReLU 叠加相变主导。
  - 绑定权重 $W_{\mathrm{dec}} = W_{\mathrm{enc}}^\top$ 强行耦合了编码几何与解码几何；在真实多层 Transformer 中，读入与读出矩阵解耦，且残差流经多层非线性变换与 LayerNorm 归一化，串扰过滤机制远比单层 ReLU + 标量偏置复杂。
### 12. 与已有论文的联系

严格区分原文**【直接引用】**与知识库中的**【概念关联】**（绝不混淆或虚构引用关系）：

#### 【直接引用】（D19 参考文献中明确引用）

- **D18（Liu, Liu & Gore 2025,** ***Superposition Yields Robust Neural Scaling*****, NeurIPS 2025）**：**最直接的理论母本与同组续作**（同属 MIT Jeff Gore 课题组，Yizhou Liu 与 Jeff Gore 为两篇共同作者）。D18 首次建立强叠加与反比宽度神经标度律 $L\propto 1/m$ 之间的联系，并观察到非均匀频率下高频特征趋向 ETF 构型；D19 直接将 D18 推广到全宽度范围，指出 D18 的 $1/m$ 标度仅存在于临界宽度 $m>m^*$ 之上的**完整表征相**，而在 $m<m^*$ 之下会相变进入损失弱依赖 $m$ 的部分表征相，同时用 leverage score 微扰论部分定量化了 D18 的非均匀频率行为（Sec. 1, 2, 3.2, 4, 5, A.5.3）。
- **Elhage et al. (2022), Bricken et al. (2023), Templeton et al. (2024)**：D19 直接沿用 Elhage et al. 的玩具模型与叠加范式，并将 SAE 字典学习视为该模型的逆过程，提议用 SAE 检验本文在真实 LLM 中的相变预言。
- **Cowsik et al. (2025), Scherlis et al. (2025), Ivanov et al. (2026), Ivanitskiy et al. (2026), Klindt et al. (2026), Sarkar & Deka (2026)**：直接引用以对比大系统置换对称解（Cowsik et al.）、特征容量分配与 leverage score（Scherlis et al., Ivanov et al.）、以及压缩感知阈值与知识蒸馏最小宽度定理（Klindt et al., Ivanitskiy et al., Sarkar & Deka）。
- **Donoho (2006), Candes et al. (2006), Donoho & Tanner (2005, 2008, 2009), Amelunxen et al. (2014), Welch (1974), Olshausen & Field (1996)**：直接引用作为压缩感知 $k\log(n/k)$ 相变、Welch 紧框架下界与稀疏编码的数学基石。
- *(注：D19 正文引用的* `Chen et al. 2023` *是 Zhongtian Chen, Edmund Lau, Jake Mendel, Susan Wei & Daniel Murfet 的《Dynamical versus Bayesian Phase Transitions in a Toy Model of Superposition》，并非本知识库中的 C02 Yubei Chen et al. 2023 SMT，切勿混淆。)*
#### 【概念关联】（原文未直接引用，但与本知识库存在深度理论呼应）

- **G06（Barlow 2001, 再论冗余削减）& G18（Gardner-Medwin & Barlow 2001）**：Barlow 在 2001 年提出高维皮层表征的核心功能已从“压缩去冗余”转向 **overlap reduction（降低表征重叠以减少干扰）**。D19 为 Barlow 的直觉提供了精确的现代叠加数学对应：每个特征的串扰噪音方差严格正比于平方重叠之和 $\sum_{j\neq i} c_{ij}^2 \approx 1/h_i$，增大宽度 $m$ 或提高高频特征的 $h_i$ 本质上就是系统性地削减重叠干扰；而有限 $m/n$ 下串扰分布的**负偏态塑形**甚至展示了一种超越二阶方差的精细重叠避让机制。
- **G21（Babadi & Sompolinsky 2014）& G19（Doi & Lewicki 2004）& G20（Takiyama & Okada 2012）**：神经科学中稀疏编码与维度扩展（expansion recoding）降低群体干扰的经典理论；D19 的 $m^* \sim \bar{E}\log(n/\bar{E})$ 恰是“压缩叠加”一侧的对偶边界，共同描绘出稀疏度 $\bar{E}$ 与维度比 $m/n$ 之间的表征相空间。
- **D08（Engels et al. 2025）& C10（Bhalla et al. 2026）**：揭示真实 LLM 与 SAE 中存在不可约的多维特征流形与非线性概念结构，直接指向 D19“一维线性方向假设”的边界。
- **C02 / C07（Chen et al. 2018/2023 SMT）& C04（Hillar & Sommer 2015）& C03（Yun et al. 2021）**：稀疏流形变换与过完备字典学习理论，对应 D19 所缺失的“从自然数据流形中学习字典结构”与流形拉直机制。
- **G05（Wang, Johnston & Fusi 2025）& G08（Johnston & Fusi 2023）& G12（Bernardi et al. 2020）& G11（Lippl & Lindsey 2024）**：对比了多任务/抽象几何涌现与组合特征复用——在这些理论中，涌现的是跨任务的低维共享抽象几何（parallelism / CCGP），而非 D19 中单任务重构下的独立坐标准入。
- **D05（Gurnee et al. 2026）& D06（Dabir et al. 2026）& G10（Xu et al. 2020 V-information）**：分别涉及工作空间中的线性表征可达性（J-space）与计算受限互信息，可作为把 D19 推广至真实深度网络能力涌现的观测工具。
### 13. 与当前研究方向的关系

严格区分作者结论、本文批判解读与面向我们研究框架的延伸假说：

#### **【作者原始结论】**

1. 在等重要性的 Anthropic 叠加玩具模型中，增大模型宽度 $m$ 驱动连续相变：在临界宽度 $m^*\sim \bar{E}\log(n/\bar{E})$ 以下，模型处于部分表征相（$m<r<n$），仅部分特征获得非零表征向量，损失线性于活跃特征数 $\bar{E}$ 且弱依赖 $m$；在 $m^*$ 以上，模型进入完整表征相（$r=n$），损失近似按 $\bar{E}^2/m\cdot \log(n/\bar{E})$ 标度。
2. 活跃特征数涨落 $\sigma_E^2$ 在完整相中线性增大损失并推高 $m^*$；非均匀激活概率 $p_i\propto i^{-\epsilon_p}$（$\epsilon_p\lesssim 1$）推迟相变却因高频特征获得更高 leverage score $h_i$、更小串扰而严格降低总损失。
#### **【本文解读】**

结合我们知识库的 8 个核心研究问题，D19 带来了极为清晰的理论推进，同时也暴露了当前“玩具叠加理论”的根本边界：

- **对核心问题 1 与 2 的精确模型级回答（为什么已经存下全部特征后继续 Scale Up 依然有用？）**：D19 首次在单一模型中将“扩大宽度的收益”一分为二——在 $m < m^*$ 时，加宽模型的首要红利是**扩大表征集合（把原本丢弃的特征纳入表征，**$r\uparrow$**）**；而一旦跨过 $m^*$，即便模型已经拥有足够容量保存全部 $n$ 个特征（$r=n$，无一遗漏），继续加宽 $m$ 依然极具价值，因为它以 $1/m$ 的速率持续压缩叠加态下的特征间串扰噪音 $\sigma_\eta^2 \propto \bar{E}/m$，降低重构与解码误差！这为问题 2 给出了一个干净的几何答案。
- **对核心问题 3（Representational Capacity vs. Statistical Learning Capacity）的边界划定**：D19 的全部相变与标度律（$r, h_i, m^*, 1/m$）100% 属于**表征容量（Representational / Approximation Capacity）**范畴，因为在线无限采样彻底消除了有限样本统计误差。它提醒我们：在真实训练中，表征容量相变与统计泛化相变是两个正交维度，不能混为一谈。
- **对核心问题 4 与 5（Barlow 2001 overlap reduction 与神经标度律）的数学统一**：D19 用 $\sum_{j\neq i} c_{ij}^2 \approx 1/h_i$ 与 Welch 界把 Barlow (2001, G06) 的“削减重叠干扰”精确转化为可计算的损失标度律（$L\propto \frac{\sigma_v^2 \bar{E}^2}{nm}\log\frac{n}{\bar{E}}$），并给出了“稀疏性 + 过完备性何时能、何时不能解释神经标度律”的精确判据（完整相成立，部分相失效）。
- **对核心问题 6 与 8 的批判性反思**：在非均匀频率下，随宽度 $m$ 连续增大，特征按频率从高到低依次从 $s_i=0$ 跃迁为 $s_i\sim O(1)$，确实为问题 8 中“连续缩放如何导致能力阶段性出现”提供了一个极简原型机制（每个特征有各自的准入宽度阈值）。**但是**，这距离问题 6（不预定义字典、不强制稀疏地研究自然数据中表征结构的产生）仍有根本鸿沟：D19 解释的是**预定义特征的开关准入与抗干扰压缩**，而未触及**模型如何从自然数据的统计规律中无中生有地涌现出全新抽象特征、多维流形与组合分化复用**（G05, G08, G11）。更棘手的是，自然语言与自然图像的频率幂律常达 $\epsilon_p \gtrsim 1$，而 Fig. 22 恰好显示此时全局相变本身会退化为平滑连续谱。
#### **【延伸研究假说】**

面向核心问题 6 与 7（不预定义特征字典，用讨论 01 第 13 节的 Jacobian 度规 $G(h)=J(h)^\top J(h)$、期望度规 $\bar{G}=\mathbb{E}[G(h)]$、参与比 $d_{\mathrm{eff}}=\mathrm{tr}(\bar{G})^2/\mathrm{tr}(\bar{G}^2)$ 与 V-information 分析有效维度与能力涌现），我们提出以下可检验的数学桥接与延伸假说：

1. **从玩具框架算子** $S$ **到通用解码器 Jacobian 度规** $\bar{G}$ **的结构同构**：在 D19 的解码映射 $y(h) = [W^\top h + b]_+$ 中，局部 Jacobian 为 $J(h) = D(h) W^\top$，其中 $D(h) = \mathrm{diag}(\mathbb{I}[(W^\top h + b)_i > 0])$ 为激活门控对角阵。于是讨论 01 的局部度规恰好为：
$$
G(h) = J(h)^\top J(h) = W D(h) W^\top = \sum_{i : y_i(h) > 0} w_i w_i^\top
$$

对数据分布取期望，得到期望度量矩阵 $\bar{G} = \mathbb{E}_h[G(h)] = \sum_{i=1}^n \tilde{p}_i w_i w_i^\top$（其中 $\tilde{p}_i = \mathbb{P}(y_i(h)>0)$）。在均匀完整表征相的紧框架下，$\bar{G} \propto s^2 p\, \tilde{W}\tilde{W}^\top = s^2 p\, S$，于是讨论 01 的参与比 $d_{\mathrm{eff}} = \mathrm{tr}(\bar{G})^2/\mathrm{tr}(\bar{G}^2)$ 精确达到上限 $m$；而在非均匀频率下，高频特征凭借更大的 $p_i$ 与 $h_i$ 拉伸 $\bar{G}$ 的主导特征值，使 $d_{\mathrm{eff}} < m$！
2. **双指标解耦假说（区分“新特征涌现”与“串扰削减”）**：在无预定义字典的深度预测模型（如视频世界模型、视觉自监督模型 D12–D15 或语言模型）中，当模型宽度 $m$ 增大时，同时监测两类无字典指标：（a）表征空间谱维度 $d_{\mathrm{eff}}(\bar{G})$ 与特征值尾部增长速率；（b）针对下游潜在物理量/因果态（A18, G01）的 $\mathcal{V}$-information $I_{\mathcal{V}}(H \to Z)$（G10）。我们假说：若某能力对应的 $I_{\mathcal{V}}$ 呈现类似 D19 的**阈值跃迁**（先接近 0 后突然起飞），则对应“部分表征相的准入解锁”（新抽象方向首次跨过信噪比门限进入 $\bar{G}$ 的有效支撑）；若 $I_{\mathcal{V}}$ 已处于高位但误差仍按 $1/m$ 幂律缓降且 $\bar{G}$ 的非零特征值谱趋于平坦化（条件数下降），则对应“完整表征相的干扰削减（overlap reduction）”。
3. **有限样本下的“表征-统计双相边界”假说**：若将 D19 的在线采样改为固定有限样本量 $N$，当 $m$ 跨过表征临界宽度 $m^*\sim \bar{E}\log(n/\bar{E})$ 后，继续增大 $m$ 虽削减叠加串扰，却会放大有限样本估计方差；因此总泛化误差的相图将由 $m^*$（表征瓶颈界）与统计过参数化界共同切分，值得在玩具模型与真实自然数据模型中做联合理论-实验刻画。

### 14. 推荐阅读顺序及重点章节

1. **第一遍（把握物理主线与相图，20 分钟）**：读 Abstract、Sec. 1（pp. 1–2）、Sec. 2（pp. 2–3）与 Sec. 3.1–3.3（pp. 3–9），重点精看 **Fig. 2**（连续相变与 $r/m>1$）、**Fig. 4–5**（$m^*$ 塌缩与损失标度切换）及 **Fig. 6–7**（非均匀频率效应）。
2. **第二遍（吃透核心数学推导，45 分钟）**：按顺序精读 **App. A.1–A.4**（pp. 13–20）：
  - 先看 A.1.1（Eqs. 32–33）理解为何 $r>m$ 恒成立；
  - 精读 A.2–A.3（Eqs. 34–64）掌握 Welch 紧框架与 Partial RP 变分框架；
  - 逐行推导 **A.4.1（Eqs. 65–84）**，特别体会 $(\bar{v}^2+\sigma_v^2)$ 精确抵消与临界宽度中因子 2 的外部性来源；
  - 选读 A.4.3（Eqs. 93–98）理解 $\sigma_E^2$ 如何通过 $F'<0, F''>0$ 必然抬高损失。
3. **第三遍（深挖非均匀几何与有限尺寸诊断，30 分钟）**：精读 **App. A.5（pp. 20–24）** 的 leverage score SVD–Gram 恒等式（Eqs. 108–117）与拉格朗日微扰论（Eqs. 121–135），随后对照 **App. C.1.3–C.1.4（Figs. 13–18）** 欣赏“负偏态串扰塑形”的精妙实验诊断，以及 **App. C.3（Figs. 22–25）** 了解强幂律 $\epsilon_p\gtrsim 1$ 时相变瓦解的诚实边界。
### 15. 中英文术语表

| English | 中文 | 说明 |
|---|---|---|
| Superposition | 表征叠加 | 神经网络利用非线性门控在 $m$ 维隐空间中以非正交重叠方式编码 $n>m$ 个稀疏特征的机制 |
| Partial Representation Phase | 部分表征相 | $m < m^*$ 时的相态：$m<r<n$，即使特征同分布也自发分裂为表征组与零范数丢弃组 |
| Full Representation Phase | 完整表征相 | $m \ge m^*$ 时的相态：$r=n$，全部特征获得非零表征向量，损失按 $1/m$ 衰减 |
| Continuous Phase Transition | 连续相变 | 序参量 $r/n$ 随控制参量 $m$ 连续抵达 $1$ 而无跳变，但损失标度律在 $m^*$ 处发生转折的相变 |
| Critical Width ($m^*$) | 临界宽度 | 从部分表征相进入完整表征相的最小模型宽度，渐近标度为 $m^*\sim \bar{E}\log(n/\bar{E})$ |
| Participation Ratio ($r$) | 范数参与比 | $r=(\sum_i s_i^2)^2/\sum_i s_i^4$，用于量化有效已表征特征数的连续度量 |
| Partial Random Projection (Partial RP) Approximation | 部分随机投影近似 | 本文提出的核心解析近似：已表征子集取等范数紧框架+高斯均值场串扰，未表征子集范数为零，再对 $r$ 优化 |
| Equal-Norm Tight Frame | 等范数紧框架 | 所有特征向量范数相等且奇异值完全相等的过完备框架，精确达到重叠方差的 Welch 下界 |
| Welch Bound | 韦尔奇下界 | $m$ 维空间中 $r$ 个单位向量平均平方内积的理论下界 $\frac{r-m}{m(r-1)}$ |
| Crosstalk Noise ($\eta_i$) | 串扰噪音 | 活跃特征的非正交重叠在特征 $i$ 方向上投影叠加产生的线性干扰噪音 |
| Negative Skewness | 负偏态 | 训练后的 EN 框架在有限 $m/n$ 下主动演化出的串扰非对称形态，用以压制正尾部通过 ReLU 泄露 |
| Leverage Score ($h_i$) | 杠杆分数 / 有效特征维度 | $h_i = s_i^{-2}w_i^\top(\tilde{W}\tilde{W}^\top)^+ w_i$，满足 $\sum_i h_i = m$ 且在近紧框架下控制重叠之和 $\approx 1/h_i$ |
| Exchangeable Correlated Features | 可交换相关特征 | 联合分布对特征置换不变的激活系综，本文通过 Pólya–Eggenberger 瓮模型独立调节 $\sigma_E^2$ |
| Compressed Sensing Bound | 压缩感知界 | 恢复 $k$-稀疏 $n$ 维信号所需的最小测量维度 $m = O(k\log(n/k))$，与本文临界宽度标度一致 |

---

**双向导航**　专题：[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md)　·　讨论：[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　分组：[D｜涌现的边界](README.md)　·　总目录：[涌现相关论文 113 篇｜解读与中英对照](../README.md)

---

## 全文中英对照 · Full-Text Bilingual Edition

**Emergent Phases of Superposition: From Partial to Full Representation**

Lihao Guo, Yizhou Liu & Jeff Gore
Massachusetts Institute of Technology, Cambridge, MA 02139, USA
`{glh123,liuyz,gore}@mit.edu` · arXiv:2609.36455v1 [cs.LG] 29 Sep 2026

**表征叠加的涌现相：从部分表征到完整表征**

Lihao Guo、Yizhou Liu、Jeff Gore
麻省理工学院（Massachusetts Institute of Technology），美国马萨诸塞州剑桥市 02139
`{glh123,liuyz,gore}@mit.edu` · arXiv:2609.36455v1 [cs.LG] 2026 年 9 月 29 日

### Abstract ｜ 摘要

Large language models are thought to represent features by vectors in a hidden space of dimension given by the model's width. Superposition, in which more features are represented than the width by letting representation vectors overlap, is a leading account of how representation vectors are organized. However, how model width and data statistics determine the configuration of representation vectors and the resulting loss when the number of features and the width are large remains less understood. Here we show, in Anthropic's toy model of superposition, that increasing the width drives a continuous phase transition from a partial-representation phase, where only a subset of features receives appreciable representation vectors while the rest vanish, to a full-representation phase, where every feature is represented. Our theory via a partial random projection approximation predicts, and experiments confirm, that the critical width grows linearly with the number of active features up to a logarithmic factor. The loss scaling changes across the transition: below the critical width, the loss grows linearly with the number of active features and depends weakly on the width in a form set by data statistics; above it, the loss grows approximately quadratically with the number of active features and decays inversely with the width. Non-uniform firing probabilities delay the transition and lower the loss, as more frequent features occupy more space. Our results provide an account of how model width and data statistics jointly shape representations and loss, a step toward understanding representation scaling in large models.

大语言模型通常被认为是通过隐藏空间中的向量来表征特征的，该隐藏空间的维度由模型宽度决定。表征叠加（superposition）——即通过允许表征向量相互重叠，从而表征多于模型宽度的特征——是解释表征向量组织方式的主流理论。然而，当特征数量和模型宽度都很大时，模型宽度与数据统计特性如何共同决定表征向量的构型以及由此产生的损失，目前仍缺乏深入理解。本文在 Anthropic 提出的表征叠加玩具模型中证明：增大模型宽度会驱动一个连续相变，使模型从部分表征相（partial-representation phase，其中仅有一部分特征获得可观的表征向量，其余特征的向量归零）转变为完整表征相（full-representation phase，其中每一个特征都得到表征）。我们基于部分随机投影（Partial RP）近似建立的理论预测（并得到实验证实）：临界宽度随激活特征数量呈线性增长（仅相差一个对数因子）。跨越相变后，损失的标度律发生改变：在临界宽度以下，损失随激活特征数量线性增长，且以一种由数据统计特性决定的形式弱依赖于宽度；在临界宽度以上，损失近似随激活特征数量的平方增长，并随宽度呈反比衰减。非均匀的特征触发概率会推迟相变并降低损失，因为更频繁出现的特征占据了更多空间。我们的结果阐明了模型宽度与数据统计特性如何共同塑造表征与损失，为理解大模型中的表征标度律迈出了重要一步。

### 1 Introduction ｜ 1 引言

Large language models (LLMs) have achieved remarkable empirical success across a wide range of tasks, yet the internal mechanism behind this success remains unclear. A leading view is that LLMs compute with features. Features are interpretable properties of the input, and serve as the fundamental units of concept representation and computation (Elhage et al., 2022; Bricken et al., 2023). Under the linear representation hypothesis, each feature corresponds to a direction in hidden space (its representation vector), and the hidden state of an input is approximately a linear combination of the representation vectors of its active features (Mikolov et al., 2013; Park et al., 2023). Consistent with this picture, dictionary-learning methods have extracted millions of such feature directions from LLM hidden layers (Bricken et al., 2023; Templeton et al., 2024). How these representation vectors are organized in hidden space is thus a central question for understanding LLMs.

大语言模型（LLM）在广泛任务中取得了显著的实证成功，但支撑这一成功的内在机制至今仍不明确。一种主流观点认为，LLM 是基于特征（features）进行计算的。特征是输入的可解释属性，充当概念表征与计算的基本单元（Elhage et al., 2022; Bricken et al., 2023）。在线性表征假说（linear representation hypothesis）下，每个特征对应隐藏空间中的一个方向（即其表征向量），而给定输入的隐藏状态近似为其激活特征表征向量的线性组合（Mikolov et al., 2013; Park et al., 2023）。与这一图景相一致，字典学习方法已经从 LLM 的隐藏层中提取出了数百万个此类特征方向（Bricken et al., 2023; Templeton et al., 2024）。因此，这些表征向量如何在隐藏空间中组织，是理解 LLM 的核心问题。

How representation vectors are organized, and how that organization sets performance, has been widely studied. A linear network with hidden dimension $m$ (the model width) can represent at most $m$ features orthogonally, and its optimum is a principal-component projection onto the most important ones; the rest are discarded (Baldi & Hornik, 1989; Elhage et al., 2022). Nonlinearity lifts this ceiling: the network can pack more features than dimensions by letting representation vectors overlap and using the nonlinear layer to filter the resulting interference, a mechanism called superposition (Elhage et al., 2022). Superposition has since been characterized in two regimes. When the numbers of active features and hidden dimensions are both of order one, the representation configuration is determined by the geometry of a few vectors, which settle into specific configurations such as antipodal pairs and polytopes (Elhage et al., 2022; Chen et al., 2023). In the opposite, thermodynamic limit, existing analyses take the picture to be statistical: every feature is assigned a representation vector, the vectors are treated as nearly orthogonal, and their overlaps set a loss that decays inversely with the width (Cowsik et al., 2025; Liu et al., 2025). What has not been established is whether this picture holds across model widths and data statistics: whether a model in this limit can instead leave some features unrepresented, when it does so, and how the loss changes across that boundary. This leads to the question we address: **How do model width and data statistics determine the representation behaviors (which features are represented, with what representation vector) and the resulting loss?**

表征向量如何组织以及这种组织方式如何决定模型性能，已得到了广泛研究。隐藏维度为 $m$（即模型宽度）的线性网络最多只能正交地表示 $m$ 个特征，其最优解是向最重要特征的主成分投影，其余特征则被丢弃（Baldi & Hornik, 1989; Elhage et al., 2022）。非线性打破了这一上限：网络可以通过允许表征向量相互重叠，并利用非线性层滤除由此产生的干扰，从而容纳多于维度的特征——这一机制被称为表征叠加（superposition）（Elhage et al., 2022）。此后，学界在两个机制区（regimes）中刻画了表征叠加。当激活特征数和隐藏维度均为 $O(1)$ 量级时，表征构型由少数几个向量的几何结构决定，它们会稳定在诸如对径对（antipodal pairs）和多胞体（polytopes）等特定构型上（Elhage et al., 2022; Chen et al., 2023）。在相反的热力学极限下，现有分析采取的是统计图景：每个特征都被赋予一个表征向量，这些向量被视为近正交的，它们的重叠决定了随宽度反比衰减的损失（Cowsik et al., 2025; Liu et al., 2025）。但尚未明确的是，这一图景是否在不同模型宽度与数据统计特性下普遍成立：模型在该极限下是否反而可能让部分特征处于未被表征的状态、何时会发生这种情况，以及跨越这一边界时损失将如何变化。由此引出本文所要回答的核心问题：**模型宽度和数据统计特性如何决定表征行为（哪些特征被表征、以何种表征向量表示）以及由此产生的损失？**

**Figure 1:** The toy model composed of embedding and unembedding layers exhibits different types of representation configurations. (a) and (b) are schematic illustrations of the toy model. Colored boxes are used to represent the element values of the input, hidden, and output vectors. (a) No superposition. Only $m$ features are represented by vectors without overlap, and the remaining features are discarded. (b) Full representation. All features are represented by vectors with appreciable norms.

**图 1：** 由嵌入层和解嵌入层组成的玩具模型展现出不同类型的表征构型。(a) 和 (b) 是该玩具模型的示意图，彩色方框用于表示输入向量、隐藏向量和输出向量的元素取值。(a) 无叠加（No superposition）：仅有 $m$ 个特征由互不重叠的向量表示，其余特征被丢弃。(b) 完整表征（Full representation）：所有特征均由具有可观范数的向量表示。

We address this question in the toy model of superposition introduced by Anthropic (Elhage et al., 2022), varying model width and data statistics. In trained models, we identify two types of configurations of the representation vectors: a partial representation at small model width $m$, where features split into a group with appreciable norms and a group with vanishing norms (even though all features are uniform), and a full representation at large width, where every feature carries an appreciable vector. As $m$ grows, the number of represented features increases continuously until full representation is reached, and the model undergoes a phase transition from partial representation to full representation. We develop an approximation of the representation behavior and the loss, which reproduces the trends of trained models and captures their asymptotic behavior in the thermodynamic limit. The loss follows the representation, showing different behaviors on two sides of the transition. Finally, we characterize how sparsity and non-uniformity shift the transition and the loss.

我们在 Anthropic 提出的表征叠加玩具模型（Elhage et al., 2022）中，通过改变模型宽度和数据统计特性来研究这一问题。在训练好的模型中，我们识别出两种表征向量构型：当模型宽度 $m$ 较小时呈现部分表征（partial representation），特征分裂为一组具有可观范数的特征和一组范数归零的特征（尽管所有特征完全对称均匀）；当宽度较大时则呈现完整表征（full representation），此时每个特征都携带一个可观的表征向量。随着 $m$ 增大，被表征的特征数量连续增加，直至达到完整表征，模型由此经历从部分表征相到完整表征相的相变。我们提出了一种刻画表征行为和损失的近似理论，它不仅复现了训练模型的趋势，还准确捕捉了热力学极限下的渐近行为。损失随表征构型而变，在相变两侧呈现出截然不同的行为。最后，我们刻画了稀疏性和非均匀性如何移动相变边界并改变损失。

### 2 Toy Model ｜ 2 玩具模型

We adopt the toy model of superposition (Elhage et al., 2022), see Fig. 1. In this model, an input $\boldsymbol{x} \in \mathbb{R}^n$ is mapped to a lower-dimensional vector $\boldsymbol{h}$ in the hidden space $\mathbb{R}^m$ through matrix $\boldsymbol{W} \in \mathbb{R}^{m \times n}$, and then unembedded:

我们采用表征叠加的玩具模型（Elhage et al., 2022），如图 1 所示。在该模型中，输入 $\boldsymbol{x} \in \mathbb{R}^n$ 通过矩阵 $\boldsymbol{W} \in \mathbb{R}^{m \times n}$ 映射到隐藏空间 $\mathbb{R}^m$ 中的低维向量 $\boldsymbol{h}$，随后进行解嵌入（unembedded）：

$$
\boldsymbol{h} \equiv \boldsymbol{W}\boldsymbol{x}, \qquad \boldsymbol{y} \equiv \left[\boldsymbol{W}^T \boldsymbol{h} + \boldsymbol{b}\right]_+, \tag{1}
$$

where $[z]_+ \equiv \max(z, 0)$ is the ReLU operator, and $\boldsymbol{b} \in \mathbb{R}^n$ is the bias vector. The hidden space has lower dimensionality than the input space, acting as the bottleneck, hence $m$ is also called the model width. The loss is defined as the mean square error between the output $\boldsymbol{y}$ and the input $\boldsymbol{x}$:

其中 $[z]_+ \equiv \max(z, 0)$ 为 ReLU 算子，$\boldsymbol{b} \in \mathbb{R}^n$ 为偏置向量。隐藏空间的维度低于输入空间，起到了信息瓶颈的作用，因此 $m$ 也称为模型宽度。损失函数定义为输出 $\boldsymbol{y}$ 与输入 $\boldsymbol{x}$ 之间的均方误差：

$$
\mathcal{L} \equiv \frac{1}{n} \mathbb{E}_{\boldsymbol{x}} \|\boldsymbol{y} - \boldsymbol{x}\|^2. \tag{2}
$$

Unlike Elhage et al. (2022), we assign equal importance to all features. During training, the model aims to minimize $\mathcal{L}$ by optimizing $\boldsymbol{W}$ and $\boldsymbol{b}$. See appendix B for training details.

与 Elhage et al. (2022) 不同，我们为所有特征赋予相同的重要性。在训练过程中，模型通过优化 $\boldsymbol{W}$ 和 $\boldsymbol{b}$ 来最小化 $\mathcal{L}$。训练细节见附录 B。

The input $\boldsymbol{x}$ is interpreted as a list of activations, whose $i$th element $x_i$ is the activation of feature $i$. Under this interpretation, $n$ is the total number of features. The activations follow

输入 $\boldsymbol{x}$ 被解释为一组特征激活值列表，其中第 $i$ 个元素 $x_i$ 表示特征 $i$ 的激活值。在此解释下，$n$ 是特征总数。激活值满足

$$
x_i = u_i v_i, \tag{3}
$$

where $u_i$ and $v_i$ are all independent. The random variable $u_i$ follows Bernoulli distribution $\mathcal{B}(p_i)$, where $p_i$ is the firing probability of feature $i$. It controls whether a feature is active (non-zero) or not. Random variables $v_i$ control activation strengths of active features. They are i.i.d. random variables following a distribution $\mathcal{D}$ with mean $\bar{v}$ and variance $\sigma_v^2$. In this paper, for simplicity, we let $\mathcal{D}$ be the uniform distribution $\mathcal{U}[\bar{v} - \sqrt{3}\sigma_v, \bar{v} + \sqrt{3}\sigma_v]$ and let $\bar{v} = 1, \sigma_v = \frac{1}{\sqrt{3}}$ (i.e., $v \sim \mathcal{U}[0, 2]$ as in Liu et al. (2025)). The effects of $\bar{v}$ and $\sigma_v$ are discussed in appendix C.1.2. The input is sparse in the sense that most elements are zero. Denoting the number of active features by $E \equiv \sum_i u_i$, we use its mean $\bar{E}$ to quantify the sparsity of the input ensemble; it satisfies $\bar{E} \ll n$.

其中所有 $u_i$ 与 $v_i$ 相互独立。随机变量 $u_i$ 服从伯努利分布 $\mathcal{B}(p_i)$，其中 $p_i$ 是特征 $i$ 的触发概率（firing probability），用于控制特征是否处于激活（非零）状态。随机变量 $v_i$ 控制激活特征的激活强度，它们是独立同分布（i.i.d.）的随机变量，服从均值为 $\bar{v}$、方差为 $\sigma_v^2$ 的分布 $\mathcal{D}$。为简化分析，本文令 $\mathcal{D}$ 为均匀分布 $\mathcal{U}[\bar{v} - \sqrt{3}\sigma_v, \bar{v} + \sqrt{3}\sigma_v]$，并取 $\bar{v} = 1, \sigma_v = \frac{1}{\sqrt{3}}$（即如 Liu et al. (2025) 中那样，$v \sim \mathcal{U}[0, 2]$）。$\bar{v}$ 和 $\sigma_v$ 的影响在附录 C.1.2 中讨论。输入具有稀疏性，即大多数元素为零。将激活特征的数量记为 $E \equiv \sum_i u_i$，我们用其均值 $\bar{E}$ 来量化输入系综的稀疏度，且满足 $\bar{E} \ll n$。

Under the feature interpretation, the embedding matrix $\boldsymbol{W}$ can be considered as $n$ vectors:

在特征解释下，嵌入矩阵 $\boldsymbol{W}$ 可以视为 $n$ 个向量：

$$
\boldsymbol{W} = (\boldsymbol{w}_1\ \boldsymbol{w}_2\ \ldots\ \boldsymbol{w}_n), \tag{4}
$$

where $\boldsymbol{w}_i$ is the representation vector of feature $i$ in the hidden space $\mathbb{R}^m$. Their norms are denoted by $s_i \equiv \|\boldsymbol{w}_i\|$. Depending on the data properties and the model width $m$, some features may not be represented at the loss minimum, i.e., the norms of their representation vectors are close to or exactly $0$. We define the effective number of represented features as the participation ratio of norms:

其中 $\boldsymbol{w}_i$ 是特征 $i$ 在隐藏空间 $\mathbb{R}^m$ 中的表征向量，其范数记为 $s_i \equiv \|\boldsymbol{w}_i\|$。取决于数据性质和模型宽度 $m$，在损失最小值处，某些特征可能未被表征，即其表征向量的范数接近或严格等于 $0$。我们将有效被表征特征数定义为范数的参与率（participation ratio）：

$$
r \equiv \frac{\left(\sum_i s_i^2\right)^2}{\sum_i s_i^4}. \tag{5}
$$

The participation ratio $r$ ranges from $1$ to $n$, counting vectors with appreciable norm while ignoring near-zero ones; if $k$ vectors share the same norm and the remaining vectors vanish, $r = k$. When $r \le m$, vectors of represented features can be orthogonal and be free of superposition. The corresponding loss is given in appendix A.1. When $m < r < n$, vectors have to overlap and superposition emerges, but some features are sacrificed and the representation is partial. When $r = n$, all features are represented (full representation).

参与率 $r$ 的取值范围为 $1$ 到 $n$，它对具有可观范数的向量进行计数，同时忽略近零向量；如果 $k$ 个向量共享相同的范数而其余向量归零，则 $r = k$。当 $r \le m$ 时，被表征特征的向量可以彼此正交而不发生叠加，相应的损失见附录 A.1。当 $m < r < n$ 时，向量不得不相互重叠，表征叠加随之涌现，但部分特征遭到牺牲，形成部分表征。当 $r = n$ 时，所有特征均得到表征（即完整表征）。

### 3 Results ｜ 3 结果

In Sec. 3.1, we discuss the effect of model width $m$ on the representation behavior and the loss, and show the phase transition from partial to full representation as $m$ increases. Based on the phenomena, we develop the partial random projection (RP) approximation to estimate the representation behavior and the loss. In Sec. 3.2, we apply the approximation to study the effects of sparsity. In Sec. 3.3, we further introduce non-uniformity to firing probabilities, and study its effects.

在第 3.1 节中，我们讨论模型宽度 $m$ 对表征行为和损失的影响，并展示随着 $m$ 增大，模型从部分表征到完整表征的相变。基于这些现象，我们提出了部分随机投影（Partial RP）近似，用于估计表征行为和损失。在第 3.2 节中，我们将该近似应用于研究稀疏性的影响。在第 3.3 节中，我们进一步在触发概率中引入非均匀性，并研究其效应。

#### 3.1 Width Drives a Transition from Partial to Full Representation ｜ 3.1 宽度驱动从部分表征到完整表征的相变

In this section, we focus on how model width $m$ influences the representation behavior and the loss $\mathcal{L}$. For this, we simply let all features have the same firing probability $p \equiv \frac{\bar{E}}{n}$.

在本节中，我们聚焦于模型宽度 $m$ 如何影响表征行为与损失 $\mathcal{L}$。为此，我们简化设定所有特征具有相同的触发概率 $p \equiv \frac{\bar{E}}{n}$。

Given $n$ and $\bar{E}$, the converged representation of the trained model (for $3 \times 10^4$ steps; appendix B) shows different behaviors at different $m$. At small $m$, features are split into two groups. In one group, features have nearly vanishing $s_i$, and are essentially unrepresented. In another group, features have $s_i$ of order $1$ and are well represented. Norms $s_i$ are nearly equal within each group. At large $m$, all features have appreciable representation vectors with nearly equal $s_i$ (Fig. 2a). Biases behave in the same way as norms: At small $m$, biases are nearly equal within each group; at large $m$, all biases are nearly equal (Fig. 2b). As $m$ increases, more features are represented, until full representation is reached and a phase transition happens. We define the critical width $m^*$ as the minimal $m$ at which the distribution of $s_i$ becomes unimodal.

在给定 $n$ 和 $\bar{E}$ 的条件下，经过充分训练收敛的模型（训练 $3 \times 10^4$ 步；见附录 B）在不同的 $m$ 下表现出截然不同的表征行为。当 $m$ 较小时，特征分裂为两组：其中一组特征的 $s_i$ 几乎为零，实质上未被表征；另一组特征的 $s_i$ 为 $O(1)$ 量级，得到了良好表征。每组内部的范数 $s_i$ 近乎相等。当 $m$ 较大时，所有特征都拥有可观的表征向量，且 $s_i$ 彼此近乎相等（图 2a）。偏置的行为与范数完全一致：在 $m$ 较小时，各组内部的偏置近乎相等；在 $m$ 较大时，所有特征的偏置均近乎相等（图 2b）。随着 $m$ 增大，越来越多的特征得到表征，直至达到完整表征并发生相变。我们将临界宽度 $m^*$ 定义为使 $s_i$ 的分布变为单峰的最小 $m$。

Correspondingly, the loss $\mathcal{L}$ also shows different behaviors on two sides of the transition. Before the transition, the loss $\mathcal{L}$ decays slowly with $m$; after the transition, the loss decays approximately as $1/m$ (Fig. 2c). The $\mathcal{L}$-$m$ curve bends around $m^*$.

相应地，损失 $\mathcal{L}$ 在相变两侧也展现出不同的行为。在相变之前，损失 $\mathcal{L}$ 随 $m$ 缓慢衰减；在相变之后，损失近似按 $1/m$ 衰减（图 2c）。$\mathcal{L}$-$m$ 曲线在 $m^*$ 附近发生弯折。

Note that the partial representation before the transition does not mean no superposition. The number $r$ of features represented is always greater than $m$ (Fig. 2d), and $r/m$ peaks around the transition. In what follows we compare $r$ with $n$ (completeness of representation), not with $m$. In summary:

需要注意的是，相变前的部分表征并不意味着没有叠加。被表征的特征数 $r$ 始终大于 $m$（图 2d），且 $r/m$ 在相变点附近达到峰值。在下文中，我们将 $r$ 与 $n$（表征的完整性）进行比较，而非与 $m$ 比较。综上所述：

> **Key result 1:** As the width $m$ increases, the model undergoes a phase transition from partial representation to full representation.

> **核心结论 1：** 随着宽度 $m$ 的增大，模型经历从部分表征相到完整表征相的相变。

**Figure 2:** As the width grows, the model undergoes a transition from partial to full representation. (a) Distributions of $s_i$ at different $m$. At small $m$ the distribution is bimodal while at large $m$ the distribution is unimodal. (b) The distribution of $s_i$ and $b_i$ of each feature. Sample points at small $m$ form two clusters while at large $m$ they form one cluster. (c) The loss $\mathcal{L}$ and the fraction $r/n$ of represented features as functions of $m$. (d) The ratio $r/m$ as a function of $m$. It is always greater than $1$, indicating superposition. $n = 10000, \bar{E} = 50$.

**图 2：** 随着宽度的增大，模型经历从部分表征到完整表征的相变。(a) 不同 $m$ 下 $s_i$ 的分布：在 $m$ 较小时呈双峰分布，而在 $m$ 较大时呈单峰分布。(b) 每个特征的 $(s_i, b_i)$ 联合分布：在 $m$ 较小时样本点形成两个聚类，而在 $m$ 较大时聚为一个聚类。(c) 损失 $\mathcal{L}$ 与被表征特征比例 $r/n$ 随 $m$ 变化的函数曲线。(d) 比值 $r/m$ 随 $m$ 变化的函数曲线，其值始终大于 $1$，表明存在表征叠加。参数为 $n = 10000, \bar{E} = 50$。

We use the term phase transition in the following sense. The fraction $r/n$ serves as the order parameter: It is below $1$ for $m < m^*$ and equal to $1$ for $m > m^*$, and it reaches $1$ continuously, so the transition is continuous. The loss is smooth on either side of $m^*$, but its dependence on $m$ changes at $m^*$. Strictly, a sharp transition requires the limit $1 \ll \bar{E}, m \ll n$, in which $m$ can be treated as continuous.

我们在如下意义上使用“相变”（phase transition）这一术语。比例 $r/n$ 充当序参量：当 $m < m^*$ 时它小于 $1$，当 $m > m^*$ 时它等于 $1$，并且它连续地趋近于 $1$，因此该相变是连续相变。损失在 $m^*$ 两侧均保持平滑，但其对 $m$ 的依赖关系在 $m^*$ 处发生改变。严格来说，尖锐的相变需要满足极限条件 $1 \ll \bar{E}, m \ll n$，在此极限下 $m$ 可被视为连续变量。

To understand these phenomena, we develop an approximation to $\mathcal{L}$, which we call the partial random projection (RP) approximation. We idealize the representation vectors $\boldsymbol{w}_i$ as forming two groups. One group contains vectors of $r$ represented features, each with the same norm $s_i = s$. The other group contains zero vectors of $(n - r)$ unrepresented features (Fig. 3a). In the represented group, biases $b_i = b$ are also assumed equal. We apply this approximation to both partial and full representation phases, as we expect the unrepresented group to vanish spontaneously at the loss minimum in the regime of full representation. The loss is thus composed of the contributions of two groups:

为了理解这些现象，我们构建了一种对 $\mathcal{L}$ 的近似方法，称之为部分随机投影（Partial RP）近似。我们将表征向量 $\boldsymbol{w}_i$ 理想化为两组：一组包含 $r$ 个被表征特征的向量，每个向量具有相同的范数 $s_i = s$；另一组包含 $(n - r)$ 个未被表征特征的零向量（图 3a）。在被表征组内，偏置 $b_i = b$ 同样假定相等。我们将这一近似同时应用于部分表征相和完整表征相，因为我们预期在完整表征区间的损失最小值处，未被表征组会自发消失。由此，总损失由这两组的贡献共同构成：

$$
\mathcal{L}(\bar{E}, m, n; r) = \frac{1}{n} \left(r\mathcal{L}_{\mathrm{rep}} + (n - r)\mathcal{L}_{\mathrm{unrep}}\right). \tag{6}
$$

The loss $\mathcal{L}_{\mathrm{unrep}}$ contributed by unrepresented features is given in appendix A.3:

未被表征特征所贡献的损失 $\mathcal{L}_{\mathrm{unrep}}$ 在附录 A.3 中给出：

$$
\mathcal{L}_{\mathrm{unrep}} = (\bar{v}^2 + \sigma_v^2)\frac{\bar{E}}{n} - \bar{v}^2 \frac{\bar{E}^2}{n^2}. \tag{7}
$$

Given an input $\boldsymbol{x}$, the loss $\mathcal{L}_{\mathrm{rep}}$ contributed by represented features can be further divided into two terms:

给定输入 $\boldsymbol{x}$，被表征特征所贡献的损失 $\mathcal{L}_{\mathrm{rep}}$ 可以进一步分解为两项：

$$
\mathcal{L}_{\mathrm{rep}}|_{\boldsymbol{x}} = \frac{1}{r}\left\{\sum_{i=1}^{E_r} \left[\left[s^2 v_{a_i} + s^2 \eta_{a_i} + b\right]_+ - v_{a_i}\right]^2 + \sum_{i \notin \{a_k\}} [s^2 \eta_i + b]_+^2\right\}, \tag{8}
$$

where the first term is the loss contribution of active features, and the second term is that of inactive features. The set $\{a_k\}$ contains all active features within the represented group, and $E_r$ is the number of them. The crosstalk noise on feature $i$ is

其中第一项是激活特征的损失贡献，第二项是非激活特征的损失贡献。集合 $\{a_k\}$ 包含被表征组中所有处于激活状态的特征，$E_r$ 为其数量。施加在特征 $i$ 上的串扰噪声（crosstalk noise）为

$$
\eta_i \equiv \sum_{j \in \{a_k\} \setminus i} \frac{\boldsymbol{w}_i \cdot \boldsymbol{w}_j}{s^2} v_j. \tag{9}
$$

We treat $\eta_i$ as random variables independent of $i$ and of $\boldsymbol{v}$ by mean field approximation, and further use a Gaussian distribution to approximate it:

通过平均场近似，我们将 $\eta_i$ 视为独立于索引 $i$ 和向量 $\boldsymbol{v}$ 的随机变量，并进一步用高斯分布对其进行近似：

$$
\eta_i \sim \mathcal{N}\left(0, E_r (\bar{v}^2 + \sigma_v^2) \frac{r - m}{m(r - 1)}\right). \tag{10}
$$

The variance of $\eta_i$ is factorized into three pieces: the number of active represented features $E_r$, the activation second moment $(\bar{v}^2 + \sigma_v^2)$, and the minimal mean squared overlap $\frac{r - m}{m(r - 1)}$ confined by the Welch bound (Welch, 1974). For $m \ll r$ the overlap approaches $\frac{1}{m}$, the value for random projection vectors, which is the origin of the name. Following Eq. (10), the loss $\mathcal{L}_{\mathrm{rep}}$ averaged over $\boldsymbol{x}$ ensemble can be approximated by

$\eta_i$ 的方差可分解为三个因子的乘积：被表征组中的激活特征数 $E_r$、激活值的二阶矩 $(\bar{v}^2 + \sigma_v^2)$，以及受 Welch 界（Welch, 1974）约束的最小均方重叠度 $\frac{r - m}{m(r - 1)}$。当 $m \ll r$ 时，该重叠度趋近于 $\frac{1}{m}$——即随机投影向量的重叠度值，这正是该近似方法名称的由来。依据式 (10)，在输入系综 $\boldsymbol{x}$ 上取平均后的损失 $\mathcal{L}_{\mathrm{rep}}$ 可近似表示为

$$
\mathcal{L}_{\mathrm{rep}} = \min_{s,b} \mathbb{E}_{\boldsymbol{x}} \mathcal{L}_{\mathrm{rep}}|_{\boldsymbol{x}} \approx \min_{s,b} \frac{1}{r} \mathbb{E}_{E_r}\left\{E_r \mathbb{E}_{\eta, v}\left[[s^2 v + s^2 \eta + b]_+ - v\right]^2 + (r - E_r) \mathbb{E}_{\eta}[s^2 \eta + b]_+^2\right\}, \tag{11}
$$

where $E_r$ follows a binomial distribution: $p(E_r) = \binom{r}{E_r} p^{E_r} (1 - p)^{r - E_r}$. Plugging Eq. (7) and (11) into Eq. (6), we obtain the loss $\mathcal{L}(\bar{E}, m, n; r)$ with $r$ still tunable. The predicted loss is obtained by further optimization with respect to $r \in [m, n]$:

其中 $E_r$ 服从二项分布：$p(E_r) = \binom{r}{E_r} p^{E_r} (1 - p)^{r - E_r}$。将式 (7) 和式 (11) 代入式 (6)，即可得到仍以 $r$ 为可调参数的损失 $\mathcal{L}(\bar{E}, m, n; r)$。进一步对 $r \in [m, n]$ 进行优化，即可得到理论预测的损失：

$$
\mathcal{L}(\bar{E}, m, n) = \min_r \mathcal{L}(\bar{E}, m, n; r), \qquad r_{\mathrm{opt}}(\bar{E}, m, n) \equiv \arg\min_r \mathcal{L}(\bar{E}, m, n; r). \tag{12}
$$

**Figure 3:** The partial random projection approximation captures the behavior of toy model. (a) Schematic illustration of ideal partial representation. (b) The loss $\mathcal{L}$ predicted by partial RP approximation as a function of $r$ at different $m$. (c) The predicted $r_{\mathrm{opt}}$ shows good consistency with the experimental $r$. (d) The predicted $\mathcal{L}$ shows good consistency with experimental loss. $n = 10000, \bar{E} = 50$.

**图 3：** 部分随机投影（Partial RP）近似准确捕捉了玩具模型的行为。(a) 理想部分表征示意图。(b) 部分随机投影近似预测的损失 $\mathcal{L}$ 在不同 $m$ 下随 $r$ 变化的函数曲线。(c) 理论预测的 $r_{\mathrm{opt}}$ 与实验测得的 $r$ 高度一致。(d) 理论预测的 $\mathcal{L}$ 与实验损失高度一致。参数为 $n = 10000, \bar{E} = 50$。

The partial RP approximation captures the transition from partial to full representation. The optimal $r_{\mathrm{opt}}$ grows with $m$, while it is always greater than $m$ (vectors are in superposition, see appendix A.1.1). The transition arises because $r$ moves from the interior of $(m, n)$ to $n$ (Fig. 3bc). The loss trend and the bending around $m^*$ are also predicted (Fig. 3d). At finite $\bar{E}$ and $n$, the predicted loss in the full-representation phase is slightly higher than the experimental loss due to the finite size effect, which disappears in the limit $1 \ll \bar{E} \ll n$ (appendix C.1.4).

部分随机投影（Partial RP）近似成功捕捉到了从部分表征到完整表征的相变。最优值 $r_{\mathrm{opt}}$ 随 $m$ 增大而增长，同时始终大于 $m$（即向量处于叠加状态，见附录 A.1.1）。相变的发生源于 $r$ 从开区间 $(m, n)$ 内部移动到边界点 $n$（图 3b、3c）。该近似同样预测出了损失的变化趋势以及在 $m^*$ 附近的弯折现象（图 3d）。在有限的 $\bar{E}$ 和 $n$ 下，由于有限尺寸效应，完整表征相中的理论预测损失略高于实验损失；该效应在 $1 \ll \bar{E} \ll n$ 极限下消失（见附录 C.1.4）。

**Figure 4:** The critical width $m^*$ increases with the active feature number $\bar{E}$, growing asymptotically proportional to it up to a logarithmic correction. (a) Phase diagram of $r/n$ as a function of $\bar{E}$ and $m$. The red dashed curve is the phase boundary predicted by partial RP approximation. (b) By rescaling $m$ according to Eq. (15), the critical points collapse. $n = 10000$.

**图 4：** 临界宽度 $m^*$ 随激活特征数 $\bar{E}$ 增大而增加，在渐近意义下与其成正比（仅相差一个对数修正因子）。(a) $r/n$ 关于 $\bar{E}$ 和 $m$ 的相图，红色虚线为部分随机投影近似预测的相边界。(b) 按照式 (15) 对 $m$ 进行重标度后，各临界点发生坍缩重合。参数为 $n = 10000$。

#### 3.2 Sparsity Sets the Critical Width and the Loss ｜ 3.2 稀疏度决定临界宽度与损失

We now study how sparsity determines the representation behavior and the loss, using both the converged trained model and the partial RP approximation. The sparsity is measured by the number of active features $E$ in each input (smaller $E$ means sparser input). Here we only focus on its mean value $\bar{E}$, and the discussion of its distribution can be found in appendix A.4.3. To isolate the effect of $\bar{E}$, we keep the uniform setup in Sec. 3.1. The effect of sparsity is summarized as follows (Fig. 4 and 5):

我们现在同时利用收敛后的训练模型和部分随机投影（Partial RP）近似，研究稀疏度如何决定表征行为与损失。稀疏度由每个输入中激活特征的数量 $E$ 来度量（$E$ 越小意味着输入越稀疏）。这里我们仅关注其均值 $\bar{E}$，关于其分布的讨论见附录 A.4.3。为了分离 $\bar{E}$ 的影响，我们保留第 3.1 节中的均匀设定。稀疏度的影响总结如下（图 4 和图 5）：

> **Key result 2:** The critical width $m^*$ increases with the mean active feature number $\bar{E}$. In the limit $1 \ll \bar{E} \ll n$, it grows asymptotically as $m^* \sim \bar{E} \log \frac{n}{\bar{E}}$. The loss $\mathcal{L}$ grows with $\bar{E}$. When $m \ll m^*$, the loss $\mathcal{L} \approx \frac{\bar{E}}{n}(\bar{v}^2 + \sigma_v^2)$; when $m \gg m^*$, the loss grows asymptotically as $\mathcal{L} \approx \frac{2\sigma_v^2 \bar{E}^2}{mn} \log \frac{n}{\bar{E}}$.

> **关键结果 2：**临界宽度 $m^*$ 随平均激活特征数 $\bar{E}$ 的增大而增大。在 $1 \ll \bar{E} \ll n$ 的极限下，它渐近增长为 $m^* \sim \bar{E} \log \frac{n}{\bar{E}}$。损失 $\mathcal{L}$ 随 $\bar{E}$ 增长。当 $m \ll m^*$ 时，损失 $\mathcal{L} \approx \frac{\bar{E}}{n}(\bar{v}^2 + \sigma_v^2)$；当 $m \gg m^*$ 时，损失渐近增长为 $\mathcal{L} \approx \frac{2\sigma_v^2 \bar{E}^2}{mn} \log \frac{n}{\bar{E}}$。

We use the partial RP approximation to understand the result. Increasing $\bar{E}$ raises $\mathcal{L}$ through both represented and unrepresented features. The loss of unrepresented features (7) is proportional to $\bar{E}$ in the limit $\bar{E} \ll n$. For represented features, the distribution of $E_r$ shifts upwards as $\bar{E}$ increases, hence the crosstalk noise $\eta$ increases, so $\mathcal{L}_{\mathrm{rep}}$ increases. We can derive the asymptotic behavior of $\mathcal{L}_{\mathrm{rep}}$ in the limit $1 \ll rp \ll m \ll r$ (appendix A.4.1):

我们利用部分随机投影（Partial RP）近似来理解这一结果。增大 $\bar{E}$ 会通过已被表征和未被表征两类特征共同推高 $\mathcal{L}$。在 $\bar{E} \ll n$ 的极限下，未表征特征的损失（式 (7)）与 $\bar{E}$ 成正比。对于已表征特征，随着 $\bar{E}$ 增大，$E_r$ 的分布向上平移，从而串扰噪声 $\eta$ 增大，因此 $\mathcal{L}_{\mathrm{rep}}$ 随之增大。我们可以在 $1 \ll rp \ll m \ll r$ 的极限下推导出 $\mathcal{L}_{\mathrm{rep}}$ 的渐近行为（附录 A.4.1）：

$$
\mathcal{L}_{\mathrm{rep}} \approx \frac{2\sigma_v^2 p^2 r}{m} \log \frac{1}{p} = \frac{2\sigma_v^2 \bar{E}^2 r}{n^2 m} \log \frac{n}{\bar{E}}. \tag{13}
$$

In full representations (i.e., $r = n$), Eq. (13) gives the total loss:

在完整表征（即 $r = n$）下，式 (13) 给出总损失：

$$
\mathcal{L} = \mathcal{L}_{\mathrm{rep}} \approx \frac{2\sigma_v^2 \bar{E}^2}{nm} \log \frac{n}{\bar{E}}. \tag{14}
$$

The critical width $m^*$ can now be estimated by comparing the two options of a feature. If it is not represented, it costs $\mathcal{L}_{\mathrm{unrep}}$ in Eq. (7), which is independent of $m$; if it is represented, it costs $\mathcal{L}_{\mathrm{rep}}$ in Eq. (14), which grows with $\bar{E}$ faster than $\mathcal{L}_{\mathrm{unrep}}$, but decays with $m$. At small $m$ the ratio $\mathcal{L}_{\mathrm{rep}}/\mathcal{L}_{\mathrm{unrep}}$ is large and features are unrepresented. The phase transition happens when $\mathcal{L}_{\mathrm{rep}}/\mathcal{L}_{\mathrm{unrep}}$ becomes of order 1, i.e., at

现在可以通过比较单个特征的两种选择来估计临界宽度 $m^*$。若该特征不被表征，其代价为式 (7) 中的 $\mathcal{L}_{\mathrm{unrep}}$，与 $m$ 无关；若该特征被表征，其代价为式 (14) 中的 $\mathcal{L}_{\mathrm{rep}}$，它随 $\bar{E}$ 增长的速度快于 $\mathcal{L}_{\mathrm{unrep}}$，但随 $m$ 衰减。当 $m$ 较小时，比值 $\mathcal{L}_{\mathrm{rep}}/\mathcal{L}_{\mathrm{unrep}}$ 很大，特征不被表征。当 $\mathcal{L}_{\mathrm{rep}}/\mathcal{L}_{\mathrm{unrep}}$ 变为 $1$ 的量级时发生相变，即在

$$
m^* \sim \bar{E} \log \frac{n}{\bar{E}}, \tag{15}
$$

with an $O(1)$ prefactor depending on $\sigma_v$ (appendix A.4.1). The prediction of $m^*$ is consistent with experimental result (Fig. 4b). This scaling coincides with the classical compressed-sensing bound $m = O(k \log \frac{n}{k})$ for recovering $k$-sparse signals from $m$ random linear measurements (Donoho, 2006), which Elhage et al. (2022) and Klindt et al. (2026) invoke for superposition. Compressed sensing offers a second reading of Eq. (15): the width at which a fixed dictionary ceases to be decodable by a single thresholding step is also the width below which an optimizing model no longer finds full representation worthwhile (Ivanitskiy et al., 2026).

其中带有一个依赖于 $\sigma_v$ 的 $O(1)$ 前因子（附录 A.4.1）。对 $m^*$ 的预测与实验结果一致（图 4b）。这一缩放关系与经典压缩感知中从 $m$ 次随机线性测量恢复 $k$-稀疏信号的界 $m = O(k \log \frac{n}{k})$（Donoho, 2006）完全吻合，Elhage et al. (2022) 和 Klindt et al. (2026) 亦曾将其引入表征叠加的研究。压缩感知为式 (15) 提供了第二种解读：使固定字典无法通过单步阈值操作解码的宽度，恰好也是优化中的模型不再认为完整表征划算的宽度下限（Ivanitskiy et al., 2026）。

**Figure 5:** The loss grows with number of active features, approximately proportionally in partial representations and quadratically up to a logarithmic correction in full representations. (a) As $\bar{E}$ increases, the $\mathcal{L}$-$m$ curve shifts upwards. (b) The loss $\mathcal{L}$ as a function of $\bar{E}$ under fixed $n$ and two different $m$ (before and after transition). $n = 10000$.

**图 5：**损失随激活特征数的增加而增长：在部分表征中近似呈正比增长，而在完整表征中呈平方增长（仅差一个对数修正因子）。(a) 随着 $\bar{E}$ 增大，$\mathcal{L}$-$m$ 曲线向上平移。(b) 在固定 $n$ 及两种不同 $m$（相变前与相变后）条件下，损失 $\mathcal{L}$ 随 $\bar{E}$ 的变化关系。$n = 10000$。

At $m \ll m^*$, the fraction $r/n$ is small, hence $\mathcal{L}$ is dominated by $\mathcal{L}_{\mathrm{unrep}}$, growing linearly in $\bar{E}$; at $m^* \ll m \ll n$, the loss $\mathcal{L}$ follows Eq. (14), growing quadratically with $\bar{E}$ up to a logarithmic correction. These results match the prediction in Cowsik et al. (2025). The $1/m$ dependence of $\mathcal{L}$ in full-representation phase also matches the prediction in Liu et al. (2025). These asymptotic behaviors all match the experiments well (Fig. 5b).

当 $m \ll m^*$ 时，比例 $r/n$ 很小，因此 $\mathcal{L}$ 由 $\mathcal{L}_{\mathrm{unrep}}$ 主导，随 $\bar{E}$ 线性增长；当 $m^* \ll m \ll n$ 时，损失 $\mathcal{L}$ 遵循式 (14)，随 $\bar{E}$ 呈平方增长（仅差一个对数修正）。这些结果与 Cowsik et al. (2025) 的预测相符。完整表征相中 $\mathcal{L}$ 的 $1/m$ 依赖关系也与 Liu et al. (2025) 的预测一致。这些渐近行为均与实验结果高度吻合（图 5b）。

#### 3.3 Non-uniformity Delays the Transition and Lowers the Loss ｜ 3.3 非均匀性推迟相变并降低损失

We now study how the non-uniformity of features' firing probabilities influences the representation behavior and the loss. In this section, the firing probabilities $p_i$ are no longer uniform. Here we use the conventional power-law firing probabilities $p_i \propto i^{-\epsilon_p}$ with the prefactor fixed by $\bar{E}$, hence features are indexed in decreasing order. The data exponent $\epsilon_p$ controls the degree of non-uniformity, as $p_i$ becomes more uneven when $\epsilon_p$ grows from 0. We only focus on moderate $\epsilon_p$ in this section. Discussions on the applicable range of $\epsilon_p$ can be found in appendix C.3.

我们现在研究特征激活概率的非均匀性如何影响表征行为与损失。在本节中，激活概率 $p_i$ 不再均匀。这里我们采用常规的幂律激活概率 $p_i \propto i^{-\epsilon_p}$，其前因子由 $\bar{E}$ 固定，因此特征按激活概率递减顺序编号。数据指数 $\epsilon_p$ 控制非均匀程度：随着 $\epsilon_p$ 从 0 增大，$p_i$ 变得更加不均匀。本节我们仅关注中等大小的 $\epsilon_p$；关于 $\epsilon_p$ 适用范围的讨论见附录 C.3。

Under the setup of non-uniform independent features, the transition from bimodal $s_i$ distribution (partial representation) to unimodal $s_i$ distribution (full representation) remains valid for moderate $\epsilon_p$. Biases also still behave in the same way as norms (appendix C.3). More specifically, in partial representations, features with higher $p_i$ are more likely to be represented. Unlike the uniform case, vectors of represented features have non-uniform norms depending on $p_i$ (Fig. 6a). Nevertheless, we still use $r/n$ as the order parameter, since its singular behavior around the critical point persists. We have the following result (Fig. 6 and 7):

在非均匀独立特征的设定下，对于中等大小的 $\epsilon_p$，从双峰 $s_i$ 分布（部分表征）到单峰 $s_i$ 分布（完整表征）的相变依然成立。偏置的表现也仍然与范数一致（附录 C.3）。更具体地说，在部分表征中，具有更高 $p_i$ 的特征更有可能被表征。与均匀情形不同，已表征特征的向量具有依赖于 $p_i$ 的非均匀范数（图 6a）。尽管如此，由于 $r/n$ 在临界点附近的奇异行为依然存在，我们仍将 $r/n$ 用作序参量。我们得到如下结果（图 6 和图 7）：

> **Key result 3:** As the data exponent $\epsilon_p$ increases, the critical width $m^*$ increases, and the loss $\mathcal{L}$ decreases.

> **关键结果 3：**随着数据指数 $\epsilon_p$ 的增大，临界宽度 $m^*$ 增大，而损失 $\mathcal{L}$ 减小。

We adapt the partial RP approximation based on the observations. The represented group is idealized as containing only features with largest $p_i$. When $m$ increases, features are represented in turn from the first one (largest $p_i$) to the last one (smallest $p_i$). Eq. (7) is then replaced by:

我们根据上述观测对部分随机投影（Partial RP）近似进行调整。我们将已表征组理想化为仅包含 $p_i$ 最大的特征。随着 $m$ 增大，特征从第一个（$p_i$ 最大）到最后一个（$p_i$ 最小）依次获得表征。此时式 (7) 被替换为：

$$
\mathcal{L}_{\mathrm{unrep}} = \frac{1}{n - r} \sum_{i=r+1}^{n} (\bar{v}^2 + \sigma_v^2) p_i - \bar{v}^2 p_i^2. \tag{16}
$$

We still apply the random projection approximation to represented features and formally express $\mathcal{L}_{\mathrm{rep}}$ by Eq. (11), but here $E_r$ follows a Poisson binomial distribution generated by $p_1, p_2, \dots, p_r$. The adapted partial RP approximation captures the trend of $m^*$ (Fig. 6b).

我们仍对已表征特征应用随机投影近似，并在形式上用式 (11) 表示 $\mathcal{L}_{\mathrm{rep}}$，但这里的 $E_r$ 服从由 $p_1, p_2, \dots, p_r$ 生成的泊松二项分布。调整后的部分随机投影（Partial RP）近似能够准确捕捉 $m^*$ 的变化趋势（图 6b）。

**Figure 6:** The critical width $m^*$ increases with non-uniformity, i.e., the data exponent $\epsilon_p$. (a) Distributions of $s_i$ at different $m$. As $m$ increases, two $s_i$ bands change into one band. $\epsilon_p = 0.2$ (b) Phase diagram of $r/n$ as a function of $\epsilon_p$ and $m$. The red dashed curve is the phase boundary predicted by partial RP approximation. $n = 10000$, $\bar{E} = 10$.

**图 6：**临界宽度 $m^*$ 随非均匀性（即数据指数 $\epsilon_p$）的增大而增大。(a) 不同 $m$ 下 $s_i$ 的分布。随着 $m$ 增大，两条 $s_i$ 带合并为一条带。$\epsilon_p = 0.2$。(b) $r/n$ 关于 $\epsilon_p$ 与 $m$ 的相图。红色虚线为部分随机投影（Partial RP）近似预测的相边界。$n = 10000$，$\bar{E} = 10$。

The partial RP approximation treats all represented features isotropically. As a result, in the limit $1 \ll \bar{E} \ll m \ll n$, it still gives the asymptotic expression (14) which only depends on mean firing probability, predicting no dependence on $\epsilon_p$. This conflicts with the experimental result, as $\mathcal{L}$ decays with $\epsilon_p$. To explain it, we need to consider the anisotropic organization of the represented features. For each feature, we define the leverage score for represented features (Scherlis et al., 2025)

部分随机投影（Partial RP）近似以各向同性的方式对待所有已表征特征。因此，在 $1 \ll \bar{E} \ll m \ll n$ 的极限下，它仍然给出仅依赖于平均激活概率的渐近表达式 (14)，预测损失不依赖于 $\epsilon_p$。这与实验结果相矛盾，因为实验中 $\mathcal{L}$ 随 $\epsilon_p$ 衰减。为了解释这一现象，我们需要考虑已表征特征的各向异性组织方式。对于每个已表征特征，我们定义其杠杆分数（leverage score）（Scherlis et al., 2025）：

$$
h_i \equiv \frac{1}{s_i^2} \boldsymbol{w}_i^T (\tilde{\boldsymbol{W}} \tilde{\boldsymbol{W}}^T)^{-1} \boldsymbol{w}_i, \tag{17}
$$

where $\tilde{\boldsymbol{W}} = (\boldsymbol{w}_1/s_1 \ \dots \ \boldsymbol{w}_r/s_r)$ contains normalized vectors of represented features. We set $h_i = 0$ for unrepresented features by convention. Here $h_i$ acts as the effective number of hidden dimensions allocated to feature $i$. However, it differs from the feature dimensionality used in Elhage et al. (2022), as $h_i$ upper-bounds their dimensionality (Ivanov et al., 2026). In the limit $1 \ll m \ll r$, the squared overlaps of feature $i$ with other features are controlled by $h_i$ (appendix A.5):

其中 $\tilde{\boldsymbol{W}} = (\boldsymbol{w}_1/s_1 \ \dots \ \boldsymbol{w}_r/s_r)$ 包含所有已表征特征的归一化向量。按惯例，我们对未表征特征令 $h_i = 0$。这里的 $h_i$ 充当分配给特征 $i$ 的有效隐藏维度数。不过，它不同于 Elhage et al. (2022) 中使用的特征维度（feature dimensionality），因为 $h_i$ 是后者所定义维度的上界（Ivanov et al., 2026）。在 $1 \ll m \ll r$ 的极限下，特征 $i$ 与其他特征的平方重叠由 $h_i$ 控制（附录 A.5）：

$$
\sum_{j: j \neq i} \frac{(\boldsymbol{w}_i \cdot \boldsymbol{w}_j)^2}{s_i^2 s_j^2} \approx \frac{1}{h_i}. \tag{18}
$$

The variance of the crosstalk noise on feature $i$ is also proportional to $\frac{1}{h_i}$ accordingly. To see how the representation adapts, we expand $\mathcal{L}_{\mathrm{rep}}$ around the uniform solution $\mathcal{L}_{\mathrm{rep}}^{(0)}$ to first order in $\delta p_i \equiv p_i - \bar{E}/n$, treating $s_i, b_i$ and $h_i$ as independent variables. For a feature with $\delta p_i > 0$, we find $\delta h_i > 0$, $\delta s_i < 0$ and $\delta b_i > 0$ (Fig. 7b). Therefore, a more frequent feature occupies more dimensions, receives less crosstalk noise, hence needs less filtering by its norm and bias. The leading order correction of $\mathcal{L}_{\mathrm{rep}}$ is

相应地，作用在特征 $i$ 上的串扰噪声方差也与 $\frac{1}{h_i}$ 成正比。为了观察表征如何自适应调整，我们将 $s_i$、$b_i$ 和 $h_i$ 视为独立变量，将 $\mathcal{L}_{\mathrm{rep}}$ 在均匀解 $\mathcal{L}_{\mathrm{rep}}^{(0)}$ 附近按 $\delta p_i \equiv p_i - \bar{E}/n$ 展开到一阶。对于满足 $\delta p_i > 0$ 的特征，我们发现 $\delta h_i > 0$、$\delta s_i < 0$ 且 $\delta b_i > 0$（图 7b）。因此，出现频率更高的特征占据更多维度、受到更少的串扰噪声，从而只需要较弱的范数与偏置滤波。$\mathcal{L}_{\mathrm{rep}}$ 的领头阶修正为：

$$
\mathcal{L}_{\mathrm{rep}} = \mathcal{L}_{\mathrm{rep}}^{(0)} - c \sum_{i=1}^{r} \delta p_i^2 \tag{19}
$$

with positive $c$. Therefore, the perturbation analysis captures the trends of $s_i$ and $b_i$, as well as the downward shift of $\mathcal{L}$, though it is quantitative only for weak non-uniformity.

其中 $c > 0$。因此，微扰分析捕捉到了 $s_i$ 和 $b_i$ 的变化趋势以及 $\mathcal{L}$ 的下移，不过仅在弱非均匀情形下具有定量精度。

**Figure 7:** The loss decays with the data exponent $\epsilon_p$, since the representation adapts to the non-uniformity. (a) As $\epsilon_p$ increases, the $\mathcal{L}$-$m$ curve shifts downwards. (b) The norm decreases with $p_i$ in the direction predicted. The red cross point is the solution of uniform features given the same $\bar{E}$, $m$ and $n$. $\epsilon_p = 0.2$, $m = 1000$. For (a) and (b), $n = 10000$, $\bar{E} = 10$.

**图 7：**由于表征能够自适应数据的非均匀性，损失随数据指数 $\epsilon_p$ 的增大而衰减。(a) 随着 $\epsilon_p$ 增大，$\mathcal{L}$-$m$ 曲线向下平移。(b) 范数按预测方向随 $p_i$ 递减。红色十字点表示在相同 $\bar{E}$、$m$ 和 $n$ 条件下均匀特征的解。$\epsilon_p = 0.2$，$m = 1000$。对于 (a) 和 (b)，$n = 10000$，$\bar{E} = 10$。

### 4 Related Works ｜ 4 相关工作

The idea that networks represent more features than dimensions arose in studies of word embeddings (Goh, 2016; Arora et al., 2018). Olah et al. (2020) developed it as superposition hypothesis, which was demonstrated in the toy model of Elhage et al. (2022). In small models, the optimal representation vectors form polytopes (Elhage et al., 2022; Chen et al., 2023). Per-feature capacity has been quantified by the feature dimensionality of Elhage et al. (2022), refined into a constrained-allocation framework (Scherlis et al., 2025), and developed into a spectral theory (Ivanov et al., 2026). In the large-system limit, Cowsik et al. (2025) derived the loss by assuming a permutation-symmetric solution.

神经网络能够表征多于其维度数量的特征这一思想最早源自词嵌入研究（Goh, 2016; Arora et al., 2018）。Olah et al. (2020) 将其发展为表征叠加假设，并在 Elhage et al. (2022) 的玩具模型中得到展示。在小型模型中，最优表征向量会形成多胞体（Elhage et al., 2022; Chen et al., 2023）。单特征容量最初由 Elhage et al. (2022) 的特征维度（feature dimensionality）加以量化，随后被完善为受约束分配框架（Scherlis et al., 2025），并进一步发展为谱理论（Ivanov et al., 2026）。在大系统极限下，Cowsik et al. (2025) 通过假设置换对称解推导出了损失表达式。

Loss decreases as a power law in model size across domains (Hestness et al., 2017; Kaplan et al., 2020; Henighan et al., 2020; Hoffmann et al., 2022). The connection between neural scaling law and superposition was pointed out in Liu et al. (2025), which gave the inverse width scaling supported in LLM experiments (Liu & Gore, 2026; Liu et al., 2026). Our work generalizes their theory.

在各个领域中，损失均随模型规模呈幂律下降（Hestness et al., 2017; Kaplan et al., 2020; Henighan et al., 2020; Hoffmann et al., 2022）。神经缩放定律与表征叠加之间的联系由 Liu et al. (2025) 指出，该工作给出了得到大语言模型（LLM）实验支持的反宽度缩放（Liu & Gore, 2026; Liu et al., 2026）。本文工作推广了他们的理论。

Sparse coding represents data as sparse combinations of atoms from an overcomplete dictionary (Olshausen & Field, 1996); dictionary learning recovers a ground-truth dictionary from such data (Spielman et al., 2012; Agarwal et al., 2014; Arora et al., 2015), and sparse autoencoders apply it to network activations (Bricken et al., 2023; Templeton et al., 2024), inverting the map that the toy model describes. When the dictionary is given, recovering the code is compressed sensing (Candes et al., 2006; Donoho, 2006), where $\ell_1$ recovery fails sharply below $\sim k \log(n/k)$ measurements for $k$-sparse signals (Donoho & Tanner, 2005; 2008; 2009; Amelunxen et al., 2014). This bound has been used to estimate the capacity of superposition (Elhage et al., 2022; Klindt et al., 2026) and to posit a critical width (Sarkar & Deka, 2026).

稀疏编码将数据表示为过完备字典中原子的稀疏组合（Olshausen & Field, 1996）；字典学习从此类数据中恢复真实字典（Spielman et al., 2012; Agarwal et al., 2014; Arora et al., 2015）；而稀疏自编码器则将其应用于神经网络激活值（Bricken et al., 2023; Templeton et al., 2024），对玩具模型所描述的映射求逆。当字典已知时，恢复稀疏编码即压缩感知问题（Candes et al., 2006; Donoho, 2006），其中对于 $k$-稀疏信号，当测量次数低于 $\sim k \log(n/k)$ 时，$\ell_1$ 恢复会出现急剧失效（Donoho & Tanner, 2005; 2008; 2009; Amelunxen et al., 2014）。这一界已被用于估计表征叠加的容量（Elhage et al., 2022; Klindt et al., 2026）并提出临界宽度（Sarkar & Deka, 2026）。

### 5 Discussion ｜ 5 讨论

In this paper we focus on the transition from partial to full representation. It has a simple origin: the competition between representing and discarding a feature. Representing a feature results in crosstalk that grows with active feature number $\bar{E}$ and decays with model width $m$, while discarding it results in an error depending on its variance, independent of $m$. Their balance sets the critical width $m^* \sim \bar{E} \log(n/\bar{E})$, with the loss dominated by the discarding error below $m^*$ and by crosstalk above it. Under non-uniformity, rare features are represented last, which delays the transition, while the loss is lowered since more frequent features occupy more hidden dimensions.

本文聚焦于从部分表征到完整表征的相变。它具有一个简洁的起源：表征一个特征与舍弃一个特征之间的竞争。表征特征会引入串扰，该串扰随激活特征数 $\bar{E}$ 增大、随模型宽度 $m$ 衰减；而舍弃特征则会引入仅取决于其方差、与 $m$ 无关的误差。两者的平衡决定了临界宽度 $m^* \sim \bar{E} \log(n/\bar{E})$：在 $m^*$ 以下损失由舍弃误差主导，而在 $m^*$ 以上则由串扰主导。在非均匀情形下，罕见特征最后被表征，从而推迟了相变；与此同时，由于出现频率更高的特征占据了更多隐藏维度，总损失得以降低。

There are several limitations in this paper. Our work bases fully on the linear representation hypothesis. We focus on overall loss behavior rather than the loss from a finite dataset. We use Gaussian distributions to approximate the crosstalk noise, which discards the fine structure of representation vectors and overestimates the tail that leaks through the ReLU. We treat correlations only in exchangeable form (appendix C.2) and non-uniformity only at moderate strength. Finally, whether our results extend to other architectures and losses remains to be verified.

本文存在若干局限性。我们的工作完全建立在线性表征假设之上；我们关注总体损失行为，而非有限数据集上的损失；我们使用高斯分布来近似串扰噪声，这舍弃了表征向量的精细结构，并高估了穿透 ReLU 的尾部噪声；我们仅处理了可交换形式的特征相关性（附录 C.2）以及中等强度的非均匀性。最后，我们的结论能否推广到其他网络架构和损失函数仍有待验证。

Parts of our results are consistent with observations in LLMs. Liu et al. (2025) found inverse width scaling in open-source LLMs in strong superposition. Sarkar & Deka (2026) found that the loss of narrow students distilled from an LLM saturates at a floor due to discarded features when the width falls below a critical value scaling as $\bar{E} \log(n/\bar{E})$. Sparse autoencoders would allow more of our predictions to be tested in LLMs, but this is beyond the scope of this paper. Conversely, since $m^*$ and the loss are set by the data statistics, our results open the possibility of measuring the number of features and other statistics of natural language indirectly. Conceptually, since our results rely on generic ingredients: sparse features, a width bottleneck, and nonlinearity, we expect similar transitions in other neural networks. In conclusion, our results provide a step toward understanding the mechanism underlying LLMs.

我们的部分结果与大语言模型（LLM）中的观测现象一致。Liu et al. (2025) 在处于强叠加状态的开源 LLM 中发现了反宽度缩放现象。Sarkar & Deka (2026) 发现，从 LLM 蒸馏得到的窄学生模型在宽度低于按 $\bar{E} \log(n/\bar{E})$ 缩放的临界值时，由于特征被舍弃，其损失会饱和于一个下界。借助稀疏自编码器可以在 LLM 中检验本文的更多预测，但这超出了本文的范围。反过来，由于 $m^*$ 与损失由数据统计量决定，我们的结果为间接测量自然语言的特征数量及其他统计特性开辟了可能性。从概念上看，由于我们的结果仅依赖于通用要素——稀疏特征、宽度瓶颈以及非线性——我们预期在其他神经网络中也会出现类似的相变。总之，本文结果为理解 LLM 背后的机制迈出了一步。

### AI Use Statement ｜ AI 使用声明

In this work, we used generative AI tools to assist with the development and checking of mathematical derivations. The tools also provided suggestions that informed parts of the theoretical analysis. The authors independently re-derived and verified the resulting mathematical claims.

在本研究中，我们使用生成式 AI 工具辅助开展和核查数学推导。这些工具也提出了一些启发部分理论分析的建议。所有由此产生的数学论断均由作者独立重新推导并加以验证。

We also used generative AI tools to generate and modify code for numerical experiments and visualizations, proofread and rewrite manuscript text for readability, critique the manuscript, assist with minor brainstorming, and search for relevant literature. The visualization code generated plots from author-provided data and did not generate the underlying data or results.

我们还使用生成式 AI 工具生成和修改用于数值实验与可视化的代码、校对并改写文稿以提升可读性、审评文稿、辅助少量头脑风暴以及检索相关文献。可视化代码仅基于作者提供的数据绘图，并未生成底层数据或实验结果。

All AI-assisted material retained in the paper was reviewed by the authors. The code was checked through inspection, tests, and experiments, and all cited sources identified with AI assistance were independently verified. We take responsibility for the final content of this work, including all text, mathematical claims, analyses, code, figures, and other artifacts produced with the assistance of generative AI.

论文中保留的所有 AI 辅助材料均经过作者审阅。代码已通过人工检查、测试与实验进行核验，所有借助 AI 发现的引用文献也均已独立核实。我们对本工作的最终内容承担全部责任，包括所有在生成式 AI 辅助下产出的文本、数学论断、分析、代码、图表及其他产物。

### Appendix A: Theoretical Analysis ｜ 附录 A：理论分析

#### A.1 Non-superposition Loss ｜ A.1 无叠加损失

In this section, we consider the non-superposition configuration. When the model exhibits no superposition, only $m$ features are represented (Fig. 1a). Assume the first $m$ features are represented,

在本节中，我们考虑无叠加构型。当模型不表现出叠加时，只有 $m$ 个特征得到表征（图 1a）。假设前 $m$ 个特征得到表征：

$$
\boldsymbol{W} = (\boldsymbol{I}_m\ \mathbf{0}_{m \times (n-m)}). \tag{20}
$$

Correspondingly, the first $m$ biases $b_1 = b_2 = \dots = b_m = 0$, so that the first $m$ features contribute no loss. To minimize the loss, the remaining biases generally do not vanish. We denote them by

相应地，前 $m$ 个偏置满足 $b_1 = b_2 = \dots = b_m = 0$，从而前 $m$ 个特征不产生任何损失。为了最小化损失，其余偏置通常不为零。我们将其记为

$$
\tilde{\boldsymbol{b}} = (b_{m+1}, b_{m+2}, \dots, b_n)^T. \tag{21}
$$

Under this configuration, the output can be analytically given,

在这一构型下，模型输出可以解析地给出：

$$
\begin{align}
\boldsymbol{y} &= \left[\boldsymbol{W}^T \boldsymbol{W}\boldsymbol{x} + \boldsymbol{b}\right]_+ \tag{22} \\
&= \left[\begin{pmatrix} \boldsymbol{I}_m & 0_{m \times (n-m)} \\ 0_{(n-m) \times m} & 0_{(n-m) \times (n-m)} \end{pmatrix} \boldsymbol{x} + \begin{pmatrix} \mathbf{0} \\ \tilde{\boldsymbol{b}} \end{pmatrix}\right]_+ \tag{23} \\
&= (x_1\ x_2\ \dots\ x_m\ [b_{m+1}]_+\ [b_{m+2}]_+\ \dots\ [b_n]_+)^T. \tag{24}
\end{align}
$$

Therefore, the loss is

因此，损失为

$$
\begin{align}
\mathcal{L}_{\mathrm{NS}} &= \frac{1}{n} \mathbb{E}_{\boldsymbol{x}} \|\boldsymbol{y} - \boldsymbol{x}\|^2 \tag{25} \\
&= \frac{1}{n} \int \mathcal{D}v_{m+1} \mathcal{D}v_{m+2} \dots \mathcal{D}v_n \sum_{\boldsymbol{u}} p(\boldsymbol{u}) \sum_{i=m+1}^n ([b_i]_+ - u_i v_i)^2, \tag{26}
\end{align}
$$

where $\mathcal{D}x$ is the shorthand of $\mathrm{d}x\, p(x)$. By defining the marginal firing probabilities of features

其中 $\mathcal{D}x$ 是 $\mathrm{d}x\, p(x)$ 的简写。定义各特征的边际激活概率为

$$
p_i = \sum_{\boldsymbol{u}} p(\boldsymbol{u}) u_i, \tag{27}
$$

Eq. (26) can be simplified as

式 (26) 可化简为

$$
\begin{align}
\mathcal{L}_{\mathrm{NS}} &= \frac{1}{n} \sum_{i=m+1}^n \int \mathcal{D}v_i \left(p_i([b_i]_+ - v_i)^2 + (1 - p_i)[b_i]_+^2\right) \tag{28} \\
&= \frac{1}{n} \sum_{i=m+1}^n \left([b_i]_+^2 - 2p_i[b_i]_+\bar{v} + p_i(\bar{v}^2 + \sigma_v^2)\right). \tag{29}
\end{align}
$$

The minimum is

其最小值为

$$
\mathcal{L}_{\mathrm{NS}} = \frac{1}{n} \sum_{i=m+1}^n \left(-p_i^2 \bar{v}^2 + p_i(\bar{v}^2 + \sigma_v^2)\right). \tag{30}
$$

The corresponding optimal bias is

对应的最优偏置为

$$
b_i = p_i \bar{v}, \quad \text{for } m+1 \le i. \tag{31}
$$

**A.1.1 Suboptimality of the Non-superposition Configuration ｜ A.1.1 无叠加构型的次优性**

Given its loss, it is natural to ask if the non-superposition configuration is the optimal configuration. To answer this question, we construct the following superposition configuration, which outperforms the non-superposition configuration: among $n$ features, $m+1$ of them are represented. Representation vectors of feature $1$ to feature $m$ form an orthonormal basis, and that of feature $m+1$ forms an antipode with feature $m$ (Elhage et al., 2022). In this configuration, the gain of representing one more feature is

在得到无叠加损失后，一个自然的问题是：无叠加构型是否为最优构型？为回答这一问题，我们构造如下叠加构型，其性能优于无叠加构型：在 $n$ 个特征中表征 $m+1$ 个特征，使特征 $1$ 至特征 $m$ 的表征向量构成一组标准正交基，而特征 $m+1$ 的表征向量与特征 $m$ 互为对跖向量（antipode，即方向相反；Elhage et al., 2022）。在这一构型下，多表征一个特征带来的收益（损失减少量）为

$$
-p_{m+1}^2 \bar{v}^2 + p_{m+1}(\bar{v}^2 + \sigma_v^2), \tag{32}
$$

while the increasing loss is

而由此增加的损失为

$$
p_{m,m+1} \mathbb{E}_{v_m, v_{m+1}} \left( ([v_m - v_{m+1}]_+ - v_m)^2 + ([v_{m+1} - v_m]_+ - v_{m+1})^2 \right), \tag{33}
$$

where $p_{m,m+1}$ is the probability that both feature $m$ and $m+1$ fire.

其中 $p_{m,m+1}$ 是特征 $m$ 与特征 $m+1$ 同时激活的概率。

For the case we consider in the main text, the features are independent with small firing probability $\bar{E}/n \ll 1$, the gain is of order $\bar{E}/n$ while the increasing loss is of order $\bar{E}^2/n^2$. Therefore, the non-superposition configuration is always suboptimal.

对于我们在正文中所考虑的情形，各特征相互独立且激活概率很小（$\bar{E}/n \ll 1$），上述收益为 $\bar{E}/n$ 量级，而增加的损失仅为 $\bar{E}^2/n^2$ 量级。因此，无叠加构型总是次优的。

#### A.2 Equal-Norm Frame and Random Projection Approximation for Uniform Features ｜ A.2 均匀特征的等范数框架与随机投影近似

In this section, we use the random projection approximation to estimate the loss for uniform features. By "uniform", we mean all features are exchangeable. They do not need to be independent. Based on the symmetry of features, we consider the representation configuration called equal-norm frame, where all $\boldsymbol{w}_i$ in the weight matrix $\boldsymbol{W}$ have equal norm $s$. This acts as an ideal full representation, as the participation ratio $r$ defined in Eq. (5) is precisely $n$. Furthermore, we let $b_i = b$ to be equal for all features as well.

在本节中，我们使用随机投影近似来估计均匀特征的损失。所谓“均匀”，是指所有特征具有可交换性（exchangeable），但它们不必相互独立。基于特征的对称性，我们考虑称为等范数框架（equal-norm frame）的表征构型，其中权重矩阵 $\boldsymbol{W}$ 中所有向量 $\boldsymbol{w}_i$ 具有相同的范数 $s$。这相当于一种理想的完整表征，因为由式 (5) 定义的参与率 $r$ 恰好等于 $n$。此外，我们同样令所有特征的偏置相等，即 $b_i = b$。

Firstly, we assume that there are precisely $E$ active features in each input, instead of a random number. In this case, the equal-norm loss is

首先，我们假设每个输入中恰好有 $E$ 个活跃特征，而不是随机数量。在此情形下，等范数损失为

$$
\begin{align}
\mathcal{L}_{\mathrm{EN}}(E, m, n; s, b) &= \frac{1}{n} \mathbb{E}_{\boldsymbol{x}} \|[\boldsymbol{W}^T \boldsymbol{W}\boldsymbol{x} + \boldsymbol{b}]_+ - \boldsymbol{x}\|^2 \tag{34} \\
&= \frac{1}{n \binom{n}{E}} \sum_{a_1, \dots, a_E} \int \mathcal{D}v_{a_1} \mathcal{D}v_{a_2} \dots \mathcal{D}v_{a_E} \sum_{i=1}^n \left\{ \left[ \sum_{j=1}^E (\boldsymbol{W}^T \boldsymbol{W})_{i a_j} v_{a_j} + b_i \right]_+ - x_i \right\}^2 \tag{35} \\
&= \frac{1}{n \binom{n}{E}} \sum_{a_1, \dots, a_E} \int \mathcal{D}v_{a_1} \dots \mathcal{D}v_{a_E} \Biggl\{ \sum_{i=1}^E \left[ \left[ s^2 v_{a_i} + \sum_{j: j \neq i} s^2 c_{a_i a_j} v_{a_j} + b \right]_+ - v_{a_i} \right]^2 \nonumber \\
&\qquad\qquad\qquad\qquad\qquad\qquad\qquad + \sum_{i \notin \{a_k\}} \left[ \sum_{j=1}^E s^2 c_{i a_j} v_{a_j} + b \right]_+^2 \Biggr\}. \tag{36}
\end{align}
$$

The summation $\sum_{a_1, \dots, a_E}$ runs over all combinations of $E$ different active features among $n$, and

其中求和 $\sum_{a_1, \dots, a_E}$ 遍历从 $n$ 个特征中选取 $E$ 个不同活跃特征的所有组合，而

$$
c_{ij} \equiv \frac{\boldsymbol{w}_i \cdot \boldsymbol{w}_j}{s^2} \tag{37}
$$

are shorthands of cosine similarities of representation vectors. $\mathcal{D}v$ indicates integration is weighted by the probability density. The total loss is divided into two parts, one of which is the contribution of all active features, and the other is that of all inactive features. We denote them by $\mathcal{L}_A$ and $\mathcal{L}_I$ respectively. The crosstalk noises in each part are $\sum_{j: j \neq i} s^2 c_{a_i a_j} v_{a_j}$ and $\sum_{j=1}^E s^2 c_{i a_j} v_{a_j}$ respectively.

是表征向量余弦相似度的简写。$\mathcal{D}v$ 表示积分按概率密度加权。总损失分为两部分：一部分是所有活跃特征的贡献，另一部分是所有非活跃特征的贡献，我们分别将其记为 $\mathcal{L}_A$ 和 $\mathcal{L}_I$。两部分中的串扰噪声（crosstalk noise）分别为 $\sum_{j: j \neq i} s^2 c_{a_i a_j} v_{a_j}$ 和 $\sum_{j=1}^E s^2 c_{i a_j} v_{a_j}$。

We take the limit $1 \ll E$. By using mean field approximation, crosstalk noises can be regarded as independent random variables drawn from one distribution:

我们取极限 $1 \ll E$。利用平均场近似，串扰噪声可视为从同一分布中抽取的独立随机变量：

$$
\begin{align}
\sum_{j: j \neq i} s^2 c_{a_i a_j} v_{a_j} &\approx s^2 \eta, \quad \sum_{j=1}^E s^2 c_{i a_j} v_{a_j} \approx s^2 \eta, \tag{38} \\
\eta &= \sum_{i=1}^E c_{(i)} v_{(i)}. \tag{39}
\end{align}
$$

Under the mean field approximation, Eq. (36) becomes

在平均场近似下，式 (36) 变为

$$
\begin{align}
\mathcal{L}_{\mathrm{EN}}(E, m, n; s, b) &\approx \frac{1}{n \binom{n}{E}} \sum_{a_1, \dots, a_E} \int \mathcal{D}v_{a_1} \dots \mathcal{D}v_{a_E} \mathcal{D}\eta \Biggl\{ \sum_{i=1}^E \left[ [s^2 v_{a_i} + s^2 \eta + b]_+ - v_{a_i} \right]^2 \nonumber \\
&\qquad\qquad\qquad\qquad\qquad\qquad\qquad + \sum_{i \notin \{a_k\}} [s^2 \eta + b]_+^2 \Biggr\} \tag{40} \\
&= \frac{1}{n} \left\{ E \int \mathcal{D}v \mathcal{D}\eta \left[ [s^2 v + s^2 \eta + b]_+ - v \right]^2 + (n - E) \int \mathcal{D}\eta \, [s^2 \eta + b]_+^2 \right\} \tag{41} \\
&= \frac{E}{n} \mathcal{L}_A + \frac{n - E}{n} \mathcal{L}_I. \tag{42}
\end{align}
$$

In order to calculate the loss, we need to know the distribution of $c_{ij}|_{i \neq j}$, which is analytically intractable for the trained frame. To proceed, we use Gaussian distribution to approximate $\mathcal{D}_\eta$. The mean value of $\eta$ cannot contribute to the loss, since we can always replace $b$ by $b - s^2 \langle \eta \rangle$ to cancel its effect. Therefore, we simply let $\langle \eta \rangle = 0$. (This is also approximately true in the experiment. The typical experimental result is $\langle c_{ij}|_{i \neq j} \rangle$ reaches the lower bound $-\frac{1}{n-1}$, which is far less than $\frac{1}{m}$ in the limit $m \ll n$. Consequently, $\langle \eta \rangle$ is also very small compared with the standard deviation $\sigma_\eta$. See Sec. C.1.3.) And

为了计算损失，我们需要知道 $c_{ij}|_{i \neq j}$ 的分布，但这对于训练得到的框架在解析上是难以处理的。为继续推进，我们使用高斯分布来近似 $\mathcal{D}_\eta$。$\eta$ 的均值不会对损失产生贡献，因为我们总可以将 $b$ 替换为 $b - s^2 \langle \eta \rangle$ 来抵消其影响。因此，我们直接令 $\langle \eta \rangle = 0$。（这在实验中也近似成立。典型的实验结果是 $\langle c_{ij}|_{i \neq j} \rangle$ 达到下界 $-\frac{1}{n-1}$，在 $m \ll n$ 极限下远小于 $\frac{1}{m}$。因此，与标准差 $\sigma_\eta$ 相比，$\langle \eta \rangle$ 也非常小。参见第 C.1.3 节。）并且

$$
\begin{align}
\sigma_\eta^2 &= E \sigma_c^2 (\bar{v}^2 + \sigma_v^2) \tag{43} \\
&\ge E (\bar{v}^2 + \sigma_v^2) \frac{n - m}{m(n - 1)}, \tag{44}
\end{align}
$$

where $\sigma_c^2$ is the variance of $c_{ij}|_{i \neq j}$, which has a lower bound

其中 $\sigma_c^2$ 是 $c_{ij}|_{i \neq j}$ 的方差，其具有下界

$$
\sigma_c^2 \ge \frac{n - m}{m(n - 1)} \tag{45}
$$

when $\langle c_{ij}|_{i \neq j} \rangle$ is ignored. This lower bound is achieved when representation vectors form a tight frame. If the distribution of $\eta$ is confined to be Gaussian, the minimal loss is achieved when the variance is minimal, so we let $\sigma_\eta^2$ be its lower bound. Therefore, we have approximation (10):

（当忽略 $\langle c_{ij}|_{i \neq j} \rangle$ 时）。当表征向量构成紧框架（tight frame）时，该下界得以达到。若将 $\eta$ 的分布限制为高斯分布，则在方差最小时损失取得最小值，因此我们令 $\sigma_\eta^2$ 取其下界。由此得到近似式 (10)：

$$
\eta \sim \mathcal{N}\left(0, E(\bar{v}^2 + \sigma_v^2) \frac{n - m}{m(n - 1)}\right). \tag{46}
$$

In other words, we assume that the trained representation approximately achieves a tight frame. With Eq. (46), $\mathcal{L}_I$ can be further written as

换言之，我们假设训练得到的表征近似达到一个紧框架。结合式 (46)，$\mathcal{L}_I$ 可进一步写为

$$
\mathcal{L}_I = F\left(-\frac{b}{\sqrt{2 s^4 \sigma_\eta^2}}\right) s^4 \sigma_\eta^2, \tag{47}
$$

where

其中

$$
F(\beta) \equiv \frac{2\beta^2 + 1}{2}(1 - \operatorname{erf}\beta) - \frac{\beta}{\sqrt{\pi}} \exp(-\beta^2). \tag{48}
$$

Eq. (41) and Eq. (46) give a complete estimation of the loss of the equal-norm frame.

式 (41) 与式 (46) 给出了等范数框架损失的完整估计。

In the limit $m \ll n$, the Gaussian approximation can also be interpreted as using random projection frame to approximate the trained optimal equal-norm frame. This is because in this limit,

在 $m \ll n$ 极限下，这一高斯近似也可以解释为使用随机投影框架来近似训练得到的最优等范数框架。这是因为在该极限下，

$$
\sigma_\eta^2 = E(\bar{v}^2 + \sigma_v^2) \frac{n - m}{m(n - 1)} \approx \frac{E}{m}(\bar{v}^2 + \sigma_v^2). \tag{49}
$$

The Gaussian distribution with variance (49) is the distribution of $c_{ij}|_{i \neq j}$ in the random projection frame (this is also verified experimentally.) So we call mean field + Gaussian approximation **random projection (RP) approximation.**

方差为式 (49) 的高斯分布正是随机投影框架中 $c_{ij}|_{i \neq j}$ 的分布（这一点也得到了实验验证）。因此，我们将“平均场 + 高斯近似”称为**随机投影（RP）近似**。

In most cases, the number of active features in an input is not fixed. For example, in the setup of uniform independent features used in Sec. 3.1 and 3.2, the probability that $E$ active features occur is

在大多数情况下，一个输入中的活跃特征数量并非固定不变。例如，在第 3.1 节和第 3.2 节所使用的均匀独立特征设定下，恰好出现 $E$ 个活跃特征的概率为

$$
p_E = \binom{n}{E} (\bar{E}/n)^E (1 - \bar{E}/n)^{n-E}. \tag{50}
$$

With variable $E$, the random projection approximation loss is simply the weighted average of losses:

当 $E$ 可变时，随机投影近似损失即为各对应损失的加权平均：

$$
\begin{align}
\mathcal{L}_{\mathrm{RP}}(\{p_E\}, m, n) &= \min_{s, b} \sum_{E=0}^\infty p_E \Biggl\{ \frac{n - E}{n} F\left(-\frac{b}{\sqrt{2 s^4 \sigma_\eta^2(E)}}\right) s^4 \sigma_\eta^2(E) \nonumber \\
&\qquad\qquad\qquad + \frac{E}{n} \mathbb{E}_{v, \eta(E)} \left[ [s^2 v + s^2 \eta + b]_+ - v \right]^2 \Biggr\}. \tag{51}
\end{align}
$$

Eq. (51) is used numerically to estimate equal-norm frame loss without training. Since $\{p_E\}$ is determined by $\bar{E}$ for uniform independent features, we write $\bar{E}$ in that case.

式 (51) 用于在不进行训练的情况下数值估计等范数框架的损失。由于对于均匀独立特征而言 $\{p_E\}$ 完全由 $\bar{E}$ 决定，在该情形下我们直接记作 $\bar{E}$。

#### A.3 Estimating Partial Representation Loss with Partial RP Approximation ｜ A.3 用部分随机投影（Partial RP）近似估计部分表征损失

In this section, we still consider uniform features. Based on the experimental result in Sec. 3.1, the partial representation is modeled as a partial equal-norm frame: $r$ features are represented by an equal-norm frame, and other $n - r$ features are just not represented, with $s_i = 0$. Under this approximation, configurations with $r < m$ always have higher loss than that with $r = m$, hence we confine $r \in [m, n]$. The loss can be written as Eq. (6):

在本节中，我们仍考虑均匀特征。基于第 3.1 节的实验结果，我们将部分表征建模为部分等范数框架：其中 $r$ 个特征由一个等范数框架表征，其余 $n - r$ 个特征则完全不被表征，即 $s_i = 0$。在这一近似下，$r < m$ 的构型总是比 $r = m$ 的构型具有更高的损失，因此我们将范围限定在 $r \in [m, n]$。损失可如式 (6) 写作：

$$
\mathcal{L}(\{p_E\}, m, n; r) = \frac{r}{n} \mathcal{L}_{\mathrm{rep}} + \frac{n - r}{n} \mathcal{L}_{\mathrm{unrep}}, \tag{52}
$$

where $\mathcal{L}_{\mathrm{rep}}$ is the loss contributed by represented features, and $\mathcal{L}_{\mathrm{unrep}}$ is that from features not represented. As in Sec. A.2, we use RP approximation (51) to estimate $\mathcal{L}_{\mathrm{rep}}$:

其中 $\mathcal{L}_{\mathrm{rep}}$ 是由被表征特征贡献的损失，$\mathcal{L}_{\mathrm{unrep}}$ 是由未被表征特征贡献的损失。与第 A.2 节相同，我们使用随机投影近似式 (51) 来估计 $\mathcal{L}_{\mathrm{rep}}$：

$$
\mathcal{L}_{\mathrm{rep}} = \mathcal{L}_{\mathrm{RP}}\left(\{p_{E_r}\}, m, r\right), \tag{53}
$$

where $p_{E_r}$ is the probability of $E_r$ active features occurs among $r$ represented features. Eq. (53) is just Eq. (11) in the main text. For uniform independent features,

其中 $p_{E_r}$ 是在 $r$ 个被表征特征中出现 $E_r$ 个活跃特征的概率。式 (53) 即为正文中的式 (11)。对于均匀独立特征，

$$
p_{E_r} = \binom{r}{E_r} (\bar{E}/n)^{E_r} (1 - \bar{E}/n)^{r - E_r}; \tag{54}
$$

for general uniform features,

对于一般的均匀特征，

$$
p_{E_r} = \sum_{E = E_r}^n p_E \binom{r}{E_r} \binom{n - r}{E - E_r} \Big/ \binom{n}{E}, \tag{55}
$$

where $E$ is the total number of active features among all $n$ features.

其中 $E$ 是全部 $n$ 个特征中活跃特征的总数。

$\mathcal{L}_{\mathrm{unrep}}$ can be written out as in Sec. A.1. Still, we assume last $(n - r)$ features are unrepresented:

$\mathcal{L}_{\mathrm{unrep}}$ 可以仿照第 A.1 节写出。我们同样假设最后 $(n - r)$ 个特征未被表征：

$$
\begin{align}
\mathcal{L}_{\mathrm{unrep}} &= \frac{1}{n - r} \mathbb{E}_{\boldsymbol{x}} \sum_{i=r+1}^n (y_i - x_i)^2 \tag{56} \\
&= \frac{1}{n - r} \int \mathcal{D}v_{r+1} \dots \mathcal{D}v_n \sum_{\boldsymbol{u}} p(\boldsymbol{u}) \sum_{i=r+1}^n ([b_i]_+ - u_i v_i)^2 \tag{57} \\
&= \frac{1}{n - r} \sum_{i=r+1}^n \int \mathcal{D}v_i \left(p_i([b_i]_+ - v_i)^2 + (1 - p_i)[b_i]_+^2\right) \tag{58} \\
&= \frac{1}{n - r} \sum_{i=r+1}^n \left([b_i]_+^2 - 2p_i[b_i]_+\bar{v} + p_i(\bar{v}^2 + \sigma_v^2)\right) \tag{59} \\
&\ge \frac{1}{n - r} \sum_{i=r+1}^n \left(-p_i^2 \bar{v}^2 + p_i(\bar{v}^2 + \sigma_v^2)\right), \tag{60}
\end{align}
$$

where the marginal firing probabilities $p_i$ are defined in Eq. (27). The minimum is achieved with $b_i = p_i \bar{v} = \bar{E}\bar{v}/n$ for $r + 1 \le i$. In trained models, the biases of unrepresented features typically settle at negative values rather than at the optimum $p_i \bar{v}$, which is because for $b_i < 0$ the output is zero and the gradient on $b_i$ vanishes, while the resulting excess loss $p_i^2 \bar{v}^2$ is negligible.

其中边际激活概率 $p_i$ 由式 (27) 定义。当 $b_i = p_i \bar{v} = \bar{E}\bar{v}/n$（对 $r + 1 \le i$）时达到最小值。在训练好的模型中，未被表征特征的偏置通常会停留在负值而非最优点 $p_i \bar{v}$，这是因为当 $b_i < 0$ 时输出为零、关于 $b_i$ 的梯度消失，而由此产生的额外损失 $p_i^2 \bar{v}^2$ 微乎其微。

Plugging Eq. (53) and (60) into Eq. (52), we obtain the **partial RP approximation**

将式 (53) 与式 (60) 代入式 (52)，我们得到**部分随机投影（Partial RP）近似**：

$$
\mathcal{L}_{\mathrm{pRP}}(\{p_E\}, m, n; r) = \frac{r}{n} \mathcal{L}_{\mathrm{RP}}\left(\{p_{E_r}\}, m, r\right) + \frac{n - r}{n} \left(-\frac{\bar{E}^2}{n^2} \bar{v}^2 + \frac{\bar{E}}{n}(\bar{v}^2 + \sigma_v^2)\right). \tag{61}
$$

Since in Eq. (61), $r$ is not given but obtained in optimization, it can be used to calculate the transition point from partial representation to full representation. Following Eq. (12),

由于在式 (61) 中 $r$ 并非预先给定，而是通过优化求得，因此该式可用于计算从部分表征到完整表征的相变点。仿照式 (12)，有

$$
\begin{align}
\mathcal{L}_{\mathrm{pRP}}(\{p_E\}, m, n) &= \min_r \mathcal{L}_{\mathrm{pRP}}(\{p_E\}, m, n; r), \tag{62} \\
r_{\mathrm{opt}}(\{p_E\}, m, n) &= \arg\min_r \mathcal{L}(\{p_E\}, m, n; r). \tag{63}
\end{align}
$$

The transition point $m^*$ is defined as

相变点 $m^*$ 定义为

$$
m^* \equiv \inf_m \{m : r_{\mathrm{opt}}(\{p_E\}, m, n) = n\}. \tag{64}
$$

#### A.4 Asymptotic Behaviors of Partial RP Approximation ｜ A.4 部分随机投影（Partial RP）近似的渐近行为

In this section, we analyse the asymptotic behaviors of partial RP approximation (62) in different limits.

本节分析部分随机投影（Partial RP）近似 (62) 在不同极限下的渐近行为。

**A.4.1 Large Width Limit:** $1 \ll \bar{E} \ll m < n$ **｜ A.4.1 大宽度极限：**$1 \ll \bar{E} \ll m < n$

In this limit, typical crosstalk noise $\sigma_\eta^2 \sim \frac{\bar{E}r}{mn}\frac{r-m}{r-1}(\bar{v}^2 + \sigma_v^2) \ll 1$. As a result, the bias to cancel the crosstalk noise on inactive represented features can also be small, typically $b \sim -\sqrt{\sigma_\eta^2}$, and to recover active represented features, the norm $s$ needs to be approximately $1$. Therefore, active represented features are nearly not affected by ReLU, and in Eq. (51)

在此极限下，典型的串扰噪声满足 $\sigma_\eta^2 \sim \frac{\bar{E}r}{mn}\frac{r-m}{r-1}(\bar{v}^2 + \sigma_v^2) \ll 1$。因此，用于抵消未激活表征特征上串扰噪声的偏置也可以很小，典型量级为 $b \sim -\sqrt{\sigma_\eta^2}$；而为了恢复激活的表征特征，范数 $s$ 需要近似等于 $1$。由此，激活的表征特征几乎不受 ReLU 的影响，于是在式 (51) 中有

$$
\begin{align}
\mathbb{E}_{v,\eta(E)} \left[ [s^2 v + s^2 \eta + b]_+ - v \right]^2 &\approx \mathbb{E}_{v,\eta(E)} \left( s^2 v + s^2 \eta + b - v \right)^2 \tag{65} \\
&= (s^2 - 1)^2 \sigma_v^2 + [(s^2 - 1)\bar{v} + b]^2 + s^4 \sigma_\eta^2. \tag{66}
\end{align}
$$

Based on the observation, we use the following ansatz for optimal $b$ and $s$:

基于这一观察，我们对最优的 $b$ 和 $s$ 采用如下拟设（ansatz）：

$$
b = -\beta \sigma_\eta(\bar{E}) + O(\sigma_\eta^2(\bar{E})), \tag{67}
$$

$$
s = 1 + \Delta s \sigma_\eta(\bar{E}) + O(\sigma_\eta^2(\bar{E})). \tag{68}
$$

Under this ansatz, the represented loss becomes

在该拟设下，表征损失变为

$$
\begin{aligned}
\mathcal{L}_{\mathrm{rep}} &= \mathcal{L}_{\mathrm{RP}}(\{p_{E_r}\}, m, r) \\
&\approx \sum_{E_r} p_{E_r} \left\{ F\left( \frac{\beta \sigma_\eta(\bar{E})}{\sqrt{2}\sigma_\eta(E_r)} \right) \frac{\sigma_\eta^2(E_r)}{\sigma_\eta^2(\bar{E})} + \frac{E_r}{r} \left[ 4\Delta s^2 \sigma_v^2 + (2\Delta s \bar{v} - \beta)^2 + \frac{\sigma_\eta^2(E_r)}{\sigma_\eta^2(\bar{E})} \right] \right\} \sigma_\eta^2(\bar{E}) \\
&= \sum_{E_r} p_{E_r} \left\{ F\left( \frac{\beta}{\sqrt{2}} \sqrt{\bar{E}/E_r} \right) \frac{E_r}{\bar{E}} + \frac{E_r}{r} \left[ 4\Delta s^2 \sigma_v^2 + (2\Delta s \bar{v} - \beta)^2 + \frac{E_r}{\bar{E}} \right] \right\} \sigma_\eta^2(\bar{E}) \\
&= \sum_{E_r} p_{E_r} F\left( \frac{\beta}{\sqrt{2}} \sqrt{\bar{E}/E_r} \right) \frac{E_r}{\bar{E}} \sigma_\eta^2(\bar{E}) + \frac{\bar{E}}{n} \left[ 4\Delta s^2 \sigma_v^2 + (2\Delta s \bar{v} - \beta)^2 + \frac{r}{n} + \frac{r \sigma_{E_r}^2}{n \bar{E}_r^2} \right] \sigma_\eta^2(\bar{E})
\end{aligned} \tag{69}
$$

to the leading order. Here we also use $E_r / r \sim \bar{E}/n \ll 1$, and rewrite $\bar{E}_r$ as $\bar{E}r/n$ based on Eq. (55). Eq. (69) is quadratic in $\Delta s$, so we can analytically optimize it:

（保留至主导阶）。这里我们还利用了 $E_r / r \sim \bar{E}/n \ll 1$，并根据式 (55) 将 $\bar{E}_r$ 改写为 $\bar{E}r/n$。式 (69) 是关于 $\Delta s$ 的二次函数，因此可以对其进行解析优化：

$$
\mathcal{L}_{\mathrm{rep}} = \sum_{E_r} p_{E_r} F\left( \frac{\beta}{\sqrt{2}} \sqrt{\bar{E}/E_r} \right) \frac{E_r}{\bar{E}} \sigma_\eta^2(\bar{E}) + \frac{\bar{E}}{n} \left[ \frac{\beta^2 \sigma_v^2}{\sigma_v^2 + \bar{v}^2} + \frac{r}{n} + \frac{r \sigma_{E_r}^2}{n \bar{E}_r^2} \right] \sigma_\eta^2(\bar{E}), \tag{70}
$$

with

其中

$$
\Delta s_{\mathrm{opt}} = \frac{\beta \bar{v}}{2(\sigma_v^2 + \bar{v}^2)}. \tag{71}
$$

The parameter $\beta$ can be optimized numerically. The auxiliary function $F$ decays exponentially (Fig. 8), hence the first term in Eq. (70) is of the same order of the second term at optimal $\beta$, even though $\bar{E} \ll n$. Intuitively, the ReLU + bias nonlinearity can filter most of crosstalk noise on inactive represented features. Therefore, at optimum, $\mathcal{L}_{\mathrm{rep}} \sim \frac{\bar{E}}{n}\sigma_\eta^2(\bar{E})$, which is far less than $\mathcal{L}_{\mathrm{unrep}} \sim \frac{\bar{E}}{n}$ in Eq. (60). In this limit $1 \ll \bar{E} \ll m < n$, all features are represented at optimum, i.e., $r_{\mathrm{opt}} = n$. The total loss to the leading order of $\bar{E}/m$ is

参数 $\beta$ 可以通过数值方法优化。辅助函数 $F$ 呈指数衰减（图 8），因此尽管 $\bar{E} \ll n$，在最优 $\beta$ 处式 (70) 的第一项仍与第二项同阶。直观而言，ReLU 与偏置组成的非线性能够滤除未激活表征特征上的大部分串扰噪声。因此，在最优点处有 $\mathcal{L}_{\mathrm{rep}} \sim \frac{\bar{E}}{n}\sigma_\eta^2(\bar{E})$，远小于式 (60) 中的 $\mathcal{L}_{\mathrm{unrep}} \sim \frac{\bar{E}}{n}$。在 $1 \ll \bar{E} \ll m < n$ 这一极限下，最优配置会表征全部特征，即 $r_{\mathrm{opt}} = n$。按 $\bar{E}/m$ 保留至主导阶，总损失为

$$
\mathcal{L}_{\mathrm{pRP}}(\{p_E\}, m, n) = \min_{\beta} \left\{ \sum_E p_E F\left( \frac{\beta}{\sqrt{2}} \sqrt{\bar{E}/E} \right) \frac{E}{\bar{E}} + \frac{\bar{E}}{n} \left[ \frac{\beta^2 \sigma_v^2}{\sigma_v^2 + \bar{v}^2} + 1 + \frac{\sigma_E^2}{\bar{E}^2} \right] \right\} \sigma_\eta^2(\bar{E}). \tag{72}
$$

Eq. (72) shows that in this limit, the partial RP loss $\mathcal{L}_{\mathrm{pRP}}$ is proportional to $\sigma_\eta^2(\bar{E})$. If we further apply the limit $m \ll n$,

式 (72) 表明，在此极限下，部分随机投影（Partial RP）损失 $\mathcal{L}_{\mathrm{pRP}}$ 正比于 $\sigma_\eta^2(\bar{E})$。若进一步取极限 $m \ll n$，则有

$$
\mathcal{L}_{\mathrm{pRP}}(\{p_E\}, m, n) \propto \sigma_\eta^2(\bar{E}) \propto \frac{1}{m}. \tag{73}
$$

Furthermore, we consider the limit $\sigma_E \ll \bar{E}$ for simplicity, which works for uniform independent features in the limit $1 \ll \bar{E}$, as $\sigma_E = \sqrt{\bar{E}(1 - \bar{E}/n)} \ll \bar{E}$. Because of the highly peaked distribution of $E$, Eq. (72) can be approximated as

此外，为简便起见，我们进一步考虑 $\sigma_E \ll \bar{E}$ 的极限；对于均匀独立特征而言，只要满足 $1 \ll \bar{E}$，该条件便成立，因为 $\sigma_E = \sqrt{\bar{E}(1 - \bar{E}/n)} \ll \bar{E}$。由于 $E$ 的分布高度集中，式 (72) 可近似为

$$
\mathcal{L}_{\mathrm{pRP}}(\{p_E\}, m, n) = \min_{\beta} \left\{ F\left( \frac{\beta}{\sqrt{2}} \right) + \frac{\bar{E}}{n} \left[ \frac{\beta^2 \sigma_v^2}{\sigma_v^2 + \bar{v}^2} + 1 \right] \right\} \sigma_\eta^2(\bar{E}). \tag{74}
$$

The optimal $\beta$ is achieved when

最优的 $\beta$ 在满足以下条件时取得：

$$
\frac{1}{\sqrt{2}} F'(\beta/\sqrt{2}) + \frac{\bar{E}}{n} \frac{2\sigma_v^2 \beta}{\sigma_v^2 + \bar{v}^2} = 0. \tag{75}
$$

The optimal $\beta$ grows with $n/\bar{E}$. In the large $\beta$ limit, the following asymptotic equation holds true (Fig. 8):

最优的 $\beta$ 随 $n/\bar{E}$ 的增大而增大。在大 $\beta$ 极限下，如下渐近关系成立（图 8）：

$$
F(x) = F_{\mathrm{asym}}(x) \equiv \frac{e^{-x^2}}{2\sqrt{\pi} x^3} \quad \text{as } x \to \infty. \tag{76}
$$

The asymptotic solution of Eq. (75) is

式 (75) 的渐近解为

$$
\beta = \sqrt{2 \log \frac{n}{\bar{E}}}. \tag{77}
$$

The asymptotic expression of $\mathcal{L}_{\mathrm{pRP}}$ becomes

由此，$\mathcal{L}_{\mathrm{pRP}}$ 的渐近表达式为

$$
\mathcal{L}_{\mathrm{pRP}} = 2\sigma_v^2 \frac{\bar{E}^2}{nm} \frac{n-m}{n-1} \log \frac{n}{\bar{E}}. \tag{78}
$$

In the limit $1 \ll \bar{E} \ll m \ll n$, this expression degenerates to Eq. (14):

在 $1 \ll \bar{E} \ll m \ll n$ 的极限下，该表达式退化为式 (14)：

$$
\mathcal{L}_{\mathrm{pRP}} = \frac{2\sigma_v^2 \bar{E}^2}{nm} \log \frac{n}{\bar{E}}. \tag{79}
$$

For partial representation configurations, the derivation of Eq. (78) holds true for represented features in the limit $1 \ll r\bar{E}/n \ll m < r$ and $\sigma_{E_r} \ll \bar{E}_r = r\bar{E}/n$, and the approximate $\mathcal{L}_{\mathrm{rep}}$ is

对于部分表征配置，在极限 $1 \ll r\bar{E}/n \ll m < r$ 且 $\sigma_{E_r} \ll \bar{E}_r = r\bar{E}/n$ 下，式 (78) 的推导对被表征特征同样成立，近似的表征损失 $\mathcal{L}_{\mathrm{rep}}$ 为

$$
\mathcal{L}_{\mathrm{rep}} = 2\sigma_v^2 \frac{\bar{E}^2 r}{n^2 m} \frac{r-m}{r-1} \log \frac{n}{\bar{E}}. \tag{80}
$$

If we further assume $m \ll r$,

若进一步假设 $m \ll r$，则有

$$
\mathcal{L}_{\mathrm{rep}} = \frac{2\sigma_v^2 \bar{E}^2 r}{n^2 m} \log \frac{n}{\bar{E}}. \tag{81}
$$

**Figure 8:** Auxiliary function $F(x)$ and $F_{\mathrm{asym}}(x)$.

**图 8：** 辅助函数 $F(x)$ 与渐近形式 $F_{\mathrm{asym}}(x)$。

Based on Eq. (81), we can estimate the critical width $m^*$. By plugging Eq. (81) in Eq. (61), the partial RP loss can be written as

基于式 (81)，我们可以估计临界宽度 $m^*$。将式 (81) 代入式 (61)，部分随机投影（Partial RP）损失可写为

$$
\mathcal{L}_{\mathrm{pRP}}(\bar{E}, m, n; r) = \frac{2\sigma_v^2 r}{n} \frac{\bar{E}^2 r}{n^2 m} \log \frac{n}{\bar{E}} + \frac{n-r}{n} \frac{\bar{E}}{n} (\bar{v}^2 + \sigma_v^2). \tag{82}
$$

According to Eq. (82), the optimal $r$ is

由式 (82) 可得，最优的 $r$ 为

$$
r_{\mathrm{opt}} = \min \left( \frac{mn(\bar{v}^2 + \sigma_v^2)}{4\bar{E}\sigma_v^2 \log \frac{n}{\bar{E}}}, n \right). \tag{83}
$$

The optimal $r_{\mathrm{opt}}$ reaches $n$ at $m^*$, hence

最优表征特征数 $r_{\mathrm{opt}}$ 在临界宽度 $m^*$ 处达到 $n$，因此

$$
m^* = \frac{4\sigma_v^2 \bar{E}}{(\bar{v}^2 + \sigma_v^2)} \log \frac{n}{\bar{E}}. \tag{84}
$$

Note that $m^*$ is twice the width at which representing a feature and sacrificing it cost the same (the heuristic argument in Sec. 3.2). This is because increasing $r$ from $n-1$ to $n$ not only costs $\mathcal{L}_{\mathrm{rep}}$, but also increases the loss of all other represented features, which results in a factor $2$. Eq. (83) also predicts a constant $\frac{r_{\mathrm{opt}}}{m}$ in partial representations, which requires $\log \frac{n}{\bar{E}} \gg 1$ and cannot be implemented in experiment. Also, Eq. (84) cannot capture the trend of $m^*$ at different $\sigma_v$, see Sec. C.1.2.

注意，$m^*$ 是“表征一个特征与放弃该特征代价相等”所对应宽度（即第 3.2 节中的启发式论证）的两倍。这是因为将 $r$ 从 $n-1$ 增加到 $n$ 不仅会引入新特征自身的表征损失 $\mathcal{L}_{\mathrm{rep}}$，还会增加所有其他已被表征特征的损失，从而多出一个因子 $2$。式 (83) 还预测在部分表征中 $\frac{r_{\mathrm{opt}}}{m}$ 为常数，但这要求 $\log \frac{n}{\bar{E}} \gg 1$，在实验中难以实现。此外，式 (84) 无法捕捉不同 $\sigma_v$ 下 $m^*$ 的变化趋势，详见第 C.1.2 节。

**A.4.2 Weak Superposition Limit:** $r - m \ll m$ **｜ A.4.2 弱叠加极限：**$r - m \ll m$

In Sec. A.1.1 we show the non-superposition configuration is suboptimal for uniform independent features with small firing probability. Here we show that the partial RP approximation gives the same result. We maintain the limit condition $1 \ll \bar{E} \ll n$ and $\sigma_E \ll \bar{E}$. For partial RP approximation we additionally require $\bar{E}_r = m\bar{E}/n \gg 1$, i.e., $m \gg n/\bar{E}$. We let

在第 A.1.1 节中，我们证明了对于激活概率较小的均匀独立特征，非叠加配置并非最优。这里我们表明，部分随机投影（Partial RP）近似给出了相同的结论。我们保持极限条件 $1 \ll \bar{E} \ll n$ 与 $\sigma_E \ll \bar{E}$。对于部分随机投影（Partial RP）近似，我们还额外要求 $\bar{E}_r = m\bar{E}/n \gg 1$，即 $m \gg n/\bar{E}$。令

$$
r = m + \Delta r, \quad \text{where } \Delta r \ll m. \tag{85}
$$

The corresponding crosstalk noise variance is

对应的串扰噪声方差为

$$
\sigma_\eta^2(\bar{E}_r) = \frac{\bar{E}r}{n}(\bar{v}^2 + \sigma_v^2) \frac{r-m}{m(r-1)} \approx \frac{\bar{E}\Delta r}{nm}(\bar{v}^2 + \sigma_v^2) \ll 1. \tag{86}
$$

Since typical crosstalk noise is small, derivation similar to Sec. A.4.1 can be applied here. Here we define

由于典型的串扰噪声很小，这里可以应用与第 A.4.1 节类似的推导。此处定义

$$
b = -\beta \sigma_\eta(\bar{E}_r) + \text{h.o.t.}, \tag{87}
$$

$$
s = 1 + \Delta s \sigma_\eta(\bar{E}_r) + \text{h.o.t.} \tag{88}
$$

The represented loss is

表征损失为

$$
\begin{align}
\mathcal{L}_{\mathrm{rep}}(r) &\approx \min_{\beta, \Delta s} \left\{ F(\beta/\sqrt{2}) + \frac{\bar{E}}{n} \left[ 4\Delta s^2 \sigma_v^2 + (2\Delta s \bar{v} - \beta)^2 + 1 \right] \right\} \sigma_\eta^2(\bar{E}_r) \tag{89} \\
&= \min_{\beta} \left\{ F(\beta/\sqrt{2}) + \frac{\bar{E}}{n} \left[ \frac{\beta^2 \sigma_v^2}{\sigma_v^2 + \bar{v}^2} + 1 \right] \right\} \sigma_\eta^2(\bar{E}_r). \tag{90}
\end{align}
$$

As discussed in Sec. A.4.1, the first factor in Eq. (90) is of order $\frac{\bar{E}}{n}$ at optimal $\beta$, hence the loss of representing extra $\Delta r$ features is

如第 A.4.1 节所讨论的，在最优 $\beta$ 处，式 (90) 中的第一个因子为 $\frac{\bar{E}}{n}$ 量级，因此额外表征 $\Delta r$ 个特征所带来的损失代价为

$$
r \mathcal{L}_{\mathrm{rep}}(r) \sim \frac{\bar{E}^2 \Delta r}{n^2}. \tag{91}
$$

On the other hand, the gain of representing extra $\Delta r$ features is

另一方面，额外表征 $\Delta r$ 个特征所带来的收益（损失减少量）为

$$
-\Delta r \mathcal{L}_{\mathrm{unrep}} \approx -\Delta r \frac{\bar{E}}{n}. \tag{92}
$$

The gain is much greater than the loss, which indicates that the non-superposition configuration is never the optimal configuration.

该收益远大于损失代价，这表明非叠加配置绝不可能是最优配置。

**A.4.3 Lowest-Order Correction from the Variability of** $E$ **｜ A.4.3 来自** $E$ **波动性的最低阶修正**

In Sec. A.4.1 and A.4.2, we neglect the effect of variable $E$. Here we derive the lowest-order correction on the partial RP loss of the fluctuation of $E$, in the limit $\sigma_{E_r} \ll \bar{E}_r$. Since $\mathcal{L}_{\mathrm{unrep}}$ is only determined by the marginal firing probabilities $\bar{E}/n$, we only need to correct $\mathcal{L}_{\mathrm{rep}}$. In the limit $1 \ll \bar{E}_r \ll m < r \le n$, with

在第 A.4.1 节和第 A.4.2 节中，我们忽略了 $E$ 变化的影响。这里我们在 $\sigma_{E_r} \ll \bar{E}_r$ 的极限下，推导 $E$ 的涨落对部分随机投影（Partial RP）损失的最低阶修正。由于 $\mathcal{L}_{\mathrm{unrep}}$ 仅由边缘激活概率 $\bar{E}/n$ 决定，我们只需修正 $\mathcal{L}_{\mathrm{rep}}$。在极限 $1 \ll \bar{E}_r \ll m < r \le n$ 下，取

$$
b \approx -\beta \sigma_\eta(\bar{E}_r), \tag{93}
$$

$$
s \approx 1 + \Delta s \sigma_\eta(\bar{E}_r). \tag{94}
$$

we have

我们有

$$
\begin{aligned}
\mathcal{L}_{\mathrm{rep}} &= \mathcal{L}_{\mathrm{RP}}(\{p_{E_r}\}, m, r) \\
&= \min_{\beta} \left\{ \sum_{E_r} p_{E_r} F\left( \frac{\beta}{\sqrt{2}} \sqrt{\frac{\bar{E}_r}{E_r}} \right) \frac{E_r}{\bar{E}_r} + \frac{\bar{E}}{n} \left[ \frac{\beta^2 \sigma_v^2}{\sigma_v^2 + \bar{v}^2} + 1 + \frac{\sigma_{E_r}^2}{\bar{E}_r^2} \right] \right\} \sigma_\eta^2(\bar{E}_r)
\end{aligned} \tag{95}
$$

By expanding $F$ around $\beta/\sqrt{2}$, the represented loss $\mathcal{L}_{\mathrm{rep}}$ can be further simplified as

将 $F$ 在 $\beta/\sqrt{2}$ 附近展开，表征损失 $\mathcal{L}_{\mathrm{rep}}$ 可进一步化简为

$$
\begin{aligned}
\mathcal{L}_{\mathrm{rep}} = \min_{\beta} \Bigg\{ &F\left(\frac{\beta}{\sqrt{2}}\right) - F'\left(\frac{\beta}{\sqrt{2}}\right) \frac{\beta \sigma_{E_r}^2}{8\sqrt{2}\bar{E}_r^2} + F''\left(\frac{\beta}{\sqrt{2}}\right) \frac{\beta^2 \sigma_{E_r}^2}{16\bar{E}_r^2} \\
&+ \frac{\bar{E}}{n} \left[ \frac{\beta^2 \sigma_v^2}{\sigma_v^2 + \bar{v}^2} + 1 + \frac{\sigma_{E_r}^2}{\bar{E}_r^2} \right] \Bigg\} \sigma_\eta^2(\bar{E}_r).
\end{aligned} \tag{96}
$$

Since $F'$ is negative and $F''$ is positive, the correction increases $\mathcal{L}_{\mathrm{rep}}$. The optimal $\beta$ at $\sigma_{E_r}^2 = 0$ is denoted by $\beta_0$,

由于 $F'$ 为负而 $F''$ 为正，该修正项会增大 $\mathcal{L}_{\mathrm{rep}}$。将 $\sigma_{E_r}^2 = 0$ 时的最优 $\beta$ 记为 $\beta_0$，则有

$$
\beta = \beta_0 + \Delta\beta \sigma_{E_r}^2 + O(\sigma_{E_r}^4), \tag{97}
$$

with

其中

$$
\Delta\beta \equiv \frac{F'(\beta_0/\sqrt{2})\frac{1}{8\sqrt{2}} - F''(\beta_0/\sqrt{2})\frac{\beta_0}{16} + F'''(\beta_0/\sqrt{2})\frac{\beta_0^3}{16\sqrt{2}}}{\frac{1}{2} F''(\beta_0/\sqrt{2}) + \frac{2\bar{E}}{n}\frac{\sigma_v^2}{\sigma_v^2 + \bar{v}^2}} \frac{1}{\bar{E}_r^2}. \tag{98}
$$

Plugging Eq. (97) into Eq. (96), the loss $\mathcal{L}_{\mathrm{rep}}$ grows linearly with $\sigma_E^2$ to the lowest order. Therefore, we expect $m^*$ to increase with $\sigma_E^2$, as increased $\mathcal{L}_{\mathrm{rep}}$ requires larger width to outperform $\mathcal{L}_{\mathrm{unrep}}$.

将式 (97) 代入式 (96) 可知，在最低阶近似下，表征损失 $\mathcal{L}_{\mathrm{rep}}$ 随 $\sigma_E^2$ 线性增长。因此，我们预期临界宽度 $m^*$ 会随 $\sigma_E^2$ 的增大而增大，因为增大的 $\mathcal{L}_{\mathrm{rep}}$ 需要更大的宽度才能优于 $\mathcal{L}_{\mathrm{unrep}}$。

#### A.5 Perturbation Analysis for Independent Features with Unequal Firing Probabilities ｜ A.5 具有不等激活概率的独立特征的微扰分析

In this section, we consider the independent features with weakly non-uniform firing probabilities:

在本节中，我们考虑具有弱非均匀激活概率的独立特征：

$$
p_i = p_0 + \delta p_i, \quad \text{for } i = 1, \dots, n, \tag{99}
$$

where $p_0$ is the mean firing probability, and the deviation $\delta p_i$ is far less than $p_0$. Since the non-uniformity is weak, we can treat its effect perturbatively. In Sec. A.5.1, we introduce the leverage score, which we use to quantify the space each feature occupies. Then in Sec. A.5.2, we derive the lowest-order perturbative correction to the partial RP approximation.

其中 $p_0$ 是平均激活概率，且偏差 $\delta p_i$ 远小于 $p_0$。由于非均匀性较弱，我们可以通过微扰方法来处理其影响。在 A.5.1 节中，我们引入杠杆分数（leverage score），用于量化每个特征所占据的空间。随后在 A.5.2 节中，我们推导出部分随机投影（Partial RP）近似的最低阶微扰修正。

**A.5.1 The Leverage Score as an Effective Dimensionality ｜ A.5.1 作为有效维度的杠杆分数**

We define the leverage score for represented feature and set the leverage score of zero vectors to be $0$ by convention. For simplicity, here we assume all features are represented. Let $\tilde{\boldsymbol{W}}$ be the normalized frame

我们为被表征的特征定义杠杆分数，并按惯例将零向量的杠杆分数设为 $0$。为简单起见，这里我们假设所有特征都被表征。令 $\tilde{\boldsymbol{W}}$ 为归一化框架：

$$
\tilde{\boldsymbol{W}} = \left(\frac{\boldsymbol{w}_1}{s_1} \ \frac{\boldsymbol{w}_2}{s_2} \ \dots \ \frac{\boldsymbol{w}_n}{s_n}\right). \tag{100}
$$

As in Eq. (17), the leverage score $h_i$ of feature $i$ is defined as

如式 (17) 所示，特征 $i$ 的杠杆分数 $h_i$ 定义为

$$
h_i \equiv \frac{1}{s_i^2} \boldsymbol{w}_i^T (\tilde{\boldsymbol{W}}\tilde{\boldsymbol{W}}^T)^+ \boldsymbol{w}_i. \tag{101}
$$

In Eq. (101) the operator $(\cdot)^+$ indicates the Moore-Penrose inverse; when $\tilde{\boldsymbol{W}}\tilde{\boldsymbol{W}}^T$ is invertible, it is simply the inverse as in Eq. (17). The leverage score can be interpreted as an effective dimensionality that a feature occupies. It possesses the following properties:

- Normalization: If vectors span $\mathbb{R}^m$,
在式 (101) 中，算子 $(\cdot)^+$ 表示 Moore-Penrose 伪逆；当 $\tilde{\boldsymbol{W}}\tilde{\boldsymbol{W}}^T$ 可逆时，它就是式 (17) 中的普通矩阵逆。杠杆分数可以解释为一个特征所占据的有效维度。它具有以下性质：

- 归一化：如果这些向量张成 $\mathbb{R}^m$，则
$$
\sum_i h_i = m. \tag{102}
$$

- Invariance under global rotation: If $\boldsymbol{W}$ is replaced by $\boldsymbol{R}\boldsymbol{W}$ (where $\boldsymbol{R} \in O(m)$), the leverage score $h_i$ of each feature remains unchanged.
- Divisibility: if among all vectors, $k$ vectors (subset $A$) span a $d$-dimensional subspace, and all other vectors (subset $B$) are perpendicular to this subspace. Then the leverage score of features in $A$ satisfies $\sum_{i \in A} h_i = d$.
- Reasonable range: $h_i \in [0, 1]$. A vectors at most occupies one dimension, which happens when all other vectors are orthogonal to it. And the leverage score of a zero vector is zero by convention.
- 全局旋转不变性：如果将 $\boldsymbol{W}$ 替换为 $\boldsymbol{R}\boldsymbol{W}$（其中 $\boldsymbol{R} \in O(m)$），则每个特征的杠杆分数 $h_i$ 保持不变。
- 可分性：如果在所有向量中，有 $k$ 个向量（子集 $A$）张成一个 $d$ 维子空间，且所有其他向量（子集 $B$）都垂直于该子空间，则子集 $A$ 中特征的杠杆分数满足 $\sum_{i \in A} h_i = d$。
- 合理取值范围：$h_i \in [0, 1]$。一个向量最多占据一维，这发生在所有其他向量都与它正交时；按惯例，零向量的杠杆分数为零。
We use $h_i$ to estimate the overlap between the representation vector of feature $i$ and other vectors in the limit of weak non-uniformity. The Gram matrix and frame operator of $\tilde{\boldsymbol{W}}$ are denoted respectively by

我们利用 $h_i$ 来估计弱非均匀极限下特征 $i$ 的表征向量与其他向量之间的重叠。$\tilde{\boldsymbol{W}}$ 的 Gram 矩阵与框架算子分别记为

$$
\begin{align}
\boldsymbol{G} &= \tilde{\boldsymbol{W}}^T \tilde{\boldsymbol{W}} \in \mathbb{R}^{n \times n}, \tag{103} \\
\boldsymbol{S} &= \tilde{\boldsymbol{W}} \tilde{\boldsymbol{W}}^T \in \mathbb{R}^{m \times m}. \tag{104}
\end{align}
$$

The elements of the Gram matrix $G_{ij} = \boldsymbol{w}_i \cdot \boldsymbol{w}_j / s_i s_j$ are cosine similarities of vectors, satisfying

Gram 矩阵的元素 $G_{ij} = \boldsymbol{w}_i \cdot \boldsymbol{w}_j / s_i s_j$ 是向量之间的余弦相似度，满足

$$
\begin{align}
\sum_{j: j \neq i} \left(\frac{\boldsymbol{w}_i \cdot \boldsymbol{w}_j}{s_i s_j}\right)^2 &= \sum_j G_{ij}^2 - G_{ii}^2 \tag{105} \\
&= (\boldsymbol{G}\boldsymbol{G}^T)_{ii} - 1. \tag{106}
\end{align}
$$

Let

令

$$
\tilde{\boldsymbol{W}} = \boldsymbol{U}\boldsymbol{\Sigma}\boldsymbol{V}^T \tag{107}
$$

be the SVD decomposition of $\tilde{\boldsymbol{W}}$. Therefore,

为 $\tilde{\boldsymbol{W}}$ 的奇异值分解（SVD）。因此，

$$
\begin{align}
\sum_{j: j \neq i} \left(\frac{\boldsymbol{w}_i \cdot \boldsymbol{w}_j}{s_i s_j}\right)^2 &= (\boldsymbol{G}\boldsymbol{G}^T)_{ii} - 1 \nonumber \\
&= (\tilde{\boldsymbol{W}}^T \tilde{\boldsymbol{W}} \tilde{\boldsymbol{W}}^T \tilde{\boldsymbol{W}})_{ii} - 1 \tag{108} \\
&= (\boldsymbol{V}\boldsymbol{\Sigma}^T \boldsymbol{U}^T \boldsymbol{U}\boldsymbol{\Sigma}\boldsymbol{V}^T \boldsymbol{V}\boldsymbol{\Sigma}^T \boldsymbol{U}^T \boldsymbol{U}\boldsymbol{\Sigma}\boldsymbol{V}^T)_{ii} - 1 \tag{109} \\
&= \sum_{j: j \le m} V_{ij}^2 \sigma_j^4 - 1, \tag{110}
\end{align}
$$

where $\sigma_j$ are singular values of $\tilde{\boldsymbol{W}}$. Meanwhile,

其中 $\sigma_j$ 是 $\tilde{\boldsymbol{W}}$ 的奇异值。同时，

$$
\begin{align}
h_i &= [\tilde{\boldsymbol{W}}^T (\tilde{\boldsymbol{W}}\tilde{\boldsymbol{W}}^T)^+ \tilde{\boldsymbol{W}}]_{ii} \tag{111} \\
&= (\boldsymbol{V}\boldsymbol{\Sigma}^T \boldsymbol{U}^T (\boldsymbol{U}\boldsymbol{\Sigma}\boldsymbol{V}^T \boldsymbol{V}\boldsymbol{\Sigma}^T \boldsymbol{U}^T)^+ \boldsymbol{U}\boldsymbol{\Sigma}\boldsymbol{V}^T)_{ii} \tag{112} \\
&= \sum_{j: j \le m} V_{ij}^2. \tag{113}
\end{align}
$$

By comparing Eq. (110) and Eq. (113), we have

比较式 (110) 与式 (113)，我们得到

$$
\begin{align}
\sum_{j: j \neq i} \left(\frac{\boldsymbol{w}_i \cdot \boldsymbol{w}_j}{s_i s_j}\right)^2 &= h_i \frac{\sum_{j: j \le m} V_{ij}^2 \sigma_j^4}{\sum_{j: j \le m} V_{ij}^2} - 1 \nonumber \\
&= h_i \left[ \left(\mathrm{Mean}_i^V \sigma_j^2\right)^2 + \mathrm{Var}_i^V \sigma_j^2 \right] - 1, \tag{114}
\end{align}
$$

where

其中

$$
\begin{align}
\mathrm{Mean}_i^V \sigma_j^2 &\equiv \frac{\sum_{j: j \le m} V_{ij}^2 \sigma_j^2}{\sum_{j: j \le m} V_{ij}^2} = \frac{G_{ii}}{h_i} = \frac{1}{h_i}, \tag{115} \\
\mathrm{Var}_i^V \sigma_j^2 &\equiv \frac{\sum_{j: j \le m} V_{ij}^2 (\sigma_j^2 - \mathrm{Mean}_i^V \sigma_j^2)^2}{\sum_{j: j \le m} V_{ij}^2}. \tag{116}
\end{align}
$$

For tight frames (which we assume the trained representations approximately achieve to minimize $\sigma_\eta^2$, see Sec. A.2), all $\sigma_j$ are equal and the variance $\mathrm{Var}_i^V \sigma_j^2$ vanishes. Following it, we assume the optimal representation is nearly tight when the non-uniformity is weak, i.e., $\mathrm{Var}_i^V \sigma_j^2 \ll \frac{1}{h_i^2} \sim \frac{n^2}{m^2}$. Furthermore, we assume $m \ll n$. Therefore,

对于紧框架（我们假设训练得到的表征近似达到紧框架以最小化 $\sigma_\eta^2$，参见 A.2 节），所有 $\sigma_j$ 均相等，方差 $\mathrm{Var}_i^V \sigma_j^2$ 为零。由此，我们假设在非均匀性较弱时最优表征近似为紧框架，即 $\mathrm{Var}_i^V \sigma_j^2 \ll \frac{1}{h_i^2} \sim \frac{n^2}{m^2}$。此外，我们假设 $m \ll n$。因此，

$$
\sum_{j: j \neq i} \left(\frac{\boldsymbol{w}_i \cdot \boldsymbol{w}_j}{s_i s_j}\right)^2 \approx \frac{1}{h_i} - 1 \approx \frac{1}{h_i}. \tag{117}
$$

When $h_i = \frac{m}{n}$ are all equal, Eq. (117) is consistent with Eq. (45).

Based on Eq. (117), the crosstalk noise on feature $i$ is approximated as a Gaussian random variable with mean zero and variance

当所有 $h_i = \frac{m}{n}$ 相等时，式 (117) 与式 (45) 一致。

基于式 (117)，特征 $i$ 上的串扰噪声被近似为零均值高斯随机变量，其方差为

$$
\sigma_{s^2\eta,i}^2 \equiv \mathbb{E}_{\boldsymbol{x}} \left[ s_i \sum_{j \in \{a_k\}\setminus i} v_j s_j \left(\frac{\boldsymbol{w}_i \cdot \boldsymbol{w}_j}{s_i s_j}\right) \right]^2 \approx \frac{s_i^2 \langle s^2 p \rangle}{h_i} (\bar{v}^2 + \sigma_v^2), \tag{118}
$$

where $\{a_k\}$ is the set of active features in an input, and $\langle s^2 p \rangle \equiv \frac{1}{n} \sum_i s_i^2 p_i$. Here we apply the mean field approximation on the crosstalk noise again.

其中 $\{a_k\}$ 是一个输入中激活特征的集合，且 $\langle s^2 p \rangle \equiv \frac{1}{n} \sum_i s_i^2 p_i$。此处我们再次对串扰噪声应用了平均场近似。

**A.5.2 Lowest-Order Perturbative Correction to the Representation and the Loss ｜ A.5.2 对表征与损失的最低阶微扰修正**

Using the leverage score, we can estimate the loss at weak non-uniformity perturbatively. We first assume that all features are represented, so the random projection approximation (51) acts as the baseline of the perturbation analysis. We work in the limit $1 \ll \bar{E} = p_0 n \ll m \ll n$ and ignore the effect of $\sigma_E$. Similar to Eq. (69), the loss is approximated by

利用杠杆分数，我们可以通过微扰方法估计弱非均匀性下的损失。我们首先假设所有特征都被表征，因此随机投影近似 (51) 作为微扰分析的基准。我们在 $1 \ll \bar{E} = p_0 n \ll m \ll n$ 的极限下展开分析，并忽略 $\sigma_E$ 的影响。类似于式 (69)，损失近似为

$$
\begin{align}
\mathcal{L}(\{p_i\}, m, n; \{b_i\}, \{s_i\}, \{h_i\}) &= \frac{1}{n} \sum_{i=1}^n \mathcal{L}_f(s_i, b_i, h_i, p_i, \langle s^2 p \rangle) \tag{119} \\
&= \frac{1}{n} \sum_i \Bigg[ (1 - p_i) F\!\left(-\frac{b_i}{\sqrt{2\sigma_{s^2\eta,i}^2}}\right) \sigma_{s^2\eta,i}^2 \nonumber \\
&\qquad\qquad + p_i \left( (s_i^2 - 1)^2 \sigma_v^2 + (s_i^2 - 1 + b_i)^2 + \sigma_{s^2\eta,i}^2 \right) \Bigg]. \tag{120}
\end{align}
$$

In Eq. (119), $\mathcal{L}_f$ is the loss contribution of a single feature. The predicted loss is obtained by optimizing $\{b_i\}$, $\{s_i\}$ and $\{h_i\}$ under the constraint (102). Therefore, we use the method of Lagrange multipliers, and let

在式 (119) 中，$\mathcal{L}_f$ 是单个特征的损失贡献。预测损失通过在约束 (102) 下优化 $\{b_i\}$、$\{s_i\}$ 和 $\{h_i\}$ 得到。因此，我们使用拉格朗日乘子法，令

$$
\tilde{\mathcal{L}} \equiv n\mathcal{L} + A \left(\sum_i h_i - m\right). \tag{121}
$$

Baseline parameters are

基准参数为

$$
\begin{align}
h_0 &= \frac{m}{n}, \tag{122} \\
(s_0, b_0) &= \arg\min_{(s, b)} \mathcal{L}_f(s, b, h_0, p_0, \langle s^2 p \rangle)\big|_{\langle s^2 p \rangle = s^2 p_0}. \tag{123}
\end{align}
$$

And we define

并且我们定义

$$
\begin{align}
s_i &= s_0 + \delta s_i, \tag{124} \\
b_i &= b_0 + \delta b_i, \tag{125} \\
h_i &= h_0 + \delta h_i. \tag{126}
\end{align}
$$

We expand $\tilde{\mathcal{L}}$ around the baseline parameters:

我们在基准参数附近对 $\tilde{\mathcal{L}}$ 进行展开：

$$
\begin{align}
&\tilde{\mathcal{L}}(\{s_i\}, \{b_i\}, \{h_i\}, \{p_i\}, A) \nonumber \\
&= n\mathcal{L}|_0 + \sum_i \Bigg( \left.\frac{\partial \mathcal{L}_f}{\partial s}\right|_0 \delta s_i + \left.\frac{\partial \mathcal{L}_f}{\partial b}\right|_0 \delta b_i + \left.\frac{\partial \mathcal{L}_f}{\partial p}\right|_0 \delta p_i + \left.\frac{\partial \mathcal{L}_f}{\partial h}\right|_0 \delta h_i \nonumber \\
&\qquad\qquad\quad + A\delta h_i + \left.\frac{\partial \mathcal{L}_f}{\partial \langle s^2 p \rangle}\right|_0 \cdot \frac{1}{n} \sum_k \left(2p_0 s_0 \delta s_k + s_0^2 \delta p_k + p_0 \delta s_k^2 + 2s_0 \delta s_k \delta p_k\right) \Bigg) \nonumber \\
&\quad + \sum_i \frac{1}{2} (\delta s_i, \delta b_i, \delta h_i; \delta p_i) \cdot \mathcal{H}|_0 \cdot (\delta s_i, \delta b_i, \delta h_i; \delta p_i)^T + \mathrm{h.o.t.}, \tag{127}
\end{align}
$$

where $(\cdot)|_0$ denotes the function evaluated at $s_0, b_0, h_0$ and $p_0$, and $\mathcal{H}$ is the Hessian matrix of $\mathcal{L}_f$ at fixed $\langle s^2 p \rangle = s_0^2 p_0$. First order terms vanish because of Eq. (102) and (123). So $\tilde{\mathcal{L}}$ can be simplified as

其中 $(\cdot)|_0$ 表示函数在 $s_0, b_0, h_0$ 与 $p_0$ 处的取值，$\mathcal{H}$ 是固定 $\langle s^2 p \rangle = s_0^2 p_0$ 时 $\mathcal{L}_f$ 的 Hessian 矩阵。由于式 (102) 和式 (123)，一阶项消去。因此 $\tilde{\mathcal{L}}$ 可以化简为

$$
\begin{align}
\tilde{\mathcal{L}} &= n\mathcal{L}|_0 + \sum_i \left[ \frac{1}{2} (\delta s_i, \delta b_i, \delta h_i; \delta p_i) \cdot \mathcal{H}|_0 \cdot (\delta s_i, \delta b_i, \delta h_i; \delta p_i)^T + \left.\frac{\partial \mathcal{L}_f}{\partial \langle s^2 p \rangle}\right|_0 (p_0 \delta s_i^2 + 2s_0 \delta s_i \delta p_i) \right] \tag{128} \\
&= n\mathcal{L}|_0 + \frac{1}{2} \sum_i \left( (\delta s_i, \delta b_i, \delta h_i) \cdot \mathcal{H}'|_0 \cdot (\delta s_i, \delta b_i, \delta h_i)^T + 2(\delta s_i, \delta b_i, \delta h_i) \cdot \mathcal{V}'|_0 \delta p_i + \mathcal{H}_{pp}|_0 \delta p_i^2 \right), \tag{129}
\end{align}
$$

where

其中

$$
\mathcal{H}' \equiv \begin{pmatrix} \mathcal{H}_{ss} + 2p\frac{\partial \mathcal{L}_f}{\partial \langle s^2 p \rangle} & \mathcal{H}_{sb} & \mathcal{H}_{sh} \\ \mathcal{H}_{bs} & \mathcal{H}_{bb} & \mathcal{H}_{bh} \\ \mathcal{H}_{hs} & \mathcal{H}_{hb} & \mathcal{H}_{hh} \end{pmatrix}, \qquad \mathcal{V}' \equiv \begin{pmatrix} \mathcal{H}_{sp} + 2s\frac{\partial \mathcal{L}_f}{\partial \langle s^2 p \rangle} \\ \mathcal{H}_{bp} \\ \mathcal{H}_{hp} \end{pmatrix}. \tag{130}
$$

Therefore, the optimal parameters satisfy

因此，最优参数满足

$$
\begin{pmatrix} \delta s_i \\ \delta b_i \\ \delta h_i \end{pmatrix} = -(\mathcal{H}'|_0)^{-1} \cdot \mathcal{V}'|_0 \, \delta p_i. \tag{131}
$$

Correspondingly, the optimal loss $\mathcal{L}$ is

相应地，最优损失 $\mathcal{L}$ 为

$$
\mathcal{L}(\{p_i\}, m, n) = \mathcal{L}|_0 - c \sum_i \delta p_i^2, \tag{132}
$$

with

其中

$$
c \equiv \frac{1}{2n} \left[ (\mathcal{V}'|_0)^T (\mathcal{H}'|_0)^{-1} \mathcal{V}'|_0 - \mathcal{H}_{pp}|_0 \right]. \tag{133}
$$

Eq. (131) and (132) give the lowest-order correction to the representation and the loss.

For partial representation, the correction is applied to represented features, with $n$ replaced by $r$, $\langle s^2 p \rangle$ replaced by the mean over represented features, $h_0$ replaced by $\frac{m}{r}$, and $p_0$ taken as the mean firing probability of represented features.

式 (131) 和式 (132) 给出了对表征和损失的最低阶修正。

对于部分表征，该修正仅应用于被表征的特征：将 $n$ 替换为 $r$，$\langle s^2 p \rangle$ 替换为被表征特征上的均值，$h_0$ 替换为 $\frac{m}{r}$，并取 $p_0$ 为被表征特征的平均激活概率。

**A.5.3 Discussion on the Lowest-Order Perturbative Correction ｜ A.5.3 关于最低阶微扰修正的讨论**

We first discuss the signs of the corrections. In the experiments with uniform features, the norms and biases of all represented features are nearly equal at the loss minimum (Fig. 2ab). Therefore, at $\delta p_i = 0$ the optimum is $\delta s_i = \delta b_i = \delta h_i = 0$, i.e., the uniform solution is a local minimum. This ensures $\mathcal{L}$ in Eq. (129) increases with any fluctuation on $\delta s_i$, $\delta b_i$ and $\delta h_i$, i.e., $\mathcal{H}'|_0$ is positive definite. Moreover, at fixed $\langle s^2 p \rangle$, $\mathcal{L}_f$ in Eq. (119) is affine in $p_i$, hence $\mathcal{H}_{pp}|_0 = 0$. Following Eq. (133),

我们首先讨论各项修正的符号。在均匀特征的实验中，所有被表征特征的范数与偏置在损失最小值处几乎相等（图 2ab）。因此，当 $\delta p_i = 0$ 时，最优解为 $\delta s_i = \delta b_i = \delta h_i = 0$，即均匀解是一个局部极小值。这保证了式 (129) 中的 $\mathcal{L}$ 随 $\delta s_i$、$\delta b_i$ 和 $\delta h_i$ 的任意涨落而增大，即 $\mathcal{H}'|_0$ 是正定的。此外，在固定 $\langle s^2 p \rangle$ 时，式 (119) 中的 $\mathcal{L}_f$ 关于 $p_i$ 是仿射的，因此 $\mathcal{H}_{pp}|_0 = 0$。根据式 (133)，

$$
c = \frac{1}{2n} (\mathcal{V}'|_0)^T (\mathcal{H}'|_0)^{-1} \mathcal{V}'|_0 > 0 \tag{134}
$$

for generic parameters, where $\mathcal{V}'|_0 \neq 0$. Therefore, non-uniformity lowers the loss. The signs of the responses $\delta s_i$, $\delta b_i$ and $\delta h_i$ depend on the values of the Hessian elements, so we verify them numerically. We solve Eq. (131) for all parameters we tested in toy model experiments. For all tested parameters, $\mathcal{H}'|_0$ is positive definite, and

对一般参数（此时 $\mathcal{V}'|_0 \neq 0$）成立。因此，非均匀性会降低损失。响应 $\delta s_i$、$\delta b_i$ 和 $\delta h_i$ 的符号取决于 Hessian 矩阵元素的取值，因此我们通过数值方法加以验证。我们对玩具模型实验中测试的所有参数求解式 (131)。对于所有测试参数，$\mathcal{H}'|_0$ 均为正定，且有

$$
\frac{\delta h_i}{\delta p_i} > 0, \qquad \frac{\delta b_i}{\delta p_i} > 0, \qquad \frac{\delta s_i}{\delta p_i} < 0. \tag{135}
$$

Therefore, a more frequent feature occupies more dimensions, receives less crosstalk noise, and hence needs less filtering by its norm and bias.

因此，更频繁出现的特征会占据更多维度、受到更少的串扰噪声，从而只需要较少的范数与偏置滤波。

We emphasize that the perturbation analysis relies on approximations beyond the RP approximation, so it should be regarded as an ansatz. First, we neglect the term $h_i \mathrm{Var}_i^V \sigma_j^2$ in Eq. (114). This term cannot vanish under non-uniformity: if all $\sigma_j$ are equal, $\tilde{\boldsymbol{W}}\tilde{\boldsymbol{W}}^T = \frac{n}{m}\boldsymbol{I}$, and all $h_i = \frac{m}{n}$. Non-uniform $h_i$ thus requires non-uniform $\sigma_j$, and $\mathrm{Var}_i^V \sigma_j^2$ may enter the loss. Its effect is beyond the scope of this paper. Second, the mean field approximation in Eq. (118) assumes that the overlaps of feature $i$ are spread over all other features regardless of their firing probabilities, so that the crosstalk noise depends on other features only through $\langle s^2 p \rangle$. In trained models, the organization of representation vectors is correlated with firing probabilities. For example, Liu et al. (2025) found that the representation vectors of more frequent features tend to be ETF-like, with nearly equal and small overlaps among themselves. The crosstalk noise on a feature then depends on which features it overlaps with, rather than only on the mean.

我们强调，该微扰分析依赖于超出随机投影（RP）近似的额外近似，因此应被视为一种试探假设（ansatz）。首先，我们忽略了式 (114) 中的 $h_i \mathrm{Var}_i^V \sigma_j^2$ 项。该项在非均匀性下不可能为零：如果所有 $\sigma_j$ 都相等，则 $\tilde{\boldsymbol{W}}\tilde{\boldsymbol{W}}^T = \frac{n}{m}\boldsymbol{I}$，且所有 $h_i = \frac{m}{n}$。因此，非均匀的 $h_i$ 必然要求非均匀的 $\sigma_j$，而 $\mathrm{Var}_i^V \sigma_j^2$ 可能会进入损失函数；其影响超出了本文的范围。其次，式 (118) 中的平均场近似假设特征 $i$ 的重叠均匀分布于所有其他特征，而与其激活概率无关，从而串扰噪声仅通过 $\langle s^2 p \rangle$ 依赖于其他特征。在训练好的模型中，表征向量的组织结构与激活概率相关。例如，Liu et al. (2025) 发现更频繁特征的表征向量倾向于呈现类等角紧框架（ETF-like）结构，彼此之间的重叠几乎相等且较小。此时，某个特征所受的串扰噪声取决于它具体与哪些特征重叠，而不仅仅取决于均值。

Finally, the perturbation analysis requires $|\delta p_i| \ll p_0$ for all features. The power-law firing probabilities used in Sec. 3.3 do not satisfy this condition in general. For $p_i \propto i^{-\epsilon_p}$, $\delta p_i / p_0 \approx \epsilon_p \left(\log \frac{n}{i} - 1\right)$, so the condition requires $\epsilon_p \log n \ll 1$. For $n = 10000$ and $\epsilon_p = 0.2$ as in Fig. 7, $\epsilon_p \log n \approx 1.8$, and the firing probability of the most frequent feature is about five times $p_0$. Therefore, we do not expect Eq. (131) and (132) to give correct values in this setup. They only explain the trends: the representation adapts to non-uniformity, and the loss decreases with $\epsilon_p$.

最后，该微扰分析要求对所有特征均有 $|\delta p_i| \ll p_0$。第 3.3 节中使用的幂律激活概率在一般情况下并不满足这一条件。对于 $p_i \propto i^{-\epsilon_p}$，有 $\delta p_i / p_0 \approx \epsilon_p \left(\log \frac{n}{i} - 1\right)$，因此该条件要求 $\epsilon_p \log n \ll 1$。如图 7 中当 $n = 10000$ 且 $\epsilon_p = 0.2$ 时，$\epsilon_p \log n \approx 1.8$，且最频繁特征的激活概率约为 $p_0$ 的五倍。因此，我们并不期望式 (131) 和式 (132) 在此设置下给出精确数值；它们仅用于解释定性趋势：表征会适应非均匀性，且损失随 $\epsilon_p$ 增大而减小。

### Appendix B: Toy Model Training ｜ 附录 B：玩具模型训练

In this section, we explain how we train the toy model to obtain raw data. We carry out toy model experiments using PyTorch. Hyperparameters we use are given as follow:

- Data dimension $n$ (total number of features): varies from $1000$ to $65536$. In the main text, we only show results at $n = 10000$.
- Model width $m$: varied from $10$ to $16384$. In each case, the model width $m$ is always less than $n$.
- Batch size: set to be $n$ in each case.
- Total training steps: $30000$ (tested up to $50000$, which does not change any result; see Sec. C.1.1)
- Optimizer: Adam (Kingma & Ba, 2017) with the default PyTorch settings ($\beta_1 = 0.9$, $\beta_2 = 0.999$, $\epsilon = 10^{-8}$, no weight decay).
- Learning rate: dynamically adjusted using cosine decay scheduling
在本节中，我们说明如何训练玩具模型以获取原始数据。我们使用 PyTorch 开展玩具模型实验。所采用的超参数如下：

- 数据维度 $n$（特征总数）：从 $1000$ 变化至 $65536$。在正文中，我们仅展示 $n = 10000$ 时的结果。
- 模型宽度 $m$：从 $10$ 变化至 $16384$。在所有情形下，模型宽度 $m$ 始终小于 $n$。
- 批大小（batch size）：在每种情形下均设为 $n$。
- 总训练步数：$30000$（已测试至 $50000$ 步，对任何结果均无改变；参见第 C.1.1 节）。
- 优化器：Adam（Kingma & Ba, 2017），采用 PyTorch 默认设置（$\beta_1 = 0.9$，$\beta_2 = 0.999$，$\epsilon = 10^{-8}$，无权重衰减）。
- 学习率：采用余弦衰减调度动态调整，具体形式为
$$
l(t) = \begin{cases} l_{\mathrm{max}} \dfrac{t}{t_1}, & t < t_1, \\[8pt] l_{\mathrm{fnl}} + (l_{\mathrm{max}} - l_{\mathrm{fnl}}) \cdot \dfrac{1}{2}\left(1 + \cos \pi \dfrac{t - t_1}{t_2 - t_1}\right), & t_1 \le t < t_2, \\[8pt] l_{\mathrm{fnl}}, & t \ge t_2, \end{cases} \tag{136}
$$

where warm-up time $t_1 = 2000$, step number of learning rate decay $t_2 = 20000$, and final learning rate $l_{\mathrm{fnl}} = 0.0002$, the maximal learning rate $l_{\mathrm{max}} = 20 l_{\mathrm{fnl}}$.

- Initialization of $\boldsymbol{W}$: each representation vector $\boldsymbol{w}_i$ is drawn independently and uniformly from the unit sphere in $\mathbb{R}^m$. The initial configuration is thus a random projection frame with $s_i = 1$ for all features.
- Initialization of $\boldsymbol{b}$: $\boldsymbol{b} = \boldsymbol{0}$.
其中预热时间 $t_1 = 2000$，学习率衰减步数 $t_2 = 20000$，最终学习率 $l_{\mathrm{fnl}} = 0.0002$，最大学习率 $l_{\mathrm{max}} = 20 l_{\mathrm{fnl}}$。

- $\boldsymbol{W}$ 的初始化：每个表征向量 $\boldsymbol{w}_i$ 独立且均匀地从 $\mathbb{R}^m$ 中的单位球面上采样。因此，初始构型构成一个对所有特征均满足 $s_i = 1$ 的随机投影框架。
- $\boldsymbol{b}$ 的初始化：$\boldsymbol{b} = \boldsymbol{0}$。
A new batch is randomly sampled from the data distribution at every step, so the model is trained on the input ensemble instead of a fixed dataset. Training is performed using Nvidia L40S, with floating-point precision (FP32).

每一步都会从数据分布中重新随机采样一个新的批次，因此模型是在输入系综上而非固定数据集上进行训练的。训练在 Nvidia L40S GPU 上进行，采用单精度浮点格式（FP32）。

### Appendix C: Details of Experimental Results on the Toy Model ｜ 附录 C：玩具模型实验结果详情

In this section, we show more experimental results on the toy model of superposition. All models are trained as described in Appendix B. The loss $\mathcal{L}$ is averaged over the last $5000$ training steps. Representation parameters $\boldsymbol{w}_i$ and $b_i$ are measured after training; parameters $s_i$, $h_i$ and $r$ are calculated from $\boldsymbol{w}_i$.

在本节中，我们展示关于表征叠加玩具模型的更多实验结果。所有模型均按照附录 B 所述方式进行训练。损失 $\mathcal{L}$ 取最后 $5000$ 个训练步的平均值。表征参数 $\boldsymbol{w}_i$ 与 $b_i$ 在训练结束后测得；参数 $s_i$、$h_i$ 与 $r$ 由 $\boldsymbol{w}_i$ 计算得出。

#### C.1 Uniform Independent Features ｜ C.1 均匀独立特征

**C.1.1 Training Convergence and Experimental Errors ｜ C.1.1 训练收敛性与实验误差**

Fig. 9 shows an example loss sequence during training. The loss $\mathcal{L}$ reaches a plateau before the learning rate reaches its final value at $t_2 = 20000$, and remains constant within the last $5000$ steps, over which we average the loss. Training longer, up to $5 \times 10^4$ steps, does not change the results.

图 9 展示了训练过程中损失随步数变化的一个示例序列。损失 $\mathcal{L}$ 在学习率于 $t_2 = 20000$ 达到最终值之前即进入平台期，并在我们用于求平均的最后 $5000$ 步内保持恒定。延长训练至 $5 \times 10^4$ 步不会改变结果。

**Figure 9:** Time sequences of trained loss. The loss converges before $t = 3 \times 10^4$. $\bar{E} = 64, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}, m = 200$.

**图 9：** 训练损失的时间序列。损失在 $t = 3 \times 10^4$ 之前即已收敛。$\bar{E} = 64, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}, m = 200$。

We repeat several parameter settings with $10$ random seeds. In all tested cases, the errors (seed-to-seed standard deviations) of $\mathcal{L}$ and $r/n$ are too small to be visible in the figures (Fig. 10). We therefore use a single seed for most settings and omit error bars in most figures.

我们对若干参数设置使用 $10$ 个随机种子进行了重复实验。在所有测试情形中，$\mathcal{L}$ 与 $r/n$ 的误差（不同随机种子间的标准差）均小到在图中难以看清（图 10）。因此，我们在大多数设置下采用单一随机种子，并在多数图中省略了误差棒。

Near a continuous phase transition, statistical mechanics suggests that fluctuations of the order parameter $r/n$ (the susceptibility) and of the loss $\mathcal{L}$ (which plays the role of an effective energy) grow. In the thermodynamic limit, these may diverge at the critical point. At our resolution, this effect is weak: the standard deviation of $r/n$ increases only mildly below the transition, and the relative standard deviation of $\mathcal{L}$ shows no peak near it (Fig. 10). It does not affect our results, since we do not locate the critical point precisely; we only extract the trend of $m^*$ from the phase diagrams.

在连续相变附近，统计力学表明序参量 $r/n$ 的涨落（即感受率）以及损失 $\mathcal{L}$（扮演有效能量的角色）的涨落都会增大。在热力学极限下，这些涨落可能在临界点处发散。在我们的分辨率下，这一效应很弱：$r/n$ 的标准差仅在相变点下方略有上升，而 $\mathcal{L}$ 的相对标准差在相变点附近未出现峰值（图 10）。这不影响我们的结论，因为我们并不试图精确定位临界点，而只是从相图中提取临界宽度 $m^*$ 的变化趋势。

**Figure 10:** (a) Relative error of the loss $\mathcal{L}$. (b) Error of $r/n$. The typical value of $r/n$ is of order $1$. Since we focus on the transition, where $r/n$ reaches $1$, we report the absolute rather than the relative error of $r/n$. For both panels $10$ seeds are used. $\bar{E} = 50, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 10：** (a) 损失 $\mathcal{L}$ 的相对误差。(b) $r/n$ 的误差。$r/n$ 的典型值在 $1$ 的量级。由于我们关注的是 $r/n$ 达到 $1$ 的相变区域，因此我们报告 $r/n$ 的绝对误差而非相对误差。两个子图均使用了 $10$ 个随机种子。$\bar{E} = 50, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

**C.1.2 Effect of** $\bar{v}$ **and** $\sigma_v$ **｜ C.1.2** $\bar{v}$ **与** $\sigma_v$ **的影响**

In this section, we discuss the effect of $\bar{v}$ and $\sigma_v$. The mean activation $\bar{v}$ trivially acts as a scaling factor of the model. Under the rescaling

在本节中，我们讨论 $\bar{v}$ 与 $\sigma_v$ 的影响。平均激活强度 $\bar{v}$ 仅平凡地充当模型的缩放因子。在如下重标度变换下：

$$
\bar{v} \to C\bar{v}, \tag{137}
$$

$$
\sigma_v^2 \to C^2 \sigma_v^2, \tag{138}
$$

$$
\boldsymbol{W} \to \boldsymbol{W}, \tag{139}
$$

$$
\boldsymbol{b} \to C\boldsymbol{b}, \tag{140}
$$

with positive $C$, the loss $\mathcal{L} \to C^2 \mathcal{L}$. So in this paper, without loss of generality, we fix $\bar{v} = 1$.

其中 $C > 0$，损失变换为 $\mathcal{L} \to C^2 \mathcal{L}$。因此，在本文中不失一般性地固定 $\bar{v} = 1$。

With $\bar{v} = 1$, the activation strength $v$ is drawn from $U[1 - \sqrt{3}\sigma_v, 1 + \sqrt{3}\sigma_v]$. Nonnegative activations require $\sigma_v \le 1/\sqrt{3}$, so we vary $\sigma_v$ from $0$ to $1/\sqrt{3}$, where $v \sim U[0, 2]$ as in the main text. The activation variance $\sigma_v^2$ changes the loss $\mathcal{L}$ and the critical width $m^*$. Experiments show that $\mathcal{L}$ increases with $\sigma_v^2$ (Fig. 11b). This trend is captured by the partial RP approximation, see Eq. (60) and (74). The critical width $m^*$ decreases with $\sigma_v$ (Fig. 11a). The partial RP approximation numerically captures this trend, but it cannot be described by asymptotic expressions derived in Sec. A.4. This is mainly a consequence of the nonlinearity of the loss.

在 $\bar{v} = 1$ 时，激活强度 $v$ 从均匀分布 $U[1 - \sqrt{3}\sigma_v, 1 + \sqrt{3}\sigma_v]$ 中采样。非负激活要求 $\sigma_v \le 1/\sqrt{3}$，因此我们将 $\sigma_v$ 从 $0$ 变化至 $1/\sqrt{3}$（在上限处即为正文中的 $v \sim U[0, 2]$）。激活方差 $\sigma_v^2$ 会影响损失 $\mathcal{L}$ 与临界宽度 $m^*$。实验表明，$\mathcal{L}$ 随 $\sigma_v^2$ 增大而增大（图 11b）。这一趋势可由部分随机投影（Partial RP）近似准确刻画，参见式 (60) 与式 (74)。临界宽度 $m^*$ 随 $\sigma_v$ 增大而减小（图 11a）。部分随机投影（Partial RP）近似在数值上捕捉到了这一趋势，但该趋势无法由第 A.4 节推导出的渐近表达式描述，这主要是损失函数的非线性所导致的。

**Figure 11:** (a) Phase diagram of $r/n$ as a function of $m$ and $\sigma_v$. The red dashed curve is the critical width $m^*$ predicted by partial RP approximation. The critical width $m^*$ decreases with $\sigma_v$. (b) The $\mathcal{L}$-$m$ at different $\sigma_v$. The loss $\mathcal{L}$ increases with $\sigma_v$. $\bar{E} = 16, n = 10000$.

**图 11：** (a) $r/n$ 关于 $m$ 和 $\sigma_v$ 的相图。红色虚线为部分随机投影（Partial RP）近似预测的临界宽度 $m^*$。临界宽度 $m^*$ 随 $\sigma_v$ 增大而减小。(b) 不同 $\sigma_v$ 下的 $\mathcal{L}$-$m$ 曲线。损失 $\mathcal{L}$ 随 $\sigma_v$ 增大而增大。$\bar{E} = 16, n = 10000$。

**C.1.3 Two Constrained Representations: Equal-Norm Frame and Random Projection Frame ｜ C.1.3 两种受约束表征：等范数框架与随机投影框架**

In experiments and in partial RP approximation, features are divided into two groups: represented and unrepresented groups. To isolate the behavior of the represented group, we introduce two variant models with constrained representations based on the original toy model in Sec. 2:

1. The equal-norm (EN) model: During training, all vectors are forced to have equal norms. So the representation is forced to be an equal-norm frame.
We parametrize each representation vector as $\boldsymbol{w}_i = s \hat{\boldsymbol{w}}_i / \|\hat{\boldsymbol{w}}_i\|$, where $\hat{\boldsymbol{w}}_i \in \mathbb{R}^m$ are unconstrained trainable vectors and $s$ is a single trainable scalar shared by all features. The directions of the representation vectors are thus trained freely, while all norms equal $s$ at every step, so the representation is always an equal-norm frame. The biases $b_i$ are trained independently for each feature. We initialize $\hat{\boldsymbol{w}}_i$ from a standard Gaussian, $s = 1$ and $\boldsymbol{b} = \boldsymbol{0}$, so the initial configuration is the same random projection frame as in the original model (Sec. B).
2. The random projection (RP) model: During training, directions of all representation vectors are not updated and norms of them are forced equal. Furthermore, the bias of all features are forced equal. So there are only two trained parameters: norm $s$ and bias $b$. The vector configuration remains the initial random projection frame (see Sec. B).
在实验以及部分随机投影（Partial RP）近似中，特征被划分为两组：被表征组和未被表征组。为了单独分离出被表征组的行为，我们在第 2 节原始玩具模型的基础上引入两种带有受约束表征的变体模型：

1. 等范数（EN）模型：在训练过程中，强制所有向量具有相同的范数，从而使表征被约束为一个等范数框架。
我们将每个表征向量参数化为 $\boldsymbol{w}_i = s \hat{\boldsymbol{w}}_i / \|\hat{\boldsymbol{w}}_i\|$，其中 $\hat{\boldsymbol{w}}_i \in \mathbb{R}^m$ 为无约束的可训练向量，$s$ 为所有特征共享的单个可训练标量。由此，表征向量的方向可以自由训练，而所有向量的范数在每一步都等于 $s$，因此表征始终是一个等范数框架。各特征的偏置 $b_i$ 独立训练。我们从标准高斯分布初始化 $\hat{\boldsymbol{w}}_i$，并设 $s = 1$、$\boldsymbol{b} = \boldsymbol{0}$，使初始构型与原始模型中的随机投影框架相同（见附录 B）。
2. 随机投影（RP）模型：在训练过程中，所有表征向量的方向均不更新，且其范数被强制相等；此外，所有特征的偏置也被强制相等。因此仅有两个可训练参数：范数 $s$ 与偏置 $b$。向量构型始终保持为初始的随机投影框架（见附录 B）。
The EN model is the realization of ideal full representation, and the RP model is a further simplified case. Neither of them captures the phase transition from partial to full representation. Experiments show that, in full-representation phase, the loss $\mathcal{L}$ and representation parameters $b$ and $s$ of the EN model are very close to those of the original model (Fig. 12). This result is also consistent with the observation that in full-representation phase, all $s_i$ (and $b_i$) are highly clustered. Therefore, in this section and the following section C.1.4, we treat the EN model and the original toy model in full-representation phase as equivalent.

EN 模型是理想完整表征的实现，而 RP 模型则是进一步简化的情形。两者均不能刻画从部分表征相到完整表征相的相变。实验表明，在完整表征相中，EN 模型的损失 $\mathcal{L}$ 以及表征参数 $b$ 和 $s$ 与原始模型非常接近（图 12）。这一结果也与以下观察相一致：在完整表征相中，所有 $s_i$（及 $b_i$）均高度聚集。因此，在本节及随后的第 C.1.4 节中，我们将 EN 模型与处于完整表征相中的原始玩具模型视为等价。

**Figure 12:** Losses and representation parameters of different models. (a) Losses of different models. All loss curves have the same trend and similar bending. (b) The vector norms of different models. For the original toy model, the mean norm of all features is shown, and only the data in full-representation phase ($350 \lesssim m$) is shown. The error bar is too small to be seen. (c) The biases of different models. For the original toy model, the mean bias of all features is shown; only the data in full-representation phase ($350 \lesssim m$) is shown. $\bar{E} = 50, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 12：** 不同模型的损失与表征参数。(a) 不同模型的损失。所有损失曲线均具有相同的变化趋势与相似的弯曲形态。(b) 不同模型的向量范数。对于原始玩具模型，图中展示的是所有特征的平均范数，且仅展示处于完整表征相（$350 \lesssim m$）的数据；误差棒小到不可见。(c) 不同模型的偏置。对于原始玩具模型，图中展示的是所有特征的平均偏置，同样仅展示处于完整表征相（$350 \lesssim m$）的数据。$\bar{E} = 50, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

We measure the mean value and the variance of $c_{ij}|_{i \neq j}$ in the trained EN model. For all parameters we tested, the mean value and the variance of $c_{ij}|_{i \neq j}$ both reach the theoretical lower bound (Fig. 13) in the EN model, hence the trained representation is nearly a tight frame.

我们测量了训练后的 EN 模型中 $c_{ij}|_{i \neq j}$ 的均值与方差。在我们测试的所有参数下，EN 模型中 $c_{ij}|_{i \neq j}$ 的均值与方差均达到了理论下界（图 13），因此训练得到的表征几乎是一个紧框架。

**Figure 13:** (a) The mean value of $c_{ij}|_{i \neq j}$ in the EN model. It reaches the theoretical lower bound $-\frac{1}{n-1}$. (b) The variance of $c_{ij}|_{i \neq j}$ in the EN model. It reaches the theoretical lower bound $\frac{n-m}{m(n-1)}$. The curve $1/m$ is plotted out as a comparison. $\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 13：** (a) EN 模型中 $c_{ij}|_{i \neq j}$ 的均值，其达到了理论下界 $-\frac{1}{n-1}$。(b) EN 模型中 $c_{ij}|_{i \neq j}$ 的方差，其达到了理论下界 $\frac{n-m}{m(n-1)}$。图中同时绘制了曲线 $1/m$ 作为对比。$\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

Using the $c_{ij}$ measured in the experiments, we can also reconstruct the distribution of crosstalk noise $\eta$ in the EN model: To generate a crosstalk noise value, we sample $\bar{E}$ elements from the pool of $c_{ij}|_{i \neq j}$ and multiply them each by a random $v_i$ drawn from the distribution of activation, and then add them up. (Here we fix $E = \bar{E}$.) The reconstructed crosstalk noise distribution is close to the Gaussian approximation (10) at small $m$, but deviates from Gaussian distribution as $m$ increases (Fig. 14). At large $m$, the distribution of $\eta$ becomes asymmetric (Fig. 14). Since its variance is fixed at the Welch bound (Fig. 13b), the trained frame can lower the loss only by changing the shape of the distribution. On inactive represented features (which is much more than active represented features), the output is $[s^2 \eta + b]_+$ with $b < 0$, so only the positive tail $\eta > -b/s^2$ leaks through the ReLU and bias and contributes to the loss. Correspondingly, the trained distribution is negatively skewed, with a lighter positive tail than the Gaussian distribution of the same variance. This suppresses the leakage, so the Gaussian approximation (10) overestimates the loss. This is the main origin of the slightly higher predicted loss in the full-representation phase (Fig. 3d). We use the skewness to quantify the deviation from Gaussianity. Empirically, it depends approximately on $m/n$ and vanishes as $m/n \to 0$ (Fig. 15a). We therefore regard the loss gap as a finite size effect, which disappears in the limit $1 \ll \bar{E} \ll n$ (Sec. C.1.4). Plugging the reconstructed $\eta$ distribution into Eq. (41), we obtain a mean-field loss that matches the trained loss of the EN model (Fig. 15b). This indicates that the mean field approximation is not the main cause of approximation error; the error mainly arises in using Gaussian distribution to approximate the crosstalk noise. We expect all these results to hold for the original toy model in full-representation phase too.

利用实验中测得的 $c_{ij}$，我们还可以重构 EN 模型中串扰噪声 $\eta$ 的分布：为了生成一个串扰噪声样本，我们从 $c_{ij}|_{i \neq j}$ 的集合中抽取 $\bar{E}$ 个元素，将其分别乘以从激活分布中随机抽取的 $v_i$，然后求和。（此处我们固定 $E = \bar{E}$。）重构出的串扰噪声分布在小 $m$ 时接近高斯近似式 (10)，但随着 $m$ 增大而偏离高斯分布（图 14）。在大 $m$ 时，$\eta$ 的分布变得不对称（图 14）。由于其方差被固定在 Welch 界处（图 13b），训练得到的框架只能通过改变分布的形状来降低损失。对于未激活的被表征特征（其数量远多于激活的被表征特征），输出为 $[s^2 \eta + b]_+$ 且 $b < 0$，因此只有正尾 $\eta > -b/s^2$ 会穿过 ReLU 和偏置发生泄漏并对损失产生贡献。相应地，训练得到的分布呈负偏态，与同方差的高斯分布相比具有更轻的正尾。这抑制了泄漏，因而高斯近似式 (10) 会高估损失。这正是完整表征相中预测损失略偏高的主要根源（图 3d）。我们用偏度来定量刻画对高斯性的偏离。经验上，偏度近似依赖于 $m/n$，并在 $m/n \to 0$ 时趋于零（图 15a）。因此，我们将这一损失差距视为有限尺寸效应，它在 $1 \ll \bar{E} \ll n$ 极限下消失（见第 C.1.4 节）。将重构得到的 $\eta$ 分布代入式 (41)，所得到的平均场损失与 EN 模型的训练损失高度吻合（图 15b）。这表明平均场近似并非近似误差的主要来源；误差主要源于用高斯分布去近似串扰噪声。我们预期上述所有结论对于处于完整表征相中的原始玩具模型同样成立。

**Figure 14:** The distribution of the crosstalk noise $\eta$ reconstructed from $c_{ij}$ of the EN model. The red dashed line is the pdf of Gaussian distribution (10). $\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 14：** 由 EN 模型的 $c_{ij}$ 重构得到的串扰噪声 $\eta$ 的分布。红色虚线为高斯分布 (10) 的概率密度函数（pdf）。$\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

**Figure 15:** (a) The skewness of $\eta$ at different $n$. The skewness decrease with $m/n$ from $0$. $\bar{E} = 10, \sigma_v = \frac{1}{\sqrt{3}}$. (b) The trained loss of the EN model and the mean field loss calculated by applying the reconstructed $\eta$ distribution to Eq. (41). They are highly consistent. $\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 15：** (a) 不同 $n$ 下 $\eta$ 的偏度。偏度从 $0$ 开始随 $m/n$ 增大而减小。$\bar{E} = 10, \sigma_v = \frac{1}{\sqrt{3}}$。(b) EN 模型的训练损失以及将重构的 $\eta$ 分布代入式 (41) 计算得到的平均场损失，二者高度一致。$\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

The crosstalk noise distribution of the RP model is highly Gaussian, with a variance $\frac{\bar{E}}{m}(\bar{v}^2 + \sigma_v^2)$ rather than $\bar{E} \frac{n-m}{m(n-1)}(\bar{v}^2 + \sigma_v^2)$, as shown in Fig. 16. In the limit $m \ll n$, the two variances converge, and the crosstalk noise distribution of the RP model can be described by Eq. (10). This is why we call our approximation the (partial) random projection approximation.

如图 16 所示，RP 模型的串扰噪声分布高度符合高斯分布，其方差为 $\frac{\bar{E}}{m}(\bar{v}^2 + \sigma_v^2)$ 而非 $\bar{E} \frac{n-m}{m(n-1)}(\bar{v}^2 + \sigma_v^2)$。在 $m \ll n$ 极限下，这两个方差趋于一致，RP 模型的串扰噪声分布可由式 (10) 描述。这正是我们将自己的近似称为（部分）随机投影近似的原因。

**Figure 16:** The crosstalk noise distribution of the RP model and the EN model. The red dashed curve is the pdf of Gaussian distribution (10), and the green dashed curve is the pdf of Gaussian distribution with variance $\bar{E}/m \cdot (\bar{v}^2 + \sigma_v^2)$. The crosstalk noise distribution of the RP model is highly consistent with the Gaussian distribution with variance $\bar{E}/m \cdot (\bar{v}^2 + \sigma_v^2)$. $\bar{E} = 10, m = 1000, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 16：** RP 模型与 EN 模型的串扰噪声分布。红色虚线为高斯分布 (10) 的概率密度函数，绿色虚线为方差为 $\bar{E}/m \cdot (\bar{v}^2 + \sigma_v^2)$ 的高斯分布的概率密度函数。RP 模型的串扰噪声分布与方差为 $\bar{E}/m \cdot (\bar{v}^2 + \sigma_v^2)$ 的高斯分布高度一致。$\bar{E} = 10, m = 1000, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

**C.1.4 Approaching the Limit** $1 \ll \bar{E} \ll n$ **｜ C.1.4 逼近极限** $1 \ll \bar{E} \ll n$

Our asymptotic analysis of $\mathcal{L}_{\mathrm{rep}}$ lies in the limit $1 \ll \bar{E} \ll n$. To approach this limit in experiments, we first increase $n$ at fixed $\frac{\bar{E}}{n}$, then decrease $\frac{\bar{E}}{n}$. To isolate the represented features, we use the EN model (Sec. C.1.3) instead of the original toy model, and compare its result with predicted $\mathcal{L}_{\mathrm{rep}}$ given by Eq. (51).

我们对 $\mathcal{L}_{\mathrm{rep}}$ 的渐近分析位于极限 $1 \ll \bar{E} \ll n$ 中。为了在实验中逼近这一极限，我们先在固定 $\frac{\bar{E}}{n}$ 的条件下增大 $n$，然后再减小 $\frac{\bar{E}}{n}$。为了分离出被表征特征，我们使用 EN 模型（见第 C.1.3 节）替代原始玩具模型，并将其结果与式 (51) 给出的 $\mathcal{L}_{\mathrm{rep}}$ 预测值进行对比。

At fixed $\bar{E}/n$, loss curves of different $n$ collapse when $n$ is large enough. For the predicted $\mathcal{L}_{\mathrm{rep}}$, we scale $n$ up and confirm the collapse of $\mathcal{L}_{\mathrm{rep}}$-$m/n$ curves (Fig. 17a). For the EN model, the maximal $n$ we can test is limited by our computational resources, hence we cannot see loss curves collapsing directly. However, by fitting $\mathcal{L}_{\mathrm{EN}}(n)$ at fixed $m/n$, we find that in a large range of $m/n$, $\mathcal{L}_{\mathrm{EN}}$ converges to an asymptotic value in the limit $n \to \infty$ (Fig. 17bc).

在固定 $\bar{E}/n$ 时，当 $n$ 足够大，不同 $n$ 的损失曲线会发生塌缩（collapse）。对于预测的 $\mathcal{L}_{\mathrm{rep}}$，我们不断增大 $n$，并确认了 $\mathcal{L}_{\mathrm{rep}}$-$m/n$ 曲线的塌缩现象（图 17a）。对于 EN 模型，受限于计算资源，我们所能测试的最大 $n$ 有限，因此无法直接观察到损失曲线的塌缩。但通过在固定 $m/n$ 下拟合 $\mathcal{L}_{\mathrm{EN}}(n)$，我们发现在很大范围的 $m/n$ 内，$\mathcal{L}_{\mathrm{EN}}$ 在 $n \to \infty$ 极限下收敛到一个渐近值（图 17b、17c）。

**Figure 17:** (a) The represented loss $\mathcal{L}_{\mathrm{rep}}$ predicted by Eq. (51) at fixed $\bar{E}/n$. Loss curves collapse after rescaling $m$ to $m/n$. (b) The EN model loss $\mathcal{L}_{\mathrm{EN}}$ at different $n$ and its asymptotic value in $n \to \infty$. For each $m/n$, we fit $\mathcal{L}_{\mathrm{EN}}(n)$ by $\mathcal{L}_{\mathrm{EN}} = A + B n^\alpha$. If the fit matches the loss, we use $A$ from fitting as the asymptotic value, otherwise we use the minimal measured loss as the experimental asymptotic value (an upper bound on the real asymptotic value). Circles mark the points based on fit result. (c) $\mathcal{L}_{\mathrm{EN}}$ and the fit result at $m/n = 1/16$. $\bar{E}/n = 1/2048, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 17：** (a) 固定 $\bar{E}/n$ 时由式 (51) 预测的被表征损失 $\mathcal{L}_{\mathrm{rep}}$。将 $m$ 重标度为 $m/n$ 后，损失曲线发生塌缩。(b) 不同 $n$ 下的 EN 模型损失 $\mathcal{L}_{\mathrm{EN}}$ 及其在 $n \to \infty$ 时的渐近值。对每个 $m/n$，我们用 $\mathcal{L}_{\mathrm{EN}} = A + B n^\alpha$ 拟合 $\mathcal{L}_{\mathrm{EN}}(n)$。若拟合与损失吻合良好，则采用拟合参数 $A$ 作为渐近值；否则采用测得的最小损失作为实验渐近值（真实渐近值的一个上界）。圆圈标出了基于拟合结果的数据点。(c) $m/n = 1/16$ 时的 $\mathcal{L}_{\mathrm{EN}}$ 及其拟合结果。$\bar{E}/n = 1/2048, \sigma_v = \frac{1}{\sqrt{3}}$。

We then decrease $\bar{E}/n$ to approach the limit $1 \ll \bar{E} \ll n$. Based on the result of the original toy model, we rescale the loss $\mathcal{L}$ to $\mathcal{L} \cdot n / \bar{E}$, and the width $m$ to $m / (\bar{E} \log \frac{n}{\bar{E}})$ or equivalently $m/m^*$. For $\mathcal{L}_{\mathrm{rep}}$ predicted by Eq. (51), the loss curves collapse well at small $m$; at large $m$, due to the finite size effect (as $m$ reaches $n$, the loss decays toward $0$), the loss curves deviate (Fig. 18a). The asymptotic values of $\mathcal{L}_{\mathrm{EN}}$ show similar behaviors (Fig. 18b). As $\bar{E}/n$ approaches $0$, the asymptotic values of $\mathcal{L}_{\mathrm{EN}}$ converge to the predicted limiting value $\lim_{\bar{E}/n \to 0} \lim_{n \to \infty} \mathcal{L}_{\mathrm{rep}}$. We therefore conclude that in the limit $1 \ll \bar{E} \ll n$, the EN model loss $\mathcal{L}_{\mathrm{EN}}$ converges to the predicted $\mathcal{L}_{\mathrm{rep}}$.

随后，我们减小 $\bar{E}/n$ 以逼近 $1 \ll \bar{E} \ll n$ 极限。基于原始玩具模型的结果，我们将损失 $\mathcal{L}$ 重标度为 $\mathcal{L} \cdot n / \bar{E}$，并将宽度 $m$ 重标度为 $m / (\bar{E} \log \frac{n}{\bar{E}})$ 或等价地重标度为 $m/m^*$。对于式 (51) 预测的 $\mathcal{L}_{\mathrm{rep}}$，损失曲线在小 $m$ 处塌缩良好；而在大 $m$ 处，由于有限尺寸效应（当 $m$ 接近 $n$ 时，损失衰减趋向于 $0$），损失曲线发生偏离（图 18a）。$\mathcal{L}_{\mathrm{EN}}$ 的渐近值表现出相似的行为（图 18b）。随着 $\bar{E}/n$ 趋近于 $0$，$\mathcal{L}_{\mathrm{EN}}$ 的渐近值收敛至预测的极限值 $\lim_{\bar{E}/n \to 0} \lim_{n \to \infty} \mathcal{L}_{\mathrm{rep}}$。因此我们得出结论：在极限 $1 \ll \bar{E} \ll n$ 下，EN 模型损失 $\mathcal{L}_{\mathrm{EN}}$ 收敛于所预测的 $\mathcal{L}_{\mathrm{rep}}$。

**Figure 18:** (a) The represented loss $\mathcal{L}_{\mathrm{rep}}$ predicted by Eq. (51) at different $\bar{E}/n$. $n$ is large enough so that the large-$n$ collapse happens. (b) The asymptotic values of the EN model loss $\mathcal{L}_{\mathrm{EN}}$ at different $\bar{E}/n$. Experimental asymptotic values are obtained by the extrapolation described in Fig. 17. The red dashed curve is the limiting value $\lim_{\bar{E}/n \to 0} \lim_{n \to \infty} \mathcal{L}_{\mathrm{rep}}$ computed numerically from Eq. (51). $\sigma_v = \frac{1}{\sqrt{3}}$.

**图 18：** (a) 不同 $\bar{E}/n$ 下由式 (51) 预测的被表征损失 $\mathcal{L}_{\mathrm{rep}}$，其中 $n$ 足够大以保证大 $n$ 塌缩发生。(b) 不同 $\bar{E}/n$ 下 EN 模型损失 $\mathcal{L}_{\mathrm{EN}}$ 的渐近值。实验渐近值通过图 17 所述的外推方法获得。红色虚线为由式 (51) 数值计算得到的极限值 $\lim_{\bar{E}/n \to 0} \lim_{n \to \infty} \mathcal{L}_{\mathrm{rep}}$。$\sigma_v = \frac{1}{\sqrt{3}}$。

All analyses in this section use the EN model. Nevertheless, all results hold for the original toy model in the full-representation phase (see Sec. C.1.3). We also expect these results to be valid for $\mathcal{L}_{\mathrm{rep}}$ in partial-representation phase, because $s_i$ and $b_i$ of represented features are highly clustered in that phase. Together with Sec. C.1.3, this shows that the gap between the partial RP prediction and the trained loss in the full-representation phase (Fig. 3) is a finite size effect: it arises from the non-Gaussian crosstalk noise at finite $m/n$, and vanishes in the limit $1 \ll \bar{E} \ll n$.

本节中的所有分析均基于 EN 模型，但所有结论对处于完整表征相中的原始玩具模型同样成立（见第 C.1.3 节）。我们也预期这些结论对部分表征相中的 $\mathcal{L}_{\mathrm{rep}}$ 同样有效，因为在部分表征相中被表征特征的 $s_i$ 与 $b_i$ 同样高度聚集。结合第 C.1.3 节的结果，这表明在完整表征相中部分随机投影（Partial RP）预测与训练损失之间的差距（图 3）是一种有限尺寸效应：它源于有限 $m/n$ 下的非高斯串扰噪声，并在 $1 \ll \bar{E} \ll n$ 极限下消失。

#### C.2 Exchangeable Correlated Features ｜ C.2 可交换相关特征

**C.2.1 Generation of Exchangeable Correlated Features ｜ C.2.1 可交换相关特征的生成**

In this section, we describe the method to generate $\boldsymbol{u}$ for exchangeable correlated features. The generation consists of:

1. Generating $E$, the number of active features in the input, following a discrete distribution $\{P_E\}$, where $P_E$ is the probability that $E$ active features occur.
2. Randomly selecting $E$ features uniformly at random. Selected features are set active, and the rest are inactive.
在本节中，我们介绍为可交换相关特征生成 $\boldsymbol{u}$ 的方法。生成过程包含两步：

1. 按照离散分布 $\{P_E\}$ 生成输入中的激活特征数量 $E$，其中 $P_E$ 表示出现 $E$ 个激活特征的概率。
2. 等概率随机抽取 $E$ 个特征。被选中的特征设为激活态，其余特征设为非激活态。
The probability array $\{P_E\}$ is tunable, and is not uniquely determined by its mean $\bar{E}$ and variance $\sigma_E^2$. We restrict ourselves to the setup of Pólya–Eggenberger urn (Johnson & Kotz, 1977). Under this setup, $\sigma_E$ has four regimes with different $\{P_E\}$ implementation. At $\sigma_E = 0$, the distribution degenerates to a delta at $\bar{E}$:

概率数组 $\{P_E\}$ 是可调的，并不能由其均值 $\bar{E}$ 与方差 $\sigma_E^2$ 唯一确定。我们将讨论限定在 Pólya–Eggenberger 坛子模型（Johnson & Kotz, 1977）的设定下。在此设定下，$\sigma_E$ 对应四个不同 $\{P_E\}$ 实现的区间。当 $\sigma_E = 0$ 时，该分布退化为位于 $\bar{E}$ 处的狄拉克 $\delta$ 分布：

$$
P_E = \delta_{E, \bar{E}}. \tag{141}
$$

At $\sigma_E = \sigma_E^{\mathrm{bin}} = \sqrt{\bar{E}\left(1 - \frac{\bar{E}}{n}\right)}$, the distribution is just binomial distribution:

当 $\sigma_E = \sigma_E^{\mathrm{bin}} = \sqrt{\bar{E}\left(1 - \frac{\bar{E}}{n}\right)}$ 时，该分布恰好为二项分布：

$$
P_E = \binom{n}{E} \cdot \left(\frac{\bar{E}}{n}\right)^E \left(1 - \frac{\bar{E}}{n}\right)^{n-E}. \tag{142}
$$

Features are activated independently in this case. In the range $0 < \sigma_E < \sigma_E^{\mathrm{bin}}$, the activation number $E$ follows hypergeometric distribution:

在此情形下，各特征独立激活。在区间 $0 < \sigma_E < \sigma_E^{\mathrm{bin}}$ 内，激活数量 $E$ 服从超几何分布：

$$
P_E = \frac{\binom{K}{E}\binom{N-K}{n-E}}{\binom{N}{n}}, \quad \text{for } E \in \{\max(0, n + K - N), \dots, \min(n, K)\}, \tag{143}
$$

where

其中

$$
N \equiv \frac{n - (\sigma_E / \sigma_E^{\mathrm{bin}})^2}{1 - (\sigma_E / \sigma_E^{\mathrm{bin}})^2}, \tag{144}
$$

$$
K \equiv \frac{\bar{E}}{n} N. \tag{145}
$$

In the range $0 < \sigma_E^{\mathrm{bin}} < \sigma_E$, the activation number $E$ follows beta-binomial distribution:

在区间 $0 < \sigma_E^{\mathrm{bin}} < \sigma_E$ 内，激活数量 $E$ 服从 Beta-二项分布：

$$
P_E = \binom{n}{E} \frac{B(E + \alpha, n - E + \beta)}{B(\alpha, \beta)}, \tag{146}
$$

where

其中

$$
B(x, y) = \frac{\Gamma(x)\Gamma(y)}{\Gamma(x + y)}, \tag{147}
$$

$$
\alpha = \frac{\bar{E}}{n} \frac{(\sigma_E / \sigma_E^{\mathrm{bin}})^2 - n}{1 - (\sigma_E / \sigma_E^{\mathrm{bin}})^2}, \tag{148}
$$

$$
\beta = \left(1 - \frac{\bar{E}}{n}\right) \frac{(\sigma_E / \sigma_E^{\mathrm{bin}})^2 - n}{1 - (\sigma_E / \sigma_E^{\mathrm{bin}})^2}. \tag{149}
$$

Following this setup, the possible $\sigma_E$ ranges from $0$ to $\sqrt{\bar{E}(n - \bar{E})}$. We restrict $\sigma_E$ to be of order $\bar{E}$.

在此设定下，$\sigma_E$ 可能的取值范围为 $0$ 到 $\sqrt{\bar{E}(n - \bar{E})}$。我们将 $\sigma_E$ 限制在 $\bar{E}$ 的量级。

**C.2.2 Effect of** $\sigma_E$ **｜ C.2.2** $\sigma_E$ **的影响**

We test various $\bar{E}$ and $\sigma_E$, with $\sigma_E^2 \le 200$, and show $\bar{E} = 20$ as a representative example; other values of $\bar{E}$ give qualitatively the same results. In the parameter range we test, the phase transition from partial representation to full representation remains valid (Fig. 19). Toy model experiment shows that the critical width $m^*$ grows with $\sigma_E$. This trend is captured by partial RP approximation (Fig. 20). In the full-representation phase, the loss grows with $\sigma_E^2$ approximately linearly at small $\sigma_E^2$, as predicted in Sec. A.4.3; at larger $\sigma_E^2$, the growth becomes slightly nonlinear (Fig. 21). In the partial-representation phase, since the loss is dominated by unrepresented features, it is insensitive to $\sigma_E$.

我们测试了多组 $\bar{E}$ 与 $\sigma_E$（满足 $\sigma_E^2 \le 200$），并以 $\bar{E} = 20$ 作为代表性示例展示；其他 $\bar{E}$ 取值在定性上给出相同的结果。在我们测试的参数范围内，从部分表征相到完整表征相的相变依然成立（图 19）。玩具模型实验表明，临界宽度 $m^*$ 随 $\sigma_E$ 增大而增大，这一趋势被部分随机投影（Partial RP）近似所捕捉（图 20）。在完整表征相中，当 $\sigma_E^2$ 较小时，损失随 $\sigma_E^2$ 近似线性增长，与第 A.4.3 节的预测一致；而在较大的 $\sigma_E^2$ 下，增长略呈非线性（图 21）。在部分表征相中，由于损失由未被表征的特征主导，因此对 $\sigma_E$ 不敏感。

We expect the representation behavior will be qualitatively different at large enough $\sigma_E$. For example, when $\sigma_E$ reaches its upper bound, all features can only fire together, hence one vector is enough to represent the firing states of all features. If $\sigma_v$ also vanishes, a model with width $1$ can recover all inputs. But the representation behavior at large $\sigma_E$ lies beyond the scope of this paper.

我们预期当 $\sigma_E$ 足够大时，表征行为会出现定性上的不同。例如，当 $\sigma_E$ 达到其上界时，所有特征只能同时激活，因此只需一个向量即可表征所有特征的激活状态。若 $\sigma_v$ 也为零，则宽度为 $1$ 的模型就能精确恢复所有输入。但大 $\sigma_E$ 下的表征行为超出了本文的讨论范围。

**Figure 19:** The distribution of $s_i$ and $b_i$ of each feature. Sample points at small $m$ form two clusters while at large $m$ they form one cluster. Different panels are distributions at different $\sigma_E^2$. $\bar{E} = 20, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 19：** 每个特征的 $s_i$ 与 $b_i$ 分布。小 $m$ 时的样本点形成两个簇，而大 $m$ 时合并为一个簇。不同子图对应不同 $\sigma_E^2$ 下的分布。$\bar{E} = 20, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

**Figure 20:** Phase diagram of $r/n$ as a function of $m$ and $\sigma_E^2$. The red dashed curve is the critical width $m^*$ predicted by partial RP approximation. The critical width $m^*$ increases with $\sigma_E^2$. $\bar{E} = 20, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 20：** $r/n$ 关于 $m$ 与 $\sigma_E^2$ 的相图。红色虚线为部分随机投影（Partial RP）近似预测的临界宽度 $m^*$。临界宽度 $m^*$ 随 $\sigma_E^2$ 增大而增大。$\bar{E} = 20, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

**Figure 21:** (a) The loss $\mathcal{L}$ as a function of $m$ at different $\sigma_E$. In full-representation phase, the loss $\mathcal{L}$ increases with $\sigma_E$. (b) The loss $\mathcal{L}$ at $m = 500$, which is greater than the critical width. In full-representation phase, the loss $\mathcal{L}$ is approximately linear in $\sigma_E^2$. $\bar{E} = 20, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 21：** (a) 不同 $\sigma_E$ 下损失 $\mathcal{L}$ 随 $m$ 的变化曲线。在完整表征相中，损失 $\mathcal{L}$ 随 $\sigma_E$ 增大而增大。(b) 处于大于临界宽度的 $m = 500$ 处的损失 $\mathcal{L}$。在完整表征相中，损失 $\mathcal{L}$ 关于 $\sigma_E^2$ 近似呈线性关系。$\bar{E} = 20, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

#### C.3 Independent Features with Unequal Firing Probabilities ｜ C.3 具有不等激活概率的独立特征

**C.3.1 Applicable Range of** $\epsilon_p$ **and Bias Behavior ｜ C.3.1** $\epsilon_p$ **的适用范围与偏置行为**

With power-law firing probabilities $p_i = A i^{-\epsilon_p}$, the prefactor is fixed by $\sum_i p_i = \bar{E}$, i.e., $A = \bar{E}/H_n(\epsilon_p)$ with $H_n(\epsilon_p) \equiv \sum_{i=1}^n i^{-\epsilon_p}$. Since $p_1 = A$ is a probability, we require $p_1 < 1$, i.e., $H_n(\epsilon_p) > \bar{E}$. Because $H_n(\epsilon_p)$ decreases with $\epsilon_p$, this condition sets an upper bound on $\epsilon_p$ at given $\bar{E}$ and $n$. For $n = 10000$, the bound is $\epsilon_p < 0.995$ at $\bar{E} = 10$ and $\epsilon_p < 0.70$ at $\bar{E} = 50$, while at $\bar{E} = 1$ any $\epsilon_p$ is allowed. We therefore use $\bar{E} = 1$ to probe large $\epsilon_p$ (Fig. 22).

对于幂律激活概率 $p_i = A i^{-\epsilon_p}$，前因子由 $\sum_i p_i = \bar{E}$ 确定，即 $A = \bar{E}/H_n(\epsilon_p)$，其中 $H_n(\epsilon_p) \equiv \sum_{i=1}^n i^{-\epsilon_p}$。由于 $p_1 = A$ 是一个概率，我们要求 $p_1 < 1$，即 $H_n(\epsilon_p) > \bar{E}$。因为 $H_n(\epsilon_p)$ 随 $\epsilon_p$ 单调递减，这一条件在给定 $\bar{E}$ 与 $n$ 时对 $\epsilon_p$ 施加了一个上界。对于 $n = 10000$，当 $\bar{E} = 10$ 时上界为 $\epsilon_p < 0.995$，当 $\bar{E} = 50$ 时上界为 $\epsilon_p < 0.70$，而当 $\bar{E} = 1$ 时任意 $\epsilon_p$ 均被允许。因此，我们使用 $\bar{E} = 1$ 来探测大 $\epsilon_p$ 区间（图 22）。

The transition from partial to full representation persists only for moderate $\epsilon_p$ (Fig. 22). At small $\epsilon_p$, the distribution of $s_i$ at small $m$ is clearly bimodal: frequent features form a band with $s_i$ of order $1$, and rare features form a band with nearly vanishing $s_i$. As $\epsilon_p$ increases, the two bands approach each other. At large $\epsilon_p$ (e.g., $\epsilon_p = 2$), they merge even at small $m$: $s_i$ varies continuously with $i$, and features can no longer be divided into represented and unrepresented groups. In this regime, the partial representation and the partial RP approximation built on it no longer apply. Empirically, the transition remains well defined for $\epsilon_p \lesssim 1$.

从部分表征到完整表征的相变仅在适中的 $\epsilon_p$ 下才存在（图 22）。在小 $\epsilon_p$ 时，小 $m$ 下 $s_i$ 的分布呈明显的双峰结构：高频特征形成一条 $s_i$ 处于 $1$ 量级的带，而低频特征形成一条 $s_i$ 几乎为零的带。随着 $\epsilon_p$ 增大，两条带彼此靠拢。在大 $\epsilon_p$（例如 $\epsilon_p = 2$）时，即使在很小的 $m$ 下两者也已合并：$s_i$ 随 $i$ 连续变化，特征不再能够清晰地划分为被表征组和未被表征组。在这一区间内，部分表征以及建立在其上的部分随机投影（Partial RP）近似均不再适用。经验上，该相变在 $\epsilon_p \lesssim 1$ 时仍保持良好定义。

**Figure 22:** Distributions of $s_i$ at different $\epsilon_p$. At small $\epsilon_p$, the distribution of $s_i$ show clear bimodality at small $m$; at large $\epsilon_p$, the two bands of $s_i$ merge at small $m$, and features cannot be divided into represented and unrepresented groups. $\bar{E} = 1, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 22：** 不同 $\epsilon_p$ 下 $s_i$ 的分布。在小 $\epsilon_p$ 时，$s_i$ 的分布在小 $m$ 下呈现清晰的双峰性；在大 $\epsilon_p$ 时，$s_i$ 的两条带在小 $m$ 下即已合并，特征无法被划分为被表征组和未被表征组。$\bar{E} = 1, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

Within this range, the biases behave in the same way as the norms (Fig. 23). At small $m$, the pairs $(s_i, b_i)$ form two clusters, corresponding to represented and unrepresented features; at large $m$, they merge into one. Unlike the uniform case (Fig. 2b), the represented cluster is elongated rather than point-like, reflecting the $p_i$-dependent norms and biases (Fig. 6). Along this cluster, $b_i$ decreases as $s_i$ increases, consistent with the perturbative result that more frequent features have smaller norms and larger biases (Eq. (135)). The elongation grows with $\epsilon_p$.

在此范围内，偏置的行为与范数相同（图 23）。在小 $m$ 时，参数对 $(s_i, b_i)$ 形成两个簇，分别对应被表征特征与未被表征特征；在大 $m$ 时，它们合并为一个簇。与均匀情形（图 2b）不同，被表征簇呈拉长状而非点状，这反映了依赖于 $p_i$ 的范数与偏置（图 6）。沿着该簇，$b_i$ 随 $s_i$ 增大而减小，这与微扰结果一致，即更频繁的特征具有更小的范数和更大的偏置（式 (135)）。这种拉长程度随 $\epsilon_p$ 的增大而增强。

**Figure 23:** The distribution of $s_i$ and $b_i$ of each feature. Sample points at small $m$ form two clusters while at large $m$ they form one cluster. Different panels are distributions at different $\epsilon_p$. $\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$.

**图 23：** 每个特征的 $s_i$ 与 $b_i$ 分布。小 $m$ 时的样本点形成两个簇，而大 $m$ 时合并为一个簇。不同子图对应不同 $\epsilon_p$ 下的分布。$\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{\sqrt{3}}$。

**C.3.2 Comparison with the Perturbation Analysis ｜ C.3.2 与微扰分析的对比**

We compare the perturbation analysis of Sec. A.5 with trained models. We only test the full-representation phase, where the baseline of Sec. A.5.2 (all features represented) applies. The linear-response coefficients in Eq. (131) are evaluated at the uniform solution and depend only on $\bar{E}$, $m$, $n$ and $\sigma_v$, not on $\epsilon_p$; the data exponent only sets the deviations $\delta p_i$. It therefore suffices to test a single $\epsilon_p$. Here we show results at $\epsilon_p = 0.2, \sigma_v = \frac{1}{3}$.

我们将第 A.5 节的微扰分析与训练得到的模型进行对比。我们仅测试完整表征相，因为第 A.5.2 节的基准解（所有特征均被表征）仅适用于该相。式 (131) 中的线性响应系数是在均匀解处计算的，仅依赖于 $\bar{E}$、$m$、$n$ 和 $\sigma_v$，而不依赖于 $\epsilon_p$；数据指数仅决定偏离量 $\delta p_i$。因此，测试单个 $\epsilon_p$ 即已足够。此处我们展示 $\epsilon_p = 0.2, \sigma_v = \frac{1}{3}$ 时的结果。

We first test Eq. (117), which relates the overlaps of a feature to its leverage score. Keeping the constant term in Eq. (114) and dropping only the term $h_i \mathrm{Var}_i^V \sigma_j^2$, the sum of squared overlaps of feature $i$ is $1/h_i - 1$. Fig. 24 compares the measured variance of $c_{ij}$ over $j \neq i$ with $(1/h_i - 1)/(n - 1)$ for each feature. The two agree across all features, so the neglected term is small and Eq. (117) holds in trained models under non-uniformity.

我们首先检验将特征重叠与其杠杆分数（leverage score）关联起来的式 (117)。保留式 (114) 中的常数项而仅舍去 $h_i \mathrm{Var}_i^V \sigma_j^2$ 项时，特征 $i$ 的平方重叠之和为 $1/h_i - 1$。图 24 对每个特征比较了实测的 $c_{ij}$ 在 $j \neq i$ 上的方差与 $(1/h_i - 1)/(n - 1)$。二者在所有特征上均高度吻合，说明被忽略的项很小，且式 (117) 在非均匀条件下的训练模型中成立。

**Figure 24:** Test of Eq. (117) in the trained model. Each point is one feature. The horizontal axis is $(\frac{1}{h_i} - 1)/(n - 1)$, and the vertical axis is the variance of $c_{ij}$ over $i \neq j$. The red dashed line is $x = y$. $\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{3}, \epsilon_p = 0.2, m = 1000$.

**图 24：** 在训练模型中对式 (117) 的检验。每个点代表一个特征。横轴为 $(\frac{1}{h_i} - 1)/(n - 1)$，纵轴为 $c_{ij}$ 在 $i \neq j$ 上的方差。红色虚线为 $x = y$。$\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{3}, \epsilon_p = 0.2, m = 1000$。

We then compare the responses of $s_i$, $b_i$ and $h_i$ with Eq. (131) (Fig. 25). At all tested widths, the signs of the responses agree with Eq. (135): $s_i$ decreases, while $b_i$ and $h_i$ increase with $p_i$. The measured $h_i$ are also centered at the baseline value $h_0 = m/n$. The magnitudes, however, are overestimated. The measured responses are also nonlinear in $p_i$. This is expected, since $p_i$ reaches about $5 p_0$, far outside the range $|\delta p_i| \ll p_0$ of the linear expansion (Sec. A.5.3). The perturbation analysis thus captures the direction of the adaptation to non-uniformity, but not its magnitude.

随后，我们将 $s_i$、$b_i$ 和 $h_i$ 的响应与式 (131) 进行对比（图 25）。在所有测试宽度下，响应的符号均与式 (135) 一致：随 $p_i$ 增大，$s_i$ 减小，而 $b_i$ 和 $h_i$ 增大。测得的 $h_i$ 也以基准值 $h_0 = m/n$ 为中心。然而，响应的幅度被高估了，且实测响应关于 $p_i$ 呈非线性。这在预期之中，因为 $p_i$ 最高可达约 $5 p_0$，远远超出线性展开的适用范围 $|\delta p_i| \ll p_0$（见第 A.5.3 节）。因此，微扰分析准确捕捉了表征适应非均匀性的方向，但未能准确预测其幅度。

**Figure 25:** Norms $s_i$ (top row), biases $b_i$ (middle row), and leverage scores $h_i$ (bottom row) as functions of the firing probability $p_i$ at different $m$. Each point is one feature. The red dashed lines are the linear-response predictions of Eq. (131) around the uniform solution. The predictions capture the signs of the responses but overestimate their magnitudes. $\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{3}, \epsilon_p = 0.2$.

**图 25：** 不同 $m$ 下，范数 $s_i$（第一行）、偏置 $b_i$（第二行）和杠杆分数（leverage score）$h_i$（第三行）随激活概率 $p_i$ 的变化。每个点代表一个特征。红色虚线为围绕均匀解由式 (131) 给出的线性响应预测。该预测捕捉到了响应的符号，但高估了其幅度。$\bar{E} = 10, n = 10000, \sigma_v = \frac{1}{3}, \epsilon_p = 0.2$。
