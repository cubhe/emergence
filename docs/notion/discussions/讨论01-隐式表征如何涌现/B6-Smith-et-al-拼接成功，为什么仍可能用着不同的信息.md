# B6｜Smith et al.｜拼接成功，为什么仍可能用着不同的信息？

> Notion 原页：https://www.notion.so/43951f3253a981ccad0aeaad693ee42c

**Functional Alignment Can Mislead: Examining Model Stitching**

Smith et al.　·　ICML 2025

[论文页面 · Source](https://proceedings.mlr.press/v267/smith25a.html)　[英文原文 · PDF](https://raw.githubusercontent.com/mlresearch/v267/main/assets/smith25a/smith25a.pdf)

**阅读提示**　读到分簇噪声时，先确认噪声保留了什么标签结构，再解释高准确率。

<details><summary>打开英文原文 · Full paper</summary>

[smith25a.pdf](https://raw.githubusercontent.com/mlresearch/v267/main/assets/smith25a/smith25a.pdf)

</details>

> 📖 **能拼接的两个网络，看到的是同一信息吗？**
> If two networks stitch together, do they see the same thing?
>

**问题与直觉 · Question**　原文 PDF · p. 1–2

如果两个模型能通过一个小接口接起来，它们对输入做出了同样的区分吗？论文给出反例。一个只看纯色块的网络接上一个从手写数字学来的分类器，仍能在颜色任务上得到高分。另一个输入甚至可以是按类成簇的噪声。关键在于，这些输入依然带有可区分的类别结构。

If a small adapter connects two models, do they make the same distinctions? A network trained on solid colors can feed a classifier trained on handwritten digits and score highly on the color task. In another experiment even noise arranged into class-specific clusters works. These inputs still carry separable class structure.

**方法 · Method**　原文 PDF · p. 2–3

方法是保留发送网络A到第l层、接收网络B第l层之后的部分，中间插入一个拼接层s，即前后带批归一化的1×1卷积，得到 B>l ∘ s ∘ A≤l。两个网络冻结，只训练s。若拼接后的测试准确率达到接收网络自身准确率，就判定二者在该层兼容。作者改造彩色MNIST训练集，让只有数字形状或只有背景颜色能预测标签。

The method keeps sender A up to layer l and receiver B after layer l, then joins them with a stitch s, a 1×1 convolution flanked by batch normalisation, giving B>l ∘ s ∘ A≤l. Only s is trained. The pair counts as compatible if stitched test accuracy reaches the receiver's own accuracy. The authors bias colour MNIST training sets so that only digit shape or only background colour predicts the label.

**关键证据 · Evidence**　原文 PDF · p. 5

这一对照去掉了接收网络可用的线索。作者把只在纯色色块上训练的发送网络（Colour-Only）接入灰度MNIST训练的接收网络，并用不含数字的Colour-Only图像训练和测试拼接层。未拼接的接收网络在MNIST上的测试准确率为99.0 ± 0.1%，而在每个拼接层，拼接模型的测试准确率都达到100%。这说明即使发送网络完全没有数字信息，也能出现兼容。

This control removes any cue the receiver could use. A sender trained only on solid colour patches (Colour-Only) is stitched into receivers trained on greyscale MNIST, and the stitch is trained and tested on Colour-Only images that contain no digit. Unstitched receivers reach 99.0 ± 0.1% test accuracy on MNIST. At every stitching layer the stitched model reaches 100% test accuracy. This shows compatibility can arise when the sender holds no digit information at all.

**再看一步 · A second result**　原文 PDF · p. 8, 23

噪声为何也能拼接？作者推测拼接层主要需要分得开的簇，而不在乎簇来自何处。他们把Clustered-Noise，即十个随机类中心加噪声，接到MNIST和Colour-Only训练的ResNet-18的第3残差块之前。簇半径从0.5增至1.0时，拼接测试准确率在MNIST上从99.7%降到96.0%，在Colour-Only上从99.8%降到96.6%。准确率随簇变松而下降，与聚类解释相符，但不构成证明。

Why would noise stitch at all? The authors suggest the stitch mainly needs well-separated clusters, whatever produced them. They test this with Clustered-Noise, ten random class centres plus noise, stitched before Res Block 3 of a ResNet-18 trained on MNIST and one trained on Colour-Only. Raising the cluster radius from 0.5 to 1.0 lowers stitched test accuracy from 99.7% to 96.0% for MNIST and from 99.8% to 96.6% for Colour-Only. Accuracy falls as clusters spread, which fits their clustering account without proving it.

**结论边界 · Limits**　原文 PDF · p. 6, 19

拼接也会失败，而失败很难解读。把Stylized ImageNet发送网络接入ImageNet训练的ResNet-50，top-1准确率最高为49.17%，低于接收网络基线76.13%。作者指出Stylized模型在自身任务上表现较差，且拼接层只训练20个周期、未调参，延长训练或许能成功。另一种解释是可训练拼接层加冻结接收网络会额外增加能力，因为Digit模型与自身拼接后，Correlated测试准确率从0.978升到0.995。

Stitching can also fail, and failure is hard to read. A Stylized ImageNet sender stitched into an ImageNet ResNet-50 reaches at most 49.17% top-1 accuracy, below the 76.13% receiver baseline. The authors note the Stylized model performs poorly on its own task, and stitches got 20 epochs with no tuning, so longer training might succeed. A competing reading is that the trainable stitch plus frozen receiver adds capacity, since self-stitching Digit raised Correlated test accuracy from 0.978 to 0.995.

**实验设想 · Proposed test**

在Correlated数据上把Colour发送网络接入Digit接收网络，再用数字与背景颜色指向不同类别的冲突图像测试。公平对照是Digit模型用相同1×1拼接层和训练预算自我拼接。指标是预测符合颜色标签的比例。比例高提示拼接层传递了接收网络从未学过的颜色变量，功能对齐掩盖了信息差异。若预测多随数字，则说明形状信息经发送网络泄漏并被利用。

Stitch the Colour sender into the Digit receiver on Correlated data, then test on cue-conflict images where digit and background colour point to different classes. The fair control is the Digit model self-stitched with the same 1×1 stitch and training budget. The metric is the share of predictions matching the colour label. A high share suggests the stitch relays a colour variable the receiver never learned, so alignment masks different information. A mostly digit-following pattern means shape information leaked through the sender and was reused.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

---

返回 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](README.md)　·　视觉实验 [💭 讨论 02｜光场、几何与 3DGS：预测视角时，深度在哪里？](../讨论02-光场几何与3DGS/README.md)
