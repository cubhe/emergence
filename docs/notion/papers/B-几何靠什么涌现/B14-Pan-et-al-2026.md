# B14｜Pan et al. 2026｜Causal role of human hippocampus in relational structure learning and inference｜人类海马体在关系结构学习与推理中的因果作用

> Notion 原页：https://www.notion.so/43a51f3253a9815cad5bd01e6c9701ee

> 🧭 **核心问题**：人类在动态反转环境中如何利用先验「关系结构」推理未直接经历的新关系？海马体中持续表征的关系结构究竟只是相关伴随现象，还是对基于结构的在线推理具有直接因果作用？
> **Core Question**: How do humans leverage prior relational structure to infer unexperienced relationships in dynamically reversing environments, and do hippocampal representations of relational structure play a direct causal role in structure-based inference?

### 基本信息

- **英文标题**：Causal role of human hippocampus in relational structure learning and inference
- **中文标题**：人类海马体在关系结构学习与推理中的因果作用
- **作者**：Deng Pan, Simone D’Ambrogio, Naomi Kingston, Miruna Rascu, Pranav Sankhe, Shuyi Luo, Miriam C. Klein-Flügge, Ali Mahmoodi, Matthew F. S. Rushworth（牛津大学实验心理学系 & 整合神经影像中心、UCL）
- **年份**：2026
- **会议或期刊**：*Nature Human Behaviour*
- **发表状态**：正式在线发表（Published Online: 2026-11-16；Received: 2025-08-07；Accepted: 2026-10-01；Open Access CC-BY 4.0，全文 43 页）
- **DOI / PubMed**：DOI `10.1038/s41562-026-02627-w` ｜ PMID `43040044` ｜ PMCID `PMC6871747`
- **原文链接**：[Nature Human Behaviour 官方原文](https://www.nature.com/articles/s41562-026-02627-w) ｜ [PubMed](https://pubmed.ncbi.nlm.nih.gov/43040044/)
- **代码 / 数据 / 材料主页**：[Zenodo 开源数据与分析脚本](https://doi.org/10.5281/zenodo.21979025)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读 PDF、原文 PDF 折叠附件与完整中文深度解读。
> 📎 *pdf: `B14-pan-2026-hippocampus-relational-inference-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>原文 PDF 附件（点击展开）</b></summary>

> 📎 *pdf: `B14-pan-2026-hippocampus-relational-inference.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Abstract & Introduction, Fig. 1, pp. 1–2)*

**中文**：在不断变化的现实与社会环境中，人类并非在每次环境切换时都从零开始逐一重新学习，而是能够利用此前习得的**抽象关系结构（relational structure）**，由刚刚观察到的一组关系变动（例如 A 与 B 结对）立即推理出尚未直接经历的另一组关系（例如 C 与 D 必然结对）。尽管既往神经成像研究广泛发现海马体（HPC）同时编码空间、概念与社会关系地图，但人类海马体位于大脑深部，传统无创调控技术（如 TMS、tDCS）无法精准触及，因此海马体中的关系结构表征究竟是决策推理的**因果引擎**还是伴随副产物，在健康人类中长期缺乏直接因果证据。本研究旨在建立一条从行为计算、全脑神经表征、人工神经网络因果预测到人类深部脑区无创干预的完整证据链：检验海马体是否在动态反转任务中跨情境持续表征潜在关系结构，以及使用聚焦**经颅超声刺激（TUS）**短暂调控双侧海马体是否会选择性破坏基于结构的推理能力。

**English**: In dynamically changing social and physical environments, humans do not relearn every association from scratch after a shift; instead, they leverage prior **abstract relational structure** to infer unexperienced relationships immediately from newly observed ones (e.g., inferring that C and D are paired after observing A and B). Although neuroimaging has implicated the hippocampus (HPC) in spatial, conceptual, and social cognitive maps, the human HPC lies deep in the brain and has been inaccessible to conventional non-invasive stimulation (TMS/tDCS), leaving its **causal role** in human structure-based inference largely untested. This study builds an end-to-end evidentiary chain spanning behavioral modeling, whole-brain fMRI, recurrent neural network (RNN) lesion predictions, and non-invasive deep-brain neuromodulation: testing whether human HPC persistently encodes latent relational structure across reversals and whether bilateral focused **transcranial ultrasound stimulation (TUS)** selectively disrupts structure-based inference.

#### 02. 核心方法 / Method *(Results & Methods, Figs. 1–5, pp. 2–9, 11–21)*

**中文**：研究共包含四项独立样本实验（实验 1 fMRI $N=36$；实验 2 TUS $N=20$；实验 3 无 TUS 行为基线 $N=40$；实验 4 去除「变化」提示的指令复现 $N=40$）。核心范式分为两阶段：（1）**转移结构训练**：被试在 3 组不同角色集上隐式习得同一四状态双向马尔可夫链「两两配对」结构（配对转移概率 80%，稀有转移 20%，无自转移）；（2）**守门员游戏（Goalkeeper Game，160 试次 / 4 区组）**：引入 4 名新角色（A/B/C/D），被试在看到射门者前先做初始射门方向预测，看到角色后可选择坚持（正确 $+2$、错误 $-2$）或更改（正确 $0$、错误 $-2$）。任务暗含两次无提示的**转移反转**（保持两对结构不变，如 AB&CD 变为 AC&BD）与一次交错的**偏好反转**（两名角色互换左右射门偏好），从而将结构学习与目标偏好学习彻底解耦。分析与因果框架分四步：（1）以「配对坚持（paired-persist）」回归最近 3 试次的同对历史（**经验**）与异对历史（**推理**），并比较频率模型、转移模型与更新三类潜配对概率 $T(\text{I})/T(\text{II})/T(\text{III})$ 的**结构模型**；（2）利用 3T fMRI 试次级表征相似性分析（RSA，Mahalanobis 距离，模型 RDM $= 1 - \text{转移概率}$）与跨区组线性 SVM 解码，在角色出现、初始预测与结果三阶段检验 HPC 与前额叶（OFC/vmPFC/lPFC）的分工；（3）训练单层 64 单元 LSTM 元强化学习（A2C / $\text{RL}^2$）RNN，用单单元 RSA 识别约半数「类海马单元」并实施梯度损毁（0%–100%）生成因果行为预测；（4）采用个体化 ZTE 颅骨建模与 K-Plan 声学仿真（500 kHz 载波、5 Hz $\theta$ 爆发、每侧 80 s / 400 脉冲、焦域 $I_{\text{SPPA}} \approx 5\text{ W cm}^{-2}$），在被试内交叉对照双侧 HPC 与深度白质（WM）对照位点实施离线 TUS。

**English**: The study spans four independent experiments (Exp. 1 fMRI, $N=36$; Exp. 2 TUS, $N=20$; Exp. 3 no-TUS baseline, $N=40$; Exp. 4 instruction-control replication, $N=40$). The paradigm comprises: (1) **Transition Training** across three distinct 4-character sets sharing a latent 4-state bidirectional Markov chain organized into two pairs (80% paired, 20% rare, 0% self-transition); and (2) the **Goalkeeper Game** (160 trials, 4 blocks) with four novel characters (A–D), where participants make an initial shot-direction prediction before seeing the character and then persist ($+2$ correct / $-2$ wrong) or change ($0$ correct / $-2$ wrong). Two unsignalled **transition reversals** (preserving the two-pair topology, e.g., AB&CD $\to$ AC&BD) and one interleaved **preference reversal** dissociate relational-structure learning from goal-preference learning. Four analytical pillars establish the causal chain: (1) regressing optimal 'paired-persist' behavior on recent 3-trial same-pair (**experience**) vs. other-pair (**inference**) histories, alongside RL model comparison (Frequency, Transition, and a **Structure Model** updating latent pairing probabilities $T(\text{I})/T(\text{II})/T(\text{III})$); (2) 3T fMRI trial-level RSA (Mahalanobis distance vs. $1 - \text{transition probability}$ RDM) and cross-block linear SVM decoding across character, initial prediction, and outcome epochs; (3) a 64-unit LSTM meta-RL (A2C / $\text{RL}^2$) network whose 'HPC-like' units are identified via single-unit RSA and lesioned (0–100%) to derive causal predictions; and (4) individualized PETRA ZTE skull-modeled bilateral theta-burst TUS (500 kHz, 5 Hz PRF, 80 s/hemisphere, $I_{\text{SPPA}} \approx 5\text{ W cm}^{-2}$) comparing HPC against a depth-matched white-matter (WM) control.

#### 03. 关键证据 / Key Evidence *(Results, Figs. 1–5, pp. 2–9)*

**中文**：（1）**行为与计算建模（Exp. 1,** $N=36$**, Figs. 1–2）**：被试在配对转移中显著更倾向坚持初始预测（$t(35)=10.063, P<0.001, d=1.68$）。回归分析表明，同对直接经验（$\beta=2.187\pm 0.283, P<0.001$）与异对结构推理（$\beta=2.183\pm 0.381, P<0.001$）均显著提升最优行为，且在反转后的前 15 试次早期学习期依然成立（经验 $\beta=1.522, P<0.001$；推理 $\beta=1.584, P=0.011$）。贝叶斯模型比较显示**结构模型**超越概率 $>0.999$，且唯有结构模型能在仿真中同时复现经验与推理效应（转移模型推理项 $P=0.567$）。（2）**全脑 fMRI 神经分工（Exp. 1,** $N=36$**, Fig. 3）**：试次级 RSA 显示，在角色出现阶段**唯有海马体**显著表征关系结构（$V=547, P=0.003$ HBC, $r_{rb}=0.64$；其余脑区 $P>0.4$），全脑探照灯分析亦予证实；在初始预测阶段（HPC $V=646, P<0.001$；OFC $P=0.015$；lPFC $P=0.002$）与结果阶段（HPC $V=620, P<0.001$；vmPFC $P=0.014$，且仅见于正确试次）HPC 保持**跨阶段持续表征**。跨区组上下文解码（AB&CD vs AC&BD）同样**仅在 HPC** 显著（$t(35)=2.779, P=0.043$ HBC, $d=0.46$）；相反，角色射门偏好预测**仅在 OFC** 显著可解码（$t(35)=3.051, P=0.018$ HBC, $d=0.51$）。（3）**RNN 损毁预测与人类海马体 TUS 因果验证（Figs. 4–5）**：训练后的 64 单元 LSTM 达到约 80% 理论最优精度，其中约半数（32 个）单元表现为类海马关系编码单元；随机损毁 50% 类海马单元显著削弱经验（$d=-1.76, P<0.001$）与推理（$d=-0.93, P<0.001$），使推理效应与零无异（$\text{BF}_{10}=0.150$），而损毁对照单元几乎无影响。与该预测高度吻合，双侧人类 HPC TUS（$N=20$）相对白质对照显著破坏了经验学习（$t(19)=-3.933, P<0.001, d=-0.88$）与**基于结构的推理**（$t(19)=-3.999, P<0.001, d=-0.89$, 95% CI $-1.41$ 至 $-0.36$），使推理效应降至与零无异（$\text{BF}_{10}=0.272$），同时**完全保留**目标偏好学习（$t(19)=-0.960, P=0.350, d=-0.21$）。

**English**: (1) **Behavior and computational modeling (Exp. 1,** $N=36$**, Figs. 1–2)**: Participants persisted significantly more on paired than rare transitions ($t(35)=10.063, P<0.001, d=1.68$). Both same-pair experience ($\beta=2.187\pm 0.283, P<0.001$) and other-pair inference ($\beta=2.183\pm 0.381, P<0.001$) drove optimal behavior, persisting during the first 15 trials of each block (experience $\beta=1.522, P<0.001$; inference $\beta=1.584, P=0.011$). The **Structure Model** won Bayesian model comparison (exceedance probability $>0.999$) and was the only model replicating both experience and inference in simulations (Transition Model inference $P=0.567$). (2) **Whole-brain fMRI functional dissociation (Exp. 1,** $N=36$**, Fig. 3)**: At character onset, **only HPC** significantly represented relational structure ($V=547, P=0.003$ HBC, $r_{rb}=0.64$; all other ROIs $P>0.4$), confirmed by whole-brain searchlight RSA. HPC sustained this representation during initial prediction ($V=646, P<0.001$; alongside OFC $P=0.015$, lPFC $P=0.002$) and outcome ($V=620, P<0.001$; alongside vmPFC $P=0.014$, restricted to correct trials). Cross-block context decoding (AB&CD vs. AC&BD) was significant **only in HPC** ($t(35)=2.779, P=0.043$ HBC, $d=0.46$), whereas goal-preference prediction was decodable **only in OFC** ($t(35)=3.051, P=0.018$ HBC, $d=0.51$). (3) **RNN lesion predictions and human HPC TUS causal proof (Figs. 4–5)**: The 64-unit LSTM reached ~80% optimal accuracy with ~half (32) HPC-like units; 50% lesioning of HPC-like units sharply impaired both experience ($d=-1.76, P<0.001$) and inference ($d=-0.93, P<0.001$), abolishing inference ($\text{BF}_{10}=0.150$), while control lesions had minimal effect. Matching this prediction, bilateral human HPC TUS ($N=20$) vs. WM control significantly disrupted both experience ($t(19)=-3.933, P<0.001, d=-0.88$) and **structure-based inference** ($t(19)=-3.999, P<0.001, d=-0.89$, 95% CI $-1.41$ to $-0.36$), rendering inference indistinguishable from zero ($\text{BF}_{10}=0.272$) while leaving goal-preference learning intact ($t(19)=-0.960, P=0.350, d=-0.21$).

#### 04. 进一步发现 / Further Findings *(Results & Discussion, Figs. 3–6, pp. 5–10)*

**中文**：（1）**海马-眶额叶互补分工与奖赏重激活（Figs. 3, 6）**：HPC 在整个试次中持续表征抽象关系结构并在跨区组水平编码当前所处的全局潜上下文（AB&CD vs AC&BD），而 OFC 仅在需要预测射门方向时短暂调用关系结构，角色出现后迅速切换为纯粹编码目标偏好；在结果阶段，HPC 与 vmPFC 的关系结构表征仅在**正确/获赏试次**中显现，提示奖赏反馈可能触发海马-前额叶回路对任务结构的重激活（reactivation）。（2）**TUS 的「噪声注入」机制与早期学习窗敏感性**：人类 HPC TUS 的行为受损谱（推理归零、经验部分受损）最匹配 RNN 的 **50% 部分损毁**而非 100% 彻底失活，提示离线 $\theta$ 爆发 TUS 更可能是向海马表征注入神经噪声而非完全阻断其功能。此外，受损效应主要集中于新局开始或反转后的**高学习需求早期窗口**，随后被试通过直接经验逐步补偿，因此整体初始/最终正确率未见显著下降。（3）**独立基线与指令稳健性（Exp. 3 & Exp. 4）**：无 TUS 行为实验（$N=40$）的经验与推理系数与实验 2 的白质对照 TUS 条件高度一致，排除了「对照位点增强」的替代解释；去除一切「变化」字眼的指令复现实验（$N=40$）亦完整复现了结构推理效应。

**English**: (1) **Complementary HPC–OFC division of labor and reward-gated reactivation (Figs. 3, 6)**: While HPC persistently encoded relational structure across all trial phases and decoded global latent pairing context (AB&CD vs. AC&BD) across blocks, OFC engaged relational structure only transiently during initial prediction before shifting to goal-preference coding upon character reveal. At outcome, relational-structure RSA in HPC and vmPFC emerged exclusively on **correct trials**, suggesting reward-gated reactivation of task structure. (2) **TUS as noise induction and early-learning selectivity**: The human HPC TUS behavioral profile (abolished inference with partially reduced experience) matched **50% partial lesioning** rather than 100% ablation in the RNN, consistent with offline TUS injecting neural noise rather than causing complete inactivation. Disruption peaked during high-demand early learning windows after fresh starts or reversals and diminished as participants compensated via accumulated experience, leaving overall raw accuracy unaffected. (3) **Baseline and instruction controls (Exps. 3 & 4)**: An independent no-TUS cohort ($N=40$) closely matched the WM control TUS condition, ruling out control-site enhancement as the driver of the difference, while an instruction-stripped replication ($N=40$, removing all mention of changes) reproduced the structure-based inference effect.

#### 05. 假设与局限 / Assumptions and Limitations *(Results, Discussion & Methods, pp. 7–11, 14–16)*

**中文**：（1）**极简四状态两配对结构的泛化边界**：作者坦承本范式采用高度受控的极简四状态对称两配对马尔可夫链（共 3 种可能配对），虽便于动态反转与隐藏状态追踪，但与真实世界高维、层级、非对称的关系网络尚有距离，结论向复杂现实推理的推广需进一步验证。（2）**深部脑区 TUS 的网络级联效应与个体差异**：尽管声学仿真确认焦域主要覆盖双侧海马体且对周边内侧颞叶皮层直接暴露有限，大脑功能本质上是分布式网络涌现的结果，调控海马体可能间接影响与之强连接的前额叶/内嗅皮层网络；此外，局域机械敏感通道表达差异也会引入 TUS 效应的个体变异，且本实验未对 OFC 实施双向交叉 TUS 验证（因邻近眼眶存在安全与聚焦挑战）。（3）**人工 RNN 与生物海马体的编码机制差异**：虽然元强化学习 LSTM 通过纯预测学习自发涌现了类海马关系单元，但其输入直接提供了「同一状态上一次的动作-奖赏历史」，且单单元编码方式与人类海马体相反——RNN 类海马单元在配对转移期间表现出更剧烈的活动变化（$V=528, P<0.001, r_{rb}=1.00$），而非 fMRI 中配对角色更相似的几何聚类，因此 RNN 仅应被视作功能级计算模型而非生物实现机制。（4）**方法学细节**：四项实验均未预先注册；TUS 实验主试非盲（受限于探头定位差异），但被试对刺激位点保持盲态。

**English**: (1) **Minimal 4-state task scope**: The authors note that the symmetric 4-state, two-pair Markov chain (only 3 possible pairings) is a minimal controlled model; while ideal for studying online latent-structure updating under reversals, its generalizability to richer, higher-dimensional, or hierarchical real-world relational structures remains to be established. (2) **Network-level TUS spread and missing OFC double-dissociation**: Although acoustic simulations verified primary HPC targeting with limited direct medial temporal cortex exposure, perturbing HPC can propagate to connected cortical/entorhinal circuits, and local mechanosensitive channel differences may introduce variability. Reciprocal TUS of OFC was not performed due to ocular proximity constraints. (3) **Artificial RNN vs. biological HPC coding disparity**: The meta-RL LSTM received state-specific past action–reward history directly in its input and differed mechanistically from human HPC—showing larger activity changes during paired transitions ($V=528, P<0.001, r_{rb}=1.00$) rather than higher pattern similarity—so it serves as a functional computational account rather than a biological mechanism. (4) **Procedural caveats**: None of the four experiments was preregistered, and the TUS experimenter was not blinded to target site (due to transducer positioning), though participants remained blinded.

#### 06. 延伸解读 / Research Commentary *(Synthesis · B04, B15, D03, D23–D25, G01, G22–G23)*

**中文**：【原论文结论】Pan 等人首次在健康人类中直接证明，海马体不仅是空间或情景记忆的被动仓库，更是跨上下文持续表征潜关系结构并因果驱动在线「结构推理」的核心计算引擎；而眶额叶（OFC）则负责将海马体提供的结构骨架与特定任务目标（射门偏好）动态绑定。【延伸思考】在「何时关系成为表征？（When Does a Relation Become a Representation?）」的核心框架下，B14 与 B04（TEM）、B15（Liang et al. 2026）及 D25（Balcells et al. 2026）构成了极具启发性的三角对照。首先，B14 在人类大脑中为 B04 提出的「结构记忆与感官/目标内容因子化分离」提供了迄今最强的因果证据：海马体持续维持与当前目标剥离的转移结构几何（跨区组可解码潜上下文 AB&CD vs AC&BD），而 OFC 只在决策读取时短暂耦合。其次，将其与 D25 对比可见惊人的跨基底趋同：两者都在无显式规则告知的条件下，从动态序列预测中在线推断隐藏马尔可夫潜结构（D25 在 LLM 残差流中形成信念单纯形，B14 在人类海马体与元 RL LSTM 中形成潜配对表征）。最后，与 B15 及 G22–G23 合观，一个极值得深挖的张力浮现出来：B14 的试次级 RSA 与 PCA 显示海马体将高转移概率的配对角色拉近（低维图结构压缩），而 B15 却强调海马体对离散符号属性采用高维并行编码以实现灵活个体化——海马体究竟是如何根据任务是「转移图平滑推断」还是「离散符号组合绑定」，在低维流形压缩与高维正交分离之间动态切换几何形态的？

**English**: [Paper Conclusion] Pan et al. provide the first direct causal evidence in healthy humans that the hippocampus persistently represents latent relational structure across contexts and causally drives online structure-based inference, while OFC dynamically anchors this structural scaffold to specific goal preferences. [Research Commentary] Within 'When Does a Relation Become a Representation?', B14 forms an illuminating triangle with B04 (TEM), B15 (Liang et al., 2026), and D25 (Balcells et al., 2026). First, B14 supplies the strongest causal support in humans for B04's factorization of abstract relational structure from sensory/goal specifics: HPC sustains target-invariant transition geometry and global latent context across blocks, while OFC couples it to goals transiently. Second, juxtaposed with D25, B14 reveals striking cross-substrate convergence: purely from sequence prediction under uncertainty, both pretrained LLMs (in-context belief simplices) and human HPC / meta-RL RNNs infer latent Markovian structure online. Finally, comparing B14 with B15 and G22–G23 sharpens a central geometric question: B14 observes low-dimensional relational compression in HPC (pulling paired characters closer), whereas B15 reports high-dimensional parallel hippocampal coding for discrete symbolic individuation—raising the question of how task demands (smooth transition inference vs. discrete compositional binding) govern the balance between low-dimensional manifold geometry and high-dimensional separation.

</details>

---

### 一句话结论

Pan 等人（*Nature Human Behaviour* 2026）整合行为计算建模、全脑 3T fMRI（$N=36$）、元强化学习 RNN 单元损毁仿真与个体化双侧经颅超声刺激（TUS，$N=20$），首次在健康人类中直接因果证明：海马体跨任务阶段与环境反转持续表征抽象关系结构，并因果驱动基于先验结构的在线关系推理（$P<0.001, d=-0.89$），而眶额叶皮层（OFC）则互补地将结构与具体目标偏好绑定。

### 这篇论文在回答什么问题

当遇到新的人或熟悉的人处于全新处境时，人类能迅速绘制出他们之间的关系网络——不仅靠直接经历，更靠利用先验关系知识去**推理尚未直接经历的新连接**。这种「基于结构的推理（structure-based inference）」让我们在环境剧变或规则反转时远比纯试错学习更灵活。

认知神经科学长期认为海马体（HPC）构建了涵盖空间、概念与社会关系的「认知地图（cognitive map）」，但存在两个根本缺口：

1. **从被动统计/静态关联到动态在线结构推理**：既往人类研究多聚焦于被动统计学习或静态环境中的两两传递推理（$A>B, B>C \Rightarrow A>C$），较少检验人类如何在**无提示反复反转的动态环境**中实时抽象潜结构并在线推理未经历的转移。
2. **人类海马体的因果空白**：海马体深埋于内侧颞叶，传统无创脑刺激（TMS/tDCS）无法穿透且难以精准聚焦，而海马损毁患者往往伴随广泛长期记忆障碍与周边损伤。因此，健康人类海马体中的关系结构表征究竟是结构推理的**因果必要条件**，还是仅反映下游或伴随活动，一直未能直接验证。
### 核心想法与数学方法

#### 1. 范式设计：解耦「抽象关系结构」与「具体目标偏好」（Fig. 1）

研究设计了两阶段范式：

- **阶段一：转移结构训练（Transition Training）**：被试依次在 3 组完全不同的 4 角色集合（WXYZ、STUV、OPQR）上观察各 60 试次序列并接受无反馈测试（需达 90% 正确率）。三组角色背后共享同一**四状态对称双向马尔可夫链「两两配对」结构**：配对角色间双向转移概率为 0.8，跨对稀有转移为 0.2，其余跨对为 0，禁止自转移。结构从未明示，被试须跨刺激集自发抽象。
- **阶段二：守门员游戏（Goalkeeper Game，160 试次，4 区组 × ~40 试次）**：引入 4 名全新射门者（A、B、C、D）。每试次分三期：
  1. **初始预测期**：在不知道下一位射门者是谁之前，必须依据上一试次角色与习得的转移结构暗中预期下一位角色，并提前预测射门方向（左/右）；
  2. **角色揭示期**：看到实际射门者后，决定**坚持（persist）**原预测（猜对 $+2$ 分，猜错 $-2$ 分）或**更改（change）**预测（猜对 $0$ 分，猜错 $-2$ 分）；
  3. **结果期**：揭示实际射门方向与得分。
任务暗含两次无提示的**转移反转**（区组 1→2、3→4，原 80% 配对与 20% 稀有互换，如 AB&CD $\leftrightarrow$ AC&BD，但始终维持两对拓扑）和一次交错的**偏好反转**（区组 2→3，角色 B 与 C 互换 80% 左右射门偏好）。设计确保同一前驱的配对后继与稀有后继射门偏好相反，从而使「配对转移时坚持初始预测（**paired-persist**）」成为纯粹衡量转移结构理解的行为探针。
#### 2. 行为回归与三类强化学习模型（Sec. Methods, Eqs. 1–26）

为区分「直接经验」与「结构推理」，作者建立混合效应逻辑回归模型 LM2（Eq. 2）：

$$
\text{persist}_t \mid \text{current pair} \sim \beta_0 + \beta_1 \text{experience}_t + \beta_2 \text{inference}_t + \beta_3 \text{interaction}_t
$$

若当前为 C→D 配对转移，则 $\text{experience}_t$ 为过去 3 试次中同对（C–D/D–C）配对转移次数，而 $\text{inference}_t$ 为过去 3 试次中**另一对（A–B/B–A）**配对转移次数。同时对比三类同为 4 自由参数（$\alpha, \eta, \beta_{\text{init}}, \beta_{\text{final}}$）的强化学习模型：

- **频率模型（Frequency Model）**：仅追踪各角色出现频率 $F(s)$；
- **转移模型（Transition Model）**：独立维护 $4 \times 4$ 转移矩阵 $T(s \to s')$，仅用状态预测误差 $\text{SPE}_t = 1 - T_t(s \to s')$ 更新刚直接观测到的单向边；
- **结构模型（Structure Model, Eqs. 11–14）**：直接维护三种可能潜配对结构的概率 $T(\text{I}) = T(\text{AB\&CD})$、$T(\text{II}) = T(\text{AC\&BD})$、$T(\text{III}) = T(\text{AD\&BC})$。一旦观测到 A→B，同时双向增强 A↔B 并**推理性地同步更新未观测的 C↔D**：
$$
\text{SPE}_t = 1 - T_t(\text{I}), \qquad T_{t+1}(\text{I}) = T_t(\text{I}) + \alpha \text{SPE}_t, \qquad T_{t+1}(k) = T_t(k) + \alpha(0 - T_t(k)),\ k \in \{\text{II}, \text{III}\}
$$

所有模型共享相同的 Rescorla–Wagner 目标偏好更新 $G_{t+1}(s) = G_t(s) + \eta(\text{outcome}_t - G_t(s))$，并通过期望得分 $Q_t(a_{\text{init}})$ 与 SoftMax 生成初始与最终预测。

#### 3. 试次级 fMRI RSA、跨区组解码与元强化学习 RNN 损毁（Figs. 3–4, Eqs. 27–35）

- **试次级 RSA（解决 fMRI 时间自相关混淆）**：构建试次对试次的模型不相似度矩阵（RDM），条目定义为 $1 - P_{\text{trans}}$（配对 0.2、稀有 0.8、无连接 1.0，排除同一角色自比较），并与各 ROI 多体素激活的 Mahalanobis 距离神经 RDM 计算 Kendall's $\tau$ 秩相关（Holm–Bonferroni 多重校正）。因不论两试次相邻还是相隔数十试次均赋相同模型值，且补充了偏相关控制与排除相邻试次检验，有效消除了时间邻近混淆。
- **元强化学习 RNN 预测因果效应**：构建单层 64 单元 LSTM 演员-评论家（A2C / $\text{RL}^2$）网络，输入 10 维向量（试次序号 $t$、当前状态 one-hot $s_t$、以及**同一状态上次出现时的动作与奖赏** $(a_{t-1}, r_{t-1} \mid s=s_t)$），在随机采样的两配对动态反转环境中训练 5,000 个回合（每回合 160 试次）。用单单元试次级 RSA 识别显著超越未训练零分布的「类海马（HPC-like）」单元（约 32/64 个），保持权重冻结，按 0%–100% 梯度将其隐藏输出置零，预测海马体扰动的行为后果。
#### 4. 个体化双侧人类海马体经颅超声刺激（TUS, Fig. 5）

采用 Neurofus PRO TPO 与四元环形深部换能器（DPX-500-4CH，载波 500 kHz，最大焦深 125 mm）。先对每位被试采集 T1 与 PETRA 零回波时间（ZTE）颅骨图像，经 `petra-to-ct` 转为伪 CT 并在 K-Plan v1.0.1 中做个体化声学与热力学仿真，筛选双侧海马体原位峰值脉冲平均声强 $I_{\text{SPPA}} > 3\text{ W cm}^{-2}$ 的合格被试。刺激采用离线 $\theta$ 爆发协议：脉冲宽 20 ms、脉冲重复间隔 200 ms（PRF 5 Hz，占空比 10%）、每侧半球连续 80 s（400 脉冲），沿海马体长轴自枕后部入射以最大化覆盖，Brainsight 实时导航误差 $<1\text{ mm}$ 且 $<1^\circ$；原位平均焦域声强约 $5\text{ W cm}^{-2}$（机械指数 $<1.9$，热剂量 $\le 0.25$ CEM43，符合 ITRUSST 安全规范），被试内交叉对照双侧 HPC 与深度匹配、与海马无关的白质（WM）位点（间隔 $\ge 1$ 周）。

### 实验设计与关键结果

#### 1. 行为与计算建模（Exp. 1, $N=36$, Figs. 1–2）

- **跨集结构抽象**：在转移训练的 3 个不同角色集上，被试通过测试前的累计错误数显著下降（$F(2,70) = 3.465, P = 0.037, \eta_p^2 = 0.09$）。
- **动态环境中的结构推理**：在守门员游戏中，被试在配对转移下显著更多坚持初始预测（$t(35) = 10.063, P < 0.001, d = 1.68$, 95% CI $[1.16, 2.18]$），且最优行为比例与总得分正相关（$r = 0.404, P = 0.015$）。LM2 回归证实，无论是全试次还是反转后前 15 试次的早期学习期，**同对直接经验**（全试次 $\beta = 2.187 \pm 0.283, P < 0.001$；早期 $\beta = 1.522 \pm 0.350, P < 0.001$）与**异对结构推理**（全试次 $\beta = 2.183 \pm 0.381, P < 0.001$；早期 $\beta = 1.584 \pm 0.624, P = 0.011$）均显著促进最优决策。
- **模型胜出**：随机效应贝叶斯模型比较中，**结构模型**超越概率 $>0.999$；120 次模型仿真中，仅结构模型同时复现经验（$\beta = 1.393, P < 0.001$）与推理（$\beta = 1.067, P < 0.001$），转移模型无推理效应（$\beta = 0.090, P = 0.567$），无转移结构的 Q-learning 备选模型亦拟合很差。
#### 2. 全脑 fMRI 神经表征与海马-眶额叶分工（Exp. 1, $N=36$, Fig. 3）

- **海马体的持续且独占式结构表征**：
  - **角色出现期**：在全部任务相关 ROI（HPC、OFC、vmPFC、lPFC、脑岛、腹侧纹状体 VS、颞上回 STG）中，**唯有海马体**显著表征关系结构（Wilcoxon $V = 547, P = 0.003$ HBC, $r_{rb} = 0.64$, 95% CI $[0.37, 0.81]$；其余 ROI 均 $P > 0.4$），全脑探照灯 RSA 进一步证实海马体集群。PCA 可视化显示配对角色在海马体神经空间中聚类更近（Fig. 3b）。
  - **初始预测期**：海马体表征极强（$V = 646, P < 0.001$ HBC, $r_{rb} = 0.94$），此时 OFC（$V = 518, P = 0.015, r_{rb} = 0.56$）与 lPFC（$V = 553, P = 0.002, r_{rb} = 0.66$）亦短暂接入以辅助射门方向预测。
  - **结果期**：海马体（$V = 620, P < 0.001, r_{rb} = 0.86$）与 vmPFC（$V = 522, P = 0.014, r_{rb} = 0.57$）显著表征关系结构，且拆分为正确 vs 错误试次后发现该效应**仅存于正确（获赏）试次**（HPC $P = 0.002$；vmPFC $P = 0.003$；错误试次均 $P > 0.1$）。
- **跨区组潜上下文解码（Fig. 3g）**：在半数区组训练线性 SVM、在另半数区组测试，解码同一角色当前所属的全局配对上下文（AB&CD vs AC&BD），**唯有海马体**显著高于随机（$t(35) = 2.779, P = 0.043$ HBC, $d = 0.46$；含内嗅皮层 EC 在内其余脑区均不显著）。
- **目标偏好解码在 OFC（Fig. 3h–i）**：在配对角色偏好相反的区组中解码最终射门方向预测，**唯有 OFC** 显著（$t(35) = 3.051, P = 0.018$ HBC, $d = 0.51$），跨对泛化解码在 OFC 呈边缘趋势（$t(35) = 1.956, P = 0.058$）。
#### 3. RNN 损毁预测与人类海马体 TUS 因果验证（Exp. 2–4, Figs. 4–5）

- **RNN 损毁预测（Fig. 4）**：元强化学习 LSTM 达到近 80% 理论最优精度，其中约 32/64 个隐藏单元自发形成关系结构表征。随机损毁 50% 类海马单元（120 次模拟）大幅削弱经验（$t(198.08) = -13.604, P < 0.001, d = -1.76$）与推理（$t(229.73) = -7.222, P < 0.001, d = -0.93$），使推理效应与零无异（$\text{BF}_{10} = 0.150$），而损毁对照单元无显著影响。
- **人类双侧海马体 TUS 因果检验（Exp. 2,** $N=20$**, Fig. 5）**：在焦域声强精确匹配（$I_{\text{SPPA}} \approx 5\text{ W cm}^{-2}$）的条件下，相对白质对照位点，双侧海马体 TUS 显著破坏了早期学习期的**经验学习**（$t(19) = -3.933, P < 0.001, d = -0.88$, 95% CI $[-1.39, -0.35]$）与**基于结构的推理**（$t(19) = -3.999, P < 0.001, d = -0.89$, 95% CI $[-1.41, -0.36]$），且海马 TUS 后推理效应与零无显著差异（$\text{BF}_{10} = 0.272$），精准吻合 RNN 50% 损毁预测。
- **功能选择性与独立基线控制**：海马 TUS 对角色射门偏好学习无任何显著影响（$t(19) = -0.960, P = 0.350, d = -0.21$），且无跨会话顺序或练习效应。实验 3（无 TUS 基线，$N=40$）的经验与推理效应与实验 2 的白质对照高度吻合，排除了对照位点增益假说；实验 4（去除「变化」提示，$N=40$）进一步证实效应不依赖任务指令暗示。
### 假设与局限性

1. **任务结构的极简性限制**：四状态对称两配对链仅有 3 种可能配对，虽然非常适合在扫描和离线 TUS 有效窗内研究动态隐藏状态推断，但无法直接涵盖现实世界中多层级、非对称、高维组合的关系图谱。
2. **TUS 作用的分布式网络传播与单向解离**：即便个体化声学仿真显示声能集中于海马体且对周边内侧颞叶皮层暴露有限，扰动海马体仍不可避免地经由突触连接波及内嗅皮层与前额叶网络；因此严格来说，证据支持的是「海马体及其紧密相连网络」的因果作用。此外，出于眼眶安全限制，本研究未对 OFC 进行反向 TUS 刺激以完成脑区-功能的双向因果解离。
3. **RNN 模型与生物海马体的表征差异**：元强化学习 LSTM 不仅在输入端显式接收了按状态索引的上一次动作-奖赏历史，且其类海马单元在配对转移中呈现**更大**的活动变化（$V = 528, P < 0.001, r_{rb} = 1.00$），与 fMRI 中配对角色神经模式更相似的压缩几何方向相反，表明人工 RNN 与生物海马体在微观编码实现上存在实质差异。
4. **实验规范性细节**：四项实验均未预注册；TUS 实验中由于物理定位不同，操作者对刺激条件非盲（但被试保持盲态，且事后问卷验证盲法有效）。
### 和我的研究有什么关系

紧扣核心问题**「何时关系成为表征？（When Does a Relation Become a Representation?）」**，B14 在生物脑与人工网络之间架起了一座极其扎实的因果桥梁：

1. **对 B04（Tolman-Eichenbaum Machine）的人类因果落地**：B04 从计算理论上提出海马-内嗅系统将「抽象结构关系」与「具体感官内容」因子化分离，以支持跨环境零样本关系泛化。B14 不仅用 fMRI 在健康人类中看到了这种分离（HPC 持续表征与目标无关的转移拓扑及全局潜上下文，OFC 仅在决策期将其锚定到具体射门偏好），更首次用双侧海马 TUS 证明：一旦扰动海马体的关系结构表征，结构推理便彻底归零，而具体偏好学习完好无损。
2. **与 D03、D23、D24、D25 的跨基底理论共振（联系 G01）**：无论是计算力学（G01）的隐状态信念，还是 Transformer 在权重中（D03/D23/D24）或上下文中（D25）在线构造的信念状态单纯形，其本质都是**从局部观测流中提取全局潜变量（hidden state inference）**。B14 证明，人类海马体在 160 试次的动态反转中执行着完全同构的计算——它并非只记住了逐条转移边 $T(A \to B)$，而是维护着更高阶的全局潜配对状态 $T(\text{AB\&CD})$（并在跨区组解码中直接可读出），从而在观测到 A→B 的瞬间同步更新 C→D。
3. **与 B15 及 G06、G12–G14、G22、G23 的「高维冗余 vs 低维几何共存」张力**：这或许是 B14 对我们课题最具启发性的对照点。在 B14 的平滑转移图任务中，海马体呈现的是**低维图结构压缩**（PCA 与 RSA 显示配对角色被拉近聚类）；但在同年的 B15（Liang et al. 2026）离散符号组合任务中，海马体呈现的却是**高维并行编码**（利于灵活个体化区分，防止特征混叠），而低维任务对齐几何反而出现在 PPC 与 V1。将 B14、B15 与 G22–G23（非线性混合选择性与冗余消歧）并置可见：海马体并不固守单一维度——当关系以**连续/概率转移共现**形式出现时，它压缩为低维关系流形以服务泛化；当关系需要**离散符号的独立个体化与避免干扰**时，它展开为高维正交/并行编码。
### 延伸思考

- **【原论文结论】**人类海马体跨试次阶段与区组持续表征抽象关系结构及全局潜上下文；通过 50% 损毁类海马 RNN 单元预测并经双侧海马体 TUS 验证，扰动海马体选择性抹除基于结构的在线推理（$\text{BF}_{10}=0.272$），同时保留目标偏好学习。
- **【延伸推测 1】为何 TUS 仅等价于 50% 噪声扰动而非功能清零？**：在我们的「高维冗余 vs 低维流形」视角下，离线 TUS 注入噪声之所以先摧毁「跨对推理」而仅部分削弱「同对经验」，可能是因为推理依赖海马体中精细的**全局潜上下文低维几何对齐**（抗噪阈值低），而直接经验仍可部分依赖皮层/纹状体的局部冗余表征兜底。
- **【延伸推测 2】奖赏门控的结构重激活与在线巩固**：B14 发现结果期 HPC 与 vmPFC 的关系结构 RSA 仅在正确试次出现。这提示在生物脑中，「关系」固化为稳定「表征」可能并非纯无监督统计平均，而是受到奖赏预测误差或正确反馈门控的突触重激活（replay/reactivation）所巩固——这与人工 LLM 纯靠下一词元交叉熵驱动（D25）形成了有趣的对比。
- **【延伸推测 3】对比 B14 与 B15 的可检验预测**：若在 B14 的守门员游戏中增加角色属性的离散组合维度（例如 2 种形状 $\times$ 2 种颜色构成 4 名射门者），海马体是否会在同一批体素中同时呈现「按形状/颜色高维正交分离」与「按转移配对低维聚类」的嵌套几何？这可直接检验生物脑如何实现高维个体化与低维关系流形的共存。
### 阅读指引

- **快速把握全局（15 分钟）**：先看 Fig. 1（理解守门员游戏如何用 paired-persist 与两类交错反转解耦结构与偏好）、Fig. 3c–h（看清 HPC 持续表征结构与上下文、OFC 专司目标偏好的分工）、以及 Fig. 5g（人类双侧 HPC TUS 因果破坏推理的核心结果）。
- **深入抠计算与方法（45 分钟）**：细读 Fig. 2 与 Methods 中的三类 RL 模型公式（Eqs. 4–26，尤其是结构模型 Eqs. 11–14 如何通过 3 个潜配对状态实现跨对更新）、试次级 RSA 消除时间自相关的设计（pp. 18–19）、以及 TUS 个体化 ZTE 仿真与安全参数（pp. 14–15）。
- **批判性阅读要点**：留意 Fig. 4 中 RNN 类海马单元编码方向与人类 fMRI 相反的细节（p. 7 底部与 Extended Data Fig. 7g–i），以及 OFC 跨对解码 $P=0.058$ 的边缘显著性。
### 中英术语表

| 英文术语 | 中文译名 | 本文中的具体含义 |
|---|---|---|
| Structure-based inference | 基于结构的推理 | 利用预先抽象的潜关系拓扑，由直接观测的一组关系即时推演未直接经历的另一组关系 |
| Transcranial ultrasound stimulation (TUS) | 经颅超声刺激 | 可精准穿透颅骨、安全可逆地调控海马体等深部脑区活动的无创神经调控技术 |
| Paired-persist behavior | 配对坚持行为 | 在高概率配对转移发生时坚持初始射门预测的最优行为，用作单纯衡量转移结构掌握度的指标 |
| Transition reversal / Preference reversal | 转移反转 / 偏好反转 | 分别指无提示地互换配对与稀有转移边（保持两对拓扑），以及互换两名角色的左右射门偏好 |
| Structure Model | 结构模型 | 维护三种全局潜配对状态概率 $T(\text{I}), T(\text{II}), T(\text{III})$ 并同步更新观测边与推理边的强化学习模型 |
| Trial-level RSA | 试次级表征相似性分析 | 在试次对试次层面以 Mahalanobis 距离比对神经 RDM 与模型 RDM（$1 - P_{\text{trans}}$），用以消除时间自相关混淆 |
| Cross-block context decoding | 跨区组上下文解码 | 用线性 SVM 跨区组解码同一角色当前所属的全局配对上下文（AB&CD vs AC&BD） |
| Meta-reinforcement learning (Meta-RL) | 元强化学习 | 通过跨任务回合慢速更新权重，使 RNN 隐藏激活在单一回合内快速实现在线适应与结构推理（$\text{RL}^2$） |
| Spatial peak pulse average intensity ($I_{\text{SPPA}}$) | 空间峰值脉冲平均声强 | 衡量聚焦超声在脑内靶点处瞬时声学强度的关键剂量指标（本文原位约 $5\text{ W cm}^{-2}$） |
| Exceedance probability | 超越概率 | 随机效应贝叶斯模型比较中，某一模型作为群体最可能生成模型的后验概率（结构模型 $>0.999$） |
