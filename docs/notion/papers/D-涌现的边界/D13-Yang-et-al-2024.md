# D13｜Yang et al. 2024｜Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data｜Depth Anything 如何利用大规模无标注数据学习深度

> Notion 原页：https://www.notion.so/43951f3253a9816ebedffa2719d2bb13

> 🧭 **海量无标注图像何时能让单目深度更稳健？**  When do unlabeled images make monocular depth more robust?

**Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data**  ·  CVPR 2024

Lihe Yang, Bingyi Kang, Zilong Huang, Xiaogang Xu, Jiashi Feng, Hengshuang Zhao

**原文**  [arXiv 2401.10891](https://arxiv.org/abs/2401.10891)　·　[PDF](https://arxiv.org/pdf/2401.10891)

**形式**　中英双语精读 2 页，另附英文原文 18 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D13-yang-2024-depth-anything.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D13-Original.pdf`* — Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 海量无标注图像何时能让单目深度更稳健？</summary>

**直觉与问题 · Question**　原文 2, 4 页

论文追问，已用150万张标注图像训练的单目深度模型，能否再从约6200万张无标注照片中获益。作者遇到一个难题，直接用教师模型生成的伪深度标签训练学生，并未超过仅用标注数据的基线。他们推测师生共享预训练与架构，容易犯相同的错。主张是加大学生的学习难度，才能释放无标注数据的价值。

The paper asks whether about 62M unlabeled photos can improve a depth estimator already trained on 1.5M labeled images. A puzzle motivates it. Simply training a student on teacher-made pseudo depth labels gave no gain over the labeled-only baseline. The authors tentatively attribute this to teacher and student sharing pretraining and architecture and so making similar mistakes. Their claim is that making the student's task harder unlocks the unlabeled data.

**研究方法 · Method**　原文 3–4 页

教师模型用仿射不变损失学习标注图像。深度先转为视差即逆深度，再按每张图的中位数平移、按平均偏差缩放。教师为干净无标注图像打伪标签。重新初始化的学生看到经颜色抖动、模糊和CutMix拼接的强扰动图像，却须拟合干净伪标签。另有余弦损失把学生特征拉向冻结的DINOv2编码器。

A teacher learns from labeled images with an affine-invariant loss. Depth becomes inverse depth, then each map is shifted by its median and scaled by its mean deviation. The teacher labels clean unlabeled images. A re-initialized student sees strongly perturbed copies (color jitter, blur, CutMix splices), yet must match the clean pseudo labels. A cosine loss pulls student features toward a frozen DINOv2 encoder.

**关键证据 · Evidence**　原文 8 页

表9（ViT-L，零样本AbsRel，无单位，越低越好）中，DDAD上仅标注数据为0.245，加入伪标签为0.242，ETH3D却由0.134升至0.138。在 DDAD 上，加入强扰动降至 0.235，再加特征对齐降至 0.230。各数据集收益不同。

Table 9 (ViT-L, zero-shot AbsRel, a unitless relative error where lower is better) separates the ingredients. On DDAD, labeled data alone gives 0.245. Adding pseudo-labeled images gives 0.242, while ETH3D worsens from 0.134 to 0.138. Adding strong perturbations lowers DDAD to 0.235, and adding feature alignment to 0.230. Gains varied across datasets.

**再看一步 · Second result**　原文 9 页

ViT-S补充消融检验对齐约束。车头车尾语义特征相近而深度不同，故相似度超过阈值α的像素不计入。表12六个未见集平均AbsRel在α=1.00时为0.188，0.85时为0.175。表13改在标注数据上对齐为0.179，无对齐0.180，作者推测与人工标签更干净有关。

Supplementary ablations on ViT-S test the DINOv2 constraint. Because semantic features can match across a car's front and rear while depth differs, pixels above a cosine-similarity margin α are excluded. Table 12 gives mean AbsRel over six unseen sets of 0.188 at α = 1.00 and 0.175 at 0.85. In Table 13, aligning on labeled data instead gives 0.179 versus 0.180 without alignment, which the authors tentatively link to cleaner manual labels.

**结论边界 · Limits**　原文 5, 9 页

零样本分数在预测的尺度和平移手动对齐真值后计算，因此衡量相对深度，度量深度需另行微调。表2与MiDaS的对比同时改变训练数据、初始化和流程，增益不能只归于无标注数据，且MiDaS用过KITTI和NYUv2训练图像。伪标签还会继承教师的错误，这六个测试集未必能暴露。

Zero-shot scores are computed after the prediction's scale and shift are manually aligned to ground truth, so they measure relative depth, and metric depth requires fine-tuning. The Table 2 comparison with MiDaS changes training data, initialization and pipeline together, so the gain cannot be credited to unlabeled data alone, and MiDaS saw KITTI and NYUv2 training images. Pseudo labels also inherit teacher errors, which the six test sets may not reveal.

**延伸解读 · Commentary**　本笔记

我们的解读。模型输入是原始RGB像素，被切成14像素的图块，这种切分未必丢失信息。学到的变换由从强扰动视图复现干净伪标签这一要求塑造。预测目标是去除尺度与平移后的相对几何。任务先验来自DINOv2特征和天空最远规则。表10–11显示微调后特征可迁移到分割，不说明深度解码器因果地依赖语义。

Our interpretation. The model receives raw RGB pixels cut into 14-pixel patches, a tokenization that need not discard information. The learned transformation is shaped by having to reproduce clean pseudo labels from strongly perturbed views. Its predictive target is relative geometry, up to scale and shift. Task-specified priors enter through DINOv2 features and a sky-as-farthest rule. Fine-tuned segmentation gains (Tables 10–11) show transferable features, which does not show the depth decoder uses semantics causally.

</details>

**延伸阅读**　第 5 小节提到这一模型或系列。这里选取初代模型论文。

### 一句话结论

Depth Anything 结合教师伪标签、强扰动和特征对齐，改善跨数据集的单目相对深度估计。

### 这篇在回答什么问题

论文追问，已用150万张标注图像训练的单目深度模型，能否再从约6200万张无标注照片中获益。作者遇到一个难题，直接用教师模型生成的伪深度标签训练学生，并未超过仅用标注数据的基线。他们推测师生共享预训练与架构，容易犯相同的错。主张是加大学生的学习难度，才能释放无标注数据的价值。

### 核心想法和方法

教师模型用仿射不变损失学习标注图像。深度先转为视差即逆深度，再按每张图的中位数平移、按平均偏差缩放。教师为干净无标注图像打伪标签。重新初始化的学生看到经颜色抖动、模糊和CutMix拼接的强扰动图像，却须拟合干净伪标签。另有余弦损失把学生特征拉向冻结的DINOv2编码器。

### 关键结果

表9（ViT-L，零样本AbsRel，无单位，越低越好）中，DDAD上仅标注数据为0.245，加入伪标签为0.242，ETH3D却由0.134升至0.138。在 DDAD 上，加入强扰动降至 0.235，再加特征对齐降至 0.230。各数据集收益不同。

ViT-S补充消融检验对齐约束。车头车尾语义特征相近而深度不同，故相似度超过阈值α的像素不计入。表12六个未见集平均AbsRel在α=1.00时为0.188，0.85时为0.175。表13改在标注数据上对齐为0.179，无对齐0.180，作者推测与人工标签更干净有关。

### 假设和局限

零样本分数在预测的尺度和平移手动对齐真值后计算，因此衡量相对深度，度量深度需另行微调。表2与MiDaS的对比同时改变训练数据、初始化和流程，增益不能只归于无标注数据，且MiDaS用过KITTI和NYUv2训练图像。伪标签还会继承教师的错误，这六个测试集未必能暴露。

### 和「SMT / 涌现」课题的关系

收录初代 Depth Anything。即使图像没有人工深度标签，学生仍被明确要求预测深度。它适合研究深度表征怎样组织和迁移，纯视频预测中的几何涌现需要独立证据。

### 延伸解读

我们的解读。模型输入是原始RGB像素，被切成14像素的图块，这种切分未必丢失信息。学到的变换由从强扰动视图复现干净伪标签这一要求塑造。预测目标是去除尺度与平移后的相对几何。任务先验来自DINOv2特征和天空最远规则。表10–11显示微调后特征可迁移到分割，不说明深度解码器因果地依赖语义。

### 阅读指引

从训练流程看教师和学生分别看到的图像，再用表 9 逐项检查扰动与特征对齐的贡献。表 12、13 解释了为什么约束强度也重要。

### 术语表

pseudo-label　教师模型替无标注图像产生的目标。

relative depth　整体尺度等自由度尚未确定的深度。

AbsRel　绝对误差与真值深度之比的平均值。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981e28379c36ac32f395d)
