# C11｜Lotter et al. 2017｜Deep Predictive Coding Networks for Video Prediction and Unsupervised Learning｜用于视频预测和无监督学习的深层预测编码网络

> Notion 原页：https://www.notion.so/43951f3253a981b6bf99ebe5b3b22027

> 🧭 **预测下一帧能让姿态变得可读吗？**  Does predicting the next frame make hidden pose readable?

**Deep Predictive Coding Networks for Video Prediction and Unsupervised Learning**  ·  ICLR 2017

William Lotter, Gabriel Kreiman, David Cox

**原文**  [arXiv 1605.08104](https://arxiv.org/abs/1605.08104)　·　[PDF](https://arxiv.org/pdf/1605.08104)

**形式**　中英双语精读 2 页，另附英文原文 18 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `C11-lotter-2017-prednet.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `C11-Original.pdf`* — Deep Predictive Coding Networks for Video Prediction and Unsupervised Learning （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 预测下一帧能让姿态变得可读吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

这篇论文问的是，仅靠无标签地预测视频下一帧，学到的表征能否读出隐藏的场景变量。设想一张转动的人脸，要猜出它的下一幅图像，网络似乎得追踪水平转角、转速和身份。作者用渲染人脸和车载摄像视频检验这一点。预测需要隐式物体模型，是他们的动机性论证，实验只能间接检验它。

The paper asks whether learning to predict the next video frame, with no labels, yields representations from which hidden scene variables can be read out. Picture a turning face. To guess its next image, a network plausibly must track pan angle, rotation speed and identity. The authors test this with rendered faces and car-camera video. That prediction demands an implicit object model is their motivating argument, which the experiments probe only indirectly.

**研究方法 · Method**　原文 3 页

每层有四部分（图1，式1–5）。A_l是目标。卷积LSTM状态R_l结合上层R_l+1的自上而下输入，生成预测Â_l。误差E_l拼接ReLU(A_l−Â_l)与ReLU(Â_l−A_l)。A_0就是原始帧x_t，更高层目标由下层误差经卷积和池化得到，所以向上传递的只有失配。训练最小化加权误差活动，层权重λ_l区分L0与Lall。

Each layer has four parts (Figure 1, Equations 1–5). A_l is the target. A convolutional LSTM state R_l, also fed top-down by R_l+1, produces a prediction Â_l. The error E_l stacks ReLU(A_l − Â_l) and ReLU(Â_l − A_l). A_0 is the raw frame x_t. Higher targets are convolved, pooled errors from below, so only mismatch flows upward. Training minimizes weighted error activity, and layer weights λ_l define the L0 and Lall variants.

**关键证据 · Evidence**　原文 9 页

在Comma.ai高速驾驶视频上，PredNet先只做下一帧预测训练，再在其表征上拟合线性全连接读出来估计转向角（图5）。仅用1K个标注样本，L0读出解释了74%的转向角方差，比CNN-LSTM编解码器高35%。用25K个标注时MSE为2.14度²。这说明转向角可被线性解码，但不说明网络内部使用了它。

On Comma.ai highway video, PredNet was first trained only for next-frame prediction, then a linear fully connected readout was fit to steering angle (Figure 5). With 1K labeled examples, the L0 readout explained 74% of steering variance and beat the CNN-LSTM encoder-decoder by 35%. With 25K labels its MSE was 2.14 degrees². This establishes linear decodability from learned features. It does not show the network uses steering internally.

**再看一步 · Second result**　原文 13 页

表3在KITTI训练、CalTech测试的条件下拆解优势来源。向上传递激活A_l的CNN-LSTM编解码器MSE为3.67×10⁻³，PredNet为3.13×10⁻³。把前者滤波器加倍反而恶化到3.82×10⁻³，仅在最底层传误差得到3.41×10⁻³，去掉正负拆分代价很小（3.20×10⁻³）。看来传递误差比参数量更关键，但这只针对像素预测。

Table 3 dissects PredNet's advantage on CalTech after KITTI training. The plain CNN-LSTM encoder-decoder, which forwards activations A_l, reaches MSE 3.67 ×10⁻³ versus 3.13 ×10⁻³ for PredNet. Doubling its filters worsens it to 3.82 ×10⁻³, while forwarding error only at the lowest layer gives 3.41 ×10⁻³. Removing the positive/negative split costs little (3.20 ×10⁻³). Passing errors, more than parameter count, appears to drive the gain, though only for pixel prediction.

**结论边界 · Limits**　原文 6, 9 页

所有读出都是在冻结特征上训练的线性探针，随机权重网络也能高于机遇水平解码。结果还取决于层权重，Lall在人脸身份和PC-1上优于L0（图3），在转向角上却不如L0，并略逊于CNN-LSTM基线。转向读出可能利用道路弯曲等可见相关线索。预测编码只是架构灵感，文中没有检验神经数据。

Every readout here is a linear probe trained on frozen features, and even random-weight networks decode above chance. Results also depend on layer weighting. Lall beats L0 for face identity and PC-1 (Figure 3) yet underperforms L0, and slightly the CNN-LSTM baseline, on steering. A steering readout may exploit visible correlates such as road curvature. The predictive coding link is architectural inspiration, and no neural data are tested.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。PredNet中原始像素帧既是输入也是第0层目标，卷积与循环权重通过学习得到，池化结构由设计给定，λ_l权重则像任务指定的先验，决定误差在哪层计入。论文只测预测误差和线性可解码性，未分析R_l的几何结构，姿态或速度是否构成其中的坐标仍未知。图3与图5的对比提示，这一先验影响哪些潜变量可读。

Our interpretation. PredNet receives raw pixel frames as both input and layer-0 target. Convolution and recurrence use learned weights, pooling follows a fixed design, and the λ_l weights act as a task-specified prior on where error matters. The paper measures prediction error and linear decodability, never the geometry of R_l, so whether pose or speed forms coordinates there stays open. Contrasting Figures 3 and 5 suggests this prior shapes which latents become readable.

</details>

### 一句话结论

PredNet 在逐层传递预测误差的网络中学习下一帧预测。其隐藏状态允许用少量转向标签拟合线性读出。

### 这篇在回答什么问题

这篇论文问的是，仅靠无标签地预测视频下一帧，学到的表征能否读出隐藏的场景变量。设想一张转动的人脸，要猜出它的下一幅图像，网络似乎得追踪水平转角、转速和身份。作者用渲染人脸和车载摄像视频检验这一点。预测需要隐式物体模型，是他们的动机性论证，实验只能间接检验它。

### 核心想法和方法

每层有四部分（图1，式1–5）。A_l是目标。卷积LSTM状态R_l结合上层R_l+1的自上而下输入，生成预测Â_l。误差E_l拼接ReLU(A_l−Â_l)与ReLU(Â_l−A_l)。A_0就是原始帧x_t，更高层目标由下层误差经卷积和池化得到，所以向上传递的只有失配。训练最小化加权误差活动，层权重λ_l区分L0与Lall。

### 关键结果

在Comma.ai高速驾驶视频上，PredNet先只做下一帧预测训练，再在其表征上拟合线性全连接读出来估计转向角（图5）。仅用1K个标注样本，L0读出解释了74%的转向角方差，比CNN-LSTM编解码器高35%。用25K个标注时MSE为2.14度²。这说明转向角可被线性解码，但不说明网络内部使用了它。

表3在KITTI训练、CalTech测试的条件下拆解优势来源。向上传递激活A_l的CNN-LSTM编解码器MSE为3.67×10⁻³，PredNet为3.13×10⁻³。把前者滤波器加倍反而恶化到3.82×10⁻³，仅在最底层传误差得到3.41×10⁻³，去掉正负拆分代价很小（3.20×10⁻³）。看来传递误差比参数量更关键，但这只针对像素预测。

### 假设和局限

所有读出都是在冻结特征上训练的线性探针，随机权重网络也能高于机遇水平解码。结果还取决于层权重，Lall在人脸身份和PC-1上优于L0（图3），在转向角上却不如L0，并略逊于CNN-LSTM基线。转向读出可能利用道路弯曲等可见相关线索。预测编码只是架构灵感，文中没有检验神经数据。

### 和「SMT / 涌现」课题的关系

这是第 10 小节区分三个层次的具体例子。车道弯曲、车体朝向与转向角往往共同变化，探针表现尚不能告诉我们网络在预测时究竟用了哪一项。

### 延伸解读

以下为我们的解读。PredNet中原始像素帧既是输入也是第0层目标，卷积与循环权重通过学习得到，池化结构由设计给定，λ_l权重则像任务指定的先验，决定误差在哪层计入。论文只测预测误差和线性可解码性，未分析R_l的几何结构，姿态或速度是否构成其中的坐标仍未知。图3与图5的对比提示，这一先验影响哪些潜变量可读。

### 阅读指引

按图 1 追踪预测、误差和状态更新。对照图 3、图 5 的读出与表 3 的像素误差，分开看模型优化什么、研究者后来读出了什么。

### 术语表

prediction error　观测与当前预测的差。

ConvLSTM　以卷积实现门控和记忆更新的循环单元。

linear readout　从冻结状态线性估计目标变量。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a98134b008fd7728218401)
