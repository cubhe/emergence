# 讨论 02 · 02｜pixelSplat｜从两张图生成可渲染的三维高斯

> Notion 原页：https://www.notion.so/43951f3253a9813aab4ccaabf06f2a48

**pixelSplat: 3D Gaussian Splats from Image Pairs for Scalable Generalizable 3D Reconstruction**

Charatan et al.　·　CVPR 2024

[论文页面 · Source](https://arxiv.org/abs/2312.12337)　[英文原文 · PDF](https://arxiv.org/pdf/2312.12337)

**阅读提示**　把图像里的对应、深度位置编码和显式高斯这三个环节拆开看。

<details><summary>打开英文原文 · Full paper</summary>

[2312.12337](https://arxiv.org/pdf/2312.12337)

</details>

> 📖 **只看两张图，网络如何学会放置3D高斯？**
> How does a network place 3D Gaussians from just two images?
>

**问题与直觉 · Question**　原文 PDF · p. 1–2

设想你只拿到同一客厅的两张照片，却要立刻得到一个能从新视角实时渲染的三维场景。pixelSplat声称，一次前馈即可从这样的图像对预测出一组三维高斯基元。作者报告，在RealEstate10k与ACID的宽基线新视角合成上，它优于光场Transformer，渲染快约两个半数量级，并给出可编辑的显式三维表示。

Imagine receiving two photos of one living room and needing a 3D scene that you can render from new viewpoints in real time. pixelSplat claims that a single forward pass can predict a set of 3D Gaussian primitives from such a pair. On wide-baseline novel view synthesis in RealEstate10k and ACID, the authors report that it beats light-field transformers, renders about 2.5 orders of magnitude faster, and produces an explicit, editable 3D representation.

**方法 · Method**　原文 PDF · p. 3, 5

核心有两步。第一步，对图I的每个像素，沿其光线在另一图中的投影（极线）采样特征，再拼接由两相机位姿三角化出的深度编码，然后做注意力，使特征带上与任意位姿尺度一致的深度。第二步，网络对Z个深度桶b输出概率ϕ，采样桶z后令μ = o + (b_z + δ_z)d_u，并令不透明度α = ϕ_z，梯度便能流回概率。

First, for each pixel in image I, features are sampled along its epipolar line, the projection of its ray into the other image. They are concatenated with positionally encoded depths triangulated from both camera poses. Attention lets the feature store depth consistent with the poses' arbitrary scale. Second, the network outputs probabilities ϕ over Z depth buckets b, samples bucket z, places μ = o + (b_z + δ_z)d_u, and sets opacity α = ϕ_z so gradients reach ϕ.

**关键证据 · Evidence**　原文 PDF · p. 8

最有力的证据是RealEstate10k上的消融实验（表2）。去掉极线编码器、让两张参考图各自独立编码后，PSNR从26.09 dB降到19.89 dB，SSIM从0.863降到0.639，LPIPS从0.136升到0.295，渲染还出现重影。这表明该模型的合成质量明显受益于跨视图信息，但单凭这一对比，还不能确定网络具体如何利用它。

The strongest evidence is the RealEstate10k ablation in Table 2. When the epipolar encoder is removed and each reference view is encoded independently, PSNR falls from 26.09 dB to 19.89 dB and SSIM from 0.863 to 0.639. LPIPS rises from 0.136 to 0.295, and ghosting appears. This model benefits substantially from cross-view information. This comparison alone does not reveal how the network uses that information.

**再看一步 · A second result**　原文 PDF · p. 8

第二项互补结果区分了“找到对应点”与“利用深度”。只向极线注意力输入图像特征、去掉深度位置编码后，PSNR从26.09 dB降到24.97 dB，约下降1 dB。作者据此认为，编码器会使用三角化得到的尺度深度。图6显示注意力权重集中在正确的对应点上，但这类可视化只是相关证据，并不能单独证明网络在因果上依赖这些权重。

A complementary ablation separates finding correspondences from using depth. Feeding only image features to the epipolar attention, without the depth positional encoding, lowers PSNR from 26.09 dB to 24.97 dB, a drop of about 1 dB. The authors read this as evidence that the encoder uses triangulated, scale-consistent depth. Figure 6 shows attention weights concentrating on correct correspondences. Such visualizations are correlational, however, and do not by themselves prove that the network causally relies on those weights.

**结论边界 · Limits**　原文 PDF · p. 7, 12

该方法依赖SfM给出的相机位姿，并在256×256分辨率下评估。作者报告，反光表面常变得透明，在远离训练分布的视角下高斯呈广告牌状。另一种解释也值得考虑。训练时每条光线放置3个独立采样的高斯，因此“无概率采样”版本的落后，可能部分来自更多的基元与梯度，而不完全来自摆脱局部极小。

The method depends on SfM camera poses and is evaluated at 256×256. The authors report that reflective surfaces often turn transparent and that Gaussians look billboard-like from views far outside the training distribution. An alternative explanation also deserves attention. Training places 3 independently sampled Gaussians per ray. The gap to the No Probabilistic Sampling variant may therefore partly reflect more primitives and gradients, beyond any escape from local minima.

**实验设想 · Proposed test**

保持图像不变，将所有相机平移、近远裁剪距离同步乘以同一正数，先检查预处理是否取消了缩放。比较深度是否同比变化、渲染是否稳定，再只打乱极线特征与深度标签的对应。前一项检验尺度一致性，后一项检验模型是否依赖两者的正确匹配。仅凭尺度一致性还无法认定模型执行了三角测量。

Hold images fixed and rescale camera translations and clipping distances together. Check whether preprocessing cancels the change. Measure whether depth scales proportionally and rendering remains stable. Then scramble only the pairing between epipolar features and depth labels. The first test checks scale consistency, the second checks dependence on the pairing. Scale consistency alone cannot establish triangulation.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

---

返回 [💭 讨论 02｜光场、几何与 3DGS：预测视角时，深度在哪里？](README.md)
