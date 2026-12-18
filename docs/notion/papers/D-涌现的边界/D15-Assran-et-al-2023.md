# D15｜Assran et al. 2023｜Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture｜用联合嵌入预测架构进行图像自监督学习

> Notion 原页：https://www.notion.so/43951f3253a98154987bfe4141bb7d71

> 🧭 **在表征空间预测缺失块能学到语义吗？**  Can predicting hidden-block embeddings yield semantic features?

**Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture**  ·  CVPR 2023

Mahmoud Assran, Quentin Duval, Ishan Misra, Piotr Bojanowski, Pascal Vincent, Michael Rabbat, Yann LeCun, Nicolas Ballas

**原文**  [arXiv 2301.08243](https://arxiv.org/abs/2301.08243)　·　[PDF](https://arxiv.org/pdf/2301.08243)

**形式**　中英双语精读 2 页，另附英文原文 17 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D15-assran-2023-i-jepa.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D15-Original.pdf`* — Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 在表征空间预测缺失块能学到语义吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

本文追问，图像模型能否不靠裁剪、颜色抖动这类人工增广也学到语义特征。设想一张照片里几块较大区域被遮住。逐像素补画可能让模型盯着纹理细节。I-JEPA从一个可见的上下文块出发，预测每个被遮块经学习得到的表征。作者报告，配合合适的遮挡策略，这能以更少预训练算力得到语义表征。

The paper asks whether an image model can learn semantic features without hand-crafted augmentations such as cropping or color jitter. Picture a photo with several large patches hidden. Painting every missing pixel may push a model toward fine texture. I-JEPA predicts a learned summary of each hidden block from one visible context block. The authors report that this, plus a suitable masking strategy, yields semantic representations with less pretraining compute.

**研究方法 · Method**　原文 3–4 页

图像先切成N个不重叠小块。目标编码器fθ̄把它们映射为块表征sy，并在输出端遮出4个尺度0.15–0.2的目标块。尺度0.85–1.0的上下文块去掉重叠部分后送入上下文编码器fθ。窄预测器gφ依据位置遮挡标记输出ŝy。损失为 (1/M) Σᵢ Σⱼ∈Bᵢ ‖ŝyⱼ − syⱼ‖²，θ̄随θ缓慢滑动平均更新。

Each image is cut into N non-overlapping patches. A target encoder fθ̄ turns them into patch embeddings sy, and four target blocks (scale 0.15–0.2) are masked at this output. A larger context block (scale 0.85–1.0, overlaps removed) feeds the context encoder fθ. A narrow predictor gφ, cued by positional mask tokens, outputs ŝy. Loss = (1/M) Σᵢ Σⱼ∈Bᵢ ‖ŝyⱼ − syⱼ‖². θ̄ is a slowly updated moving average of θ.

**关键证据 · Evidence**　原文 8 页

表7单独改变预测目标。用ViT-L/16，并只用ImageNet-1K的1%标签训练线性探针，预测目标编码器输出在500轮后得到66.9% top-1准确率，预测像素在800轮后只有40.7%。在此协议下，类别信息远更易被线性读出，但这不证明模型因果地使用了这些特征。

Table 7 isolates the target. With a ViT-L/16 and a linear probe trained on 1% of ImageNet-1K labels, predicting target-encoder outputs gave 66.9% top-1 accuracy after 500 epochs, while predicting pixels gave 40.7% after 800 epochs. Under this protocol, class information becomes far more linearly readable from frozen features, and this does not establish that the model causally uses those features.

**再看一步 · Second result**　原文 8, 14 页

表6比较遮挡方案，模型为预训练300轮的ViT-B/16，用1%标签线性探针评估。多块遮挡得到54.2% top-1，象限遮挡15.5%，单大块20.2%，随机块17.6%。多块与象限的上下文平均占比都是0.25，差距很难只归因于可见输入多少。表8显示目标尺度影响非单调。

Table 6 compares masking schemes for a ViT-B/16 pretrained 300 epochs, scored by a linear probe on 1% of ImageNet-1K labels. Multi-block masking reached 54.2% top-1, rasterized quadrants 15.5%, one large block 20.2%, random patches 17.6%. Multi-block and rasterized share an average context ratio of 0.25, so the gap is unlikely to come from the amount of visible input alone. Table 8 shows the target-scale effect is non-monotonic.

**结论边界 · Limits**　原文 6–7 页

收益并不均匀。表4中Clevr/Count上MAE为90.5，I-JEPA为86.7。表5中换用ViT-G/16后Places205与iNat18提升，Clevr任务未提升。作者归因于更大的输入块，但模型规模也同时改变，这一原因未经检验。

Gains are uneven. On Clevr/Count, MAE scored 90.5 against I-JEPA's 86.7 (Table 4). Scaling to ViT-G/16 on ImageNet-22k raised Places205 and iNat18 but did not improve the Clevr tasks (Table 5). The authors attribute this to larger input patches, yet model size also changed, so that cause remains untested.

**延伸解读 · Commentary**　本笔记

我们的解读。像素给出固定的目标空间，I-JEPA 的目标表征则随教师更新。表 7 在类别线性读出这一指标上支持后者，两种目标的训练轮次也不同。图 6 的可视化提示预测器含有位置信息。遮挡的区域和尺度仍由设计者选择。

Our interpretation. Pixels provide a fixed target space, while I-JEPA targets evolve with the teacher. Table 7 favors the latter for linear class readout, with training lengths also differing. The visualizations in Figure 6 suggest spatial information in the predictor. The regions to hide and their scales remain design choices.

</details>

**延伸阅读**　第 5 小节提到这一模型或系列。这里选取图像版 I-JEPA 论文。

### 一句话结论

I-JEPA 利用可见图像区域预测隐藏区域的教师表征。预测目标和遮挡方式都会显著影响类别的线性可读性。

### 这篇在回答什么问题

本文追问，图像模型能否不靠裁剪、颜色抖动这类人工增广也学到语义特征。设想一张照片里几块较大区域被遮住。逐像素补画可能让模型盯着纹理细节。I-JEPA从一个可见的上下文块出发，预测每个被遮块经学习得到的表征。作者报告，配合合适的遮挡策略，这能以更少预训练算力得到语义表征。

### 核心想法和方法

图像先切成N个不重叠小块。目标编码器fθ̄把它们映射为块表征sy，并在输出端遮出4个尺度0.15–0.2的目标块。尺度0.85–1.0的上下文块去掉重叠部分后送入上下文编码器fθ。窄预测器gφ依据位置遮挡标记输出ŝy。损失为 (1/M) Σᵢ Σⱼ∈Bᵢ ‖ŝyⱼ − syⱼ‖²，θ̄随θ缓慢滑动平均更新。

### 关键结果

表7单独改变预测目标。用ViT-L/16，并只用ImageNet-1K的1%标签训练线性探针，预测目标编码器输出在500轮后得到66.9% top-1准确率，预测像素在800轮后只有40.7%。在此协议下，类别信息远更易被线性读出，但这不证明模型因果地使用了这些特征。

表6比较遮挡方案，模型为预训练300轮的ViT-B/16，用1%标签线性探针评估。多块遮挡得到54.2% top-1，象限遮挡15.5%，单大块20.2%，随机块17.6%。多块与象限的上下文平均占比都是0.25，差距很难只归因于可见输入多少。表8显示目标尺度影响非单调。

### 假设和局限

收益并不均匀。表4中Clevr/Count上MAE为90.5，I-JEPA为86.7。表5中换用ViT-G/16后Places205与iNat18提升，Clevr任务未提升。作者归因于更大的输入块，但模型规模也同时改变，这一原因未经检验。

### 和「SMT / 涌现」课题的关系

这里选用 JEPA 家族的图像版本。目标表征随教师一起更新，预测的是同幅图像中被遮住的区域。第 9 小节讨论的自然视频路线还包含真实时间顺序和未来观测。

### 延伸解读

我们的解读。像素给出固定的目标空间，I-JEPA 的目标表征则随教师更新。表 7 在类别线性读出这一指标上支持后者，两种目标的训练轮次也不同。图 6 的可视化提示预测器含有位置信息。遮挡的区域和尺度仍由设计者选择。

### 阅读指引

先找出图 3 中上下文与目标两条路径，再分别看表 6 的遮挡方案和表 7 的预测目标，读数时同步核对模型尺寸与预训练轮次。

### 术语表

context block　提供给编码器的可见区域。

target embedding　由教师网络生成的目标区域表征。

moving average　用学生参数的滑动平均更新教师。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981e28379c36ac32f395d)
