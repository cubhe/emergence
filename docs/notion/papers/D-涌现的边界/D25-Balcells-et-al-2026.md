# D25｜Balcells et al. 2026｜Large Language Models Develop Belief State Geometry In-Context｜大语言模型在上下文中形成信念状态几何

> Notion 原页：https://www.notion.so/43a51f3253a9817db873d7984092c2c2

> 🧭 **核心问题**：未经隐马尔可夫模型（HMM）显式训练的生产级开源大语言模型，在上下文学习（ICL）预测全新 HMM 序列时，是否会如计算力学所预言的那样，在残差流中在线形成线性可解码且具有因果作用的「信念状态几何（belief state geometry）」？
> **Core Question**: When production-scale open-source LLMs predict sequences from unseen Hidden Markov Models (HMMs) purely in-context, do their residual streams dynamically construct the linearly decodable, causally efficacious belief state geometry predicted by computational mechanics?

### 基本信息

- **英文标题**：Large Language Models Develop Belief State Geometry In-Context
- **中文标题**：大语言模型在上下文中形成信念状态几何
- **作者**：Daniel Balcells*, Andrew Jun Lee*, Chirag Rastogi*, Paul M. Riechers, Adam Shai, Xavier Poncini（*共同第一作者；Simplex / Astera Institute、UCLA / MATS、UIUC）
- **年份**：2026
- **会议或期刊**：40th Conference on Neural Information Processing Systems (NeurIPS 2026)
- **发表状态**：NeurIPS 2026 已接收（Accepted）；arXiv v2 修订版（2026-11-13，全文 80 页）
- **arXiv / 标识符**：arXiv:2609.17376v2
- **原文链接**：[arXiv 摘要页](https://arxiv.org/abs/2609.17376) ｜ [arXiv PDF](https://arxiv.org/pdf/2609.17376.pdf)
- **代码 / 项目主页**：原文首页脚注 § 注明提供 GitHub 仓库（PDF 文本未展开具体 URL，可在 arXiv 原文 PDF 首页点击超链接访问）
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读 PDF、原文 PDF 折叠附件与完整中文深度解读。
> 📎 *pdf: `D25-balcells-2026-llm-belief-state-in-context-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>原文 PDF 附件（点击展开）</b></summary>

> 📎 *pdf: `D25-balcells-2026-llm-belief-state-in-context.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Sec. 1, Fig. 1, pp. 1–3)*

**中文**：生产级大语言模型（LLM）在面对训练分布之外的未知随机过程时，展现出惊人的上下文学习（ICL）能力，但学界对支撑 ICL 的内部表征仍缺乏可证伪的先验理论预测。作者借助计算力学（computational mechanics）提出了一个具体且可检验的几何假说：当预训练 LLM 仅通过上下文观察隐马尔可夫模型（HMM）生成的符号序列时，它必须同时执行两层贝叶斯推断——第一层识别当前上下文对应的生成过程结构，第二层随着符号到来实时追踪该过程隐状态的后验概率分布，即**信念状态（belief state）**。此前 Shai et al. (2024, D03) 仅在专门使用 HMM 数据从头训练的微型 Transformer 上验证了残差流中的信念状态几何，而 Dai et al. (2025) 仅在行为层面发现开源 LLM 能在上下文中近最优地预测 HMM。本文的核心问题是：这种由计算力学先验预言的信念状态几何，是否会从权重固化的小模型推广到从未见过这些 HMM 的生产级开源 LLM 中，并在上下文中实时涌现且因果地驱动下一词元预测？

**English**: Production-scale large language models (LLMs) exhibit striking in-context learning (ICL) when confronted with stochastic processes outside their pretraining distribution, yet theoretically derived, falsifiable predictions about the internal representations supporting ICL remain scarce. Drawing on computational mechanics, the authors advance a concrete geometric hypothesis: when a pretrained LLM observes token sequences emitted by an unseen Hidden Markov Model (HMM) purely in-context, it simultaneously performs two levels of Bayesian inference—identifying the underlying generative process and tracking the posterior distribution over its hidden states, namely the **belief state**. Prior work by Shai et al. (2024, D03) verified belief state geometry only in toy transformers trained explicitly on HMM data, whereas Dai et al. (2025) established only behavioral near-optimality of LLMs on HMM sequences. The central question here is whether the computational-mechanics prediction scales from toy networks to off-the-shelf, production-scale open-source LLMs, emerging dynamically in-context as a linearly decodable and causally functional representation.

#### 02. 核心方法 / Method *(Sec. 2–3, 4.1, 5.1, 6.1, App. D, pp. 3–9, 16–19)*

**中文**：作者考察了 6 个开源解码器架构 LLM（**Qwen3.5-9B**、Qwen3.5-4B、Llama-3.1-8B、Llama-3.2-3B、Gemma-4-E4B、Gemma-4-E2B；正文主图以 Qwen3.5-9B 为例，$L=32, d=4{,}096$）以及 4 个家族共 **40 个 HMM**（每家族 10 组参数）：经典的 3 状态 3 符号过程 **Mess3**（发射矩阵 $M$ 可逆，作为信念状态与下一词元分布 NTP 线性等价的对照），以及专为本研究全新设计、极不可能出现在预训练语料中的 **Arch**（4 状态 3 符号）、**Wing**（3 状态 2 符号）与 **Strata**（3 状态 2 符号），均采样于慢混合（$\lambda_2 \in [0.850, 0.987]$）、低熵（$\tilde{H}_{TM} \in [0.18, 0.48]$）区域。每条序列长 $N=20{,}000$（以空格分隔单字母 `F`/`Q`/`V` 对齐分词器），每组配置平均 10 条序列。方法分为三层递进验证：（1）**行为评估**：以最后 5,000 个位置（$t \ge 15{,}000$）的 KL 散度衡量收敛预测精度，并与 $k$ 阶马尔可夫近似（$k$-HMM）对齐；（2）**线性探针与严格对照**：在各层残差流激活 $h_{\ell,t}$ 上用最小二乘回归（随机 20% 训练 / 80% 留出测试，并补充连续切分与跨序列测试）解码真实信念状态 $\eta^{(x_{1:t})}$，同时设置打乱信念、随机 Dirichlet 信念、跨参数迁移矩阵、0-HMM/1-HMM 短后缀序列及真实 NTP/log-NTP 线性预测对照；（3）**因果干预**：学习从信念空间到激活空间的仿射嵌入 $\text{emb}_\ell$，在末尾 $k \in \{1, 5, 10\}$（或 $k=5{,}000$）个位置实施**引导（steering）**与**替换（patching）**，检验目标信念是否系统性改写下游层的 log-NTP 表征与最终输出分布，并在附录 I 中沿发射矩阵零空间方向 $\delta \in \text{Ker}(M^\top)$ 进行保持 NTP 不变的信念引导。

