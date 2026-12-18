# B5｜Bansal et al.｜把两个模型拼起来，怎样比较表征？

> Notion 原页：https://www.notion.so/43951f3253a98118a1f0ec6c9d2c55fe

**Revisiting Model Stitching to Compare Neural Representations**

Bansal et al.　·　NeurIPS 2021

[论文页面 · Source](https://arxiv.org/abs/2106.07682)　[英文原文 · PDF](https://arxiv.org/pdf/2106.07682)

**阅读提示**　先看拼接惩罚怎样定义，再看交换两个模型的顺序会发生什么。

<details><summary>打开英文原文 · Full paper</summary>

[2106.07682](https://arxiv.org/pdf/2106.07682)

</details>

> 📖 **两个网络的内部表示能否互换使用？**
> Can one network's layers be plugged into another without loss?
>

**问题与直觉 · Question**　原文 PDF · p. 1–3

本文追问性能良好的视觉网络是否学到可以互换的内部表示。设想把两个训练好的ResNet在同一层切开，用一个很小的可训练层把甲的下半部分接到乙的上半部分。若准确率几乎不降，说明二者对该任务相容。作者借此主张，训练方式不同的网络常常相容，而更多数据、宽度或训练时间带来相似特征的更好版本。

The paper asks whether good vision networks learn interchangeable internals. Picture cutting two trained ResNets at the same layer and feeding the bottom half of one, through a single small trainable layer, into the top half of the other. If accuracy barely drops, the two representations are compatible for that task. The authors use this model stitching to argue that differently trained networks are often compatible, and that more data, width or training time yields better versions of similar features.

**方法 · Method**　原文 PDF · p. 4–5

取网络B冻结的前ℓ层表示r，以及网络A第ℓ层之上冻结的顶部。插入一个拼接层s，即带批归一化的1×1卷积，在训练集上优化，再在测试集上评估拼接模型A>ℓ∘s∘r。拼接惩罚等于拼接后测试误差减去A自身的误差。s容量很低，意在对齐表示而不增添新计算，作者还用随机初始化的底部网络作对照。

Take the frozen bottom layers r of network B and the frozen layers of network A above layer ℓ. A stitching layer s, here a 1×1 convolution with BatchNorm, is trained on the training set, and the stitched model A>ℓ ∘ s ∘ r is evaluated on the test set. The stitching penalty is the stitched test error minus the error of A alone. Keeping s weak is meant to align representations without adding new computation, and a randomly initialized bottom network serves as a check.

**关键证据 · Evidence**　原文 PDF · p. 8, 15

关键对比在CIFAR-10上的ResNet-18。SimCLR网络除最后的线性分类器外不用标签训练，它与端到端监督网络的线性CKA（一种对称相似度）在各层介于0.35到0.9，但最大拼接惩罚为3%测试误差。作者解读为两者主要在与分类无关的方向上不同。这只说明该任务下的相容性，弱于特征完全相同。

The key contrast uses ResNet-18 on CIFAR-10. A SimCLR network, trained without labels except for a final linear classifier, and an end-to-end supervised network have linear CKA, a symmetric similarity score, ranging from 0.35 to 0.9 across layers, yet the maximum stitching penalty is 3% in test error. The authors interpret this as the two differing mainly in directions irrelevant to classification. It establishes compatibility for this task, which is weaker than feature identity.

**再看一步 · A second result**　原文 PDF · p. 8

第二个结果关乎方向性与数据量。用25K张CIFAR-10样本训练的ResNet-18底层，接入10K样本模型的顶部后误差下降，这种提升是CKA这类对称分数无法表达的。早期层在5K、10K、25K样本间拼接表现相近，中间层则随样本减少迅速变差。冻结约一半用5K样本训练的层、其余用全部数据训练，准确率与原网络相差在2%以内。

A second result concerns direction and data. Bottom layers of a ResNet-18 trained on 25K CIFAR-10 samples, stitched into the top of a 10K-sample model, lower its error, a gain that a symmetric score like CKA cannot express. Early layers stitch similarly across 5K, 10K and 25K, while mid layers degrade quickly with fewer samples. Freezing about half the layers trained on 5K samples and training the rest on all data gave accuracy within 2% of the original network.

**结论边界 · Limits**　原文 PDF · p. 4, 14

拼接衡量的是在特定下游任务和特定拼接层族下的相容性。拼接层用标签训练，低惩罚只表明一个1×1映射能让B的特征被A的顶部使用，并不表明二者计算相同的潜变量。论文自身就有失败案例，未经训练的随机底部网络在早期层也能以低惩罚拼接，CKA也给出相似结论。早期层的相容可能只反映容易重新编码的通用统计量。

Stitching measures compatibility for one downstream task under one stitcher family. The stitcher is trained with labels, so a low penalty shows that a 1×1 map can make B's features usable by A's top, which does not show that A and B compute the same latent variables. The paper itself contains a failure case, since an untrained random bottom network stitches with low penalty at early layers, and CKA agrees. Early-layer compatibility may therefore reflect generic, easily recoded statistics.

**实验设想 · Proposed test**

我们提议在图像不变时操纵标签粒度。在CIFAR-10上用物体对动物标签训练ResNet-18底部，以另一10类网络和随机底部为对照，拼接训练预算相同。将其接入10类顶部，把以测试误差百分点计的拼接惩罚拆为超类内与超类间误差。超类内惩罚低，说明细类信息仍可用。反之提示该信息被丢弃或非1×1映射可及。

We propose varying label granularity with images fixed. Train ResNet-18 bottoms on CIFAR-10 with Object vs Animal labels, plus a 10-class network and an untrained random bottom as controls, all with equal stitcher training. Stitch each into a 10-class top and split the penalty, in percentage points of test error, into within-superclass and between-superclass errors. A low within-superclass penalty would suggest fine-category information stays usable after coarse training. A penalty concentrated there would suggest it was discarded or lies beyond a 1×1 map.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

---

返回 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](README.md)　·　视觉实验 [💭 讨论 02｜光场、几何与 3DGS：预测视角时，深度在哪里？](../讨论02-光场几何与3DGS/README.md)
