# D10｜Gupta et al. 2026｜Spokes, not a Ring: Revisiting the Weekday Manifold in Language Models｜重新审视语言模型的星期流形

> Notion 原页：https://www.notion.so/43951f3253a98114a726c0de2c554e30

> 🧭 **星期之环的两天之间有含义吗？**  Does the weekday ring mean anything between the days?

**Spokes, not a Ring: Revisiting the Weekday Manifold in Language Models**  ·  arXiv 2026

Diksha Gupta, Rieke Fruengel, Stefan Heimersheim

**原文**  [arXiv 2610.37796](https://arxiv.org/abs/2610.37796)　·　[PDF](https://arxiv.org/pdf/2610.37796)

**形式**　中英双语精读 2 页，另附英文原文 23 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D10-gupta-2026-weekday.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D10-Original.pdf`* — Spokes, not a Ring: Revisiting the Weekday Manifold in Language Models （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 星期之环的两天之间有含义吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

当模型把周一到周日排成整齐的圆，周二与周三之间的中点是否表示“周二深夜”这类中间含义？作者认为在Llama-3.1-8B中基本没有。证据更支持沿圆排列的七个离散状态，作者称之为辐条，连续环的解释得到的支持较弱。在作者看来，两天之间的拟合曲线只是插值，未必承载语义。

When a model places Monday through Sunday on a neat circle, does the point halfway between Tuesday and Wednesday mean anything, such as Tuesday night? The authors argue that in Llama-3.1-8B it largely does not. Their evidence favours seven discrete states arranged in a circle, which they call spokes, over a continuous ring. In their view, the fitted curve between days is interpolation that need not carry meaning.

**研究方法 · Method**　原文 3, 13 页

作者把每个星期几的残差流激活平均成七个质心，再用周期三次样条σ(u)连成环。转向时在第2层把激活a换成a+σ(u)−c_s，c_s为提示本身那天的质心。他们在极坐标点µ+r(σ(u)−µ)处计算第28层残差对第2层激活的雅可比矩阵Frobenius范数，衡量微小扰动向下游传播的强弱。

The authors average residual-stream activations for each weekday into seven centroids and join them with a periodic cubic spline σ(u). Steering at layer 2 replaces an activation a with a + σ(u) − c_s, where c_s is the centroid of the prompt's own day. At polar points µ + r(σ(u) − µ), they compute the Frobenius norm of the Jacobian of the layer-28 residual with respect to the layer-2 activation, measuring how strongly small nudges propagate downstream.

**关键证据 · Evidence**　原文 5, 7 页

图2C检验弧段是否编码时刻。在12个承载句中，把星期词元激活沿环推向相邻一天至多一半，预测小时变化小于0.02 h，等ℓ2范数的随机正交推动小于0.03 h。等范数的环外“晚减早”方向则使预测小时移动−1.8 h和+1.1 h。可见环内移动似乎不携带模型所用的小时信息。

Figure 2C tests whether the arcs encode time of day. Across 12 carrier prompts, steering the weekday token along the ring up to halfway toward a neighbouring day shifts the predicted hour by less than 0.02 h, and a norm-matched random orthogonal push by less than 0.03 h. A norm-matched off-ring late–early direction shifts it by −1.8 h and +1.1 h. In-plane movement thus appears not to carry hour information the model uses.

**再看一步 · Second result**　原文 7–8 页

图3检验两日间的不确定性是否填满弧段。用频率副词提示从“总在A日”渐变到“总在B日”，激活始终靠近两个候选辐条。均等时平均归一化半径比确定提示小21–27%，例如相隔两天时从0.56降到0.43，与最近辐条的角度偏移基本不变（0.19对0.22天）。不确定性更像沿辐条缩短幅度。

Figure 3 asks whether uncertainty between two days fills the arc. With frequency-adverb prompts ranging from always on day A to always on day B, activations stay near the two candidate spokes. At an even split the mean normalised radius is 21–27% smaller than for committed prompts, for example 0.56 to 0.43 for days two apart, while angular offset from the nearest spoke barely changes (0.19 versus 0.22 days). Uncertainty looks like shrinking magnitude along a spoke.

**结论边界 · Limits**　原文 9, 17, 20 页

该诊断假设低雅可比范数代表分布内激活，作者承认仍待验证。另一解释是输出词元结构塑造了图样。把14个星期词元的logit设为负无穷后信号减弱但七个峰仍在（图8B），说明logit有贡献而不足以解释全部。GPT-2 XL中对比主要在切向（1.34×），其余增益约为1.00×。颜色等连续概念可能表现不同。

The diagnostic assumes that low Jacobian norm marks in-distribution activations, which the authors say still needs validation. An alternative is that output-token structure shapes the pattern. Masking the 14 weekday logits weakens the signal while seven peaks remain (Figure 8B), so logits contribute without explaining everything. In GPT-2 XL the contrast is mainly tangential (1.34×), with other gains near 1.00×. Continuous concepts such as colour may behave differently.

**延伸解读 · Commentary**　本笔记

我们的解读。图4显示语境把七个星期表征一起平移，相对布局基本保留，均值相减后同日散布从0.65降到0.23个环半径。保留的布局可能让同一下游运算如“推到下一天”在各语境中复用。但图7B显示星期词元处的转向只在较早层有效，复用可能依赖层深，几何本身也不能证明运算真在使用它。

Our interpretation. Figure 4 suggests context shifts all seven weekdays by a shared offset while largely preserving their layout, with within-weekday scatter falling from 0.65 to 0.23 ring radii after mean subtraction. A preserved layout could let one downstream operation, such as stepping to the next day, be reused across contexts. Yet Figure 7B shows weekday-token steering works only in earlier layers, so reuse may depend on depth, and geometry alone does not show that any operation uses it.

</details>

### 一句话结论

在作者考察的星期任务上，激活虽围成一圈，沿圆移动时的行为却更像在七个离散状态间切换。

### 这篇在回答什么问题

当模型把周一到周日排成整齐的圆，周二与周三之间的中点是否表示“周二深夜”这类中间含义？作者认为在Llama-3.1-8B中基本没有。证据更支持沿圆排列的七个离散状态，作者称之为辐条，连续环的解释得到的支持较弱。在作者看来，两天之间的拟合曲线只是插值，未必承载语义。

### 核心想法和方法

作者把每个星期几的残差流激活平均成七个质心，再用周期三次样条σ(u)连成环。转向时在第2层把激活a换成a+σ(u)−c_s，c_s为提示本身那天的质心。他们在极坐标点µ+r(σ(u)−µ)处计算第28层残差对第2层激活的雅可比矩阵Frobenius范数，衡量微小扰动向下游传播的强弱。

### 关键结果

图2C检验弧段是否编码时刻。在12个承载句中，把星期词元激活沿环推向相邻一天至多一半，预测小时变化小于0.02 h，等ℓ2范数的随机正交推动小于0.03 h。等范数的环外“晚减早”方向则使预测小时移动−1.8 h和+1.1 h。可见环内移动似乎不携带模型所用的小时信息。

图3检验两日间的不确定性是否填满弧段。用频率副词提示从“总在A日”渐变到“总在B日”，激活始终靠近两个候选辐条。均等时平均归一化半径比确定提示小21–27%，例如相隔两天时从0.56降到0.43，与最近辐条的角度偏移基本不变（0.19对0.22天）。不确定性更像沿辐条缩短幅度。

### 假设和局限

该诊断假设低雅可比范数代表分布内激活，作者承认仍待验证。另一解释是输出词元结构塑造了图样。把14个星期词元的logit设为负无穷后信号减弱但七个峰仍在（图8B），说明logit有贡献而不足以解释全部。GPT-2 XL中对比主要在切向（1.34×），其余增益约为1.00×。颜色等连续概念可能表现不同。

### 和「SMT / 涌现」课题的关系

第 5 节的圆可以只是状态排列方式。对照 D08 的平面干预，区分能改变星期标签与能在两个标签之间连续插值。

### 延伸解读

我们的解读。图4显示语境把七个星期表征一起平移，相对布局基本保留，均值相减后同日散布从0.65降到0.23个环半径。保留的布局可能让同一下游运算如“推到下一天”在各语境中复用。但图7B显示星期词元处的转向只在较早层有效，复用可能依赖层深，几何本身也不能证明运算真在使用它。

### 阅读指引

从图 2C 的时刻读出入手，再看图 3 的不确定性。比较半径、角度和环外方向各自控制什么。

### 术语表

manifold steering　沿候选流形改变激活。

local sensitivity　局部敏感度，微小扰动引起的输出变化。

spoke　辐条，指向某个星期标签的径向结构。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981689503c5ade95861ab)
