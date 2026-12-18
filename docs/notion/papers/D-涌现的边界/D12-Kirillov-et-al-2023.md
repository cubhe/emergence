# D12｜Kirillov et al. 2023｜Segment Anything｜SAM 如何根据提示分割图像中的对象

> Notion 原页：https://www.notion.so/43951f3253a981948200ce41c136ea38

> 🧭 **一个点击该分割衬衫还是穿衬衫的人？**  Should one click on a shirt select the shirt or its wearer?

**Segment Anything**  ·  ICCV 2023

Alexander Kirillov, Eric Mintun, Nikhila Ravi, Hanzi Mao, Chloe Rolland, Laura Gustafson, Tete Xiao, Spencer Whitehead, Alexander C. Berg, Wan-Yen Lo, Piotr Dollár, Ross Girshick

**原文**  [arXiv 2304.02643](https://arxiv.org/abs/2304.02643)　·　[PDF](https://arxiv.org/pdf/2304.02643)

**形式**　中英双语精读 2 页，另附英文原文 30 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D12-kirillov-2023-sam.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D12-Original.pdf`* — Segment Anything （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 一个点击该分割衬衫还是穿衬衫的人？</summary>

**直觉与问题 · Question**　原文 2, 4 页

论文想让分割像语言基础模型那样靠提示泛化。“可提示分割”任务要求对点、框、粗掩码或文字等任何提示都输出有效掩码。衬衫上的一个点既可指衬衫也可指穿衣人，两者都算有效。SAM用逾10亿掩码、1100万张图像的SA-1B训练，再在未见过的任务和图像分布上零样本测试。

The paper asks whether segmentation can generalize through prompts, as language foundation models do. Its promptable segmentation task requires a valid mask for any prompt, whether a point, box, rough mask or text. One point on a shirt could mean the shirt or its wearer, and either counts as valid. SAM is trained on SA-1B, over 1 billion masks on 11 million images, then tested zero-shot on unseen tasks and image distributions.

**研究方法 · Method**　原文 5, 16 页

MAE预训练的ViT-H编码器每张图只运行一次，把1024×1024输入变成64×64嵌入。提示编码器与两层解码器在浏览器CPU上约50毫秒给出掩码。单个提示输出三个掩码，训练只回传损失最小者，以免歧义被平均掉。小预测头估计各掩码的IoU（与真值重叠度）供排序。

A heavy MAE-pretrained ViT-H encoder turns a 1024×1024 image into a 64×64 embedding once. A prompt encoder embeds points, boxes, masks or CLIP text, and a two-layer decoder combines them in about 50 ms on a browser CPU. For one prompt it outputs three masks, and training backpropagates only the lowest-loss mask, so ambiguity is not averaged away. A small head predicts each mask's IoU, its overlap with ground truth, for ranking.

**关键证据 · Evidence**　原文 9 页

图9a在23个未见过的数据集上以物体中心单点作提示。SAM最自信的掩码在16个数据集上mIoU高于最强基线RITM，最多高约47 IoU。按真值挑三个输出中最佳者（oracle），SAM在全部23个上胜出。图9b人工评分也更高，SAM均分在1至10分制的7到9之间。

Fig. 9a prompts 23 unseen datasets with one center point. SAM's most confident mask has higher mIoU than RITM, the strongest prior baseline, on 16 of 23 datasets, by up to about 47 IoU points. Choosing the best of SAM's three masks against ground truth (an oracle) beats RITM on all 23. In Fig. 9b, human raters also scored SAM higher, and its mean ratings fall between 7 and 9 on a 1–10 scale.

**再看一步 · Second result**　原文 10, 21 页

表4以AR@1000（1000个候选的平均召回）零样本评估LVIS v1物体候选。SAM为59.3，单输出消融版54.9，LVIS训练的ViTDet-H为63.0，但稀有类SAM以65.8对58.3领先。消融是干预，支持多输出的贡献，但单输出版另用了更密网格与随机排序。

Table 4 tests object proposals on LVIS v1, a task SAM was not trained for, using average recall at 1000 proposals (AR@1000). SAM scores 59.3 overall, an ablated single-output SAM 54.9, and ViTDet-H, trained on LVIS, 63.0. SAM leads ViTDet-H on rare categories, 65.8 versus 58.3. The ablation intervenes on the model, so it supports a role for multiple outputs, though the single-output run also used a denser grid and random ranking.

**结论边界 · Limits**　原文 11 页

表5中以ViTDet-H框作提示，SAM的COCO掩码AP为46.5，低于ViTDet-H的51.0。图11用LVIS真值框，1至10分的人工评分SAM为8.1，ViTDet-H为7.9。作者归因于ViTDet学到标注偏差，这属于假设。评分者或许更偏爱清晰边界。

In Table 5, with ViTDet-H boxes as prompts, SAM's COCO mask AP is 46.5 versus 51.0 for ViTDet-H. In Fig. 11, using LVIS ground-truth boxes, raters on a 1–10 scale give SAM 8.1 and ViTDet-H 7.9. The authors attribute this to ViTDet learning annotation biases, which remains a hypothesis. Alternatively, raters may simply favor crisp boundaries.

**延伸解读 · Commentary**　本笔记

我们的解读。SAM 的训练预先给定了掩码任务。三个候选可容纳整体、部件和子部件等不同解释，候选的具体层级并未逐项固定。位置编码提供空间线索。图 17 的近邻相似性说明语义能被读出，解码器是否依赖这一语义仍是另一个问题。

Our interpretation. Mask supervision specifies the task. Three candidates can accommodate interpretations such as whole, part and subpart, without fixing a hierarchy for each output. Positional codes supply spatial information. Figure 17 shows semantically similar neighbors. Their similarity indicates that semantic information is accessible, leaving open how the decoder uses it.

</details>

**延伸阅读**　第 5 小节提到这一模型或系列。这里选取初代模型论文。

### 一句话结论

SAM 通过大量掩码监督和可提示的分割任务学习对象边界。跨数据集泛化可用于研究对象表征如何迁移。

### 这篇在回答什么问题

论文想让分割像语言基础模型那样靠提示泛化。“可提示分割”任务要求对点、框、粗掩码或文字等任何提示都输出有效掩码。衬衫上的一个点既可指衬衫也可指穿衣人，两者都算有效。SAM用逾10亿掩码、1100万张图像的SA-1B训练，再在未见过的任务和图像分布上零样本测试。

### 核心想法和方法

MAE预训练的ViT-H编码器每张图只运行一次，把1024×1024输入变成64×64嵌入。提示编码器与两层解码器在浏览器CPU上约50毫秒给出掩码。单个提示输出三个掩码，训练只回传损失最小者，以免歧义被平均掉。小预测头估计各掩码的IoU（与真值重叠度）供排序。

### 关键结果

图9a在23个未见过的数据集上以物体中心单点作提示。SAM最自信的掩码在16个数据集上mIoU高于最强基线RITM，最多高约47 IoU。按真值挑三个输出中最佳者（oracle），SAM在全部23个上胜出。图9b人工评分也更高，SAM均分在1至10分制的7到9之间。

表4以AR@1000（1000个候选的平均召回）零样本评估LVIS v1物体候选。SAM为59.3，单输出消融版54.9，LVIS训练的ViTDet-H为63.0，但稀有类SAM以65.8对58.3领先。消融是干预，支持多输出的贡献，但单输出版另用了更密网格与随机排序。

### 假设和局限

表5中以ViTDet-H框作提示，SAM的COCO掩码AP为46.5，低于ViTDet-H的51.0。图11用LVIS真值框，1至10分的人工评分SAM为8.1，ViTDet-H为7.9。作者归因于ViTDet学到标注偏差，这属于假设。评分者或许更偏爱清晰边界。

### 和「SMT / 涌现」课题的关系

作为第 5 小节的对照，分割已经写进目标。比较 SAM 与 DINO 的对象边界时，应同时比较监督来源、提示信息和读出办法。

### 延伸解读

我们的解读。SAM 的训练预先给定了掩码任务。三个候选可容纳整体、部件和子部件等不同解释，候选的具体层级并未逐项固定。位置编码提供空间线索。图 17 的近邻相似性说明语义能被读出，解码器是否依赖这一语义仍是另一个问题。

### 阅读指引

先看图 1 的任务和数据来源，再看图 4 的提示与多个候选掩码。对照单点提示的评估，留意模型选择和最佳候选两种口径。

### 术语表

prompt　给出点、框或掩码等目标线索。

mask decoder　由图像和提示特征产生候选掩码。

ambiguity　同一提示可合理地指向部分或整体。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981e28379c36ac32f395d)
