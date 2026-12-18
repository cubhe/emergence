# A22｜Wei et al. 2026｜PixelUMM: Encoder-Free Unified Image and Video Understanding and Generation｜PixelUMM 如何直接从像素统一图像与视频的理解和生成

> Notion 原页：https://www.notion.so/43951f3253a981efafb4ffa0b126341e

> 🧭 **只靠一层线性映射，像素能同时被看懂和生成吗？**  Can one linear layer on raw pixels serve seeing and generating?

**PixelUMM: Encoder-Free Unified Image and Video Understanding and Generation**  ·  arXiv 2026

Cong Wei, Xuanchi Ren, Bryan Chu, Weiming Ren, Huan Ling, Jiahui Huang, Laura Leal-Taixé, Sanja Fidler, Wenhu Chen, Zian Wang, Jay Zhangjie Wu

**原文**  [arXiv 2609.38597](https://arxiv.org/abs/2609.38597)　·　[PDF](https://arxiv.org/pdf/2609.38597)

**形式**　中英双语精读 2 页，另附英文原文 31 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `A22-wei-2026-pixelumm.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A22-Original.pdf`* — PixelUMM: Encoder-Free Unified Image and Video Understanding and Generation （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 只靠一层线性映射，像素能同时被看懂和生成吗？</summary>

**直觉与问题 · Question**　原文 4–5 页

设想把图像切成16×16小块、把视频切成4×16×16时空管块，每块只经一层线性层进入共享主干。PixelUMM追问，这样的接口能否让一个模型既回答图像与视频问题，又生成图像与视频。作者报告其不用预训练视觉编码器或VAE，在多项基准上具有竞争力，这属于经验结果。

Picture an image cut into 16×16 tiles and a video cut into 4×16×16 blocks. Each block is flattened and passed through one linear layer into a shared backbone. PixelUMM asks whether this simple interface lets a single model answer questions about images and videos and also generate them. The authors report competitive benchmark performance without a pretrained vision encoder or VAE. This is an empirical result.

**研究方法 · Method**　原文 5, 7 页

每个RGB小块或管块只经一层线性层映射到隐藏维度，理解与生成各有独立投影（式1）。混合Transformer主干把文本和干净视觉token交给理解专家，把带噪token交给生成专家，二者共享自注意力（图3）。生成目标按z=(1−t)x+tε加噪，模型预测干净像素，损失在速度空间计算。

Each raw RGB patch or tubelet is mapped to the hidden size by one linear layer, with separate understanding and generation projections (Eq. 1). A Mixture-of-Transformers backbone routes text and clean visual tokens to an understanding expert and noisy tokens to a generation expert, and all tokens share self-attention (Fig. 3). Generation targets are noised as z = (1−t)x + tε. The model predicts clean pixels, and the loss is computed in velocity space.

**关键证据 · Evidence**　原文 13–14 页

图13测量线性像素头的网格接缝。在72个匹配提示上，16像素块边界的RGB边缘强度与4帧管块边界的帧间差异都按全视频均值归一化。线性头F3-R01升幅最大，空间比值1.078、时间比值1.160，Wan式卷积头F3-R02接近基线。这只量化伪影而未揭示机制。

Fig. 13 measures grid seams left by the linear pixel head. Over 72 matched prompts, RGB edge intensity at 16-pixel patch boundaries and frame differences at 4-frame tubelet boundaries were each normalized by the video-wide mean. The linear head F3-R01 showed the largest elevations, with a spatial ratio of 1.078 and a temporal ratio of 1.160. The Wan-style convolutional head F3-R02 sat near baseline. This quantifies the artifacts without revealing their mechanism.

**再看一步 · Second result**　原文 10, 20 页

表4在F8-R01上比较两种视频理解输入。密集模式以4 FPS采样并把4帧组成管块，稀疏模式以1 FPS采样并逐帧投影。四项基准上密集减稀疏的差值介于−0.68与+0.07分之间，LVBench不变。管块未带来明显增益或损害，而F2显示更强压缩伴随更高视频生成训练损失。

Table 4 compares two video-understanding inputs at F8-R01. Dense mode samples at 4 FPS and groups 4 frames into tubelets. Sparse mode samples at 1 FPS and projects frames independently. Across four benchmarks, dense minus sparse ranged from −0.68 to +0.07 points, with LVBench unchanged. Tubelets neither clearly helped nor clearly hurt understanding here. By contrast, F2 ties stronger compression to higher video-generation training loss.

**结论边界 · Limits**　原文 15, 21 页

表5至表9的基线训练数据不同，作者明言这些分数不能判定架构优劣或收敛快慢。F4中，10K步时VAE空间损失约为像素空间的4.3倍，但两者在不同空间度量，尺度差异就可能造成这一差距。作者因此不将其解读为像素空间学得更快或图像更好，且像素训练偶有损失尖峰。

Benchmark baselines in Tables 5–9 were trained on different data, so the authors state the scores cannot rank architectures or convergence speed. In F4, the VAE-space loss at 10K steps was about 4.3× the pixel-space loss. The two losses are measured in different spaces, so a difference in scale can explain the gap. The authors do not read it as faster pixel-space learning or better images, and pixel training showed occasional loss spikes.

**延伸解读 · Commentary**　本笔记

我们的解读。把像素分组展平可以无损，后续投影能否逆转还取决于映射的秩。即使可逆，也无法保证能线性读出物体或运动。干净像素给出生成目标，专家路由、注意力掩码和三轴旋转位置编码还提供了结构。隐藏状态中有哪些坐标、模型如何使用它们，仍有待解释。

Our interpretation. Grouping pixels can preserve all values. Whether the subsequent projection is invertible depends on its rank. Even an invertible map need not make motion linearly accessible. Clean pixels supply a generation target, while expert routing, attention masks and three-axis rotary positions supply structure. The coordinates of hidden states and their causal roles remain open.

</details>

### 一句话结论

PixelUMM 用线性投影连接像素与多模态主干，取消独立视觉编码器，同时保留时空分组、位置编码和专家分工。

### 这篇在回答什么问题

设想把图像切成16×16小块、把视频切成4×16×16时空管块，每块只经一层线性层进入共享主干。PixelUMM追问，这样的接口能否让一个模型既回答图像与视频问题，又生成图像与视频。作者报告其不用预训练视觉编码器或VAE，在多项基准上具有竞争力，这属于经验结果。

### 核心想法和方法

每个RGB小块或管块只经一层线性层映射到隐藏维度，理解与生成各有独立投影（式1）。混合Transformer主干把文本和干净视觉token交给理解专家，把带噪token交给生成专家，二者共享自注意力（图3）。生成目标按z=(1−t)x+tε加噪，模型预测干净像素，损失在速度空间计算。

### 关键结果

图13测量线性像素头的网格接缝。在72个匹配提示上，16像素块边界的RGB边缘强度与4帧管块边界的帧间差异都按全视频均值归一化。线性头F3-R01升幅最大，空间比值1.078、时间比值1.160，Wan式卷积头F3-R02接近基线。这只量化伪影而未揭示机制。

表4在F8-R01上比较两种视频理解输入。密集模式以4 FPS采样并把4帧组成管块，稀疏模式以1 FPS采样并逐帧投影。四项基准上密集减稀疏的差值介于−0.68与+0.07分之间，LVBench不变。管块未带来明显增益或损害，而F2显示更强压缩伴随更高视频生成训练损失。

### 假设和局限

表5至表9的基线训练数据不同，作者明言这些分数不能判定架构优劣或收敛快慢。F4中，10K步时VAE空间损失约为像素空间的4.3倍，但两者在不同空间度量，尺度差异就可能造成这一差距。作者因此不将其解读为像素空间学得更快或图像更好，且像素训练偶有损失尖峰。

### 和「SMT / 涌现」课题的关系

对应第 5 小节里对「原生」视觉的疑问。视觉信号可以直接进入主干，目标仍由语言和生成任务共同规定。图 13 还展示了分块边界如何在生成结果中留下痕迹。

### 延伸解读

我们的解读。把像素分组展平可以无损，后续投影能否逆转还取决于映射的秩。即使可逆，也无法保证能线性读出物体或运动。干净像素给出生成目标，专家路由、注意力掩码和三轴旋转位置编码还提供了结构。隐藏状态中有哪些坐标、模型如何使用它们，仍有待解释。

### 阅读指引

先读图 3 与式 1 的输入路径。再看图 13 的块间接缝和表 4 的采样对比，分别判断输入端、预测主干和输出端各自带来的限制。

### 术语表

tubelet　把连续多帧同一区域的像素组合为一个词元。

shared attention　不同任务的词元共用注意力计算。

flow matching　学习连接噪声与数据的连续变化。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981e28379c36ac32f395d)
