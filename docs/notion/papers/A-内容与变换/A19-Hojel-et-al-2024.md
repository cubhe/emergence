# A19｜Hojel et al. 2024｜Finding Visual Task Vectors｜寻找视觉任务向量

> Notion 原页：https://www.notion.so/43951f3253a981658f39c84db2e77901

> 🧭 **视觉模型不看示例也能知道该做什么任务吗？**  Can a vision model know its task without seeing an example?

**Finding Visual Task Vectors**  ·  ECCV 2024

Alberto Hojel, Yutong Bai, Trevor Darrell, Amir Globerson, Amir Bar

**原文**  [arXiv 2404.05729](https://arxiv.org/abs/2404.05729)　·　[PDF](https://arxiv.org/pdf/2404.05729)

**形式**　中英双语精读 2 页，另附英文原文 32 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `A19-hojel-2024-visual-task-vectors.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A19-arXiv-2404.05729.pdf`* — Finding Visual Task Vectors （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 视觉模型不看示例也能知道该做什么任务吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

想象一个2×2拼图。左上是灰度图，右上是它的彩色原图，左下是一张新的灰度查询图，模型需要在右下补出彩色版本。作者想知道，模型是否在内部把“上色”这类任务压缩成了某些激活。他们报告，把MAE-VQGAN部分注意力头的输出替换为该任务的平均激活后，即使去掉示例对，模型仍能完成任务，而且得分高于普通的一次示例提示。

Picture a 2×2 grid. The top left holds a grayscale photo, the top right holds its color original, and the bottom left holds a new grayscale query. The model must fill in the bottom right. The authors ask whether the model internally compresses a task like 'colorize' into specific activations. They report that replacing some MAE-VQGAN attention-head outputs with task-averaged activations lets the model do the task with no example pair, and that it scores better than ordinary one-shot prompting.

**研究方法 · Method**　原文 5, 7 页

作者对每个任务和每个位置i=(l,m,k)，即层、头与词元，计算注意力头输出的平均值μ。打分ρ用全部任务混合时的方差除以任务内的平均方差（式4），主要用来建立直觉。搜索时，每个位置是否被替换都设为一个概率为σ(θ)的伯努利变量，再用REINFORCE依据查询输出上的任务损失更新θ（式5）。词元被归为CLS、查询象限和掩码象限三组，以缩小搜索空间。

For each task and each position i=(l,m,k), meaning block, head and token, the authors average the head output to get μ. A score ρ divides the variance over all tasks by the mean within-task variance (Eq. 4) and serves for intuition. The search treats patching each position as a Bernoulli variable with probability σ(θ). It updates θ with REINFORCE using the task loss on the query output (Eq. 5). Tokens are grouped into CLS, query and mask quadrants to shrink the search.

**关键证据 · Evidence**　原文 8, 12 页

表2给出Pascal-5i四个划分上的均值与标准差，每个划分使用1000对提示与查询。在完全不给示例时，任务特定替换的分割mIoU为0.353，一次示例的MAE-VQGAN为0.338。弱光增强的MSE由0.685降至0.458，上色由0.618降至0.453，修补由0.550降至0.480。这是一种改变模型输出的行为干预，说明被替换的均值能够驱动行为。分割的提升处于一个标准差以内。

Table 2 gives means and standard deviations over four Pascal-5i splits, with 1000 prompt-query pairs per split. With no example, task-specific patching reaches segmentation mIoU 0.353, against 0.338 for one-shot MAE-VQGAN. It cuts MSE from 0.685 to 0.458 for low-light enhancement, from 0.618 to 0.453 for colorization, and from 0.550 to 0.480 for inpainting. Because this intervention changes the model's output, it shows the patched means can steer behavior. The segmentation gain lies within one standard deviation.

**再看一步 · Second result**　原文 11–12 页

表1显示，方差比打分与按任务聚类的清晰程度相关。头（26，3）得分2.1663，轮廓系数为0.3583，Davies-Bouldin指数为1.2744。头（2，16）得分0.0221，轮廓系数为−0.0518，Davies-Bouldin指数为21.8265。然而表2中，直接替换高分象限只得到分割mIoU 0.150和弱光增强MSE 4.875。事后能读出的任务信息，并不保证在这些位置替换就能引导模型。

Table 1 shows that the variance-ratio score tracks how cleanly heads cluster by task. Head (26, 3) scores 2.1663, with a Silhouette score of 0.3583 and a Davies-Bouldin score of 1.2744. Head (2, 16) scores 0.0221, with a Silhouette score of −0.0518 and a Davies-Bouldin score of 21.8265. Yet in Table 2, naively patching the top-scoring quadrants gives segmentation mIoU 0.150 and low-light MSE 4.875. Task information that is readable after the fact does not guarantee that patching those positions steers the model.

**结论边界 · Limits**　原文 7–8, 21 页

有两点需要谨慎。其一，REINFORCE每50步依据留出测试集上的评估挑选最佳检查点，第 8 页另写用验证集计分，两个集合是否重合需要核查。其二，每个被替换的均值汇总了许多示例，因此胜过单个提示，也许只是平均掉了提示特有的噪声。作者自己也把一次示例的失败归因于对具体提示的依赖。被替换的位置还可能同时携带网格布局和任务身份。

Two cautions limit the reading. First, the REINFORCE run keeps the best checkpoint every 50 steps by evaluating on a held-out test set, while p. 8 describes validation scoring. Whether these sets overlap needs checking. Second, each patched mean pools many demonstrations. Beating a single prompt may therefore reflect averaging away prompt-specific noise, which the authors themselves link to one-shot failures. The patched sites might also carry grid layout as well as task identity.

**实验设想 · Proposed test**　未实施

我们固定多任务替换位置，只改变注入的均值。均值分别来自分割、上色、弱光增强或恒等复制任务，各由1、10或100个示例平均得到。在同一位置注入恒等复制均值作为公平对照。指标为匹配任务的mIoU或MSE，以及输出转向所注入任务的比例。若输出随注入的均值切换，且随示例数增加而改善，支持这些位置承载共享的任务变量。若恒等复制均值同样有效，增益更可能来自布局或平均效应。

We would fix the multi-task patch positions and vary only which mean is injected. Means come from segmentation, colorization, low-light enhancement or identity-copy, each averaged over 1, 10 or 100 demonstrations. Identity-copy means at the same positions form the fair control. We score task-matched mIoU or MSE, plus how often outputs adopt the injected task. If outputs follow the injected mean and improve with more demonstrations, the sites may hold a shared task variable. If identity-copy means work equally well, the gains may reflect layout or averaging.

</details>

### 一句话结论

替换视觉模型中经过筛选的注意力头输出，可以在移除示例后引导模型完成任务。最容易分类的位置未必最适合干预。

### 这篇在回答什么问题

想象一个2×2拼图。左上是灰度图，右上是它的彩色原图，左下是一张新的灰度查询图，模型需要在右下补出彩色版本。作者想知道，模型是否在内部把“上色”这类任务压缩成了某些激活。他们报告，把MAE-VQGAN部分注意力头的输出替换为该任务的平均激活后，即使去掉示例对，模型仍能完成任务，而且得分高于普通的一次示例提示。

### 核心想法和方法

作者对每个任务和每个位置i=(l,m,k)，即层、头与词元，计算注意力头输出的平均值μ。打分ρ用全部任务混合时的方差除以任务内的平均方差（式4），主要用来建立直觉。搜索时，每个位置是否被替换都设为一个概率为σ(θ)的伯努利变量，再用REINFORCE依据查询输出上的任务损失更新θ（式5）。词元被归为CLS、查询象限和掩码象限三组，以缩小搜索空间。

### 关键结果

表2给出Pascal-5i四个划分上的均值与标准差，每个划分使用1000对提示与查询。在完全不给示例时，任务特定替换的分割mIoU为0.353，一次示例的MAE-VQGAN为0.338。弱光增强的MSE由0.685降至0.458，上色由0.618降至0.453，修补由0.550降至0.480。这是一种改变模型输出的行为干预，说明被替换的均值能够驱动行为。分割的提升处于一个标准差以内。

表1显示，方差比打分与按任务聚类的清晰程度相关。头（26，3）得分2.1663，轮廓系数为0.3583，Davies-Bouldin指数为1.2744。头（2，16）得分0.0221，轮廓系数为−0.0518，Davies-Bouldin指数为21.8265。然而表2中，直接替换高分象限只得到分割mIoU 0.150和弱光增强MSE 4.875。事后能读出的任务信息，并不保证在这些位置替换就能引导模型。

### 假设和局限

有两点需要谨慎。其一，REINFORCE每50步依据留出测试集上的评估挑选最佳检查点，第 8 页另写用验证集计分，两个集合是否重合需要核查。其二，每个被替换的均值汇总了许多示例，因此胜过单个提示，也许只是平均掉了提示特有的噪声。作者自己也把一次示例的失败归因于对具体提示的依赖。被替换的位置还可能同时携带网格布局和任务身份。

### 和「SMT / 涌现」课题的关系

在讨论 01 的记号里，注入的位置和注入的数值都有可能携带任务信息。若每换一个任务就重新选择一次位置，计算传递成本时也要算上选择位置所需的信息。

### 可以动手的小实验

本笔记提出的实验，尚未执行。我们固定多任务替换位置，只改变注入的均值。均值分别来自分割、上色、弱光增强或恒等复制任务，各由1、10或100个示例平均得到。在同一位置注入恒等复制均值作为公平对照。指标为匹配任务的mIoU或MSE，以及输出转向所注入任务的比例。若输出随注入的均值切换，且随示例数增加而改善，支持这些位置承载共享的任务变量。若恒等复制均值同样有效，增益更可能来自布局或平均效应。

### 阅读指引

先看第 1 页图 1，再比较第 11–12 页表 1 和表 2。分开考察激活的位置与写入的值。

### 术语表

激活替换 Activation patching · 在指定层和位置换入另一份激活。

任务向量 Task vector · 这里由按任务聚合的特征及选定位置共同实现。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