**English**: The study evaluates six open-source decoder-only LLMs (**Qwen3.5-9B**, Qwen3.5-4B, Llama-3.1-8B, Llama-3.2-3B, Gemma-4-E4B, and Gemma-4-E2B; main figures feature Qwen3.5-9B with $L=32, d=4{,}096$) across **40 HMMs** spanning four families (10 parametrizations each): the 3-state, 3-symbol **Mess3** process (whose emission matrix $M$ is invertible, serving as a linear-equivalence control between beliefs and next-token probabilities, NTP) and three newly designed families unlikely to appear in pretraining data—**Arch** (4 states, 3 symbols), **Wing** (3 states, 2 symbols), and **Strata** (3 states, 2 symbols)—selected in the slow-mixing ($\lambda_2 \in [0.850, 0.987]$), low-entropy ($\tilde{H}_{TM} \in [0.18, 0.48]$) regime. Each prompt is a 20,000-token space-separated sequence (`F`/`Q`/`V`) aligned to single-token vocabulary entries, averaged over 10 sequences. The analysis proceeds in three stages: (1) **Behavioral evaluation** via post-convergence KL divergence ($t \ge 15{,}000$) matched against Markov order-$k$ approximations ($k$-HMMs); (2) **Linear probing with controls**, fitting per-layer OLS probes (20% train / 80% held-out test, verified with contiguous and held-out sequence splits) from residual stream activations $h_{\ell,t}$ to ground-truth beliefs $\eta^{(x_{1:t})}$, contrasted against shuffled/random Dirichlet targets, cross-parametrization transfer matrices, 0-HMM/1-HMM short-suffix sequences, and linear decodability from ground-truth NTP/log-NTP; and (3) **Causal interventions** via an affine embedding $\text{emb}_\ell$ to perform **steering** and **patching** on the final $k \in \{1, 5, 10\}$ (or 5,000) positions, measuring shifts in downstream log-NTP decodability and final output KL, supplemented in Appendix I by NTP-preserving steering along $\delta \in \text{Ker}(M^\top)$.

#### 03. 关键证据 / Key Evidence *(Sec. 4.2, 5.2, 6.2, Figs. 2–7, Table 3, pp. 5–10, 24)*

**中文**：（1）**上下文预测收敛并超越低阶马尔可夫基线（Fig. 2）**：KL 散度在前 5,000–10,000 个词元内快速下降并进入平台期。Qwen3.5-9B 在 4 个代表过程上的收敛 KL 等效于 $k=4.2\text{--}11.0$ 阶 $k$-HMM（Mess3 为 $k=4.2$，Wing 为 $k=5.4$），全家族 10 组参数中位 $k=3.4\text{--}4.7$（范围 2.2–11.0）；最小模型 Gemma-4-E2B 明显较弱（6/10 Wing 与 4/10 Strata 参数未优于 1-HMM）。（2）**残差流高精度线性编码信念状态几何（Fig. 3, Table 3）**：跨越全部 6 个 LLM 与 40 个 HMM，峰值留出 $R^2$ 达到 **0.83–0.99**（240 组组合中位峰值 $R^2$ 在随机切分下为 0.986，连续切分下为 0.970，跨序列评估下为 0.976）；打乱与随机 Dirichlet 对照的 $R^2$ 均为负值（$-0.30$ 至 $-1.54$）。前 250 词元早期窗口的解码几何明显更粗糙、$R^2$ 更低（Fig. 14），与行为尚未收敛一致。（3）**超越短后缀、NTP 与 log-NTP 的专属信念信息（Figs. 4–5）**：跨参数探针迁移矩阵与理论信念迁移矩阵显著相关（Mess3 $r=0.78$，Wing $r=0.67$）；全 HMM 序列激活在较大后缀长度 $k$ 下超越 0-HMM/1-HMM 序列（$k=20$ 处差值与理论差值相关 $r=0.59\text{--}0.86$）；在发射矩阵不可逆的 Wing 与 Strata 上，激活对信念的解码 $R^2$ 显著超过真实 NTP 与 log-NTP 所能线性解释的上限，超额 $\Delta R^2$ 与理论不可逆余量高度相关（$r=0.85\text{--}1.00$）。（4）**信念子空间具有直接因果效应（Figs. 6–7）**：在约前 1/3 层之后引导信念子空间，可在后续层系统性写入目标信念所隐含的 log-NTP 表征（Gemma 系列除外）；在后 1/3 层对末尾 $k=10$ 词元实施引导或替换，可使模型最终输出分布精准转向目标信念的 NTP，KL 达到甚至优于未干预原模型，而随机信念对照完全无效。

