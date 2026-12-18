# D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律

> Notion 原页：https://www.notion.so/43951f3253a981da9bf5feec5b2e2612

> 🧭 **为什么大语言模型的损失随模型宽度呈现跨数据分布的稳健幂律下降？表征叠加产生的几何干扰如何导出普适的** $1/m$ **神经缩放律？**  Why does LLM loss decay as a robust power law with model width across data distributions, and how does geometric interference under representation superposition yield a universal $1/m$ neural scaling law?

- **英文标题 · 会议/年份**：*Superposition Yields Robust Neural Scaling* · NeurIPS 2025 (Oral)
- **作者**：Yizhou Liu, Ziming Liu, Jeff Gore (Massachusetts Institute of Technology)
- **原文链接**：[https://arxiv.org/abs/2505.10465](https://arxiv.org/abs/2505.10465) ｜ 代码仓库：[https://github.com/liuyz0/SuperpositionScaling](https://github.com/liuyz0/SuperpositionScaling)
- **DOI / arXiv**：arXiv:2505.10465v4 [cs.LG] (29 Nov 2025)
- **形式与 PDF 状态**：37 页完整英文原版 PDF（正文 1–10 页，参考文献 11–14 页，NeurIPS Checklist 14–20 页，数学与实验附录 A–D 21–37 页；已完整通读并逐行核验，本地存档于 `SMT-emergence-papers/originals/D18-liu-liu-gore-2025-superposition-scaling.pdf`）
- **全文中英双语对照**：本页末尾已附原文完整左英右中双栏对照（Abstract、§§1–5、Acknowledgments 与附录 A–D 全部内容、Figs. 1–23 与全部公式，直接排版于 Notion 页内，未额外制作 PDF）。
- **专题导航**：**专题导航**　[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md)　·　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[D｜涌现的边界](README.md)
> 📎 *pdf: `D18-liu-liu-gore-2025-superposition-scaling-bilingual.pdf`* — 中英双语精读 · Bilingual reading guide (16 pp.) （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper (37 pp.)</summary>

> 📎 *pdf: `D18-liu-liu-gore-2025-superposition-scaling.pdf`* — Superposition Yields Robust Neural Scaling （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

**1. Research Question / 研究问题**　Section 1, pp. 1–3

Empirical neural scaling laws show that the loss of large language models (LLMs) decays smoothly as a power law with model size, data, and compute across architectures and domains. However, prior mechanistic theories—such as manifold approximation, kernel/NTK spectral decay, or discrete skill-quantization models—typically predict power-law scaling only when the underlying data spectrum or skill frequency itself follows a power law, with scaling exponents sensitively determined by data statistics. Observing that LLMs must embed tens of thousands of tokens (and even more latent concepts) into hidden spaces of at most a few thousand dimensions ($m \ll n$), the authors ask: **How does representation superposition influence the loss scaling with model dimension (width)** $m$**? Across varying degrees of superposition and feature frequency distributions, when does loss follow a power law, and what determines the scaling exponent** $\alpha_m$**?**

经验神经缩放律表明，大语言模型（LLM）的损失在不同架构与任务中均随模型规模、数据量和计算量呈平滑的幂律下降。然而，既有机制理论（如流形逼近、核/NTK 谱衰减或离散技能量化模型）通常只有在底层数据谱或技能频率本身服从幂律时才预测出幂律损失，且缩放指数对数据统计极为敏感。作者注意到，LLM 必须将数万个 token（乃至更多抽象概念）嵌入至多几千维的隐空间中（$m \ll n$），表征本身构成核心瓶颈。由此论文提出核心问题：**表征叠加如何影响损失随模型维度（宽度）**$m$ **的缩放行为？在不同叠加程度与特征频率分布下，损失何时呈现幂律？若呈现幂律，其缩放指数** $\alpha_m$ **由何决定？**

**2. Intuition / 核心直觉**　Section 1 & Section 3, pp. 2–3, 6–8, Figs. 1–2

The core geometric dichotomy contrasts two regimes of packing $n$ features into an $m$-dimensional hidden space ($m \ll n$). In the **weak superposition** (or no-superposition) regime, the model allocates orthogonal axes strictly to the top $\sim m$ most frequent features and discards the remaining $n - m$ features. Loss therefore comes entirely from *omitted tail features*, so its scaling directly mirrors the tail integral of the feature frequency distribution ("power law in, power law out"). In the **strong superposition** regime, nonlinearity (ReLU with negative biases in the toy model, or Softmax in LLMs) performs interference cancellation / error correction, enabling the network to embed almost all $n$ features simultaneously as non-orthogonal vectors. Loss now stems from *pairwise geometric interference* proportional to squared overlaps $(W_i \cdot W_j)^2$. Because any collection of $\nu \gg m$ nearly isotropic unit vectors in $\mathbb{R}^m$—whether random on the sphere or maximally separated as an Equiangular Tight Frame (ETF) hitting the Welch bound—inevitably has mean squared overlap $\sim 1/m$, loss acquires a distribution-robust $1/m$ scaling whenever feature frequencies are not overly skewed.

核心直觉在于将 $n$ 个特征装入 $m$ 维隐空间（$m \ll n$）时存在两种截然不同的几何体制。在**弱叠加（或无叠加）体制**下，模型将正交坐标轴严格分配给频率最高的约 $m$ 个特征，完全舍弃其余 $n - m$ 个特征；此时损失完全来源于*被忽略的尾部特征*，其缩放律直接复刻特征频率分布的尾部积分（即“幂律进，幂律出”）。在**强叠加体制**下，非线性激活（Toy model 中的 ReLU 与负偏置，或 LLM 中的 Softmax）起到抗干扰与纠错作用，使网络得以用非正交向量同时表征几乎全部 $n$ 个特征；此时损失不再来自遗漏，而是源于向量间*成对几何干扰*，正比于平方重叠 $(W_i \cdot W_j)^2$。无论在球面上随机分布还是达到 Welch 界的等角紧框架（ETF），只要 $\mathbb{R}^m$ 中近似各向同性的单位向量数 $\nu \gg m$，其均方重叠必然按 $1/m$ 缩放；因此只要特征频率不过度偏斜，损失便涌现出对数据分布不敏感的稳健 $1/m$ 缩放律。

**3. Mathematical Framework / 数学框架**　Section 2, pp. 3–5, Eqs. (1)–(3); Appendix A, pp. 21–22

Building on Anthropic's toy model of superposition, each input $x \in \mathbb{R}^n$ consists of $n$ independent sparse atomic features with decreasing activation frequencies $p_1 \ge p_2 \ge \dots \ge p_n$:

$$
x_i = u_i v_i, \quad u_i \sim \mathrm{Bernoulli}(p_i), \quad v_i \sim U(0, 2), \quad E = \sum_{i=1}^n p_i.
$$

A tied-weight ReLU autoencoder with $W \in \mathbb{R}^{n \times m}$ and $b \in \mathbb{R}^n$ maps $h = W^\top x$ and reconstructs $y = \mathrm{ReLU}(W h + b)$ to minimize $L = \langle \|y - x\|_2^2 \rangle_x$, where the $i$-th row $W_i \in \mathbb{R}^m$ is the representation vector of feature $i$. To continuously tune superposition independently of data sparsity, the authors introduce decoupled weight decay ($\gamma \ge 0$) and unit-norm weight growth ($\gamma < 0$):

$$
W_{i,t+1} = \begin{cases} W_{i,t} - \eta_t \gamma W_{i,t}, & \gamma \ge 0, \\ W_{i,t} - \eta_t \gamma W_{i,t}\left(1/\|W_{i,t}\|_2 - 1\right), & \gamma < 0. \end{cases}
$$

Two order parameters quantify the representational regime: the **fraction of represented features** $\phi_{1/2} = |\{i : \|W_i\|_2 > 1/2\}|/n$ (weak superposition: $\phi_{1/2} \sim m/n$; strong superposition: $\phi_{1/2} \approx 1 \gg m/n$) and, within strong superposition, the **fraction of strongly represented features** $\phi_1 = |\{i : \|W_i\|_2 > 1\}|/n$, empirically bounded near the real ETF Gerzon limit $m^2/(2n)$.

基于 Anthropic 的叠加玩具模型，输入 $x \in \mathbb{R}^n$ 由 $n$ 个相互独立、激活频率按秩递减的稀疏原子特征构成：$x_i = u_i v_i$（$u_i \sim \mathrm{Bernoulli}(p_i)$，$v_i \sim U(0, 2)$），期望激活数（激活密度）为 $E = \sum_{i=1}^n p_i$。绑定权重的 ReLU 自编码器以 $W \in \mathbb{R}^{n \times m}$ 和 $b \in \mathbb{R}^n$ 执行编码 $h = W^\top x$ 与解码 $y = \mathrm{ReLU}(Wh + b)$，最小化均方重构损失 $L = \langle \|y - x\|_2^2 \rangle_x$，其中 $W$ 的第 $i$ 行 $W_i \in \mathbb{R}^m$ 即特征 $i$ 的隐空间表征向量。为了在不改变数据稀疏度的前提下连续调控叠加程度，作者在 AdamW 中引入解耦权重衰减（$\gamma \ge 0$）与单位球面权重增长（$\gamma < 0$，对应对 $(\|W_{i,t}\|_2 - 1)^2$ 做梯度下降）。论文定义了两个序参量来刻画叠加相态：**已表征特征比例** $\phi_{1/2} = |\{i : \|W_i\|_2 > 1/2\}|/n$（弱叠加态满足 $\phi_{1/2} \sim m/n$，强叠加态满足 $\phi_{1/2} \approx 1 \gg m/n$），以及强叠加态内部的**强表征特征比例** $\phi_1 = |\{i : \|W_i\|_2 > 1\}|/n$（经验上位于 $m/n$ 之上并受实空间 ETF 的 Gerzon 上界 $m^2/(2n)$ 附近所限）。

**4. Methodology / 研究方法**　Section 2–3, Appendices B–C, pp. 4–9, 22–25

The study combines three complementary layers of analysis. First, **large toy models** ($n = 10240$, $m \in \{2^3, \dots, 2^{10}\}$, $E=1$, batch size $2048$, $20000$ AdamW steps with fresh online samples) test scaling across two orders of magnitude under exponential ($p_i \propto e^{-i/400}$), power-law ($p_i \propto i^{-1.2}$), and linear ($p_i \propto n - i$) frequency decays at $\gamma = -1.0$ (strong) vs. $\gamma = 0.1$ (weak). Second, **small toy models** ($n = 1000$, $m \in \{10, 15, 25, 39, 63, 100\}$ and an additional $m \in [50, 150]$ check where $m^2/2 > n$) perform a systematic 2D phase scan over 10 values of $\gamma \in [-1, 1]$ and 17 power-law exponents $\alpha \in [0, 2]$, plus a sparsity scan over 9 activation densities $E$ at $\alpha = 1$. Third, **empirical LLM evaluation** examines four open-source families—OPT (125M–66B), GPT-2 (base–XL), Qwen2.5 (0.5B–72B), and Pythia (70M–12B)—across four corpora (Wikitext-103, Pile-10k, C4, BookCorpus; $10000$ segments up to $2048$ tokens each), measuring LM head row norms, exact pairwise normalized overlaps, token frequency exponents (over $10^6$ tokens per tokenizer–dataset pair), and joint nonlinear fits of $L = C_m / m^{\alpha_m} + L_{\setminus m}$ alongside Chinchilla parameter-width scaling.

研究方法结合了三个层次的系统实验与分析。第一，**大尺度玩具模型**（$n = 10240$，$m$ 从 $2^3$ 指数递增至 $2^{10}$，$E = 1$，每步在线采样新批次）分别在指数衰减（$p_i \propto e^{-i/400}$）、幂律衰减（$p_i \propto i^{-1.2}$）和线性衰减（$p_i \propto n - i$）三种频率分布下，对比强叠加（$\gamma = -1.0$）与弱叠加（$\gamma = 0.1$）跨两个数量级的损失缩放。第二，**小尺度玩具模型**（$n = 1000$，$m \in \{10, 15, 25, 39, 63, 100\}$，并补充 $m \in [50, 150]$ 以检验 $m^2/2 > n$ 区域）在 10 个权重衰减值 $\gamma \in [-1, 1]$ 与 17 个数据指数 $\alpha \in [0, 2]$ 上开展二维相图扫描，并在 $\alpha = 1$ 下扫描 9 组激活密度 $E$。第三，**真实开源 LLM 实证分析**覆盖 OPT（125M–66B）、GPT-2（base–XL）、Qwen2.5（0.5B–72B）和 Pythia（70M–12B）四个家族，在 Wikitext-103、Pile-10k、C4、BookCorpus 四个数据集上计算语言模型头（LM head）的行范数分布、成对归一化均方重叠、百万级 token 的词频幂律指数，并用 18 参数联合模型 $L = C_m / m^{\alpha_m} + L_{\setminus m}$ 拟合损失与宽度的关系，同时对照 Chinchilla 缩放律进行交叉检验。

**5. Key Derivations / 关键推导**　Section 3.1–3.2, Appendix A.1–A.2, pp. 6–8, 21–22, 33

1. **Weak Superposition Loss (Eq. 4 & Eq. 14)**: Assuming the top $\phi_{1/2} n$ features are recovered orthogonally with $b_i = 0$ and the rest are ignored with optimal constant bias $b_i = \langle x_i \rangle$:
$$
L = \sum_{i > \phi_{1/2} n} \langle (x_i - \langle x_i \rangle)^2 \rangle = \sum_{i > \phi_{1/2} n} \left(\langle v^2 \rangle p_i - \langle v \rangle^2 p_i^2\right) \approx \frac{4}{3} \sum_{i > \phi_{1/2} n} p_i.
$$

For ideal no-superposition ($\phi_{1/2} n = m$) and $p_i \propto i^{-\alpha}$ with $\alpha > 1$ and $n \gg m$, approximating the sum by $\int_m^n p_i\,di \propto m^{-(\alpha - 1)}$ yields $\alpha_m = \alpha - 1$.

1. **Strong Superposition Geometry & Bimodal Ansatz (Eq. 5, Eq. 8–9)**: For $\nu \ge m$ unit vectors $w_i \in \mathbb{R}^m$, the Welch bound guarantees
$$
\max_{i \neq j} |w_i \cdot w_j| \ge \sqrt{\frac{\nu - m}{m(\nu - 1)}} \equiv \kappa \approx \frac{1}{\sqrt{m}} \quad (\nu \gg m),
$$

achieved with zero variance by an ETF (requiring $\nu \le m(m+1)/2$), while i.i.d. uniform spherical vectors follow $(w_i \cdot w_j)^2 \sim \mathrm{Beta}(\frac{1}{2}, \frac{m-1}{2})$ with mean $1/m$ and variance $\frac{2(m-1)}{m^2(m+2)} \sim 2/m^2$. In the single-activation toy loss (Eq. 8),

$$
L = \sum_{i=1}^n p_i \left\langle \sum_{j \neq i} \mathrm{ReLU}^2(W_j \cdot W_i v_i + b_j) + \left(\mathrm{ReLU}(\|W_i\|_2^2 v_i + b_i) - v_i\right)^2 \right\rangle_{v_i},
$$

the first $\phi_1 n \approx m^2/2$ strongly represented features ($\|W_i\|_2 > 1$, ETF-like) contribute $\sim 1/m$ each; if weakly represented features ($\|W_i\|_2 < 1$) are squeezed into a small angular cone and fail to decay with $m$, they contribute at worst $\propto \sum_{i = m^2/2}^n p_i \sim m^{-2(\alpha - 1)}$, explaining the crossover from $\alpha_m \approx 1$ (small $\alpha$) to $\alpha_m \approx 2(\alpha - 1)$ (large $\alpha$).

1. **Cross-Entropy Loss Expansion (Appendix A.2, Eqs. 10–13)**: Setting the normalized final hidden state to $h = W_i / \|W_i\|_2$ (isolating representation loss) and expanding $e^{W_i \cdot W_j / \|W_i\|_2}$ to second order under $|W_i \cdot W_j|/\|W_i\|_2 \ll 1$, then expanding $\ln(1 + \delta) \approx \delta$ under $n e^{-\|W_i\|_2} \ll 1$:
$$
L = \ln\left[1 + \sum_{j \neq i} e^{W_i \cdot W_j / \|W_i\|_2 - \|W_i\|_2}\right] \approx (n - 1)e^{-\|W_i\|_2} + \frac{\epsilon_{D,i} e^{-\|W_i\|_2}}{\|W_i\|_2} + \frac{1}{2} \sum_{j \neq i} \left(\frac{W_i \cdot W_j}{\|W_i\|_2}\right)^2 e^{-\|W_i\|_2},
$$

where $\epsilon_{D,i} = \sum_{j \neq i} W_i \cdot W_j > 0$ reflects data-induced co-occurrence correlations (e.g., "cats" and "dogs" after "I like"). Because intrinsic language uncertainty caps $\|W_i\|_2$ independently of $m$, the width-dependent term $L_m$ scales as the mean squared cosine overlap $\sim 1/m$.

1. **弱叠加损失（公式 4 与公式 14）**：设前 $\phi_{1/2} n$ 个高频特征被无重叠正交还原（$b_i = 0$），其余特征被忽略并取最优常数偏置 $b_i = \langle x_i \rangle$，则尾部方差之和在 $p_i \ll 1$ 时化简为 $L \approx \langle v^2 \rangle \sum_{i > \phi_{1/2} n} p_i$（其中 $\langle v^2 \rangle = 4/3$）。在理想无叠加态（$\phi_{1/2} n = m$）下，若 $p_i \propto i^{-\alpha}$（$\alpha > 1$）且 $n \gg m$，积分近似给出 $L \propto m^{-(\alpha - 1)}$，即 $\alpha_m = \alpha - 1$。
2. **强叠加几何与双峰拟设（公式 5、8、9）**：$\mathbb{R}^m$ 中任意 $\nu \ge m$ 个单位向量必受 Welch 界约束 $\max_{i \neq j}|w_i \cdot w_j| \ge \sqrt{(\nu-m)/[m(\nu-1)]} \equiv \kappa \approx 1/\sqrt{m}$，等角紧框架（ETF，需满足 $\nu \le m(m+1)/2$）达到此下界且重叠方差为零；而球面独立均匀随机向量的平方重叠服从 $\mathrm{Beta}(\frac{1}{2}, \frac{m-1}{2})$，均值同样为 $1/m$、方差约 $2/m^2$。在单激活特征玩具损失（公式 8）中，前 $\phi_1 n \approx m^2/2$ 个强表征特征（$\|W_i\|_2 > 1$，类 ETF）单项损失按 $1/m$ 衰减；其余弱表征特征被压缩在窄锥内，最坏情况下贡献 $\propto \sum_{i=m^2/2}^n p_i \sim m^{-2(\alpha-1)}$，从而解释了为何小 $\alpha$ 时稳健表现为 $\alpha_m \approx 1$，而大 $\alpha$ 时上升至 $\alpha_m \approx 2(\alpha-1)$。
3. **交叉熵损失二阶展开（附录 A.2，公式 10–13）**：设归一化后的末层隐状态理想对齐目标词向量 $h = W_i/\|W_i\|_2$（剥离解析误差），在小重叠 $|W_i \cdot W_j|/\|W_i\|_2 \ll 1$ 下对指数项做二阶泰勒展开，再在 $n e^{-\|W_i\|_2} \ll 1$ 下展开对数函数，得到常数项 $(n-1)e^{-\|W_i\|_2}$、反映语义共现关联的一阶项 $\epsilon_{D,i} e^{-\|W_i\|_2}/\|W_i\|_2$，以及主导模型宽度依赖的二阶平方重叠项 $L_m = \frac{1}{2}\sum_{j\neq i}(W_i \cdot W_j / \|W_i\|_2)^2 e^{-\|W_i\|_2}$。由于自然语言的内在多续写不确定性限制了 $\|W_i\|_2$ 随 $m$ 增长（在图 20 中得到实证），最终导出 $L_m \propto 1/m$。
**6. Key Findings / 主要发现**　Section 3, Appendix D, pp. 5–9, 26–37

- **Weight Decay as a Superposition Knob**: Across all data distributions and dimensions, negative/small $\gamma$ drives models into strong superposition ($\phi_{1/2} \approx 1$), while positive/large $\gamma$ forces weak superposition ($\phi_{1/2} \sim m/n$), with row norms sharply bimodal (Fig. 3, Figs. 11–13).
- **Regime-Dependent Scaling Laws**: Under weak superposition ($n = 10240$), only power-law feature frequencies yield power-law losses (Fig. 1b, Fig. 9a), with ideal no-superposition obeying $\alpha_m \approx \alpha - 1$ for $\alpha > 1$ (Fig. 4b). Under strong superposition, exponential, power-law, and linear decays all produce lower losses and robust power laws with $\alpha_m = 1.01 \pm 0.05$, $1.0 \pm 0.1$, and $0.89 \pm 0.05$, respectively (Fig. 1d, Appendix D.1).
- **Sparsity Invariance of the Exponent**: Varying activation density $E$ at fixed $\alpha = 1$ scales the loss prefactor linearly ($L \propto E$) without changing the scaling exponent $\alpha_m$ across all tested weight decays (Figs. 14–15).
- **Quantitative Agreement with Real LLMs**: All four open-source LLM families exhibit strictly non-zero LM-head row norms with roughly $m$-independent mean norms (strong superposition, Figs. 19–20), Zipfian token frequencies ($\alpha \approx 1$, Fig. 22), and mean squared cosine overlaps tracking $\sim 1/m$ (Fig. 6a). Fitting $L = C_m / m^{\alpha_m} + L_{\setminus m}$ yields $\alpha_m = 0.91 \pm 0.04$ (Fig. 6b), closely matching the Chinchilla conversion $\alpha_m = (2.52 \pm 0.03) \times (0.35 \pm 0.02) = 0.88 \pm 0.06$ (p. 9, Fig. 23b).
- **权重衰减是叠加态的通用调控旋钮**：跨越所有数据分布与模型宽度，负或小的 $\gamma$ 将模型推入强叠加态（$\phi_{1/2} \approx 1$），正或大的 $\gamma$ 则将其压入弱叠加态（$\phi_{1/2} \sim m/n$），且行范数呈现清晰双峰（图 3、图 11–13）。
- **依赖相态的缩放律分化**：在弱叠加态（$n = 10240$），仅幂律特征频率能导出幂律损失（图 1b、图 9a），理想无叠加时满足 $\alpha_m \approx \alpha - 1$（$\alpha > 1$，图 4b）；而在强叠加态，指数、幂律、线性三种分布均获得更低的损失并涌现稳健幂律，实测指数分别为 $1.01 \pm 0.05$、$1.0 \pm 0.1$ 与 $0.89 \pm 0.05$（图 1d、附录 D.1）。
- **激活密度（稀疏度）不改变缩放指数**：在 $\alpha = 1$ 下改变期望激活数 $E$ 仅近似线性缩放损失系数（$L \propto E$），在所有权重衰减下均不改变幂律指数 $\alpha_m$（图 14–15）。
- **与真实 LLM 及 Chinchilla 缩放律定量吻合**：OPT、GPT-2、Qwen2.5、Pythia 四个家族的 LM head 最小行范数均严格非零且均值几乎不随 $m$ 变化（确证强叠加，图 19–20），词频服从 $\alpha \approx 1$ 的 Zipf 律（图 22），归一化均方重叠近似沿 $1/m$ 下降（图 6a）。联合拟合 $L = C_m/m^{\alpha_m} + L_{\setminus m}$ 得到 $\alpha_m = 0.91 \pm 0.04$（图 6b），与 Chinchilla 换算结果 $(2.52 \pm 0.03) \times (0.35 \pm 0.02) = 0.88 \pm 0.06$ 高度一致（第 9 页、图 23b）。
**7. Limitations / 局限性**　Section 5, Appendix A & D.6, pp. 9–10, 21–22, 34

The authors explicitly acknowledge that the toy model is not analytically solved in the strong superposition regime: the bimodal strong/weak split and $\alpha_m = 2(\alpha - 1)$ scaling are heuristic conjectures that oversimplify the continuous angular allocation observed when $\alpha$ is large (even when $m^2/2 > n$, $\alpha_m$ still rises slightly above 1 for $\alpha > 1.5$, Fig. 18). Moreover, the paper studies only infinite-data width scaling (representation-limited $f_m(m)$), leaving out dataset-size and training-step scaling, depth/parsing losses $f_\ell(\ell)$ inside Transformer layers, feature correlations, and multi-dimensional or compositional concepts beyond raw vocabulary tokens. Finally, the cross-entropy derivation relies on an idealized hidden state $h = W_i / \|W_i\|_2$ and perturbative Taylor expansions whose higher-order error terms are not rigorously bounded.

作者明确指出，论文并未在强叠加态下解析求解玩具模型：将特征一刀切地划分为强/弱表征并给出 $\alpha_m = 2(\alpha - 1)$ 只是启发式拟设，过度简化了大 $\alpha$ 下特征所占角度空间随频率连续递减的真实几何（即便在 $m^2/2 > n$ 的区间，当 $\alpha > 1.5$ 时 $\alpha_m$ 仍略高于 1，见图 18）。此外，本文仅研究了无限数据条件下的宽度缩放（表征受限项 $f_m(m)$），未涵盖数据量与训练步数缩放、Transformer 深层解析损失 $f_\ell(\ell)$、特征间相关性以及超越词表 token 的高维/组合概念。最后，交叉熵推导假设末层隐状态完美对齐 $h = W_i/\|W_i\|_2$，其泰勒展开忽略的高阶余项与有效条件尚未给出严格界定。

**8. Implications / 理论意义**　Section 4–5, pp. 9–10

This work reframes neural scaling laws by shifting the primary mechanism from *spectral truncation of linear/kernel models* (which explains only the weak superposition regime $\alpha_m = \alpha' - 1$) to *high-dimensional packing geometry under nonlinear interference cancellation*. Practically, it explains why natural-language width scaling resists exponent acceleration (because Zipfian $\alpha \approx 1$ locks LLMs into the isotropic $1/m$ universality class), predicts when width scaling would saturate (once $m$ exceeds the true count of atomic features, lower-bounded by vocabulary size), and rationalizes why hyperspherical architectures like nGPT or reduced-weight-decay optimizers improve pre-training efficiency (by promoting superposition to reduce the prefactor $C_m$)—while cautioning that stronger superposition intensifies polysemanticity and complicates mechanistic interpretability and AI safety.

本论文将神经缩放律的核心解释范式从*线性/核模型的谱截断*（仅对应弱叠加态的 $\alpha_m = \alpha' - 1$）转向了*非线性抗干扰条件下的高维球面装填几何*。在实践层面，它解释了为何自然语言的宽度缩放指数难以被加速（Zipf 律 $\alpha \approx 1$ 将模型锁定在各向同性 $1/m$ 普适类中），预言了宽度缩放律的饱和边界（当 $m$ 达到语言真实原子特征数——以词表大小为下界——时宽度受限损失趋于消失），并为 nGPT 等超球面归一化架构或低权重衰减优化器的高效性提供了机理依据（通过促进叠加降低缩放系数 $C_m$）；同时也警示，鼓励叠加会加剧多义性，从而增加机械可解释性与 AI 安全的难度。

**9. Connections to Our Research / 与当前研究的联系**　Cross-paper Synthesis

- **Authors' Claim**: Representation superposition explains width-limited neural scaling via $1/m$ squared-overlap geometry in both ReLU autoencoders and real LLMs, complementing depth/parsing loss $f_\ell(\ell)$ under optimal compute/parameter allocation.
- **Our Interpretation**: D18 provides the sharpest modern geometric bridge between Barlow's (2001, **G06**) *overlap reduction* hypothesis and modern LLM scaling laws: expanding $m$ does not merely add storage slots (weak superposition), but systematically shrinks cross-feature geometric interference $(w_i \cdot w_j)^2 \sim 1/m$, clarifying why overcomplete representation capacity and statistical/interference-limited accuracy behave differently across regimes. It also pairs naturally as a dual to Babadi & Sompolinsky (2014, **G21**, directly cited as Ref. [55]).
- **Proposed Hypothesis**: Because D18 assumes a fixed static embedding geometry without feature hierarchy or input-dependent computation, combining D18's pairwise overlap metric with local Jacobian pullback metrics $G(h) = J(h)^\top J(h)$ and Participation Ratio $d_{\mathrm{eff}} = \mathrm{tr}(\bar G)^2 / \mathrm{tr}(\bar G^2)$ should allow us to separate *embedding-space superposition relief* ($f_m(m) \sim 1/m$) from *deep parsing/abstraction emergence* ($f_\ell(\ell)$), and test whether phase transitions in feature allocation (extended in **D19**) drive discrete capability jumps along an otherwise smooth $1/m$ loss curve.
- **作者原始主张（Authors' Claim）**：表征叠加通过 $1/m$ 的平方重叠几何统一解释了 ReLU 自编码器与真实 LLM 的宽度受限缩放律，并在最优参数分配下与深度/解析损失 $f_\ell(\ell)$ 共同决定总规模缩放。
- **本文解读（Our Interpretation）**：D18 在 Barlow（2001，**G06**）的*重叠削减（overlap reduction）*思想与现代 LLM 神经缩放律之间架起了最清晰的数学桥梁：增大宽度 $m$ 并非仅仅增加独立存储槽位（弱叠加图景），而是在非正交过完备表征中以 $1/m$ 速率系统压缩特征间几何干扰，这直接阐明了为何表征容量与统计/干扰受限误差呈现不同机制，并与直接引用的 Babadi & Sompolinsky（2014，**G21**，Ref. [55]）构成“稀疏扩展 vs 稀疏压缩”的对偶关系。
- **延伸研究假说（Proposed Hypothesis）**：鉴于 D18 仅刻画了静态词表特征的线性嵌入几何，若将本文的平方重叠统计与讨论 01 第 13 节的局部雅可比度量 $G(h) = J(h)^\top J(h)$ 及有效维度参与比 $d_{\mathrm{eff}} = \mathrm{tr}(\bar G)^2 / \mathrm{tr}(\bar G^2)$ 结合，有望在真实 Transformer 中定量拆分*嵌入层叠加干扰缓解*（$f_m(m) \sim 1/m$）与*深层解析/抽象能力涌现*（$f_\ell(\ell)$），并检验叠加相变（后续工作 **D19**）如何在平滑的 $1/m$ 损失曲线下触发局部能力的阶跃式分化。
</details>

## 深度中文解读

### 1. 一句话总结

本文利用解耦权重衰减在 Anthropic 叠加玩具模型中连续调控表征叠加程度，证明了**弱叠加态下损失缩放服从依赖数据分布的“幂律进、幂律出”（**$\alpha_m = \alpha - 1$**），而强叠加态下高维球面装填几何（Welch 界 / 类 ETF 与随机向量几何）导致特征向量均方重叠普适地按** $1/m$ **衰减，从而在广泛数据分布下涌现出稳健的** $L \propto 1/m$ **神经缩放律**，并在 OPT、GPT-2、Qwen2.5、Pythia 四个开源 LLM 家族（$\alpha_m = 0.91 \pm 0.04$）与 Chinchilla 缩放律（换算 $\alpha_m = 0.88 \pm 0.06$）中得到定量验证。

### 2. 研究背景和核心问题

大语言模型（LLM）的崛起建立在一个极具经验稳定性的现象之上——**神经缩放律（Neural Scaling Laws）**（Kaplan et al. 2020 [2]; Hoffmann et al. 2022 [3]）：在横跨数个数量级的参数量 $N$、数据量 $D$ 与计算量 $C$ 范围内，测试交叉熵损失呈平滑的幂律下降。

然而，既有关于缩放律起源的理论模型普遍存在两个根本痛点（Section 1, pp. 1–2；Section 4, p. 9）：

1. **对数据分布假设的高度脆弱性（“幂律进、幂律出”）**：无论是流形逼近理论（Sharma & Kaplan 2022 [14]）、无限数据下的核/NTK 谱衰减理论（Bahri et al. 2024 [15]; Bordelon et al. 2020, 2025 [16, 17]; Maloney et al. 2022 [18]），还是离散技能/量化学习模型（Hutter 2021 [19]; Michaud et al. 2023 [20]），它们大多隐含着**“模型每增加一个自由度就完美吸收一个新特征/新本征模，而完全忽略其余尾部特征”**的图景。这类模型只有在底层数据谱或技能频率严格服从幂律时才能推导出幂律损失，且缩放指数敏感地取决于数据幂律指数 $\alpha$（通常给出 $\alpha_m = \alpha - 1$）。
2. **与真实 LLM 表征瓶颈的脱节**：真实 LLM 需要用至多几千维的隐空间宽度 $m$（例如 $m \in [768, 8192]$）表征超过 $5 \times 10^4$ 个词表 token 以及更加庞大的潜在语义概念（$n \gg m$）。在这一强过完备压榨体制下，网络并非“只学前 $m$ 个词而抛弃其余词”，而是通过**表征叠加（Superposition）**（Arora et al. 2018 [26]; Elhage et al. 2022 [27]）将远超维度 $m$ 的特征同时压缩进 $\mathbb{R}^m$ 中。
因此，论文在第 2 页明确提出核心研究问题：

> **核心问题**：表征叠加（superposition）如何影响损失随模型维度（宽度）$m$ 的缩放行为？当叠加程度与数据特征频率分布同时变化时，损失在什么条件下呈现幂律？若呈现幂律，其缩放指数 $\alpha_m$ 由什么决定？

同时，论文在讨论与相关工作部分（pp. 8–10）自然厘清了神经缩放研究中的三种基本受限体制（下文第 5、10 节将结合 Bahri et al. 的理论进一步精细区分）：

- **表征受限（Representation-limited / Width-limited）**：数据量趋于无穷（排除样本有限噪声），且聚焦于隐空间宽度 $m \ll n$ 导致的特征压缩与干扰损失 $f_m(m)$——这正是 D18 聚焦的核心体制。
- **计算/解析受限（Compute-limited / Parsing-limited）**：在固定参数预算 $N \propto m^2 \ell$ 或推理计算约束下，由 Transformer 深度 $\ell$ 执行语法解析、推理组合等变换产生的处理损失 $f_\ell(\ell)$（Eq. 7, p. 10）。
- **数据受限（Data-limited / Variance-limited）**：当训练样本量 $D$ 有限而模型宽度 $m$ 增大时，误差受限于有限数据采样方差或重复训练数据瓶颈（Bahri et al. [15] 中的 variance-limited 体制与 Hernandez et al. [22]）。
### 3. 为什么这个问题值得研究

1. **破解缩放律“普适性”的谜团**：如果神经缩放律完全取决于数据特征频率的幂律尾指数，那么为何在不同模态、不同词表切分、甚至不同任务领域中，LLM 损失随规模的缩放表现得如此稳健？D18 给出了一个极具物理美感的答案：**高维欧氏空间的装填几何（packing geometry）本身会产生一个不依赖具体数据分布形状的普适** $1/m$ **标度律**。
2. **连接机械可解释性与宏观缩放律**：自 Elhage et al. (2022) [27] 提出玩具模型以来，表征叠加一直主要被视作机械可解释性（mechanistic interpretability）的“麻烦”（导致多义神经元与特征纠缠）。D18 首次从定量理论与 LLM 实证两个层面证明：**叠加不仅不是副产品，而且正是现代 LLM 获得更低损失与更快、更稳健缩放律的核心动力**。
3. **指导下一代架构、优化器与扩展极限预测**：理解宽度受限损失来自平方重叠 $\sim 1/m$ 后，可以精准回答工程与理论界最关心的三个问题（Section 5, p. 10）：（a）能否在自然语言上突破 $1/m$ 缩放指数？（作者判断对自然语言不能，因 $\alpha \approx 1$；但对极度偏斜的垂直领域可能可以）；（b）宽度缩放律何时终结？（当 $m$ 追上真实原子特征数时，词表大小提供下界）；（c）为什么 nGPT [60]（强制隐状态与权重行落在单位超球面）或低/无权重衰减优化器 [61] 能提升预训练效率？（它们通过促进叠加减小系数 $C_m$，但代价是损害可解释性）。
### 4. 论文的关键直觉

论文的全部洞见可以浓缩为**“遗漏误差 vs 干扰误差”**的几何二象性（Figs. 1–2, pp. 2–3）：

- **无叠加 / 弱叠加（Weak Superposition）= 截断遗漏机制**：假设隐空间只有 $m=3$ 维，但数据有 $n=6$ 个稀疏特征。如果模型坚持不让任何特征互相干扰，它最多只能用 3 个正交单位向量完美表示频率最高的前 3 个特征，并将后 3 个特征的权重设为零（Fig. 1a, Fig. 2b）。此时损失全部来自“没学的特征”，等于尾部未学特征频率之和。如果特征频率按指数衰减，尾部和也是指数衰减；按线性衰减，尾部和是多项式；**唯有当特征频率服从幂律（**$\alpha > 1$**）时，尾部和才服从幂律** $m^{-(\alpha - 1)}$。
- **强叠加（Strong Superposition）= 高维球面干扰机制**：在特征稀疏且网络具备非线性纠错能力（ReLU + 负偏置，或 LLM 中的 Softmax）时，模型完全不必放弃后 $n-m$ 个特征！它可以将所有 $n$ 个特征以单位范数附近的方向密集“塞”进 $m$ 维球面（Fig. 1c, Fig. 2c）。当某个特征 $j$ 激活时，其他特征 $i$ 会接收到串扰信号 $\propto W_i \cdot W_j$，其中小幅串扰被负偏置与 ReLU 滤除，残余误差正比于**平方重叠** $(W_i \cdot W_j)^2$。
- **为什么强叠加下必然冒出** $1/m$**？** 几何学告诉我们两个惊人一致的事实：
  1. 若把 $n \gg m$ 个单位向量完全随机均匀撒在 $\mathbb{R}^m$ 单位球面上，任意两向量内积平方的期望严格为 $1/m$。
  2. 若为了让负偏置最有效地纠错，优化器拼命把最大绝对内积 $\max_{i \neq j}|w_i \cdot w_j|$ 压到极致，数学上的 **Welch 界（Welch bound）** 决定了其下界为 $\kappa = \sqrt{\frac{\nu - m}{m(\nu - 1)}} \approx \frac{1}{\sqrt{m}}$（当 $\nu \gg m$），达到下界的**等角紧框架（ETF）**的均方重叠依然严格按 $\kappa^2 \approx 1/m$ 缩放！
  也就是说，**随机无序配置与最优纠错配置在均方重叠的标度律上完全重合——都是** $1/m$**！** 优化器只能把重叠的*方差*压小（从随机向量的 $2/m^2$ 压近 ETF 的 $0$）以降低损失常数，却无法打破 $1/m$ 的几何下界。只要特征频率不过度偏斜（各特征近似各向同性地平分球面立体角），总损失就稳健地按 $1/m$ 衰减，无论特征频率原本是指数、线性还是 Zipf 幂律（Fig. 1d）。

### 5. 模型结构与基本假设

#### 5.1 Toy Model 架构与数据生成过程（Section 2, pp. 3–4）

论文改造了 Elhage et al. (2022) [27] 的绑定权重 ReLU 自编码器（Fig. 2a）：

1. **稀疏原子特征输入**：数据维度 $n \gg m$，输入向量 $x \in \mathbb{R}^n$ 各分量相互独立，按频率（重要性）从高到低排序 $p_1 \ge p_2 \ge \dots \ge p_n$：
$$
x_i = u_i v_i, \quad u_i \sim \mathrm{Bernoulli}(p_i), \quad v_i \sim U(0, 2).
$$

其中 $u_i$ 控制特征 $i$ 是否激活，$v_i$ 控制激活强度（满足 $\langle v \rangle = 1$，$\langle v^2 \rangle = 4/3$）。样本的期望激活特征数称为**激活密度（activation density）**：

$$
E = \sum_{i=1}^n p_i.
$$

当 $E / n \ll 1$ 时称数据是稀疏的（主实验固定 $E = 1$，附录 D.4 验证改变 $E$ 不改变缩放指数）。
2. **前向传播与重构目标**：可训练参数为权重矩阵 $W \in \mathbb{R}^{n \times m}$ 与偏置向量 $b \in \mathbb{R}^n$。第 $i$ 行 $W_i \in \mathbb{R}^m$ 即特征 $i$ 在隐空间中的表征向量。编码、解码与目标函数为：

$$
h = W^\top x \in \mathbb{R}^m, \qquad y = \mathrm{ReLU}(W h + b) \in \mathbb{R}^n, \qquad L = \left\langle \|y - x\|_2^2 \right\rangle_x.
$$

1. **在线无限数据假设**：每次训练迭代都重新从数据分布动态采样新 batch（batch size = $2048$，共 $20000$ 步），彻底排除有限样本过拟合与数据受限效应，纯粹聚焦于**表征受限（representation-limited）**体制。
#### 5.2 权重衰减调控叠加态的机制（Section 2, pp. 4–5, Eq. 2）

原始 Anthropic 玩具模型中，叠加程度由数据稀疏度与重要性衰减被动决定，难以独立控制。本文引入**解耦权重衰减 / 权重增长（decoupled weight decay / growth）**更新规则（嵌入 AdamW，偏置 $b$ 不加权重衰减）：

$$
W_{i, t+1} = \begin{cases}
W_{i, t} - \eta_t \gamma W_{i, t}, & \gamma \ge 0, \\
W_{i, t} - \eta_t \gamma W_{i, t}\left(\dfrac{1}{\|W_{i, t}\|_2} - 1\right), & \gamma < 0.
\end{cases}
$$

- **正权重衰减（**$\gamma > 0$**）**：传统 L2 惩罚，抑制低频特征向量的生长，迫使低频特征坍缩至 $\|W_i\|_2 \approx 0$，将模型拉向**弱叠加 / 无叠加态**。
- **负权重衰减（**$\gamma < 0$**）**：等价于对正则项 $\frac{|\gamma|}{2}(\|W_{i, t}\|_2 - 1)^2$ 做梯度下降（注意当 $\gamma < 0$ 时，$-\eta_t \gamma W_{i,t}(1/\|W_{i,t}\|_2 - 1) = +\eta_t |\gamma| \left(\frac{W_{i,t}}{\|W_{i,t}\|_2} - W_{i,t}\right) = -\eta_t |\gamma| \nabla_{W_{i,t}} \frac{1}{2}(\|W_{i,t}\|_2 - 1)^2$），将所有行向量推向单位超球面 $\|W_i\|_2 \approx 1$，从而稳定诱导**强叠加态**而不会发散爆炸。
#### 5.3 强/弱叠加与强/弱表征的严格定义与判据（Eqs. 3, 9, 15）

实验发现训练后行范数 $\|W_i\|_2$ 呈现极清晰的双峰结构（Figs. 3a, 5a, 7, 11, 12），据此定义两个核心序参量：

1. **已表征特征比例（Fraction of represented features，Eq. 3, p. 5）**：
$$
\phi_{1/2} = \frac{\left|\{i : \|W_i\|_2 > 1/2\}\right|}{n}.
$$

- **弱叠加态（Weak Superposition）判据**：$\phi_{1/2} \sim m/n$（理想无叠加态严格满足 $\phi_{1/2} n = m$，前 $m$ 行近似构成标准正交基，其余行范数近 0；出现在较大正值 $\gamma$ 下）。
- **强叠加态（Strong Superposition）判据**：$\phi_{1/2} \approx 1 \gg m/n$（几乎全部 $n$ 个特征均拥有非零表征向量，范数集中在 1 附近；出现在小或负 $\gamma$ 下）。
1. **强表征特征比例（Fraction of strongly represented features，Eq. 9 & Eq. 15, pp. 21, 33）**：在强叠加态内部，行范数围绕 $1$ 进一步分裂为两个峰（图 5a、图 12 显示在 $\|W_i\|_2 = 1$ 处密度极低），于是定义：
$$
\phi_1 = \frac{\left|\{i : \|W_i\|_2 > 1\}\right|}{n}.
$$

- **强表征特征**（$\|W_i\|_2 > 1$）：对应更高频特征，其方向向量呈类 ETF 结构，数量显著大于 $m$ 且受实空间 ETF 上界限制在 $\phi_1 n \approx \min\{n, m^2/2\}$ 附近（Fig. 8c, Fig. 16）。
- **弱表征特征**（$\|W_i\|_2 < 1$）：对应更低频特征，被挤占到更小的角度空间中。
#### 5.4 三种受限体制的理论辨析（Section 4–5, pp. 9–10）

为将本文置于完整的神经缩放律版图中，需严格区分三种（及文献中细分的四种）体制：

| 体制类型 | 控制变量与极限顺序 | 主导误差来源 | 典型缩放律预测 | 与 D18 的关系 |
|---|---|---|---|---|
| **表征受限（Representation-limited）** | 数据量 $D \to \infty$ 先取极限，宽度 $m \ll n$ 有限 | 弱叠加：尾部未表征特征截断；强叠加：非正交表征向量的平方重叠干扰 | 弱叠加：$\alpha_m = \alpha - 1$（仅幂律分布）；强叠加：$L_m \propto 1/m$（平坦分布普适） | **D18 核心研究对象**（Eq. 7 中的 $f_m(m)$），将 Bahri et al. [15] 的 resolution-limited 体制从线性谱截断拓展至非线性叠加态 |
| **计算 / 解析受限（Compute / Parsing-limited）** | 固定参数预算 $N \propto m^2 \ell$ 或推理计算量，深度 $\ell$ 有限 | Transformer 深层语法解析、组合推理与函数逼近误差 | $f_\ell(\ell)$；在最优宽深比配置下与 $f_m(m)$ 保持同阶平衡（$C_m/m^{\alpha_m} = f_m(m) + f_\ell(\ell)$） | D18 在 Section 5 (Eq. 7) 指出两者平衡使得实测总缩放仍呈现 $\alpha_m \approx 1$，并将 $f_\ell(\ell)$ 留作未来独立研究（可能关联推理时缩放 [58]） |
| **数据受限（Data-limited / Variance-limited）** | 数据量 $D$ 固定有限，模型宽度 $m \to \infty$（或训练步数受限） | 有限样本估计方差、重复样本记忆过拟合 | Bahri et al. [15] 由中心极限定理给出方差受限的 $1/m$ 衰减（过参数化极限，不同于 LLM 的 $m \ll n$ 欠维度表征） | D18 通过每步在线采样新数据主动排除此体制，并明确指出 Song et al. [25] 与 CLT 的 $1/m$ 适用于过参数化体制，机理与本文的强叠加几何完全不同 |

### 6. 核心数学公式和推导

下面完整还原论文正文第 3 节与附录 A.1、A.2、D.5 的全部关键数学推导，并逐行标明每一步的假设与近似。

#### 6.1 弱叠加态的损失推导（Section 3.1, Eq. 4 & Appendix D.5, Eq. 14）

**假设 1（理想正交截断）**：前 $k = \phi_{1/2} n$ 个最高频特征被完美正交表征（$\|W_i\|_2 = 1$，$W_i \cdot W_j = 0$，$b_i = 0$ 对所有 $i, j \le k$），因此重构误差严格为 $0$；其余 $i > k$ 的特征被完全忽略（$W_i = 0$），模型只能输出常数偏置 $y_i = \mathrm{ReLU}(b_i)$。

**步骤 1（最优常数偏置与尾部方差和）**：对每个被忽略的特征 $i > k$，最小化 $\langle (x_i - b_i)^2 \rangle$ 得到最优偏置 $b_i^* = \langle x_i \rangle = p_i \langle v \rangle \ge 0$。代入损失并利用 $u_i \sim \mathrm{Bernoulli}(p_i)$ 与 $v_i \sim U(0, 2)$ 的独立性：

$$
\langle x_i \rangle = p_i \langle v \rangle = p_i, \qquad \langle x_i^2 \rangle = p_i \langle v^2 \rangle = \frac{4}{3} p_i.
$$

由此总损失为所有被忽略特征的方差之和（Eq. 4, p. 6）：

$$
L = \sum_{i > \phi_{1/2} n} \left\langle (x_i - \langle x_i \rangle)^2 \right\rangle = \sum_{i > \phi_{1/2} n} \left(\langle v^2 \rangle p_i - \langle v \rangle^2 p_i^2\right).
$$

**步骤 2（稀疏尾部近似）**：假设对尾部特征 $i > \phi_{1/2} n$ 满足 $p_i \ll 1$，从而高阶项 $p_i^2$ 可忽略：

$$
L \approx \langle v^2 \rangle \sum_{i > \phi_{1/2} n} p_i = \frac{4}{3} \sum_{i > \phi_{1/2} n} p_i.
$$

**步骤 3（连续积分近似与幂律指数导出）**：当 $p_i \propto i^{-\alpha}$ 且归一化满足 $\sum_{i=1}^n p_i = E = 1$ 时，利用积分 $\int_{\phi_{1/2} n}^n i^{-\alpha} \, di$ 除以总积分 $\int_1^n i^{-\alpha} \, di$ 近似（附录 D.5 Eq. 14 写出了归一化尾部频率和；注：乘上系数 $\langle v^2 \rangle = 4/3$ 即得真实 MSE 预测）：

$$
\frac{\sum_{i > \phi_{1/2} n} p_i}{\sum_{i=1}^n p_i} \approx \begin{cases}
\dfrac{\phi_{1/2}^{1-\alpha} - 1}{1 - n^{\alpha - 1}} \, n^{\alpha - 1} = \dfrac{n^{1-\alpha} - (\phi_{1/2} n)^{1-\alpha}}{n^{1-\alpha} - 1}, & \alpha \neq 1, \\[10pt]
\dfrac{-\ln \phi_{1/2}}{\ln n}, & \alpha = 1.
\end{cases}
$$

（注：原附录 Eq. 14 写为 $\frac{\phi_{1/2}^{1-\alpha} - 1}{1 - n^{1-\alpha}} n^{1-\alpha}$；核对边界可知当 $\phi_{1/2} = 1/n$ 时分子为 $(n^{\alpha-1}-1)n^{1-\alpha} = 1 - n^{1-\alpha}$ 恰好等于分母，比值为 $1$，当 $\phi_{1/2} = 1$ 时比值为 $0$，严格自洽！）

**步骤 4（理想无叠加极限** $\phi_{1/2} n = m \ll n$**）**：当 $\alpha > 1$ 且 $n \gg m \gg 1$ 时，$n^{1-\alpha} \to 0$，立得：

$$
L \propto \int_m^n i^{-\alpha} \, di = \frac{m^{1-\alpha} - n^{1-\alpha}}{\alpha - 1} \propto m^{-(\alpha - 1)} \implies \alpha_m = \alpha - 1.
$$

若 $\alpha \le 1$，积分由上界 $n$ 主导，损失随 $m$ 衰减极慢（对数或非幂律）；若 $p_i \propto e^{-i/\tau}$，则尾部和按 $e^{-m/\tau}$ 衰减而非幂律。这就是**结果 1：“幂律进，幂律出”**。

#### 6.2 强叠加态的向量几何：随机球面向量 vs Welch 界与 ETF（Section 3.2, pp. 6–7）

在强叠加态下，几乎全部 $n$ 个特征均被嵌入 $\mathbb{R}^m$，重构干扰取决于归一化方向向量 $w_i = W_i / \|W_i\|_2 \in S^{m-1}$ 的成对内积平方 $(w_i \cdot w_j)^2$。论文比较了两种极端各向同性几何基准：

1. **基准 A：球面独立均匀随机单位向量**
设 $w_i, w_j \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(S^{m-1})$。由旋转不变性，不妨固定 $w_i = e_1$，则 $(w_i \cdot w_j)^2 = w_{j,1}^2 = \frac{z_1^2}{z_1^2 + \sum_{r=2}^m z_r^2}$，其中 $z_r \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0,1)$。分子服从 $\chi_1^2$，分母其余部分服从 $\chi_{m-1}^2$，故平方重叠精确服从 Beta 分布：
$$
(w_i \cdot w_j)^2 \sim \mathrm{Beta}\left(\frac{1}{2}, \frac{m-1}{2}\right).
$$

由 Beta 分布的矩公式直接得出均值与方差（pp. 6–7）：

$$
\mathbb{E}\left[(w_i \cdot w_j)^2\right] = \frac{1}{m}, \qquad \mathrm{Var}\left[(w_i \cdot w_j)^2\right] = \frac{2(m-1)}{m^2(m+2)} \sim \frac{2}{m^2}.
$$

1. **基准 B：Welch 界与等角紧框架（Equiangular Tight Frame, ETF）**
为了利用负偏置 $b_j < 0$ 通过 ReLU 将串扰项 $W_j \cdot W_i v_i + b_j$ 全部截断为零，网络需要压低**最大绝对重叠** $\max_{i \neq j} |w_i \cdot w_j|$ 而不仅是平均平方重叠。设 $\nu \ge m$ 个单位向量 $w_1, \dots, w_\nu \in \mathbb{R}^m$ 构成矩阵 $U \in \mathbb{R}^{\nu \times m}$，其 Gram 矩阵为 $G = U U^\top$（对角元均为 $1$，秩至多为 $m$）。利用 Cauchy–Schwarz 不等式对非零特征值 $\lambda_1, \dots, \lambda_m$（满足 $\sum_{r=1}^m \lambda_r = \mathrm{tr}(G) = \nu$）有：
$$
\nu + \sum_{i \neq j} (w_i \cdot w_j)^2 = \mathrm{tr}(G^2) = \sum_{r=1}^m \lambda_r^2 \ge \frac{1}{m}\left(\sum_{r=1}^m \lambda_r\right)^2 = \frac{\nu^2}{m}.
$$

因此平均平方重叠严格满足下界：

$$
\frac{1}{\nu(\nu-1)} \sum_{i \neq j} (w_i \cdot w_j)^2 \ge \frac{\nu - m}{m(\nu - 1)} \equiv \kappa^2.
$$

从而立得 **Welch 界（Welch 1974/2003 [29]，Eq. 5, p. 7）**：

$$
\max_{i \neq j} |w_i \cdot w_j| \ge \sqrt{\frac{\nu - m}{m(\nu - 1)}} \equiv \kappa \approx \frac{1}{\sqrt{m}} \quad (\text{当 } \nu \gg m).
$$

等号成立的充要条件是所有 $\nu(\nu-1)$ 个非对角内积绝对值全部相等（$|w_i \cdot w_j| = \kappa$，重叠方差严格为 $0$）且 $G$ 的 $m$ 个非零特征值全相等（即紧框架 $U^\top U = \frac{\nu}{m} I_m$），这样的几何构型称为**等角紧框架（ETF）**。
**关键维数限制（Gerzon 上界 [30–32]）**：在实空间 $\mathbb{R}^m$ 中，所有对称矩阵 $w_i w_i^\top$ 线性无关的极限决定了实 ETF 存在的必要条件为：

$$
\nu \le \frac{m(m+1)}{2} \approx \frac{m^2}{2}.
$$

这深刻解释了实验观察到的两个现象（Fig. 5c–d, Fig. 16）：（i）高频强表征特征（$\|W_i\|_2 > 1$）自发逼近 ETF 构型，其重叠方差远小于随机向量基准 $\frac{2(m-1)}{m^2(m+2)}$，而均方重叠精准塌缩至 $1/m \approx \kappa^2$；（ii）强表征特征的数量 $\phi_1 n$ 虽远超 $m$，却恰好被限制在 $\min\{n, m^2/2\}$ 附近！

#### 6.3 附录 A.1：强叠加态 Toy Model 损失与双机制交叉（p. 21）

**假设 2（单特征激活近似）**：由于附录 D.4（Figs. 14–15）实证激活密度 $E$ 仅线性改变损失系数而不影响幂律指数，附录 A.1 考虑每个样本**恰有一个**特征被激活的简化采样：以概率 $p_i$ 选中特征 $i$，且 $x_i = v_i \sim U(0, 2)$，其余 $x_j = 0$。

**步骤 1（精确写出单激活损失，Eq. 8）**：此时隐状态 $h = W_i v_i$，对所有输出节点 $j$ 展开重构误差：

$$
L = \sum_{i=1}^n p_i \left\langle \sum_{j \neq i} \mathrm{ReLU}^2\left(W_j \cdot W_i v_i + b_j\right) + \left(\mathrm{ReLU}\left(W_i \cdot W_i v_i + b_i\right) - v_i\right)^2 \right\rangle_{v_i}.
$$

**步骤 2（误差平衡与** $1/m$ **标度的直觉）**：为了最小化上式，最优参数应使 $\|W_i\|_2^2 \approx 1$，内积 $W_j \cdot W_i$ 尽可能小，且负偏置 $b_j < 0$ 与 $|W_j \cdot W_i|$ 同量级（约为 $O(1/\sqrt{m})$）。若 $b_j$ 过负虽能完全消除串扰项，但会导致自恢复项中的阈值偏移（当 $v_i < |b_i|/\|W_i\|_2^2$ 时信号被截断，产生 $\propto b_i^2 \sim O(1/m)$ 的偏差）；反之若 $b_j$ 过小则串扰项保留 $\propto (W_j \cdot W_i)^2 \sim O(1/m)$。无论如何平衡，每个处于各向同性类 ETF 集合中的强表征特征对应的条件期望误差 $\langle \cdots \rangle_{v_i}$ 均按 $O(1/m)$ 缩放。

**步骤 3（极端双峰构型拟设与** $\alpha_m = 2(\alpha - 1)$ **推导）**：基于实证双峰结构，定义强表征比例 $\phi_1 = |\{i : \|W_i\|_2 > 1\}|/n \approx m^2/(2n)$（Eq. 9）。构造如下极端构型：

- 前 $\phi_1 n \approx m^2/2$ 个高频特征为强表征（类 ETF），与任何特征的绝对重叠均为 $O(1/\sqrt{m})$，因此公式 (8) 的前 $\phi_1 n$ 项贡献：
$$
L_{\text{strong}} \sim \frac{1}{m} \sum_{i=1}^{\phi_1 n} p_i = O\left(\frac{1}{m}\right).
$$

- 后 $n - \phi_1 n$ 个低频特征为弱表征，被挤压进一个小立体角锥内（对高频特征重叠小，但彼此间重叠大）；在最坏情形下其条件期望误差不随 $m$ 显著减小（为 $O(1)$），从而贡献：
$$
L_{\text{weak}} \propto \sum_{i = \phi_1 n}^n p_i \approx \sum_{i = m^2/2}^n p_i.
$$

将两部分合并得：

$$
L = L_{\text{strong}} + L_{\text{weak}} \sim \frac{C_1}{m} + C_2 \sum_{i = m^2/2}^n p_i.
$$

对幂律分布 $p_i \propto i^{-\alpha}$：

- 当 $\alpha$ 较小（分布平坦，包含自然语言 $\alpha \approx 1$）或 $m^2/2 \gtrsim n$ 时，$L_{\text{strong}}$ 主导或全部特征近似各向同性，因此稳健涌现 $\alpha_m = 1$；
- 当 $\alpha$ 较大（分布高度偏斜，特别是 $\alpha > 1.5$ 使 $2(\alpha - 1) > 1$）且强表征项系数较小或处于尾部主导区时，求和 $\sum_{i = m^2/2}^n i^{-\alpha} \propto (m^2/2)^{-(\alpha - 1)} \propto m^{-2(\alpha - 1)}$，给出渐近预测 $\alpha_m \approx 2(\alpha - 1)$（注意该项比 $1/m$ 衰减更快，因此只有当强表征特征在偏斜分布下本身因占据更大角空间而产生远低于 $1/m$ 的重叠时，总损失才会呈现 $\alpha_m \approx 2(\alpha - 1)$，正文 p. 8 与附录 D.6 p. 34 也专门讨论了这一机制）。
#### 6.4 附录 A.2：真实 LLM 交叉熵损失的二阶展开推导（pp. 21–22, Eqs. 10–13）

为了把 Toy model 的均方损失（MSE）推广到 LLM 的交叉熵损失（Cross-Entropy），作者逐行做了如下微扰推导：

**假设 3（剥离解析误差的理想隐状态）**：假设 Transformer 主干已完美完成上下文解析，经末层归一化（LayerNorm / RMSNorm）输出的隐状态恰好指向目标词 $i$ 的归一化语言模型头向量 $h = W_i / \|W_i\|_2$（其中 $W \in \mathbb{R}^{n \times m}$ 为 LM head 权重矩阵，$n$ 为词表大小）。

**步骤 1（写出交叉熵损失，Eq. 10）**：目标 token $i$ 的 logit 为 $W_i \cdot h = \|W_i\|_2$，其他 token $j \neq i$ 的 logit 为 $W_j \cdot h = W_i \cdot W_j / \|W_i\|_2$。因此单样本交叉熵损失为：

$$
L = -\ln \frac{e^{\|W_i\|_2}}{\sum_{j=1}^n e^{W_i \cdot W_j / \|W_i\|_2}} = \ln \left[ 1 + \sum_{j \neq i} \exp\left(\frac{W_i \cdot W_j}{\|W_i\|_2} - \|W_i\|_2\right) \right].
$$

**步骤 2（小重叠条件下的指数二阶泰勒展开，Eq. 11）**：
**假设 4（小干扰条件）**：由于向量间余弦重叠按 $1/\sqrt{m}$ 衰减，假设 $|W_i \cdot W_j| / \|W_i\|_2 \ll 1$。将 $\exp(z) \approx 1 + z + \frac{1}{2} z^2$ 代入上式：

$$
L \approx \ln \left\{ 1 + (n - 1) e^{-\|W_i\|_2} + \sum_{j \neq i} \left[ \frac{W_i \cdot W_j}{\|W_i\|_2} + \frac{1}{2}\left(\frac{W_i \cdot W_j}{\|W_i\|_2}\right)^2 \right] e^{-\|W_i\|_2} \right\}.
$$

**步骤 3（数据语义关联项与对数一阶展开，Eq. 12）**：

- 若词向量完全对称铺满空间，一阶和 $\sum_{j \neq i} W_i \cdot W_j$ 本应为零。但自然语言中同一前缀存在多个合法续写（例如 `"I like"` 后既可接 `"cats"` 也可接 `"dogs"`），数据共现会把相关 token 拉近，因此作者将一阶和记为一个依赖数据分布、近似与 $m$ 无关的小正常数 $\epsilon_{D,i} \equiv \sum_{j \neq i} W_i \cdot W_j > 0$。
- **假设 5（高置信归一化区）**：假设 $(n - 1) e^{-\|W_i\|_2}$ 及整个偏差项 $\delta \ll 1$，使用 $\ln(1 + \delta) \approx \delta$ 展开：
$$
L \approx \underbrace{(n - 1) e^{-\|W_i\|_2} + \frac{\epsilon_{D,i} e^{-\|W_i\|_2}}{\|W_i\|_2}}_{\text{近似与 } m \text{ 无关（归入 } L_{\setminus m}\text{）}} + \underbrace{\frac{1}{2} \sum_{j \neq i} \left(\frac{W_i \cdot W_j}{\|W_i\|_2}\right)^2 e^{-\|W_i\|_2}}_{L_m \text{（模型宽度主导项）}}.
$$

**步骤 4（为何** $\|W_i\|_2$ **不发散以及** $1/m$ **缩放的导出，Eq. 13）**：
从公式 (12) 表面看，只要把 $\|W_i\|_2 \to \infty$ 就能让 $L \to 0$。为什么真实 LLM 不会这样做？作者给出了精妙的物理论证：**语言的内在不确定性（intrinsic uncertainty）限制了范数上界**——若 $\|W_i\|_2$ 过大，Softmax 温度过低导致隐空间被硬切分为互不重叠的“独热区域”，无法为 `"I like"` 这类多续写语境保留同时赋予多个词高概率的过渡区域。因此最优 $\|W_i\|_2$ 达到使 $n e^{-\|W_i\|_2}$ 较小且受数据熵上界钳制的平衡值，**几乎不随模型宽度** $m$ **变化**（已在附录 Fig. 20 中对全部四个 LLM 家族验证）。于是模型宽度依赖的损失主项为（Eq. 13）：

$$
L_m = \frac{1}{2} \sum_{j \neq i} \left(\frac{W_i \cdot W_j}{\|W_i\|_2}\right)^2 e^{-\|W_i\|_2} = \frac{1}{2} e^{-\|W_i\|_2} \sum_{j \neq i} \|W_j\|_2^2 \cos^2 \theta_{ij} \propto \frac{1}{m}.
$$

因为词表大小 $n$ 固定、$\|W_i\|_2$ 与 $\|W_j\|_2$ 几乎与 $m$ 无关，而强叠加下平均平方余弦重叠 $\overline{\cos^2 \theta_{ij}} \sim 1/m$，所以交叉熵损失中与模型宽度相关的部分同样严格遵循 $L_m \propto 1/m$！

### 7. 每个变量的物理意义或统计意义

| 符号 | 含义 | 物理/统计意义 |
|---|---|---|
| $n$ | 数据维度 / 原子特征数（LLM 中对应词表大小） | 环境中独立可激活潜在特征的总数；满足 $n \gg m$ 是表征叠加产生的必要条件（Toy model 取 $10240$ 或 $1000$，LLM 约 $5 \times 10^4 \sim 1.5 \times 10^5$）。 |
| $m$ | 模型隐空间维度 / 宽度（LLM 的 `d_model`） | 表征空间的几何自由度数；弱叠加时决定最大正交特征槽位数，强叠加时决定球面装填干扰底噪 $1/m$。 |
| $x_i = u_i v_i$ | 第 $i$ 个特征的输入激活值 | $u_i \sim \mathrm{Bernoulli}(p_i)$ 表征特征是否出现，$v_i \sim U(0,2)$ 表征激活强度（均值 $1$、二阶矩 $4/3$）。 |
| $p_i$ | 第 $i$ 个特征的激活频率（按秩递减） | 反映特征在数据分布中的重要性；自然语言词频服从 Zipf 幂律 $p_i \propto i^{-\alpha}$ 且 $\alpha \approx 1$。 |
| $E = \sum_{i=1}^n p_i$ | 激活密度（Activation density） | 单个样本中平均同时激活的特征数；$E/n$ 衡量稀疏度。实验证明 $L \propto E$，只改系数不改缩放指数。 |
| $W \in \mathbb{R}^{n \times m}, W_i$ | 权重矩阵及其第 $i$ 行向量 | $W_i \in \mathbb{R}^m$ 是特征 $i$ 的隐空间表征向量（在 LLM 中对应 LM head 的第 $i$ 行）；$\|W_i\|_2$ 衡量表征强度。 |
| $b \in \mathbb{R}^n$ | 解码偏置向量 | 弱叠加时 $b_i = \langle x_i \rangle$ 用作未学特征的均值基线；强叠加时负偏置 $b_j < 0$ 配合 ReLU 截断正串扰、实现非线性纠错。 |
| $\gamma$ | 解耦权重衰减/增长系数（Eq. 2） | 叠加态的人工控制旋钮：$\gamma > 0$ 压制低频特征范数导向弱叠加；$\gamma < 0$ 施加单位球面吸引势导向强叠加。 |
| $\phi_{1/2}$ | 已表征特征比例（Eq. 3） | $\|\{i : \|W_i\|_2 > 1/2\}\|/n$；区分弱叠加（$\phi_{1/2} \sim m/n$）与强叠加（$\phi_{1/2} \approx 1 \gg m/n$）的宏观序参量。 |
| $\phi_1$ | 强表征特征比例（Eqs. 9, 15） | $\|\{i : \|W_i\|_2 > 1\}\|/n$；衡量强叠加态中进入类 ETF 低方差构型的高频核心特征占比，受实 ETF 界 $m^2/(2n)$ 附近约束。 |
| $\alpha$ | 数据特征频率衰减指数 | 幂律分布 $p_i \propto i^{-\alpha}$ 的尾指数；控制特征重要性的偏斜程度（$\alpha=0$ 均匀，$\alpha=1$ Zipf 律，$\alpha > 1.5$ 极度偏斜）。 |
| $\alpha_m$ | 模型宽度缩放指数（Model exponent） | 经验损失拟合 $L \propto m^{-\alpha_m}$（或 $C_m/m^{\alpha_m} + L_{\setminus m}$）中的负斜率；核心关注对象。 |
| $\kappa$ | Welch 重叠下界（Eq. 5） | $\sqrt{(\nu - m)/[m(\nu - 1)]} \approx 1/\sqrt{m}$；$\mathbb{R}^m$ 中 $\nu$ 个单位向量最大成对绝对内积的几何不可逾越下限。 |
| $\epsilon_{D,i}$ | 语义共现引起的一阶重叠和（Eq. 12） | $\sum_{j \neq i} W_i \cdot W_j > 0$；源于语言多合法续写导致相关词向量聚拢，贡献于与宽度无关的数据相关损失。 |
| $L_{\setminus m}, C_m$ | LLM 损失分解参数（Eq. 6） | $C_m / m^{\alpha_m}$ 为跨家族跨语料普适的宽度受限损失，$L_{\setminus m}$ 吸收语言内在熵、数据集差异及模型架构/数据量差异。 |
| $f_m(m), f_\ell(\ell)$ | 宽度表征损失与深度解析损失（Eq. 7） | 将总规模损失拆分为表征宽度瓶颈与 Transformer 深度处理瓶颈，在最优宽深比（$N \propto m^2\ell$）下相互平衡。 |
| $N, \alpha_N$ | LLM 总参数量及 Chinchilla 参数缩放指数 | 经验上 $N \propto m^{2.52 \pm 0.03}$（Chinchilla）或 $m^{2.51}$（四开源家族）；结合 $\alpha_N = 0.35 \pm 0.02$ 换算得 $\alpha_m = 0.88 \pm 0.06$。 |

### 8. 关键实验、图表及其解释

以下所有图表编号、页码与实验数值均严格核自 37 页原版 PDF：

1. **Figure 1（p. 2）& Figure 7–9（pp. 26–28）｜大尺度 Toy Model 跨分布缩放对比**
  - **设置**：$n = 10240$，$m \in \{2^3, 2^4, \dots, 2^{10}\}$（跨两个数量级），$E = 1$，分别测试指数（$p_i \propto e^{-i/400}$）、幂律（$p_i \propto i^{-1.2}$）、线性（$p_i \propto n-i$）三种频率分布，弱叠加取 $\gamma = 0.1$，强叠加取 $\gamma = -1.0$。
  - **关键结果**：
    - **弱叠加（Fig. 1b, Fig. 9a）**：仅幂律频率给出近似幂律损失（高 $R^2$），指数与线性频率均显著偏离幂律（低 $R^2$），且绝对损失高出一个数量级以上。
    - **强叠加（Fig. 1d, Fig. 9a, Appendix D.1 p. 26）**：三种分布损失大幅下降并全部呈现高 $R^2$ 幂律，实测指数高度一致地靠近 $1$：**指数衰减** $\alpha_m = 1.01 \pm 0.05$**，幂律衰减** $\alpha_m = 1.0 \pm 0.1$**，线性衰减** $\alpha_m = 0.89 \pm 0.05$，与叠加绘出的真实 LLM 数据点（斜率 $-0.91 \pm 0.04$）直接重合。
    - **大尺度几何检验（Fig. 7–8, pp. 26–27）**：弱叠加下 $\phi_{1/2} \approx m/n$ 且实际损失精确落于公式 (4) 理论对角线（Fig. 8a–b）；强叠加下 $\phi_{1/2} = 1$，$\phi_1$ 位于 $m/n$ 与 $\min\{1, m^2/(2n)\}$ 之间，强表征特征的均方重叠紧贴 $\kappa^2 \approx 1/m$（Fig. 8c–d）。
2. **Figure 3（p. 5）& Figures 11–13（pp. 30–32）｜权重衰减调控叠加相变**
  - **设置**：小尺度 Toy Model（$n = 1000$，$m \in \{10, 15, 25, 39, 63, 100\}$），扫描 10 个 $\gamma \in [-1, 1]$ 与 17 个 $\alpha \in [0, 2]$。
  - **关键结果**：正权重衰减（如 $\gamma = 1$ 或 $0.55$）使行范数在 $0$ 与 $1$ 处呈锐利双峰（Fig. 3a, Fig. 11），$\phi_{1/2}$ 趋向 $m/n$；负权重衰减（如 $\gamma = -1$ 或 $-0.55$）使行范数围绕 $1$ 形成双峰且在 $1$ 处密度极低（Fig. 12），$\phi_{1/2} \approx 1$。二维热图（Fig. 13）证实 $\gamma$ 对 $\phi_{1/2}$ 的调控跨越所有 $\alpha$ 和 $m$ 均高度稳健。
3. **Figure 4（p. 6）& Figure 9b, 10（p. 28）｜弱叠加损失验证与** $(\gamma, \alpha)$ **三相图**
  - **弱叠加定量验证（Fig. 4, Appendix D.5 p. 33）**：当 $\gamma > 0$ 时，实测损失与公式 (4)/(14) 理论预测高度吻合（Fig. 4a）。利用矩阵 2-范数歧义度 $\|W W^\top - \mathrm{diag}(I_m, 0)\|_2$ 挑出最接近理想无叠加态的 9 组参数（集中在 $\gamma \approx 0.5$，因为 $\gamma$ 过小未能消除叠加、过大如 $\gamma \approx 1$ 会连前 $m$ 个特征也过度抑制导致 $R^2$ 下降，见 Fig. 10），其 $\alpha_m$ 紧密贴合 $\alpha_m = \alpha - 1$（Fig. 4b）。
  - **完整** $(\gamma, \alpha)$ **二维相图（Fig. 9b, p. 28）**：清晰划分出三个区域——（1）弱叠加区（黄框，$\gamma > 0$）：$\alpha_m$ 很小，衰减缓慢；（2）强叠加平坦区（红框，$\gamma < 0$，中小 $\alpha$）：$\alpha_m$ 稳健锁定在 $1$ 附近；（3）强叠加高偏斜区（蓝框，$\gamma < 0$，大 $\alpha$）：$\alpha_m$ 随 $\alpha$ 增大突破 $1$。
4. **Figure 5（p. 7）& Figures 16–18（pp. 33–35）｜强叠加的 ETF 几何、全部向量重叠与** $m^2/2 > n$ **检验**
  - **ETF 证据（Fig. 5a–d, Fig. 16）**：高频特征更倾向于满足 $\|W_i\|_2 > 1$（Fig. 5b）；这些强表征特征的归一化平方重叠方差显著低于随机球面向量基准 $\frac{2(m-1)}{m^2(m+2)}$（平坦频率下接近 $0$，Fig. 5c），均值精准落于 $1/m$ 直线（Fig. 5d），数量沿 $\min\{1, m^2/(2n)\}$ 增长（Fig. 16）。即便统计*全部*向量（含弱表征），其均方重叠虽数值高于 $1/m$，标度律仍稳健为 $1/m$（Fig. 17）。
  - $\alpha_m$ **对** $\alpha$ **的依赖与高维补充实验（Fig. 5e, Fig. 18）**：$\gamma < 0$ 时，小 $\alpha$ 区间 $\alpha_m \approx 1$，大 $\alpha$ 区间近似靠近 $2(\alpha - 1)$。进一步测试 $m \in [50, 150]$（使 $m^2/2 > n = 1000$，理论上所有特征均可容纳入 ETF）发现：$\alpha < 1.5$ 时 $\alpha_m$ 仍稳健在 $1$ 附近；$\alpha > 1.5$ 时 $\alpha_m$ 虽低于 $2(\alpha - 1)$，但仍略有抬升（Fig. 18），说明真实优化解对高频特征分配了比均匀 ETF 更小的重叠角度。
5. **Figures 14–15（p. 32, Appendix D.4）｜稀疏度 / 激活密度** $E$ **的不变性检验**
  - 在 $\alpha = 1, n = 1000$ 下扫描 $E \in [1, \sum_{i=1}^{1000} 1/i \approx 7.49]$，发现损失近似与 $E$ 成正比（Fig. 14a），因此 $E$ 仅缩放前因子而不改变幂律指数 $\alpha_m$（强叠加下各 $E$ 测得 $\alpha_m \approx 1.1 \sim 1.12$，且跨越全部 $\gamma$ 保持恒定，Fig. 14b & Fig. 15）。
6. **Figure 6（p. 8）& Figures 19–23（pp. 35–37, Appendix C & D.7）｜真实 LLM 家族与 Chinchilla 实证**
  - **评估对象**：OPT（125M–66B）、Qwen2.5（0.5B–72B）、GPT-2（base–XL）、Pythia（70M–12B）四个开源家族，在 Wikitext-103、Pile-10k、C4、BookCorpus 四个数据集上流式采样 $10000$ 条（每条最长 $2048$ tokens，共约 $2 \times 10^7$ tokens）评估。
  - **四重实证闭环**：
    1. **强叠加确证（Figs. 19–20）**：所有模型的 LM head 行范数最小值严格远离 $0$，且平均行范数随模型宽度 $m$ 基本保持恒定（直接印证附录 A.2 关于语言内在不确定性钳制 $\|W_i\|_2$ 的预言）。
    2. **词频平坦性（Fig. 22）**：4 种分词器 × 4 个语料的 16 组百万 token 统计显示，词频全部遵循幂律且 $\alpha \approx 1$（落入强叠加 $1/m$ 普适区）。
    3. **均方重叠标度（Fig. 6a）**：LM head 归一化行向量的精确成对均方重叠 $\overline{\cos^2 \theta_{ij}}$ 随 $m$ 近似按 $1/m$ 衰减。
    4. **损失缩放与 Chinchilla 对齐（Fig. 6b, Figs. 21 & 23）**：原始损失对 $1/m$ 呈近似平行直线（Fig. 21），提示斜率具有跨家族跨语料普适性；用 18 参数模型 $L = C_m/m^{\alpha_m} + L_{\setminus m}$ 联合拟合得 $\alpha_m = 0.91 \pm 0.04$（Fig. 6b）。进一步回归参数量与宽度关系，四开源家族拟合为 $N \propto m^{2.51}$（大 $m$ 渐近 $m^3$，Fig. 23a），Chinchilla 系列为 $N \propto m^{2.52 \pm 0.03}$（Fig. 23b）；结合 Besiroglu et al. (2024) [47] 复现的 Chinchilla 指数 $\alpha_N = 0.35 \pm 0.02$，换算得：
$$
\alpha_m^{\text{Chinchilla}} = (2.52 \pm 0.03) \times (0.35 \pm 0.02) = 0.88 \pm 0.06,
$$

与 Toy Model 理论预言 $\alpha_m = 1$ 及开源 LLM 实测 $0.91 \pm 0.04$ 高度吻合。

### 9. 最重要的发现

1. **发现一（弱叠加的脆弱性）**：当模型处于弱叠加态（$\phi_{1/2} \sim m/n$）时，损失由被舍弃的尾部特征频率之和决定，遵循“幂律进、幂律出”（$p_i \propto i^{-\alpha}, \alpha > 1 \implies \alpha_m = \alpha - 1$），对数据分布形态高度敏感。这统一收编了既有线性/核谱截断与离散技能量化缩放理论。
2. **发现二（强叠加的几何普适性）**：当模型处于强叠加态（$\phi_{1/2} \approx 1 \gg m/n$）且特征频率分布不太偏斜时，损失源于特征向量间的成对几何干扰。由于 $\mathbb{R}^m$ 中大量近似各向同性单位向量的平方重叠同时被随机球面分布均值与 Welch 界 / ETF 锁定在 $1/m$，模型跨越指数、线性、Zipf 幂律等广泛分布均稳健涌现 $L \propto 1/m$**（**$\alpha_m = 1$**）** 缩放律，且损失值远低于弱叠加态。
3. **发现三（高偏斜分布下的破缺与** $2(\alpha-1)$ **机制）**：当特征频率极度偏斜（$\alpha$ 较大）时，表征向量不再各向同性——高频特征抢占更大角空间，低频特征被压缩至窄锥；此时缩放指数脱离 $1$ 普适类并重新敏感于数据指数，近似沿 $\alpha_m \approx 2(\alpha - 1)$ 增长（源于实空间 ETF 容量上限 $\sim m^2/2$）。
4. **发现四（LLM 运行于强叠加** $1/m$ **普适类）**：开源 LLM（OPT、GPT-2、Qwen2.5、Pythia）的语言模型头确实处于强叠加态，词频满足 $\alpha \approx 1$，平方重叠遵循 $1/m$，经验宽度缩放指数 $\alpha_m = 0.91 \pm 0.04$ 与 Chinchilla 换算值 $0.88 \pm 0.06$ 共同印证表征叠加是现代 LLM 神经缩放律的核心驱动力之一。
### 10. 理论成立的条件

要使本文的核心结论 $L_m \propto 1/m$ 严格成立，需要同时满足以下 7 项条件：

1. **强过完备压榨条件（**$n \gg m$**）**：潜在特征总数远超模型隐空间宽度；一旦 $m \ge n$，模型无需叠加即可正交无干扰表征全部特征，宽度受限的 $1/m$ 幂律将偏离并趋于消失（p. 10）。
2. **数据稀疏性与非线性纠错条件**：特征在单个样本中稀疏激活（$E/n \ll 1$），且网络具备非线性抑制机制（ReLU + 负偏置，或 Softmax）。在线性自编码器中叠加无法降低损失（Section 2 Preliminaries, p. 4）。
3. **非数据受限（无限数据 / 充分训练）条件**：数据量足够大（$D \to \infty$ 优先于 $m \to \infty$），使系统处于表征受限而非有限样本方差受限体制。
4. **处于强叠加相（弱/负权重衰减或隐式球面约束）**：优化动力学不能过度惩罚低频特征范数（避免 $\gamma$ 过大将模型压回弱叠加态）。
5. **特征频率分布相对平坦（不极度偏斜）**：如 Zipf 律 $\alpha \approx 1$、指数或线性衰减（在大 $n$ 下对有效已学特征相对平坦）；若幂律指数 $\alpha \gtrsim 1.5$，各向同性破缺，$\alpha_m$ 会偏离 $1$。
6. **交叉熵微扰与范数钳制条件（针对 LLM）**：$|W_i \cdot W_j|/\|W_i\|_2 \ll 1$、$n e^{-\|W_i\|_2} \ll 1$，且因语言内在熵使 $\|W_i\|_2$ 几乎不随 $m$ 变化。
7. **宽深平衡或宽度主导条件（针对深层 Transformer）**：在 $C_m/m^{\alpha_m} = f_m(m) + f_\ell(\ell)$（Eq. 7）中，要么宽度表征损失 $f_m(m)$ 占主导，要么最优宽深分配使解析损失 $f_\ell(\ell)$ 与 $f_m(m)$ 同阶平衡。
### 11. 局限性、反例和可能的替代解释

从严格的统计学习理论与计算神经科学视角审视，本文存在以下重要局限与值得进一步拷问之处：

1. **强叠加态尚未解析求解，双峰与** $2(\alpha-1)$ **拟设存在明显破绽**：
  - 正如作者在 Section 5（p. 9）和 Appendix D.6（p. 34）诚实指出的，本文没有求得公式 (8) 的解析最优解。
  - **关键反例（Fig. 18, p. 35）**：按极简双峰拟设，一旦 $m^2/2 > n$，所有 $n$ 个特征都能成为强表征并形成全局 ETF，此时 $\alpha_m$ 应当对所有 $\alpha$ 严格回到 $1$。但当作者实际测试 $m \in [50, 150], n = 1000$（满足 $m^2/2 > n$）时，在 $\alpha > 1.5$ 处 $\alpha_m$ 依然上升并超过 $1$！这说明真实解并不是“统一重叠 $\kappa$ 的 ETF + 废料锥”，而是按频率加权的连续非均匀球面分配（高频特征占据更大沃罗诺伊立体角，其加权平方重叠衰减速度快于平均速率 $1/m$）。
2. **附录 A.2 交叉熵展开的数学严格性缺口**：
  - 从 Eq. (10) 到 Eq. (11) 要求 $|W_i \cdot W_j| / \|W_i\|_2 = \|W_j\|_2 |\cos \theta_{ij}| \ll 1$。注意这里乘了行范数 $\|W_j\|_2$！由 Eq. (12) 所需条件 $(n - 1) e^{-\|W_i\|_2} \ll 1$ 可反推 $\|W_i\|_2 > \ln n \approx 10 \sim 12$（对 $n \approx 5 \times 10^4$），而当 $m \sim 10^3$ 时 $|\cos \theta_{ij}| \sim 1/\sqrt{m} \approx 0.03$，乘积 $\|W_j\|_2 |\cos \theta_{ij}| \approx 0.3 \sim 0.4$，其实只是勉强小于 $1$，指数高阶项（三阶、四阶）未必可忽略！
  - 此外，从 Eq. (11) 到 Eq. (12) 展开 $\ln(1 + \delta) \approx \delta$ 时，保留了 $\delta$ 内部关于重叠的二阶项，却丢弃了 $-\frac{1}{2}\delta^2$ 中交叉项 $-(n-1) e^{-2\|W_i\|_2} \frac{\epsilon_{D,i}}{\|W_i\|_2}$ 与 $-\frac{1}{2}\left(\frac{\epsilon_{D,i} e^{-\|W_i\|_2}}{\|W_i\|_2}\right)^2$。虽在 $n e^{-\|W_i\|_2} \ll 1$ 下这些项高一阶指数压低，但实测 OPT-125M 行范数（Fig. 19–20）并不一定都满足 $n e^{-\|W_i\|_2} \ll 1$（且实际 RMSNorm/LayerNorm 含可学习缩放增益 $\gamma_{\text{LN}}$，Eq. 10 未显式计入该缩放系数）。
3. **“Token = 独立原子特征”的过度简化**：
  - 将 LLM 的原子特征直接等同于词表 token 忽略了三个基本事实：（a）自然语言中的真正特征高度相关、具有层级与组合结构（短语、句法、世界知识），并非独立 Bernoulli 变量；（b）稀疏自编码器（SAE）与多维特征研究表明，LLM 隐空间中的概念数量远超词表大小，且部分特征本质上是多维流形而非一维射线（如 **D08** Engels et al. 2025）；（c）词表映射只覆盖了输出层 LM head，未分析中间层 MLP 与注意力头内部“叠加中的计算（computation in superposition）”（Refs. [56, 57]）。
4. **LLM 实证拟合的混杂因素与替代解释**：
  - 在真实 LLM 家族中，宽度 $m$ 与深度 $\ell$、注意力头数、MLP 中间维度 $d_{\text{ff}}$ 以及预训练数据量 $D$（例如 Qwen2.5 相比 OPT/GPT-2 使用了远超量级的训练 token 与更优数据配方）高度共线性！虽然公式 (6) 用 16 个常数 $L_{\setminus m}$ 吸收了不同家族和语料的基线差异，但同一家族内不同规模模型（如 GPT-2 与 OPT）的宽度 $m$ 和深度 $\ell$ 同步增长（$N \propto m^{2.52}$）。
  - **关键替代解释**：正如作者在 Eq. (7) 坦承的，由于 $m$ 与 $\ell$ 耦合，观测到的 $\alpha_m \approx 0.91$ 并不能仅凭损失拟合唯一归因于 $f_m(m) \sim 1/m$；如果深层解析损失本身满足 $f_\ell(\ell) \propto \ell^{-\beta}$ 且恰好在宽深关系 $\ell \propto m^{0.52}$ 下给出 $\ell^{-\beta} \sim m^{-1}$（即 $\beta \approx 2$），或者如果数据流形本征维数 $d$ 恰好满足流形逼近律 $N^{-4/d} \sim m^{-1}$（Sharma & Kaplan [14]），同样能拟合出接近 $-0.91$ 的宽度斜率。要彻底排除这一混淆，必须在固定深度 $\ell$ 时单独扫描宽度 $m$（以及固定 $m$ 单独扫描 $\ell$）来做受控解耦实验。
5. **未涵盖数据缩放与训练动力学**：论文仅考虑无限在线数据下的终态稳态损失，无法解释 Chinchilla 中的数据缩放项 $B/D^{\alpha_D}$（$\alpha_D \approx 0.28\text{–}0.35$）以及训练过程中向量夹角如何演化、特征如何依次“分岔”涌现。
### 12. 与已有论文的联系

严格区分原文**【直接引用】**与知识库跨文献**【概念关联】**如下：

#### 【直接引用】

- **G21 · Babadi & Sompolinsky (2014)**（*Sparseness and expansion in sensory representations*, Neuron 83(5):1213–1226，原文 **Ref. [55]**，在 Section 4 第 9 页引用）：D18 将其列为神经信息处理中的相关稀疏表征模型，并指出语境与目标不同。**深层几何对偶**：G21 研究的是感官皮层中从低维输入向高维隐空间的**稀疏扩展**（expansion，增大输出神经元数以降低表征重叠、提升线性分类器的泛化间隔），而 D18 研究的是 $m \ll n$ 的**稀疏压缩**（compression，将高维特征压入低维隐空间）；但两者共享同一底层数学真理——**改变表征维度本质上是在调控特征向量之间的几何重叠（overlap）从而控制串扰误差**。
- *（注：正文还直接引用了 Olshausen & Field 1996 [54]、Ganguli & Sompolinsky 2012 [52]、Elhage et al. 2022 [27]、Bahri et al. 2024 [15]、Bordelon et al. 2020/2025 [16, 17]、Michaud et al. 2023 [20]、Papyan et al. 2020 [37] 等经典工作。）*
#### 【概念关联】（原文未直接引用，但在知识库理论脉络中高度互补）

- **D19 · Guo, Liu & Gore (2026)**（*Emergent Phases of Superposition*）：与 D18 同属 MIT Jeff Gore / Ziming Liu 团队的直接后续工作，深入剖析叠加态内部涌现的精细相结构与相变动力学，直接填补 D18 “未能解析求解强叠加构型、无法刻画连续角度分配与相变机制”的理论留白。
- **G06 · Barlow (2001)**（*Redundancy Reduction Revisited*）与 **G18 · Gardner-Medwin & Barlow (2001)**：Barlow 在 2001 年将早期的“冗余削减（去相关）”修正为过完备神经编码中的**重叠削减（overlap reduction）**——大脑拥有远多于感受器的皮层神经元，目的是让不同事件的表征重叠尽可能小以便统计推断。D18 为这一洞见提供了现代深度学习的精确几何版本：在 $m \ll n$ 的强叠加下，增大宽度 $m$ 正是在按 $1/m$ 的速率系统执行重叠削减！
- **C02 / C07（SMT）、C03（Yun et al. 2021）、C04（Hillar & Sommer 2015）、C10（Bhalla et al. 2026）**：字典学习与稀疏自编码器（SAE）试图从叠加隐空间中逆向解码稀疏原子特征；D18 在 Section 5（p. 10）指出的“效率—可解释性权衡”直接呼应了 SAE 文献的核心困境：更强的叠加虽使预训练损失按 $1/m$ 高效下降，却加剧了字典原子间的非正交相干性（coherence），使单义特征提取更加困难。
- **D17 · Gurnee et al. (2023)**（*Finding Neurons in a Haystack*）与 **D08 · Engels et al. (2025)**（*Not All Language Model Features Are One-Dimensionally Linear*）：D17 实证发现随着 LLM 规模增大，神经元逐步从高度多义转向更稀疏、更单义的特征分化（呼应重叠 $\sim 1/m$ 下降）；而 D08 发现的环形/多维特征则提示 D18 的“一维原子特征向量”模型需要推广至子空间叠加（subspace superposition）。
- **G05（Wang, Johnston & Fusi 2025）、G08（Johnston & Fusi 2023）、G09（Wakhloo et al. 2026）、G12（Bernardi et al. 2020）**：这组计算神经科学文献研究多任务抽象表征的低维因子化几何与高维非线性混合选择性之间的权衡；D18 的 ETF 装填几何属于最大化区分度的高维各向同性极限（对应近零相关性特征），而 G05/G08/G12 刻画的则是当特征存在共享潜在变量时表征如何向低维抽象流形折叠（在 D18 附录 A.2 中仅被粗略打包进单一常数 $\epsilon_{D,i}$）。
- **G10 · Xu et al. (2020)**（*V-information*）与 **D05 · Gurnee et al. (2026)**（*J-space*）：当表征重叠按 $1/m$ 下降时，计算受限观察者（线性读出 / Softmax 头）所能提取的 $\mathcal{V}$-信息单调增加；而 D05 揭示的共享全局工作空间几何则提示，LLM 的实际瓶颈位于表征容量（$f_m$）与工作空间路由计算（$f_\ell$）的交汇处。
### 13. 与当前研究方向的关系

严格区分作者原始结论、本文解读与延伸研究假说，并逐一回应知识库总体研究背景中的核心问题：

#### 【作者原始结论】

1. 在表征受限（无限数据、$m \ll n$）条件下，模型处于弱叠加还是强叠加态根本改变了神经缩放律的机理：弱叠加是“尾部截断”（$\alpha_m = \alpha - 1$，依赖数据幂律），强叠加是“几何干扰”（平坦分布下普适 $L_m \propto 1/m$）。
2. 开源 LLM（OPT、GPT-2、Qwen2.5、Pythia）与 Chinchilla 模型均运行在强叠加态且词频 $\alpha \approx 1$，实测 LM head 均方重叠按 $1/m$ 衰减、损失宽度指数 $\alpha_m \approx 0.91$（Chinchilla 换算 $0.88$），表明表征叠加是 LLM 神经缩放律的核心驱动机制。
3. 深度带来的解析损失 $f_\ell(\ell)$ 与宽度带来的表征损失 $f_m(m)$ 在最优宽深配置下相互平衡，从而使整体参数缩放表现出与 $1/m$ 一致的行为。
#### 【本文解读】

D18 直接且有力地回应了知识库 8 个核心问题中的 **问题 1、2、3、4、5**：

- **回应问题 1（为何增加神经元/宽度能改善学习）与问题 2（已能存下全部特征后为何继续 Scale Up 仍有用）**：传统直觉把表征容量误解为“能否存下 $n$ 个特征的二元门槛”。D18 揭示了一个颠覆性事实——在强叠加态下，即使 $m \ll n$，模型早就能把**全部** $n$ 个特征都塞进隐空间（$\phi_{1/2} = 1$）；但“存得下”不等于“读得清”！此时继续增大宽度 $m$ 并非为了多存新特征，而是为了**扩大高维球面装填的最小夹角，把不可避免的成对几何干扰** $(w_i \cdot w_j)^2$ **按** $1/m$ **持续压低**，直到 $m$ 达到特征总数 $n$ 实现完全正交！
- **回应问题 3（Representational Capacity vs Statistical Learning Capacity）**：D18 清晰地把两者解耦。在本研究的无限数据设定下，统计学习容量不是瓶颈，瓶颈在于**有限维度下的无干扰表征容量（interference-limited representational capacity）**——其上限并非简单的维度 $m$（正交槽位数），而是存在三层阶梯：正交无干扰容量 $m$、实空间 ETF 低方差叠加容量 $\sim m^2/2$，以及指数级高噪声叠加容量（需靠 $1/m$ 干扰代价换取）。
- **回应问题 4（Barlow 2001 G06 重叠削减与现代叠加干扰的统一）与问题 5（稀疏性与过完备性能否解释缩放律）**：D18 给出了肯定而精确的数学桥梁。Barlow (2001) 的重叠削减在数学上就是最小化非对角 Gram 矩阵元 $(w_i \cdot w_j)^2$；而**稀疏性**是使非线性纠错（ReLU/Softmax）得以生效、让系统跃迁至强叠加态的前提（尽管激活密度 $E$ 仅缩放前因子而不改指数 $1$），**过完备维度扩张**（增大 $m$）则直接通过 Welch 界 / 随机球面几何导出 $1/m$ 的神经缩放律。
#### 【延伸研究假说】

针对知识库尚未被 D18 解决的 **问题 6（无预定义字典的自然表征产生）、问题 7（Jacobian 几何** $G(h)$**、Participation Ratio** $d_{\mathrm{eff}}$**、V-information）与问题 8（连续 Scale Up 下的能力阶段性涌现与分化）**，我们提出以下三条可检验的研究假说：

1. **假说 H1（Jacobian 度量与** $f_m(m)$ **/** $f_\ell(\ell)$ **的几何解耦）**：在真实多层 Transformer 中，计算任意中间层隐表征 $h$ 到输出 logits 的局部雅可比拉回度量 $G(h) = J(h)^\top J(h)$ 及其全局期望 $\bar G = \mathbb{E}[G(h)]$（讨论 01 第 13 节），令其有效表征维度由参与比给出：
$$
d_{\mathrm{eff}} = \frac{\left(\mathrm{tr}\,\bar G\right)^2}{\mathrm{tr}\left(\bar G^2\right)}.
$$

我们假说：若在末层仅由嵌入头叠加主导（对应 D18），则 $d_{\mathrm{eff}}$ 将随物理宽度 $m$ 线性增长（$d_{\mathrm{eff}} \propto m$，各向同性谱），此时损失受限于 $1/d_{\mathrm{eff}} \sim 1/m$；而在中浅层涉及结构解析与流形抽象的阶段（$f_\ell(\ell)$），$d_{\mathrm{eff}}$ 会显著低于 $m$ 并呈现与数据语义复杂度匹配的饱和或阶段性跃升。由此可在不预定义特征字典的前提下（回应问题 6），利用 $d_{\mathrm{eff}} / m$ 比值定量区分模型当前处于“叠加表征受限”还是“抽象解析受限”。
2. **假说 H2（强/弱表征边界** $m^2/2$ **触发离散能力涌现）**：D18 发现强表征特征数遵循 $\phi_1 n \sim m^2/2$ 的非线性相变阈值。对于一项依赖低频组合特征（秩 $r$）的下游能力，当模型宽度跨过临界值 $m_c \sim \sqrt{2r}$ 时，该特征会从被挤压在窄锥中的“弱表征态”（高干扰、线性读出 $\mathcal{V}$-信息极低）跃迁至类 ETF 的“强表征态”（干扰陡降至 $1/m$ 级、$\mathcal{V}$-信息急剧抬升）。这提供了一个**无需牺牲全局平滑 $1/m$ 损失曲线即可解释局部能力阶跃式涌现与分化（问题 8）**的纯几何机制（可直接与 **D19** 的相变分析对接检验）。
3. **假说 H3（受控宽深解耦实验检验替代解释）**：为了严格检验 D18 与流形逼近/深度解析假说的竞争关系，可在同一语料与固定训练 token 数下构建“固定深度 $\ell$ 扫描宽度 $m$”与“固定宽度 $m$ 扫描深度 $\ell$”的受控 Transformer 网格，同时追踪 LM head 的 $\overline{\cos^2 \theta_{ij}}$、各层 $\bar G$ 的参与比 $d_{\mathrm{eff}}$ 以及下游组合任务准确率，从而精确测定 Eq. (7) 中 $f_m(m)$ 与 $f_\ell(\ell)$ 各自的独立幂律指数。

### 14. 推荐阅读顺序及重点章节

1. **第一遍（15 分钟，抓核心图景与直觉）**：先读 **Abstract + Section 1（pp. 1–3）**，重点对照 **Figure 1** 与 **Figure 2**，建立“弱叠加 = 截断遗漏”与“强叠加 = 几何干扰”的核心对比。
2. **第二遍（30 分钟，精读方法与三大结果）**：细读 **Section 2–3（pp. 3–9）**，重点掌握权重衰减调控公式 **Eq. (2)**、序参量 **Eq. (3)**、弱叠加公式 **Eq. (4)**、Welch 界 **Eq. (5)**（以及 ETF 与随机向量的 $1/m$ 统一性）、LLM 拟合公式 **Eq. (6)** 与 **Figures 3–6**。
3. **第三遍（40 分钟，深挖数学附录与边界条件）**：逐行推导 **Appendix A.1（p. 21）** 与 **Appendix A.2（pp. 21–22）**（审视每一步小量展开的成立前提），然后快速浏览 **Appendix D.4（稀疏度不变性 Figs. 14–15）**、**Appendix D.6（特别是** $m^2/2 > n$ **反例检验 Fig. 18）** 与 **Appendix D.7（LLM 行范数恒定性 Fig. 20、词频 Fig. 22 与 Chinchilla 换算 Fig. 23）**。
4. **第四遍（15 分钟，批判性反思与展望）**：精读 **Section 4–5（pp. 9–10）**，重点思考 **Eq. (7)** 的宽深损失平衡、与其他缩放理论（Bahri et al. [15], Michaud et al. [20]）的边界，以及效率 vs 可解释性的权衡。
### 15. 中英文术语表

| English | 中文 | 说明 |
|---|---|---|
| Representation Superposition | 表征叠加 | 神经网络在 $m$ 维隐空间中以非正交向量同时表征 $n > m$ 个特征的现象。 |
| Weak Superposition | 弱叠加 | 仅少数高频特征被近似正交表征（$\phi_{1/2} \sim m/n$），其余低频特征被忽略的体制。 |
| Strong Superposition | 强叠加 | 几乎全部特征均拥有非零表征向量（$\phi_{1/2} \approx 1 \gg m/n$），损失由向量间干扰主导的体制。 |
| Squared Overlap | 平方重叠 | 两个特征向量内积的平方 $(W_i \cdot W_j)^2$（或归一化余弦平方 $\cos^2 \theta_{ij}$），直接度量成对几何干扰。 |
| Welch Bound | Welch 界 | $\mathbb{R}^m$ 中 $\nu \ge m$ 个单位向量最大成对绝对内积的普适下界 $\kappa = \sqrt{(\nu-m)/[m(\nu-1)]} \approx 1/\sqrt{m}$。 |
| Equiangular Tight Frame (ETF) | 等角紧框架 | 精确达到 Welch 界的单位向量构型，所有成对绝对内积完全相等（重叠方差为 0）；实空间中需满足 $\nu \le m(m+1)/2$。 |
| Activation Density ($E$) | 激活密度 | 单个输入样本中平均激活的特征数量 $E = \sum_{i=1}^n p_i$；$E/n$ 衡量稀疏度。 |
| Decoupled Weight Decay / Growth | 解耦权重衰减 / 增长 | 在 AdamW 中独立施加的权重收缩（$\gamma \ge 0$）或单位球面吸引更新（$\gamma < 0$），用以连续调控叠加度。 |
| Strongly / Weakly Represented Features | 强表征 / 弱表征特征 | 强叠加态内部按行范数双峰划分的两类特征：$\|W_i\|_2 > 1$（高频、类 ETF）与 $\|W_i\|_2 < 1$（低频、被压缩）。 |
| Representation-limited Regime | 表征受限体制 | 数据量充足而模型隐空间宽度 $m \ll n$ 构成主要瓶颈的缩放体制（对应 $f_m(m)$）。 |
| Parsing-limited Regime | 解析受限体制 | 由 Transformer 深层上下文处理与推理深度 $\ell$ 构成瓶颈的缩放体制（对应 $f_\ell(\ell)$）。 |
| Variance-limited vs Resolution-limited | 方差受限 vs 分辨率受限 | Bahri et al. (2024) 的两类缩放体制：前者固定数据令 $m \to \infty$（CLT 导出 $1/m$），后者先令数据无穷再增大 $m$。 |
| Language Model Head (LM Head) | 语言模型输出头 | 将 Transformer 末层隐状态投影至词表 logits 的线性权重矩阵 $W \in \mathbb{R}^{n \times m}$。 |
| Intrinsic Uncertainty | 语言内在不确定性 | 自然语言同一前缀存在多种合法续写导致的不可消除熵，钳制了 LLM 词向量行范数的上界。 |
| Model Exponent ($\alpha_m$) / Data Exponent ($\alpha$) | 模型宽度缩放指数 / 数据幂律指数 | 分别刻画损失随宽度的衰减速率 $L \propto m^{-\alpha_m}$ 与特征频率随秩的衰减速率 $p_i \propto i^{-\alpha}$。 |

---

**双向导航**　专题：[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md)　·　讨论：[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　分组：[D｜涌现的边界](README.md)　·　总目录：[涌现相关论文 113 篇｜解读与中英对照](../README.md)

---

## 全文中英对照 · Full-Text Bilingual Edition

**Superposition Yields Robust Neural Scaling**

Yizhou Liu, Ziming Liu, and Jeff Gore
Massachusetts Institute of Technology
`{liuyz, zmliu, gore}@mit.edu`

**叠加造就稳健的神经缩放律**

Yizhou Liu, Ziming Liu, Jeff Gore
麻省理工学院（Massachusetts Institute of Technology）
`{liuyz, zmliu, gore}@mit.edu`

### Abstract ｜ 摘要

The success of today’s large language models (LLMs) depends on the observation that larger models perform better. However, the origin of this neural scaling law, that loss decreases as a power law with model size, remains unclear. We propose that representation superposition, meaning that LLMs represent more features than they have dimensions, can be a key contributor to loss and cause neural scaling. Based on Anthropic’s toy model, we use weight decay to control the degree of superposition, allowing us to systematically study how loss scales with model size. When superposition is weak, the loss follows a power law only if data feature frequencies are power-law distributed. In contrast, under strong superposition, the loss generically scales inversely with model dimension across a broad class of frequency distributions, due to geometric overlaps between representation vectors. We confirmed that open-sourced LLMs operate in the strong superposition regime and have loss scaling inversely with model dimension, and that the Chinchilla scaling laws are also consistent with this behavior. Our results identify representation superposition as a central driver of neural scaling laws, providing insights into questions like when neural scaling laws can be improved and when they will break down.¹

当今大语言模型（LLM）的成功建立在一个经验观察之上：模型规模越大，性能越好。然而，这种神经缩放律——即损失随模型规模呈幂律下降的现象——其根源至今尚不明确。我们提出，表征叠加（representation superposition，即 LLM 所表征的特征数量超过其自身维度）可能是导致损失并引发神经缩放律的关键因素。基于 Anthropic 提出的玩具模型，我们利用权重衰减来调控叠加程度，从而系统性地研究损失如何随模型规模进行缩放。在弱叠加情形下，仅当数据特征频率服从幂律分布时，损失才遵循幂律关系；相反，在强叠加情形下，由于表征向量之间的几何重叠，损失在广泛的频率分布类别下均普遍与模型维度成反比缩放。我们证实，开源 LLM 正处于强叠加机制中，其损失与模型维度成反比缩放，且 Chinchilla 缩放律亦与该行为相一致。我们的研究表明，表征叠加是神经缩放律的核心驱动力，从而为“神经缩放律何时能够改进以及何时会失效”等问题提供了深刻洞见。¹

¹ Code is available at [https://github.com/liuyz0/SuperpositionScaling](https://github.com/liuyz0/SuperpositionScaling)

¹ 代码公开于 [https://github.com/liuyz0/SuperpositionScaling](https://github.com/liuyz0/SuperpositionScaling)

### 1 Introduction ｜ 1 引言

The remarkable success of large language models (LLMs) has been driven by the empirical observation that increasing model size, training data, and compute consistently leads to better performance [1–4]. Across a wide range of tasks — including language understanding [1, 5, 6], math [7–10], and code generation [11, 12] — larger models achieve lower loss, higher accuracy, and greater generalization abilities [2, 13]. This consistent trend, known as neural scaling laws, has been observed across multiple model families and architectures, fueling the development of increasingly large models [2–4]. These scaling laws have not only shaped the current strategies for building better models but have also raised fundamental questions about why such simple and universal patterns emerge in complex learning systems.

大语言模型（LLM）之所以取得显著成功，源于一个经验观察：增加模型规模、训练数据量和计算量能够持续带来更优的性能 [1–4]。在语言理解 [1, 5, 6]、数学推理 [7–10] 以及代码生成 [11, 12] 等广泛任务中，更大的模型往往能够实现更低的损失、更高的准确率以及更强的泛化能力 [2, 13]。这一被称为神经缩放律（neural scaling laws）的一贯趋势在多种模型家族与架构中均被观测到，并持续推动着规模日益庞大的模型的研发 [2–4]。这些缩放律不仅塑造了当前构建更强模型的实践策略，也提出了一个根本性问题：为何在如此复杂的学习系统中会涌现出如此简洁而普适的规律？

The power-law loss with model size plays a central role in both the practical design and the theoretical understanding of large-scale machine learning systems, yet its origin remains inconclusive [3, 14–25]. Various explanations have been proposed, drawing from statistical learning theory and empirical phenomenological models, including improved function or manifold approximation in larger models [14, 15], and enhanced representation or skill learning in larger models [19–22]. In the limit of infinite data, many of these explanations predict a power-law decay of loss with model size, provided the underlying data distribution also follows a power law. The scaling exponents are sensitive to the properties of the data distribution. Moreover, the connection between these mechanistic explanations and the behavior of actual LLMs needs further exploration.

损失随模型规模呈幂律衰减的现象，在大规模机器学习系统的工程设计与理论理解中均居于核心地位，但其成因迄今仍无定论 [3, 14–25]。学者们从统计学习理论与经验唯象模型出发提出了多种解释，包括更大模型具备更强的函数或流形逼近能力 [14, 15]，以及更强的表征或技能学习能力 [19–22]。在无限数据的极限下，只要底层数据分布也服从幂律，许多此类解释都会预测损失随模型规模呈幂律衰减，且其缩放指数对数据分布的性质高度敏感。此外，这些机制性解释与真实 LLM 的行为之间的联系仍有待进一步探究。

**Figure 1:** Superposition leads to robust and fast power-law loss decay with model size. (a) Illustration of no superposition where a three-dimensional space can at most represent three features without any interference (overlap). (b) Toy model results in the regime of weak superposition, where we set data dimension $n = 10240$ (number of features). The toy model will be introduced; more details are in Appendix D.1. (c) Illustration of superposition: there are more features than the dimension of the space. (d) The same toy models in the strong superposition regime show lower losses, which are on power laws with model dimension and have exponents close to 1 (color coding same as panel b). The gray points are from actual LLMs, which have a similar power-law exponent near 1.

**图 1：** 叠加带来随模型规模稳健且快速的幂律损失衰减。(a) 无叠加示意图：三维空间在无任何干扰（重叠）的情况下最多只能表征三个特征。(b) 弱叠加机制下的玩具模型结果，其中数据维度（特征数量）设为 $n = 10240$。该玩具模型将在下文介绍，更多细节见附录 D.1。(c) 叠加示意图：特征数量多于空间的维度。(d) 相同的玩具模型在强叠加机制下表现出更低的损失，其随模型维度呈幂律变化且指数接近 1（颜色编码与图 b 相同）。灰色数据点来自真实的 LLM，它们展现出接近 1 的相似幂律指数。

When considering LLMs specifically, it becomes clear that representation or embedding can be a limiting factor, which is closely related to a phenomenon called **superposition** [26, 27], yet this aspect has not been thoroughly studied. LLMs must learn embedding vectors for tokens, process these representations through transformer layers to predict the next token, and use a final projection (the language model head) to generate the output. Conceptually, fitting functions or manifolds and learning skills or grammars are primarily tasks of the transformer layers, while representation is more directly tied to the embedding matrix and the language model head. To represent more than fifty thousand tokens — or even more abstract concepts — within a hidden space of at most a few thousand dimensions, the quality of representations is inevitably constrained by the model dimension or width, contributing to the final loss. Although models can represent more features than their dimensionality would suggest through a mechanism known as superposition [27], prior works on neural scaling laws seem to fall in the weak superposition regime implicitly [15–20], which may be less relevant to the regime where LLMs operate. This gap leads us to study

具体考察 LLM 时可以明显发现，表征或嵌入本身可能成为瓶颈因素；这与一种被称为**叠加**（superposition）[26, 27] 的现象密切相关，但这一方面尚未得到充分研究。LLM 必须为词元（token）学习嵌入向量，通过 Transformer 层处理这些表征以预测下一个词元，并经由最终投影层（即语言模型输出头）生成输出。从概念上讲，拟合函数或流形以及学习技能或语法主要是 Transformer 层的任务，而表征则更直接地与嵌入矩阵和语言模型输出头相关联。要在至多几千维的隐藏空间中表征超过五万个词元——乃至更多抽象概念——表征质量不可避免地受限于模型维度（宽度），进而贡献于最终损失。尽管模型可以通过称为叠加的机制表征超出其维度的特征数量 [27]，但先前关于神经缩放律的研究似乎都隐含地落在弱叠加机制中 [15–20]，这可能与 LLM 实际运行的机制相关性较低。这一研究空白促使我们探索以下问题：

> **Question: How will superposition influence the loss scaling with model dimension (width)?**
> Varying the degree of superposition and data structure, when is the loss a power law? And if the loss is a power law, what will the exponent be?
>

> **核心问题：叠加将如何影响损失随模型维度（宽度）的缩放行为？**
> 当改变叠加程度与数据结构时，损失在什么条件下服从幂律？若损失服从幂律，其缩放指数又将是多少？
>

We adopt a toy model construction similar to [27] to study how superposition affects neural scaling laws. In the toy model, representations are learned by recovering data, each composed of multiple latent features. These features in data have different frequencies of occurrence, reflecting their relative importance. Weak superposition means that only the most frequent features are perfectly represented, while the others are ignored. As illustrated in Figure 1a, the first three of six features are represented in the three-dimensional space without interference, and the remaining three are omitted. We find that in the weak superposition regime, the scaling of loss with model dimension depends sensitively on how feature frequency decays with rank: the loss follows a power law with model size only if the feature frequencies themselves follow a power law, provided that $m$ is sufficiently large (Figure 1b). By contrast, strong superposition allows many more features to be represented, albeit with overlap in the representation (Figure 1c). In this regime, the model displays a robust behavior: loss scales inversely with model dimension across different data frequency distributions (Figure 1d). Remarkably, we find that actual LLMs follow a similar scaling. We summarize our contributions as

我们采用与文献 [27] 类似的玩具模型构造来研究叠加如何影响神经缩放律。在该玩具模型中，模型通过重构由多个潜在特征组成的数据来学习表征。数据中的这些特征具有不同的出现频率，反映其相对重要性。弱叠加意味着仅有最频繁的特征得到完美表征，其余特征则被忽略。如图 1a 所示，在六个特征中，前三个在三维空间中无干扰地得以表征，而其余三个被舍弃。我们发现，在弱叠加机制下，损失随模型维度的缩放高度敏感地依赖于特征频率随排名的衰减方式：当 $m$ 足够大时，只有当特征频率本身服从幂律分布，损失才会随模型规模呈幂律变化（图 1b）。相比之下，强叠加允许表征多得多的特征，尽管表征之间存在重叠（图 1c）。在这一机制下，模型展现出稳健的行为：在多种不同的数据频率分布下，损失均与模型维度成反比缩放（图 1d）。引人注目的是，我们发现真实的 LLM 也遵循类似的缩放规律。我们将本文的主要贡献总结如下：

> **Main results/messages**
> - Loss in the weak superposition regime depends on summing frequencies of ignored features, which is a power law if frequencies follow a power law.
> - In the strong superposition regime, loss arises from the interference between representations and can have robust “one over width” scaling because of the geometry.
> - LLMs exhibit strong superposition and agree quantitatively with our toy model predictions.

> **主要结果与核心结论**
> - 弱叠加机制下的损失取决于被忽略特征的频率总和；若特征频率服从幂律分布，则损失呈现幂律。
> - 在强叠加机制下，损失源于表征之间的相互干扰，且由于几何结构的作用，能够呈现稳健的“与宽度成反比（one over width）”缩放行为。
> - LLM 展现出强叠加特性，并在定量层面与我们玩具模型的理论预测相一致。

The rest of the paper will elaborate on the takeaways. In Section 2, we introduce the toy model, describe the data sampling procedure, and explain how we control the degree of superposition. Section 3 presents the detailed results. In Section 4, we compare our findings to related works. Finally, Section 5 summarizes our conclusions and discusses limitations and future directions.

本文其余部分将对上述核心结论展开详细阐述。第 2 节介绍玩具模型、数据采样过程以及调控叠加程度的方法；第 3 节给出详细的实验与理论结果；第 4 节将我们的发现与相关工作进行比较；最后，第 5 节总结全文结论并讨论局限性与未来研究方向。

### 2 Methods ｜ 2 方法

To understand the relationship between superposition and data structure, we need a toy model to represent data features simple enough yet not simpler — two key principles need to be reflected, (i) there are more features to represent than the dimension of the model, and (ii) features occur in data with different frequencies. Later, we will discuss how the loss due to representation studied here may affect the overall final loss in LLMs.

为了理解叠加与数据结构之间的关系，我们需要构建一个足够简洁但又不失本质的玩具模型来表征数据特征——它必须体现两条关键原则：(i) 待表征的特征数量多于模型维度；(ii) 特征在数据中以不同频率出现。稍后，我们将讨论此处研究的表征损失如何影响 LLM 的最终整体损失。

**Figure 2:** Toy model of superposition. (a) Architecture and loss of the toy model. (b and c) A row of the matrix $W$, denoted by $W_i$, is the representation of feature $i$. (b) No superposition represented the most frequent features, i.e., the first three ($n = 6$ features in $m = 3$ dimensional space), without interference. In the frequency-rank plot, height means feature $i$'s frequency $p_i$, and color means the $i$th row vector's norm $\|W_i\|_2$. (c) With superposition, features are all represented, while the representations $W_i$ overlap.

**图 2：** 叠加的玩具模型。(a) 玩具模型的架构与损失函数。(b 与 c) 矩阵 $W$ 的第 $i$ 行记作 $W_i$，即特征 $i$ 的表征向量。(b) 无叠加情形下，模型无干扰地表征最频繁的特征，即前三个特征（$m = 3$ 维空间中的 $n = 6$ 个特征）。在频率–排名图中，高度代表特征 $i$ 的频率 $p_i$，颜色代表第 $i$ 行向量的范数 $\|W_i\|_2$。(c) 在叠加情形下，所有特征均得到表征，但各表征向量 $W_i$ 之间相互重叠。

We adopt the toy model of superposition from Anthropic [27] (an autoencoder) with minor modifications (Figure 2a). Input $x \in \mathbb{R}^n$ is a vector with data dimension $n$ being the number of atomic (or irreducible) features. Each element $x_i$ in $x$ is interpreted as the activation of this sample at feature $i$, which follows

我们采用了 Anthropic 提出的叠加玩具模型 [27]（一个自编码器），并进行了少量修改（图 2a）。输入 $x \in \mathbb{R}^n$ 是一个向量，其中数据维度 $n$ 表示原子（或不可约）特征的数量。$x$ 中的每个元素 $x_i$ 解释为该样本在特征 $i$ 上的激活值，其服从如下分布：

$$
x_i = u_i v_i, \; u_i \sim \mathrm{Bernoulli}(p_i) \; \& \; v_i \sim U(0, 2). \tag{1}
$$

Here, $u_i$ sampled from a Bernoulli distribution controls whether the feature $i$ is activated, and $v_i$ sampled from a uniform distribution controls the activation strength once feature $i$ is activated. All samples are i.i.d. The frequency of feature $i$ to appear in the data is $p_i$. Without loss of generality, we make the indices of features the same as their frequency or importance rank. The data structure is then about how $p_i$ decreases with rank $i$. The expected number of activations in one input will be referred to as activation density: $E = \sum_{i=1}^{n} p_i$. The model learns hidden representations by recovering the data, which cannot be done perfectly because the model dimension $m$ is much smaller than the number of possible features in the data $n$. The trainable parameters are a weight matrix $W \in \mathbb{R}^{n \times m}$ and a bias vector $b \in \mathbb{R}^n$. The weight matrix embeds data $x$ into a hidden space with dimension $m$, $h = W^T x$, with $m \ll n$. In practice, we fix $n$ as a large number and change the model dimension $m$. We use $W$ to read out the embedding, where $y = \mathrm{ReLU}(W h + b)$. The loss is defined as the difference between the recovered $y$ and the original $x$, $L = \langle \|y - x\|_2^2 \rangle_x$, where $\langle \cdot \rangle_x$ means average over $x$ distribution.

其中，从伯努利分布采样的 $u_i$ 控制特征 $i$ 是否被激活，而从均匀分布采样的 $v_i$ 则控制在特征 $i$ 激活后的激活强度。所有样本均为独立同分布（i.i.d.）。特征 $i$ 在数据中出现的频率为 $p_i$。不失一般性，我们令特征的索引与其频率或重要性排名一致。于是，数据结构便体现为 $p_i$ 如何随排名 $i$ 递减。单个输入中激活特征的期望数量称为激活密度（activation density）：$E = \sum_{i=1}^{n} p_i$。模型通过重构数据来学习隐藏表征，但由于模型维度 $m$ 远小于数据中可能存在的特征数 $n$，重构无法做到完美。可训练参数包括权重矩阵 $W \in \mathbb{R}^{n \times m}$ 和偏置向量 $b \in \mathbb{R}^n$。权重矩阵将数据 $x$ 嵌入到维度为 $m$ 的隐藏空间中，即 $h = W^T x$，满足 $m \ll n$。在实践中，我们将 $n$ 固定为一个较大的数并改变模型维度 $m$。我们使用 $W$ 来读出该嵌入，得到 $y = \mathrm{ReLU}(W h + b)$。损失定义为重构结果 $y$ 与原始输入 $x$ 之间的差异，即 $L = \langle \|y - x\|_2^2 \rangle_x$，其中 $\langle \cdot \rangle_x$ 表示对 $x$ 的分布取期望。

We can now formally introduce superposition. Note that $W_i$ is the representation of feature $i$ in the hidden space, where we use $W_i$ to denote the $i$th row of the $W$ matrix. We emphasize the following

现在我们可以正式引入叠加的定义。注意 $W_i$ 表示特征 $i$ 在隐藏空间中的表征，其中我们用 $W_i$ 记矩阵 $W$ 的第 $i$ 行。我们强调以下核心概念：

> **Key concepts**
> - Feature frequency: $p_i$ is the probability that feature $i$ is activated (non-zero) in a sample, which is assumed to decrease with $i$.
> - Sparsity: We say features are sparse when $E/n$ is small.
> - The feature $i$ is represented (in the hidden space) when $W_i$ is non-zero.

> **核心概念**
> - **特征频率**：$p_i$ 是特征 $i$ 在样本中被激活（非零）的概率，假定其随 $i$ 递减。
> - **稀疏性**：当 $E/n$ 较小时，我们称特征是稀疏的。
> - 当 $W_i$ 非零时，称特征 $i$（在隐藏空间中）**被表征**。

No superposition ideally means the first $m$ rows of $W$ form an orthogonal basis (i.e., the first $m$ most important features represented perfectly) and the rest of the rows are zero (i.e., the rest of the features ignored or lost), as illustrated in Figure 2b. Superposition means that there are more than $m$ rows in $W$ with non-zero norms (Figure 2c).

理想情况下的无叠加意味着 $W$ 的前 $m$ 行构成一组正交基（即前 $m$ 个最重要的特征被完美表征），而其余各行均为零（即其余特征被忽略或丢失），如图 2b 所示。叠加则意味着 $W$ 中有超过 $m$ 行的范数非零（图 2c）。

We next summarize important facts of this toy model [27]:

接下来我们总结该玩具模型的若干重要性质 [27]：

> **Preliminaries**
> Superposition cannot lead to lower losses in a linear model (without ReLU function) due to the large amount of interference. ReLU and negative biases can cancel off interference, realizing error correction. With this non-linearity, superposition can be preferred when feature frequencies are more even (better not to ignore features) and features are sparse in data (error correction is easier).
>

> **预备知识**
> 在线性模型（不含 ReLU 激活函数）中，由于存在大量干扰，叠加无法带来更低的损失。ReLU 与负偏置可以抵消干扰，从而实现误差校正。在这种非线性的作用下，当特征频率分布较为均匀（最好不要忽略特征）且数据中特征较为稀疏（误差校正更容易）时，模型会更倾向于采用叠加。
>

We can see that in Figure 1, where features are sparse in data, the losses in the strong superposition regime are indeed much smaller than those in the weak superposition regime across several feature frequency distributions.

我们可以看到，在特征于数据中较为稀疏的图 1 中，在多种特征频率分布下，强叠加机制中的损失确实远小于弱叠加机制中的损失。

If one regime is more preferred, we want to approach it more quickly in training. If it is not preferred, we also want to study the scaling behaviors scientifically in that regime. To this end, we introduce a decoupled weight decay (or growth) term in training to tune the degree of superposition:

如果某一机制更受偏好，我们希望在训练中更快地收敛到该机制；如果某一机制不受偏好，我们也希望能够在该机制下科学地研究其缩放行为。为此，我们在训练中引入一个解耦权重衰减（或增长）项来调控叠加程度：

$$
W_{i, t+1} = \begin{cases}
W_{i, t} - \eta_t \gamma W_{i, t}, & \gamma \ge 0, \\
W_{i, t} - \eta_t \gamma W_{i, t} (1/\|W_{i, t}\|_2 - 1), & \gamma < 0,
\end{cases} \tag{2}
$$

where $\eta_t$ is the learning rate and $W_{i,t}$ is the $i$th row of the weight matrix at step $t$ (vector operations are element-wise). For weight decay $\gamma < 0$, the update corresponds to gradient descent on $(\|W_{i,t}\|_2 - 1)^2$, encouraging unit-norm rows. We implement this weight decay in AdamW [28] optimizer with a warm-up and cosine decay learning rate schedule (details in Appendix B). At each training step, we sample new data.

其中 $\eta_t$ 为学习率，$W_{i,t}$ 为第 $t$ 步时权重矩阵的第 $i$ 行（向量运算按元素进行）。当权重衰减系数 $\gamma < 0$ 时，该更新对应于对 $(\|W_{i,t}\|_2 - 1)^2$ 执行梯度下降，从而鼓励各行向量趋近单位范数。我们在 AdamW [28] 优化器中实现了这一权重衰减，并配合预热（warm-up）与余弦衰减（cosine decay）学习率调度策略（详见附录 B）。在每个训练步中，我们都重新采样新数据。

**Figure 3:** Weight decay can tune the degree of superposition. (a) Positive weight decay ($\gamma = 1$ in the figure) has $\|W_i\|_2$ near 0 or 1, with frequent features more likely to be represented (color means $\|W_i\|_2$ in frequency-rank plots). Negative weight decay ($\gamma = -1$) has $\|W_i\|_2$ around 1. We show results when $\alpha = 1$, $m = 100$, yet the claim is generally true. (b) For all models, small weight decays lead to strong superposition, and large weight decays lead to no superposition ($\phi_{1/2} \approx m/n$). More data in Appendix D.3.

**图 3：** 权重衰减可以调控叠加程度。(a) 正权重衰减（图中 $\gamma = 1$）使 $\|W_i\|_2$ 集中在 0 或 1 附近，且高频特征更可能被表征（频率–排名图中的颜色代表 $\|W_i\|_2$）。负权重衰减（$\gamma = -1$）使 $\|W_i\|_2$ 集中在 1 附近。此处展示的是 $\alpha = 1$、$m = 100$ 时的结果，但该结论普遍成立。(b) 对所有模型而言，较小的权重衰减会导致强叠加，而较大的权重衰减会导致无叠加（$\phi_{1/2} \approx m/n$）。更多数据见附录 D.3。

We find that the weight decay can robustly control superposition. We first see that important features tend to be represented (associated $\|W_i\|_2 > 0$), and norms of $W_i$ become bimodal, clustering near 0 or 1 (Figure 3a). This allows us to define the fraction of represented features as

我们发现，权重衰减能够稳健地控制叠加程度。首先可以看到，重要特征倾向于被表征（对应的 $\|W_i\|_2 > 0$），且 $W_i$ 的范数呈双峰分布，聚集在 0 或 1 附近（图 3a）。据此，我们可以将被表征特征的比例定义为：

$$
\phi_{1/2} = |\{i : \|W_i\|_2 > 1/2\}| / n, \tag{3}
$$

namely, the fraction of rows with norm larger than $1/2$.² We found that weight decay can tune superposition for all models we trained, with small weight decay $\gamma$ giving strong superposition, i.e., $\phi_{1/2} \approx 1 \gg m/n$, and large weight decay corresponding to weak superposition, i.e., $\phi_{1/2} \sim m/n$ (Figure 3b). The ability of weight decay to tune superposition is robust to feature frequency distributions (Appendix D.3). We can then systematically study scaling behaviors in different regimes.

即范数大于 $1/2$ 的行所占的比例。² 我们发现，在我们训练的所有模型中，权重衰减都能有效调控叠加程度：较小的权重衰减 $\gamma$ 对应强叠加，即 $\phi_{1/2} \approx 1 \gg m/n$；较大的权重衰减对应弱叠加，即 $\phi_{1/2} \sim m/n$（图 3b）。权重衰减调控叠加的能力对不同的特征频率分布均具有稳健性（附录 D.3）。由此，我们可以系统地研究不同机制下的缩放行为。

² In theory, we should use $0$ as the threshold. The choice, $1/2$, may minimize misclassifications since norms are near $0$ or $1$. Our result is robust to this threshold since norms are very concentrated.

² 理论上应以 $0$ 作为阈值。由于各行向量的范数集中在 $0$ 或 $1$ 附近，选取 $1/2$ 可以最小化误分类。鉴于范数分布高度集中，我们的结果对该阈值具有稳健性。

The toy model differs from LLMs in architecture, data, and loss. Since we focus on representations rather than next-token prediction, we omit transformer layers. Conceptually, LLMs map a document to a token, with inputs and outputs in different spaces, while the toy model operates within a single shared space. Despite this, the toy model captures key aspects of language structure through engineered sparsity and feature importance, making its data structure aligned with that of LLMs at a high level. While LLMs use cross-entropy loss and the toy model uses squared error, we can show that this does not affect the scaling behaviors (Appendix A.2). Thus, the toy model is a suitable abstraction for studying representation-limited scaling.

该玩具模型在架构、数据和损失函数上均与 LLM 存在差异。由于我们关注的是表征而非下一词元预测，因此省略了 Transformer 层。从概念上讲，LLM 将一段文档映射到一个词元，其输入与输出处于不同空间，而玩具模型则在单一共享空间内运作。尽管如此，玩具模型通过人为设计的稀疏性与特征重要性捕捉了语言结构的核心方面，使其数据结构在高层面上与 LLM 保持一致。虽然 LLM 采用交叉熵损失而玩具模型采用均方误差，但我们可以证明这并不影响缩放行为（附录 A.2）。因此，该玩具模型是研究表征受限缩放行为的恰当抽象。

### 3 Results ｜ 3 实验结果

For a systematic scan, we set $p_i \propto 1/i^\alpha$ in this section and can vary the **data exponent** $\alpha$ to change how skewed $p_i$ is.³ The **activation density** $E$ is set as $1$, whose value can be shown to not affect the scaling (Appendix D.4). We fix **data dimension** $n = 1000$, vary **model dimension** $m$ from $10$ to $100$, and sweep **weight decay** $\gamma$ from $-1$ to $1$. We fit final test losses as a power law, $L \propto 1/m^{\alpha_m}$, and call $\alpha_m$ the **model exponent**. More details on hyperparameters are in Appendix B.2.

为了进行系统扫描，我们在本节中设定 $p_i \propto 1/i^\alpha$，并可通过改变**数据指数**（data exponent）$\alpha$ 来调节 $p_i$ 的偏斜程度。³ **激活密度**（activation density）$E$ 设为 $1$，可以证明其取值不影响缩放行为（附录 D.4）。我们固定**数据维度**（data dimension）$n = 1000$，在 $10$ 到 $100$ 之间变化**模型维度**（model dimension）$m$，并在 $-1$ 到 $1$ 之间扫描**权重衰减**（weight decay）$\gamma$。我们将最终测试损失拟合为幂律形式 $L \propto 1/m^{\alpha_m}$，并将 $\alpha_m$ 称为**模型指数**（model exponent）。关于超参数的更多细节见附录 B.2。

³ The word or phrase frequency in natural language follows Zipf's law, which is a power law ($\alpha = 1$).

³ 自然语言中的词频或短语频率遵循齐夫定律（Zipf's law），即一种幂律分布（$\alpha = 1$）。

#### 3.1 Weak superposition ｜ 3.1 弱叠加

We seek to understand when loss follows a power law with model dimension, and what determines the exponent when it does in the weak superposition regime. Consider an idealized case where the top $\phi_{1/2} n$ most frequent features are perfectly represented (no overlap), where $\phi_{1/2}$ is the fraction of represented features. The optimal biases are $b_i = 0$ for $i \le \phi_{1/2} n$ and $b_i = \langle x_i \rangle$ for $i > \phi_{1/2} n$ [27]. The loss can then be written as:

我们希望理解在弱叠加区间内，损失何时会随模型维度呈幂律变化，以及在呈幂律变化时是什么决定了其指数。考虑一种理想情形：最频繁的前 $\phi_{1/2} n$ 个特征被完美表征（无重叠），其中 $\phi_{1/2}$ 表示被表征特征的比例。此时最优偏置满足：当 $i \le \phi_{1/2} n$ 时 $b_i = 0$，当 $i > \phi_{1/2} n$ 时 $b_i = \langle x_i \rangle$ [27]。由此，损失可写为：

$$
L = \sum_{i > \phi_{1/2} n} \langle (x_i - \langle x_i \rangle)^2 \rangle = \sum_{i > \phi_{1/2} n} (\langle v^2 \rangle p_i - \langle v \rangle^2 p_i^2) \approx \langle v^2 \rangle \sum_{i > \phi_{1/2} n} p_i. \tag{4}
$$

The last approximation is right when $p_i \ll 1$ for $i > \phi_{1/2} n$ and $p_i^2$ terms are negligible. We use the definition of $x_i = u_i v_i$, where $v \sim U(0, 2)$, giving $\langle v^2 \rangle = 4/3$. We can use the integral $\int_{\phi_{1/2} n}^n p_i \mathrm{d}i$ to estimate the summation, yielding an expression that depends on the number of represented, $\phi_{1/2} n$, and the data exponent, $\alpha$ (Appendix D.5). We find that, in the weak superposition regime, the actual losses closely match this prediction (Figure 4a). Focusing on cases closest to the ideal no-superposition scenario, where $\phi_{1/2} n = m$ and the first $m$ features are represented, we observe that such cases occur when $\alpha > 1$ and yield a model exponent $\alpha_m \approx \alpha - 1$ (Figure 4b). This matches the theoretical expectation that $\int_m^n p_i \mathrm{d}i \propto m^{-\alpha+1}$ when $n \gg m$ and $\alpha > 1$. Thus, in the weak superposition regime, loss scaling is well described by the contribution of unlearned features, that is, the total frequency of features not represented by the model.

当对 $i > \phi_{1/2} n$ 均有 $p_i \ll 1$ 且 $p_i^2$ 项可忽略时，最后一步近似成立。利用 $x_i = u_i v_i$ 的定义，其中 $v \sim U(0, 2)$，可得 $\langle v^2 \rangle = 4/3$。我们可以用积分 $\int_{\phi_{1/2} n}^n p_i \mathrm{d}i$ 来估计该求和，从而得到一个依赖于被表征特征数 $\phi_{1/2} n$ 与数据指数 $\alpha$ 的表达式（附录 D.5）。我们发现，在弱叠加区间内，实际损失与该理论预测高度吻合（图 4a）。聚焦于最接近理想无叠加情景的情形——即 $\phi_{1/2} n = m$ 且前 $m$ 个特征得到表征——我们观察到这类情形出现在 $\alpha > 1$ 时，并给出模型指数 $\alpha_m \approx \alpha - 1$（图 4b）。这与当 $n \gg m$ 且 $\alpha > 1$ 时 $\int_m^n p_i \mathrm{d}i \propto m^{-\alpha+1}$ 的理论预期相符。因此，在弱叠加区间内，损失缩放可以很好地由未被学习特征的贡献来刻画，即未被模型表征的特征的总频率。

**Figure 4:** Loss at weak superposition can be well described by the frequency sum of ignored features. (a) Observation and theory at weak superposition (i.e., Equation (4) as a function of number of represented features, $\phi_{1/2} n$) agree when weight decay $\gamma$ is positive. (b) For those closest to the ideal no superposition case, we expect $\alpha_m = \alpha - 1$, which is close to measured values. Error bars are standard errors. Details in Appendix D.5.

**图 4：** 弱叠加下的损失可以很好地由被忽略特征的频率之和来描述。（a）当权重衰减 $\gamma$ 为正时，弱叠加下的观测结果与理论预测（即作为被表征特征数量 $\phi_{1/2} n$ 之函数的式 (4)）一致。（b）对于最接近理想无叠加的情形，我们预期 $\alpha_m = \alpha - 1$，这与实测值接近。误差棒表示标准误。详见附录 D.5。

We can now answer our Question in the weak superposition regime.

现在，我们可以在弱叠加区间内回答我们提出的问题。

> **Result 1: “Power law in, power law out” in the weak superposition regime**
> The loss is governed by a sum of frequencies of less frequent and not represented features. Ideally, there are model dimension $m$ most important features being represented. If feature frequencies follow a power law, $p_i \propto 1/i^\alpha$ with $\alpha > 1$, the loss or the summation starting at $m$ will be a power law with $m$ with exponent $\alpha - 1$.
>

> **结果 1：弱叠加区间内的“幂律输入，幂律输出”**
> 损失由频率较低且未被表征的特征的频率之和主导。在理想情况下，共有与模型维度 $m$ 相等的最重要特征被表征。如果特征频率遵循幂律 $p_i \propto 1/i^\alpha$ 且 $\alpha > 1$，那么从 $m$ 开始的求和（即损失）将随 $m$ 呈幂律缩放，指数为 $\alpha - 1$。
>

This finding of the specific toy model agrees with previous works with very different settings [15–20], where some power-law skill importance or spectrum is assumed.

这一具体玩具模型的发现与先前在截然不同设定下的研究结论一致 [15–20]，这些研究均假设了某种幂律分布的技能重要性或特征谱。

#### 3.2 Strong superposition ｜ 3.2 强叠加

We next turn to the strong superposition regime. Consider the case where only feature $j$ is activated. The output $y_j$ has activation $\sim W_i \cdot W_j$, leading to a loss that scales as squared overlaps $(W_i \cdot W_j)^2$ due to the definition of loss. The loss arises from the non-zero overlaps between representation vectors. We cannot solve the weight matrix $W$ in this regime. The section goes back and forth between theoretical ansatz and experimental observations to understand the high-level behaviors.

接下来我们转向强叠加区间。考虑仅有特征 $j$ 被激活的情形。输出 $y_j$ 的激活幅度为 $\sim W_i \cdot W_j$，根据损失的定义，这会导致损失按平方重叠 $(W_i \cdot W_j)^2$ 进行缩放。损失源于表征向量之间的非零重叠。在该区间内我们无法解析求解权重矩阵 $W$。本节将在理论拟设（ansatz）与实验观测之间交替推进，以理解其高层行为。

We start by considering relatively even feature frequencies, where trained $W_i$ are expected to be isotropic. One simplest theoretical ansatz of isotropic vectors is i.i.d. vectors uniformly on the unit sphere. In $\mathbb{R}^m$, the squared overlap of two such random vectors follows $\mathrm{Beta}(\frac{1}{2}, \frac{m-1}{2})$ distribution, and therefore has mean $1/m$ and variance $\frac{2(m-1)}{m^2(m+2)} \sim 2/m^2$. The squared overlaps for isotropic random vectors typically obey $1/m$ scaling.

我们首先考虑特征频率相对均匀的情形，此时训练得到的 $W_i$ 预期是各向同性的。各向同性向量最简单的理论拟设之一，是单位球面上独立同分布且均匀采样的随机向量。在 $\mathbb{R}^m$ 中，两个此类随机向量的平方重叠服从 $\mathrm{Beta}(\frac{1}{2}, \frac{m-1}{2})$ 分布，因此其均值为 $1/m$，方差为 $\frac{2(m-1)}{m^2(m+2)} \sim 2/m^2$。各向同性随机向量的平方重叠通常遵循 $1/m$ 缩放律。

**Figure 5:** Loss scaling at strong superposition is explained via geometry. (a) The row norm distribution is bimodal around $1$. (b) The more frequent the features are, the more likely their norms are greater than $1$. (c) Variance of squared overlaps for features with $\|W_i\|_2 > 1$ is smaller than that of random unit vectors, i.e., $\frac{2(m-1)}{m^2(m+2)}$. Overlaps are calculated using directions $W_i / \|W_i\|_2$. We show the measured variances ($\gamma = -0.55$) divided by the above theory value for random vectors. (d) The features with $\|W_i\|_2 > 1$ have $1/m$ mean squared overlaps, where we plotted all the data when $\gamma < 0$. (e) At strong superposition ($\gamma < 0$), $\alpha_m = 1$ if feature frequencies are flat ($\alpha$ small) due to isotropic vector geometry. But $\alpha_m \approx 2(\alpha - 1)$ if the feature frequencies are skewed ($\alpha$ large). Error bars are standard errors. More details in Appendix D.6.

**图 5：** 强叠加下的损失缩放可通过几何结构加以解释。（a）行范数分布在 $1$ 附近呈双峰形态。（b）特征越频繁，其范数大于 $1$ 的可能性越高。（c）满足 $\|W_i\|_2 > 1$ 的特征的平方重叠方差小于随机单位向量的理论方差 $\frac{2(m-1)}{m^2(m+2)}$。重叠基于单位方向向量 $W_i / \|W_i\|_2$ 计算。图中展示了实测方差（$\gamma = -0.55$）除以上述随机向量理论值的比值。（d）满足 $\|W_i\|_2 > 1$ 的特征具有 $1/m$ 的均方重叠，图中绘制了所有 $\gamma < 0$ 的数据。（e）在强叠加下（$\gamma < 0$），若特征频率较为平坦（$\alpha$ 较小），由于各向同性向量几何结构，$\alpha_m = 1$；但若特征频率偏斜（$\alpha$ 较大），则 $\alpha_m \approx 2(\alpha - 1)$。误差棒表示标准误。更多细节见附录 D.6。

The actual trained $W_i$ have structures whose norms are bimodal near $1$ (Figure 5a), and more important features tend to have larger vector norm (Figure 5b). We want to understand how such a structure will change the scaling of overlaps. It turns out that for better error correction (using bias to cancel interference), the model needs to minimize the maximum overlap rather than the sum of squared overlaps. Consider $\nu$ unit vectors $w_i \in \mathbb{R}^m$ with $\nu \ge m$. It can be shown that [29]

实际训练得到的 $W_i$ 具有特定结构：其范数在 $1$ 附近呈双峰分布（图 5a），且更重要的特征往往具有更大的向量范数（图 5b）。我们希望理解这种结构会如何改变重叠的缩放行为。事实表明，为了实现更好的纠错（即利用偏置抵消干扰），模型需要最小化最大重叠而非平方重叠之和。考虑 $\mathbb{R}^m$ 中的 $\nu$ 个单位向量 $w_i$，其中 $\nu \ge m$。可以证明 [29]：

$$
\max_{i \ne j} |w_i \cdot w_j| \ge \sqrt{\frac{\nu - m}{m(\nu - 1)}} \equiv \kappa. \tag{5}
$$

The lower bound, $\kappa \approx \sqrt{1/m}$ when $\nu \gg m$. The bound is met when the vectors form an equal angle tight frame (ETF) [30–32], which has no variance in absolute overlaps and appears in contexts such as quantum measurements [33–36] and neural collapse [37, 38]. ETFs in real spaces can only exist if $\nu \le \frac{m(m+1)}{2}$ [30–32]. We find that the $W_i$ with $\|W_i\| > 1$ associated with important features tend to be ETF-like (Figure 5, c and d): the variance of squared overlaps is smaller than that of random vectors and can be near $0$ for even feature frequencies (small $\alpha$); the mean of squared overlaps collapse on $1/m \approx \kappa^2$. Being ETF or ETF-like can help error correction and reduce loss values, but would not change the typical scaling with $m$ if the number of vectors is much larger than $m$. Similar to ETFs, whose number of vectors is bounded, the number of vectors $W_i$ with $\|W_i\| > 1$ is around $m^2/2$ (Appendix D.6), and the less important features tend not to be represented (norm lower than $1$).

当 $\nu \gg m$ 时，该下界满足 $\kappa \approx \sqrt{1/m}$。当这些向量构成等角紧框架（equal angle tight frame, ETF）[30–32] 时该下界取等；ETF 的绝对重叠方差为零，且常见于量子测量 [33–36] 与神经坍缩（neural collapse）[37, 38] 等领域。在实空间中，ETF 仅在 $\nu \le \frac{m(m+1)}{2}$ 时才能存在 [30–32]。我们发现，与重要特征相关、满足 $\|W_i\| > 1$ 的 $W_i$ 往往呈现类 ETF（ETF-like）结构（图 5c 与 5d）：其平方重叠的方差小于随机向量，并且在特征频率均匀（$\alpha$ 较小）时可接近 $0$；其平方重叠的均值则坍缩在 $1/m \approx \kappa^2$ 上。构成 ETF 或类 ETF 结构有助于纠错并降低损失值，但只要向量数量远大于 $m$，就不会改变其随 $m$ 的典型缩放律。与向量数量受上界约束的 ETF 类似，满足 $\|W_i\| > 1$ 的向量 $W_i$ 的数量约为 $m^2/2$（附录 D.6），而较不重要的特征往往不被充分表征（范数低于 $1$）。

Vectors of these less important features cannot be explained with a simple theoretical ansatz. Yet, combining the lessons from random vectors and ETF, we expect the squared overlaps to scale as $1/m$ robustly for isotropic vectors (confirmed in Appendix D.6). Considering all the overlaps when feature frequencies are even, we then predict the loss to scale as $1/m$, which is true (Figure 5e).

这些较不重要特征的向量无法用简单的理论拟设来解释。然而，综合随机向量与 ETF 带来的启示，我们预期对于各向同性向量，平方重叠将稳健地按 $1/m$ 缩放（附录 D.6 对此进行了验证）。综合考虑特征频率均匀时的所有重叠，我们进而预测损失按 $1/m$ 缩放，这与实验结果相符（图 5e）。

When the feature frequencies are skewed (large $\alpha$), we find that the model exponent $\alpha_m$ increases with $\alpha$ and becomes greater than $1$. Vectors being non-isotropic, i.e., important features having much smaller overlaps, may lead to larger $\alpha_m$. To illustrate this idea, we conjecture an extreme situation where the $m^2/2$ most important features can be ETF-like and contribute negligible loss compared to the less important ones. In the worst case (Appendix A.1), the less important features lead to a loss proportional to $\sum_{i=m^2/2}^n p_i \sim m^{-2(\alpha-1)}$, i.e., $\alpha_m = 2(\alpha - 1)$, which is close to observations (Figure 5e). The real configuration of $W_i$ is more complicated than this simple conjecture, requiring advanced future studies on when $\alpha_m$ loses robustness and how it depends on feature frequencies sensitively then. To conclude the section, we have

当特征频率偏斜（$\alpha$ 较大）时，我们发现模型指数 $\alpha_m$ 随 $\alpha$ 增大而增大，并超过 $1$。向量的非各向同性——即重要特征具有小得多的重叠——可能导致更大的 $\alpha_m$。为了阐明这一想法，我们设想一种极端情况：最重要的前 $m^2/2$ 个特征可以呈类 ETF 结构，相比于较不重要的特征，其贡献的损失可忽略不计。在最坏情况下（附录 A.1），较不重要的特征导致的损失正比于 $\sum_{i=m^2/2}^n p_i \sim m^{-2(\alpha-1)}$，即 $\alpha_m = 2(\alpha - 1)$，这与实验观测接近（图 5e）。实际中 $W_i$ 的几何排布比这一简单猜想更为复杂，需要未来深入研究 $\alpha_m$ 何时失去鲁棒性，以及届时它如何敏感地依赖于特征频率。总结本节，我们得到：

> **Result 2: Geometric origin of** $1/m$ **loss scaling (**$\alpha_m = 1$**) at strong superposition**
> For even feature frequencies, vectors $W_i$ tend to be isotropic in space with squared overlaps scaling like $1/m$ when $n \gg m$, leading to the robust $1/m$ power-law loss. For skewed feature frequencies, representation vectors are heterogeneous in space, making loss sensitive to feature frequencies, where it might need power-law frequencies to have power-law losses.
>

> **结果 2：强叠加下** $1/m$ **损失缩放（**$\alpha_m = 1$**）的几何起源**
> 当特征频率较为均匀时，向量 $W_i$ 在空间中趋于各向同性，且在 $n \gg m$ 时平方重叠按 $1/m$ 缩放，从而产生稳健的 $1/m$ 幂律损失。当特征频率偏斜时，表征向量在空间中呈非均匀分布，使损失对特征频率变得敏感，此时可能需要特征频率服从幂律分布才能得到幂律损失。
>

#### 3.3 LLMs ｜ 3.3 大语言模型

Finally, we explore how our findings might be relevant to real LLMs [39–42]. As a naive mapping, we treat tokens as atomic features, with data dimension $n$ equal to the vocabulary size. The model dimension $m$ for LLMs is known. We analyze the language model head, denoted by the weight matrix $W$. Through the norm and interference distributions of the rows of $W$, we claim LLMs are in superposition (Appendix D.7). If we measure token frequency, it follows a power law with exponent $\alpha$ close to $1$ (Appendix D.7). We conclude, based on the knowledge from toy models, that LLMs operate in a superposition regime, and expect loss to be related to squared overlaps $\sim 1/m$. We next calculated the mean squared overlaps of normalized rows $W_i/\|W_i\|_2$, and found they roughly obey $1/m$ scaling (Figure 6a). We argue that cross-entropy loss, given that the overlaps are small in absolute value, can be expanded and approximately scales as the mean square overlaps (Appendix A.2). We therefore expect the loss of representation-limited LLMs to have $1/m$ scaling. LLM losses are close to a linear function of $1/m$ (Appendix D.7). Yet when $m \to \infty$, the extrapolation of losses does not hit $0$. The non-zero intersection can be due to intrinsic uncertainty in language. Increasing model sizes decreases “wrong” interferences but cannot eliminate uncertainty in the data. So, as in previous papers where loss is decomposed into model size part, dataset size part, and a constant [3], we fit our loss values by the following,

最后，我们探讨我们的发现与真实大语言模型（LLMs）[39–42] 之间可能存在的联系。作为一种朴素的对应关系，我们将词元（token）视为原子特征，令数据维度 $n$ 等于词表大小。大语言模型的模型维度 $m$ 是已知的。我们分析记为权重矩阵 $W$ 的语言模型头（language model head）。通过考察 $W$ 各行的范数分布与干扰分布，我们认为大语言模型处于表征叠加状态（附录 D.7）。如果我们度量词元频率，其遵循指数 $\alpha$ 接近 $1$ 的幂律分布（附录 D.7）。基于从玩具模型中获得的认识，我们推断大语言模型运行在叠加区间内，并预期其损失与平方重叠 $\sim 1/m$ 相关。接着，我们计算了归一化行向量 $W_i/\|W_i\|_2$ 的均方重叠，发现其大致遵循 $1/m$ 缩放律（图 6a）。我们论证，鉴于重叠的绝对值较小，交叉熵损失可以进行展开，并近似按均方重叠缩放（附录 A.2）。因此，我们预期处于表征受限区间的大语言模型损失具有 $1/m$ 缩放律。大语言模型的损失确实接近 $1/m$ 的线性函数（附录 D.7）。然而当 $m \to \infty$ 时，损失的外推值并不趋近于 $0$。这一非零截距可能源于语言本身的内在不确定性。增大模型规模可以减少“错误的”干扰，但无法消除数据中的不确定性。因此，与先前将损失分解为模型规模项、数据集规模项以及常数项的研究类似 [3]，我们采用下式拟合损失值：

$$
L = C_m / m^{\alpha_m} + L_{\setminus m}, \tag{6}
$$

where the model size part $C_m / m^{\alpha_m}$ is universal (model size is a function of $m$), and $L_{\setminus m}$ contains loss irrelevant to model size, depending on the evaluation dataset and model class. The fitting yields $\alpha_m = 0.91 \pm 0.04$ (Figure 6b). We inferred from the Chinchilla models [3] that due to model size $N \propto m^{2.52 \pm 0.03}$ (Appendix D.7), $\alpha_m = (2.52 \pm 0.03) \times \alpha_N = 0.88 \pm 0.06$, where $\alpha_N = 0.35 \pm 0.02$ [47] is the power-law exponent of loss with model size. The exponents $\alpha_m$ from LLMs are close to $1$. We highlight the finding as

其中与模型规模相关的项 $C_m / m^{\alpha_m}$ 是普适的（模型规模是 $m$ 的函数），而 $L_{\setminus m}$ 包含与模型规模无关的损失，取决于评测数据集与模型类别。拟合结果为 $\alpha_m = 0.91 \pm 0.04$（图 6b）。我们由 Chinchilla 模型 [3] 推得：由于模型规模满足 $N \propto m^{2.52 \pm 0.03}$（附录 D.7），故 $\alpha_m = (2.52 \pm 0.03) \times \alpha_N = 0.88 \pm 0.06$，其中 $\alpha_N = 0.35 \pm 0.02$ [47] 是损失随模型参数量变化的幂律指数。从大语言模型中测得的指数 $\alpha_m$ 均接近 $1$。我们将这一发现强调为：

> **Result 3: Superposition is an important mechanism behind LLM neural scaling laws**
> LLMs operate in the strong superposition regime. The squared overlaps of token representations scale as $1/m$, token frequencies are flat ($\alpha = 1$), and the model size relevant loss scales closely to $1/m$, agreeing with the toy model prediction.
>

> **结果 3：表征叠加是大语言模型神经缩放律背后的重要机制**
> 大语言模型运行在强叠加区间内。词元表征的平方重叠按 $1/m$ 缩放，词元频率分布相对平坦（$\alpha = 1$），且与模型规模相关的损失近似按 $1/m$ 缩放，这与玩具模型的理论预测一致。
>

**Figure 6:** Superposition may explain the neural scaling law observed in actual LLMs. We evaluate four open-sourced model classes, Opt [39], GPT2 [40], Qwen [41], and Pythia [42], which have model sizes from around 100M to 70B (evaluation details in Appendix C). (a) We found the mean square overlaps of $W_i / \|W_i\|_2$ roughly follow $1/m$ scaling, where $W$ is the language model head. (b) The model class is reflected by color as panel a, while we use shapes for evaluation datasets [43–46]. The loss related to model size is fitted as a power law, yielding empirical $\alpha_m = 0.91 \pm 0.04$ close to $1$. More analysis in Appendix D.7.

**图 6：** 表征叠加或许可以解释实际大语言模型中观测到的神经缩放律。我们评测了四类开源模型——Opt [39]、GPT2 [40]、Qwen [41] 与 Pythia [42]，其模型规模从约 100M 到 70B 不等（评测细节见附录 C）。（a）我们发现 $W_i / \|W_i\|_2$ 的均方重叠大致遵循 $1/m$ 缩放律，其中 $W$ 为语言模型头。（b）模型类别如子图 a 一样用颜色区分，评测数据集 [43–46] 则用形状区分。将与模型规模相关的损失拟合为幂律，得到经验指数 $\alpha_m = 0.91 \pm 0.04$，接近 $1$。更多分析见附录 D.7。

### 4 Related works ｜ 4 相关工作

Neural scaling laws were first characterized empirically [2], demonstrating that for LLMs, the cross-entropy loss improves predictably as a power-law with increased model size (parameters), dataset size, or compute, over multiple orders of magnitude. This finding is built on earlier observations (e.g. [48]) that deep learning performance scales in a smooth power-law fashion with data and model growth. Many works showed the surprisingly universal nature of such scaling behaviors across architectures and tasks [2–4], directing further development of LLMs.

神经缩放律最初是通过经验研究刻画出来的 [2]，表明对于大语言模型，交叉熵损失在跨越多个数量级上会随模型规模（参数量）、数据集规模或计算量的增加而以可预测的幂律形式改善。这一发现建立在更早期的观察之上（例如 [48]），即深度学习性能会随数据与模型规模的增长呈平滑的幂律缩放。大量研究表明，这类缩放行为在不同架构与任务之间具有令人惊讶的普适性 [2–4]，并指导了大语言模型的进一步发展。

Several heuristic toy models have been proposed to explain neural scaling laws. One common view is that models aim to fit data manifolds or functions, and the scaling exponents depend strongly on the structure of the data [14, 15]. Another group of models assumes the network learns discrete features or skills [19, 20], whose importance follows a power-law distribution, giving results the same as ours in the weak superposition regime. One toy model predicts that loss scales inversely with model width [25], arguing that parameters independently perform the same task with noise, and the scaling follows from the central limit theorem. However, this model applies in the overparameterized cases and may be less relevant to LLMs.

已有若干启发式玩具模型被提出用于解释神经缩放律。一种常见观点认为，模型的目标是拟合数据流形或函数，而缩放指数强烈依赖于数据的结构 [14, 15]。另一类模型假设网络学习离散的特征或技能 [19, 20]，其重要性服从幂律分布，这给出的结果与我们在弱叠加区间内的结论相同。还有一种玩具模型预测损失与模型宽度成反比 [25]，认为各个参数在存在噪声的情况下独立执行相同任务，缩放行为源于中心极限定理。然而，该模型适用于过参数化情形，与大语言模型的相关性可能较低。

More formal approaches rely on similar heuristics. The scaling behavior depends on how the dataset size and model size approach infinity. When the dataset is fixed and model size grows to infinity, the system is variance-limited, and loss scales as $1/m$ by central limit theorem arguments [15]. When the dataset size grows to infinity first, the loss scaling enters the resolution-limited regime. In linear models or kernel methods, this leads to $\alpha_m = \alpha' - 1$ [15–18], seemingly consistent with our weak superposition regime. Here, $\alpha'$ is the exponent of the power-law decay of kernel eigenvalues, which can be seen as abstract feature importance. Considering neural tangent kernels, $\alpha'$ depends on both data and the model configuration. Our work may be framed as mechanistically showing that $\alpha' = \alpha$ ($\alpha$ is the intrinsic data exponent) when models have no superposition, and $\alpha'$ is something else when models have strong superposition, which is new. The resolution-limited regime has also been described as fitting the data manifold [15].

更为形式化的方法也依赖于类似的启发式思想。缩放行为取决于数据集规模与模型规模趋于无穷的方式。当数据集固定而模型规模趋于无穷时，系统处于方差受限区间，由中心极限定理论证可知损失按 $1/m$ 缩放 [15]。当数据集规模率先趋于无穷时，损失缩放进入分辨率受限区间。在线性模型或核方法中，这会导出 $\alpha_m = \alpha' - 1$ [15–18]，表面上与我们的弱叠加区间一致。此处 $\alpha'$ 是核特征值幂律衰减的指数，可视为抽象的特征重要性。若考虑神经正切核（neural tangent kernels），$\alpha'$ 同时取决于数据与模型配置。我们的工作可以从机制上理解为：当模型不存在叠加时，$\alpha' = \alpha$（$\alpha$ 为数据的内在指数）；而当模型处于强叠加时，$\alpha'$ 取其他值——这是一个新发现。分辨率受限区间也曾被描述为对数据流形的拟合 [15]。

Our toy model is based on Anthropic’s model of superposition [27] (an autoencoder), with modifications to the data sampling. The original study explored how data structure influences superposition but did not explicitly control it. Related models have appeared in compressed sensing [49–53] and neural information processing [54, 55], yet with distinct contexts and objectives. Besides representation, people also studied calculation in superposition [56, 57].

我们的玩具模型基于 Anthropic 提出的叠加模型 [27]（一种自编码器），并对数据采样方式作了修改。原始研究探讨了数据结构如何影响叠加，但并未对其进行显式调控。相关模型也曾出现在压缩感知 [49–53] 和神经信息处理 [54, 55] 领域，但背景与目标各不相同。除表征之外，学界还研究了叠加态下的计算问题 [56, 57]。

### 5 Discussion ｜ 5 讨论

Our work is built on observations of the toy model and analysis without rigorously solving the toy model. We are thus limited to explaining deeper behaviors in the toy model. Our analysis of LLMs suggests they are in the strong superposition regime, but the underlying reasons were not studied in detail. We believe one reason is that features are sparse in language, as the number of tokens required to predict one token is much less than the total number of tokens. The softmax function may also be important since it is strong at error correction, giving superposition an advantage.

我们的工作建立在对玩具模型的观测与分析之上，而未对该玩具模型进行严格解析求解。因此，我们在解释玩具模型中更深层次行为方面仍存在局限。我们对大语言模型的分析表明它们处于强叠加区间，但尚未详细研究其背后的原因。我们认为其中一个原因是语言中的特征具有稀疏性，因为预测单个词元所需的词元数量远小于词表中的词元总数。softmax 函数也可能起重要作用，因为它具有很强的纠错能力，从而赋予表征叠加显著优势。

Neural scaling laws also include scaling laws with dataset size and with training steps, which we did not study. At each step, a fixed number of new data points are used for optimization. So, we expect the scaling with the total data amount and that with training steps will be the same, similar to the results at weak superposition [20]. However, in the strong superposition regime, data or training step scaling is related to angle distribution and how angles between representations evolve, which cannot be easily explained without rigorous solving.

神经缩放律还包括随数据集规模以及训练步数变化的缩放律，这些内容我们并未在本文中研究。在每一步优化中，都会使用固定数量的新数据样本。因此，我们预期随总数据量变化的缩放律与随训练步数变化的缩放律应当一致，这类似于弱叠加下的结果 [20]。然而，在强叠加区间内，数据或训练步数缩放律与夹角分布以及表征之间夹角的演化方式密切相关，若无严格求解则难以轻易解释。

We focused on representation loss, yet LLMs should also have losses due to parsing or processing in the transformer layers. We imagine that the loss associated with model size can be written as

本文聚焦于表征损失，但大语言模型还应存在源于 Transformer 层中解析或处理过程的损失。我们设想，与模型规模相关的损失可以写为：

$$
C_m / m^{\alpha_m} = f_m(m) + f_\ell(\ell), \tag{7}
$$

where $\ell$ is the depth of the LLM, $f_m$ and $f_\ell$ are two functions capturing the loss due to representation and parsing, respectively. A future direction is to study the parsing-limited scaling (i.e, $f_\ell(\ell)$ function) independently. It is also plausible that the observed scaling of inference time [58] is connected to this parsing-limited regime. We here write the equality because $\ell$ depends on $m$ in LLMs [39–42]. Given model size $N$, $m$ and $\ell$ are constrained (roughly, $N \propto m^2 \ell$). There is an optimal $m$-$\ell$ relationship such that the loss $f_m(m) + f_\ell(\ell)$ can be minimized given $N$ [59]. At this optimal $m$-$\ell$ relationship, $f_m(m)$ and $f_\ell(\ell)$ should be balanced. Therefore, we expect $f_\ell(\ell)$ to be similar to $f_m(m)$. And if $f_m(m) \sim 1/m$ due to superposition and $f_\ell(\ell)$ is similar, we can measure an empirical $\alpha_m \approx 1$ from data, which is true. Or, if the width-limited loss is much larger, we can also observe that the total loss due to model size has $\alpha_m \approx 1$. We conclude that superposition in any case is an important mechanism underlying neural scaling laws.

其中 $\ell$ 为大语言模型的深度，$f_m$ 与 $f_\ell$ 分别是刻画表征损失与解析损失的两个函数。未来的一个研究方向是独立研究解析受限缩放（即函数 $f_\ell(\ell)$）。已观测到的推理时间缩放行为 [58] 也很可能与这一解析受限区间存在关联。我们在此写出该等式，是因为在大语言模型中 $\ell$ 依赖于 $m$ [39–42]。给定模型参数量 $N$，$m$ 与 $\ell$ 受到约束（大致满足 $N \propto m^2 \ell$）。在给定 $N$ 的条件下，存在最优的 $m$-$\ell$ 关系，使损失 $f_m(m) + f_\ell(\ell)$ 达到最小 [59]。在这一最优 $m$-$\ell$ 关系下，$f_m(m)$ 与 $f_\ell(\ell)$ 应当相互平衡。因此，我们预期 $f_\ell(\ell)$ 的量级与 $f_m(m)$ 相当。而如果由于表征叠加有 $f_m(m) \sim 1/m$ 且 $f_\ell(\ell)$ 与之相当，那么从数据中便能测得经验指数 $\alpha_m \approx 1$，这与实测一致；或者，如果宽度受限损失远大于解析损失，我们同样会观测到与模型规模相关的总损失满足 $\alpha_m \approx 1$。我们得出结论：无论哪种情况，表征叠加都是神经缩放律背后的重要机制。

Beyond explaining existing phenomena, our results may offer guidance for future LLM development and training strategies:

除了解释既有现象之外，我们的结果还可为未来大语言模型的研发与训练策略提供指导：

> Assuming our explanation of width scaling is correct, we ask **can we change the loss scaling with width to be faster than power laws, or to have larger exponents?** The answer is **no** for natural languages but may be **yes** for domain tasks with super skewed feature frequencies. Another question is **when the scaling law will stop?** Based on our naive connection between features and tokens, the answer is that when the model dimension reaches the vocabulary size, the loss limited by width will deviate from a power law and vanish. However, the vocabulary size may set a lower bound for the true number of independent things in language, then the power law with width may continue for a longer time.

> 假设我们对宽度缩放的解释是正确的，我们提出问题：**能否让损失随宽度的缩放速度超过幂律，或获得更大的缩放指数？对于自然语言而言，答案是不能**；但对于特征频率极度偏斜的特定领域任务，答案则可能是**可以**。另一个问题是：**缩放律将在何时终止？**基于我们将特征与词元直接对应的朴素联系，答案是当模型维度达到词表大小时，受宽度限制的损失将偏离幂律并趋于消失。然而，词表大小可能只是语言中真实独立事物数量的一个下界，因此随宽度变化的幂律缩放可能会持续更长时间。

Recognizing that superposition benefits LLMs, encouraging superposition could enable smaller models to match the performance of larger ones (with less superposition) and make training more efficient. Architectures such as nGPT [60], which constrain hidden states and weight matrix rows to the unit sphere (promoting superposition), demonstrate improved performance. Optimizers that stabilize training without weight decay have also shown promising results [61], potentially due to enhanced superposition. Yet, these improvements may be related to altering coefficients in the neural scaling laws rather than the exponents. We also acknowledge that encouraging superposition may cause difficulties for the mechanistic interpretation of models and AI safety [27, 62].

认识到表征叠加对大语言模型有益后，鼓励叠加有望使较小模型达到更大模型（叠加程度较低）的性能，并提升训练效率。诸如 nGPT [60] 等将隐状态与权重矩阵行向量约束在单位球面上的架构（从而促进叠加）已经展现出性能提升。在不使用权重衰减的情况下稳定训练的优化器也显示出令人鼓舞的结果 [61]，其潜在原因或许正是增强了叠加。不过，这些改进可能更多地源于改变神经缩放律中的前置系数，而非改变缩放指数。我们也承认，鼓励叠加可能会给模型的机制可解释性（mechanistic interpretation）及人工智能安全带来困难 [27, 62]。

As a side note, with the same pre-training loss, LLMs with different degrees of superposition may exhibit differences in emergent abilities such as reasoning or trainability via reinforcement learning [63], requiring future studies.

顺带一提，在相同的预训练损失下，具有不同叠加程度的大语言模型在涌现能力（如推理能力）或通过强化学习进行训练的可训练性方面可能表现出差异 [63]，这有待未来进一步研究。

In conclusion, we studied when loss can be a power law and what the exponent should be with different data properties and degrees of superposition. We found that geometric interference at strong superposition may explain the LLM neural scaling laws observed [3]. Our results contribute to a deeper understanding of modern artificial intelligence systems, which also open various directions for future research. We hope our insights will support the continued development and training of more capable and efficient LLMs.

综上所述，我们研究了在不同数据属性与叠加程度下，损失何时会服从幂律分布以及对应的缩放指数应为何值。我们发现，强叠加状态下的几何干扰或许能够解释已观测到的大语言模型神经缩放律 [3]。我们的结果有助于更深入地理解现代人工智能系统，同时也开辟了多个未来研究方向。我们希望这些洞见能为持续研发与训练更强大、更高效的大语言模型提供支持。

### Acknowledgments and Disclosure of Funding ｜ 致谢与资助声明

We are grateful for feedback and suggestions from Yasaman Bahri, Cengiz Pehlevan, Surya Ganguli, Blake Bordelon, Daniel Kunin, and the anonymous reviewers. The authors acknowledge the MIT Office of Research Computing and Data for providing high performance computing resources that have contributed to the research results reported within this paper. J. G. thanks the Sloan Foundation for funding. The authors declare no competing interests.

我们衷心感谢 Yasaman Bahri、Cengiz Pehlevan、Surya Ganguli、Blake Bordelon、Daniel Kunin 以及匿名审稿人提供的反馈与建议。作者感谢麻省理工学院研究计算与数据办公室（MIT Office of Research Computing and Data）提供的高性能计算资源，这些资源为本文报告的研究成果作出了贡献。J. G. 感谢斯隆基金会（Sloan Foundation）的资助。作者声明不存在利益冲突。

### Appendix A: Theoretical Analysis ｜ 附录 A：理论分析

#### A.1 Toy model loss ｜ A.1 玩具模型损失

We provide a simple analysis for toy model loss scaling. The expected loss in the weak superposition regime is well explained by Equation (4). We do not need to repeat it here.

我们为玩具模型的损失缩放提供一个简明分析。弱叠加区间的期望损失已由式 (4) 充分解释，此处不再赘述。

In the strong superposition regime, we consider an even special data sampling, where data $x$ is sampled such that each data point has and only has one activated feature. The frequency for feature $i$ to be activated is still $p_i$. After determining which feature is activated, say $i$, we still sample $x_i$ as $v_i$ from $U(0, 2)$. This sampling is different from the experiments. Yet, since we learned that activation density does not affect scaling exponent (Figure 14), we expected this analysis to predict at least the scaling exponent. Under the assumptions, we have

在强叠加区间，我们考虑一种更为特殊的数据采样方式：对数据 $x$ 进行采样时，每个数据点有且仅有一个特征被激活。特征 $i$ 被激活的频率仍为 $p_i$。在确定被激活的特征（设为 $i$）之后，我们仍从均匀分布 $U(0, 2)$ 中采样 $x_i$ 记为 $v_i$。这一采样方式与实验设置有所不同；但由于我们已知激活密度不影响缩放指数（见图 14），我们预期该分析至少能够预测缩放指数。在这些假设下，我们有

$$
L = \sum_{i=1}^{n} p_i \left\langle \sum_{j \neq i} \operatorname{ReLU}^2(W_j \cdot W_i v_i + b_j) + \left(\operatorname{ReLU}(W_i \cdot W_i v_i + b_i) - v_i\right)^2 \right\rangle_{v_i}. \tag{8}
$$

We are unable to solve for the optimal $W$ and $b$ such that this loss $L$ is minimized. Yet, it is easy to see that we want $\|W_i\|_2^2$ to be close to $1$, $W_j \cdot W_i$ to be as small as possible, and $b_j$ to be small negative values of the same order of magnitude as $W_i \cdot W_j$, such that the interference terms $\operatorname{ReLU}(W_j \cdot W_i v_i + b_j)$ may vanish and the recovered feature value $\operatorname{ReLU}(W_i \cdot W_i v_i + b_i)$ can be close to the real one $v_i$.

我们无法直接求解使该损失 $L$ 最小化的最优参数 $W$ 和 $b$。但不难看出，我们希望 $\|W_i\|_2^2$ 接近 $1$，$W_j \cdot W_i$ 尽可能小，且 $b_j$ 为与 $W_i \cdot W_j$ 同量级的小负值，从而使干扰项 $\operatorname{ReLU}(W_j \cdot W_i v_i + b_j)$ 得以消除，并使恢复出的特征值 $\operatorname{ReLU}(W_i \cdot W_i v_i + b_i)$ 接近真实值 $v_i$。

For convenience, based on the observation that the vector norms are bimodal around $1$ in the strong superposition regime, we define strongly represented features as those that have $\|W_i\|_2 > 1$, which are more frequent and ETF-like, and weakly represented ones for those with $\|W_i\|_2 < 1$. We can quantify the fraction of strongly represented as

为方便起见，基于强叠加区间内向量范数在 $1$ 附近呈双峰分布的观测结果，我们将满足 $\|W_i\|_2 > 1$ 的特征定义为强表征特征——这些特征出现频率更高且呈类等角紧框架（ETF-like）几何结构；将满足 $\|W_i\|_2 < 1$ 的特征定义为弱表征特征。我们可以将强表征特征所占的比例量化为

$$
\phi_1 = |\{i : \|W_i\|_2 > 1\}|/n, \tag{9}
$$

which significantly exceeds $m/n$ and is around the ETF expectation $m^2/2n$ (Figure 16).

该比例显著高于 $m/n$，并接近等角紧框架（ETF）的理论预期值 $m^2/2n$（见图 16）。

We now review our conjectured extreme configuration, consisting of strongly represented and weakly represented features. The first $\phi_1 n$ most important features are considered to be strongly represented, whose absolute overlap with any other representation scales as $\sqrt{1/m}$. The rest of the features are weakly represented and squeezed into a small angle such that they have small overlaps with the strongly represented, while they can have large overlaps with each other. With such a configuration, the first $\phi_1 n$ terms in the summation of Equation (8) will scale as $1/m$ since each term $\langle \cdots \rangle_{v_i}$ scales as $1/m$. The rest of the terms in Equation (8), in the worst scenario that the terms $\langle \cdots \rangle_{v_i}$ do not decrease obviously with $m$, will be proportional to $\sum_{i=\phi_i n}^{n} p_i$. If the strongly represented features dominate, we can have $1/m$ scaling for the loss. On the contrary, when the weakly represented dominate, we expect the loss to have scaling like $\sum_{i=\phi_i n}^{n} p_i$. More specifically, if $p_i \sim 1/i^\alpha$ ($\alpha > 1$) and we use $m^2/2$ to approximate $\phi_i n$, the loss scales as $1/m^{2(\alpha-1)}$.

现在我们来回顾所猜想的由强表征特征与弱表征特征组成的极端几何构型。前 $\phi_1 n$ 个最重要的特征被视为强表征特征，它们与任意其他表征的绝对重叠度按 $\sqrt{1/m}$ 缩放。其余特征均为弱表征特征，被挤压在一个很小的夹角范围内，使得它们与强表征特征的重叠度很小，而彼此之间可以存在较大的重叠。在此构型下，式 (8) 求和中的前 $\phi_1 n$ 项将按 $1/m$ 缩放，因为每一项 $\langle \cdots \rangle_{v_i}$ 均按 $1/m$ 缩放。对于式 (8) 中的其余各项，在最坏情况下——即 $\langle \cdots \rangle_{v_i}$ 并不随 $m$ 明显减小——其贡献将正比于 $\sum_{i=\phi_i n}^{n} p_i$（译注：原文此处及下文下标写作 $\phi_i$，指代上文定义的 $\phi_1$）。如果强表征特征占主导，损失将呈现 $1/m$ 的缩放行为；反之，当弱表征特征占主导时，我们预期损失将按 $\sum_{i=\phi_i n}^{n} p_i$ 缩放。更具体地说，若 $p_i \sim 1/i^\alpha$（$\alpha > 1$）且用 $m^2/2$ 来近似 $\phi_i n$，则损失按 $1/m^{2(\alpha-1)}$ 缩放。

#### A.2 Cross-entropy loss ｜ A.2 交叉熵损失

We provide the reason why cross-entropy loss also scales as squared overlaps. We consider the last hidden state after going through the normalization layer is $W_i / \|W_i\|_2$, such that the output should be the $i$th token. By constructing such an example, we ignore possible loss due to parsing but focus on the loss just due to representation. The loss from this data point is

下面我们解释为何交叉熵损失同样按重叠度的平方缩放。考虑经过归一化层后的最后一个隐藏状态为 $W_i / \|W_i\|_2$，使其对应的目标输出为第 $i$ 个 token。通过构造这样一个例子，我们忽略可能由解析（parsing）过程引起的损失，而专注于仅由表征引起的损失。该数据点对应的损失为

$$
L = -\ln \frac{e^{\|W_i\|_2}}{\sum_j e^{W_i \cdot W_j / \|W_i\|_2}} = \ln \left[ 1 + \sum_{j \neq i} e^{W_i \cdot W_j / \|W_i\|_2 - \|W_i\|_2} \right]. \tag{10}
$$

We assume that $W_i \cdot W_j / \|W_i\|_2$ is much smaller than $1$ since we know the overlap scale as $1/m$. We then approximate the loss via Taylor expansion

由于已知重叠度按 $1/m$ 缩放，我们假设 $W_i \cdot W_j / \|W_i\|_2$ 远小于 $1$。随后通过泰勒展开对该损失进行近似，得到

$$
L = \ln \left[ 1 + (n - 1)e^{-\|W_i\|_2} + \sum_{j \neq i} \left[ W_i \cdot W_j / \|W_i\|_2 + (W_i \cdot W_j / \|W_i\|_2)^2 / 2 \right] e^{-\|W_i\|_2} \right]. \tag{11}
$$

In the first thought, the summation $\sum_{j \neq i} W_i \cdot W_j$ should be zero since there are positive and negative overlaps distributed evenly if the vectors span the whole space. But in language, one sentence can have different continuations, connecting different tokens. For example, both putting “cats” or “dogs” after “I like” are legit. The existence of data “I like” then will tend to squeeze different tokens closer to each other. The summation $W_i \cdot W_j$ should be a small positive constant $\epsilon_{D,i}$ related to the correlation in data. The reason we keep the second-order term is clear now as they are the lowest order terms related to model sizes. We keep expanding the $\ln$ function and have

乍看之下，如果向量张成整个空间，正负重叠度应当均匀分布，从而求和项 $\sum_{j \neq i} W_i \cdot W_j$ 应为零。但在自然语言中，同一个句子可以有多种不同的续写，从而将不同的 token 关联起来。例如，在“I like”之后接“cats”或“dogs”都是合理的。因此，“I like”这类数据的存在会倾向于将不同的 token 挤压得彼此更近。求和项 $W_i \cdot W_j$ 应当等于一个与数据相关性有关的小正常数 $\epsilon_{D,i}$。至此，我们保留二阶项的理由便很清楚了：它们是与模型规模相关的最低阶项。继续展开 $\ln$ 函数，我们得到

$$
L = (n - 1)e^{-\|W_i\|_2} + \frac{\epsilon_{D,i} e^{-\|W_i\|_2}}{\|W_i\|_2} + \frac{1}{2} \sum_{j \neq i} \left( \frac{W_i \cdot W_j}{\|W_i\|_2} \right)^2 e^{-\|W_i\|_2}. \tag{12}
$$

The part related to the model size is mainly

其中与模型规模相关的部分主要为

$$
L_m = \frac{1}{2} \sum_{j \neq i} \left( \frac{W_i \cdot W_j}{\|W_i\|_2} \right)^2 e^{-\|W_i\|_2}. \tag{13}
$$

In this construction, one can see that once $\|W_i\|_2$ is sufficiently large, the loss can be arbitrarily low, which does not happen in reality. The reason is still related to the intrinsic uncertainty in language data. If one sentence can have different continuations, we need in the hidden space, a region that can lead to large probabilities over different tokens. However, when the norm is too large, one will find that the hidden space is sharply separated — each hidden state yields high probability only on one token. We then expect the norm $\|W_i\|_2$ to be as large as possible such that $n e^{-\|W_i\|_2}$ is small while $\|W_i\|_2$ is upper bounded by intrinsic data uncertainty. Therefore, $\|W_i\|_2$ should not depend on model size much (verified in Appendix D.7). The loss related to model size $L_m$ then scales as $1/m$ since the cosine similarity scales as $\sqrt{1/m}$ and $L_m$ is related to the squared cosine similarity in the lowest order approximation.

在这一构造中可以看到，只要 $\|W_i\|_2$ 足够大，损失就可以任意小，但这在现实中并不会发生。其原因仍然与语言数据固有的内在不确定性有关。如果一个句子可以有不同的续写，我们在隐藏空间中就需要存在某个区域，能够同时赋予多个不同 token 较大的概率。然而，当范数过大时，隐藏空间会被尖锐地划分——每个隐藏状态只会在单一 token 上输出高概率。因此，我们预期范数 $\|W_i\|_2$ 会尽可能大，以使 $n e^{-\|W_i\|_2}$ 保持很小，同时 $\|W_i\|_2$ 又受限于数据内在不确定性所施加的上界。由此可见，$\|W_i\|_2$ 不应强烈依赖于模型规模（这在附录 D.7 中得到了验证）。既然余弦相似度按 $\sqrt{1/m}$ 缩放，且与模型规模相关的损失 $L_m$ 在最低阶近似下与余弦相似度的平方有关，那么 $L_m$ 便按 $1/m$ 缩放。

### Appendix B: Toy Model Training ｜ 附录 B：玩具模型训练

In this Appendix, we explain how we trained the toy models and obtained raw data. There are two classes of toy models trained. The first one is a large toy model with data dimension $n = 10240$, which is reported in Figure 1 and Figure 9 to show scaling behavior across around two orders of magnitude. The other toy model class is small toy models fixing $n = 1000$, such that we can scan more hyperparameters. Figures 3, 4, 5, 14, and 9 use small toy models.

在本附录中，我们说明如何训练玩具模型并获取原始数据。我们共训练了两类玩具模型。第一类是数据维度为 $n = 10240$ 的大型玩具模型，见于图 1 和图 9，用于展示跨越约两个数量级的缩放行为。另一类是将数据维度固定为 $n = 1000$ 的小型玩具模型，以便扫描更多超参数组合。图 3、4、5、14 和图 9 使用了小型玩具模型。

#### B.1 Large toy models ｜ B.1 大型玩具模型

We implemented a neural network experiment to study the scaling of feature representation and recovery. The toy model is defined as a two-layer neural network with ReLU activation (see Figure 2).

我们实现了一项神经网络实验，以研究特征表征与恢复的缩放规律。该玩具模型定义为一个带有 ReLU 激活函数的两层神经网络（见图 2）。

The hyperparameters are give as follows.

- Data dimension $n$: $10240$
- Model dimension $m$: Varied exponentially from $2^3$ to $2^{10}$
- Batch size: $2048$ (tested up to $8192$, which does not affect final loss)
- Total training steps: $20000$ (tested up to $80000$, which does not affect final loss)
- Learning rate: Initially set to $0.02$, scaled according to hidden dimension
- Weight decay: $-1.0$ for strong superposition, and $0.1$ for weak superposition
- Device: Training performed using one V100 GPU, with floating-point precision (FP32)
具体超参数设置如下：

- 数据维度 $n$：$10240$
- 模型维度 $m$：从 $2^3$ 到 $2^{10}$ 按指数变化
- 批大小（Batch size）：$2048$（已测试至 $8192$，不影响最终损失）
- 总训练步数：$20000$（已测试至 $80000$，不影响最终损失）
- 学习率：初始设为 $0.02$，并根据隐藏维度进行缩放
- 权重衰减：强叠加设为 $-1.0$，弱叠加设为 $0.1$
- 硬件设备：使用单张 V100 GPU 进行训练，采用单精度浮点（FP32）
Data points $x$ were synthetically generated at each training step according to Equation (1) to simulate feature occurrence frequencies. We considered three distributions with activation density $E = 1$:

- Exponential: $p_i \propto e^{-i/400}$
- Power-law: $p_i \propto i^{-1.2}$
- Linear: $p_i \propto n - i$
在每个训练步中，数据点 $x$ 均依据式 (1) 合成生成，以模拟特征出现频率。我们考虑了激活密度 $E = 1$ 下的三种分布：

- 指数分布：$p_i \propto e^{-i/400}$
- 幂律分布：$p_i \propto i^{-1.2}$
- 线性分布：$p_i \propto n - i$
We employed the AdamW optimizer with distinct learning rates and weight decay settings for the weight matrix $W$ and bias vector $b$. Specifically, for weight matrix $W$, learning rate was scaled as $\operatorname{lr} \times (8/m)^{0.25}$ with specified weight decay. And for bias vector $b$, a learning rate of $2.0/m$ was used with no weight decay. A cosine decay learning rate schedule with a warm-up phase (5% of total steps) was implemented. At each training step, input data batches were dynamically generated based on the selected probability distribution. The final test loss is calculated across newly sampled data with a size being 100 times the batch size.

我们采用 AdamW 优化器，并为权重矩阵 $W$ 和偏置向量 $b$ 分别设置不同的学习率与权重衰减。具体而言，权重矩阵 $W$ 的学习率按 $\operatorname{lr} \times (8/m)^{0.25}$ 缩放，并施加指定的权重衰减；偏置向量 $b$ 的学习率设为 $2.0/m$，且不施加权重衰减。学习率调度采用带有预热阶段（占总步数的 5%）的余弦衰减策略。在每个训练步中，输入数据批次均根据所选概率分布动态生成。最终测试损失在规模为批大小 100 倍的新采样数据上计算得到。

The model and optimizer were compiled and executed on a CUDA-enabled GPU for efficient training. After training, weight matrices $W$ and training losses were stored and analyzed.

模型与优化器在支持 CUDA 的 GPU 上编译并执行，以实现高效训练。训练完成后，对权重矩阵 $W$ 与训练损失进行了存储和分析。

Final outputs, including weight matrices and training loss histories, were saved in PyTorch format for subsequent analysis and visualization.

包括权重矩阵和训练损失历史在内的最终输出均以 PyTorch 格式保存，供后续分析与可视化使用。

This setup provided a structured exploration of feature representation scaling under varying dimensions and distributions, crucial for understanding superposition and scaling laws in neural networks.

这一实验设置为研究不同维度与分布下的特征表征缩放提供了结构化的探索框架，对于理解神经网络中的表征叠加与缩放定律至关重要。

The code can be found in `exp-17.py`.

相关代码见 `exp-17.py`。

#### B.2 Small toy models ｜ B.2 小型玩具模型

We conducted numerical simulations using a neural network model designed for feature recovery. The objective was to analyze the model’s behavior across various conditions involving feature frequency skewness (controlled by data exponent $\alpha$), model dimensions, and weight decay parameters.

我们使用专为特征恢复设计的神经网络模型开展了数值模拟，旨在分析模型在多种条件下的行为，涉及特征频率偏度（由数据指数 $\alpha$ 控制）、模型维度以及权重衰减参数。

In the small toy models reported in Figures 3, 4, 5, 14, and 9, we set the hyperparameters as

- Feature dimension $n$: Fixed at $1000$.
- Hidden dimension $m$: Varied logarithmically between $10$ and $100$, across $6$ distinct sizes, i.e., $m = 10, 15, 25, 39, 63, 100$.
- Batch size: $2048$.
- Training steps: $20000$ steps for each condition.
- Learning rate: Initialized at $1 \times 10^{-2}$, dynamically adjusted using cosine decay scheduling with a warm-up phase of $2000$ steps.
- Weight decay: Explored systematically from $-1.0$ to $1.0$, in increments of $0.22$ approximately ($10$ discrete values).
- Data exponent $\alpha$: Ranged linearly from $0$ to $2$, with $17$ discrete steps.
在图 3、4、5、14 和图 9 所报告的小型玩具模型中，超参数设置如下：

- 特征维度 $n$：固定为 $1000$。
- 隐藏维度 $m$：在 $10$ 与 $100$ 之间按对数间隔取 $6$ 个不同尺寸，即 $m = 10, 15, 25, 39, 63, 100$。
- 批大小：$2048$。
- 训练步数：每种实验条件下均为 $20000$ 步。
- 学习率：初始设为 $1 \times 10^{-2}$，采用带 $2000$ 步预热阶段的余弦衰减调度动态调整。
- 权重衰减：从 $-1.0$ 到 $1.0$ 系统扫描，步长约为 $0.22$（共 $10$ 个离散取值）。
- 数据指数 $\alpha$：从 $0$ 到 $2$ 线性取值，共 $17$ 个离散步长。
In Figure 14, we fix data exponent $\alpha = 1$ while scan $9$ activation densities linearly from $1$ to the maximal value $\sum_{i=1}^{n} 1/i$. All other settings are the same.

在图 14 中，我们固定数据指数 $\alpha = 1$，同时将激活密度从 $1$ 到最大值 $\sum_{i=1}^{n} 1/i$ 线性扫描 $9$ 个取值。其余所有设置保持不变。

Synthetic data was generated for each batch based on a power-law probability distribution, defined as:

每个批次的合成数据均基于如下定义的幂律概率分布生成：

$$
p_i \propto \frac{1}{i^\alpha} \quad \text{where} \quad i \in \{1, 2, \dots, n\}
$$

with the condition $\sum_i p_i = E$. Each element of the batch data $x$ was randomly activated based on this probability, then scaled by a uniform random value between $0$ and $2$.

并满足归一化条件 $\sum_i p_i = E$。批次数据 $x$ 的每个元素按该概率随机激活，随后乘以一个在 $0$ 到 $2$ 之间均匀分布的随机值进行缩放。

At each training step, input batches were regenerated, and the learning rate was updated following the cosine decay schedule described above.

在每个训练步中，输入批次均重新生成，并按上述余弦衰减调度更新学习率。

The training performance was evaluated using Mean Squared Error (MSE) loss computed between the network output and input batch data at every step. Final weights were saved for further analysis. The final test loss is calculated across newly sampled data with a size being 100 times the batch size.

训练性能通过每一步计算网络输出与输入批次数据之间的均方误差（MSE）损失来评估。最终权重被保存以供进一步分析。最终测试损失在规模为批大小 100 倍的新采样数据上计算得到。

The simulations were performed in parallel using 96 CPU cores, where each core executed one distinct parameter combination defined by the weight decay and data exponent values. Or, in Figure 14, the parameter combination is defined by weight decay and activation density values.

数值模拟使用 96 个 CPU 核心并行执行，每个核心运行一组由权重衰减与数据指数确定的独立参数组合；在图 14 中，参数组合则由权重衰减与激活密度确定。

Loss histories and trained weight matrices were saved separately for post-experiment analysis. Files were systematically indexed to indicate the corresponding experimental parameters. This detailed setup facilitated a comprehensive investigation of model behavior under diverse training and data distribution conditions.

损失历史记录与训练后的权重矩阵分别保存，用于实验后分析。所有文件均按对应的实验参数进行了系统编号。这一详尽设置有助于全面考察模型在不同训练与数据分布条件下的行为表现。

The code can be found in `exp-10.py`, `exp-10-3.py`, and `exp-15.py`.

相关代码见 `exp-10.py`、`exp-10-3.py` 和 `exp-15.py`。

### Appendix C: LLM Evaluation ｜ 附录 C：大语言模型评估

#### C.1 Overlap analysis ｜ C.1 重叠度分析

We analyzed the row overlaps of the language model head weight matrices among various large language models (LLMs) to investigate the geometric properties of their hidden spaces.

我们分析了多个大语言模型（LLM）语言模型头（language model head）权重矩阵的行向量重叠度，以探究其隐藏空间的几何性质。

We selected models from the following families, varying widely in parameter count:

- OPT (from OPT-125m to OPT-66b)
- Qwen2.5 (from 0.5B to 72B)
- GPT-2 (GPT2, GPT2-Medium, GPT2-Large, GPT2-XL)
- Pythia (from 70m to 12B)
我们从以下参数规模跨度广泛的模型家族中选取了待测模型：

- OPT（从 OPT-125m 到 OPT-66b）
- Qwen2.5（从 0.5B 到 72B）
- GPT-2（GPT2、GPT2-Medium、GPT2-Large、GPT2-XL）
- Pythia（从 70m 到 12B）
Weights were downloaded directly from Hugging Face model repositories. For each model, the weight matrix or language modeling head was normalized by its row norms:

所有模型权重均直接从 Hugging Face 模型仓库下载。对每个模型，我们按行范数对其权重矩阵或语言模型头进行归一化处理：

$$
W_i \leftarrow \frac{W_i}{\|W_i\|_2 + \epsilon}, \quad \epsilon = 10^{-9},
$$

where $\epsilon$ is for numerical stability.

其中 $\epsilon$ 用于保证数值稳定性。

We computed the pairwise absolute cosine overlaps between all normalized vectors using batch-wise computations for efficiency. The overlap between embedding vectors $W_i$ and $W_j$ is given by:

为提高效率，我们采用分批计算的方式求解所有归一化向量两两之间的绝对余弦重叠度。嵌入向量 $W_i$ 与 $W_j$ 之间的重叠度定义为：

$$
\operatorname{overlap}(W_i, W_j) = \left| \frac{W_i \cdot W_j}{\|W_i\|_2 \|W_j\|_2} \right|.
$$

To handle large embedding matrices efficiently, overlaps were computed in batches (size of 8192 vectors).

为高效处理大规模嵌入矩阵，重叠度以批处理方式计算（每批大小为 8192 个向量）。

We calculated two key statistics for the overlaps within each model:

- Mean Overlap: The average of absolute overlaps for all unique vector pairs:
针对每个模型内部的重叠度，我们计算了两个关键统计量：

- 平均重叠度（Mean Overlap）：所有不重复向量对的绝对重叠度均值：
$$
\operatorname{mean\_overlap} = \frac{\sum_{i<j} \operatorname{overlap}(W_i, W_j)}{n(n-1)/2}
$$

- Overlap Variance: Calculated as:
- 重叠度方差（Overlap Variance）：计算公式为：
$$
\operatorname{variance\_overlap} = \frac{\sum_{i<j} (\operatorname{overlap}(W_i, W_j) - \operatorname{mean\_overlap})^2}{n(n-1)/2}
$$

From these values, we can calculate mean square overlaps as $\operatorname{mean\_overlap}^2 + \operatorname{variance\_overlap}$.

由上述两个统计量，即可计算均方重叠度为 $\operatorname{mean\_overlap}^2 + \operatorname{variance\_overlap}$。

The calculations were accelerated using GPU resources (CUDA-enabled) to efficiently handle computations involving extremely large matrices.

上述计算依托支持 CUDA 的 GPU 资源进行加速，以高效处理涉及超大规模矩阵的运算。

Results including mean overlaps, variances, and matrix dimensions were recorded for comparative analysis across model sizes and architectures.

包括平均重叠度、方差以及矩阵维度在内的结果均被记录，用于跨模型规模和架构的对比分析。

The code is in `overlap-0.py`.

相关代码见 `overlap-0.py`。

#### C.2 Evaluation loss ｜ C.2 评估损失

This experiment aims to evaluate multiple large language models (LLMs) efficiently using model parallelism and dataset streaming techniques. The models were assessed on standard text datasets to measure their predictive performance systematically.

本实验旨在利用模型并行与数据集流式加载技术高效评估多个大语言模型（LLM）。我们在标准文本数据集上对这些模型进行了测评，以系统衡量其预测性能。

Models were selected from Hugging Face and evaluated using a model-parallel setup:

- OPT series
- Qwen2.5 series
- GPT-2 series
- Pythia series
待测模型均选自 Hugging Face，并在模型并行配置下进行评估：

- OPT 系列
- Qwen2.5 系列
- GPT-2 系列
- Pythia 系列
We used the following publicly available datasets for evaluation:

- Wikitext-103: Standard English language modeling dataset.
- Pile-10k: A subset of The Pile, designed for diverse textual data.
- C4: Colossal Clean Crawled Corpus, containing large-scale web text.
- BookCorpus: Large-scale collection of books used for unsupervised learning.
我们使用了以下公开数据集进行评估：

- Wikitext-103：标准英文语言建模数据集。
- Pile-10k：The Pile 的子集，涵盖多样化文本数据。
- C4：Colossal Clean Crawled Corpus，包含大规模网页文本。
- BookCorpus：用于无监督学习的大规模图书语料库。
Datasets were streamed directly, efficiently sampling 10000 text segments with a maximum sequence length of 2048 tokens ($\sim 2 \times 10^7$ tokens).

数据集采用直接流式读取方式，高效采样 10000 个文本片段，最大序列长度为 2048 个 token（总计约 $2 \times 10^7$ 个 token）。

Texts from datasets were tokenized using the respective model-specific tokenizers. Tokenization involved truncation and manual padding to uniform batch lengths. Specifically, padding tokens were assigned an ID of 0, and label padding utilized a special token (-100) to ensure they did not contribute to loss computations.

数据集中的文本均使用各模型对应的专用分词器（tokenizer）进行分词。分词过程包括截断以及手动填充至统一的批次长度。具体而言，填充 token 的 ID 设为 0，标签填充则使用特殊值 (-100)，以确保其不参与损失计算。

Each model was loaded using Hugging Face’s `AutoModelForCausalLM` with model parallelism enabled, allowing the evaluation of large models that exceed single-GPU memory limits. Evaluations were conducted in batches, employing a `DataLoader` with a custom collate function for optimized memory use.

每个模型均通过 Hugging Face 的 `AutoModelForCausalLM` 加载并启用模型并行，从而能够评估超出单张 GPU 显存上限的大型模型。评估以批处理方式执行，并使用带有自定义整理函数（collate function）的 `DataLoader` 以优化显存占用。

The model’s predictive performance was assessed by computing loss values internally shifted by the Hugging Face library, suitable for causal language modeling.

模型的预测性能通过 Hugging Face 库内部自动移位计算的损失值来衡量，适用于因果语言建模（causal language modeling）任务。

Model parallelism was implemented to efficiently distribute computations across multiple GPUs, leveraging CUDA-enabled hardware.

借助支持 CUDA 的硬件，我们通过模型并行将计算高效分布到多张 GPU 上执行。

For each model and each dataset, we run one evaluation and save the evaluation losses.

对每个模型与每个数据集组合，我们均运行一次评估并保存评估损失。

Random seeds and deterministic sampling ensured reproducible dataset selections, though explicit seed settings were noted as commented options within the implementation.

随机种子与确定性采样保证了数据集选取的可复现性，但在实现代码中显式的随机种子设置以注释选项的形式加以保留。

Evaluation results, including loss metrics and potentially intermediate model states, were systematically stored for detailed post-analysis.

包括损失指标及潜在的中间模型状态在内的评估结果均被系统化存储，以供详尽的后续分析。

The code is in `cali-1.py`.

相关代码见 `cali-1.py`。

#### C.3 Token frequency ｜ C.3 Token 频率

The purpose of this analysis is to compare token frequencies generated by different tokenizers across several widely-used textual datasets. Understanding these frequencies helps in assessing the representational capacity and efficiency of tokenizers used by various large language models.

本分析旨在比较不同分词器在若干常用文本数据集上所产生的 token 频率分布。理解这些频率分布有助于评估各类大语言模型所用分词器的表征能力与效率。

We considered the same four datasets mentioned for LLM evaluation. And we use four different tokenizers from the four model classes we evaluated.

我们采用了与前述大语言模型评估相同的四个数据集，并使用来自所评估的四个模型家族的四种不同分词器。

Each tokenizer processed textual data from the specified datasets, streaming data directly to efficiently handle large-scale inputs. A target of 1,000,000 tokens per tokenizer-dataset pair was set to ensure sufficient statistical representativeness.

每个分词器对指定数据集中的文本数据进行处理，通过直接流式读取高效应对大规模输入。我们为每个“分词器-数据集”组合设定了 1,000,000 个 token 的目标统计量，以确保充分的统计代表性。

For each dataset-tokenizer combination:

1. Text samples were streamed directly from the datasets.
2. Text was tokenized without adding special tokens (e.g., EOS).
3. Token frequencies were counted and accumulated until the target token count (1 million tokens) was reached.
4. Token frequencies were saved as JSON files for subsequent detailed analyses.
针对每个“数据集-分词器”组合，具体流程如下：

1. 直接从数据集中流式读取文本样本。
2. 对文本进行分词，且不添加特殊 token（例如 EOS）。
3. 统计并累计各 token 的出现频次，直至达到目标 token 总数（100 万个 token）。
4. 将 token 频率结果保存为 JSON 文件，供后续详细分析使用。
Token frequency data was systematically stored for each tokenizer and dataset combination, enabling comparative analyses of token distributions. The data files provide foundational insights into tokenizer efficiency and coverage across diverse textual domains.

每个“分词器-数据集”组合的 token 频率数据均被系统化存储，便于对不同 token 分布开展对比分析。这些数据文件为理解分词器在多样化文本领域中的效率与覆盖度提供了基础性洞见。

The code is in `token-freq-0.py`.

相关代码见 `token-freq-0.py`。

**Figure 7:** Row norm distributions for large toy models. There are 6 rows of panels. Rows 1 and 2 correspond to the power-law feature frequency. Rows 3 and 4 correspond to the exponential feature frequency. Rows 5 and 6 correspond to the exponential feature frequency. In the two rows that correspond to the same feature frequency, the upper row is at strong superposition and the lower one is at weak superposition. The 8 columns from left to right correspond to different model dimensions $m$ from small to large.

**图 7：** 大型玩具模型的行范数分布。图中共有 6 行子图：第 1、2 行对应幂律特征频率；第 3、4 行对应指数特征频率；第 5、6 行对应指数特征频率（译注：原文此处第 3、4 行与第 5、6 行均写作 exponential，结合附录 B.1 应有一组对应线性特征频率）。在对应同一种特征频率的两行中，上一行处于强叠加状态，下一行处于弱叠加状态。从左到右的 8 列对应由小到大的不同模型维度 $m$。

### Appendix D: Figure Details and Supplementary Results ｜ 附录 D：图表细节与补充结果

Here, we show how to process the raw data obtained from toy models or LLMs to generate results seen in the main text. Some supplementary analysis is also conducted to support the main text arguments.

此处，我们说明如何处理从玩具模型或大语言模型中获取的原始数据，以生成正文中展示的各项结果，同时还开展了一些补充分析以支撑正文的论点。

#### D.1 Figure 1 ｜ D.1 图 1

The toy models reported in Figure 1 are large toy models with data dimension $n = 10240$ explained in Appendix B.1. After obtaining the final losses, we directly plot them with respect to the model dimension $m$. Error bars are calculated as the standard deviation of losses over 100 batches. The error bars are smaller than the dots (Figure 1, b and d).

图 1 中报告的玩具模型是附录 B.1 中介绍的数据维度为 $n = 10240$ 的大型玩具模型。在获得最终损失后，我们直接将其绘制为模型维度 $m$ 的函数。误差棒以 100 个批次（batch）上损失的标准差计算。这些误差棒小于数据点的尺寸（图 1b 和图 1d）。

When we are fitting the loss in log-log as a line, we choose the linear part to fit. If the loss versus model dimension curve is obviously not a line, we fit the whole curve as a line and output the $R^2$ value as a measure of how non-linear it is. Specifically, we fit the last five points for the power-law decay feature case in the weak superposition regime (yellow data in Figure 1b). Other cases in the weak superposition regime are fitted to a line with all data. In the strong superposition regime, when feature frequency decreases as a power law or as a linear function, we fit the data as a line starting from the third point (yellow and green in Figure 1d). And for exponential decay feature frequencies, we fit all the data with a line. In the strong superposition regime, the measure model exponent $\alpha_m$ are close to 1: $1.01 \pm 0.05$ (exponential decay), $1.0 \pm 0.1$ (power-law decay), and $0.89 \pm 0.05$ (linear decay).

当我们在双对数坐标中将损失拟合为直线时，我们选择其中的线性部分进行拟合。如果损失随模型维度变化的曲线明显不是直线，则将整条曲线拟合为直线，并输出 $R^2$ 值来衡量其非线性程度。具体而言，对于弱叠加区域中的幂律衰减特征情形（图 1b 中的黄色数据），我们拟合最后五个数据点；弱叠加区域中的其他情形则使用全部数据进行直线拟合。在强叠加区域中，当特征频率按幂律或线性函数递减时，我们从第三个数据点开始进行直线拟合（图 1d 中的黄色与绿色数据）；而对于指数衰减的特征频率，我们使用全部数据进行直线拟合。在强叠加区域中，测得的模型指数 $\alpha_m$ 均接近 1：$1.01 \pm 0.05$（指数衰减）、$1.0 \pm 0.1$（幂律衰减）以及 $0.89 \pm 0.05$（线性衰减）。

The LLM data are copied from Figure 6b, with slope $-0.91 \pm 0.04$ being close to 1 as well. We will explain details about Figure 6 later.

大语言模型（LLM）的数据引自图 6b，其斜率为 $-0.91 \pm 0.04$，同样接近 1。我们将在下文详细说明图 6 的细节。

**Figure 8:** Large toy models agree with theoretical expectations. We use blue, yellow, and green for exponential, power-law, and linear feature frequencies, respectively. Dots correspond to the weak superposition regime, and squares to the strong superposition regime. (a) The fraction of represented features is 1 for strong superposition, and is close to $m/n$ (black dashed line). (b) The expected number of activated but unlearned features well describes the loss at weak superposition. The dashed line is where the actual loss is the same as the predicted one. (c) In the strong superposition regime, the number of strongly represented features is much larger than $m$ but bounded by some value around $m^2/2$. The slowly growing dashed line is $m/n$, and the fast growing dashed line is $\min\{1, m^2/2n\}$. (d) The mean squared overlap of strongly represented features is close to $\kappa^2$, which is close to $1/m$, given that the number of strongly represented features is much larger than $m$.

**图 8：** 大型玩具模型的结果与理论预期相符。我们分别用蓝色、黄色和绿色表示指数、幂律和线性特征频率分布；圆点对应弱叠加区域，方块对应强叠加区域。(a) 在强叠加下，被表征特征比例为 1，而在弱叠加下接近 $m/n$（黑色虚线）。(b) 被激活但未被学习的特征数量的期望值能够很好地描述弱叠加下的损失；虚线表示实际损失等于预测损失。(c) 在强叠加区域中，强表征特征的数量远大于 $m$，但受限于 $m^2/2$ 附近的某个上界；缓慢增长的虚线为 $m/n$，快速增长的虚线为 $\min\{1, m^2/2n\}$。(d) 强表征特征的均方重叠度接近 $\kappa^2$；鉴于强表征特征的数量远大于 $m$，该值接近 $1/m$。

We also output the weight matrix $W$ for these large toy models (Figure 7). They follow the same pattern that in the weak superposition regime, row norms are bimodal and are either close to 0 or 1, making 0.5 a good separation point for measuring how many features are represented. And in the strong superposition regime, the row norms are distributed near 1, and 1 is a good separation point for the two peaks, i.e., the peak greater than 1 refers to strongly represented features which are more important, and the peak smaller than 1 corresponds to the weakly represented.

我们还输出了这些大型玩具模型的权重矩阵 $W$（图 7）。它们遵循相同的规律：在弱叠加区域中，行范数呈双峰分布，要么接近 0，要么接近 1，因此 0.5 是衡量有多少特征被表征的良好分界点。而在强叠加区域中，行范数分布在 1 附近，且 1 是两个峰之间的良好分界点，即大于 1 的峰对应更重要的强表征特征，小于 1 的峰对应弱表征特征。

We can analyze the large toy model in the same way as what has been done in Figure 4 and 5. The fraction of represented features $\phi_{1/2}$ is calculated, which is 1 in the strong superposition regime, while it is close to $m/n$ in the weak superposition regime (Figure 8a).

我们可以采用与图 4 和图 5 相同的方法对大型玩具模型进行分析。计算得到的被表征特征比例 $\phi_{1/2}$ 在强叠加区域中为 1，而在弱叠加区域中接近 $m/n$（图 8a）。

With the measured $\phi_{1/2}$, we can estimate the loss due to unlearned features, $\langle v^2 \rangle \sum_{i=\phi_{1/2}n}^{n} p_i$. This theoretical value agrees well with the actual loss in the weak superposition regime (Figure 8b).

利用测得的 $\phi_{1/2}$，我们可以估计由未学习特征引起的损失 $\langle v^2 \rangle \sum_{i=\phi_{1/2}n}^{n} p_i$。这一理论值在弱叠加区域中与实际损失高度吻合（图 8b）。

In the strong superposition regime, the fraction of strongly represented features is calculated, agreeing with the expectation that the number of strongly represented features is much larger than $m$ but bounded by some value around $m^2/2$ (Figure 8c).

在强叠加区域中，计算得到的强表征特征比例与理论预期一致，即强表征特征的数量远大于 $m$，但受限于 $m^2/2$ 附近的某个上界（图 8c）。

At the end, we see that the mean square overlap of the strongly represented is close to the characterized value $\kappa^2$ (Figure 8d), which scales as $1/m$ since the number of the strongly represented is much larger than $m$.

最后，我们看到强表征特征的均方重叠度接近特征值 $\kappa^2$（图 8d）；由于强表征特征的数量远大于 $m$，该值按 $1/m$ 标度衰减。

**Figure 9:** Rich scaling phenomena arise when we change the degree of superposition and data structures. (a) In the same experiments ($n = 10240$) in Figure 1, where $p_i \propto \exp(-i/400)$ (blue), $p_i \propto 1/i^{1.2}$ (yellow), and $p_i \propto n - i$ (green), we use $\gamma = -1$ to reach strong superposition and $\gamma = 0.1$ for weak superposition. R-squared value of the fitting is used to measure how likely the fitted part is a power law (Figure 10). R-squared values closer to 1 mean that the data are more similar to a power law. We found that at strong superposition, power laws are robust across different underlying feature distributions. Yet, at weak superposition, only power-law feature frequencies can lead to power-law losses. (b) When changing superposition by weight decay and varying feature frequency decay by $\alpha$ given $p_i \propto 1/i^\alpha$, we found roughly three distinct behaviors. For (b), $n = 1000$ and $m = 10, 15, 25, 39, 63, 100$.

**图 9：** 当我们改变叠加程度与数据结构时，会涌现出丰富的标度现象。(a) 在与图 1 相同的实验（$n = 10240$）中，特征频率分别为 $p_i \propto \exp(-i/400)$（蓝色）、$p_i \propto 1/i^{1.2}$（黄色）和 $p_i \propto n - i$（绿色），我们使用 $\gamma = -1$ 以达到强叠加，并使用 $\gamma = 0.1$ 以达到弱叠加。拟合的决定系数 $R^2$ 用于衡量被拟合部分服从幂律的程度（图 10）。$R^2$ 值越接近 1，表明数据越接近幂律。我们发现，在强叠加下，幂律在不同的底层特征分布之间都具有稳健性；而在弱叠加下，只有幂律型特征频率才能导致幂律型损失。(b) 当通过权重衰减改变叠加程度，并在 $p_i \propto 1/i^\alpha$ 的设定下通过 $\alpha$ 改变特征频率衰减速度时，我们大致发现了三种不同的行为模式。在 (b) 中，$n = 1000$，$m = 10, 15, 25, 39, 63, 100$。

**Figure 10:** R squared values for fitting loss as a power law with model dimension. Data are from the small toy models with data dimension $n = 1000$.

**图 10：** 将损失拟合为模型维度的幂律函数时得到的决定系数 $R^2$。数据来自数据维度为 $n = 1000$ 的小型玩具模型。

In Figure 1, we set weight decay $\gamma = -1$ to have strong superposition and $\gamma = 0.1$ to have weak superposition. We compute $R$ squared values from linear fits in log-log plots to quantify scaling behavior, assessing how closely the loss follows a power law to model dimension. We can see that at strong superposition, the losses are close to power laws, regardless of the underlying feature frequencies, yet the loss is a power law at weak superposition if the feature frequency $p_i$ is a power law with rank $i$ (Figure 9a). For a systematic scan, we next set $p_i \propto 1/i^\alpha$ and can vary the data exponent $\alpha$ to change how fast $p_i$ decays consistently. Assuming a power-law form for the final test loss, $L \propto 1/m^{\alpha_m}$, we extract the model exponent $\alpha_m$ from the empirical fit. We fit the loss with a power law in all cases. The fitted $\alpha_m$ reveals how fast losses decay, even in the regime where the loss should not be a power law. Roughly, three distinct patterns emerge: (1) under weak superposition (positive $\gamma$, yellow box in Figure 9b), $\alpha_m$ is small, indicating slow loss decay; (2) under strong superposition and a wide range of small data exponents (red box), $\alpha_m$ remains robustly near 1; (3) for strong superposition with large data exponents (blue box), $\alpha_m$ increases with $\alpha$. By interpreting these three patterns, we aim to understand when loss follows a power law with model dimension, and what determines the exponent when it does.

在图 1 中，我们设定权重衰减 $\gamma = -1$ 以获得强叠加，$\gamma = 0.1$ 以获得弱叠加。我们通过在双对数坐标图中进行线性拟合来计算决定系数 $R^2$，从而量化标度行为，评估损失随模型维度变化的曲线与幂律的接近程度。可以看出，在强叠加下，无论底层特征频率分布如何，损失均接近幂律；而在弱叠加下，只有当特征频率 $p_i$ 随秩 $i$ 呈幂律分布时，损失才呈幂律（图 9a）。为了进行系统扫描，我们接下来令 $p_i \propto 1/i^\alpha$，并通过调节数据指数 $\alpha$ 来连续改变 $p_i$ 的衰减速度。假设最终测试损失具有幂律形式 $L \propto 1/m^{\alpha_m}$，我们通过经验拟合提取模型指数 $\alpha_m$。我们对所有情形的损失均进行幂律拟合。即使在理论上损失不应服从幂律的区域，拟合得到的 $\alpha_m$ 也能反映损失衰减的快慢。总体而言，呈现出三种明显不同的模式：（1）在弱叠加下（正 $\gamma$，图 9b 中的黄色方框），$\alpha_m$ 较小，表明损失衰减缓慢；（2）在强叠加及较宽范围的小数据指数下（红色方框），$\alpha_m$ 稳健地保持在 1 附近；（3）在强叠加且数据指数较大时（蓝色方框），$\alpha_m$ 随 $\alpha$ 的增大而增大。通过解释这三种模式，我们旨在理解损失何时随模型维度服从幂律，以及在服从幂律时是什么决定了标度指数。

Figure 9a reports the $R^2$ values from the fitting, where the raw data comes from training large toy models (Appendix B.1). When we are fitting the loss in log-log as a line, we choose the linear part to fit. If the loss versus model dimension curve is obviously not a line, we fit the whole curve as a line and output the $R^2$ value as a measure of how non-linear it is. Specifically, we fit the last five points for the power-law decay feature case in the weak superposition regime (yellow data in Figure 1b). Other cases in the weak superposition regime are fitted to a line with all data. In the strong superposition regime, when feature frequency decreases as a power law or as a linear function, we fit the data as a line starting from the third point (yellow and green in Figure 1d).

图 9a 报告了拟合得到的 $R^2$ 值，其原始数据来源于大型玩具模型的训练结果（附录 B.1）。在双对数坐标中将损失拟合为直线时，我们选择线性区间进行拟合；如果损失随模型维度变化的曲线明显不是直线，则将整条曲线拟合为直线，并输出 $R^2$ 值作为其非线性程度的度量。具体来说，对于弱叠加区域中的幂律衰减特征情形（图 1b 中的黄色数据），我们拟合最后五个点；弱叠加区域中的其他情形则使用全部数据进行直线拟合。在强叠加区域中，当特征频率呈幂律或线性递减时，我们从第三个数据点开始拟合直线（图 1d 中的黄色和绿色数据）。

And from the raw data of small toy models (Appendix B.2), we can fit the model exponent $\alpha_m$ directly and plot it as a function of $\gamma$ and $\alpha$ as in Figure 9b.

此外，利用小型玩具模型的原始数据（附录 B.2），我们可以直接拟合出模型指数 $\alpha_m$，并将其绘制为 $\gamma$ 和 $\alpha$ 的函数，如图 9b 所示。

The fitting in Figure 9b does not care whether the loss versus model dimension curve is a power law or not. We provide the $R$ squared values for the fitting here (Figure 10). The closer $R$ squared values are to 1, the better the data can be thought to be a power law (a line in log-log plot). In the strong superposition regime, the $R$ squared values suggest the data are close to be power-law. While in the weak superposition regime, data may not be power-law, especially when $\gamma$ is too large. When $\alpha$ is smaller than 1, it is not a power law in theory. The $R$ squared values are not too small since the loss decay is very slow, and a line in log-log plot is still a good approximation. When $\alpha > 1$ and $\gamma \approx 1$, the number of represented features can be smaller than $m$ or even non-increasing. Too large weight decay still makes the configuration of the representation be in no superposition. However, it destroys some feature representations that can exist, making the configuration far from the ideal case where $m$ features are represented. So, we may not see power laws when weight decay is too strong.

图 9b 中的拟合并不区分损失随模型维度变化的曲线是否真正服从幂律。我们在此提供了相应拟合的决定系数 $R^2$（图 10）。$R^2$ 值越接近 1，越可以将数据视为服从幂律（即双对数坐标图中的直线）。在强叠加区域中，$R^2$ 值表明数据接近幂律；而在弱叠加区域中，数据可能并不服从幂律，尤其是当 $\gamma$ 过大时。当 $\alpha$ 小于 1 时，理论上并非幂律，但由于损失衰减非常缓慢，双对数坐标中的直线仍是一个不错的近似，因此 $R^2$ 值并不算太小。当 $\alpha > 1$ 且 $\gamma \approx 1$ 时，被表征的特征数量可能小于 $m$，甚至不再随 $m$ 增长。过大的权重衰减虽然仍会使表征构型处于无叠加状态，但它会破坏一些本可以存在的特征表征，使构型远离恰好表征 $m$ 个特征的理想情形。因此，当权重衰减过强时，我们可能无法观察到幂律。

#### D.2 Figure 2 ｜ D.2 图 2

Figure 2 introduced the toy model and the concept of superposition without real data. The $W$ matrix we used to show superposition in Figure 2c is obtained by optimizing the square of off-diagonal terms of the normalized $W$, i.e., each row is normalized to have norm 1 first.

图 2 在未使用真实数据的情况下介绍了玩具模型和叠加的概念。我们在图 2c 中用于展示叠加的 $W$ 矩阵，是通过优化归一化后矩阵 $W$（即先将每一行归一化为单位范数）的非对角项平方得到的。

#### D.3 Figure 3 ｜ D.3 图 3

In Figure 3, we reported results from the trained small toy models with data dimension $n = 1000$, whose detailed hyperparameters are in Appendix B.2.

在图 3 中，我们报告了已训练的数据维度为 $n = 1000$ 的小型玩具模型的结果，其详细超参数见附录 B.2。

We showed results at data exponent $\alpha = 1$ in Figure 3. The results are obtained at $m = 100, \gamma = -1$ for panel a, and at different $m$ and $\gamma$ for panel b. We showed that the more frequent features tend to have larger norms or to be better represented. And the norm distribution is very bimodal. We here show that it is true that the norm is around 1 or 0 for various $\alpha$ and model sizes $m$ and degrees of superposition (Figures 11 and 12). The fraction of represented, $\phi_{1/2}$, can be calculated directly.

我们在图 3 中展示了数据指数 $\alpha = 1$ 时的结果：子图 a 是在 $m = 100, \gamma = -1$ 下获得的，子图 b 则对应不同的 $m$ 和 $\gamma$。我们表明，频率越高的特征往往具有更大的范数或得到更好的表征，且范数分布呈显著的双峰特征。在此我们进一步展示，在各种 $\alpha$、模型维度 $m$ 以及不同叠加程度下，行范数确实集中在 1 或 0 附近（图 11 与图 12）。由此可以直接计算被表征特征比例 $\phi_{1/2}$。

Here, we provide the heat map of $\phi_{1/2}$ at different $m$ as a function of $\alpha$ and $\gamma$ (Figure 13). The pattern is robust, suggesting weight decay is a good tool to change the degree of superposition regardless of data properties and model sizes.

在此，我们给出了不同 $m$ 下 $\phi_{1/2}$ 随 $\alpha$ 和 $\gamma$ 变化的热力图（图 13）。该模式非常稳健，表明无论数据性质和模型规模如何，权重衰减都是调节叠加程度的有效工具。

**Figure 11:** Row norm distribution at weak superposition ($\gamma = 0.55$) shows that the rows either are close to zero or have norm close to 1, making 0.5 a good separation. The 17 rows of panels from top to down correspond to 17 $\alpha$ from 0 to 2. And the 6 columns from left to right correspond to $m = 10, 15, 25, 39, 63, 100$.

**图 11：** 弱叠加（$\gamma = 0.55$）下的行范数分布表明，各行范数要么接近 0，要么接近 1，使 0.5 成为良好的分界点。从上到下的 17 行子图对应从 0 到 2 的 17 个 $\alpha$ 取值；从左到右的 6 列对应 $m = 10, 15, 25, 39, 63, 100$。

**Figure 12:** Row norm distribution at strong superposition ($\gamma = -0.55$) shows that the rows have norm close to 1. And density at 1 is very low, making 1 a good separation point for two groups of row norms. The 17 rows of panels from top to down correspond to 17 $\alpha$ from 0 to 2. And the 6 columns from left to right correspond to $m = 10, 15, 25, 39, 63, 100$.

**图 12：** 强叠加（$\gamma = -0.55$）下的行范数分布表明，各行范数集中在 1 附近，且在 1 处的密度很低，使 1 成为划分两组行范数的良好分界点。从上到下的 17 行子图对应从 0 到 2 的 17 个 $\alpha$ 取值；从左到右的 6 列对应 $m = 10, 15, 25, 39, 63, 100$。

**Figure 13:** Fraction of represented features as a function of $\gamma$ (x-axis) and $\alpha$ (y-axis). The 6 columns from left to right correspond to $m = 10, 15, 25, 39, 63, 100$. The colorbar is $\phi_{1/2}$ where purple means 1 and white means 0.

**图 13：** 被表征特征比例随 $\gamma$（横轴）和 $\alpha$（纵轴）的变化。从左到右的 6 列对应 $m = 10, 15, 25, 39, 63, 100$。色条表示 $\phi_{1/2}$，其中紫色代表 1，白色代表 0。

#### D.4 Sparsity does not affect scaling behaviors in our tests ｜ D.4 在我们的测试中稀疏性不影响标度行为

We studied the effect of the number of expected activated features or activation density $E$, which was set to 1. By fixing data exponent $\alpha = 1$, which will be shown to be relevant to natural language, we can scan different superposition degrees and activation densities. Since $p_i \le 1$ is required, which is equivalent to $p_1 \le 1$, we have $E \le \sum_{i=1}^{n} 1/i^\alpha$, setting the upper bound for our scanning. We found that loss is approximately proportional to activation density $E$ (Figure 14a). This fact suggests that the power law exponent should not change, which we confirmed (Figure 14b). Under a controlled superposition degree, activation density linearly increases loss and thus does not affect the scaling exponents in our experiments.

我们研究了期望激活特征数（即激活密度 $E$，此前设为 1）的影响。通过固定数据指数 $\alpha = 1$（下文将表明该值与自然语言密切相关），我们可以扫描不同的叠加程度与激活密度。由于要求 $p_i \le 1$（等价于 $p_1 \le 1$），因此有 $E \le \sum_{i=1}^{n} 1/i^\alpha$，这为我们扫描的范围设定了上界。我们发现损失近似正比于激活密度 $E$（图 14a）。这一事实意味着幂律指数应当保持不变，而我们的实验结果证实了这一点（图 14b）。在控制叠加程度的条件下，激活密度仅线性增大损失，因而在我们的实验中不影响标度指数。

Once obtaining the small toy models scanning activation density and keeping $\alpha = 1$, we can plot the loss as a function of activation density $E$ in Figure 14. The linear fitting is also straightforward. We chose one $\gamma$ to show in the main text. Here, we present the whole picture that, with any weight decay tested, the model exponent is robust to the change of activation density (Figure 15).

在保持 $\alpha = 1$ 并扫描激活密度训练得到小型玩具模型后，我们可以在图 14 中将损失绘制为激活密度 $E$ 的函数，其线性拟合也非常直接。我们在正文中仅选取了一个 $\gamma$ 进行展示；在此我们呈现完整结果：在所测试的任意权重衰减值下，模型指数对激活密度的变化均具有稳健性（图 15）。

**Figure 14:** Activation density does not affect scaling exponents in our tests. (a) Loss is roughly proportional to activation density given the degree of superposition ($m = 63, n = 1000$). (b) So, $E$ will only affect the coefficient but not the exponent when considering the power law with model dimension. We plot the evidence $\alpha_m \approx 1$ at strong superposition.

**图 14：** 在我们的测试中，激活密度不影响标度指数。(a) 在给定叠加程度下，损失大致正比于激活密度（$m = 63, n = 1000$）。(b) 因此，当考察损失随模型维度的幂律关系时，$E$ 仅影响前置系数而不影响指数。图中展示了强叠加下 $\alpha_m \approx 1$ 的实验证据。

**Figure 15:** Model exponent is robust to activation density at different levels of superposition. The colorbar encodes weight decay as in the main text. Error bars are standard errors.

**图 15：** 在不同叠加水平下，模型指数对激活密度均具有稳健性。色条与正文相同，表示权重衰减。误差棒为标准误。

#### D.5 Figure 4 ｜ D.5 图 4

In Figure 4a, we plot the raw losses from small toy model experiments (hyperparameters in Appendix B.2). The theoretical value of loss is approximated by an integral $\int_{n\phi_{1/2}}^{n} 1/i^\alpha \mathrm{d}i$, which is

在图 4a 中，我们绘制了小型玩具模型实验的原始损失（超参数见附录 B.2）。损失的理论值通过积分 $\int_{n\phi_{1/2}}^{n} 1/i^\alpha \mathrm{d}i$ 近似得到，即

$$
L = \begin{cases} \dfrac{\phi_{1/2}^{1-\alpha} - 1}{1 - n^{1-\alpha}} n^{1-\alpha}, & \alpha \neq 1, \\[10pt] -\dfrac{\ln \phi_{1/2}}{\ln n}, & \alpha = 1. \end{cases} \tag{14}
$$

To quantify how much the learned weight matrix deviates from the ideal no superposition structure, we construct a reference matrix and compute a norm difference. Specifically, we first create an $n$-by-$n$ zero matrix called base, and then insert an identity matrix of size $m$ in its top-left corner. This padded identity matrix serves as a reference for the perfect recovery of the first $m$ features. We then compute the matrix product $WW^T$ from the learned weights and compare it to this reference using the matrix 2-norm. The resulting value reflects the ambiguity or interference in the learned representations. We store this norm in the ambiguity tensor at the location indexed by the current task and model width. Given a weight decay and data exponent, we have 6 ambiguity values since we have 6 $m$ values. We calculate maximum ambiguity among these 6 models, and choose the 9 cases with the smallest maximum ambiguity to plot in Figure 4b. One can see that when weight decay is near 0.5, the models are closest to the ideal no superposition case where the first $m$ features are represented perfectly. Smaller weight decay may not be sufficient to eliminate superposition, and larger weight decay can suppress features that, in principle, can be represented perfectly.

为了量化学习到的权重矩阵偏离理想无叠加结构的程度，我们构造了一个参考矩阵并计算其范数差。具体而言，我们首先创建一个名为 `base` 的 $n \times n$ 零矩阵，然后在其左上角填入一个尺寸为 $m$ 的单位矩阵。该补零后的单位矩阵作为前 $m$ 个特征得到完美恢复时的参考。接着，我们根据学习到的权重计算矩阵乘积 $WW^T$，并使用矩阵 2-范数将其与该参考矩阵进行比较。所得数值反映了学习到的表征中的歧义度（ambiguity）或干扰程度。我们将该范数存入歧义度张量中由当前任务与模型宽度索引的位置。对于给定的权重衰减和数据指数，由于有 6 个不同的 $m$ 取值，我们得到 6 个歧义度值。我们计算这 6 个模型中的最大歧义度，并选取最大歧义度最小的 9 种情形绘制在图 4b 中。可以看到，当权重衰减接近 0.5 时，模型最接近前 $m$ 个特征被完美表征的理想无叠加情形。较小的权重衰减可能不足以消除叠加，而较大的权重衰减则会抑制原则上可以被完美表征的特征。

#### D.6 Figure 5 ｜ D.6 图 5

For convenience, based on the observation that the vector norms are bimodal around 1 in the strong superposition regime, we define strongly represented features as those that have $\|W_i\|_2 > 1$, which are more frequent and ETF-like, and weakly represented ones for those with $\|W_i\|_2 < 1$. We can quantify the fraction of strongly represented as

为方便起见，基于强叠加区域中向量范数在 1 附近呈双峰分布的观察，我们将满足 $\|W_i\|_2 > 1$ 的特征定义为强表征特征（它们频率更高且更接近等角紧框架 ETF），而将满足 $\|W_i\|_2 < 1$ 的特征定义为弱表征特征。我们可以将强表征特征的比例量化为

$$
\phi_1 = |\{i : \|W_i\|_2 > 1\}|/n, \tag{15}
$$

which significantly exceeds $m/n$ and is around the ETF upper bound $m^2/2n$ (Figure 16). The group of vectors $\|W_i\|_2$ with norm greater than 1 or the strongly represented features then roughly agree with ETF properties: small variance, $1/m$ mean squared overlaps, and a limited number of vectors.

该比例显著高于 $m/n$，并处于等角紧框架（ETF）上界 $m^2/2n$ 附近（图 16）。范数大于 1 的向量组（即强表征特征）大致符合 ETF 的性质：小方差、$1/m$ 的均方重叠度以及有限的向量数量。

**Figure 16:** Fraction of strongly represented features ($\|W_i\|_2 > 1$) at strong superposition ($\gamma = -1$) is around $\min\{1, m^2/2n\}$ (fast increasing dashed line), which is much larger than $m$ (slowly increasing dashed line). Colorbar means $\alpha$ as the main text.

**图 16：** 强叠加（$\gamma = -1$）下的强表征特征比例（$\|W_i\|_2 > 1$）位于 $\min\{1, m^2/2n\}$（快速上升的虚线）附近，远大于 $m/n$（图中缓慢上升的虚线，原注为 $m$）。色条与正文一致，表示 $\alpha$。

Figure 5 studies the results from small toy models (Appendix B.2) focusing on the strong superposition regime. For the strongly represented fraction, $\phi_1$, we can directly compute based on the definition and the obtained weight matrices. We showed a row norm distribution at $m = 15, \alpha = 1$, and $\gamma = -0.78$ in Figure 5 panels a and b. Here, we provide more data to show that 1 is a natural separation point in norm to determine which are strongly represented and which are weakly represented (Figure 12).

图 5 研究了小型玩具模型（附录 B.2）在强叠加区域中的结果。对于强表征特征比例 $\phi_1$，我们可以直接依据定义和所获得的权重矩阵进行计算。我们在图 5a 和图 5b 中展示了 $m = 15, \alpha = 1, \gamma = -0.78$ 时的行范数分布。在此我们提供了更多数据，表明 1 是判断哪些特征属于强表征、哪些属于弱表征的自然范数分界点（图 12）。

Once select the rows with norm greater than 1, we can calculate their mean and variance of squared overlaps based on normalized rows $W_i/\|W_i\|_2$ (Figure 5, c and d). We argue that after training, the vectors will be more similar to ETFs than to random initialization. This is studied via the variance of overlaps. ETFs, in theory, have zero variance. We find that the majority of the overlap variances are much smaller than the random initialization, especially when features have similar frequencies, which agrees with the expectation. The cases where the actual variance is greater than that of the random vectors have large $\alpha$, roughly correspond to the cases where $\alpha_m$ deviates from 1 — ETF-like configuration no longer dominates. This is intuitive that when $\alpha$ is too large, the heterogeneity of overlaps will become large — it is better to let more frequent features occupy larger angle space. We argue that the large variance at large $\alpha$ does not mean the configuration tends to be random, but tends to be something more closely related to the frequency distribution of the features.

一旦选出范数大于 1 的行，我们就可以基于归一化后的行向量 $W_i/\|W_i\|_2$ 计算其平方重叠度的均值和方差（图 5c 和图 5d）。我们认为，经过训练后，这些向量相较于随机初始化会更接近 ETF。我们通过重叠度方差来研究这一点：理论上 ETF 的重叠度方差为零。我们发现，绝大多数重叠度方差远小于随机初始化，尤其是在特征频率相近时，这与理论预期相符。实际方差大于随机向量方差的情形均具有较大的 $\alpha$，大致对应于 $\alpha_m$ 偏离 1 的情形——此时类 ETF 构型不再占主导地位。这在直觉上很自然：当 $\alpha$ 过大时，重叠度的异质性会变大，让频率更高的特征占据更大的角度空间是更优的。我们认为，大 $\alpha$ 下的大方差并不意味着构型趋向随机，而是趋向于一种与特征频率分布更紧密相关的结构。

Our explanations based on the strongly and weakly represented features capture the basic trend that when $\alpha$ is getting large, the more important features will have larger angle space and the loss decay will be more related to the data exponent. However, this theory is oversimplified, where the strongly represented all have small overlaps and the weakly represented all have large overlaps. The real situation may be more like the angle occupied by one feature decreases continuously as the frequency decreases. As suggested by Figure 5c, overlap variance within the strongly represented is greater when $\alpha$ is larger. To be more precise about the overlap distribution as well as the exponent $\alpha_m$ when $\alpha$ is large, we cannot use simple theoretical expectations like ETFs but have to solve the toy model.

我们基于强表征特征与弱表征特征的解释捕捉到了基本趋势：当 $\alpha$ 变大时，更重要的特征会占据更大的角度空间，从而损失衰减与数据指数的关系更加紧密。然而，这一理论过于简化，因为它假设所有强表征特征都具有小重叠度，而所有弱表征特征都具有大重叠度。实际情况可能更接近于：每个特征所占据的角度空间随着其频率的降低而连续减小。正如图 5c 所提示的，当 $\alpha$ 较大时，强表征特征内部的重叠度方差也更大。为了更精确地刻画大 $\alpha$ 下的重叠度分布及指数 $\alpha_m$，我们不能仅依赖 ETF 这类简单理论预期，而必须精确求解该玩具模型。

We also provide evidence that overlaps of all the vectors (Figure 17). We see that some of the mean square overlaps are larger than $1/m$ instead of being on the line $1/m$. However, all the mean values follow $1/m$ scaling even for large $\alpha$ cases where the vectors are no longer isotropic. We emphasize that for even frequencies and isotropic vectors, since squared overlaps scale as $1/m$, the loss should scale as $1/m$.

我们还提供了全部向量的重叠度数据（图 17）。可以看到，部分均方重叠度大于 $1/m$，而非恰好落在 $1/m$ 直线上。尽管如此，即使在向量不再各向同性的大 $\alpha$ 情形下，所有均值仍遵循 $1/m$ 的标度律。我们强调，对于均匀频率和各向同性向量而言，由于平方重叠度按 $1/m$ 标度衰减，损失也应按 $1/m$ 标度衰减。

**Figure 17:** The mean squared overlap over all the $W_i$ vectors in the strong superposition regime ($\gamma = -1$). Although the value may be higher than $1/m$ (the dashed line), the scaling is robustly $1/m$. Colorbar means $\alpha$ as the main text.

**图 17：** 强叠加区域（$\gamma = -1$）中所有 $W_i$ 向量的均方重叠度。尽管其数值可能高于 $1/m$（虚线），但其标度行为稳健地遵循 $1/m$。色条与正文一致，表示 $\alpha$。

After fitting $\alpha_m$ of the trained small toy models (Appendix B.2), we plotted the $\alpha_m$ corresponding to the second to the fourth smallest weight decays in Figure 5e. We also copied from Figure 4b and plotted the ideal weak superposition case in Figure 5e. One question we had is that if $m^2/2$ is always greater than $n$, in our analysis, all vectors can be strongly represented, what should $\alpha_m$ be? We trained the small toy models again as in Appendix B.2 but with $m$ from 50 to 150. We found that in the strong superposition regime, the $\alpha_m$ is still around 1 when $\alpha$ is smaller than 1.5, and $\alpha_m$ still increases a little while smaller than $2(\alpha - 1)$ when $\alpha$ is larger than 1.5 (Figure 18). When $m^2/2n > 1$ is always true, the vectors can be put into a configuration where all overlaps are small and scale as $\sqrt{1/m}$, such that $\alpha_m$ should be closer to 1. However, as mentioned before, our picture that the strongly represented have nearly uniform absolute overlaps is oversimplified. In the real situation, more frequent features have smaller or even faster decaying overlaps. Therefore, when $\alpha$ is too large, a weighted sum of squared overlaps, weighting the more frequent features more, can decrease faster than the average decaying speed $1/m$. Again, we need to solve the toy model faithfully to uncover the rigorous relation between $\alpha_m$ and $\alpha$ and argue the robustness of $\alpha_m$ from theory.

在对训练好的小型玩具模型（附录 B.2）拟合 $\alpha_m$ 后，我们在图 5e 中绘制了对应于权重衰减由小到大第 2 至第 4 个取值的 $\alpha_m$，同时还将图 4b 中的理想弱叠加情形复制并绘制在图 5e 中。我们关心的一个问题是：如果 $m^2/2$ 始终大于 $n$，按我们的分析所有向量都可以成为强表征特征，那么 $\alpha_m$ 应当是多少？我们按照附录 B.2 的设置重新训练了小型玩具模型，但将 $m$ 的范围改为 50 至 150。我们发现，在强叠加区域中，当 $\alpha$ 小于 1.5 时，$\alpha_m$ 仍处于 1 附近；而当 $\alpha$ 大于 1.5 时，$\alpha_m$ 仍略有上升，但小于 $2(\alpha - 1)$（图 18）。当 $m^2/2n > 1$ 恒成立时，所有向量都可以排布在重叠度均很小且按 $\sqrt{1/m}$ 标度衰减的构型中，因而 $\alpha_m$ 应当更接近 1。然而如前所述，认为强表征特征具有近似均匀绝对重叠度的图像过于简化。实际情况中，更频繁的特征具有更小甚至衰减更快的重叠度。因此，当 $\alpha$ 过大时，对更频繁特征赋予更大权重的平方重叠度加权和，其衰减速度可能会快于平均衰减速度 $1/m$。同样地，我们需要忠实求解该玩具模型，才能在理论上揭示 $\alpha_m$ 与 $\alpha$ 之间的严格关系并论证 $\alpha_m$ 的稳健性。

**Figure 18:** Small toy models with $m$ from 50 to 150 (such that $m^2/2 > n$) in the strong superposition regime yield similar $\alpha_m$ around 1 when $\alpha$ is small and a slightly smaller $\alpha_m$ (smaller than $2(\alpha - 1)$) when $\alpha$ is large. We copied Figure 5e and made the points transparent for comparison. The non-transparent points are from small toy models with $m$ from 50 to 150. $\alpha_m = 1$ is the horizontal line, $\alpha_m = 2(\alpha - 1)$ is the fast increasing dashed line, and $\alpha_m = \alpha - 1$ is the slowly increasing dashed line. Error bars are standard errors. The colorbar encodes weight decay as in the main text.

**图 18：** 在强叠加区域中，$m$ 取 50 至 150（使得 $m^2/2 > n$）的小型玩具模型在 $\alpha$ 较小时仍给出接近 1 的 $\alpha_m$，而在 $\alpha$ 较大时给出略小一些的 $\alpha_m$（小于 $2(\alpha - 1)$）。我们复制了图 5e 并将其数据点半透明化以便对比；不透明数据点来自 $m$ 为 50 至 150 的小型玩具模型。水平虚线为 $\alpha_m = 1$，快速上升的虚线为 $\alpha_m = 2(\alpha - 1)$，缓慢上升的虚线为 $\alpha_m = \alpha - 1$。误差棒为标准误。色条与正文相同，表示权重衰减。

#### D.7 Figure 6 ｜ D.7 图 6

After obtaining the overlaps as described in Appendix C.1, we directly plot the raw data in Figure 6a. The data are quite noisy, and we did not fit the data with a line.

按照附录 C.1 所述方法获得重叠度后，我们将原始数据直接绘制在图 6a 中。由于数据噪声较大，我们未对其进行直线拟合。

We argued that the LLMs are in the strong superposition regime since all tokens are represented. Figure 19 shows a typical row norm distribution of LLM (opt, 125M parameters [39]). We showed the mean, minimum, and maximum row norms of all the LLMs studied in Figure 20. From the non-zero minimum norms and the fact $n \gg m$, we confirm LLMs are in strong superposition. As mentioned in the analysis in Appendix A.2, we argue that the row norm of LLMs should not depend on $m$ but controlled more by the intrinsic data property of language, which is also verified to be valid (Figure 20).

我们认为大语言模型（LLM）处于强叠加区域，因为所有词元（token）均得到了表征。图 19 展示了一个典型的 LLM 行范数分布（OPT，1.25 亿参数 [39]）。我们在图 20 中展示了所研究的全部 LLM 的平均、最小和最大行范数。由非零的最小范数以及 $n \gg m$ 这一事实，我们可以确认 LLM 处于强叠加状态。正如附录 A.2 的分析所述，我们认为 LLM 的行范数不应依赖于 $m$，而更多由语言的内在数据性质所控制，这一点也得到了验证（图 20）。

**Figure 19:** Row norm distribution of the language model head of OPT-125M.

**图 19：** OPT-125M 语言模型输出头（language model head）的行范数分布。

**Figure 20:** LLMs are in strong superposition based on the non-zero norms of the representation vectors. (a) OPT models. (b) Qwen2.5 models. (c) GPT-2 models. (d) Pythia models. The dots with error bars are mean values, and the error bar is the standard deviation of norms. Red small points are the maximum values, and dark small points are the minimum values. The mean norm value as a characteristic row norm does not depend on model size much as expected (Appendix A.2).

**图 20：** 基于表征向量的非零范数，LLM 处于强叠加状态。(a) OPT 模型；(b) Qwen2.5 模型；(c) GPT-2 模型；(d) Pythia 模型。带误差棒的圆点为均值，误差棒表示范数的标准差；红色小点为最大值，深色小点为最小值。正如预期（附录 A.2），作为特征行范数的平均范数值基本不依赖于模型规模。

We obtain the evaluation loss of each model on each dataset as described in Appendix C.2. We fit our loss values by the formula,

我们按照附录 C.2 所述方法获得了每个模型在每个数据集上的评估损失，并采用如下公式对损失值进行拟合：

$$
L = C_m / m^{\alpha_m} + L_{\backslash m},
$$

where $C_m / m^{\alpha_m}$ is universal and $L_{\backslash m}$ is a constant depending on the dataset and model class. There are in total 16 different $L_{\backslash m}$ since we have 4 different model classes and 4 datasets. In our fitting model, there are in total 18 parameters. We use Adam to minimize the mean square error between the predicted loss by the above function and the real loss. All losses obtained are used in optimization. The code is in `nonlinearfit-3.ipynb`.

其中 $C_m / m^{\alpha_m}$ 为普适项，$L_{\backslash m}$ 为依赖于数据集与模型族的常数。由于我们有 4 个不同的模型族和 4 个数据集，因此共有 16 个不同的 $L_{\backslash m}$。我们的拟合模型总共包含 18 个参数。我们使用 Adam 优化器最小化上述函数预测损失与真实损失之间的均方误差，所有获得的损失值均参与优化。相关代码位于 `nonlinearfit-3.ipynb`。

We provide the raw data, losses, as a function of $1/m$ (Figure 21). The losses looks like a line with $1/m$ in one model class and with the same dataset. And the slope of the line seems to be universal. These two points support us in proposing the formula above, where $C_m / m^{\alpha_m}$ is universal. The intersections are different depending on the dataset and model class, corresponding to different $L_{\backslash m}$.

我们将原始数据（即损失值）绘制为 $1/m$ 的函数（图 21）。在同一个模型族和同一个数据集下，损失随 $1/m$ 呈近似直线关系，且直线斜率似乎具有普适性。这两点支持我们提出上述公式，其中 $C_m / m^{\alpha_m}$ 是普适的，而截距则取决于数据集与模型族，对应于不同的 $L_{\backslash m}$。

**Figure 21:** Raw evaluation losses as a function of inverse model dimension.

**图 21：** 原始评估损失随模型维度倒数变化的图像。

We obtained the token frequencies as described in Appendix C.3. Given the raw data, we sort the token frequency and obtain the frequency-rank plot. We sample 1000 (this number does not matter once it is large, 10000 gives the same result) points uniformly in the $\log_{10}(\mathrm{Rank})$, and fit the frequency-rank as a power law, or a line in log-log plot. Results show that the data exponent fitted $\alpha$ is close to 1 regardless of the dataset or the tokenizer (Figure 22).

我们按照附录 C.3 所述方法获得了词元频率。基于原始数据，我们对词元频率进行排序并得到频率-秩（frequency-rank）图。我们在 $\log_{10}(\mathrm{Rank})$ 空间中均匀采样 1000 个点（只要该数量足够大，具体取值并无影响，取 10000 会得到相同结果），并将频率-秩关系拟合为幂律，即双对数坐标图中的一条直线。结果表明，无论采用何种数据集或分词器，拟合得到的数据指数 $\alpha$ 均接近 1（图 22）。

**Figure 22:** Taking tokens as atomic features, their frequencies indeed follow a power law, and the measured data exponent $\alpha$ is close to 1. The four rows from top to bottom correspond to four tokenziers, Pythia, OPT, Qwen2.5, and GPT-2, respectively. And the four columns from left to right correspond to four datasets analyzed, wikitext, C4, the Pile, and Bookcorpus, respectively.

**图 22：** 将词元视为原子特征时，其频率确实服从幂律分布，且测得的数据指数 $\alpha$ 接近 1。从上到下的四行分别对应四个分词器：Pythia、OPT、Qwen2.5 和 GPT-2；从左到右的四列分别对应所分析的四个数据集：WikiText、C4、The Pile 和 BookCorpus。

We study the relationship between model dimension $m$ and model size $N$ (number of parameters). For the four open-sourced models we analyzed [39–42], we can see that $N \sim m^3$, especially when $m$ is large. If we fit the $N$-$m$ relation by a power law while assuming a universal exponent but different coefficients depending on the model class, we obtain an exponent of 2.51 (Figure 23a). For the Chinchilla model reported in [3], we find $N$ is also close to a power law with the model dimension, and the fitted exponent is $2.52 \pm 0.03$ (Figure 23b).

我们研究了模型维度 $m$ 与模型规模 $N$（参数量）之间的关系。对于我们分析的四个开源模型族 [39–42]，可以看到 $N \sim m^3$，尤其当 $m$ 较大时更为明显。如果在假设指数普适、前置系数随模型族变化的前提下用幂律拟合 $N$-$m$ 关系，我们得到的指数为 2.51（图 23a）。对于文献 [3] 中报告的 Chinchilla 模型，我们发现 $N$ 与模型维度之间同样近似满足幂律关系，拟合指数为 $2.52 \pm 0.03$（图 23b）。

**Figure 23:** The model size is approximately a power law with model dimension. (a) The four model classes we analyzed [39–42]. (b) The Chinchilla models [3].

**图 23：** 模型规模近似为模型维度的幂律函数。(a) 我们分析的四个模型族 [39–42]；(b) Chinchilla 模型 [3]。
