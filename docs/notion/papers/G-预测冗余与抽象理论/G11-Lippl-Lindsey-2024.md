# G11｜Lippl & Lindsey 2024｜Inductive biases of multi-task learning and finetuning: multiple regimes of feature reuse｜多任务学习与微调的归纳偏置：特征如何复用

> Notion 原页：https://www.notion.so/43951f3253a981ff9ea6c23c32eafba1

> 🧭 **微调为何只挑选少数预训练特征？**  Why does finetuning pick a sparse subset of pretrained features?

**Inductive biases of multi-task learning and finetuning: multiple regimes of feature reuse**  ·  NeurIPS 2024

Samuel Lippl, Jack Lindsey

**原文**  [arXiv 2310.02396](https://arxiv.org/abs/2310.02396)　·　[PDF](https://arxiv.org/pdf/2310.02396)

**形式**　中英双语精读 2 页，另附英文原文 32 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `G11-lippl-2024-feature-reuse.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G11-arXiv-2310.02396.pdf`* — Inductive biases of multi-task learning and finetuning: multiple regimes of feature reuse （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 微调为何只挑选少数预训练特征？</summary>

**直觉与问题 · Question**　原文 1–2 页

设想一个网络先在CIFAR-100的98个类别上预训练，再只用少量图片区分剩下两类。它会均匀复用全部旧特征、另学新特征，还是只挑少数几个？作者推导了隐式与显式正则化惩罚，并据此指出，多任务学习与“预训练加微调”都偏向复用特征并保持稀疏。微调还多出一个“嵌套特征选择”区间，即在预训练特征内部再做稀疏挑选。

Imagine a network pretrained on 98 CIFAR-100 classes that must then separate the remaining two classes from few images. Will it reuse every old feature evenly, learn new ones, or pick just a few? The authors derive implicit and explicit regularization penalties. From these they argue that multi-task learning and pretraining plus finetuning both favor feature reuse and sparsity. Finetuning also has a nested feature selection regime, which selects sparsely within the pretrained features.

**研究方法 · Method**　原文 4–5 页

作者在对角线性网络与单隐层ReLU网络中，把训练偏好的解写成惩罚函数。多任务时，最小参数范数等价于组套索，即逐特征求√(β_aux²+β_main²)之和（推论1）。对角网络微调时，梯度流给出依赖|β_aux|+γ²的Q范数（推论2）。ReLU微调惩罚来自对权重改变量的显式正则，取决于特征幅值及微调前后方向相关ρ（命题3）。其中只有推论2直接来自训练动力学。

In diagonal linear networks and one-hidden-layer ReLU networks, the authors write the preferred solution as a penalty. For multi-task learning, minimal parameter norm equals a group lasso, summing √(β_aux²+β_main²) over features (Corollary 1). For diagonal finetuning, gradient flow yields a Q norm set by |β_aux|+γ² (Corollary 2). The ReLU finetuning penalty comes from explicitly penalizing weight change. It depends on feature magnitudes and the pre-to-post direction correlation ρ (Proposition 3). Only Corollary 2 comes directly from training dynamics.

**关键证据 · Evidence**　原文 7–8 页

命题 4 给出一个恒等式。对文中推导的全部多任务与微调惩罚，无论对角网络还是ReLU网络，ℓ阶加特征依赖恒等于1。ℓ阶衡量惩罚随主任务系数增长的快慢，接近1表示类似ℓ1的稀疏，接近2表示类似ℓ2。特征依赖是惩罚对辅助特征幅值的对数导数，可以为负。图3a在β_main=1时画出二者。该恒等式关于惩罚本身，表明稀疏与复用此消彼长，却不描述训练过程。

Proposition 4 gives an identity. For every multi-task and finetuning penalty derived, in diagonal and ReLU networks alike, ℓ-order plus feature dependence equals 1. ℓ-order measures how fast the penalty grows with the main-task coefficient. A value near 1 means ℓ1-like sparsity, and a value near 2 means ℓ2-like behavior. Feature dependence is a signed log derivative with respect to auxiliary magnitude. Fig. 3a plots both at β_main = 1. The identity concerns penalties. It shows a sparsity–reuse tradeoff but does not describe training itself.

**再看一步 · Second result**　原文 9–10 页

第二项发现来自深网络。ResNet-18在98类上预训练、在两类上微调时，预训练后把权重乘以小于1的系数会提高准确率（图5b）。作者用参与率衡量表征维数，用有效共享维数衡量微调后有多少维继承自预训练。只有缩小权重时，微调后维数才下降且几乎全部继承（图5c）。ViT不缩放已呈现此特征，缩放反而降低表现（图5e、5f）。这一读数无需事先知道特征坐标。

A second finding comes from deep networks. ResNet-18 is pretrained on 98 CIFAR-100 classes and finetuned on two. Multiplying its weights by a factor below 1 after pretraining raises accuracy (Fig. 5b). Participation ratio measures dimensionality, and effective number of shared dimensions measures how much is inherited from pretraining. Only with shrunken weights does dimensionality fall while remaining almost fully inherited (Fig. 5c). ViT shows this unscaled, and rescaling hurts it (Fig. 5e, 5f). The signature needs no known feature coordinates.

**结论边界 · Limits**　原文 8, 10 页

这些推导依赖若干假设。ReLU微调惩罚来自对权重改变量的显式正则，作者只将其视为梯度下降隐式偏置的替代，且理论限于均方误差损失。作者承认图3e的ReLU结果属于事后解释。在深网络里，准确率提升与维数特征同时出现，这只是相关。缩放也可能通过有效学习速率等优化因素起作用。缩放对ViT有害，理论也无法预测不同架构所需的缩放值。

These derivations rest on assumptions. The ReLU finetuning penalty comes from explicitly regularizing weight change, which the authors treat as a proxy for the implicit bias of gradient descent. The theory also uses mean squared error. They admit the ReLU result in Fig. 3e is a postdiction. In deep networks, accuracy gains and the dimensionality signature co-occur, which is correlational. Rescaling might act through optimization factors such as effective learning rate. Rescaling hurts ViT, and the theory cannot predict architecture-specific scaling values.

**延伸解读 · Commentary**　本笔记

以下是我们的解读。微调复用一个特征的代价和线性读出它的难度可能不同。在浅层ReLU网络里，统一缩放隐层权重只会把激活乘以同一正数，重新训练的线性读出能解码的信息不变。但图3f显示，微调会因此在几乎不改特征与重学稀疏特征两种模式间切换。可见同等可读不等于同等复用。

Our interpretation. How cheaply finetuning reuses a feature can differ from how easily a linear readout recovers it. In the shallow ReLU network, uniformly rescaling hidden weights multiplies activations by one positive factor, so a retrained linear readout decodes the same information. Yet Fig. 3f shows finetuning switching between barely changing features and relearning sparse ones. Equal readability need not mean equal reuse. 

</details>

### 一句话结论

在论文分析的模型里，同一个特征能为多个任务服务时，某些参数惩罚会鼓励复用它。预训练后微调还有机会只保留旧特征中的一小部分。

### 这篇在回答什么问题

设想一个网络先在CIFAR-100的98个类别上预训练，再只用少量图片区分剩下两类。它会均匀复用全部旧特征、另学新特征，还是只挑少数几个？作者推导了隐式与显式正则化惩罚，并据此指出，多任务学习与“预训练加微调”都偏向复用特征并保持稀疏。微调还多出一个“嵌套特征选择”区间，即在预训练特征内部再做稀疏挑选。

### 核心想法和方法

作者在对角线性网络与单隐层ReLU网络中，把训练偏好的解写成惩罚函数。多任务时，最小参数范数等价于组套索，即逐特征求√(β_aux²+β_main²)之和（推论1）。对角网络微调时，梯度流给出依赖|β_aux|+γ²的Q范数（推论2）。ReLU微调惩罚来自对权重改变量的显式正则，取决于特征幅值及微调前后方向相关ρ（命题3）。其中只有推论2直接来自训练动力学。

### 关键结果

命题 4 给出一个恒等式。对文中推导的全部多任务与微调惩罚，无论对角网络还是ReLU网络，ℓ阶加特征依赖恒等于1。ℓ阶衡量惩罚随主任务系数增长的快慢，接近1表示类似ℓ1的稀疏，接近2表示类似ℓ2。特征依赖是惩罚对辅助特征幅值的对数导数，可以为负。图3a在β_main=1时画出二者。该恒等式关于惩罚本身，表明稀疏与复用此消彼长，却不描述训练过程。

第二项发现来自深网络。ResNet-18在98类上预训练、在两类上微调时，预训练后把权重乘以小于1的系数会提高准确率（图5b）。作者用参与率衡量表征维数，用有效共享维数衡量微调后有多少维继承自预训练。只有缩小权重时，微调后维数才下降且几乎全部继承（图5c）。ViT不缩放已呈现此特征，缩放反而降低表现（图5e、5f）。这一读数无需事先知道特征坐标。

### 假设和局限

这些推导依赖若干假设。ReLU微调惩罚来自对权重改变量的显式正则，作者只将其视为梯度下降隐式偏置的替代，且理论限于均方误差损失。作者承认图3e的ReLU结果属于事后解释。在深网络里，准确率提升与维数特征同时出现，这只是相关。缩放也可能通过有效学习速率等优化因素起作用。缩放对ViT有害，理论也无法预测不同架构所需的缩放值。

### 和「SMT / 涌现」课题的关系

[**讨论 01 §10.6**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981c980cfe277199f91a0) 把单个特征的共享参数代价算出来。即使能保存所有输入，如果两套实现的代价不同，能否读出与会不会复用依然是两个问题。

### 延伸解读

以下是我们的解读。微调复用一个特征的代价和线性读出它的难度可能不同。在浅层ReLU网络里，统一缩放隐层权重只会把激活乘以同一正数，重新训练的线性读出能解码的信息不变。但图3f显示，微调会因此在几乎不改特征与重学稀疏特征两种模式间切换。可见同等可读不等于同等复用。

### 阅读指引

先读第 4–5 页的两个推论，接着看第 7 页命题 4 中两个导数的符号，再对照第 10 页图 5 的 ResNet 与 ViT。

### 术语表

feature reuse　特征复用。多个任务借助同一中间计算。

group lasso　组套索。同一特征的跨任务系数放在一组，先求组内二范数，再跨组相加。

nested feature selection　嵌套特征选择。在预训练已学到的特征中再做稀疏选择。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
