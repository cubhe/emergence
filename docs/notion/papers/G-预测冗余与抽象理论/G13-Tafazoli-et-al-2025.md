# G13｜Tafazoli et al. 2025｜Building compositional tasks with shared neural subspaces｜利用共享神经子空间组合认知任务

> Notion 原页：https://www.notion.so/43951f3253a9812db842eef91d6df4c7

> 🧭 **猴子会在不同任务中复用哪些神经子空间？**  Which neural subspaces do monkeys reuse across tasks?

**Building compositional tasks with shared neural subspaces**  ·  Nature · online 2025 / issue 2026

Sina Tafazoli, Flora M. Bouchacourt, Adel Ardalan, Nikola T. Markov, Motoaki Uchimura, Marcelo G. Mattar, Nathaniel D. Daw, Timothy J. Buschman

**原文**  [DOI 10.1038/s41586-025-09805-2](https://doi.org/10.1038/s41586-025-09805-2)　·　[PDF](https://www.nature.com/articles/s41586-025-09805-2.pdf)

**形式**　中英双语精读 2 页，另附英文原文 36 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `G13-tafazoli-2025-subspaces.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G13-Original.pdf`* — Building compositional tasks with shared neural subspaces （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 猴子会在不同任务中复用哪些神经子空间？</summary>

**直觉与问题 · Question**　原文 1 页

作者问大脑是否像多任务神经网络那样跨任务复用组件。关键谜题是C1任务，猴子要像C2那样判断形变刺激是红还是绿，又要像S1那样在轴1上做眼跳作答。如果C1由这两个子任务拼成，前额叶活动就应复用C2的颜色子空间和S1的运动子空间。

The authors ask whether the brain reuses parts across tasks the way multitask networks do. Their puzzle is the C1 task. Monkeys judge a morph stimulus as red or green, as in C2, but answer with saccades on axis 1, as in S1. If C1 is assembled from those two subtasks, prefrontal activity should reuse a colour subspace from C2 and a motor subspace from S1.

**研究方法 · Method**　原文 3, 14 页

两只猴子在无提示下于S1、C1、C2间切换，记录五个脑区，LPFC有480个神经元。跨会话的神经元拼成伪群体。线性分类器f(x)=wᵀx+b学得权重向量w，其方向界定颜色、形状或反应子空间。关键做法是跨任务测试，即在一个任务训练、在另一任务解码，并先减去各任务的平均放电率。

Two monkeys switched between S1, C1 and C2 without cues while the team recorded five regions, including 480 LPFC neurons. Neurons pooled across sessions form a pseudopopulation. A linear classifier f(x)=wᵀx+b learns a weight vector w, and the direction of w defines a subspace for colour, shape or response. The key move is cross-task testing, training in one task and decoding in another after subtracting each task's mean firing rate.

**关键证据 · Evidence**　原文 4, 5 页

图3c–e检验在单个C1试次中，用C2训练的颜色解码器读数能否预测用S1训练的反应解码器读数。颜色编码领先于轴1反应编码时相关最强，拟合中心位于眼跳开始前36毫秒。轴2对应中心在眼跳开始后8毫秒，未见预测。这在时间和任务上把子空间联系起来，但仍属相关，不能证明因果传递。

Fig. 3c–e asks whether, on single C1 trials, colour encoding from a C2-trained decoder predicts response encoding from an S1-trained decoder. Correlation peaked when colour encoding led axis‑1 response encoding, with the fitted centre 36 ms before saccade start. For axis 2 the centre sat 8 ms after saccade start, and no prediction was found. This links subspaces in time and by task, yet it remains correlational and cannot show causal routing.

**再看一步 · Second result**　原文 5, 31 页

图4追踪S1–C2–C1序列中的任务发现。注视期任务解码器读数被当作信念估计。随信念转向C1，跨任务颜色解码在第40至110试次由64%升至69%，并与信念强度相关（P = 0.0478）。扩展数据图9c中C1与C2颜色轴夹角由区组初的82.27°降至末尾的71.23°，表明对齐在发现中形成。

Fig. 4 tracks task discovery after an S1–C2–C1 sequence. A task decoder applied to fixation-period activity serves as a neural estimate of belief. As belief shifted toward C1, cross-task colour decoding rose from 64% to 69% between trials 40 and 110, and this rise tracked belief strength (P = 0.0478). Extended Data Fig. 9c shows the C1–C2 colour-axis angle falling from 82.27° at block start to 71.23° at block end. Alignment thus emerges during discovery.

**结论边界 · Limits**　原文 5, 15 页

证据均为相关与解码。线性解码只表明信息可从伪群体线性读出，未表明下游回路使用它，研究也无干预。逐试次传递分析仅用猴Si的63个LPFC神经元。真实缺口在于C1–C2–C1区组行为改善时，LPFC共享颜色解码持平，由63%到62%。作者以FEF颜色信息增加作试探性解释。

All evidence is correlational and decoder-based. A linear decoder shows information is linearly readable from a pseudopopulation and says nothing about whether downstream circuits use it. No perturbation was performed. The trial-by-trial transfer analysis used 63 LPFC neurons from monkey Si only. In one real gap, behaviour improved during C1–C2–C1 blocks while LPFC shared colour decoding stayed flat, 63% to 62%. The authors point to rising FEF colour information, a tentative account.

**延伸解读 · Commentary**　本笔记

我们的解读是，共享子空间的价值在于定义在某一轴上的操作可在该轴再现处重新使用。C1中颜色到轴1的映射或可复用S1已有的运动读出，信念主要调节现有轴的增益。若如此，可塑性可局限于相关方向，与作者推测一致。但仅凭共享可解码性，仍无法确定下游权重是否真被复用。

Our interpretation is that shared subspaces matter because an operation defined on one axis can be reapplied wherever that axis reappears. Here a colour-to-axis‑1 mapping in C1 could reuse the motor readout already serving S1, and belief would mainly adjust gains on existing axes. If so, plasticity could stay confined to relevant directions, as the authors suggest. Shared decodability alone would still leave open whether the same downstream weights are actually reused.

</details>

### 一句话结论

猴子切换任务时，部分神经群体可以重新使用与共同感觉或动作成分有关的子空间。

### 这篇在回答什么问题

作者问大脑是否像多任务神经网络那样跨任务复用组件。关键谜题是C1任务，猴子要像C2那样判断形变刺激是红还是绿，又要像S1那样在轴1上做眼跳作答。如果C1由这两个子任务拼成，前额叶活动就应复用C2的颜色子空间和S1的运动子空间。

### 核心想法和方法

两只猴子在无提示下于S1、C1、C2间切换，记录五个脑区，LPFC有480个神经元。跨会话的神经元拼成伪群体。线性分类器f(x)=wᵀx+b学得权重向量w，其方向界定颜色、形状或反应子空间。关键做法是跨任务测试，即在一个任务训练、在另一任务解码，并先减去各任务的平均放电率。

### 关键结果

图3c–e检验在单个C1试次中，用C2训练的颜色解码器读数能否预测用S1训练的反应解码器读数。颜色编码领先于轴1反应编码时相关最强，拟合中心位于眼跳开始前36毫秒。轴2对应中心在眼跳开始后8毫秒，未见预测。这在时间和任务上把子空间联系起来，但仍属相关，不能证明因果传递。

图4追踪S1–C2–C1序列中的任务发现。注视期任务解码器读数被当作信念估计。随信念转向C1，跨任务颜色解码在第40至110试次由64%升至69%，并与信念强度相关（P = 0.0478）。扩展数据图9c中C1与C2颜色轴夹角由区组初的82.27°降至末尾的71.23°，表明对齐在发现中形成。

### 假设和局限

证据均为相关与解码。线性解码只表明信息可从伪群体线性读出，未表明下游回路使用它，研究也无干预。逐试次传递分析仅用猴Si的63个LPFC神经元。真实缺口在于C1–C2–C1区组行为改善时，LPFC共享颜色解码持平，由63%到62%。作者以FEF颜色信息增加作试探性解释。

### 和「SMT / 涌现」课题的关系

第 7 节关注任务共享。比较同一颜色在两种映射下的编码和动作表征，能把共同读出与具体任务所需的更新分开。在线发表为 2025 年，正式卷期为 2026 年。

### 延伸解读

我们的解读是，共享子空间的价值在于定义在某一轴上的操作可在该轴再现处重新使用。C1中颜色到轴1的映射或可复用S1已有的运动读出，信念主要调节现有轴的增益。若如此，可塑性可局限于相关方向，与作者推测一致。但仅凭共享可解码性，仍无法确定下游权重是否真被复用。

### 阅读指引

先用任务示意图辨清 C1、C2、S1 复用哪些感觉和动作，再看图 3 的时间关系与图 4 的任务切换。

### 术语表

neural subspace　神经子空间，群体活动中承载某一类变量的方向集合。

task belief　任务信念，动物当前认为自己正在执行的规则。

compositionality　组合性，将已有任务成分组合使用。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981779750ef1a52751c89)
