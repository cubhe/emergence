# B11｜Dosovitskiy et al. 2021｜An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale｜一图抵 16×16 词？用于大规模图像识别的 Transformer

> Notion 原页：https://www.notion.so/43951f3253a9811ca56ec47aba095e76

> 🧭 **没有卷积先验，ViT靠数据学会空间吗？**  Can a Transformer learn image space without convolution priors?

**An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale**  ·  ICLR 2021

Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, Matthias Minderer, Georg Heigold, Sylvain Gelly, Jakob Uszkoreit, Neil Houlsby

**原文**  [arXiv 2010.11929](https://arxiv.org/abs/2010.11929)　·　[PDF](https://arxiv.org/pdf/2010.11929)

**形式**　中英双语精读 2 页，另附英文原文 22 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `B11-dosovitskiy-2021-vit.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `B11-Original.pdf`* — An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 没有卷积先验，ViT靠数据学会空间吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

作者主张，图像切块后送入几乎不含图像专属结构的标准Transformer，经1400万至3亿张图像预训练，即可在分类上追平或超过卷积网络。好比一盒拼图从未告知块间邻接，只能靠学习得到。仅在中等规模ImageNet上且无强正则时，它比同等规模ResNet低几个百分点，作者归因于缺少局部性和平移等变性。

The authors claim that a standard Transformer, fed a sequence of image patches with minimal image-specific structure, can match or beat CNNs on classification once pre-trained on 14M to 300M images. Imagine puzzle tiles whose neighbors are never declared, so adjacency must be learned. Trained on mid-sized ImageNet without strong regularization, it trails comparable ResNets by a few points, which the authors attribute to missing locality and translation equivariance.

**研究方法 · Method**　原文 3–4 页

一张H×W图像被切成N = HW/P²个P×P像素块。每块展平后由可训练线性矩阵E映射为D维向量，再加上可学习的一维位置嵌入（式1）。序列前端加入可学习的分类标记，其最终状态送入分类器。各层交替使用自注意力与MLP（式2–3），自注意力让每个标记对所有其他标记加权。切块只是重排像素，本身并不丢弃信息。

An H×W image is cut into N = HW/P² patches of P×P pixels. A trainable linear matrix E maps each flattened patch to a D-dimensional vector, and learnable 1D position embeddings are added (Eq. 1). A learnable class token is prepended and its final state feeds the classifier. Layers alternate self-attention, letting each token weight all others, with MLPs (Eqs. 2–3). Cutting patches rearranges pixels without discarding them.

**关键证据 · Evidence**　原文 5–6 页

表2报告微调后的ImageNet top-1准确率（%），取三次微调平均，ViT在512像素下微调并使用Polyak平均。在JFT-300M上预训练的ViT-L/16达到87.76%，耗用0.68k TPUv3核·天，同数据预训练的BiT-L（ResNet152x4）为87.54%，耗用9.9k。这表明以更低的实测预训练成本取得相当精度。作者提醒，训练日程、优化器和权重衰减也会影响效率。

Table 2 reports ImageNet top-1 accuracy (%) after fine-tuning, averaged over three runs, with ViT fine-tuned at 512 pixels using Polyak averaging. ViT-L/16 pre-trained on JFT-300M reaches 87.76% using 0.68k TPUv3-core-days, while BiT-L, a ResNet152x4 on the same data, reaches 87.54% using 9.9k. This shows comparable accuracy at lower measured pre-training cost. The authors caution that schedule, optimizer and weight decay also affect efficiency.

**再看一步 · Second result**　原文 9, 17 页

图7中图显示，ViT-L/32学到的位置嵌入中，相邻块更相似，并出现行列结构，而初始化时并无二维信息。表8消融中，ViT-B/16在ImageNet 5-shot线性评估上，无位置嵌入为0.61382，一维嵌入为0.64206，二维与相对编码差别很小。去掉位置信息会降分，但相似度图本身不能说明网络如何使用这种几何。

Figure 7 (center) shows that learned position embeddings of ViT-L/32 become more similar for nearby patches and share row and column structure, although initialization carries no 2D information. In the Table 8 ablation, ViT-B/16 scores 0.61382 ImageNet 5-shot linear accuracy without position embeddings and 0.64206 with 1D embeddings, while 2D and relative variants differ little. Removing positions hurts, yet the similarity map alone does not show how the network uses that geometry.

**结论边界 · Limits**　原文 6–7 页

收益依赖数据规模。图3中，仅用ImageNet预训练时，ViT-Large不如ViT-Base和BiT ResNet。图4以带早停的线性少样本准确率衡量，ViT-B/32在JFT 9M子集上远逊于ResNet50，在90M及以上子集则更好。注意力展开图（图6）和注意力距离（图7右）属于描述性分析，可能标出某些区域，却未证明这些区域驱动决策。

The gains depend on data scale. In Figure 3, ViT-Large underperforms ViT-Base and BiT ResNets when pre-trained only on ImageNet. In Figure 4, ViT-B/32 does much worse than ResNet50 on the 9M JFT subset yet better from 90M upward, measured by linear few-shot accuracy with early stopping. Attention maps from rollout (Figure 6) and attention distance (Figure 7, right) are descriptive and could highlight regions without showing they drive the decision.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。ViT的输入是原始像素块，变换由学习得到，人工注入的二维先验只有切块和位置嵌入插值。图7中的行列几何是在有监督分类这一任务指定目标下出现的。掩码块预测是文中唯一的预测式目标，ViT-B/16达到79.9%，仍低于有监督预训练，因此本文并未表明仅靠预测就能产生这种几何。

Our interpretation. ViT's inputs are raw pixel patches, its transformations are learned, and its only manual 2D priors are patch cutting and position interpolation. The row-column geometry in Figure 7 emerges under a task-specified label objective, since pre-training is supervised classification. The masked patch prediction run, reaching 79.9% for ViT-B/16 and still below supervised pre-training, is the paper's only predictive objective, so this paper does not show that prediction alone yields such geometry.

</details>

### 一句话结论

把图像切成不重叠的小块，再交给 Transformer 做分类。充分预训练后，位置嵌入中可以看到相邻关系与行列结构。

### 这篇在回答什么问题

作者主张，图像切块后送入几乎不含图像专属结构的标准Transformer，经1400万至3亿张图像预训练，即可在分类上追平或超过卷积网络。好比一盒拼图从未告知块间邻接，只能靠学习得到。仅在中等规模ImageNet上且无强正则时，它比同等规模ResNet低几个百分点，作者归因于缺少局部性和平移等变性。

### 核心想法和方法

一张H×W图像被切成N = HW/P²个P×P像素块。每块展平后由可训练线性矩阵E映射为D维向量，再加上可学习的一维位置嵌入（式1）。序列前端加入可学习的分类标记，其最终状态送入分类器。各层交替使用自注意力与MLP（式2–3），自注意力让每个标记对所有其他标记加权。切块只是重排像素，本身并不丢弃信息。

### 关键结果

表2报告微调后的ImageNet top-1准确率（%），取三次微调平均，ViT在512像素下微调并使用Polyak平均。在JFT-300M上预训练的ViT-L/16达到87.76%，耗用0.68k TPUv3核·天，同数据预训练的BiT-L（ResNet152x4）为87.54%，耗用9.9k。这表明以更低的实测预训练成本取得相当精度。作者提醒，训练日程、优化器和权重衰减也会影响效率。

图7中图显示，ViT-L/32学到的位置嵌入中，相邻块更相似，并出现行列结构，而初始化时并无二维信息。表8消融中，ViT-B/16在ImageNet 5-shot线性评估上，无位置嵌入为0.61382，一维嵌入为0.64206，二维与相对编码差别很小。去掉位置信息会降分，但相似度图本身不能说明网络如何使用这种几何。

### 假设和局限

收益依赖数据规模。图3中，仅用ImageNet预训练时，ViT-Large不如ViT-Base和BiT ResNet。图4以带早停的线性少样本准确率衡量，ViT-B/32在JFT 9M子集上远逊于ResNet50，在90M及以上子集则更好。注意力展开图（图6）和注意力距离（图7右）属于描述性分析，可能标出某些区域，却未证明这些区域驱动决策。

### 和「SMT / 涌现」课题的关系

第 2 小节的可逆性条件落在线性投影上。展平只是重新排列，对任意输入可恢复还要求投影满列秩。即使局部像素全保留，切块也预先规定了哪些值会被一起处理。

### 延伸解读

以下为我们的解读。ViT的输入是原始像素块，变换由学习得到，人工注入的二维先验只有切块和位置嵌入插值。图7中的行列几何是在有监督分类这一任务指定目标下出现的。掩码块预测是文中唯一的预测式目标，ViT-B/16达到79.9%，仍低于有监督预训练，因此本文并未表明仅靠预测就能产生这种几何。

### 阅读指引

对照图 1 和式 1，标出像素分组、投影、位置编码各自发生的位置。再读图 7 和表 8，区分行列结构的出现与模型对位置的依赖。

### 术语表

patchification　把像素按固定区域分组。

linear projection　将展平的图块映射到词元空间。

position embedding　给每个位置添加可学习向量。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a98113a090f32dc99feaeb)
