# B10｜Keck et al. 2025｜Impact of symmetry in local learning rules on predictive neural representations and generalization in spatial navigation｜局部学习规则的对称性如何影响预测表征与导航泛化

> Notion 原页：https://www.notion.so/43951f3253a981c2acbdc62f10383c7c

> 🧭 **学习规则对称能否让地图更通用？**  Can a time-symmetric learning rule make a map more reusable?

**Impact of symmetry in local learning rules on predictive neural representations and generalization in spatial navigation**  ·  PLoS Comput. Biol. 2025

Janis Keck, Caswell Barry, Christian F. Doeller, Jürgen Jost

**原文**  [DOI 10.1371/journal.pcbi.1013056](https://doi.org/10.1371/journal.pcbi.1013056)　·　[PDF](https://journals.plos.org/ploscompbiol/article/file?id=10.1371%2Fjournal.pcbi.1013056&type=printable)

**形式**　中英双语精读 2 页，另附英文原文 37 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `B10-keck-2025-symmetry.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `B10-Original.pdf`* — Impact of symmetry in local learning rules on predictive neural representations and generalization in spatial navigation （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 学习规则对称能否让地图更通用？</summary>

**直觉与问题 · Question**　原文 8–9 页

设想动物在环形轨道上先多顺时针跑、后多逆时针跑。经典后继表征（SR，即对未来各状态折扣访问次数的期望）会随习惯而不同。作者通过解析与模拟表明，对时间顺序不敏感的学习规则学到的是正反向转移平均后的SR，两种走法得到同一张图（图2）。他们追问这种对称性是否有助于导航泛化。

Imagine an animal circling a ring track mostly clockwise, then mostly anticlockwise. A standard successor representation (SR), which stores expected discounted future state visits, differs between the two habits. Keck and colleagues show analytically and in simulation that a learning rule insensitive to temporal order learns an SR of a time-averaged transition structure, so both walks yield the same map (Fig 2). They ask whether that symmetry helps navigation generalize.

**研究方法 · Method**　原文 5, 7 页

模型含循环层（类CA3）和前馈层（类CA1）。突触更新为赫布项减去已预测的输入，α加权突触前先于突触后的配对，β加权相反顺序。α=β时规则对时间反转不变。线性平衡分析显示，活动收敛到P(α,β)下的SR，即按α与β比例混合正向与反向转移矩阵（式19–21）。

The model has a recurrent layer, loosely CA3, feeding a feedforward layer, loosely CA1. Each synapse adds a Hebbian term minus the input it already predicts, with α weighting presynaptic-before-postsynaptic pairings and β the reverse order. Setting α = β makes the rule invariant to time reversal. Linear equilibrium analysis shows activities converge to the SR under P(α,β), an α-to-β weighted mix of forward and backward transition matrices (Eq 19–21).

**关键证据 · Evidence**　原文 12–13 页

在网格导航中（图5），智能体先学会到达固定目标，400个回合后目标移动，只能重学奖励向量，SR保持冻结。以每回合步数和次优度（步数减最优步数）衡量，对称智能体（α=β=1/2）在新目标上平均表现更好。改用经典智能体采样的转移训练SR，结果不变（S5图）。均为模拟。

In grid-world navigation (Fig 5), agents learned to reach a fixed target, then after 400 episodes the target moved and only the reward vector could be relearned, with the SR frozen. Measured as steps per episode and as suboptimality (steps minus optimal steps), the symmetric agent (α = β = 1/2) did better on new targets on average. Training the SR on the classical agent's transitions left this unchanged (S5 Fig). All results are simulated.

**再看一步 · Second result**　原文 11, 28 页

在模拟的300 cm直线轨道上，以约15 cm/s向右跑，模型CA1位置野向后移，而采用对称规则的CA3移得更少，定性类似钙成像数据（图4）。4.5节表明恒速v下，后继特征的质心后移v/γ，γ决定预测时间尺度。对称化混合v与−v，位移相互抵消。它还预测跑得越快位移越大。

On a simulated 300 cm linear track run rightward at about 15 cm/s, modelled CA1 fields shifted backward while symmetric-rule CA3 fields shifted less, qualitatively like calcium data (Fig 4). Sect 4.5 shows that for constant velocity v, the successor feature's centre of mass moves back by v/γ, where γ sets the prediction timescale. Symmetrizing mixes velocities v and −v, so the shift cancels. It predicts faster running yields larger shifts.

**结论边界 · Limits**　原文 14, 17 页

泛化优势依赖状态空间对称。在类树状有向图上，从s到s′的步数可能与返回不同（图7），此时经典规则泛化更好。CA3的拟合也有限。作者指出，在新环境中CA3与CA1位置野都会移动，因此熟悉程度或强度与对称性都在变化的可塑性，也可能在没有固定对称规则时解释稳定性。

The generalization benefit assumes a symmetric state space. On a directed tree-like graph, where reaching s′ from s may take a different number of steps than the return (Fig 7), the classical rule generalized better. The CA3 match is also limited. The authors note that CA3 and CA1 fields both shift in novel environments, so familiarity or plasticity varying in strength and symmetry could account for stability without a fixed symmetric rule.

**延伸解读 · Commentary**　本笔记

我们的解读。对称SR像一种共享几何，较少受当前策略塑造，于是同一运算“价值=SR·奖励”只需重学奖励读出即可跨目标复用。复用成立的前提是智能体按设计线性读取SR，且规则偏置与空间相符。在大脑中仅凭可解码不能说明被使用，而调节α与β的可塑性可能决定哪些运算能迁移。

Our interpretation. The symmetric SR acts like a shared geometry less shaped by the current policy, so one fixed operation, value = SR·reward, can be reused across targets by relearning only the reward readout. Reuse works when the agent reads the SR linearly by design and the rule's bias matches the space. In brains, decodability alone would not show such use, and plasticity that tunes α and β could decide which operations transfer.

</details>

### 一句话结论

在文中的预测地图模型里，对称学习规则能在某些双向环境中改善换目标后的泛化，在不对称环境中却可能损失有用的方向信息。

### 这篇在回答什么问题

设想动物在环形轨道上先多顺时针跑、后多逆时针跑。经典后继表征（SR，即对未来各状态折扣访问次数的期望）会随习惯而不同。作者通过解析与模拟表明，对时间顺序不敏感的学习规则学到的是正反向转移平均后的SR，两种走法得到同一张图（图2）。他们追问这种对称性是否有助于导航泛化。

### 核心想法和方法

模型含循环层（类CA3）和前馈层（类CA1）。突触更新为赫布项减去已预测的输入，α加权突触前先于突触后的配对，β加权相反顺序。α=β时规则对时间反转不变。线性平衡分析显示，活动收敛到P(α,β)下的SR，即按α与β比例混合正向与反向转移矩阵（式19–21）。

### 关键结果

在网格导航中（图5），智能体先学会到达固定目标，400个回合后目标移动，只能重学奖励向量，SR保持冻结。以每回合步数和次优度（步数减最优步数）衡量，对称智能体（α=β=1/2）在新目标上平均表现更好。改用经典智能体采样的转移训练SR，结果不变（S5图）。均为模拟。

在模拟的300 cm直线轨道上，以约15 cm/s向右跑，模型CA1位置野向后移，而采用对称规则的CA3移得更少，定性类似钙成像数据（图4）。4.5节表明恒速v下，后继特征的质心后移v/γ，γ决定预测时间尺度。对称化混合v与−v，位移相互抵消。它还预测跑得越快位移越大。

### 假设和局限

泛化优势依赖状态空间对称。在类树状有向图上，从s到s′的步数可能与返回不同（图7），此时经典规则泛化更好。CA3的拟合也有限。作者指出，在新环境中CA3与CA1位置野都会移动，因此熟悉程度或强度与对称性都在变化的可塑性，也可能在没有固定对称规则时解释稳定性。

### 和「SMT / 涌现」课题的关系

可与第 8 节 M 的对称和反对称部分逐项对照。去掉方向有时保留了可迁移的邻接，有时会把单向通道错误地看成双向。证据来自理论和模拟。

### 延伸解读

我们的解读。对称SR像一种共享几何，较少受当前策略塑造，于是同一运算“价值=SR·奖励”只需重学奖励读出即可跨目标复用。复用成立的前提是智能体按设计线性读取SR，且规则偏置与空间相符。在大脑中仅凭可解码不能说明被使用，而调节α与β的可塑性可能决定哪些运算能迁移。

### 阅读指引

先看学习规则如何改变转移矩阵，再读图 5 和补充图 S5。对比换目标与改变通行方向这两类变化。

### 术语表

successor representation　后继表征，表示从一个状态出发未来访问各状态的折扣期望。

symmetrization　对称化，结合前向和反向转移。

generalization　泛化，在目标或条件改变后沿用已有表征。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981f8815ef9ff3df7e7b3)
