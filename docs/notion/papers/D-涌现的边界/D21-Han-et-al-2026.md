# D21｜Han et al. 2026｜Language models use both proactive and retroactive mechanisms to make compositional inferences｜大语言模型同时使用前瞻与回溯机制进行组合推理

> Notion 原页：https://www.notion.so/43a51f3253a9815b9a21e18f054d7c2b

> 🧭 **核心问题：**大语言模型在组合上下文中的多条新关系时，是遇到信息就提前“前瞻”合成隐式世界模型，还是等到预测答案时才按需“回溯”逐跳推理？
> 
> 
> *Research Question: When combining novel in-context relations for compositional inference, do language models proactively precompute composed relations as premises arrive, or retroactively chain them on demand at the final token?*

### 基本信息

- **英文标题**：Language models use both proactive and retroactive mechanisms to make compositional inferences
- **中文标题**：大语言模型同时使用前瞻与回溯机制进行组合推理
- **作者**：Simon Jerome Han*, Amir Zur*, Thomas Icard, James L. McClelland（Stanford University; Goodfire）
- **年份**：2026
- **会议或期刊**：arXiv 预印本（Preprint, Under review）
- **发表状态**：Preprint（2026-12-14，共 20 页）
- **DOI / arXiv**：`arXiv:2612.21907`
- **原文链接**：[https://arxiv.org/abs/2612.21907](https://arxiv.org/abs/2612.21907)
- **代码 / 项目主页**：文中未提供公开代码仓库链接（基于 NDIF 平台 [https://ndif.us/](https://ndif.us/) 运行 405B 干预实验）
- **形式与模型说明**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读指南 PDF、原文 PDF 折叠附件及详细中文深度分析。
- **关联导航**：分组 D（表征几何与符号机制）｜锚点 D04｜紧密关联 D20（Christensen et al. 2026）、D22（Li & Webb 2026）、Feng & Steinhardt (2024) 实体绑定、Geiger et al. (2025) 因果抽象。
> 📎 *pdf: `D21-han-2026-proactive-retroactive-compositional-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D21-han-2026-proactive-retroactive-compositional.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

**01. 直觉与问题 / Research Question**　Section 1–2, Fig. 1, App. A.1, pp. 1–3, 12–13

组合推理（compositional inference）指将上下文中多条新关系（如“Tom 的父亲是 Steve”与“Jim 的父亲是 Tom”）合成为未明言的新结论（“Jim 的祖父是 Steve”）。既有文献对此存在两种看似对立的图景：一是“世界模型（world models）”视角，认为模型在读入前提时便提前构建关系图谱；二是“潜在推理（latent reasoning）”视角，认为模型仅在预测答案的最后时刻按需逐跳回溯。本文在实体绑定与指针（pointer）位置 ID 机制的基础上，形式化提出两种可竞争、亦可并存的因果模型（Fig. 1, p. 2）：**前瞻机制（proactive）**在信息刚出现时就将多条关系合成为高阶关系表征；**回溯机制（retroactive）**则在最终输出位置（如 `:`）通过连续多次查询串联历史证据。论文追问：大模型究竟使用哪一种，以及为何同时保留两者？

Compositional inference combines multiple novel in-context relations (e.g., 'Tom's father is Steve' and 'Jim's father is Tom') to derive an unstated conclusion ('Jim's grandfather is Steve'). Prior literature frames this through two contrasting lenses: 'world models' that maintain state proactively as premises arrive, versus 'latent reasoning' that chains hops on demand at answer time. Extending entity-binding positional IDs and pointer mechanisms (App. A.1.3, p. 13), the authors formalize two causal models (Fig. 1, p. 2): a **proactive mechanism** that composes relations into higher-order representations as soon as premises are available, and a **retroactive mechanism** that chains sequential queries at the final output token (':'). The paper asks which mechanism LMs actually use—and why they would maintain both.

**02. 核心方法 / Method**　Section 3.1–3.4, App. A.1–A.2, pp. 4–7, 12–15

研究以 `Llama 3.1 405B Instruct`（405B-I，通过 NDIF 运行，任务准确率 100%）为主对象，并扩展至另外 8 个跨家族模型。主任务为含 2 条有效前提与 3 条干扰前提的祖父推理模板（Template 1, p. 4，从 135 男名与 44 女名单 token 词表各采样 100 实例）。基于因果抽象（Geiger et al., 2025）与残差流激活修补（activation patching），作者设计了三类精巧的反事实干预，并以交换干预准确率（IIA）评估：（1）**前瞻注入**：篡改目标提示中的关键实体使问题无解，仅将源提示中第三个 `{male 1}`（token 46）激活修补入目标；（2）**回溯注入**：同时修补前提实体（token 36 与 40）并自修补“冻结”除末尾 `:` 外的所有中间位置，彻底切断前瞻通路；（3）**双源修补（double-source patching）**：交换前提顺序并改问祖母，逐层修补 `:` 位置以精确追踪并解耦两套机制各自的中间指针变量序列（Fig. 3, Fig. 5）。

The primary experiments study `Llama 3.1 405B Instruct` (405B-I via NDIF, 100% task accuracy) alongside 8 additional models across families. The main task uses a grandfather-inference prompt template with 2 target premises and 3 distractors (Template 1, p. 4; 100 sampled instantiations from 135 male and 44 female single-token names). Using causal abstraction (Geiger et al., 2025) and residual-stream activation patching evaluated by Interchange Intervention Accuracy (IIA), the authors design three counterfactual tests: (1) **Proactive patch-in**, patching only the third `{male 1}` (token 46) from a solvable source into an unanswerable target; (2) **Retroactive patch-in**, patching earlier premise tokens (36 and 40) while freezing all other non-final tokens via self-patching to block proactive computation; and (3) **Double-source patching** (App. A.2.2, Fig. 5), swapping premise positions and query gender ('grandmother') to verify layer-by-layer intermediate pointer variables at the final ':' token (Fig. 3).

**03. 关键证据 / Key Evidence**　Section 3.2–3.4, Figs. 2–3, App. A.3.4–A.3.5, pp. 4–7, 18–20

实验证实前瞻与回溯机制在 405B-I 中**同时存在且功能独立**（Fig. 2, p. 5）。前瞻修补在第三个 `{male 1}`（layer 42 达峰）与 `'grandfather'`（layer 45 达峰，App. A.3.4 注意力掩码证明其为 token 46 的拷贝）均可驱动模型在无解目标提示下输出正确答案；回溯修补在冻结全部中间位置后仍于 layer 43 达到 **IIA ≈ 0.94**。在中间变量检验中（Fig. 3, pp. 6–7），逐层修补 `:` 位置的混合结果依次呈现 `{male 2} → {male 4} 短峰 → {female 0} 峰 → {female 1} 峰 → {female 0}`，恰好叠合了前瞻模型预测（`male 2 → female 0 → female 1 → female 0`）与回溯模型预测（`male 2 → male 4 → female 1 → female 0`）；双源修补隔离后，两条轨迹与各自因果模型高度吻合。此外，改问 `{male 1}` 的父亲时前瞻修补跨层 IIA 仅 **5%**，有力反驳了“仅在 token 46 堆叠两条未合成关系”的属性富集假说（App. A.3.5, p. 18）。

The experiments establish that proactive and retroactive mechanisms **coexist and are functionally independent** in 405B-I (Fig. 2, p. 5). Proactive patching at the third `{male 1}` (peaking at layer 42) and at `'grandfather'` (peaking at layer 45; shown via attention masking in App. A.3.4 to be a copy of token 46) drives correct answers on unanswerable targets, while retroactive patching with all intermediate positions frozen peaks at layer 43 with **IIA ≈ 0.94**. In intermediate-variable tests (Fig. 3, pp. 6–7), naive layer-wise patching at ':' yields `{male 2} → brief {male 4} → {female 0} → {female 1} → {female 0}`, matching the superposition of proactive (`male 2 → female 0 → female 1 → female 0`) and retroactive (`male 2 → male 4 → female 1 → female 0`) predictions, and double-source patching cleanly isolates each trajectory. Changing the question to `{male 1}`'s father drops proactive cross-layer IIA to just **5%**, refuting the 'attribute enrichment' alternative that token 46 merely stores uncomposed premises (App. A.3.5, p. 18).

**04. 进一步发现 / Further Findings**　Section 4.1–4.2, Fig. 4, App. A.3.1–A.3.3, Figs. 6–8, pp. 7–9, 15–19

为何在更灵活的回溯机制之外还要保留看似冗余的前瞻机制？作者从**资源理性（resource-rational）**视角给出两项核心证据（Fig. 4, p. 8）：（1）**按预期效用动态调度**：仅修改引导语，用无关任务提示分散预期时，前瞻修补跨层 IIA 从 **0.82 骤降至 0.56**，而提前暗示将问祖父时升至 **0.98**；相反，回溯跨层 IIA 始终稳定在 **0.88 / 0.94 / 0.92**。（2）**突破单 token 深度限制**：在 3 跳“曾祖父”任务中，注入 2 跳前瞻祖父表征能驱动模型成功预测 `{male 6}`，但纯回溯修补几乎完全失效（Fig. 4B, pp. 8–9）。跨规模与跨家族对照表明（Figs. 6–7, pp. 15–17）：Llama 3.1 8B（81.9% 准确率）两种机制拟合均差，70B（92.9%）清晰呈现**纯回溯机制**，405B（100%）才涌现双机制，暗示随规模增大回溯先涌现、前瞻后涌现；Qwen 3.5（397B/35B）、Seed-OSS 36B、Olmo 3.1 32B、Gemma 4 31B 与 GPT-OSS 20B 均表现出双机制且前瞻峰值层早于回溯，且结论泛化至孙女、三段论、包含与位置四类任务（Fig. 8, p. 19）。

Why maintain a proactive mechanism when retroactive reasoning is more flexible? Adopting a **resource-rational** lens, the authors provide two answers (Fig. 4, p. 8): (1) **Expected-utility gating**—altering only the preamble with a distraction drops proactive cross-layer IIA from **0.82 to 0.56**, whereas a hint raises it to **0.98**, while retroactive IIA remains stable (**0.88, 0.94, 0.92**); (2) **Greater compositional depth**—on a 3-hop 'great-grandfather' task, patching in the 2-hop proactive representation enables predicting `{male 6}`, whereas retroactive patching largely fails (Fig. 4B, pp. 8–9). Across scale and model families (Figs. 6–7, pp. 15–17), Llama 3.1 8B (81.9% acc) fits neither clean causal model, 70B (92.9%) is cleanly **retroactive-only**, and 405B (100%) exhibits both—suggesting retroactive reasoning emerges first with scale and proactive precomputation emerges later. Qwen 3.5 (397B/35B), Seed-OSS 36B, Olmo 3.1 32B, Gemma 4 31B, and GPT-OSS 20B all show both mechanisms (with proactive peaking earlier than retroactive), and results generalize to granddaughter, syllogism, containment, and location tasks (Fig. 8, p. 19).

**05. 假设与局限 / Assumptions and Limitations**　Section 3.1, App. A.3.1–A.3.3, A.3.5, pp. 4, 15–20

首先，所有测试模板共享高度规整的结构特征（App. A.3.3, p. 18）：目标推理所需的两条前提紧邻排在末尾、按 `B→C. A→B.` 逆序排列，且扰动仅发生在倒数第二条前提的首实体。作者坦承，在两条前提间插入无关干扰会降低前瞻效用；若改扰动最后一条前提的首实体，405B-I 会压倒性输出 `' Not'` 并淹没两种修补效应，说明还存在独立判断“问题是否可解”的竞争机制。其次，本文的因果抽象停留在残差流层×位置的粗粒度中间变量，尚未拆解到具体注意力头或 MLP 权重电路，也未测试显式思维链（reasoning traces）开启时前瞻与回溯如何交互（App. A.3.2, p. 17）。第三，所有干预都在冻结权重的预训练/指令微调大模型上刻画上下文临时表征，尚未在训练动力学层面验证“先回溯、后前瞻”的规模涌现假说。

First, all evaluated templates share a tightly constrained structure (App. A.3.3, p. 18): the two relevant premises appear consecutively at the end in `B→C. A→B.` order, and counterfactual perturbations always target the first entity of the penultimate premise. Separating those premises with distractors reduces proactive utility, and perturbing the final premise's first entity causes 405B-I to overwhelmingly output `' Not'`, washing out both patches and pointing to an unmodeled answerability-checking mechanism. Second, the causal abstraction operates at residual-stream layer × position granularity without localizing specific attention heads or MLP circuits, and does not test how these mechanisms interact with explicit reasoning traces (App. A.3.2, p. 17). Third, because all experiments probe frozen checkpoints on in-context relations, the developmental hypothesis that retroactive reasoning emerges before proactive precomputation with scale remains an observational cross-model pattern rather than a verified training-dynamics law.

**06. 延伸解读 / Research Commentary**　与本研究课题的联系

本文直接切中核心问题“关系何时成为表征（When Does a Relation Become a Representation?）”，把“表征”与“即时计算”清晰剥离开来：在回溯机制下，复合关系（祖父）在读入前提时并**没有**成为表征，直到末尾 `:` 位置才被临时串联算出；而在前瞻机制下，模型在 `Tom`（token 46）处就把两条一阶关系提前合成为一个独立、可被后续直接查询和二次组合（3 跳曾祖父）的二阶关系表征。更关键的是，本文揭示了这一转换的**资源理性判据**：关系是否被提前“物化”为表征，取决于（i）上下文线索给出的未来查询预期效用（0.56 vs. 0.82 vs. 0.98），以及（ii）单步计算深度受限时“把子计算卸载到前序 token”的必要性（3 跳推理）。这与 D20 的窗口/循环编译瓶颈遥相呼应，也为理解为何小模型停留在按需回溯、而超大模型演化出前瞻世界模型提供了极具操作性的理论框架。

This paper speaks directly to 'When Does a Relation Become a Representation?' by cleanly separating **stored relational representation** from **on-demand relational computation**. Under the retroactive mechanism, the composed relation (grandfather) never exists as a representation during premise reading and is computed transiently at ':'. Under the proactive mechanism, the model reifies two first-order relations at token 46 into a standalone second-order representation that supports direct retrieval and deeper 3-hop composition. Crucially, the paper identifies a **resource-rational criterion** for this transition: a relation becomes a proactive representation when (i) contextual cues signal high expected utility for future queries (IIA 0.56 vs. 0.82 vs. 0.98), and (ii) single-token depth limits necessitate offloading sub-computations to earlier positions (3-hop great-grandfather). Together with D20's architectural compilation bottleneck, this explains why smaller models rely on lazy retroactive lookup while frontier models evolve eager, proactive world-model representations.

</details>

### 一句话结论

Han 等人（2026）基于因果抽象与多类残差流激活修补（含冻结自修补与双源修补）证明：Llama 3.1 405B Instruct 等前沿大语言模型在执行上下文多跳组合推理时，**同时运行两套功能独立且可解耦的符号机制**——在读入前提时立即预合成高阶关系的**前瞻机制（proactive）**，与在最终预测位点按需逐跳查询的**回溯机制（retroactive）**；并且模型会根据上下文预期效用动态调度前瞻计算（引导语操控使前瞻跨层 IIA 在 0.56–0.98 间剧烈变化，而回溯稳定在 0.88–0.94），并借助前瞻预计算将子任务卸载到前序位置，从而突破单 token 计算深度上限完成纯回溯无法胜任的 3 跳推理。

### 这篇论文在回答什么问题

现代大语言模型能对上下文中从未在训练语料里出现过的新关系进行灵活组合，例如读完 `Tom's father is Steve. Jim's father is Tom.` 后立即回答 `Who is Jim's grandfather?`。这超越了一阶实体绑定（entity binding），构成了人类与机器抽象推理的基本原语——**组合推理（compositional inference）**。

关于 LLM 内部究竟如何完成这种上下文多跳组合，学界长期存在两条彼此割裂的解释路线：

1. **世界模型 / 及早求值（eager computation）视角**：模型在逐词读取前提时就不断更新一个内部关系图谱（如完整家谱），在问题出现之前就已提前推导出未明言的高阶关系。
2. **潜在推理 / 惰性求值（lazy computation）视角**：模型并不提前推导，而是在最后生成答案的 `:` 位置像“垂直思维链”一样逐层回头检索并串联各跳关系。
本文精准追问三个层层递进的问题：

- **是否存在与独立性**：大模型到底用了前瞻、回溯，还是两者皆用且各自独立充分？
- **机制验证**：两套机制是否确实通过指针位置 ID 与特定的层级中间变量序列运行？
- **为什么需要双机制（资源理性）**：既然回溯机制无需猜测未来会被问什么、看似通用得多，为什么模型还要耗费算力提前做前瞻推理？
### 核心想法与数学方法

#### 1. 组合推理与扩展指针原语（App. A.1.1 & A.1.3, pp. 12–13）

令实体集合为 $E$，关系集合为 $r_1, \dots, r_k$，查询关系为 $q$，目标实体为 $e_0 \in E$，组合规则满足 $C(r_1, \dots, r_k) = r_k \circ \dots \circ r_1 = q$。给定上下文事实 $r_1(e_0) = e_1, \dots, r_k(e_{k-1}) = e_k$，组合推理旨在求出满足 $q(e_0) = e_k$ 的答案实体 $e_k$（例如 $r_{\text{father}} \circ r_{\text{father}} = r_{\text{grandfather}}$）。

作者扩展了实体绑定文献中的**指针（pointer）与位置 ID** 原语（Feng & Steinhardt, 2024; Dai et al., 2024; Prakash et al., 2026; Gur-Arieh et al., 2026）：实体在首次出现位置 $i$ 被赋予抽象位置 ID $z_i$，可变换为键 $k(z_i)$ 与查询 $q(z_i)$；本文进一步允许将位置 ID 变换为**带关系标记的键与查询** $r_k(z_i)$，从而在两套因果模型（Fig. 1, p. 2）中支撑不同路径：

- **前瞻机制（Proactive）**：读完 `Tom's father is Steve`（存为关系 $r_{\text{father}}(z_{\text{Tom}}) = z_{\text{Steve}}$）后，一读到 `Jim's father is Tom` 的末尾 `Tom`（token 46），立即组合出高阶关系 $r_{\text{grandfather}}(z_{\text{Jim}}) = z_{\text{Steve}}$ 并存留于该位置；后续到达 `:` 时，只需单跳查询 $r_{\text{grandfather}}(z_{\text{Jim}})? \to z_{\text{Steve}}$，再解引用 $z_{\text{Steve}}? \to \text{Steve}$。
- **回溯机制（Retroactive）**：读入前提时不提前合成，等到 `:` 位置才按需发起两级串联查询：先查 $r_{\text{father}}(z_{\text{Jim}})? \to z_{\text{Tom}}$，再用所得指针查 $r_{\text{father}}(z_{\text{Tom}})? \to z_{\text{Steve}}$，最后解引用 $z_{\text{Steve}}? \to \text{Steve}$。
#### 2. 因果抽象与三类反事实激活修补（Sec. 3, App. A.1.2 & A.2.2, pp. 4–7, 13–15）

在因果抽象框架（Geiger et al., 2025）中，高层因果模型表示为有向图 $G=(V, E)$，变量 $V = \{X, M_1, \dots, M_n, Y\}$ 对应特定层与 token 位置的抽象计算态。通过构造源提示 $x_s$ 与目标提示 $x_t$ 使中介变量取值不同 $M(x_s) \neq M(x_t)$，在残差流执行交换干预 $Y_{M \leftarrow M(x_s)}(x_t)$，并以**交换干预准确率（Interchange Intervention Accuracy, IIA）**衡量模型输出与高层因果模型预测的吻合比例（跨层 IIA 定义为至少在某一干预层输出目标词的提示比例，p. 8）。

核心干预设计极具巧思：

1. **前瞻注入（Sec. 3.2）**：源提示为完整可解的 Template 1，目标提示将第二个 `{male 1}` 替换为新名字 `{male 5}`（使目标问题彻底无解）。仅将源提示中第三个 `{male 1}`（token 46）的残差流修补入目标，检验在原始输入不支持回溯的情况下，前瞻表征是否足以独立驱动答案 `{male 2}`。
2. **回溯注入 + 冻结自修补（Sec. 3.3）**：使用同一对源/目标提示，同时修补第二个 `{male 1}`（token 36）与第一个 `{male 2}`（token 40），并对**除末尾** `:` **外的全部其余位置执行全层自修补（self-patch，将目标原运行状态覆写回自身）**，从而彻底阻断修补信息流向 token 46 等前瞻位点，检验 `:` 能否纯靠回溯得出 `{male 2}`。
3. **中间变量检验与双源修补（Sec. 3.4, App. A.2.2, Fig. 5）**：令目标为 Template 1，源提示将第 1–2 条干扰前提与第 3–4 条有效前提的位置互换，并把问题从 `grandfather` 改为 `grandmother`。如此一来，在末尾 `:` 处逐层从源向目标修补时，两套因果模型预测出**截然不同的输出切换序列**：
  - 前瞻预测：`{male 2}` $\to$ `{female 0}` $\to$ `{female 1}` $\to$ `{female 0}`；
  - 回溯预测：`{male 2}` $\to$ `{male 4}` $\to$ `{female 1}` $\to$ `{female 0}`。
为避免两者相互拉扯，作者进一步设计了**双源修补（double-source patching）**：并行双源用于关闭回溯、单测前瞻变量；串行双源用于关闭前瞻、单测回溯变量（Fig. 5, pp. 14–15）。
### 实验设计与关键结果

- **研究对象与数据**：主模型 `Llama 3.1 405B Instruct`（405B-I，NDIF 远程干预，100% 准确率，过滤比例 <1%）；扩展对照包括 `Llama 3.1 8B/70B Instruct`、`Olmo 3.1 32B Instruct`、`Gemma 4 31B Instruct`、`Qwen 3.5 35B A3B`、`Qwen 3.5 397B A17B`、`Seed-OSS 36B Instruct` 与 `GPT-OSS 20B`（共 9 个模型）。单 token 词表含 135 男名、44 女名、16 建筑、10 工具、13 交通工具（App. A.2.1, pp. 13–14），每项实验采样 100 实例。
#### 关键实证结果

1. **双机制的存在性与功能独立性（Sec. 3.2–3.3, Fig. 2, pp. 4–5）**：
  - 前瞻注入在 token 46（第三个 `{male 1}`，红线）于 **Layer 42** 达峰；此外在 token 54（`'grandfather'`，粉线）于 **Layer 45** 出现次级峰值。App. A.3.4（p. 18）通过注意力掩码证伪了独立形成假说：屏蔽 54→36 不影响该效应，而屏蔽 54→46 使效应彻底崩塌，证实 token 54 只是从 token 46 拷贝了前瞻表征（且该拷贝现象仅见于 405B-I，未见于其他 8 个模型，Fig. 7, p. 17）。
  - 回溯注入（冻结其余位置）在 **Layer 43** 达到 **IIA ≈ 0.94**，证明即使所有前序 token 都未曾见过有效组合，`:` 仍可独立通过回溯完成推理。
2. **中间指针变量的精确因果对齐（Sec. 3.4, Fig. 3, pp. 6–7）**：
  - 混合修补（Fig. 3C 左）依次出现 `{male 2}` 主导 $\to$ 短暂 `{male 4}` 尖峰 $\to$ `{female 0}` 尖峰 $\to$ `{female 1}` 尖峰 $\to$ `{female 0}` 满峰，表明 405B-I **同时使用两套机制**。
  - 双源隔离后的“仅前瞻变量”（Fig. 3C 中）与“仅回溯变量”（Fig. 3C 右）曲线分别干净地复现了两条理论切换轨迹。
  - **反驳“属性富集”替代假说（App. A.3.5, pp. 18–20）**：若 token 46 只是把两条未合成的原始父亲关系都堆在了一起，那么改问 `Who is {male 1}'s father?` 时同样应被前瞻修补驱动输出 `{male 2}`；实测跨层 IIA 仅 **5%**，说明 token 46 存的确实是已合成的“祖父”关系而非原始前提堆叠。
3. **前瞻机制的资源理性调度（Sec. 4.1, Fig. 4A, p. 8）**：
  - 仅改写提示最开头一句引导语（中性 vs. 干扰 `who {female 1}'s child is` vs. 暗示 `who {male 0}'s grandfather is`），**前瞻修补跨层 IIA 从 0.82（中性）跌至 0.56（干扰），又升至 0.98（暗示）**；
  - 与之形成鲜明对比，**回溯修补跨层 IIA 几乎不受引导语影响，稳定在 0.88 / 0.94 / 0.92**。
4. **前瞻预计算解锁更深（3 跳）组合推理（Sec. 4.2, Fig. 4B, pp. 8–9）**：
  - 追加第 6 条前提 `{male 2}'s father is {male 6}` 并询问 `{male 0}` 的曾祖父（great-grandfather，答案 `{male 6}`）。
  - 结果：注入 2 跳前瞻祖父表征（红线）能够成功驱动 405B-I 预测出 `{male 6}`，而同等设置下的回溯注入（蓝线）几乎毫无效果——说明单 token 位置的处理深度有限，必须依赖前瞻机制将前两跳预计算卸载到前序位置，才能支撑第 3 跳。
5. **规模涌现阶梯与跨家族/跨任务泛化（App. A.3.1–A.3.3, Figs. 6–8, pp. 15–19）**：
  - **Llama 3.1 规模对照（1000 实例准确率）**：8B（**81.9%**）前瞻 IIA < 0.5、回溯 < 0.7 且双源检验偏离两套模型（似靠启发式）；70B（**92.9%**）呈现极为干净的**纯回溯机制**（前瞻极弱，混合与仅回溯完美对齐回溯预测）；405B（**100%**）才同时拥有成熟的双机制。
  - **跨家族**：Qwen 3.5（397B/35B 效应尤为显著）、Seed-OSS 36B、Olmo 3.1 32B、Gemma 4 31B、GPT-OSS 20B 均存在双机制，且**所有模型中前瞻峰值层均早于回溯峰值层**（p. 17）。
  - **跨任务**：孙女、三段论、包含关系与空间位置四类任务上 405B-I 均达 100% 准确率，双机制均稳健复现（Fig. 8, p. 19）。
### 假设与局限性

1. **可解码性 vs. 实际使用与因果抽象粒度**：本文全程采用反事实交换干预而非被动探针，强有力地证明了中间变量被模型实际因果使用。但干预粒度仍停留在整层残差流（layer × position），尚未定位到具体实现前瞻合成与回溯查询的注意力头或 MLP 电路（这与 D22 的头级 CMA 形成对比）。
2. **模板规整性与隐藏竞争机制（App. A.3.3, p. 18）**：所有主任务与扩展任务都满足“目标两条前提紧邻末尾、呈 `B→C. A→B.` 顺序、扰动倒数第二条前提首实体”。作者诚实披露两个边界条件：（a）若在两条目标前提间插入无关干扰，前瞻效用明显下降（符合资源理性预期降低）；（b）若改为扰动**最后一条**前提的首实体，405B-I 会压倒性预测 `' Not'` 从而淹没前瞻与回溯修补，说明模型中还并行存在未被建模的“可答性检测机制”。
3. **训练涌现 vs. 上下文临时表征**：本文刻画的是冻结大模型在推理期构造的**上下文临时表征（in-context transient representations）**。尽管 8B→70B→405B 的跨模型对照暗示“回溯先涌现、前瞻随规模后涌现”，但这只是静态跨规模相关性，尚未通过从零训练的动力学实验加以因果验证。
4. **表征共享 vs. 计算复用**：前瞻机制在 token 46 处确实完成了复合关系的表征化，但该表征高度依赖上下文提示语（0.56–0.98）与前提邻近度，属于“按需触发的局部预编译”，而非全局自动维护的无损逻辑数据库；此外，论文未考察开启显式思维链（reasoning traces）后，外显草稿纸是否会替代内部前瞻机制。
### 和我的研究有什么关系

围绕核心问题**「When Does a Relation Become a Representation?」**，D21 提供了整个论文库中最精准的“对照实验级”概念区分：

- **把“关系计算”与“关系表征”一分为二**：面对完全相同的输入文本与完全相同的 100% 行为正确率，Llama 3.1 70B（纯回溯）与 405B（前瞻+回溯）在内部走了两条本质不同的路。在回溯通路里，“祖父关系”在读完前提时**并不是一个表征**，只是一次发生在末尾 `:` 的临时多跳指针追查；而在前瞻通路里，“祖父关系”在 token 46 就已提前凝聚成一个**独立的二阶关系表征**，不仅能被 `:` 单步直接检索，还能作为原子积木支撑更深一层的 3 跳曾祖父推理。
- **揭示关系“物化为表征”的两个资源理性条件**：
  1. **预期效用（Expected Utility）**：模型并非盲目把所有可推导关系都预计算成表征（那会导致组合爆炸），而是依据上下文提示线索判断某复合关系是否可能被下游用到（暗示 0.98 vs. 干扰 0.56）。
  2. **容量/深度瓶颈（Capacity & Depth Bottleneck）**：当单步（单 token 位置）的垂直层数/通道容量不足以一次性串完 3 跳查询时，将前 2 跳提前固化为前序位置的显式表征就成为完成任务的必要条件（Sec. 4.2, Fig. 4B）。
- **与库内论文的直接联系**：
  - 与 **D20（Christensen et al. 2026）** 高度互补：D20 发现注意力窗口/循环态等**跨位置带宽瓶颈**迫使模型将代码规范编译为持久后缀表征；D21 则发现**单位置深度瓶颈 + 上下文预期**迫使模型将多跳关系前瞻编译为前序 token 表征。两者共同勾勒出“瓶颈与效用驱动表征物化”的统一图景。
  - 与 **D22（Li & Webb 2026）** 及 **D04（Yang et al. 2025）** 衔接：D22 追问一阶符号抽象与实体绑定 ID 的训练数据起源，D21 则展示在超大规模模型中，绑定指针 ID 如何进一步升级为带关系标签的 $r_k(z_i)$ 并衍生出前瞻/回溯双推理架构。
  - 呼应 **12/13（Vafa et al. 2024, 2025）** 关于“行为高准确率不等于拥有连贯世界模型”的警示：70B 仅靠纯回溯就能拿 92.9% 准确率，只有用反事实因果抽象才能把“惰性回溯检索”与“前瞻世界模型”区分开来。
- **未解决的问题**：前瞻触发的“预期效用门控”本身是如何由早期层计算的？在训练过程中，是什么数据分布特征（如长链多跳文档、隐式共指）促使模型从 70B 级的纯回溯跃迁到 405B 级的前瞻预计算？
### 延伸思考

- **【原论文结论】**Llama 3.1 405B Instruct 及多个主流大模型家族在组合推理中同时拥有功能独立的前瞻与回溯机制；前瞻机制受上下文预期引导强烈调节（0.56–0.98）而回溯保持稳定（0.88–0.94），且前瞻预计算使模型能够完成纯回溯无法解决的 3 跳推理。
- **【原论文结论】**在 Llama 3.1 家族中，8B 难以用干净的符号因果模型刻画，70B 清晰表现为纯回溯，405B 涌现前瞻+回溯双机制；且反事实实验排除了 token 46 仅堆叠未合成前提的“属性富集”假说（改问父亲时 IIA 仅 5%）。
- **【我们的推测】**“回溯先于前瞻涌现”可能不仅取决于参数规模，还取决于**单位置有效层深与任务跳数之比**：如果一个任务的跳数 $k$ 低于模型单位置可串行的最大回溯跳数 $k_{\max}$，模型仅靠回溯就能零损失拟合训练数据，因而缺乏发展前瞻表征的梯度压力；只有当训练语料中频繁出现 $k > k_{\max}$ 的深层隐式依赖（或在更紧凑的层深预算下）时，梯度才会强迫模型把中间关系前瞻“物化”到前序 token 上。这一假说可以直接在受控多跳合成任务中通过同时扫描网络深度 $L$ 与训练跳数 $k$ 来检验。
### 阅读指引

- **核心主线（15 分钟）**：精读 Fig. 1（p. 2）、Section 2（p. 3）、Section 3.2–3.4（Figs. 2–3, pp. 4–7）与 Section 4（Fig. 4, pp. 7–9）。
- **方法细节（15 分钟）**：读 Appendix A.1（组合推理定义、因果抽象与扩展指针原语, pp. 12–13）与 Appendix A.2.2（双源修补图解 Fig. 5, pp. 14–15）。
- **关键对照与边界（15 分钟）**：必读 Appendix A.3.1（8B/70B/405B 规模阶梯 Fig. 6, pp. 15–16）、A.3.3（四类扩展任务与 `' Not'` 边界条件, pp. 17–19）以及 A.3.5（对“属性富集”替代假说的 5% IIA 反驳, pp. 18–20）。
### 中英术语表

| 英文术语 | 中文译名 | 说明 |
|---|---|---|
| Compositional inference | 组合推理 | 将上下文中多条新关系按组合规则 $r_k \circ \dots \circ r_1 = q$ 合成以推出未明言结论的能力。 |
| Proactive mechanism | 前瞻机制 | 在前提信息刚出现于上下文时即提前合成高阶关系表征（及早求值 / 类世界模型）。 |
| Retroactive mechanism | 回溯机制 | 仅在预测下一个 token 的末尾位置按需发起多步串联查询以完成推理（惰性求值 / 类潜在思维链）。 |
| Causal abstraction | 因果抽象 | 用带中间变量的有向因果图刻画神经网络高层算法，并通过交换干预检验其忠实度（Geiger et al., 2025）。 |
| Interchange Intervention Accuracy (IIA) | 交换干预准确率 | 激活修补后模型输出与高层因果模型反事实预测精确一致的样本比例。 |
| Double-source patching | 双源修补 | 同时或顺序从两个源提示修补目标，用于关闭其中一套竞争机制以单独检验另一套机制的中间变量。 |
| Pointer / Positional ID | 指针 / 位置 ID | 实体绑定原语：为位置 $i$ 的实体分配抽象 ID $z_i$，并通过键值匹配 $k(z_i), q(z_i)$ 或关系键 $r_k(z_i)$ 实现跨位置检索。 |
| Attribute enrichment hypothesis | 属性富集假说 | 认为前序 token 只是把多条未合成的原始关系堆叠在一起而非真正提前组合的替代假说（被本文 5% IIA 实验证伪）。 |
| Resource-rationality | 资源理性 | 在有限计算/容量约束下，根据预期效用权衡是否投入前瞻预计算开销的解释框架。 |