**English**: (1) **In-context convergence beyond low-order Markov baselines (Fig. 2)**: KL divergence drops sharply over the first 5,000–10,000 tokens before plateauing. Qwen3.5-9B achieves post-convergence accuracy matching $k$-HMMs at $k=4.2\text{--}11.0$ on representative processes (Mess3: $k=4.2$; Wing: $k=5.4$) and median $k=3.4\text{--}4.7$ (range 2.2–11.0) across all 40 parametrizations, while Gemma-4-E2B underperforms (no better than 1-HMM on 6/10 Wing and 4/10 Strata cases). (2) **High-fidelity linear decodability of belief geometry (Fig. 3, Table 3)**: Across all 6 LLMs and 40 HMMs, peak held-out $R^2$ spans **0.83–0.99** (median across 240 combinations: 0.986 random split, 0.970 contiguous split, 0.976 held-out sequence), whereas shuffled and random Dirichlet controls yield negative $R^2$ ($-0.30$ to $-1.54$). Early-context probes on the first 250 tokens recover visibly coarser geometries with lower $R^2$ (Fig. 14). (3) **HMM-specific belief information beyond short suffixes and NTP/log-NTP (Figs. 4–5)**: Cross-parametrization transfer $R^2$ matrices correlate with ground-truth transfer matrices (Mess3 $r=0.78$, Wing $r=0.67$). Full-HMM activations surpass 0-HMM/1-HMM activations at larger $k$ (gap at $k=20$ correlates with theory at $r=0.59\text{--}0.86$). For non-invertible Wing and Strata, activations decode beliefs better than ground-truth NTP or log-NTP alone, with surplus $\Delta R^2$ tracking theoretical non-invertibility ($r=0.85\text{--}1.00$). (4) **Causal efficacy of the belief subspace (Figs. 6–7)**: Steering beliefs beyond roughly the first third of layers installs the target belief's implied log-NTP in subsequent layers (except Gemma models). Patching or steering the final third of layers over the last $k=10$ tokens shifts final predictions to the target NTP with KL matching or beating the unmodified LLM, whereas random-belief controls fail.

#### 04. 进一步发现 / Further Findings *(Sec. 5.2, 6.2, App. F–I, pp. 6–10, 24–30)*

**中文**：（1）**早期层自我修复机制（Hydra Effect, Fig. 6）**：当在网络前 1/3 之前的早期层引导信念状态时，后续层会擦除注入的目标 log-NTP 并重新恢复原始序列对应的 log-NTP，提示早期层注意力电路仍持续从上下文重新计算信念状态。（2）**中间层潜预测优于最终输出（Canonical Tuned Lens, App. H, Figs. 15–21）**：逐层调谐透镜的早退预测 KL 与信念探针误差 $1 - R^2$ 高度协变。更具启发性的是，即便使用**经典调谐透镜**（仅用 LLM 自身最终输出监督、从未见过真实 HMM 分布），其在早中层的读出分布反而比 LLM 最终输出更接近真实 HMM 的 NTP——作者推测后部层施加的预训练自然语言先验在分布内有益，却略微拉偏了对合成 HMM 的最优贝叶斯预测，从而解释了「内部信念 $R^2$ 极高但最终输出仅等效于中等阶 $k$-HMM」的表观张力。（3）**零空间方向** $\delta \in \text{Ker}(M^\top)$ **的特权保留（App. I）**：在 Wing、Strata 与 Arch 上，沿不改变当前 NTP 与 log-NTP 的信念零空间方向 $\delta$ 进行引导后，后续层对该分量的线性可解码模式显著区别于等模长随机方向 $v$，表明 LLM 内部确实维护着超出当前单步发射概率的冗余信念维度。

**English**: (1) **Early-layer self-repair (Hydra effect, Fig. 6)**: Steering beliefs prior to roughly the first third of layers triggers a self-repair mechanism that erases the target log-NTP and reinstalls the original one, suggesting early attention circuits continue recomputing beliefs from context. (2) **Intermediate latent predictions beat final outputs (Canonical Tuned Lens, App. H, Figs. 15–21)**: Per-layer tuned lens KL covaries strongly with belief-probe error ($1 - R^2$). Remarkably, even the **canonical** tuned lens—trained solely on the LLM's own final output without ever seeing ground-truth HMM probabilities—achieves lower KL to ground-truth NTP at early-to-middle layers than the model's final layer, implying that late-layer pretraining priors slightly pull outputs away from the synthetic HMM optimum. (3) **Privileged preservation along NTP-preserving nullspace directions (App. I)**: On Arch, Wing, and Strata, steering along $\delta \in \text{Ker}(M^\top)$ (which leaves current NTP and log-NTP invariant) exhibits a privileged cross-layer decodability profile compared to norm-matched random unit directions $v$, demonstrating that LLMs maintain belief dimensions beyond immediate next-token probabilities.

#### 05. 假设与局限 / Assumptions and Limitations *(Sec. 5.2, 7, App. F–G, I, pp. 7–10, 24, 29–30)*

**中文**：（1）**过程选择偏差与参数敏感性**：40 个 HMM 均精选自慢混合、低熵区域且仅含 3–4 个隐状态；对于高维、快混合或缺乏显著几何结构的任意 HMM，结论尚未验证。Table 4 列出一批虽呈理想 KL 下降趋势却与 1-HMM/0-HMM 探针无差距的参数（如 Wing $\alpha=0.90\text{--}0.93$），且 Arch 在高 $\alpha=0.99$ 时连续切分 $R^2$ 从 0.88 骤降至 0.64（Table 3）。（2）**监督线性探针的混淆风险**：如作者援引 Méloux et al. (2025) 所示，高维激活上的线性回归对低维目标容易产生虚假拟合。尽管多项对照排除了随机相关与纯 NTP/log-NTP 解释，仍缺乏无监督几何发现的独立佐证，也不能完全排除模型编码了其他与信念高度线性相关的替代特征集。（3）**因果干预的 NTP 混淆与多步效用未决**：由于 $p = \eta M$ 是线性映射，Section 6 的引导与替换改变输出分布可能主要由信念中的 NTP 分量驱动。附录 I 虽证实零空间方向 $\delta$ 在跨层传递中享有特权，但该冗余信念信息是否真正因果地影响**未来多步**的信念更新与预测，论文坦承尚未解决。（4）**架构与规模差异**：最小模型 Gemma-4-E2B 在多组参数下退化为 1-HMM，且 Gemma 系列在 log-NTP 跨层引导热图中未能复现 Qwen/Llama 的清晰模式，说明上下文信念几何的涌现存在显著的规模与预训练依赖。

