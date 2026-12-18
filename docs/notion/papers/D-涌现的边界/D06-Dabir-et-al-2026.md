# D06｜Dabir et al. 2026｜Verbalizable Representations Emerge Before Workspace Functions in Language Models｜在语言模型中，可言说的表征先于工作空间功能出现

> Notion 原页：https://www.notion.so/43951f3253a9810b810dd1fd9d551bbd

> 🧭 **模型内部的词，能先读出再被使用吗？**  Can a model's hidden words be readable before it can use them?

**Verbalizable Representations Emerge Before Workspace Functions in Language Models**  ·  NeurIPS LP4FM Workshop 2026

Arjun Dabir, Ailun Shen, Michael Chan, Bangzishu Huang, Shanduojiao Jiang, Mohammed Mahfoud

**原文**  [arXiv 2612.06539](https://arxiv.org/abs/2612.06539)　·　[PDF](https://arxiv.org/pdf/2612.06539)

**形式**　中英双语精读 2 页，另附英文原文 12 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D06-dabir-2026-workspace-development.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D06-arXiv-2612.06539.pdf`* — Verbalizable Representations Emerge Before Workspace Functions in Language Models （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 模型内部的词，能先读出再被使用吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

设想向模型提一个两步问题，中间答案从未出现在提示里。我们能否在网络内部看到这个隐藏的中间词？若能看到，模型是否依赖它、能否操控它？作者沿预训练过程考察Pythia模型，报告称经雅可比透镜的可读性最先出现，消融效应较晚出现，类似工作空间的功能始终微弱。他们把三者视为各自独立的发展时间线。

Imagine asking a model a two-step question whose middle answer never appears in the prompt. Can we see that hidden middle word inside the network, and if we can, does the model rely on it or manipulate it? Studying Pythia models across pretraining, the authors report that readability through the Jacobian lens appears first, ablation effects appear later, and workspace-like functions stay weak. They treat these as three separate developmental timelines.

**研究方法 · Method**　原文 2, 10 页

雅可比透镜考察轻推某个隐藏状态会如何改变后续词元的得分，并据此把内部活动转成候选词排序。作者为每个模型与检查点各拟合一个透镜，基于1,000条128词元的WikiText-103序列，作用于深度比例0.35至0.90的固定区段。起始点指至少六道题的目标进入前10且一直保持到训练结束的首个检查点，按随机猜测基准，这一计数的概率低于10⁻³。

The Jacobian lens asks how nudging a hidden state would shift later token scores, and uses these averaged sensitivities to turn hidden activity into a ranked token list. One lens is fit per model and checkpoint, over 1,000 WikiText-103 sequences of 128 tokens, inside a band fixed at depth fractions 0.35 to 0.90. Onset is the first checkpoint where at least six items hit the top 10, a count with chance probability below 10⁻³, sustained to the end.

**关键证据 · Evidence**　原文 7 页

图4中，作者在第143k步的Pythia-6.9B上使用93道多跳题中的90道。pass@25指答案排进前25名候选的题目比例。沿工作区段移除中间词的雅可比透镜方向后，pass@25由0.70降至0.60，而未干预模型与logit透镜消融均保持0.70。前者有10个答案跌出前25、1个进入，后者为跌出2个、进入2个。这说明在该设定下，输出依赖这些方向。

In Figure 4, Pythia-6.9B at step 143k is tested on 90 of the 93 multihop items. Answer pass@25, the fraction of items whose answer ranks in the top 25, drops from 0.70 to 0.60 when the intermediate's Jacobian-lens directions are removed across the band, and stays at 0.70 for the clean model and for logit-lens ablation. Ten answers leave the top 25 and one enters, against two out and two in for the logit lens. Here, output depends on those directions.

**再看一步 · Second result**　原文 6–7 页

图5检验同一批表征是否具备工作空间式功能。在6.9B模型上，三项读出评测都越过阈值，功能测试的成功率却一直很低。写入另一读出方向的探针替换测试至多成功2/81，内省至多2/100，“记在心中”任务停在基线，只有灵活泛化有所上升，达13/169。由于成功按模型输出评分，这把“可读出”与“可写入、可报告”区分开来。

Figure 5 asks whether the same representations act like a workspace. At 6.9B all three measuring readouts cross the bar, yet the functional tests stay at floor. Writing a different readout direction, the probe-swap test, succeeds on at most 2 of 81 items, introspection on at most 2 of 100, and hold-in-mind sits at baseline. Only flexible generalization lifts off, at 13 of 169. Because success is scored on the model's output, this separates readable from writable or reportable.

**结论边界 · Limits**　原文 6–8 页

消融结果还有更简单的解释。图3显示，雅可比透镜与logit透镜的消融都使输出分布的变化（以平均KL散度计）逐渐增大，从早期约10⁻⁵至10⁻³奈特升至第143,000步的10⁻¹至1奈特，且雅可比效应并未稳定超过对照。作者未测试无关方向的消融，拟合得到的雅可比透镜又只与未拟合的logit透镜比较，缺少打乱标签对照，因此部分差距可能来自拟合本身。

The ablation result admits a simpler reading. Figure 3 shows that both Jacobian-lens and logit-lens ablations increasingly shift the output distribution, measured by mean KL divergence, from roughly 10⁻⁵ to 10⁻³ nats early to 10⁻¹ to 1 nat by step 143,000, and the Jacobian effect does not consistently exceed the control. The authors did not test unrelated ablations, and the fitted Jacobian lens faces an unfitted logit lens without a shuffled-label control, so fitting alone may produce part of the gap.

**延伸解读 · Commentary**　本笔记

按我们的解读，拟合透镜只表明中间词对这一特定读取器可及，而logit透镜读出逐渐消退，提示可及性取决于所选读取器。若网络把同一内容冗余地存于多个方向，移除其中一个代价很小，写入一个方向也可能被其余方向压过。此时较弱的消融效应与探针替换失败，既符合被使用但冗余的编码，也符合未被使用的编码，因此复用需要单独的行为证据。

In our interpretation, a fitted lens shows the intermediate is accessible to that particular reader, and the fading logit lens suggests access depends on which reader is chosen. If the network stored the same content redundantly across several directions, removing one direction would cost little and writing one could be overridden by the others. Weak ablation effects and a failed probe-swap would then fit a used but redundant code as well as an unused one, so reuse needs its own behavioral evidence.

</details>

### 一句话结论

在作者追踪的 Pythia 检查点中，中间概念较早就能被读出。消融效应出现较晚，写入、报告等能力则一直很弱。

### 这篇在回答什么问题

设想向模型提一个两步问题，中间答案从未出现在提示里。我们能否在网络内部看到这个隐藏的中间词？若能看到，模型是否依赖它、能否操控它？作者沿预训练过程考察Pythia模型，报告称经雅可比透镜的可读性最先出现，消融效应较晚出现，类似工作空间的功能始终微弱。他们把三者视为各自独立的发展时间线。

### 核心想法和方法

雅可比透镜考察轻推某个隐藏状态会如何改变后续词元的得分，并据此把内部活动转成候选词排序。作者为每个模型与检查点各拟合一个透镜，基于1,000条128词元的WikiText-103序列，作用于深度比例0.35至0.90的固定区段。起始点指至少六道题的目标进入前10且一直保持到训练结束的首个检查点，按随机猜测基准，这一计数的概率低于10⁻³。

### 关键结果

图4中，作者在第143k步的Pythia-6.9B上使用93道多跳题中的90道。pass@25指答案排进前25名候选的题目比例。沿工作区段移除中间词的雅可比透镜方向后，pass@25由0.70降至0.60，而未干预模型与logit透镜消融均保持0.70。前者有10个答案跌出前25、1个进入，后者为跌出2个、进入2个。这说明在该设定下，输出依赖这些方向。

图5检验同一批表征是否具备工作空间式功能。在6.9B模型上，三项读出评测都越过阈值，功能测试的成功率却一直很低。写入另一读出方向的探针替换测试至多成功2/81，内省至多2/100，“记在心中”任务停在基线，只有灵活泛化有所上升，达13/169。由于成功按模型输出评分，这把“可读出”与“可写入、可报告”区分开来。

### 假设和局限

消融结果还有更简单的解释。图3显示，雅可比透镜与logit透镜的消融都使输出分布的变化（以平均KL散度计）逐渐增大，从早期约10⁻⁵至10⁻³奈特升至第143,000步的10⁻¹至1奈特，且雅可比效应并未稳定超过对照。作者未测试无关方向的消融，拟合得到的雅可比透镜又只与未拟合的logit透镜比较，缺少打乱标签对照，因此部分差距可能来自拟合本身。

### 和「SMT / 涌现」课题的关系

[**讨论 01 §10.8**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a98177b081cd228b427a97) 用这篇论文区分可读、影响输出及灵活复用。即使词元标签可以被读出，现有证据仍不足以推出全局工作空间已形成。

### 延伸解读

按我们的解读，拟合透镜只表明中间词对这一特定读取器可及，而logit透镜读出逐渐消退，提示可及性取决于所选读取器。若网络把同一内容冗余地存于多个方向，移除其中一个代价很小，写入一个方向也可能被其余方向压过。此时较弱的消融效应与探针替换失败，既符合被使用但冗余的编码，也符合未被使用的编码，因此复用需要单独的行为证据。

### 阅读指引

先看第 2 页透镜设置和附录的起始判据，再并排看第 6–7 页图 3–5。区分整体输出分布受扰、正确答案排名变化和定向改写成功。

### 术语表

checkpoint　训练检查点。训练过程某一时刻保存的模型。

ablation　消融。在指定层段移除某个方向上的分量。

pass@25　本文指正确答案出现在前 25 个候选中的题目比例。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
