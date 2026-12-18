# D14｜Caron et al. 2021｜Emerging Properties in Self-Supervised Vision Transformers｜自监督视觉 Transformer 中涌现的性质

> Notion 原页：https://www.notion.so/43951f3253a98118b512f162cd3c7a19

> 🧭 **无标签自蒸馏能让ViT注意力勾出物体吗？**  Can label-free self-distillation make ViTs find objects?

**Emerging Properties in Self-Supervised Vision Transformers**  ·  ICCV 2021

Mathilde Caron, Hugo Touvron, Ishan Misra, Hervé Jégou, Julien Mairal, Piotr Bojanowski, Armand Joulin

**原文**  [arXiv 2104.14294](https://arxiv.org/abs/2104.14294)　·　[PDF](https://arxiv.org/pdf/2104.14294)

**形式**　中英双语精读 2 页，另附英文原文 21 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D14-caron-2021-dino.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D14-Original.pdf`* — Emerging Properties in Self-Supervised Vision Transformers （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 无标签自蒸馏能让ViT注意力勾出物体吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

作者追问，自监督训练能否让ViT获得监督ViT和卷积网络所缺乏的性质。图1给出一个具体谜题。模型训练时不用任何标签，输入只有图像块，但最后一层[CLS]令牌（不对应任何标签的汇总令牌）的注意力却勾勒出前景物体。作者还报告其冻结特征很适合简单的近邻分类。

The authors ask whether self-supervision gives Vision Transformers properties that supervised ViTs and convnets lack. Figure 1 poses a concrete puzzle. A ViT trained on ImageNet without labels receives only image patches. Yet the last-layer attention of its [CLS] token, a summary token tied to no label, outlines foreground objects. The authors also report that its frozen features work well with simple nearest-neighbor classification.

**研究方法 · Method**　原文 3–4 页

DINO把同一图像的两个增强视图分别送入结构相同的学生网络和教师网络，二者各输出K维分数，并经温度softmax变为概率。学生最小化交叉熵H(Pt, Ps) = −Pt log Ps（式2）。教师不接收梯度，其权重是学生权重的指数滑动平均，输出还要经过中心化和锐化。小尺寸局部裁剪只送入学生，学生须与教师的全局视图对齐（式3）。

DINO shows two augmentations of one image to a student and a teacher of identical architecture. Each outputs K scores passed through a temperature softmax, and the student minimizes cross-entropy H(Pt, Ps) = −Pt log Ps (Eq. 2). The teacher receives no gradients and tracks an exponential moving average of student weights. Its outputs are centered and sharpened. Small local crops go only to the student, matching the teacher's global views (Eq. 3).

**关键证据 · Evidence**　原文 5–6 页

表2在同一ViT-S主干上比较各方法，特征保持冻结，指标为ImageNet验证集top-1准确率。DINO用线性分类器达到77.0%，用加权k近邻达到74.5%。作者复现的BYOL、MoCo-v2和SwAV最高为线性73.5%、k近邻66.6%。这说明仅凭特征距离即可较好地读出类别，但探针可读并不等于网络本身在使用这一结构。

Table 2 compares methods on the same ViT-S backbone with frozen features and ImageNet validation top-1 accuracy. DINO reaches 77.0% with a linear classifier and 74.5% with a weighted k-NN classifier. Reimplemented BYOL, MoCo-v2 and SwAV reach at most 73.5% linear and 66.6% k-NN. This shows class identity is largely recoverable from DINO features by distances alone, though readability by a probe does not show the network itself uses that structure.

**再看一步 · Second result**　原文 8, 17 页

图4直接检验注意力图。作者保留最佳注意力头中[CLS]注意力质量的60%来生成掩码，再用Jaccard相似度（交集除以并集）对照PASCAL VOC12真值评分。ViT-S/16随机权重得22.0，监督训练得27.3，DINO得45.9。第17页附录表中MoCo-v2、BYOL和SwAV与DINO相近，可见注意力分割性质为多种自监督方法共有，与k近邻优势不同。

Figure 4 tests the attention maps directly. Masks are made by keeping 60% of the [CLS] attention mass from the best head, then scored by Jaccard similarity, overlap divided by union, against PASCAL VOC12 ground truth. For ViT-S/16, random weights give 22.0, supervised training 27.3 and DINO 45.9. An appendix table on page 17 lists MoCo-v2, BYOL and SwAV near DINO, so attention-based segmentation appears shared across self-supervised methods, unlike the k-NN advantage.

**结论边界 · Limits**　原文 8, 17 页

这些性质依赖特定的训练选择。表7中去掉动量教师后，ViT-S/16的k近邻和线性top-1都降到0.1%，即发生坍缩。第17页报告，教师温度高于0.06且不预热时会坍缩，中心化更新过慢（m = 0.999）时也会坍缩。图4的掩码取自最佳注意力头，因此部分差距可能来自训练后对注意力头的挑选。

These properties depend on specific training choices. In Table 7, removing the momentum teacher drops ViT-S/16 to 0.1% k-NN and linear top-1, a collapse. Page 17 reports collapse when the teacher temperature exceeds 0.06 without warm-up, or when centering updates too slowly at m = 0.999. Figure 4 masks come from the best head, so part of the gap could reflect choosing among heads after training.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。DINO的输入是切成图像块的原始像素，块大小改变的是分辨率与计算量，文中并无信息丢失的度量。训练不给标签，但数据增强与局部到全局裁剪相当于任务设定的先验，规定哪些变化应被忽略。学到的变换形成一种表征几何，其中近邻常属同类，注意力能标出物体。二者都靠评估者读出，只说明结构可及，并未证明网络依赖它。

Our interpretation. DINO receives raw pixels cut into patches, and patch size changes resolution and compute, with no evidence here of discarded information. Labels are absent, yet augmentations and local-to-global crops act as task-specified priors about which changes to ignore. The learned transformation yields a representation geometry where neighbors often share classes and attention marks objects. Both are readouts by evaluators, so they show accessible structure without demonstrating that the network relies on it.

</details>

**延伸阅读**　第 5 小节提到这一模型或系列。这里选取初代模型论文。

### 一句话结论

DINO 通过跨视图自蒸馏学习图像表征。部分 ViT 注意力图呈现对象区域，训练中无需提供分割标签。

### 这篇在回答什么问题

作者追问，自监督训练能否让ViT获得监督ViT和卷积网络所缺乏的性质。图1给出一个具体谜题。模型训练时不用任何标签，输入只有图像块，但最后一层[CLS]令牌（不对应任何标签的汇总令牌）的注意力却勾勒出前景物体。作者还报告其冻结特征很适合简单的近邻分类。

### 核心想法和方法

DINO把同一图像的两个增强视图分别送入结构相同的学生网络和教师网络，二者各输出K维分数，并经温度softmax变为概率。学生最小化交叉熵H(Pt, Ps) = −Pt log Ps（式2）。教师不接收梯度，其权重是学生权重的指数滑动平均，输出还要经过中心化和锐化。小尺寸局部裁剪只送入学生，学生须与教师的全局视图对齐（式3）。

### 关键结果

表2在同一ViT-S主干上比较各方法，特征保持冻结，指标为ImageNet验证集top-1准确率。DINO用线性分类器达到77.0%，用加权k近邻达到74.5%。作者复现的BYOL、MoCo-v2和SwAV最高为线性73.5%、k近邻66.6%。这说明仅凭特征距离即可较好地读出类别，但探针可读并不等于网络本身在使用这一结构。

图4直接检验注意力图。作者保留最佳注意力头中[CLS]注意力质量的60%来生成掩码，再用Jaccard相似度（交集除以并集）对照PASCAL VOC12真值评分。ViT-S/16随机权重得22.0，监督训练得27.3，DINO得45.9。第17页附录表中MoCo-v2、BYOL和SwAV与DINO相近，可见注意力分割性质为多种自监督方法共有，与k近邻优势不同。

### 假设和局限

这些性质依赖特定的训练选择。表7中去掉动量教师后，ViT-S/16的k近邻和线性top-1都降到0.1%，即发生坍缩。第17页报告，教师温度高于0.06且不预热时会坍缩，中心化更新过慢（m = 0.999）时也会坍缩。图4的掩码取自最佳注意力头，因此部分差距可能来自训练后对注意力头的挑选。

### 和「SMT / 涌现」课题的关系

与 D12 对照时，先把对象边界可见、下游能读出掩码和预测过程确实依赖对象分开。不同裁剪共享内容的要求本身也会改变哪些结构容易保留。

### 延伸解读

以下为我们的解读。DINO的输入是切成图像块的原始像素，块大小改变的是分辨率与计算量，文中并无信息丢失的度量。训练不给标签，但数据增强与局部到全局裁剪相当于任务设定的先验，规定哪些变化应被忽略。学到的变换形成一种表征几何，其中近邻常属同类，注意力能标出物体。二者都靠评估者读出，只说明结构可及，并未证明网络依赖它。

### 阅读指引

从图 1 的对象边界进入，回到图 2 确认教师和学生获得哪些视图，再检查论文怎样把连续注意力转成可以计算重叠度的掩码。

### 术语表

self-distillation　用同一学习系统中的教师为学生提供目标。

multi-crop　从同一张图像采样不同大小和位置的视图。

attention map　查询词元对其他词元分配的注意力权重。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981e28379c36ac32f395d)