**English**: (1) **Process selection bias and parametrization sensitivity**: All 40 HMMs are sampled from a slow-mixing, low-entropy regime with only 3–4 hidden states; generalization to arbitrary, high-dimensional, or fast-mixing HMMs remains untested. Table 4 flags parametrizations with good KL convergence but no decodability gap over 0-HMM/1-HMM (e.g., Wing $\alpha=0.90\text{--}0.93$), and Arch at $\alpha=0.99$ drops from $R^2=0.88$ (random split) to 0.64 (contiguous split, Table 3). (2) **Supervised linear probing caveats**: As the authors acknowledge (citing Méloux et al., 2025), linear regression from high-dimensional activations onto low-dimensional targets can surface spurious structure. Complementary unsupervised geometry discovery is left for future work, and alternative feature sets linearly correlated with beliefs cannot be fully ruled out. (3) **NTP confounding in causal interventions**: Because $p = \eta M$ is linear, output shifts under Section 6 steering/patching could be mediated by the NTP subspace embedded within beliefs. Although Appendix I shows that NTP-preserving nullspace perturbations $\delta \in \text{Ker}(M^\top)$ are preferentially preserved across layers, whether this extra belief information causally governs **multi-step future** predictions remains unresolved. (4) **Scale and model-family dependence**: Gemma-4-E2B fails to beat 1-HMM on several Wing and Strata parametrizations, and Gemma models do not replicate the clean cross-layer log-NTP steering heatmaps seen in Qwen and Llama, pointing to scale- and pretraining-dependent thresholds.

#### 06. 延伸解读 / Research Commentary *(Synthesis · D03, D23, D24, G01, G22–G23)*

**中文**：【原论文结论】本文成功将计算力学关于「残差流线性表征信念状态单纯形」的理论预言，从专门拟合单一 HMM 的微型 Transformer（D03, Shai et al. 2024）推进到了零样本面对全新随机过程的生产级开源 LLM，并证明这种几何既能被在线构造，又能通过低维子空间干预因果地操控预测。【延伸思考】从「何时关系成为表征（When Does a Relation Become a Representation?）」的视角看，D25 揭示了一个极其关键的动力学事实：**高维冗余表征与低维规范几何可以在同一残差流中分层共存**。在早中层，LLM 在 4,096 维残差流中动态组织出忠实于真实生成过程的 2–3 维信念单纯形（甚至包含对当前单步输出不可见、却对跨步转移必需的零空间分量 $\delta \in \text{Ker}(M^\top)$）；而到晚期层，为了适配自然语言预训练的通用输出头，任务特定先验与高维冗余特征重新介入，略微扭曲了最终概率读出。与 D23（多独立因子的正交子空间分解）及 D24（反馈耦合智能体的线性维度缩放）合观，这表明预测目标天然驱使神经网络在线构造最小充分统计量的低维线性流形；而神经科学中 B14 与 B15 则提供了生物脑如何将高维分离编码与低维任务对齐流形解耦到不同脑区的互补对照。

**English**: [Paper Conclusion] This work extends computational mechanics' prediction of linear belief-state simplices from toy transformers trained on a single HMM (D03, Shai et al., 2024) to production-scale open-source LLMs confronting unseen stochastic processes purely in-context, establishing both linear decodability and causal efficacy. [Research Commentary] Viewed through the lens of 'When Does a Relation Become a Representation?', D25 uncovers a pivotal principle: **high-dimensional redundant coding and low-dimensional canonical geometry coexist across depth within the same residual stream**. In early-to-middle layers, LLMs dynamically assemble a 2–3D belief simplex faithful to the latent generative graph—including NTP-nullspace dimensions $\delta \in \text{Ker}(M^\top)$ invisible to immediate single-step emissions yet necessary for multi-step state tracking—whereas late layers re-inject general pretraining priors that slightly distort final readout. Together with D23 (orthogonal factored subspaces) and D24 (linear scaling for feedback-coupled agents), D25 shows that next-token prediction naturally induces online low-dimensional sufficient-statistic manifolds, offering an illuminating artificial counterpart to the biological division of labor observed in B14 and B15.

</details>

---

### 一句话结论

Balcells 等人（NeurIPS 2026）在 6 个开源大语言模型与 40 个非平凡隐马尔可夫模型（含 30 个全新构造过程）上证明，未经 HMM 训练的生产级 LLM 在上下文学习收敛后，会在残差流中在线形成高保真、线性可解码的**信念状态几何**（峰值留出 $R^2$ 达 0.83–0.99），且对信念子空间的引导与替换能够系统性改写下游层的 log-NTP 表征与最终预测分布。

### 这篇论文在回答什么问题

上下文学习（In-Context Learning, ICL）是现代大语言模型最核心的涌现能力之一：在不更新权重的前提下，仅靠提示词中的符号序列即可适应从未见过的任务。然而，尽管已有大量工作从行为层面刻画了 ICL 的涌现与缩放律，或在事后（post hoc）提取了「任务向量」「功能向量」等激活特征，**能够从第一性原理出发、在实验之前对生产级 LLM 的内部激活几何做出精确且可证伪预测的理论**仍然极度稀缺。

本文把两条研究脉络汇合到了一个关键检验点上：

