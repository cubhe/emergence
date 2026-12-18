# G25｜Chen et al. 2026｜Mechanistic Data Attribution: Tracing the Training Origins of Interpretable LLM Units｜机制性数据归因：追溯大语言模型可解释单元的训练数据起源

> Notion 原页：https://www.notion.so/43a51f3253a9815da8e5fdbb582e54d4

> 🧭 **核心问题：**大语言模型内部的可解释功能单元（如感应头、前序 token 头与 SAE 特征）究竟由预训练语料中的哪些具体样本因果驱动？能否通过干预少量高影响力样本来精准调控电路涌现与上下文学习能力？
> *Core Question: Which specific pre-training samples causally drive the emergence of interpretable LLM units (such as induction heads, previous-token heads, and SAE features), and can targeted interventions on a small fraction of high-influence samples steer circuit formation and in-context learning?*

### 基本信息

- **英文标题**：Mechanistic Data Attribution: Tracing the Training Origins of Interpretable LLM Units
- **中文标题**：机制性数据归因：追溯大语言模型可解释单元的训练数据起源
- **作者**：Jianhui Chen*, Yuzhang Luo*, Liangming Pan（北京大学、北京智源人工智能研究院 BAAI）
- **年份**：2026
- **会议或期刊**：ICML 2026 (Oral), Proceedings of Machine Learning Research (PMLR), Vol. 306
- **发表状态**：已正式发表（ICML 2026 Oral）
- **DOI / arXiv**：`arXiv:2601.21996`（v2: 2026-06-07）｜PMLR v306 (`chen26cv`)
- **原文链接**：[PMLR v306 官方页面](https://proceedings.mlr.press/v306/chen26cv.html) ｜ [arXiv 2601.21996](https://arxiv.org/abs/2601.21996)
- **代码 / 项目主页**：论文首页标注仓库名 `Mechanistic-Data-Attribution`（正文未打印完整 URL）
- **学术报告录像**：[SlidesLive ICML 2026 Oral 报告录像](https://slideslive.com/39083626/mechanistic-data-attribution-tracing-the-training-origins-of-interpretable-llm-units)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF（ICML 2026 PMLR v306 正式版，33 页）生成；已附双语精读 PDF 与原版 PDF。
> 📎 *pdf: `G25-chen-2026-mechanistic-data-attribution-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>原文 PDF · Original Paper (PMLR v306, 33 pp.)</b></summary>

> 📎 *pdf: `G25-chen-2026-mechanistic-data-attribution.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question (§1–§2, pp. 1–3)

**中文：**
现有机制可解释性（Mechanistic Interpretability, MI）大多停留在“静态解剖”阶段：我们知道模型推理时存在感应头（induction heads）、前序 token 头（previous-token heads）或稀疏自编码器（SAE）单义特征，却几乎无法回答这些内部机制在预训练语料中的因果起源。另一方面，传统训练数据归因（TDA）通常只把训练样本归因到全局验证损失或宏观输出概率，缺乏对特定内部功能单元的细粒度分辨率。

本文提出**机制性数据归因（Mechanistic Data Attribution, MDA）**，将研究范式从“这个电路存在”推进到“哪些具体数据分布导致了这个电路的形成”。核心要回答三个问题：（1）如何可扩展地计算单个训练样本对特定功能单元的因果贡献？（2）识别出的高影响力样本在反事实重训中是否真正具备必要性与充分性？（3）这种数据级干预能否为“感应头驱动上下文学习（ICL）”的假说提供直接的训练期因果证据？

**English:**
Most existing Mechanistic Interpretability (MI) research remains static: we can reverse-engineer what circuits—such as induction heads, previous-token heads, or monosemantic SAE features—compute at inference time, yet their causal origins in the pre-training corpus remain elusive. Conversely, traditional Training Data Attribution (TDA) attributes samples only to global validation loss or macro-level outputs, lacking component-level granularity.

This paper introduces **Mechanistic Data Attribution (MDA)**, shifting the lens from "this circuit exists" to "which specific training data caused this circuit to form." It tackles three core questions: (1) How can we scalably quantify the influence of individual training samples on a specific interpretable unit? (2) Are the identified high-influence samples causally necessary and sufficient under counterfactual retraining? (3) Can such data-level interventions provide direct training-time causal evidence for the functional link between induction heads and in-context learning (ICL)?

#### 02. 核心方法 / Method (§3, App. A–D, pp. 3–4, 13–20)

**中文：**
MDA 框架由三元组 $(\mu, \pi, f_{\text{probe}})$ 形式化，分三阶段运行（图 1，算法 1）：

1. **阶段一（定位可解释单元）**：用监控指标 $\mu$（如感应头的前缀匹配得分）追踪相变并锁定关键发育窗口 $[t_{\text{start}}, t_{\text{end}}]$（从噪声底 $\approx 0.1$ 跃升至 $0.4\text{--}0.5$）；用子空间投影 $\pi$ 隔离该单元的参数子空间 $\theta_{\text{sub}} \subseteq \theta$；设计可微探针函数 $f_{\text{probe}}(\theta, D_{\text{probe}})$ 度量单元功能（对前序 token 头取随机序列上 $t-1$ 位置的平均注意力质量，子空间为联合拼接 $\theta_{QK} = \mathrm{vec}([W_Q; W_K])$；对感应头取合成重复序列上目标拷贝 token 的直接 logit 贡献，并将参数分块为 $\theta_{QK}$、$\theta_V$、$\theta_O$ 三块相加）。
2. **阶段二（单元级影响函数计算）**：将标准影响函数中的测试损失替换为 $f_{\text{probe}}$，并仅在 $\theta_{\text{sub}}$ 上用 EK-FAC 估计逆 Hessian，得到 $I_{\text{MDA}}(z_{\text{train}}, D_{\text{probe}}) = -\nabla_{\theta_{\text{sub}}} L(z_{\text{train}})^\top \hat{H}_{\theta_{\text{sub}}}^{-1} \nabla_{\theta_{\text{sub}}} f_{\text{probe}}(\theta, D_{\text{probe}})$（式 2）。关键技术创新在于对 $W_Q$ 与 $W_K$ 做拼接联合 EK-FAC（共享输入协方差 $A$，联合梯度协方差 $S$ 保留交叉项 $\mathbb{E}[g_Q g_K^\top]$），既避免直接乘积 $W_Q^\top W_K$ 破坏线性层假设，又保留了 Q-K 耦合曲率。
3. **阶段三（信息几何解释与因果干预）**：附录 B 证明 $I_{\text{MDA}}$ 等价于统计流形（Fisher 信息度量 $G$）上探针自然梯度与样本损失自然梯度的负黎曼内积 $-\langle \tilde{\nabla} f, \tilde{\nabla} L(z) \rangle_G$（命题 2），且在 QK 块中呈现 query 侧与 key 侧残差的秩-1 外积对齐结构（命题 1）。随后在 $[t_{\text{start}}, t_{\text{end}}]$ 内对 top-$K$（$\le 10\%$）高影响力样本执行反事实重训：屏蔽其梯度（数据删除）或复制插入（数据扩增），以检验必要性与充分性。
**English:**
MDA is formalized by a three-tuple $(\mu, \pi, f_{\text{probe}})$ and operates in three stages (Fig. 1, Alg. 1):

1. **Stage 1 (Localizing Interpretable Units)**: A monitoring metric $\mu$ (e.g., prefix-matching score for induction heads) tracks the phase transition and isolates a critical developmental window $[t_{\text{start}}, t_{\text{end}}]$ (where the score rises sharply from $\approx 0.1$ to $0.4\text{--}0.5$). A projection $\pi$ isolates the unit's parameter subspace $\theta_{\text{sub}} \subseteq \theta$, and a differentiable probe $f_{\text{probe}}(\theta, D_{\text{probe}})$ quantifies its function (for previous-token heads: mean attention mass on position $t-1$ over random sequences in the joint $\theta_{QK} = \mathrm{vec}([W_Q; W_K])$ subspace; for induction heads: direct logit contribution to copy targets on synthetic repeated sequences, decomposed block-wise into $I_{QK} + I_V + I_O$).
2. **Stage 2 (Unit-Specific Influence Calculation)**: Replacing validation loss with $f_{\text{probe}}$ and restricting EK-FAC inverse-Hessian estimation to $\theta_{\text{sub}}$ yields $I_{\text{MDA}}(z_{\text{train}}, D_{\text{probe}}) = -\nabla_{\theta_{\text{sub}}} L(z_{\text{train}})^\top \hat{H}_{\theta_{\text{sub}}}^{-1} \nabla_{\theta_{\text{sub}}} f_{\text{probe}}(\theta, D_{\text{probe}})$ (Eq. 2). A key methodological innovation is joint EK-FAC over concatenated $W_{\text{joint}} = [W_Q; W_K]$: sharing input covariance $A$ while retaining off-diagonal cross-covariance $\mathbb{E}[g_Q g_K^\top]$ in $S$, preserving linearity for K-FAC while capturing Q-K coupling.
3. **Stage 3 (Information-Geometric View & Causal Validation)**: Appendix B proves that $I_{\text{MDA}}$ is the negative Riemannian inner product $-\langle \tilde{\nabla} f, \tilde{\nabla} L(z) \rangle_G$ of natural gradients under the Fisher Information metric (Prop. 2), with a rank-1 query-key outer-product structure in $\theta_{QK}$ (Prop. 1). Counterfactual retraining within $[t_{\text{start}}, t_{\text{end}}]$—gradient masking (deletion) or duplication (augmentation) of $\le 10\%$ top-ranked samples—validates necessity and sufficiency.
#### 03. 关键证据 / Key Evidence (§4–§5, App. E–G, pp. 4–7, 20–26)

**中文：**

1. **跨尺度双向因果验证（图 2，表 4–5）**：在从零重训的 Pythia-14M/31M/70M/160M 上，对感应头（L3H3, L4H3, L4H3, L5H10）与前序 token 头（L2H2, L3H0, L3H3, L4H10）分别删除或扩增 $\le 10\%$（70k–120k / 716k–1.23M）的 MDA 高影响力样本：删除持续压制或推迟涌现，扩增显著提前相变，而同等规模的随机删增几乎无效应。消融 logit 贡献 $\Delta_h$（图 11）与注意力指标排序完全一致。
2. **排除平凡重复与种子噪声（附录 G，图 9–10）**：跨 3 个随机种子的 Top-100k 重叠率达 0.899–0.907（Spearman $\rho = 0.895\text{--}0.911$）；完整 QKVO logit 探针显著优于仅看 QK 前缀匹配的探针，也显著优于严格匹配了相同 bigram/trigram 重复率、熵与领域的“受控随机基线”（Controlled Random）。
3. **幂律分布与高重复结构催化剂（表 1，图 4a，图 13）**：所有尺度下影响力得分均服从幂律分布（指数接近 3），前 10% 样本贡献高达 50% 的累计正影响力，且总正影响力显著大于总负影响力（附录 J）。高影响力样本集中体现为长程重复结构，包括 XML/Base64、代码、LaTeX、数据库记录甚至看似无意义的重复串 `AczgAczg...`（表 1、表 7–8）。
4. **感应头与 ICL 的训练期因果耦合（图 5）**：在 WikiText-2 上以 $\text{ICL Score} = L_{500} - \mathrm{mean}(L_{0:50})$ 评测，针对感应头的数据删除同步削弱 ICL，数据扩增同步提升 ICL，为“感应头是 ICL 基础机制”提供了直接的训练期因果证据。
**English:**

1. **Bidirectional Causal Validation Across Scales (Fig. 2, Tables 4–5)**: On Pythia-14M, 31M, 70M, and 160M trained from scratch, deleting or augmenting $\le 10\%$ (70k–120k out of 716k–1.23M) MDA top-ranked samples for induction heads (L3H3, L4H3, L4H3, L5H10) and previous-token heads (L2H2, L3H0, L3H3, L4H10) reliably suppresses/delays or accelerates emergence, whereas random interventions have negligible effect. Zero-ablation logit contribution $\Delta_h$ (Fig. 11) matches the attention-score ordering.
2. **Ruling Out Trivial N-gram Heuristics & Seed Noise (App. G, Figs. 9–10)**: Top-100k overlap across 3 seeds is 0.899–0.907 (Spearman $\rho = 0.895\text{--}0.911$). The full-head QKVO logit probe outperforms both a QK-only prefix-matching probe and a Controlled Random baseline matched on bigram/trigram repetition, entropy, and domain.
3. **Power-Law Influence & Repetitive Structural Catalysts (Table 1, Fig. 4a, Fig. 13)**: Across all scales, influence scores follow a power law (exponent $\approx 3$), with the top 10% of samples contributing up to 50% of cumulative positive influence and net positive drive dominating negative opponents (App. J). Top samples feature long-range repetitive motifs—XML/Base64, code, LaTeX, database rows, and even seemingly meaningless strings like `AczgAczg...` (Tables 1, 7–8).
4. **Training-Time Causal Link to ICL (Fig. 5)**: Measuring global ICL via $\text{ICL Score} = L_{500} - \mathrm{mean}(L_{0:50})$ on WikiText-2, induction-head-targeted deletion degrades ICL while augmentation boosts it concurrently, supplying direct training-time causal evidence for the induction-head–ICL link.
#### 04. 进一步发现 / Further Findings (§4.3, §5.2–§6, App. F, L, pp. 5–9, 22–24, 30–31)

**中文：**

1. **跨头迁移与“抽象机制 vs 具体单元”分离（图 4b/e，图 7–8）**：Pythia-14M 中三个感应头的高影响力样本高度重叠，而与非感应头重叠极低（块对角结构）；用单个感应头（如 L3H3）选出的 Top-100k 样本在所有感应头上的投影得分比非感应头高约一个数量级，且干预能跨头生效。但在更大模型（160M）中出现**动态电路重组**（附录 F.2.2）：某些感应头在干预下得分骤降 0.26 并将功能“交接”给其他冗余头。
2. **时间均匀性与稳态累积相变（图 4c/d，附录 J.2）**：尽管感应头得分呈现陡峭相变，高影响力样本在训练步中却高度均匀分布，不存在“突发关键批次”。用早期（1000–1100）、中期（1300–1400）或晚期（1900–2000）的高影响力样本替换相变窗（1400–1500）样本均同样有效（超随机基线 $3\sigma$）；甚至随机屏蔽窗内 95% 样本，感应头仍缓慢增长。这说明相变源于**稳定数据压力的累积阈值**，高影响力样本只是提高了信号密度、缩短了累积时间。
3. **跨尺度可扩展性与自动化机制数据扩增（表 2，图 3、6、14–15）**：MDA 追踪耗时随参数量呈亚线性增长（$y \propto x^{0.57}, R^2 = 0.9640$，A100 上 Pythia-14M 需 11.6 GPU 小时，OLMo-2-1B 需 80 小时，OLMo-2-7B 需 384 小时；表 6）。在 OLMo-2-1B/7B 上，高影响力重复模式从字面重复演进为更抽象的模板、表格与标记结构（图 14）；初步 SAE 扩展也成功召回 LaTeX（Feature 9500）与换行格式（Feature 31939）样本（图 15）。基于 14M 代理模型提取的约 900 个结构模板并由 DeepSeek-V3 生成 Python 合成脚本，在 14M/31M/70M/160M 上分别将感应头得分提升 +12.3%、+10.8%、+15.8%、+9.84%（甚至超过 160M 自身提取模板的 +2.56%），且在 WikiText-103 与 PopQA 上无明显通用能力退化（图 6a）。小样本（$N \le 50\text{k}$）合成数据因果密度更高，大样本（$N = 100\text{k}$）自然数据因词汇多样性更优而反超；自然数据“分散插入”稳定优于“集中爆发插入”（图 6b）。
**English:**

1. **Cross-Head Transfer & Abstract Mechanism vs. Concrete Unit (Figs. 4b/e, 7–8)**: Top samples overlap strongly across induction heads in Pythia-14M but minimally with non-induction heads (block-diagonal pattern). Top-100k samples from L3H3 score an order of magnitude higher on all induction heads than on non-induction heads and transfer causally across heads. In Pythia-160M, however, **dynamic circuit reconfiguration** emerges (App. F.2.2): some heads drop by 0.26 and hand off their role to redundant heads.
2. **Temporal Uniformity & Steady-Accumulation Phase Transition (Figs. 4c/d, App. J.2)**: Despite the sharp phase transition in head scores, influential samples are uniformly distributed across training steps. Replacing window samples (steps 1400–1500) with high-influence samples from early (1000–1100), mid (1300–1400), or late (1900–2000) stages works equally well ($>3\sigma$ above random); even masking 95% of samples still permits non-trivial growth. Thus, emergence follows a **steady-accumulation threshold model**, with catalysts accelerating signal accumulation.
3. **Scalability & Automated Mechanistic Data Augmentation (Table 2, Figs. 3, 6, 14–15)**: MDA tracing scales sub-linearly with model size ($y \propto x^{0.57}, R^2 = 0.9640$: 11.6 A100 GPU-hours for Pythia-14M, 80h for OLMo-2-1B, 384h for OLMo-2-7B; Table 6). On OLMo-2-1B/7B, top samples shift toward more abstract structural recurrence (templates, tables, markup; Fig. 14), and preliminary Pythia-70M SAE tracing retrieves LaTeX (Feature 9500) and newline formatting (Feature 31939) samples (Fig. 15). Distilling ~900 JSON templates from Pythia-14M via DeepSeek-V3 into Python generators boosts induction scores across 14M/31M/70M/160M by +12.3%, +10.8%, +15.8%, and +9.84% (surpassing 160M's own +2.56%), without degrading WikiText-103 or PopQA (Fig. 6a). Synthetic data wins at $N \le 50\text{k}$ (higher causal density), natural data overtakes at $N = 100\text{k}$ (diversity exhaustion of synthetic templates), and dispersed insertion beats burst insertion for natural data (Fig. 6b).
#### 05. 假设与局限 / Assumptions and Limitations (§4.3, §6.4, §7, App. A, F, I)

**中文：**

1. **直接局部归因假设（忽视上游级联）**：式 (2) 仅计算训练样本对目标单元子空间 $\theta_{\text{sub}}$ 的直接一阶影响，未解耦经由上游节点（例如前序 token 头 $\to$ 感应头）传播的间接级联效应（§7）。
2. **局部凸性与分块对角 Hessian 近似**：影响函数推导依赖 $\hat{\theta}$ 附近的局部二阶泰勒展开与 $H \approx G$ 近似，且对感应头假设 $\theta_{QK}$、$\theta_V$、$\theta_O$ 之间块对角独立（附录 A.3），在快速相变的非平稳优化阶段可能存在高阶误差。
3. **因果重训规模与窗口受限**：由于反事实重训成本高昂，因果干预验证仅止步于 Pythia-160M 且局限在预设的局部相变窗口 $[t_{\text{start}}, t_{\text{end}}]$ 内；OLMo-2-1B/7B 与 Pythia-70M SAE 仅做了定性样例展示，尚未完成因果重训验证（§4.3、附录 E.5、L.3）。
4. **潜在混杂因子与大尺度电路重组**：尽管针对感应头的数据干预同步改变了 ICL，作者坦承仍可能存在通过共享高重复数据同时影响其他机制的潜在混杂因子（§5.4）；此外，Pythia-160M 中的跨头补偿与功能交接机制，以及合成数据在分散/集中插入模式上的尺度分化现象，均留待未来研究（§6.4、附录 F.2.2）。
**English:**

1. **Direct Localized Attribution (Ignoring Upstream Cascades)**: Eq. (2) captures only direct first-order influence on $\theta_{\text{sub}}$, without disentangling indirect effects propagated through upstream nodes such as previous-token heads feeding into induction heads (§7).
2. **Local Convexity & Block-Diagonal Curvature Approximations**: The IF derivation assumes local second-order Taylor validity and $H \approx G$, plus block-diagonal independence among $\theta_{QK}$, $\theta_V$, and $\theta_O$ (App. A.3), which may incur higher-order errors during non-stationary phase transitions.
3. **Scale & Window Scope of Causal Retraining**: Full counterfactual retraining is restricted to Pythia $\le 160\text{M}$ and localized within $[t_{\text{start}}, t_{\text{end}}]$. OLMo-2-1B/7B and Pythia-70M SAE extensions are qualitative only without interventional retraining (§4.3, App. E.5, L.3).
4. **Potential Confounders & Multi-Head Reconfiguration**: While induction-head interventions co-modulate ICL, latent confounders sharing the same repetitive data catalysts cannot be completely ruled out (§5.4). Multi-head handoffs in 160M and scale-dependent synthetic insertion schedules remain open (§6.4, App. F.2.2).
#### 06. 延伸解读 / Research Commentary

**中文：**
G25 与我们围绕“关系何时变成表征（When Does a Relation Become a Representation?）”的核心梯度机制 $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ 高度同构：附录 B 命题 2 明确把 MDA 得分写成统计流形上的自然梯度内积 $-\langle\tilde{\nabla} f_{\text{probe}}, \tilde{\nabla} L(z)\rangle_G$。换言之，一篇看似“垃圾”的 XML/Base64 或重复代码样本之所以能催化感应头，正是因为它在 $\theta_{QK}$ 与 $\theta_{VO}$ 子空间上的白化梯度与“跨位置拷贝关系”的探针梯度高度对齐（秩-1 外积对齐，命题 1）。

更深一层看，G25 的“时间均匀性 + 稳态累积相变”与 G26（Shared Gradient Discovery）形成了绝妙互补：G25 从数据侧证明高影响力催化样本始终均匀存在，只是通过持续的净正梯度压力（附录 J.1）把参数推过临界点；而 G26 从梯度侧观察到训练过程中样本间梯度余弦对齐的突变。两者合在一起提示：关系（如 `AB...A -> B` 的长程拷贝结构）之所以内化为可复用表征/电路，既需要语料中存在足够高密度的共享梯度对齐样本，也需要跨步的稳定累积压过竞争性梯度的噪声。此外，14M 代理模型提取的结构模板竟然比 160M 自身提取的更能加速 160M 的感应头（+9.84% vs +2.56%），暗示在复杂关系表征涌现中，小模型可能是更纯净的“低阶关系催化剂探测器”。

**English:**
G25 is mathematically isomorphic to our core gradient-alignment lens $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ for "When Does a Relation Become a Representation?": Prop. 2 explicitly expresses MDA as the Riemannian natural-gradient inner product $-\langle\tilde{\nabla} f_{\text{probe}}, \tilde{\nabla} L(z)\rangle_G$. Seemingly "noisy" XML/Base64 or repetitive code samples catalyze induction heads precisely because their whitened gradients in $\theta_{QK}$ and $\theta_{VO}$ align with the rank-1 query-key outer product of the copying relation (Prop. 1).

Furthermore, G25's "temporal uniformity + steady accumulation" complements G26 (Shared Gradient Discovery): G25 shows from the data side that catalytic samples are uniformly distributed and exert a persistent net-positive gradient pressure (App. J.1) until a threshold triggers the phase transition, while G26 observes sudden gradient alignment across examples on the optimization side. Together, they suggest that a relation becomes an internalized representation/circuit when shared-gradient alignment across structurally recurrent samples accumulates past a critical threshold over competing gradients. Notably, 14M-mined templates outperforming 160M-mined templates on 160M (+9.84% vs. +2.56%) hints that smaller proxy models may act as cleaner detectors of fundamental relational catalysts.

</details>

### 一句话结论

本文提出机制性数据归因框架 MDA，利用限制在特定功能单元参数子空间上的 EK-FAC 影响函数，首次在真实预训练语料上将感应头、前序 token 头等可解释单元因果追溯至具体训练样本；反事实重训证明删增 $\le 10\%$ 的高影响力样本即可双向调控电路与上下文学习（ICL）的同步涌现，并揭示高重复结构文本（XML/LaTeX/代码等）是跨尺度通用的机制催化剂。

### 这篇论文在回答什么问题

过去几年，机制可解释性（MI）与训练数据归因（TDA）像是两条平行线：MI 能把训练好的模型拆解为感应头、前序 token 头、知识神经元或 SAE 单义特征，却几乎停留在**静态后验解剖**，无法解释这些内部电路为何以及如何从海量非结构化预训练语料中长出来；TDA（如影响函数）虽能追溯训练样本对最终验证损失的贡献，却把模型当作黑盒，无法定位到具体内部机制。

本文试图打通这两条线，回答三个递进问题：

1. **可归因性**：能否设计一种可扩展到十亿参数级别的影响函数变体，把单个预训练样本精确归因到某一个注意力头或 SAE 特征的功能形成？
2. **因果有效性**：算出来的“高影响力样本”究竟只是统计相关（例如高损失样本或简单 n-gram 重复），还是在重训时真正决定电路涌现速度的因果杠杆？
3. **发育动力学与工程可控性**：感应头的陡峭相变是由训练中途突然出现的一批特殊样本触发的，还是由均匀分布的数据压力累积触发的？能否把这种归因变成“前验”的合成数据扩增流水线，跨尺度加速电路收敛？
### 核心想法与数学方法

#### 1. MDA 三元组与单元级影响函数（§3.2，附录 A）

作者将 MDA 形式化为三元组 $(\mu, \pi, f_{\text{probe}})$：

- **监控指标** $\mu$：用于全训练轨迹扫描，锁定机制发生相变的关键发育窗口 $[t_{\text{start}}, t_{\text{end}}]$（附录 C 中对感应头定义为跨重复块偏移对角注意力得分 $s_{\text{ind}}^{(\ell,h)}(\theta)$ 从噪声底 $\approx 0.1$ 攀升至 $0.4\text{--}0.5$ 的区间）。
- **子空间投影** $\pi$：仅保留目标单元的参数子空间 $\theta_{\text{sub}} \subseteq \theta$，过滤掉模型其余参数的曲率噪声。
- **机制探针** $f_{\text{probe}}(\theta, D_{\text{probe}})$：在合成探针集 $D_{\text{probe}}$ 上可微地度量目标单元的功能强度。
在 $\theta_{\text{sub}}$ 内对经典影响函数做一阶泰勒展开（附录 A.1），得到单元级影响得分（式 2）：

$$
I_{\text{MDA}}(z_{\text{train}}, D_{\text{probe}}) = -\nabla_{\theta_{\text{sub}}} L(z_{\text{train}})^\top \hat{H}_{\theta_{\text{sub}}}^{-1} \nabla_{\theta_{\text{sub}}} f_{\text{probe}}(\theta, D_{\text{probe}})
$$

#### 2. 联合 Q-K 子空间 EK-FAC 近似（附录 A.2–A.3）

对注意力机制而言，$W_Q$ 与 $W_K$ 通过双线性内积 $Q K^\top / \sqrt{d_k}$ 强耦合。如果按常规 K-FAC 把 $W_Q$ 和 $W_K$ 当作独立块，会强制令交叉二阶导 $\frac{\partial^2 L}{\partial W_Q \partial W_K} = 0$；如果直接构造有效乘积矩阵 $W_{\text{eff}} = W_Q^\top W_K$，又会使其关于可训练参数变为二次函数，破坏 K-FAC 依赖线性层 $y=Wx$ 的前提。

作者的巧妙折中是**拼接联合子空间** $W_{\text{joint}} = [W_Q; W_K] \in \mathbb{R}^{(d_q + d_k) \times d_{\text{model}}}$：

- 共享同一份残差流输入协方差 $A = \mathbb{E}[x x^\top]$；
- 在拼接输出梯度 $g_{\text{joint}} = [g_Q; g_K]$ 上计算联合梯度协方差 $S = \mathbb{E}[g_{\text{joint}} g_{\text{joint}}^\top]$，其非对角块 $\mathbb{E}[g_Q g_K^\top]$ 显式保留了 Q-K 交互曲率；
- 再用 EK-FAC 在 Kronecker 特征基 $(U_A \otimes U_S)$ 上通过蒙特卡洛采样校正对角特征值 $\Lambda$：$\hat{H}_{\text{EK-FAC}} = (U_A \otimes U_S)\Lambda(U_A \otimes U_S)^\top$（式 14）。
具体实例化到两类注意力头（表 3，附录 A.3）：

- **前序 token 头**：$\theta_{\text{prev}} = \mathrm{vec}([W_Q; W_K])$，探针 $f_{\text{prev}}$ 为随机序列上注意力落到 $t-1$ 位置的平均概率（式 15）。
- **感应头**：在随机重复序列上，对每个查询位置 $t$ 找到最近一次相同 token 出现位置 $\rho(t) = \max\{r < t : x_r = x_t\}$ 及拷贝目标 $y_t = x_{\rho(t)+1}$，定义 $f_{\text{ind}}$ 为目标头输出 $r_t^{(\ell,h)}$ 对解嵌入向量 $W_U[:, y_t]$ 的直接 logit 贡献；参数空间分解为三个正交块，总影响力为 $I_{\text{ind}}(z) = I_{QK}(z) + I_V(z) + I_O(z)$（式 18）。
#### 3. 信息几何与秩-1 梯度结构（附录 B）

附录 B 给出了两个干净的理论命题：

- **命题 1（感应头梯度的秩-1 外积结构）**：在单头近似下，$\nabla_{W_Q} f_{\text{ind}} = \frac{1}{\sqrt{d_k}} W_K (x_{j^*} - \mathbb{E}_{j \sim \alpha_t}[x_j]) x_t^\top$（式 27），表明 QK 块探针梯度具有查询向量 $x_t$ 与关键位置残差 $(x_{j^*} - \mathbb{E}[x_j])$ 的秩-1 外积形式；因此高分样本正是那些损失梯度白化后与这类长程 token 对应关系外积对齐的样本。
- **命题 2（黎曼投影解释）**：在 $H \approx G$（Fisher 信息矩阵）近似下，MDA 影响力等价于概率分布统计流形上的自然梯度负内积（式 37）：
$$
I(z) \approx -\langle \tilde{\nabla} f, \tilde{\nabla} L(z) \rangle_G, \quad \tilde{\nabla} = G(\theta)^{-1}\nabla
$$

### 实验设计与关键结果

#### 1. 双向反事实重训验证因果性（§4，图 2，表 4–5）

作者按 Pythia 官方配置从零重训 14M、31M、70M、160M 四个规模，并在关键窗口高频保存检查点（共消耗约 800 A100 GPU 小时）。在窗口内扫描全部 71.6 万–122.9 万条训练样本（不做下采样），选取 Top-$K$（占窗口样本 $\le 10\%$）执行两类干预：

- **数据删除（必要性）**：在窗口内屏蔽高影响力样本的梯度；
- **数据扩增（充分性）**：在指定插入步（如 14M 在第 900 步）复制插入高影响力样本。
结果显示（图 2），在全部 4 个尺度与 2 类注意力头上，MDA 删除一致压制或延迟相变，MDA 扩增一致加速相变，而同等数量的随机删除/扩增几乎与基线重合。附录 G.3 进一步用零消融 logit 贡献 $\Delta_h = \ell_{\text{clean}}(C|x) - \ell_{\text{ablated}}(C|x, h \leftarrow 0)$ 检验（图 11），其曲线排序与前缀匹配得分完全一致。

#### 2. 严格鲁棒性与对照检验（附录 G，图 9–10）

- **跨种子稳定性（图 9）**：3 个随机种子的 Top-100k 样本重叠率为 0.899–0.907，Spearman 秩相关 $\rho = 0.895\text{--}0.911$。
- **探针与受控随机基线（图 10）**：仅用 QK 前缀匹配探针的归因效果明显弱于完整 QKVO logit 探针，说明 $W_V, W_O$ 的内容写入通路对识别真正驱动感应机制的样本至关重要；更关键的是，即使构造与 MDA 样本具有完全相同 bigram/trigram 重复率、熵与领域的“受控随机基线”，MDA 依然取得最强加速效果，排除“仅仅找出了普通 n-gram 重复”的质疑。
#### 3. 机制性洞察：催化剂、跨头迁移、稳态累积与 ICL 耦合（§5，图 4–5）

- **幂律集中与重复催化剂（图 4a、表 1、图 13）**：四个尺度的影响力得分均呈幂律分布（指数 $\approx 3$），Top-10% 样本贡献最高 50% 的累计正影响力；全谱分布呈显著净正驱动（$\sum \max(0, I(z)) > \sum |\min(0, I(z))|$，附录 J.1）。最高分样本普遍包含长程重复结构：XML/Base64 配置、PHP 代码、汇编日志、LaTeX 数学问答、重复数据库条目，乃至纯噪声重复串 `AczgAczg...`（表 1、表 7–8）。
- **跨头通用性与大尺度重组（图 4b/e、图 7–8）**：在 14M 中，不同感应头的高影响力样本高度重合且与非感应头隔离；L3H3 的 Top-100k 样本对所有感应头的投影得分比非感应头高一个数量级，且可跨头因果迁移。但在 160M 中，作者观察到明显的**多头补偿与功能交接**（附录 F.2.2）：单个感应头得分可骤降 0.26，同时其他头增强接管功能。
- **时间均匀性与累积相变模型（图 4c/d）**：高影响力样本在时间步上几乎完全均匀分布。将相变期（steps 1400–1500）的高影响力样本替换为早期（1000–1100）、中期（1300–1400）或晚期（1900–2000）的同类样本，效果均超过随机基线 $3\sigma$；甚至随机屏蔽窗内 95% 样本梯度，感应头仍能明显上升。结论是：**相变不是由稀缺的“灵光乍现批次”触发，而是全语料净正梯度持续累积越过临界阈值的结果**。
- **感应头与 ICL 的训练期因果耦合（图 5）**：在 WikiText-2 上追踪 $\text{ICL Score} = L_{500} - \mathrm{mean}(L_{0:50})$，发现针对感应头的删除与扩增同步引起 ICL 得分的下降与上升，从训练期数据干预角度直接支撑了 Olsson et al. (2022) 的核心假说。
#### 4. 可扩展性与自动化机制数据扩增（§4.3、§6，表 2、表 6、图 3、6、14–15）

- **亚线性可扩展性**：MDA 追踪 GPU 小时随参数量满足 $y \propto x^{0.57}$（$R^2 = 0.9640$，图 3）：Pythia-14M 为 11.6h，160M 为 47.3h，OLMo-2-1B 为 80h，OLMo-2-7B 为 384h（表 6）。在 OLMo-2-1B/7B 上，高影响力样本从字面重复过渡为更抽象的短语模板、月度数值表、HTML/CSS 片段（图 14）。在 Pythia-70M SAE 上也初步验证了特征级召回（LaTeX 特征 9500、换行格式特征 31939，图 15）。
- **三步自动化合成流水线（表 2，图 6）**：用 Pythia-14M 挖出 Top-2000 样本 $\to$ 用 DeepSeek-V3 提炼出约 900 个去重 JSON 结构模板 $\to$ 自动生成 Python 数据合成脚本。将该合成数据插入四个尺度训练中，感应头得分分别提升：14M **+12.3%**（0.432 $\to$ 0.485）、31M **+10.8%**（0.472 $\to$ 0.523）、70M **+15.8%**（0.304 $\to$ 0.352）、160M **+9.84%**（0.508 $\to$ 0.558），竟然大幅超越用 160M 自身挖出的合成模板（**+2.56%**，0.508 $\to$ 0.521）！同时 WikiText-103 困惑度与 PopQA 事实检索无可见退化（图 6a）。
- **密度-多样性权衡与插入调度（图 6b，附录 H）**：在 14M 消融中，小数据量（$N \le 50\text{k}$）合成数据因“因果密度高”胜出；大数据量（$N = 100\text{k}$）自然数据因模板多样性未耗尽而反超。对自然数据，分散均匀插入（steps 900–1400）稳定优于单点集中爆发插入。
### 假设与局限性

1. **忽略计算图上游级联效应**：式 (2) 只归因直接作用在 $\theta_{\text{sub}}$ 上的梯度，未拆分通过上游组件（如前序 token 头）传导至下游感应头的间接影响（§7）。
2. **一阶影响函数与曲率近似的局限**：依赖局部最优附近的泰勒展开与 $H \approx G$、QK/V/O 块对角独立等假设；在剧烈非平稳相变期间，真实多步 SGD 轨迹可能偏离静态局部曲率估计。
3. **十亿尺度与 SAE 尚未做因果重训**：因果重训验证仅覆盖 Pythia 14M–160M 的局部时间窗；OLMo-2-1B/7B 与 Pythia-70M SAE 均仅有定性样本检查，未做反事实重训。
4. **ICL 耦合的潜在混杂与大尺度电路流动性**：重复结构样本可能同时促进除感应头外的其他长程上下文机制（§5.4）；160M 尺度下出现的多头重组与功能交接说明“单头 = 单机制”的静态映射随模型变大而瓦解（附录 F.2.2）。
### 和我的研究有什么关系

这篇论文紧扣我们的核心研究问题**「When Does a Relation Become a Representation?」**，并且与梯度内积框架 $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ 以及论文库中的 **G08（锚点）、G01/G06/G10/G11、G26、D03、D18/D19** 形成直接对话：

1. **直接对应核心梯度内积公式**：我们用 $\Delta L_B \approx -\eta\langle\nabla L_A, \nabla L_B\rangle$ 刻画样本 $A$ 对关系 $B$ 的迁移增益，而 G25 附录 B 命题 2 把单元级数据归因写成自然梯度内积 $I_{\text{MDA}}(z) = -\langle\tilde{\nabla} f_{\text{probe}}, \tilde{\nabla} L(z)\rangle_G$。差别仅在于 G25 用子空间 EK-FAC 白化了参数度量（把欧氏梯度内积升级为 Fisher 黎曼内积），并将 $L_B$ 具体化为某一个内部机制探针 $f_{\text{probe}}$。这为我们把“关系表征涌现”的理论指标落到真实大模型组件级归因提供了现成工具。
2. **与 G08 脉络及 G26（Shared Gradient Discovery）的双向印证**：作为 G08 锚点下的最新 ICML 2026 Oral 工作，G25 从**数据侧**证明：驱动相变的并非突发稀缺样本，而是全语料中均匀分布的净正梯度压力（幂律头部 10% 样本提供 50% 推动力）。与同批的 **G26**（从优化侧观察样本间梯度余弦对齐突变）以及 G01/G06/G10/G11 所关注的数据分布与梯度动力学结合来看，一个“关系”之所以能固化为内部“表征/电路”，需要两个条件同时满足：（a）数据中存在足够高因果密度的结构重复样本，在子空间内产生同向梯度对齐；（b）该对齐压力的累积积分压过其他任务的竞争梯度。
3. **对表征维度与叠加（D03 / D18 / D19）的启示**：附录 F.2.2 发现 14M 模型电路拓扑僵硬固定，而 160M 模型在数据干预下出现多头动态重组与功能交接；结合 D18/D19 对叠加相变与冗余容量的分析，以及 D03/D23/D24 对正交因子子空间的讨论，当模型宽度增大、不再受限于狭窄瓶颈时，同一抽象关系（如拷贝关系）不再绑定在单一静态单元上，而是在冗余头池中动态分配——这提示我们在测度“关系是否成为表征”时，应追踪**机制级子空间**而非单一神经元/单头 ID。
### 延伸思考

- **[原论文结论]** Pythia-14M 挖掘的合成结构模板在加速 Pythia-160M 感应头时（+9.84%），效果远超 160M 自身挖掘的模板（+2.56%）（§6.2，表 2）。
- **[我们的推测]** 为什么小模型挖出的催化剂反而对大模型更有效？一种可能是：在大模型（160M）的相变窗内，参数已同时承载更丰富的语义与多头冗余竞争，导致单头子空间梯度混入了更多高阶语义噪声；而小模型（14M）容量受限，被迫把最纯粹的“低阶关系模板”暴露在 QK 梯度里。这暗示在设计关系涌现课程学习时，“小模型探测关系原型 $\to$ 大模型规模化注入”可能是一条普遍有效的跨尺度策略。
- **[我们的推测]** 既然 G25 发现“看似垃圾的重复数据（XML/Base64/重复串）”是感应头的强催化剂，那么当前工业界预训练数据清洗中激进的“去重”和“过滤低质量结构化文本”操作，是否会在无意中推迟甚至削弱上下文学习与关系推理电路的早期发育？值得在受控合成语料上定量检验“去重强度 vs 关系表征相变步数”的权衡曲线。
### 阅读指引

- **快速通览（15 分钟）**：先看图 1（三阶段总览）、§3.2（式 2 核心定义）、图 2（四尺度因果验证）和表 1（高影响力样本长相），再看图 4（幂律、跨头重叠、时间均匀性）与图 5（ICL 因果耦合）。
- **数学与方法精读**：重点读附录 A.2–A.3（为什么拼接 $[W_Q; W_K]$ 做联合 EK-FAC 而不乘起来，以及 $I_{QK}+I_V+I_O$ 分块）和附录 B（命题 1 的秩-1 梯度结构与命题 2 的 Fisher 黎曼内积）。
- **工程与扩展细节**：§6 与表 2（DeepSeek-V3 自动提炼模板与合成数据跨尺度泛化）、图 6b（密度 vs 多样性交叉点）、附录 F.2.2（160M 动态电路重组）与附录 G（受控随机基线）。
### 中英术语表

| English | 中文 | 说明 |
|---|---|---|
| Mechanistic Data Attribution (MDA) | 机制性数据归因 | 本文提出的三阶段框架，将特定内部功能单元追溯至具体训练样本 |
| Training Data Attribution (TDA) | 训练数据归因 | 传统样本归因方法，通常针对全局验证损失或输出概率 |
| EK-FAC | 特征值校正 Kronecker 分解近似曲率 | 高效近似逆 Hessian 向量积（IHVP）的可扩展二阶方法 |
| Joint Q-K Subspace | 联合查询-键子空间 | 拼接 $W_{\text{joint}}=[W_Q; W_K]$ 以在保留线性假设下捕获 Q-K 交叉曲率 |
| Induction Head | 感应头 | 实现 `AB...A -> B` 上下文拷贝模式匹配的注意力头 |
| Previous-Token Head | 前序 token 头 | 将注意力主要分配给紧邻前一位置 $t-1$ 的注意力头 |
| Prefix-Matching Score | 前缀匹配得分 | 重复序列上衡量感应头跨重复块偏移对角注意力质量的监控指标 |
| Critical Developmental Window | 关键发育窗口 | 机制指标发生陡峭相变的局部训练步区间 $[t_{\text{start}}, t_{\text{end}}]$ |
| Mechanistic Catalyst | 机制催化剂 | 具有高因果密度、能显著加速特定电路形成的高重复结构样本 |
| Diversity Exhaustion | 多样性耗尽 | 大样本量下有限合成模板因冗余过度而收益递减的现象 |
| Dynamic Circuit Reconfiguration | 动态电路重组 | 较大模型中单个头功能衰退并将角色交接给其他冗余头的现象 |
| Riemannian Natural Gradient | 黎曼自然梯度 | 以 Fisher 信息矩阵 $G$ 为度量的统计流形最速下降方向 $G^{-1}\nabla$ |
