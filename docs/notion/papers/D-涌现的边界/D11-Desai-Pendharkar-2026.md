# D11｜Desai & Pendharkar 2026｜Artificial Unintelligence? Operation Mismatch Limits Circuits' Use of Shared Representational Structure｜操作不匹配如何限制回路复用共享表征

> Notion 原页：https://www.notion.so/43951f3253a981a8bda2e25fe75f3a7f

> 🧭 **圆环几何相同，电路就能互借运算吗？**  Can circuits with shared circular geometry lend operations?

**Artificial Unintelligence? Operation Mismatch Limits Circuits' Use of Shared Representational Structure**  ·  NeurReps Workshop 2026

Rishaan Desai, Ayan Pendharkar

**原文**  [arXiv 2611.35906](https://arxiv.org/abs/2611.35906)　·　[PDF](https://arxiv.org/pdf/2611.35906)

**形式**　中英双语精读 2 页，另附英文原文 10 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D11-desai-2026-operation.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D11-Original.pdf`* — Artificial Unintelligence? Operation Mismatch Limits Circuits' Use of Shared Representational Structure （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 圆环几何相同，电路就能互借运算吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

问模型“周三再过十二天是周几”，模型需要在七元素循环中找到周三，向前移动，并在末尾绕回开头。月份、时钟和音名也构成同类问题。作者追问，神经元重叠很少、但表征同为圆环的电路，能否借用彼此的计算。他们在Qwen中报告，供体的带符号位移与目标一致时修复更强。他们认为，干净的圆环本身不足以说明两者兼容。

Asking a model for the day twelve days after Wednesday requires locating Wednesday on a seven-element cycle, moving forward, and wrapping around. Months, clocks and notes pose the same puzzle. The authors ask whether circuits with few shared neurons, acting on similarly circular representations, can lend one another computation. In Qwen they report stronger repair when the donor's signed shift matches the target's. They argue that a clean circle alone leaves compatibility unresolved.

**研究方法 · Method**　原文 3–4 页

每个位置y被赋予一个理想圆坐标q(y) = (cos 2πy/m, sin 2πy/m)，其中m是循环长度。作者用岭回归线性映射从隐藏状态拟合这一坐标，并在留出模板上检验。电路定义为某一层MLP神经元的稀疏掩码，Qwen取第20层。作者在目标提示上置零源电路，换入相位匹配的供体激活，再用R = (Mp − Ma)/(Mf − Ma)衡量正确词元logit差值恢复的比例。

Each index y gets an ideal circle point q(y) = (cos 2πy/m, sin 2πy/m), where m is the cycle size. A ridge linear map from hidden states to q is tested on held-out templates. Sparse MLP-neuron masks at one layer, layer 20 in Qwen, define circuits. The authors zero the source circuit on target prompts, paste in phase-matched donor activations, and score R = (Mp − Ma)/(Mf − Ma) from patched, ablated and full logit margins.

**关键证据 · Evidence**　原文 6 页

在Qwen的42个有向任务对中，有些供体执行与目标相同的带符号位移，有些供体来自同一源任务但执行错误位移。前者比后者多恢复了0.651的消融所致logit差值损失。这是无单位的归一化比例，95% bootstrap CI为[0.474, 0.838]，符号翻转检验p < 10⁻⁶。掩码之间神经元重叠很少，Jaccard中位数为0.122。源任务、目标任务、干预位点和流程均保持固定，因此差异指向所提供的位移。

In Qwen, across 42 directed task pairs, donors performing the target's signed shift restored 0.651 more of the ablation-induced logit-margin loss than wrong-shift donors from the same source task. This is a unitless normalized score (95% bootstrap CI [0.474, 0.838], sign-flip p < 10⁻⁶). The masks shared few neurons (median Jaccard 0.122). Because source, target, site and procedure were fixed, this isolates the supplied shift within this benchmark.

**再看一步 · Second result**　原文 6, 10 页

连续算子相似度定义为两条拟合仿射算子响应曲线之间的exp(−NRMSE)。在Qwen的161个干预行中，它与经对照校正的迁移几乎不相关（Spearman ρ = 0.031，图4）。它相对电路重叠的预测优势只有0.062，置信区间跨过零，按位移分层的检验p = 0.246。由此可见，离散的位移匹配是可靠的对比，而更细的算子相似度无法排序迁移强弱。

The continuous score, exp(−NRMSE) between fitted affine operators' response curves, was nearly uncorrelated with control-adjusted transfer across 161 Qwen intervention rows (Spearman ρ = 0.031, Figure 4). Its advantage over circuit overlap as a predictor was 0.062 with a CI spanning zero, and the shift-stratified test gave p = 0.246. So the binary match is a reliable contrast, while finer operator resemblance did not rank which pairs transfer best.

**结论边界 · Limits**　原文 5, 8 页

电路仅限单层、末位词元的MLP神经元掩码。几何只是一个二维平面，且只用答对的样本拟合。七个Qwen掩码中仅三个在留出提示上保持0.80以上的充分性。作者指出，错误位移供体可能在位移之外另有差异。我们推测另一种可能，即匹配供体直接编码了目标答案的位置，因而看似提供了运算。线性圆环探针只说明信息可读出。

Circuits are MLP-neuron masks at one layer and token. Geometry is a two-dimensional plane fit only on correct answers. Only three of seven Qwen masks stayed above 0.80 sufficiency on held-out prompts. The authors note that wrong-shift donors may differ beyond the shift. One alternative we raise is that a matched donor encodes the target answer's position directly, which would mimic an operation. The linear circle probe establishes readability and leaves causal use untested.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。本文提示，共享的圆环格式或许能让一个电路的状态进入另一项任务，但运算能否复用，取决于供体的变换是否符合该任务的需求。就可塑性或任务学习而言，这暗示对齐表征可能比对齐运算更容易，适应新情境或许主要在于调用相容的带符号位移。与视觉皮层的对照仅是类比。

Our interpretation. The paper suggests that a shared circular format may let one circuit's state enter another task. Whether an operation can be reused, however, depends on whether the donor's transformation matches what that task demands. For plasticity or task learning, this hints that aligning representations may be easier than aligning operations, and that adapting to a new context might mostly require recruiting a compatible signed shift. Any parallel with visual cortex is an analogy.

</details>

### 一句话结论

跨周期任务移植激活时，供体和目标的位移方向与步数是否一致，比论文所测的连续算子相似度更能区分恢复效果。

### 这篇在回答什么问题

问模型“周三再过十二天是周几”，模型需要在七元素循环中找到周三，向前移动，并在末尾绕回开头。月份、时钟和音名也构成同类问题。作者追问，神经元重叠很少、但表征同为圆环的电路，能否借用彼此的计算。他们在Qwen中报告，供体的带符号位移与目标一致时修复更强。他们认为，干净的圆环本身不足以说明两者兼容。

### 核心想法和方法

每个位置y被赋予一个理想圆坐标q(y) = (cos 2πy/m, sin 2πy/m)，其中m是循环长度。作者用岭回归线性映射从隐藏状态拟合这一坐标，并在留出模板上检验。电路定义为某一层MLP神经元的稀疏掩码，Qwen取第20层。作者在目标提示上置零源电路，换入相位匹配的供体激活，再用R = (Mp − Ma)/(Mf − Ma)衡量正确词元logit差值恢复的比例。

### 关键结果

在Qwen的42个有向任务对中，有些供体执行与目标相同的带符号位移，有些供体来自同一源任务但执行错误位移。前者比后者多恢复了0.651的消融所致logit差值损失。这是无单位的归一化比例，95% bootstrap CI为[0.474, 0.838]，符号翻转检验p < 10⁻⁶。掩码之间神经元重叠很少，Jaccard中位数为0.122。源任务、目标任务、干预位点和流程均保持固定，因此差异指向所提供的位移。

连续算子相似度定义为两条拟合仿射算子响应曲线之间的exp(−NRMSE)。在Qwen的161个干预行中，它与经对照校正的迁移几乎不相关（Spearman ρ = 0.031，图4）。它相对电路重叠的预测优势只有0.062，置信区间跨过零，按位移分层的检验p = 0.246。由此可见，离散的位移匹配是可靠的对比，而更细的算子相似度无法排序迁移强弱。

### 假设和局限

电路仅限单层、末位词元的MLP神经元掩码。几何只是一个二维平面，且只用答对的样本拟合。七个Qwen掩码中仅三个在留出提示上保持0.80以上的充分性。作者指出，错误位移供体可能在位移之外另有差异。我们推测另一种可能，即匹配供体直接编码了目标答案的位置，因而看似提供了运算。线性圆环探针只说明信息可读出。

### 和「SMT / 涌现」课题的关系

这是第五节反例的近邻工作。模型间移植测的是某次特定操作能否恢复答案。数学推导则问，已知当前坐标和操作时，预测下一坐标还需要多少语境信息。

### 延伸解读

以下为我们的解读。本文提示，共享的圆环格式或许能让一个电路的状态进入另一项任务，但运算能否复用，取决于供体的变换是否符合该任务的需求。就可塑性或任务学习而言，这暗示对齐表征可能比对齐运算更容易，适应新情境或许主要在于调用相容的带符号位移。与视觉皮层的对照仅是类比。

### 阅读指引

看第 6 页对同位移和错误位移供体的比较，再读图 4，区分离散匹配和连续相似度。

### 术语表

signed shift　带符号位移，同时指定方向与步数。

activation transplant　激活移植，把供体回路的活动写入目标。

normalized restoration　归一化恢复量，按消融造成的损失衡量修复幅度。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981689503c5ade95861ab)
