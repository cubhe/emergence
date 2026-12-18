# G10｜Xu et al. 2020｜A Theory of Usable Information Under Computational Constraints｜计算约束下的可用信息理论

> Notion 原页：https://www.notion.so/43951f3253a981f2bea8c7f2c282296f

> 🧭 **计算能否创造可用的信息？**  Can computation create information an observer can actually use?

**A Theory of Usable Information Under Computational Constraints**  ·  ICLR 2020

Yilun Xu, Shengjia Zhao, Jiaming Song, Russell Stewart, Stefano Ermon

**原文**  [arXiv 2002.10689](https://arxiv.org/abs/2002.10689)　·　[PDF](https://arxiv.org/pdf/2002.10689)

**形式**　中英双语精读 2 页，另附英文原文 24 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `G10-xu-2020-usable-information.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G10-arXiv-2002.10689.pdf`* — A Theory of Usable Information Under Computational Constraints （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 计算能否创造可用的信息？</summary>

**直觉与问题 · Question**　原文 1–3, 7–8 页

把一段数字移动的视频打乱，怎样判断哪两帧相邻？在论文构造的确定性视频里，按作者的设定，每对帧的香农互信息都相同。有限的图像模型从近帧和远帧做预测却可能有不同难度。作者把这种与观察者有关的差异，写成提供一帧后预测另一帧能节省多少对数损失。

Suppose the frames of a video of moving digits are shuffled. Which frames are neighbors? In the deterministic setting described by the authors, all frame pairs have equal Shannon mutual information. Yet a limited image model can find some pairs easier to predict than others. The authors quantify this observer-dependent difference by the reduction in log loss when one frame is available to predict another.

**研究方法 · Method**　原文 2–3 页

先指定观察者可用的概率预测器族 V。V 熵是该族中期望负对数似然的下确界。用无旁信息的基线减去有输入 X 时的损失，得到 Iᵥ(X→Y) = Hᵥ(Y|∅) − Hᵥ(Y|X)。可选忽略条件保证预测器可以无视输入，因而这个差值非负。允许所有概率预测器时，结果退化为香农互信息。

First choose a family V of probabilistic predictors available to the observer. V-entropy is the infimum of expected negative log-likelihood over that family. Subtract the loss with X from the baseline without side information to obtain Iᵥ(X→Y) = Hᵥ(Y|∅) − Hᵥ(Y|X). Optional ignorance allows the family to ignore the input, making the difference nonnegative. With all predictors allowed, the measure reduces to Shannon mutual information.

**关键证据 · Evidence**　原文 6–7 页

合成Chow-Liu树恢复任务含7到20个变量，各为10维。作者在相同网络结构下与CPC、NWJ、MINE估计量比较，重复10次。图1a以错误边比例（与真值不同的边的占比）对训练样本量作图。尽管模型族与真实分布不符，V信息所得树更准确，高斯族在模拟A中约用100个样本就恢复了真树。这只说明这些模拟中的估计优势。

In synthetic Chow-Liu tree recovery with 7 to 20 variables, each 10-dimensional, the authors compared V-information against the CPC, NWJ and MINE estimators under matching network architectures, repeating runs 10 times. Figure 1a plots wrong-edges-ratio, the share of edges differing from the truth, against training sample size. Despite misspecified families, V-information gave more accurate trees, and the Gaussian family needed about 100 samples to recover the true tree in simulation-A. This establishes an estimation advantage within these simulations only.

**再看一步 · Second result**　原文 7–8 页

图 1c 比较两种运动。在确定性Moving-MNIST中，作者认为任意两帧的互信息相同，标准Chow-Liu方法无法找出帧序。以条件PixelCNN++作为V时，帧距小于9时V信息仍能恢复顺序。在随机动力学下，V信息随帧距下降，所得树完美恢复相对顺序。其意义在于，受限预测器能把可逆关系变成可用来区分近帧和远帧的线索。

Figure 1c compares two kinds of motion. In Deterministic-Moving-MNIST, the authors argue that every frame pair has the same mutual information and standard Chow-Liu cannot find the order. With a conditional PixelCNN++ as V, V-information still recovered the order for frame distances below 9. Under stochastic dynamics it fell with distance and the tree recovered the relative order perfectly. This matters because a bounded predictor turns an invertible relation into graded, usable structure.

**结论边界 · Limits**　原文 8, 23 页

V信息相对于所选模型族定义，数值低只说明该族读不出来。在公平性实验中（图3a、3b），针对核方法族VA做信息最小化的特征，仍让两层MLP攻击者对敏感属性达到0.857的AUC。另外，定理1约束的是V内精确最优解与真值的差距，梯度训练可能达不到该最优。某一方向更易预测，也不能证明因果方向。

V-information is defined relative to a chosen family, so a low value only means that family failed to read the variable. In the fairness tests (Figure 3a–3b), features trained to minimize information against a kernel family VA still let a two-layer MLP attacker reach an AUC of 0.857 for the sensitive attribute. Also, Theorem 1 bounds the gap for an exact minimizer within V, whereas gradient training may stop short. Easier prediction in one direction is likewise no proof of causal direction.

**延伸解读 · Commentary**　本笔记

按讨论 01 的八位置模型，起点和终点合起来能确定均匀的位移。若读出器只能把每个位置各自的类别分数相加，再接 softmax，它对位移的最优对数损失仍为 3 bit。把位移另写成一个类别字段，损失下确界就降至零。输入的联合熵不变，改变的是观察者要完成的计算。

In the eight-position example in Discussion 01, start and end jointly determine the uniform displacement. A reader restricted to summing the class scores of the two positions before softmax still has an optimal log loss of 3 bits. Appending the displacement as a categorical field drops the infimum to zero. Joint entropy stays fixed while the computation required of the reader changes.

</details>

### 一句话结论

一段确定性计算可以让原本难以利用的信息变得易读。可用信息的变化取决于要预测什么，以及允许谁来预测。

### 这篇在回答什么问题

把一段数字移动的视频打乱，怎样判断哪两帧相邻？在论文构造的确定性视频里，按作者的设定，每对帧的香农互信息都相同。有限的图像模型从近帧和远帧做预测却可能有不同难度。作者把这种与观察者有关的差异，写成提供一帧后预测另一帧能节省多少对数损失。

### 核心想法和方法

先指定观察者可用的概率预测器族 V。V 熵是该族中期望负对数似然的下确界。用无旁信息的基线减去有输入 X 时的损失，得到 Iᵥ(X→Y) = Hᵥ(Y|∅) − Hᵥ(Y|X)。可选忽略条件保证预测器可以无视输入，因而这个差值非负。允许所有概率预测器时，结果退化为香农互信息。

### 关键结果

合成Chow-Liu树恢复任务含7到20个变量，各为10维。作者在相同网络结构下与CPC、NWJ、MINE估计量比较，重复10次。图1a以错误边比例（与真值不同的边的占比）对训练样本量作图。尽管模型族与真实分布不符，V信息所得树更准确，高斯族在模拟A中约用100个样本就恢复了真树。这只说明这些模拟中的估计优势。

图 1c 比较两种运动。在确定性Moving-MNIST中，作者认为任意两帧的互信息相同，标准Chow-Liu方法无法找出帧序。以条件PixelCNN++作为V时，帧距小于9时V信息仍能恢复顺序。在随机动力学下，V信息随帧距下降，所得树完美恢复相对顺序。其意义在于，受限预测器能把可逆关系变成可用来区分近帧和远帧的线索。

### 假设和局限

V信息相对于所选模型族定义，数值低只说明该族读不出来。在公平性实验中（图3a、3b），针对核方法族VA做信息最小化的特征，仍让两层MLP攻击者对敏感属性达到0.857的AUC。另外，定理1约束的是V内精确最优解与真值的差距，梯度训练可能达不到该最优。某一方向更易预测，也不能证明因果方向。

### 和「SMT / 涌现」课题的关系

[**讨论 01 §§10.1–10.4**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a9818da06ae8f2bc219743) 用位移证明，两种表示即使总相关性、联合熵和互信息相同，线性读出器能利用的信息仍可相差 3 bit。

### 延伸解读

按讨论 01 的八位置模型，起点和终点合起来能确定均匀的位移。若读出器只能把每个位置各自的类别分数相加，再接 softmax，它对位移的最优对数损失仍为 3 bit。把位移另写成一个类别字段，损失下确界就降至零。输入的联合熵不变，改变的是观察者要完成的计算。

### 阅读指引

先读第 2–3 页定义 1–3，再读第 7–8 页图 1c 和 §6.3。回看[**讨论 01 §10.2**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a9818da06ae8f2bc219743) 时，注意其中固定了哪些读出操作。

### 术语表

predictive family　预测器族。预先指定可使用的条件概率模型。

optional ignorance　可选忽略。预测器族能输出与输入无关的基线预测。

V-information　可用信息。给定预测器族，提供旁信息后最优期望对数损失的下降量。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)

**相关阅读**　[讨论 01 第 9 节引用的另一份笔记](../../notes/从预测到抽象-24篇双语导读/A5-Xu-et-al-2020-计算约束下的可用信息理论.md)
