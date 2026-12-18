# B12｜Nguyen et al. 2025｜An Image is Worth More Than 16x16 Patches: Exploring Transformers on Individual Pixels｜超越 16×16 图块，探索单像素 Transformer

> Notion 原页：https://www.notion.so/43951f3253a9818bb9aac01936a5c916

> 🧭 **把每个像素当词元，视觉模型还需要局部性吗？**  If every pixel is a token, does vision still need locality?

**An Image is Worth More Than 16x16 Patches: Exploring Transformers on Individual Pixels**  ·  ICLR 2025

Duy-Kien Nguyen, Mahmoud Assran, Unnat Jain, Martin R. Oswald, Cees G. M. Snoek, Xinlei Chen

**原文**  [arXiv 2406.09415](https://arxiv.org/abs/2406.09415)　·　[PDF](https://arxiv.org/pdf/2406.09415)

**形式**　中英双语精读 2 页，另附英文原文 21 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `B12-nguyen-2025-individual-pixels.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `B12-Original.pdf`* — An Image is Worth More Than 16x16 Patches: Exploring Transformers on Individual Pixels （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 把每个像素当词元，视觉模型还需要局部性吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

作者追问视觉模型是否必须被告知相邻像素更相关。设想把32×32图像拆成1024个无序像素交给模型，每个像素只带一个从零学习的位置编码。在分类、深度回归、掩码自编码和扩散生成中，该无局部性设计在小规模实验里与同尺寸分块基线持平或更优，作者因此认为局部性有用但非必需。

The authors ask whether vision models must be told that neighboring pixels belong together. Imagine giving a Transformer a 32×32 image as an unordered bag of 1,024 colored dots, each tagged with a position code it must learn from scratch. In classification, depth regression, masked autoencoding and diffusion generation, this locality-free design matched or beat same-size patch baselines at the small scales tested. The authors conclude locality is useful but unnecessary.

**研究方法 · Method**　原文 4, 6 页

每个RGB像素经共享的线性映射f从三维变为d维向量，成为一个词元，再加上可学习的位置编码，不预设二维网格。分块大小p、输入尺寸H×W与序列长度L满足L = H×W/p²，p = 1时L = H×W。位置编码加入前，各像素共享同一投影，而注意力计算随L二次增长。

Each RGB pixel becomes a token through a shared linear map f from three values to a d-dimensional vector. A learnable position embedding is added, with no 2D grid prior, and a standard Transformer stack follows. Patch size p, input size H×W and sequence length L are linked by L = H×W/p², so p = 1 gives L = H×W. The pixel projection is shared across locations before positional codes are added, and attention cost grows quadratically with L.

**关键证据 · Evidence**　原文 5 页

表3a给出最直接的对比。在CIFAR-100原生32×32分辨率、从零监督训练下，ViT-T/1的top-1准确率为85.1%，ViT-T/2为83.6%，ViT-S/1为86.4%，ViT-S/2为83.7%。模型规模相同，但像素词元使序列长度变为四倍。这说明无局部性词元在该规模下能学得好，但没有分离出增益来自哪个因素。

Table 3a gives the cleanest comparison. On CIFAR-100 at native 32×32 resolution, trained from scratch with supervision, ViT-T/1 reached 85.1% top-1 accuracy versus 83.6% for ViT-T/2, and ViT-S/1 reached 86.4% versus 83.7% for ViT-S/2. Model size was matched, though pixel tokens mean four times longer sequences. This shows locality-free tokens can learn well at this scale, without isolating which factor drives the gain.

**再看一步 · Second result**　原文 8–9 页

第5节在ImageNet上以224×224输入、16×16词元考察标准ViT-B。去掉位置编码后，top-1准确率仅从正余弦编码的82.7%降到81.2%。分块前施加固定像素置换的伤害大得多，25K次无距离约束交换使准确率下降25.2个百分点（图5），交换距离越大损害越重。作者推测置换同时破坏了位置等变性，说明局部性缺失后共享权重更显重要。

Section 5 probes standard ViT-B on ImageNet at 224×224 with 16×16 tokens. Removing position embeddings lowered top-1 accuracy only from 82.7% with sin-cos to 81.2%. A fixed pixel permutation before patchification hurt far more, and with 25K unconstrained swaps accuracy fell by 25.2 points (Fig. 5). Larger swap distances did more damage. The authors hypothesize shuffling also breaks location equivariance, so shared weights matter once locality is gone.

**结论边界 · Limits**　原文 6, 20 页

部分ImageNet监督实验使用28×28输入，图2a显示在固定序列长度下缩小输入时1×1变体最差。双三次降采样会混合相邻像素，暗含局部性。表8改用单像素降采样，ViT-B/1的top-1准确率为75.6%，ViT-B/2为70.5%。此外增益与更长序列同时出现，词元数量与去除局部性的作用仍部分混杂。

Some supervised ImageNet runs used 28×28 inputs, and Fig. 2a shows that at fixed sequence length, shrinking input size makes the 1×1 variant worst. Bicubic downsizing also mixes neighboring pixels, a hidden locality source. Table 8 tests this with single-pixel downsizing, where ViT-B/1 scored 75.6% versus 70.5% for ViT-B/2. Gains also coincide with longer sequences, so token count and locality removal remain partly confounded.

**延伸解读 · Commentary**　本笔记

我们的解读。单像素模型给每个 RGB 像素一个固定位置槽。它知道同一槽位在不同图像中始终对应同一位置，槽位之间的邻接关系则留给学习。固定输入尺寸时，减小图块改变词元粒度。注意力分布本身还不能确认模型是否使用了所学的空间关系。

Our interpretation. In the pixel model, each RGB value has a consistent address across images. The model can learn how those addresses relate in space. At fixed resolution, smaller patches change token granularity while the pixels stay the same. Attention maps alone leave open whether the model uses any recovered spatial relations.

</details>

### 一句话结论

直接把一个 RGB 像素当作一个词元也能完成视觉任务。输入粒度、序列长度和有效计算量会一起改变。

### 这篇在回答什么问题

作者追问视觉模型是否必须被告知相邻像素更相关。设想把32×32图像拆成1024个无序像素交给模型，每个像素只带一个从零学习的位置编码。在分类、深度回归、掩码自编码和扩散生成中，该无局部性设计在小规模实验里与同尺寸分块基线持平或更优，作者因此认为局部性有用但非必需。

### 核心想法和方法

每个RGB像素经共享的线性映射f从三维变为d维向量，成为一个词元，再加上可学习的位置编码，不预设二维网格。分块大小p、输入尺寸H×W与序列长度L满足L = H×W/p²，p = 1时L = H×W。位置编码加入前，各像素共享同一投影，而注意力计算随L二次增长。

### 关键结果

表3a给出最直接的对比。在CIFAR-100原生32×32分辨率、从零监督训练下，ViT-T/1的top-1准确率为85.1%，ViT-T/2为83.6%，ViT-S/1为86.4%，ViT-S/2为83.7%。模型规模相同，但像素词元使序列长度变为四倍。这说明无局部性词元在该规模下能学得好，但没有分离出增益来自哪个因素。

第5节在ImageNet上以224×224输入、16×16词元考察标准ViT-B。去掉位置编码后，top-1准确率仅从正余弦编码的82.7%降到81.2%。分块前施加固定像素置换的伤害大得多，25K次无距离约束交换使准确率下降25.2个百分点（图5），交换距离越大损害越重。作者推测置换同时破坏了位置等变性，说明局部性缺失后共享权重更显重要。

### 假设和局限

部分ImageNet监督实验使用28×28输入，图2a显示在固定序列长度下缩小输入时1×1变体最差。双三次降采样会混合相邻像素，暗含局部性。表8改用单像素降采样，ViT-B/1的top-1准确率为75.6%，ViT-B/2为70.5%。此外增益与更长序列同时出现，词元数量与去除局部性的作用仍部分混杂。

### 和「SMT / 涌现」课题的关系

和 B01 对读。知道每个像素属于哪个固定槽位、知道两个槽位相邻、能从自然图像统计恢复相邻关系，是三个不同条件。像素级输入也可能经过带有局部性的缩放。

### 延伸解读

我们的解读。单像素模型给每个 RGB 像素一个固定位置槽。它知道同一槽位在不同图像中始终对应同一位置，槽位之间的邻接关系则留给学习。固定输入尺寸时，减小图块改变词元粒度。注意力分布本身还不能确认模型是否使用了所学的空间关系。

### 阅读指引

先读表 3a 的原生分辨率对比，再看图 2 固定序列长度时的结果。用图 5 和表 8 检查打乱像素与降采样各自改变了什么。

### 术语表

pixel token　由单个像素生成的词元。

sequence length　一次送入模型的词元数量。

pixel permutation　改变像素在输入槽位中的对应次序。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a98113a090f32dc99feaeb)
