# D08｜Engels et al. 2025｜Not All Language Model Features Are One-Dimensionally Linear｜语言模型中的特征可以是多维的

> Notion 原页：https://www.notion.so/43951f3253a9815d9bfae9203c1d093c

> 🧭 **星期为何在模型里绕成一个圆？**  Why do language models store weekdays on a circle?

**Not All Language Model Features Are One-Dimensionally Linear**  ·  ICLR 2025

Joshua Engels, Eric J. Michaud, Isaac Liao, Wes Gurnee, Max Tegmark

**原文**  [arXiv 2405.14860](https://arxiv.org/abs/2405.14860)　·　[PDF](https://arxiv.org/pdf/2405.14860)

**形式**　中英双语精读 2 页，另附英文原文 32 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D08-engels-2025-multidimensional.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D08-Original.pdf`* — Not All Language Model Features Are One-Dimensionally Linear （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 星期为何在模型里绕成一个圆？</summary>

**直觉与问题 · Question**　原文 2, 7 页

作者主张，大语言模型中并非所有特征都是单一方向。试想周六再过两天是周几，答案要越过周日绕回周一，这种循环关系放在一条直线上很别扭。论文在GPT-2和Mistral 7B中发现星期与月份按顺序排成圆圈（图1），并进一步追问模型是否真的用这些圆来计算。

The authors argue that not every language model feature is a single direction. Ask what day comes two days after Saturday. The answer passes Sunday and wraps back to Monday, a cyclic relation that sits awkwardly on a line. In GPT-2 and Mistral 7B they find weekdays and months arranged in order around circles (Fig. 1), then ask whether models actually compute with these circles.

**研究方法 · Method**　原文 4, 6 页

定义2称特征可约，指旋转平移后其分布能拆成独立的两部分，或拆成从不同时出现的混合。定义3放宽为两个指标。S(f)取各旋转下两轴互信息的最小值，Mε(f)计投影落入零附近窄带的最大比例，前者高、后者低即更不可约。方法是按余弦相似度聚类稀疏自编码器字典元素，只用簇内元素重建激活再检验。

Definition 2 calls a feature reducible if a rotation and shift splits its distribution into independent parts or into parts that never co-occur. Definition 3 softens this into two scores, S(f), the minimum mutual information between axes over rotations, and Mε(f), the largest fraction of points projecting near zero. High S and low Mε suggest irreducibility. The method clusters sparse autoencoder (SAE) dictionary elements by cosine similarity and rebuilds activations from each cluster alone.

**关键证据 · Evidence**　原文 9–10 页

图8给出关键比较。在Mistral 7B星期任务中，于第8层SAE聚类得到的平面内干预，平均logit差为−2.01，逐层训练的圆形探针为−2.58，越负表示输出越偏向目标日。移到第6层时，第8层SAE探针仍为−2.32，第8层圆形探针仅为0.029。这说明改写该平面能改变预测，且跨层更稳健。

Fig. 8 gives the sharpest comparison. On Mistral 7B Weekdays, intervening within the layer-8 plane found by SAE clustering yields an average logit difference of −2.01, versus −2.58 for a circular probe trained per layer. More negative means the output shifted further toward the target day. Applied at layer 6, the layer-8 SAE probe still gives −2.32, while the layer-8 circular probe gives 0.029. Editing this plane changes predictions and transfers across layers more robustly.

**再看一步 · Second result**　原文 9–10 页

图7做了分布外干预。在Mistral第5层，作者让圆形子空间中的点扫遍不同半径r与角度θ，记录得分最高的日子。答案大体随角度而变，提示星期编码在角度中。图9补充连续性，很早与很晚的周五在圆上分别偏向周四与周六。这比单纯看到圆形更进一步，提示下游计算依赖的是哪种坐标。

Fig. 7 tests off-distribution points. At Mistral layer 5, the authors sweep radius r and angle θ inside the circular subspace and record the top-scoring day. The answer mostly tracks angle, suggesting weekday is encoded in angle. Fig. 9 adds continuity, with very early and very late Friday shifted toward Thursday and Saturday on the circle. This goes beyond seeing a circle, since it hints at which coordinate downstream computation relies on.

**结论边界 · Limits**　原文 7, 10 页

不可约性定义纯属统计，并不基于干预，放宽后的指标还带有主观程度。真实反例是GPT-2，它同样有星期圆，却只答对8/49与10/144（表1），可见能读出的几何未必被任务使用。另一种解释是对其余维度做均值消融也压制了后备通路，放大了圆的表观充分性，圆形子空间未必是唯一载体。

The irreducibility definitions are purely statistical rather than intervention-based, and their relaxed scores carry a somewhat subjective degree. A real failure case is GPT-2, which has weekday circles yet scores only 8/49 and 10/144 (Table 1), so readable geometry need not be used by the task. Alternatively, average-ablating the remaining dimensions may also suppress backup pathways, inflating the circle's apparent sufficiency. The circular subspace need not be the only carrier.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。若星期与月份都落在圆上，再过β天就可能实现为同一种角度旋转，只需改换周期。SAE平面在相邻层仍可干预，提示同一坐标能被多处计算共用。但论文未显示两个圆共享电路，GPT-2也说明有表示未必有可用运算。复用还需读取该坐标的下游机制，可塑性或许主要调整这一读出端。

This is our interpretation. If weekdays and months both lie on circles, adding β could be one rotation in angle with only the period changed. The SAE plane staying effective at neighboring layers hints that one coordinate can serve several computations. Yet the paper shows no shared circuit across the two circles, and GPT-2 shows representation without a usable operation. Reuse also requires downstream machinery that reads this coordinate, which plasticity may mainly tune.

</details>

### 一句话结论

星期和月份等特征可以分布在多维平面里。改变某些平面内的激活能按预期改变模型的答案。

### 这篇在回答什么问题

作者主张，大语言模型中并非所有特征都是单一方向。试想周六再过两天是周几，答案要越过周日绕回周一，这种循环关系放在一条直线上很别扭。论文在GPT-2和Mistral 7B中发现星期与月份按顺序排成圆圈（图1），并进一步追问模型是否真的用这些圆来计算。

### 核心想法和方法

定义2称特征可约，指旋转平移后其分布能拆成独立的两部分，或拆成从不同时出现的混合。定义3放宽为两个指标。S(f)取各旋转下两轴互信息的最小值，Mε(f)计投影落入零附近窄带的最大比例，前者高、后者低即更不可约。方法是按余弦相似度聚类稀疏自编码器字典元素，只用簇内元素重建激活再检验。

### 关键结果

图8给出关键比较。在Mistral 7B星期任务中，于第8层SAE聚类得到的平面内干预，平均logit差为−2.01，逐层训练的圆形探针为−2.58，越负表示输出越偏向目标日。移到第6层时，第8层SAE探针仍为−2.32，第8层圆形探针仅为0.029。这说明改写该平面能改变预测，且跨层更稳健。

图7做了分布外干预。在Mistral第5层，作者让圆形子空间中的点扫遍不同半径r与角度θ，记录得分最高的日子。答案大体随角度而变，提示星期编码在角度中。图9补充连续性，很早与很晚的周五在圆上分别偏向周四与周六。这比单纯看到圆形更进一步，提示下游计算依赖的是哪种坐标。

### 假设和局限

不可约性定义纯属统计，并不基于干预，放宽后的指标还带有主观程度。真实反例是GPT-2，它同样有星期圆，却只答对8/49与10/144（表1），可见能读出的几何未必被任务使用。另一种解释是对其余维度做均值消融也压制了后备通路，放大了圆的表观充分性，圆形子空间未必是唯一载体。

### 和「SMT / 涌现」课题的关系

先区分能否干预一个星期标签、相邻标签之间是否连续，以及模型是否真的在圆上加减。后两个问题分别由 D10 和 D09 追问。

### 延伸解读

以下为我们的解读。若星期与月份都落在圆上，再过β天就可能实现为同一种角度旋转，只需改换周期。SAE平面在相邻层仍可干预，提示同一坐标能被多处计算共用。但论文未显示两个圆共享电路，GPT-2也说明有表示未必有可用运算。复用还需读取该坐标的下游机制，可塑性或许主要调整这一读出端。

### 阅读指引

先看星期和月份的聚类，再把图 7 的角度干预与图 8 的跨层结果并排看。最后对照 D10 的时间和不确定性对照。

### 术语表

multidimensional feature　多维特征，描述它需要多个联合坐标。

circular probe　圆形探针，估计周期变量对应的角度。

logit difference　两个候选词元在 softmax 前的分数差。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981acac93de5f69773f70)