1. **理论与微型模型脉络（D03, Shai et al., 2024）**：基于 Shalizi & Crutchfield（2001, G01）的计算力学，最优预测隐马尔可夫过程要求追踪隐状态的后验分布（信念状态）；此前已证明，专门在单一 HMM 数据上从头训练的微型 Transformer 会在残差流中线性编码该信念状态的几何流形。
2. **大语言模型行为脉络（Dai et al., 2025）**：开源 LLM 虽然从未专门在合成 HMM 上训练，却能在长上下文中实现接近贝叶斯最优的 HMM 序列预测。
由此引出本文的核心问题：当生产级开源 LLM 面对全新 HMM 序列时，它究竟只是靠某种短期后缀启发式（如统计最近 $k$ 个词元的局部频率）在「凑合预测」，还是真正同时执行了**双层隐式贝叶斯推断**——一边在上下文中识别未知生成过程的结构，一边在残差流中实时构建并更新该过程的**信念状态几何**，并用它因果地驱动下一步预测？

### 核心想法与数学方法

#### 1. 边发射隐马尔可夫模型与信念状态几何（Sec. 2.1–2.2, Eqs. 1–5）

考虑一个具有 $m$ 个隐状态 $\mathcal{S} = \{s_1, \dots, s_m\}$ 与 $n$ 个可观测词元 $\mathcal{X} = \{x_1, \dots, x_n\}$ 的边发射 HMM，由每词元转移矩阵 $T^{(x)} \in \mathbb{R}^{m \times m}$ 与平稳初始分布行向量 $\eta^{(\emptyset)} = \pi$ 定义：

