# A5｜Xu et al. 2020｜计算约束下的可用信息理论

> Notion 原页：https://www.notion.so/43951f3253a981ba8097ce026dfba4a8

**A Theory of Usable Information Under Computational Constraints**

[论文页面 · Source](https://arxiv.org/abs/2002.10689)　[英文原文 · PDF](https://arxiv.org/pdf/2002.10689)

> 📖 **算力有限时，计算能创造可用信息吗？**
> Can computing on data create usable information?
>

**问题与直觉 · Question**　原文 PDF · Paper 1, 4

香农互信息默认观察者拥有无限算力，因此一段加密消息与明文标签的互信息并不低。作者提出预测性V信息，衡量在预测模型只能取自给定模型族V时，旁信息X能把对Y的预测改善多少。按此定义，解密这一计算会提高语言模型可用的信息。数据处理不等式则规定，处理无法增加香农信息。

Shannon mutual information assumes an observer with unlimited computation, so an encrypted message counts as highly informative about its plain-text label. The authors propose predictive V-information. It measures how much side information X improves prediction of Y when the predictor must come from a chosen model family V. Under this definition, decryption raises the information a language model can use. The data processing inequality, by contrast, says processing cannot raise Shannon information.

**方法 · Method**　原文 PDF · Paper 2–3

智能体用V中的模型f给出Y的预测密度，输入为x或空集∅。V熵是可达到的最小期望负对数似然，I_V(X→Y) = H_V(Y|∅) − H_V(Y|X)。可选忽略条件允许模型丢弃输入，以此保证该量非负。V包含全部模型时，它等于香农互信息。V限于线性高斯模型时，它等于R² · tr(Cov(Y))，即决定系数乘以总方差。

The agent predicts Y with a density produced by a model f from V, given either input x or nothing (∅). V-entropy is the lowest achievable expected negative log-likelihood, and I_V(X→Y) = H_V(Y|∅) − H_V(Y|X). An optional ignorance condition lets any model discard its input, which guarantees non-negativity. With all models allowed, this equals Shannon mutual information. With linear Gaussian models, it equals R² · tr(Cov(Y)), the coefficient of determination times total variance.

**关键证据 · Evidence**　原文 PDF · Paper 8, 7

在Moving-MNIST上，数据含10,000个长度为20帧的序列，两个数字按随机动力学运动。作者把每一帧当作一个变量，以条件PixelCNN++作为V。图1c显示，预测性V信息随帧间距增大而下降，间距较大时有波动。用这些边权构建的有向Chow-Liu树完美恢复了帧的相对顺序。这说明受限预测器的可用信息能揭示时间结构，但并未证明模型内部使用了运动变量。

On Moving-MNIST, which has 10,000 sequences of 20 frames with two digits moving stochastically, the authors treat each frame as a variable and use a conditional PixelCNN++ as V. Figure 1c shows predictive V-information falling as frame distance grows, with fluctuations at large distances. A directed Chow-Liu tree built from these edge weights recovers the relative frame order perfectly. This shows a bounded predictor's usable information can expose temporal structure. It does not prove the model uses motion variables internally.

**再看一步 · A second result**　原文 PDF · Paper 8

作者还构造了确定性Moving-MNIST，数字按确定性动力学运动。他们认为此时任意两帧的香农互信息都相同，因此标准Chow-Liu算法无法找出顺序。以PixelCNN++作为观察者时，在帧间距小于9的情况下，V信息仍能恢复帧序。随着间距增大，数值变得不规则，作者将此归因于过拟合。这一结果的意义在于，一帧能被另一帧精确还原，并不意味着它容易被预测。

The authors also build Deterministic-Moving-MNIST, where the digits follow deterministic dynamics. They argue that every frame pair then carries the same Shannon mutual information, so standard Chow-Liu cannot find the ordering. With PixelCNN++ as the observer, V-information still recovers frame order when frame distances are below 9. Values grow irregular as distance increases, which the authors attribute to overfitting. The result matters because a frame being exactly recoverable from another does not make it easy to predict.

**结论边界 · Limits**　原文 PDF · Paper 8, 23

每个V信息数值都相对于所选模型族V，因此它既描述数据，也描述观察者。公平性实验显示了这一代价。在Adult、German和Heritage数据集上，针对某一模型族训练、用以隐藏敏感属性的特征，仍会向另一模型族泄露。在一个可视化示例中，两层MLP攻击者的AUC达到0.857。同理，帧序结果也可能反映PixelCNN++的偏差，例如过拟合，而未必来自运动变量。

Every V-information value is relative to the chosen family V, so it describes the observer as much as the data. The fairness experiment shows the cost. On Adult, German and Heritage, features trained to hide a sensitive attribute from one family still leaked to another. In one visualized pair, a two-layer MLP attacker reached an AUC of 0.857. Likewise, the frame-order result could reflect PixelCNN++ biases, such as overfitting, rather than motion variables.

**实验设想 · Proposed test**

我们提议对确定性Moving-MNIST的每一帧施加同一个固定的随机像素置换。这种双射不改变香农互信息，但会破坏空间局部性。对照组使用未置换的帧，PixelCNN++结构、训练预算和样本量完全相同。指标为帧间距小于9时，恢复出的帧序树的错误边比例。若准确率崩溃，说明可用信息依赖空间组织的运动线索。若准确率保持，帧序可能来自全局像素统计。

We propose applying one fixed random pixel permutation to every frame of Deterministic-Moving-MNIST. This bijection leaves Shannon mutual information unchanged but breaks spatial locality. The control uses unpermuted frames with identical PixelCNN++ architecture, training budget and sample size. The metric is the wrong-edges-ratio of the recovered frame tree for distances below 9. If accuracy collapses, usable information depends on spatially organized motion cues. If accuracy persists, frame order may instead be read from global pixel statistics.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

<details><summary>阅读原文 · Full paper</summary>

[2002.10689](https://arxiv.org/pdf/2002.10689)

</details>
