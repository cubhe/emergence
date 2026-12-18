# C12｜Singer et al. 2023｜Hierarchical temporal prediction captures motion processing along the visual pathway｜分层时间预测如何解释视觉通路中的运动加工

> Notion 原页：https://www.notion.so/43951f3253a981ae90f2f78506c40df9

> 🧭 **逐层预测未来，能否重现视觉通路的运动调谐？**  Can stacked future prediction recreate motion tuning in vision?

**Hierarchical temporal prediction captures motion processing along the visual pathway**  ·  eLife 2023

Yosef Singer, Luke C. L. Taylor, Ben D. B. Willmore, Andrew J. King, Nicol S. Harper

**原文**  [DOI 10.7554/eLife.52599](https://doi.org/10.7554/eLife.52599)　·　[PDF](https://cdn.elifesciences.org/articles/52599/elife-52599-v1.pdf)

**形式**　中英双语精读 2 页，另附英文原文 74 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `C12-singer-2023-temporal-prediction.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `C12-Original.pdf`* — Hierarchical temporal prediction captures motion processing along the visual pathway （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 逐层预测未来，能否重现视觉通路的运动调谐？</summary>

**直觉与问题 · Question**　原文 3, 12 页

设想一个网络只学一件事，即用过去的输入猜测下一帧（40毫秒）。作者主张，把这样的预测器逐层堆叠，就会依次出现中心-外周单元、方向调谐的简单细胞、相位不变的复杂细胞，以及少数图案运动单元。论点针对的是调谐出现的先后顺序，作者明确不把任何一层对应到特定脑区。

Imagine a network that only learns to guess the next frame, 40 ms ahead, from its own recent input. The authors argue that stacking such predictors is enough to produce, in order, center-surround units, direction-tuned simple cells, phase-invariant complex cells and a few pattern-motion units. The claim concerns the order in which tuning appears across stacks. The authors explicitly avoid mapping any stack onto a specific brain area.

**研究方法 · Method**　原文 51–52 页

每一层是单隐层卷积网络。隐藏活动 h = f(W∗u + b) 读取输入 u 的过去五个时间步，其中 f 为整流函数，再由线性映射 M 预测下一步。损失是预测误差平方加权重的 L1 惩罚（式1–3）。各层依次单独训练，新层预测下层冻结后的隐藏活动，因此向上传递的是预测特征，这与传递误差的预测编码不同。

Each stack is a one-hidden-layer convolutional network. Hidden activity h = f(W∗u + b), with f a rectifier, reads five past steps of input u, and a linear map M must predict the next step. The loss is squared prediction error plus an L1 weight penalty (Equations 1–3). Stacks are trained one at a time. Each stack predicts the frozen hidden activity below, so features, unlike error in predictive coding, are passed upward.

**关键证据 · Evidence**　原文 23–24, 61, 66 页

图9b检验模型能否预测猕猴观看影片时 V1 的 23 组多单元记录。指标是CCnorm，即按神经噪声归一化的相关系数，来自对模型活动500个主成分的交叉验证线性-非线性读出。时间预测模型优于BWT、PredNet、稀疏自编码器和慢特征模型（自助法，p≤1.6×10⁻²），与有监督的VGG无显著差异。这只确立读出层面的拟合，不代表机制相同或被因果使用。

Figure 9b tests prediction of 23 multi-unit recordings in macaque V1 during movie viewing. The score is CCnorm, a correlation normalized by neural noise. It comes from a cross-validated linear-nonlinear readout of 500 principal components of model activity. The temporal prediction model beat BWT, PredNet, sparse autoencoder and slowness models (bootstrap, p ≤ 1.6×10⁻²) and did not differ significantly from supervised VGG. This establishes readout-level fit, not shared mechanism or causal use.

**再看一步 · Second result**　原文 20–22 页

消融实验把结构和目标分开。结构相同但改为重建当前输入时，第一层感受野失去时间结构，简单细胞数约为标准模型的2%，没有复杂细胞或图案运动单元（图6补充图3–4）。打乱训练帧序后，中心-外周调谐仍在，时间不对称消失，简单与复杂样单元分别约为标准模型的4%和13%。在此设定内，未来目标和时间统计都很重要。

Ablations separate architecture from objective. Identical stacks trained to reproduce the present input gave first-stack fields without temporal structure, about 2% as many simple cells as the standard model, and no complex or pattern-motion units (Figure 6 – figure supplements 3–4). Shuffling training frames kept center-surround tuning but removed temporal asymmetry, leaving simple- and complex-like units at about 4% and 13% of standard. Within this setup, the future target and temporal statistics matter.

**结论边界 · Limits**　原文 19, 62 页

图案运动调谐（图8）是最薄弱的结果。第四层37个方向选择单元中仅3个（8%）具图案选择性，而MT中约为23%，加入人工平移后才增至19个。电影比较还存在混杂因素。PredNet沿用在每秒10帧KITTI驾驶视频上预训练的版本，时间预测模型则用作者自摄电影重新训练，因此差距可能部分来自数据和实现差异。

Pattern-motion tuning (Figure 8) is the thinnest result. Only 3 of 37 direction-selective stack-4 units (8%) were pattern-selective, against about 23% reported for MT, and the count rose to 19 only after artificial panning was added. The movie comparison has a confound. PredNet was used as pretrained on 10 frames-per-second KITTI driving footage, whereas the temporal prediction model was retrained on the authors' movies, so data and implementation may explain part of the gap.

**延伸解读 · Commentary**　本笔记

以下是我们的解读。输入只是未滤波的原始像素，模型约束包括卷积、L1布线代价、五步时间窗和单步前瞻目标。方向与图案选择性出现在习得变换中，但它们是用光栅和叠加光栅测得的调谐，论文未检验其是否构成预测几何中的速度坐标。图9表明V1反应可由这些特征读出，这不等于被下游使用。VGG则含有标签带来的任务先验。

Our interpretation. The given input is raw, unfiltered pixels, and design constraints include convolution, an L1 wiring cost, a five-step window and a one-step-ahead target. Direction and pattern selectivity arise inside learned transformations. They are tuning probed with gratings and plaids, untested as velocity coordinates in a predictive geometry. Figure 9 shows V1 is predictable from these features, short of downstream use, while VGG embeds a label-based task prior.

</details>

### 一句话结论

逐层预测下一级活动的下一时刻，能产生部分近似视觉通路的运动调谐。神经响应拟合、方向选择性与下游使用仍需分开讨论。

### 这篇在回答什么问题

设想一个网络只学一件事，即用过去的输入猜测下一帧（40毫秒）。作者主张，把这样的预测器逐层堆叠，就会依次出现中心-外周单元、方向调谐的简单细胞、相位不变的复杂细胞，以及少数图案运动单元。论点针对的是调谐出现的先后顺序，作者明确不把任何一层对应到特定脑区。

### 核心想法和方法

每一层是单隐层卷积网络。隐藏活动 h = f(W∗u + b) 读取输入 u 的过去五个时间步，其中 f 为整流函数，再由线性映射 M 预测下一步。损失是预测误差平方加权重的 L1 惩罚（式1–3）。各层依次单独训练，新层预测下层冻结后的隐藏活动，因此向上传递的是预测特征，这与传递误差的预测编码不同。

### 关键结果

图9b检验模型能否预测猕猴观看影片时 V1 的 23 组多单元记录。指标是CCnorm，即按神经噪声归一化的相关系数，来自对模型活动500个主成分的交叉验证线性-非线性读出。时间预测模型优于BWT、PredNet、稀疏自编码器和慢特征模型（自助法，p≤1.6×10⁻²），与有监督的VGG无显著差异。这只确立读出层面的拟合，不代表机制相同或被因果使用。

消融实验把结构和目标分开。结构相同但改为重建当前输入时，第一层感受野失去时间结构，简单细胞数约为标准模型的2%，没有复杂细胞或图案运动单元（图6补充图3–4）。打乱训练帧序后，中心-外周调谐仍在，时间不对称消失，简单与复杂样单元分别约为标准模型的4%和13%。在此设定内，未来目标和时间统计都很重要。

### 假设和局限

图案运动调谐（图8）是最薄弱的结果。第四层37个方向选择单元中仅3个（8%）具图案选择性，而MT中约为23%，加入人工平移后才增至19个。电影比较还存在混杂因素。PredNet沿用在每秒10帧KITTI驾驶视频上预训练的版本，时间预测模型则用作者自摄电影重新训练，因此差距可能部分来自数据和实现差异。

### 和「SMT / 涌现」课题的关系

这是运动方向研究与神经科学最直接的一处联系。模型预先给了时间窗口、卷积和权重惩罚。选择性在这些约束下形成，尚不能据此断言生物视觉使用相同的更新规则。

### 延伸解读

以下是我们的解读。输入只是未滤波的原始像素，模型约束包括卷积、L1布线代价、五步时间窗和单步前瞻目标。方向与图案选择性出现在习得变换中，但它们是用光栅和叠加光栅测得的调谐，论文未检验其是否构成预测几何中的速度坐标。图9表明V1反应可由这些特征读出，这不等于被下游使用。VGG则含有标签带来的任务先验。

### 阅读指引

先对照方法中的式 1–3 与 C11 传给上层的量，再读图 6 的补充消融、图 8 的整体运动和图 9 的神经反应拟合。页码按所附 eLife 作者稿。

### 术语表

temporal prediction　利用过去活动预测下一步活动。

direction selectivity　对不同运动方向的反应存在系统差异。

pattern motion　叠加图样作为整体呈现的运动。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a98134b008fd7728218401)