$$
T_{ij}^{(x)} := \Pr(X = x, S' = s_j \mid S = s_i), \qquad \Pr(X_{1:t} = x_{1:t}) = \eta^{(\emptyset)} T^{(x_{1:t})} \mathbf{1}
$$

其中 $T^{(x_{1:t})} := T^{(x_{i_1})} T^{(x_{i_2})} \cdots T^{(x_{i_t})}$。给定已观测前缀 $x_{1:t}$，隐状态的贝叶斯后验分布即**信念状态（belief state）**：

$$
\eta^{(x_{1:t})} := \frac{\eta^{(\emptyset)} T^{(x_{1:t})}}{\eta^{(\emptyset)} T^{(x_{1:t})} \mathbf{1}} \in \Delta^{m-1}
$$

所有有限长度词元序列可达的信念状态集合在概率单纯形 $\Delta^{m-1}$ 上构成一个特征几何（往往呈现分形或复杂流形结构，见 Fig. 8）。给定信念状态后，最优下一词元概率分布（NTP）$p^{(x_{1:t})} \in \mathbb{R}^n$ 通过发射矩阵 $M \in \mathbb{R}^{m \times n}$（$M_{ik} := \sum_{j=1}^m T_{ij}^{(x_k)}$）线性读出：

$$
p^{(x_{1:t})} = \eta^{(x_{1:t})} M
$$

**关键可辨识性设计**：矩阵 $M$ 一般**不可右逆**（例如当隐状态数 $m > n$ 词元数时）。对于经典的 3 状态 3 符号过程 **Mess3**，$M$ 可逆，因此信念状态与 NTP 线性等价，任何线性探针都无法区分两者；而作者专门新设计的 **Wing**（3 状态 2 符号）、**Strata**（3 状态 2 符号）与 **Arch**（4 状态 3 符号）满足 $m > n$，使得信念空间维度严格高于 NTP 空间维度，从而可以严格检验残差流是否编码了「超出当前一步输出概率之外的隐状态信念」。

#### 2. 四类 HMM 家族与参数扫描（Sec. 3, App. D, Tables 1–2, Figs. 8–9）

依据 Dai et al. (2025) 刻画的混合率 $\lambda_2(T)$（转移矩阵 $T = \sum_x T^{(x)}$ 的第二大特征值模）与联合归一化熵 $\tilde{H}_{TM} = (H_T + H_M)/(\log m + \log n)$ 平面，作者在 LLM 收敛差距较小的**慢混合、低熵区域**为每个家族选取 10 组参数，共 40 个 HMM：

- **Mess3**（3 状态 3 符号）：$\lambda_2 \approx 0.94$（近似固定，作为纯熵扫描对照），$\tilde{H}_{TM} \in [0.27, 0.46]$；
- **Arch**（4 状态 3 符号）：$\alpha \in \{0.90, \dots, 0.99\}$，$\lambda_2 \in [0.867, 0.987]$，$\tilde{H}_{TM} \in [0.36, 0.48]$；
- **Wing**（3 状态 2 符号）：$\alpha \in \{0.90, \dots, 0.99\}, x=0.4$，$\lambda_2 \in [0.850, 0.985]$，$\tilde{H}_{TM} \in [0.18, 0.39]$；
- **Strata**（3 状态 2 符号）：$\alpha \in \{0.90, \dots, 0.99\}, t_0=0.38, t_1=0.54$，$\lambda_2 \in [0.850, 0.985]$，$\tilde{H}_{TM} \in [0.32, 0.45]$。
此外，作者形式化了$k$ **阶马尔可夫近似（**$k$**-HMM）**作为短后缀启发式基线（Eq. 11）：仅利用最近 $k$ 个词元的后缀 $x_{t-k+1:t}$ 计算信念与 NTP（$k=0$ 对应 i.i.d. 分布，$k=1$ 对应仅依赖前一个词元）。

#### 3. 三层实证框架：行为、线性探针与因果干预（Sec. 4–6, App. H–I）

- **激活提取**：在 6 个开源 LLM（Qwen3.5-9B/4B、Llama-3.1-8B、Llama-3.2-3B、Gemma-4-E4B/E2B）上输入长 $N=20{,}000$ 的空格分隔单字母序列（如 `" F Q V F Q ..."`），确保每个 HMM 符号精确对应单一 LLM 词元；每组参数跑 10 条独立序列，提取各层 MLP 之后、LayerNorm 之前的残差流激活 $h_{\ell,t} \in \mathbb{R}^d$。
- **线性探针与多维对照**：在预测收敛后的最后 5,000 个位置（$t \ge 15{,}000$）按每序列 20% 训练（1,000 词元）/ 80% 测试（4,000 词元）拟合最小二乘（OLS）线性探针（并在附录 F 验证连续切分 15,000–16,000 vs 16,000–20,000 与跨序列留出评估）。设置五套对照：（i）打乱信念目标；（ii）随机对称 Dirichlet 信念目标；（iii）跨参数迁移矩阵相关性；（iv）0-HMM 与 1-HMM 序列对 $k$-后缀全信念的解码曲线；（v）真实 NTP 与 log-NTP 线性解码信念的理论上限对照。
- **仿射嵌入与因果干预（Sec. 6.1）**：对每层每序列拟合从信念到激活的仿射嵌入 $\text{emb}_\ell: \mathbb{R}^m \to \mathbb{R}^d$，在序列末尾 $k$ 个位置分别执行：
  - **引导（Steering）**：$h_{\ell,t} \leftarrow h_{\ell,t} + \Delta_{\ell,t}$，其中 $\Delta_{\ell,t} = \text{emb}_\ell(\eta_{\text{target},t}) - \text{emb}_\ell(\eta^{(x_{1:t})})$；
  - **替换（Patching）**：$h_{\ell,t} \leftarrow \text{emb}_\ell(\eta_{\text{target},t})$。
同时区分「历史一致（past-consistent）」与「历史不一致（past-inconsistent）」两类目标信念序列，并在附录 I 专门沿发射矩阵左零空间方向 $\delta \in \text{Ker}(M^\top)$（保持 $\eta M$ 即 NTP/log-NTP 严格不变）进行引导，与等模长随机单位方向 $v$ 对比。
### 实验设计与关键结果

#### 1. 行为收敛：超越低阶马尔可夫近似（Sec. 4.2, Fig. 2）

- 在所有代表性 HMM 上，LLM 输出分布相对真实 NTP 的 KL 散度在前 5,000–10,000 个词元内快速下降并进入稳定平台期，表明上下文对生成过程结构的推断趋于收敛。
- 在收敛区（最后 5,000 词元），Qwen3.5-9B 的预测精度远优于 0-HMM 与 1-HMM，在 4 个代表参数上匹配 $k=4.2\text{--}11.0$ 阶 $k$-HMM（Fig. 2 中 Mess3 为 $k=4.2$，Wing 为 $k=5.4$）；在全部 40 组参数上，各家族中位 $k=3.4\text{--}4.7$（范围 2.2–11.0）。
- 其余 4 个中大型模型表现相当，但有效参数量最小的 **Gemma-4-E2B** 显著退化，在 6/10 的 Wing 参数与 4/10 的 Strata 参数上未能优于 1-HMM。
#### 2. 信念状态几何的高精度线性解码与严格对照（Sec. 5.2, Figs. 3–5, Table 3）

- **极高的留出解码精度**：跨 6 个 LLM 与 40 个 HMM，峰值留出 $R^2$ 落在 **0.83–0.99** 之间（通常在早中层即达到高峰并持续至深层）。在全部 240 组 LLM–HMM 组合中（Table 3），中位峰值 $R^2$ 在随机切分下为 **0.986**，连续块切分下为 **0.970**，跨独立序列评估下为 **0.976**。打乱信念与随机 Dirichlet 对照在全部层上 $R^2$ 均为负值（$-0.30$ 至 $-1.54$，Figs. 12–13）。
- **随上下文演化的几何形成**：将探针拟合于前 5,000 词元并在前 250 词元评估时（Fig. 14），恢复出的信念几何明显更模糊粗糙且 $R^2$ 显著下降（例如 Arch $\alpha=0.99$ 仅为 0.06），与模型早期行为预测不准完全呼应。
- **过程特异性（Fig. 4）**：在同一家族 10 组参数间构建「经验跨参数解码 $R^2$ 矩阵」，其与「真实信念间理论线性预测矩阵」显著相关（如 Qwen3.5-9B 在 Mess3 L31 达 $r=0.78$，Wing L10 达 $r=0.67$）。不过经验迁移 $R^2$ 系统性高于理论值，提示激活中同时混有部分家族通用的 HMM 特征。
- **超越短后缀与 NTP/log-NTP（Fig. 5）**：
  - 随着后缀长度 $k$ 从 1 增至 20，真实 HMM 序列激活对全信念的解码 $R^2$ 在较大 $k$ 时显著超越 0-HMM 与 1-HMM 序列，$k=20$ 处的差值与理论差值高度相关（Pearson $r=0.59\text{--}0.86$）。
  - 在不可逆过程 Wing 与 Strata 上，残差流对信念的解码 $R^2$ 明确超越真实 NTP 与 log-NTP 线性预测信念的上限；跨过程与模型的超额 $\Delta R^2$ 与理论不可逆余量 $1 - R^2(\text{NTP}\to\text{belief})$ 呈现极强相关（$r=0.85\text{--}1.00$，Arch 的 log-NTP 为 $0.43\text{--}0.88$）。而作为对照的 Mess3 因 $M$ 可逆，理论与经验 $\Delta R^2$ 均为零。
#### 3. 调谐透镜揭示「中间层潜预测优于最终输出」（App. H, Figs. 15–21）

- 逐层训练调谐透镜（tuned lens）预测真实 HMM NTP 时，早退预测的 KL 散度与各层信念探针误差 $1 - R^2$ 高度协变，且在多数层低于 LLM 自身最终输出的 KL。
- 更令人惊讶的是，即便是仅以 LLM 自身最终输出为监督目标、从未见过真实 HMM 的**经典调谐透镜（canonical tuned lens, App. H.3）**，其在早中层的读出分布依然比最终层更贴近真实 HMM 的 NTP。作者指出，这说明近最优贝叶斯预测在早中层就已形成，而晚期层施加的预训练自然语言先验虽然在自然文本中有益，却轻微拉偏了对合成 HMM 的概率输出。
#### 4. 因果干预：改写下游表征、操纵输出与零空间特权（Sec. 6.2, Figs. 6–7, App. I）

- **上游因果链（Fig. 6）**：在约前 1/3 层之后引导信念子空间，可在后续层用原探针高 $R^2$ 解码出目标信念隐含的 log-NTP（Gemma 类模型除外），支持「信念状态因果上游于 log-NTP」的假说；而在更早层干预则会触发**自我修复（Hydra effect）**，使网络擦除目标 log-NTP 并重新恢复原始预测。
- **输出分布操控（Fig. 7）**：在后 1/3 层对末尾 $k=10$ 个词元进行替换（patching）或引导（steering），无论目标序列与历史是否一致，干预后的输出分布对目标 NTP 的 KL 显著下降至未干预原模型的量级甚至更低，同时偏离原序列 NTP；随机信念对照则毫无转向效果。
- **NTP 不变零空间引导（App. I）**：在 Arch、Wing、Strata 上沿 $\delta \in \text{Ker}(M^\top)$ 引导（完全不改变当前步的 NTP 与 log-NTP），目标 $\delta$ 分量在后续层的解码模式显著不同于等模长随机方向 $v$，表明残差流特权性地维护着不直接体现在当前输出概率中的隐状态信息。
### 假设与局限性

1. **仅覆盖低熵、慢混合、小状态空间的精选 HMM**：全部 40 个过程仅有 3–4 个隐状态且精选自慢混合低熵区间，能否推广到高维隐状态空间、快混合或缺乏低维流形结构的任意随机过程尚未验证。此外，Table 4 坦承在部分参数下（如 Wing $\alpha \in \{0.90\text{--}0.93\}$、Strata $\alpha \in \{0.90\text{--}0.92\}$）虽有良好的 KL 收敛，却未观察到超越 1-HMM 的信念解码差距；而 4 状态高熵的 Arch 在 $\alpha=0.99$ 时连续切分 $R^2$ 由 0.88 跌至 0.64（Table 3），反映慢混合下有限序列片段探索不充分。
2. **监督线性探针的固有风险**：正如作者引用 Méloux et al. (2025) 所示，从高维残差流（$d=4{,}096$）线性回归到 2–3 维低维目标，即使不存在真实编码也可能拟合出表观结构。尽管本文配备了极严密的对照，仍未提供无监督几何发现（如流形聚类、稀疏自编码器分解）的独立验证，也不能完全排除模型编码了某组与信念高度线性相关的替代特征。
3. **因果干预的 NTP 混淆尚未彻底剥离**：因为 $p = \eta M$ 是线性映射，在 Section 6 中修改信念子空间会同步修改其中嵌套的 NTP 分量，因此无法排除输出分布的改变主要由 NTP 分量而非「纯隐状态信念」驱动。附录 I 虽然证明了零空间方向 $\delta \in \text{Ker}(M^\top)$ 被跨层特权保留，但该方向是否因果地影响**后续多步**的信念更新与未来预测，仍待实验检验。
4. **规模与模型家族阈值**：最小模型 Gemma-4-E2B 在多组参数下退化为 1-HMM，且整个 Gemma 系列未能复现 Qwen/Llama 的跨层 log-NTP 引导热图，说明上下文信念几何的涌现并非对所有预训练模型无条件成立。
### 和我的研究有什么关系

围绕我们的核心研究问题**「何时关系成为表征？（When Does a Relation Become a Representation?）」**，特别是高维冗余编码与低维几何流形共存的机制，本文提供了极为锋利的人工神经网络实证支点：

1. **与 D03、D23、D24 及 G01 的直接纵深衔接**：G01（Shalizi & Crutchfield 2001）从计算力学奠定了「最小充分统计量 = 因果态/信念状态」的理论极限；D03（Shai et al. 2024）证明了微型 Transformer 可通过梯度下降在权重中学会单一 HMM 的信念几何；D23（Shai et al. 2026）与 D24（Ehrlich et al. 2026）进一步表明多独立因子或反馈耦合系统会被分解到正交线性子空间中（维度线性而非指数增长）。而 **D25 完成了最关键的跃迁**——证明无需修改权重，单靠上下文预测压力，生产级 LLM 就能在数千词元内把观测序列中的**隐含转移关系动态编译成低维线性几何表征**。
2. **揭示「高维冗余 vs 低维规范几何共存」的纵向分层机制（联系 G06、G12–G14、G22、G23）**：G22 与 G23（Johnston & Freedman 等）从神经计算角度指出，高维非线性混合选择性与冗余表征有助于消歧和抗噪，而低维线性几何则利于泛化与线性读出。D25 展示了 Transformer 如何在**残差流的深度维度上调和这两种需求**：早中层一方面保持 4,096 维高维残差流与跨过程通用特征（体现为经验跨参数迁移 $R^2$ 高于理论值），另一方面在其中精准嵌入 2–3 维的信念单纯形（甚至保留了当前单步输出不可见、却为跨步状态追踪所必需的零空间分量 $\delta \in \text{Ker}(M^\top)$）；到晚期层，通用语言先验的冗余维度再次压过合成过程的局部最优几何（Canonical Tuned Lens 证据）。
3. **与生物脑 B04、B14、B15 的跨系统对照**：在生物脑中，B04（Tolman-Eichenbaum Machine）提出海马-内嗅系统通过因子化结构记忆实现关系泛化；B14（Pan et al. 2026）用人类海马体超声调控因果证明了海马体对潜在关系结构的表征；B15（Liang et al. 2026）则进一步发现海马体采用高维并行编码实现个体区分，而 vmPFC 与 PPC/V1 分别承担高维线性组合与低维响应对齐空间组合。D25 证明，在缺乏显式脑区解剖分工的纯自回归 Transformer 中，**纯粹的下一词元预测目标 + 足够长的上下文**同样足以在线涌现出既包含高维冗余背景、又嵌套低维因果几何的层级表征。
### 延伸思考

- **【原论文结论】**在慢混合、低熵的 40 个 HMM 上，生产级 LLM 在上下文预测收敛后（约 5,000–10,000 词元）于残差流早中层形成线性可解码（$R^2=0.83\text{--}0.99$）且因果可控的信念状态几何；经典调谐透镜显示中间层潜预测优于最终输出；零空间方向 $\delta \in \text{Ker}(M^\top)$ 在跨层传递中享有特权。
- **【延伸推测 1】从「关系统计」到「几何表征」的相变阈值**：D25 展示前 250 词元几何尚粗糙、5,000–10,000 词元后清晰成形。这提示我们可以把「上下文长度 $t$」视为类似于训练步数的控制参量，定量追踪残差流内禀维度（participation ratio / 局域秩）与信念探针 $R^2$ 随 $t$ 的演化——关系究竟是平滑地凝聚为低维单纯形，还是在完成过程识别（第一层贝叶斯推断）的瞬间发生类似 grokking 的几何相变？
- **【延伸推测 2】多步反事实干预检验零空间** $\delta$ **的真正因果价值**：为彻底解答作者留下的开放问题（$\delta \in \text{Ker}(M^\top)$ 是否真正影响未来预测），可在位置 $t$ 沿 $\delta$ 方向实施单步引导，然后继续喂入 1–3 个后续观测词元 $x_{t+1}, x_{t+2}$，检验在 $t+2$ 步的 NTP 是否按 $\eta_{\text{target}} T^{(x_{t+1})} M$ 发生预期偏移。若成立，将给出「模型真正用低维隐状态几何执行贝叶斯动力学更新，而非仅缓存单步输出分布」的铁证。
- **【延伸推测 3】与组合/因子化过程的结合**：结合 D23 与 D24，若将两个独立或弱耦合的 HMM 交错输入生产级 LLM 的上下文，LLM 是否会自动在残差流中在线劈出两个近似正交的信念单纯形子空间？这直接连接了「上下文表征涌现」与「结构因子化（factorization）」两大核心议题。
### 阅读指引

- **快速抓主线（15 分钟）**：先读 Abstract 与 Section 1（重点看 Fig. 1 的双层贝叶斯推断框架），再看 Section 5.2（Fig. 3 与 Fig. 5 右图，理解为何必须设计不可逆发射矩阵 Wing/Strata）与 Section 6.2（Figs. 6–7 的因果干预结果）。
- **深度抠方法与严谨性（45 分钟）**：细读 Section 2.1–2.3（Eqs. 1–5）、Appendix D（40 个 HMM 的精确转移矩阵 Eqs. 6–9 与熵-混合率平面 Fig. 9）、Appendix F（Table 3 连续切分与跨序列稳健性）、Appendix H.3（Canonical Tuned Lens 为何中间层优于最终层）以及 Appendix I（零空间 $\delta \in \text{Ker}(M^\top)$ 引导设计）。
- **避坑提示**：注意区分 Mess3（发射矩阵可逆，信念与 NTP 线性等价，仅作对照）与 Wing/Strata/Arch（发射矩阵不可逆，真正检验超出 NTP 的信念几何）；同时留意 Gemma-4-E2B 的规模退化与 Table 4 中的例外参数。
### 中英术语表

| 英文术语 | 中文译名 | 本文中的具体含义 |
|---|---|---|
| Belief state | 信念状态 | 给定已观测符号历史 $x_{1:t}$，隐马尔可夫模型隐状态的贝叶斯后验概率分布 $\eta^{(x_{1:t})}$ |
| Belief state geometry | 信念状态几何 | 所有有限长度观测序列可达的信念状态在概率单纯形 $\Delta^{m-1}$ 上构成的几何流形 |
| Computational mechanics | 计算力学 | 以因果态与信念状态刻画随机过程最优预测与最小充分表示的理论框架（Shalizi & Crutchfield, 2001） |
| Next-token probability (NTP) | 下一词元概率分布 | 给定上下文后下一个符号的条件概率向量 $p^{(x_{1:t})} = \eta^{(x_{1:t})} M$ |
| Markov order-$k$ approximation ($k$-HMM) | $k$ 阶马尔可夫近似 | 仅条件化于最近 $k$ 个词元后缀的 HMM 预测基线 |
| Residual stream | 残差流 | 解码器 Transformer 各层之间累积传递的隐藏激活通道 $h_{\ell,t} \in \mathbb{R}^d$ |
| Steering / Patching | 激活引导 / 激活替换 | 分别通过在残差流上加减目标信念差分向量 $\Delta_{\ell,t}$，或直接覆写为目标信念嵌入 $\text{emb}_\ell(\eta_{\text{target},t})$ 的因果干预方法 |
| Self-repair (Hydra effect) | 自我修复（九头蛇效应） | 在早期层干预信念状态后，后续层电路自动擦除注入表征并恢复原始预测的现象 |
| Canonical tuned lens | 经典调谐透镜 | 仅以模型自身最终输出分布为监督训练的逐层仿射早退读出器，用于探测中间层潜预测 |
| NTP-preserving nullspace ($\text{Ker}(M^\top)$) | 保持 NTP 不变的零空间 | 发射矩阵左零空间中的信念扰动方向 $\delta$，满足 $\delta M = 0$，改变隐状态信念却不改变当前单步发射概率 |
