# 从光场与 3DGS 到稀疏编码和 LLM 涌现｜完整对话

> Notion 原页：https://www.notion.so/43851f3253a981a5b725cee28d9724b1

> 💬 **研究对话原文**　12 条提问 · 11 篇答复 · 37 条进度消息
> 从光场与 3D Gaussian 如何描述同一个场景，谈到没有三维先验时几何能否涌现，再到 Barlow、稀疏编码与 LLM。每轮保留原始提问，展开可读答复和工作进度。第 07、08 轮是同一个问题的前后两段。
>

提问时间为美国太平洋时间。以下保留当时的观点及后续修正。原对话中的本机文件和交互演示以路径标注。

> 📎 *file: `SMT-dialogue-2026-12-12-to-16.md`* （Notion 附件，未随仓库导出）

### 01　3DGS 与 Light Field 的相关文献

> **用户**　2026-12-12 23:56
> 你帮我找找有没有3dgs和light field的文章
>

<details><summary>工作进度 · 3 条</summary>

我会按 3D Gaussian Splatting（3DGS）和光场的交叉方向查论文，优先找直接结合两者的工作，再按研究问题整理链接和阅读建议。

已经找到几篇直接用光场数据做 3DGS 重建的论文，也有一篇专门做傅里叶光场显微。我会把它们和光场显示、用二维高斯做超分辨率的工作分开，顺便核对哪些有代码和数据。

我核对了单次曝光那篇的实验。作者用 Lytro 一次曝光里的 81 张子孔径图做静态重建，动态实验用的是手机和双目设备。这个区别会影响复现选型，我也会把文献整理成可导入 Zotero 的 BibTeX。

</details>

<details><summary>**Codex · 完整答复**</summary>

有！我查了一下，**3D Gaussian Splatting（3DGS）和 Light Field（光场）已经有一些直接结合的工作**，主要集中在 2025–2026 年。其中有一篇直接用在光场显微镜上，我觉得尤其值得看。

**一、3DGS + Light Field Imaging**

**1. ⭐ 3D Gaussian Adaptive Reconstruction for Fourier Light-Field Microscopy**

**Advanced Imaging 2025 | 南京大学**

[论文 PDF](https://arxiv.org/pdf/2505.12875) · [GitHub](https://github.com/Chaos1025/3DGAT) · [中文介绍](https://emg-nju.github.io/Homepage/GroupPageColumn/progress/19.%2020251126-progress.html)

提出了 **3DGAT（3D Gaussian Adaptive Tomography）**。

- 用 3D Gaussian 表示三维荧光强度分布。
- 将 Fourier Light Field Microscopy 的物理成像模型引入优化过程。
- 采用 Wiener filtering 初始化，结合空间域和频域损失进行自监督重建。
- 相比传统 Richardson–Lucy 反卷积，改善了轴向分辨率和重建质量。
**如果你关注的是 computational microscopy，这篇建议最先读。**

**2. ⭐ LF-GS: 3D Gaussian Splatting for View Synthesis of Multi-View Light Field Images**

**IEEE Signal Processing Letters 2025**

[论文](https://doi.org/10.1109/LSP.2025.3606836) · [摘要](https://imec-publications.be/entities/publication/43d395bb-8d8d-418b-9df7-82be511091d3)

- 从光场的 sub-aperture images 提取 depth 和 normal priors。
- 利用光场提供的几何信息优化 3DGS。
- 对 Gaussian 的 opacity 和 scale 进行自适应正则化。
这篇是直接研究如何利用光场图像改善 3DGS 重建的。

**3. ⭐ Sparse Light Field Sampling Improves Casual 3D and 4D Reconstruction**

**ECCV 2026 Workshops | Cornell、UC Berkeley 等**

[论文](https://arxiv.org/abs/2608.20602) · [项目主页及数据集](https://shamus.li/lightfield-gaussian-splatting/) · [GitHub](https://github.com/shamus-li/lightfield-gaussian-splatting)

这篇很有意思，研究的是**在传感器像素总数固定的情况下，牺牲空间分辨率换取角度分辨率，能否改善 3DGS 重建？**

- 使用 Lytro Illum，一次曝光提取 9×9 个子视图。
- 研究 single-shot 3D reconstruction。
- 设计了 multiplexed light field camera。
- 同时研究了 4DGS 动态重建，动态实验采用手机和双目设备。
**4. Single-Shot View Synthesis using a Multiplexed Light Field Camera**

**UC Berkeley 2024 | 硕士论文，Shamus Li**

[论文及 PDF](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/EECS-2024-192.html)

这是上面第三篇的前期工作。通过修改 Gaussian Splatting 的 forward model，从相互重叠的光场测量中直接进行重建。对于光学系统设计和计算成像很有参考价值。

**二、其他相关方向**

| 论文 | 发表 | 主要内容 |
|---|---|---|
| [Light Field Relighting: A Diffusion-Guided 3D Gaussian Splatting Approach](https://pubmed.ncbi.nlm.nih.gov/43002547/) | IEEE TVCG 2026 | 3DGS + Diffusion，光场逆渲染和重新照明 |
| [CoherentRaster](https://sgj0402.github.io/coherent-raster-project-page/) | SIGGRAPH 2026 | 3DGS 光场显示实时渲染，[代码](https://github.com/sgj0402/coherent-raster) |
| [Real-time 3D Visualization of Radiance Fields on Light Field Displays](https://research.nvidia.com/labs/amri/projects/g2lf/) | ACM 2026 | NVIDIA 的光场显示加速方法，[代码](https://github.com/NVlabs/g2lf) |
| [LFGaussian](https://pubmed.ncbi.nlm.nih.gov/42013258/) | IEEE TIP 2026 | 2D Gaussian 与像素表示结合，光场视角重建 |
| [面向低空场景的光场高斯泼溅表示及空间-角度同时超分辨率方法](https://bhxb.buaa.edu.cn/bhzk/cn/article/doi/10.13700/j.bh.1001-5965.2025.0797) | 北航学报 2026 | 4D 光场表示、EPI 和空间角度联合超分辨率 |
| [Dense Scene Reconstruction from Light-Field Images Affected by Rolling Shutter](https://openaccess.thecvf.com/content/WACV2025/papers/McGriff_Dense_Scene_Reconstruction_from_Light-Field_Images_Affected_by_Rolling_Shutter_WACV_2025_paper.pdf) | WACV 2025 | 2D Gaussian 光场深度估计与运动校正 |

后三篇主要采用二维高斯或其扩展表示，与标准 3DGS 有所区别。

**三、从科研选题的角度看**

如果你想做的是 **3DGS + Light Field Microscopy**，我觉得以下几个方向值得进一步调研：

- **4DGS + Light Field Microscopy**，利用时间连续性进行动态三维重建。
- **Physics-informed 3DGS**，将衍射、像差和空间变化的 PSF 纳入成像模型。
- **Conventional LFM + 3DGS**，探索传统光场显微镜下的重建，现有 3DGAT 主要针对 Fourier LFM。
- **Feed-forward Gaussian Reconstruction**，减少逐帧迭代优化的计算开销。
目前我检索到的直接针对光场显微三维重建的工作主要是 3DGAT，其他几个方向还需要进一步查新才能判断创新性。

我也把上面 **10 篇文献整理成了 BibTeX**，可以直接导入 Zotero。

下载 3DGS + Light Field 文献库 (.bib) · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/3DGS-Light-Field.bib`

</details>

### 02　自然场景的光场是否还重要？

> **用户**　2026-12-13 15:13
> 自然场景的光场是否还重要?
>

<details><summary>工作进度 · 1 条</summary>

我会重点看真实自然场景的实验，区分光场作为采集方式和场景表示的价值，再结合 3DGS 判断哪些问题还值得做。

</details>

<details><summary>**Codex · 完整答复**</summary>

我认为**自然场景的 Light Field 依然重要，但它的科研价值正在发生变化。** 尤其是 NeRF、3DGS 和 3D Foundation Model 出现之后，需要重新思考光场解决了什么独特的问题。

**1. 哪些方向的重要性在下降？**

传统光场研究主要围绕以下几个任务展开。

| 研究方向 | 我的判断 | 原因 |
|---|---|---|
| Light field spatial super-resolution | ↓ | 单图超分和生成模型发展迅速 |
| Angular super-resolution | ↓ | NeRF、3DGS 已能进行连续视角合成 |
| Post-capture refocusing | ↓ | 单目深度估计和计算摄影可以模拟部分效果 |
| Light field depth estimation | → | 仍有真实几何测量的优势 |
| Single-shot 3D reconstruction | ↑ | 一次曝光获得多个角度的真实观测 |
| Dynamic scene reconstruction | ↑ | 同步角度采样对运动场景尤其有价值 |
| Light field display | ↑ | 裸眼 3D 和空间显示需要高效的多视角渲染 |

这里的趋势是我对科研机会的判断，并非论文发表量统计。

现在 Apple 的 [SHARP](https://machinelearning.apple.com/research/sharp-monocular-view) 已经可以从单张照片出发，在一秒以内预测 3D Gaussian 表示并合成附近视角。这对传统光场视角插值提出了很大的挑战。

**2. 但是，3DGS 能取代 Light Field 吗？**

我认为两者具有很强的互补性。

- **Light Field** 决定你实际测量到了多少光线信息。
- **3DGS** 决定你如何表示、优化和渲染这些信息。
- **Foundation Model** 提供从大量数据中学习到的场景先验。
例如，拍摄一棵树，树叶后面还有其他物体。

单张 RGB 图像生成的 3DGS 可以根据先验推测被遮挡的结构。光场相机则有机会从其他子孔径直接观测到部分结构。

这种区别对于需要真实几何的计算成像任务非常重要。

**3. 有一篇最新的文章很能说明这个问题**

[Sparse Light Field Sampling Improves Casual 3D and 4D Reconstruction — ECCV 2026 Workshops](https://arxiv.org/abs/2608.20602)

作者在真实静态场景中，固定输入总像素数量，比较了 Lytro 中心视图和多角度光场输入。

| 输入方式 | mPSNR ↑ | mSSIM ↑ |
|---|---|---|
| Monocular + 3DGS | 26.24 | 0.656 |
| Light Field + 3DGS | **30.50** | **0.818** |

提升了 **4.26 dB**。

这说明在单次曝光、像素预算有限的条件下，角度信息可能比额外的空间分辨率更有价值。

当然，这项实验只有 8 个真实静态场景，对比的是同一台 Lytro 的不同采样方式。随着可用拍摄视角增加，光场的优势也会缩小。

**4. 自然场景光场最大的局限**

我觉得主要是 **baseline 太小**。

根据简单的双目几何关系，

$$
d=\frac{fB}{Z}
$$

其中 $B$ 是基线，$Z$ 是物体距离，$d$ 是视差。

对于传统微透镜光场相机，反映深度变化的视差会随着物距增加而迅速减小。

因此，如果是以下场景，我对光场的评价会很不一样。

| 场景 | 光场的潜在价值 |
|---|---|
| 远处的山、建筑、街景 | 较低，除非扩大基线 |
| 普通静态室内场景 | 中等 |
| 近距离植物、花朵、复杂遮挡 | 高 |
| 快速运动的物体 | 高 |
| 透明、反射、折射物体 | 高，但重建难度大 |
| 显微成像 | 很高 |

**5. 如果从 PhD 选题的角度考虑**

我个人比较看好下面三个方向。

**⭐ Single-shot 3DGS from Light Field**

从一次光场曝光直接得到具有真实几何约束的 3DGS。

**⭐ Computational Camera Co-design with 3DGS**

联合优化光学系统和 Gaussian reconstruction，研究有限的 sensor pixels 应该如何分配给空间和角度采样。

甚至可以考虑 coded aperture、multiplexed light field 等设计。

**⭐ Dynamic Light Field + 4DGS**

利用同步采集的角度信息解决动态场景中的运动与几何歧义。

---

**我最感兴趣的其实是一个更基础的问题：**

> 在传感器像素数量、光子预算和曝光时间相同的情况下，为了获得最好的三维重建结果，我们究竟应该采集多少空间信息、角度信息和时间信息？

这个问题在 3DGS 和生成式模型越来越强的今天，依然很值得研究。

如果你是想在 **自然场景 Light Field 和 Light Field Microscopy 之间选择研究方向**，从计算成像的角度，我个人会更看好后者。但如果结合新型光学设计和单次曝光三维重建，自然场景也有很好的研究空间。

</details>

### 03　光、物体与观察者，光场和 3DGS 在哪里互补？

> **用户**　2026-12-13 15:17
> 我个人认为3Dgaussian代表着一种表达场景的方式。I feel 它记录的是场景如何光交互。在这种情况下，尽管有些relight一些方式，但是它并没有记录原始的场景。就是原始的场景应该不只是3D Gaussian，而是有光线和物体组成的。不过好像3D Gaussian也有表达光线的形式。所以那 Lightfield和 3D Gaussian它们到底互补在哪里呢？
>

<details><summary>工作进度 · 2 条</summary>

我会沿着你说的“原始场景”来拆解，先区分相机测到的光、3DGS 存下的量，以及换一盏灯后真正需要知道的东西。再用一个具体例子说明两者在哪些地方互补，哪些地方其实重叠。

这里最容易混淆的是两个方向，光从哪里照来，以及相机从哪里看。我会用 Visualize 做一个能分别移动相机和光源的小实验，让你看到固定光照下学到的方向信息能预测什么。

</details>

<details><summary>**Codex · 完整答复**</summary>

我觉得你这个问题已经触及了 **Scene Representation 和 Light Transport（光传输）之间的本质区别**。

你说 3D Gaussian 记录了场景如何与光交互，这个理解很接近了。但我会再精确一点：

**标准 3DGS 记录的是场景与光交互之后的结果。至于场景如何与任意入射光交互，它只记录了其中很有限的信息。**

而有意思的是，传统 Light Field 也存在同样的局限。

**1. 真实的物理场景到底包含什么？**

从 Rendering Equation 出发：

$$
L_o(\mathbf{x},\omega_o)=L_e(\mathbf{x},\omega_o)+
\int_{\Omega}
f_r(\mathbf{x},\omega_i,\omega_o)
L_i(\mathbf{x},\omega_i)
(\mathbf n\cdot\omega_i)^+d\omega_i
$$

这里包含几个不同层次的信息：

- $\mathbf{x},\mathbf n$ —— 物体的几何结构
- $f_r$ —— 材质如何响应不同方向的光，即 BRDF
- $L_i$ —— 入射光场
- $L_e$ —— 自发光
- $L_o$ —— 最终向外传播的光
我们相机能够直接观测到的，主要是最后一项 $L_o$。

而一个完整的物理场景模型，需要能够解释前面这些因素如何共同产生 $L_o$。这是 [Light Transport Equation](https://www.pbr-book.org/4ed/Light_Transport_I_Surface_Reflection/The_Light_Transport_Equation) 描述的关系。

**2. 3DGS 和 Light Field 分别记录了什么？**

**Light Field**

传统的四维光场可以写成：

$$
L(u,v,s,t)
$$

通过两个平面参数化空间中的光线，记录每条光线携带的辐射亮度。

它可以完全不知道物体在哪里、表面法线是什么、材质是什么，却依然能够合成新的视角。

**3D Gaussian Splatting**

每个 Gaussian 包含：

$$
G_i=\{\mu_i,\Sigma_i,\alpha_i,\mathbf c_i\}
$$

其中你提到的表达光线的部分，正是 **Spherical Harmonics（球谐函数，SH）**。

$$
c_i(\mathbf d)=
\sum_{l=0}^{L}\sum_{m=-l}^{l}
a_{lm}^{(i)}Y_l^m(\mathbf d)
$$

它允许同一个 Gaussian 从不同方向观察时，呈现不同的颜色。

所以 3DGS 确实包含了方向相关的光学信息。

但请注意这里的自变量：

$$
\underbrace{c_i(\omega_o)}_{\text{Standard 3DGS}}
\qquad
\underbrace{f_r(\omega_i,\omega_o)}_{\text{BRDF}}
$$

**3DGS 学习了观察方向的变化，而 BRDF 同时描述入射方向与出射方向的关系。**

这是非常关键的区别。[3DGS 原论文](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/3d_gaussian_splatting_low.pdf)

**3. 一个直观的小实验**

假设我们在固定光源下，从九个方向拍摄一颗带有高光的球，然后利用这些观测拟合球谐函数。

你可以先移动相机，再保持相机不动、移动光源。

本机交互演示 · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/light-field-and-lighting.html`

这里使用已知球面几何和三阶球谐拟合来模拟 3DGS 的方向颜色表达，省略了完整的 Gaussian 优化过程。你会发现，改变观察角度时，两者可以很接近，而改变光源时，原来的球谐系数已经无法解释新的外观。

**4. 那么 Light Field 和 3DGS 到底互补在哪里？**

我认为它们的关系比单纯的互补更有意思，**两者在表达能力上其实存在很大的重叠。**

| 信息 | 传统 Light Field | 标准 3DGS |
|---|---|---|
| 空间中的光线辐射亮度 | 直接采样 | 通过渲染得到 |
| Angular information | 显式采样 | SH 参数化 |
| Geometry | 隐含在视差中 | 显式三维空间结构 |
| Occlusion | 隐含在不同视角中 | 通过深度排序和透明度合成 |
| Material / BRDF | 未分离 | 未分离 |
| Incident illumination | 未独立分离 | 未独立分离 |
| 任意光照下的响应 | 不完整 | 不完整 |

如果一个 3DGS 足够准确，那么对它进行不同位置、不同角度的渲染，就可以得到一个 Light Field。

反过来，如果我们拥有足够密集、准确的 Light Field，也可以尝试重建一个 3DGS。

因此，我认为它们主要在三个方面互补。

**① Light Field 提供几何约束**

光场中的 EPI（Epipolar Plane Image）具有明确的几何结构。在理想条件下，同一个空间点会在 EPI 上形成一条具有特定斜率的直线。

这些信息可以约束 Gaussian 的位置、尺度和遮挡关系，降低几何重建的歧义。[LF-GS](https://doi.org/10.1109/LSP.2025.3606836) 已经在利用其中一部分信息。

**② 3DGS 提供结构化的光场表达**

传统 Light Field 需要存储大量具有冗余信息的光线采样。3DGS 可以将这些观测组织成共享的三维空间结构，并通过方向相关的颜色来表达外观，实现压缩和连续视角渲染。

从这个角度看，我甚至愿意把 3DGS 理解为一种 **geometry-aware light field representation**。

**③ Light Field 可以帮助区分几何变化和外观变化**

例如金属反光、玻璃折射、树叶遮挡。密集的角度观测能够提供额外约束，帮助判断某个亮点究竟属于物体本身，还是随观察方向移动的高光。当然，这仍然不能保证唯一恢复真实材质。

---

**5. 我觉得你真正想表达的东西，可能叫 Reflectance Field**

这个概念非常值得你了解。

早在 SIGGRAPH 2000，Paul Debevec 就发表了：

[**Acquiring the Reflectance Field of a Human Face**](https://www.pauldebevec.com/Research/LS/debevec-siggraph2000-high.pdf)

传统 Light Field 描述的是某种光照条件下向外传播的光。

而 Reflectance Field 描述的是：

$$
\boxed{
L_{\mathrm{out}}=\mathcal T[L_{\mathrm{in}}]
}
$$

这里的 $\mathcal T$ 就是 **Light Transport Operator**。

在固定几何、材质和线性光传输的假设下，忽略自发光，可以进一步写成：

$$
L_{\mathrm{out}}(r_o)
=
\int T(r_o,r_i)L_{\mathrm{in}}(r_i)\,dr_i
$$

其中入射光线和出射光线分别有四个自由度，完整的传输函数可以是八维的。

这就非常接近你说的「原始场景应该由光线和物体组成」的想法。

| 表达形式 | 它回答的问题 |
|---|---|
| Light Field | 这条光线上有什么光？ |
| 3DGS | 从这个位置看过去，场景是什么样子？ |
| Reflectance Field | 如果这些光照进来，会有哪些光出去？ |
| Physically-based Scene | 什么几何、材质和光源产生了这些光？ |

即使完整获得 Reflectance Field，也不一定能唯一反推出内部的物理结构，但它已经能够描述更完整的外部光学响应。

**6. 如果是我做这个研究方向**

我会考虑将 Gaussian 从一个描述局部外观的 primitive，拓展成一个描述局部光传输的 primitive。

现在的 3DGS 是：

$$
G_i(\mathbf{x},\omega_o)
$$

进一步可以考虑：

$$
G_i(\mathbf{x},\omega_i,\omega_o)
$$

甚至直接用双球谐基表示局部方向传输：

$$
T_i(\omega_i,\omega_o)
=
\sum_{p,q} A_{pq}^{(i)}
Y_p(\omega_i)Y_q(\omega_o)
$$

这样每个 Gaussian 都携带一个描述入射方向和出射方向之间关系的传输矩阵，再进一步考虑 Gaussian 之间的遮挡和间接光照。

这个思路已经有相邻工作，例如 CVPR 2025 的 [RNG: Relightable Neural Gaussians](https://openaccess.thecvf.com/content/CVPR2025/papers/Fan_RNG_Relightable_Neural_Gaussians_CVPR_2025_paper.pdf)，它同时以观察方向和光源方向作为条件。具体创新性还需要进一步查新。

但这里真正困难、也可能最有科研价值的问题是：

**能否利用有限的光场观测，恢复场景的 Light Transport Operator？**

普通光场相机增加的是出射光的角度采样。如果进一步结合主动照明、编码照明或者变化的自然光，就有机会同时获取入射和出射维度的信息。

我觉得这才是 Light Field、3DGS 和 Computational Imaging 之间一个非常有潜力的交叉点。

</details>

### 04　单张照片、光场相机与高斯表示

> **用户**　2026-12-13 15:24
> 我觉得说有道理，进入深入调研一下有没有相关的工作，以及如果单张照片或者说若干张照片就能形成一个 3D Gaussian的场景表达，那么光场相机在某种形式上是不是也是可以写成类似的形式呢？
>

<details><summary>工作进度 · 5 条</summary>

我会把这个问题拆成两条线查。一条是从单张或少量光场照片重建 3DGS，另一条是直接用高斯表示光线或光传输。我也会写出光场相机的成像方程，看看哪些量能从一次曝光里估出来。

找到了一篇很贴近你设想的预印本 *Light Field Primitive for Novel View Synthesis*。它直接在四维光线空间里定义可优化的基元。关键区别是，作者用多张已知位姿的照片训练，所以我会单独核对哪些工作真的只用了一次光场曝光。

另一条线也有直接先例。PRTGS 已经给高斯基元加入了光传输矩阵，单张光场估计材质的论文也明确用了已知光源或材质假设。我会做一个小型数值检验，看看增加子视角和改变照明各自能约束多少未知量。

数值检验里，81 个视角可以在同一灯光下得到完全相同的观测，换一盏灯后，两套模型的预测却不同。这个例子能直观说明为什么单张光场有助于重建，但不能单独确定任意换光的结果。我会把推导和可复跑的脚本一起留下。

推导里有个有用的联系。一个三维点在不同子视图里会移位，这条轨迹的斜率可以写进高斯的协方差。笔记里我也标出了这个近似在遮挡处为什么会失效，并列了可以分别验证原始传感器数据、跨机位视图和材质分解的数据集。

</details>

<details><summary>**Codex · 完整答复**</summary>

我深入查了一轮，这次找到了几篇和你的想法**非常接近的文章**，包括一篇 2026 年 9 月刚发布的工作，已经在尝试把 Gaussian Splatting 的思想从三维物体空间搬到四维光线空间。

而且，我觉得你的问题可以进一步发展成一个比较完整的 computational imaging 研究方向。

我整理了 27 篇相关文献、数学推导和几个数值实验：

- 完整调研笔记（中文） · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/light-field-research/research-note.md`
- 27 篇文献 BibTeX · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/light-field-research/light-field-gaussians.bib`
- 全部文件及数值实验代码 ZIP · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/light-field-research/light-field-research.zip`
---

**一、你的想法实际上可以分成三个层次**

| 研究问题 | 目前研究情况 |
|---|---|
| 一张 Light Field 照片能否重建 3D Gaussian？ | 已有直接工作 |
| Light Field 本身能否表示成 Gaussian primitives？ | 已有工作，最近出现了很相关的新方法 |
| 能否用 Gaussian 表达光线与物体之间的交互，并从少量光场照片中恢复？ | 已有部分工作，仍有值得研究的问题 |

我觉得第三个问题最接近你上一条消息中关于物理场景的思考。

**二、最值得阅读的相关工作**

**1. ⭐⭐⭐ Light Field Primitive for Novel View Synthesis**

**Chen et al., arXiv，2026 年 9 月**

[论文](https://arxiv.org/abs/2609.31198)

这是我这次找到的与你的想法最接近的一篇。

传统 3DGS 在三维空间中定义 Gaussian：

$$
G_i(\mathbf x),\qquad \mathbf x\in\mathbb R^3
$$

而这篇文章直接在四维光线空间中定义可优化的 primitive：

$$
P_i(u,v,s,t)
$$

每个 primitive 包含：

- Anchor ray
- Disparity
- 二维协方差矩阵
- Opacity
- Base radiance
- Direction-dependent appearance
它将观察到同一个局部内容的一组光线关联起来，通过高斯函数描述查询光线与该光线组之间的偏差。

这个表达支持：

- Novel view synthesis
- Digital refocusing
- Defocus deblurring
- Anti-aliasing
- Fisheye rendering
- Transparent object reconstruction
**尤其值得注意的是，它的场景表示直接存在于 ray space 中。**

不过它使用多张有相机位姿的图像和 SfM 初始化进行训练，尚未通过这篇工作证明可以从单张光场相机 RAW 完成同样的重建。目前我查到的是预印本版本。

**2. ⭐⭐⭐ 3D-Gaussian Splatting Representation of Rendered Views from Plenoptic 2.0 Lenslet Images**

**Yim et al., IEEE VCIP 2025**

[论文](https://doi.org/10.1109/VCIP67698.2025.11396898) · [作者机构摘要](https://pure.skku.edu/en/publications/3d-gaussian-splatting-representation-of-rendered-views-from-pleno/)

这篇直接回答了你提出的单张光场照片能否产生 3DGS 的问题。

它的流程是：

$$
\text{Lenslet Image}
\longrightarrow
\text{Disparity Estimation}
\longrightarrow
\text{Sub-aperture Views}
\longrightarrow
\text{3DGS}
$$

利用 Plenoptic 2.0 相机采集的微透镜图像，生成初始视角，再训练 3D Gaussian。

这里也留下了一个值得探索的问题。

**能否跳过中间的子视图重建，直接从原始传感器测量优化 Gaussian？**

下面这篇已经向这个方向迈了一步。

**3. ⭐⭐⭐ Sparse Light Field Sampling Improves Casual 3D and 4D Reconstruction**

**Li et al., ECCV 2026 Workshops**

[论文](https://arxiv.org/abs/2608.20602) · [项目](https://shamus.li/lightfield-gaussian-splatting/) · [代码](https://github.com/shamus-li/lightfield-gaussian-splatting)

这次我进一步看了它的实验设计。

作者在真实场景中使用 Lytro Illum 单次曝光产生的 81 个子视角，并匹配输入总像素数。

| 输入 | mPSNR ↑ | mSSIM ↑ |
|---|---|---|
| Monocular + 3DGS | 26.24 | 0.656 |
| Light Field + 3DGS | **30.50** | **0.818** |

他们还设计了 Multiplexed Light Field Camera，将多个子图像重叠到传感器上，再通过修改 Gaussian 的 forward model 进行重建。

相关的早期工作来自 Berkeley：

[Single-Shot View Synthesis using a Multiplexed Light Field Camera — 2024](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/EECS-2024-192.html)

这两篇有技术延续关系。上述定量结果来自 8 个静态场景的共同可见区域，并且部分方法的感知质量指标没有改善，需要注意实验适用范围。

**4. ⭐⭐⭐ PRTGS: Precomputed Radiance Transfer of Gaussian Splats**

**Guo et al., ACM Multimedia 2024**

[论文](https://arxiv.org/abs/2408.03538)

上一次我们讨论过，能否让每个 Gaussian 携带一个 Light Transport Matrix。

这篇文章已经明确做了类似的事情。

对于漫反射表面，使用传输向量：

$$
L_o=\mathbf T^\top\mathbf L
$$

对于具有方向性反射的表面，进一步使用传输矩阵：

$$
\mathbf L_o=\mathbf T\mathbf L_i
$$

它通过预计算处理阴影和间接光照，支持低频环境光下的实时重光照。

所以，**给 Gaussian 增加光传输属性本身已经有了明确的 prior work。**

真正困难的是如何从有限的真实测量中估计这些属性。

**5. 其他高度相关的工作**

| 论文 | 年份 | 核心贡献 |
|---|---|---|
| [Steered Mixture-of-Experts for Light Field Images and Video](https://biblio.ugent.be/publication/8655963) | 2020 | 用 Gaussian mixture 连续表达四维光场 |
| [Dimensionality Reduction for Real-Time Light-Field View Synthesis](https://www.mdpi.com/2079-9292/13/20/4062) | 2024 | 将四维 Gaussian 光场降维为二维椭圆进行实时渲染 |
| [OLAT Gaussians](https://hongbofu.people.ust.hk/doc/OLAT_Gaussians_SA24.pdf) | 2024 | 从多视角逐灯照明图像恢复可重光照的 Gaussian |
| [PRTGaussian](https://arxiv.org/abs/2408.05631) | 2024 | 学习每个 Gaussian 的球谐光传输系数 |
| [RNG: Relightable Neural Gaussians](https://openaccess.thecvf.com/content/CVPR2025/papers/Fan_RNG_Relightable_Neural_Gaussians_CVPR_2025_paper.pdf) | CVPR 2025 | 联合建模观察方向和照明方向 |
| [SU-RGS](https://openaccess.thecvf.com/content/ICCV2025/papers/Zhang_SU-RGS_Relightable_3D_Gaussian_Splatting_from_Sparse_Views_under_Unconstrained_ICCV_2025_paper.pdf) | ICCV 2025 | 从稀疏视角及变化的未知照明中恢复材质 |
| [F-RNG](https://arxiv.org/abs/2605.25975) | 2026 | Feed-forward 可重光照 Gaussian 重建 |
| [Light Field Relighting](https://pubmed.ncbi.nlm.nih.gov/43002547/) | IEEE TVCG 2026 | 直接结合光场、3DGS 和 Diffusion 进行逆渲染 |

---

**三、我觉得最有意思的数学联系**

**3D Gaussian 和 Light Field Gaussian 之间可以建立直接关系**

我们先考虑一个简化的二维世界。

假设空间中存在一个点：

$$
P=(X,Z)
$$

相机沿水平方向移动，位置为 $u$，那么这个点在图像中的坐标为：

$$
x(u)=\frac{f(X-u)}{Z}
$$

整理得到：

$$
x=x_0-du,\qquad d=\frac fZ
$$

这就是 Light Field 中非常经典的 EPI 结构。

一个三维点对应光场空间中的一条直线。

现在把这个点扩展成一个具有一定空间宽度的 Gaussian，局部近似下可以写成：

$$
G(x,u)=
\exp\left[
-\frac{(x-x_0+du)^2}{2\sigma_x^2}
\right]
$$

再加上一个有限的高斯孔径包络：

$$
G(x,u)=
\exp\left[
-\frac{(x-x_0+du)^2}{2\sigma_x^2}
-\frac{u^2}{2\sigma_u^2}
\right]
$$

这时候它就是一个二维 Gaussian，其协方差矩阵为：

$$
\boxed{
\Sigma=
\begin{bmatrix}
\sigma_x^2+d^2\sigma_u^2 & -d\sigma_u^2\\
-d\sigma_u^2 & \sigma_u^2
\end{bmatrix}
}
$$

注意这个结果。

**深度信息被编码进了 Gaussian 的协方差矩阵。**

甚至可以反推：

$$
d=-\frac{\Sigma_{xu}}{\Sigma_{uu}}
$$

$$
Z=-f\frac{\Sigma_{uu}}{\Sigma_{xu}}
$$

这里采用了校正后的平行针孔相机坐标，实际光场相机需要考虑焦平面、微透镜间距及标定关系。

这意味着我们可以定义一个四维的 Light Field Gaussian：

$$
\mathcal G_i=
\{\mu_i^{4D},\Sigma_i^{4D},\alpha_i,c_i\}
$$

其中

$$
\mu_i^{4D}=(x,y,u,v)
$$

$$
\Sigma_i^{4D}=
\begin{bmatrix}
\Sigma_{\mathrm{spatial}}&
\Sigma_{\mathrm{cross}}\\
\Sigma_{\mathrm{cross}}^\top&
\Sigma_{\mathrm{angular}}
\end{bmatrix}
$$

| 参数 | 潜在物理含义 |
|---|---|
| Spatial covariance | 空间结构及局部尺寸 |
| Angular covariance | 角度覆盖与方向变化 |
| Cross covariance | 视差与深度相关信息 |
| Color | 辐射亮度 |
| Opacity | 合成时的遮挡贡献 |

上述关系是理想化局部模型。复杂遮挡、高光、折射和透视变化会破坏简单的高斯对应关系。

这也解释了为什么前面提到的 SMoE 和 LFP 工作能够成立。

---

**四、再进一步，光场相机本身能不能 Gaussian 化？**

**我觉得这可能是更值得你关注的方向。**

我们通常把相机想象成一个收集 ray 的设备，但真实的物理像素具有有限面积，镜头也具有有限孔径。

因此，每个 pixel 实际上接收的是一束光线。

可以将相机的成像过程写成：

$$
I_p=\int_{\mathbb R^4}
L(\mathbf r)H_p(\mathbf r)d\mathbf r
$$

其中：

- $\mathbf r=(x,y,u,v)$
- $L(\mathbf r)$ 是场景产生的光场
- $H_p(\mathbf r)$ 是第 $p$ 个传感器像素对光线的响应函数
这个思想在经典光场成像理论中已有基础：

[A Light Transport Framework for Lenslet Light Field Cameras — ACM TOG 2015](https://cseweb.ucsd.edu/~ravir/lfres.pdf)

现在考虑同时将场景和相机进行 Gaussian 参数化。

**场景**

$$
L(\mathbf r)=
\sum_i c_i
\mathcal N(\mathbf r;\mu_i,\Sigma_i)
$$

**相机**

$$
H_p(\mathbf r)=
g_p\mathcal N(\mathbf r;m_p,C_p)
$$

**成像**

利用两个 Gaussian 乘积积分的性质，可以直接得到：

$$
\boxed{
I_p=
g_p\sum_i c_i
\mathcal N(m_p;\mu_i,\Sigma_i+C_p)
}
$$

这个公式非常漂亮。

它意味着在这个简化的线性光场模型下，**成像过程可以写成场景 Gaussian 与相机 Gaussian 之间的解析积分。**

| 场景 Gaussian | 相机 Gaussian |
|---|---|
| 哪些光线携带哪些颜色 | 哪些光线可以被接收 |
| 场景空间结构 | 传感器像素位置 |
| 方向相关外观 | Aperture |
| 局部辐射分布 | Optical response |

两边都可以微分，可以进一步考虑联合优化。

我实际用 Python 做了一个高斯积分数值检验。

| 方法 | 计算结果 |
|---|---|
| 解析积分 | 0.605079900 |
| 数值积分 | 0.605079900 |

不过这里有一个重要限制。引入真实的遮挡和 alpha compositing 后，简单的解析相加通常不再成立。我还做了两层遮挡的反例，分别积分再合成与先合成再积分得到了不同结果。

查看数值实验代码 · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/light-field-research/light_field_checks.py`

---

**五、那么单张 Light Field 能否恢复更完整的物理场景？**

这里要回到你最开始提出的观点。

我们把整个系统写成：

$$
\boxed{
\mathbf y=
\mathbf H
\mathbf T
\mathbf e
}
$$

- $\mathbf e$ —— 入射照明
- $\mathbf T$ —— 场景的光传输算子
- $\mathbf H$ —— 相机的测量算子
- $\mathbf y$ —— 传感器实际获得的数据
不同的成像技术，本质上改变了不同部分的观测条件。

| 成像方式 | 增加的信息 |
|---|---|
| 普通 RGB 相机 | 空间采样 |
| Light Field Camera | 空间和出射角度采样 |
| Multi-view Camera | 更大的观察基线 |
| Coded Aperture | 可设计的光线混合方式 |
| Active Illumination | 入射光照的独立变化 |
| Light Field + Active Illumination | 同时改变入射和出射方向的采样 |

假设一个 Gaussian 的局部光传输可以写成：

$$
c_i(\omega_o;\mathbf e)
=
\mathbf b(\omega_o)^\top
\mathbf A_i
\mathbf e
$$

其中 $\mathbf A_i$ 是光传输矩阵。

普通 3DGS 得到的方向颜色系数可以近似理解为：

$$
\mathbf a_i=\mathbf A_i\mathbf e_0
$$

你可以通过更多视角，更好地估计 $\mathbf a_i$。

但在固定的 $\mathbf e_0$ 下，一般无法唯一反推出 $\mathbf A_i$。

**我做的一个简单数值实验**

假设有 81 个观察方向，3 个独立光源，每个 Gaussian 用 9 个观察方向球谐系数。

整个局部光传输矩阵具有 $9\times3=27$ 个未知参数。

在理想的已知几何、满秩观察方向条件下：

| 独立照明数量 | 观察方向数量 | 可独立约束的参数组合 | 尚未约束的自由度 |
|---|---|---|---|
| 1 | 81 | 9 | 18 |
| 2 | 81 | 18 | 9 |
| 3 | 81 | 27 | 0 |

这三个光源需要提供线性独立的照明状态。

而且我还发现一个对传统光场相机不太有利的问题。根据 Li 等人的实验，Lytro 的有效角基线中位数只有约 $0.74^\circ$。

我将这个角度用于理想化的球谐采样仿真，得到：

| 9×9 视角覆盖角度 | 最小奇异值 / 最大奇异值 |
|---|---|
| 0.74° | $6.12\times10^{-12}$ |
| 5° | $1.28\times10^{-8}$ |
| 15° | $1.04\times10^{-6}$ |
| 60° | $3.04\times10^{-4}$ |

这说明即使具有非常密集的角度采样，如果角度跨度很小，想稳定恢复完整的方向外观函数仍然很难。

这个仿真针对球谐系数估计的条件数，没有模拟真实相机噪声，也不能直接用于评价深度重建精度。

---

**六、已经有人从单张光场中恢复材质了**

这两篇我也非常推荐你读。

**SVBRDF-Invariant Shape and Reflectance Estimation from Light-Field Cameras**

**CVPR 2016**

[论文](https://openaccess.thecvf.com/content_cvpr_2016/papers/Wang_SVBRDF-Invariant_Shape_and_CVPR_2016_paper.pdf)

从单张 Lytro Illum 图像估计物体形状及反射特性，其中使用了已知远光源和局部几何假设。

**Recovery of Geometry, Natural Illumination, and BRDF from a Single Light Field Image**

**JOSA A 2022**

[论文](https://doi.org/10.1364/JOSAA.433491)

这篇尤其接近你的兴趣。

它尝试同时恢复：

- Depth
- Surface normal
- Reflectance
- Natural illumination
它允许照明未知，但采用空间恒定的 Blinn–Phong BRDF 来降低问题自由度。

这说明，**单张 Light Field 确实包含一些可以用于逆渲染的物理信息。** 通过合理的材质模型、几何约束和学习先验，有机会获得比传统 3DGS 更丰富的场景表达。

---

**七、如果我们把它发展成一个科研项目**

我会考虑以下三个方向。

**Direction 1 — Direct Gaussian Reconstruction from Raw Light Field Measurements**

直接从微透镜阵列产生的 RAW 数据重建 Gaussian 场景。

$$
I_{\mathrm{raw}}
\xrightarrow{\text{Optical Forward Model}}
\mathcal G_{\mathrm{scene}}
$$

核心是把真实光学系统放入可微分成像过程，研究以下因素：

- Microlens geometry
- Spatially varying PSF
- Finite aperture
- Optical aberration
- Sensor integration
- Occlusion
已有复用光场和 LFP 工作覆盖了其中部分思想，因此创新性需要具体落实到相机模型、反演方法和实拍验证。

**Direction 2 — Joint Gaussian Representation of Scene and Camera**

同时将相机和场景用 Gaussian primitives 表达：

$$
\mathcal G_{\mathrm{camera}}
\longleftrightarrow
\mathcal G_{\mathrm{scene}}
$$

研究能否得到统一的、可标定、可微分的成像模型，从而支持普通相机、光场相机、编码孔径甚至不同光学系统。

这是我个人很感兴趣的方向，因为它能自然衔接 computational optics 和 computer graphics。

**Direction 3 — Light Transport Gaussian from Few-Shot Light Fields**

从少量光场照片中恢复带有光传输属性的 Gaussian。

$$
G_i=
\{\mu_i,\Sigma_i,\alpha_i,\mathbf A_i\}
$$

可以首先设计一个非常明确的实验，假设总共只能拍摄四次。

| 方案 | 相机位置 | 照明条件 | 总曝光次数 |
|---|---|---|---|
| A | 4 | 1 | 4 |
| B | 2 | 2 | 4 |
| C | 1 | 4 | 4 |

每次曝光都用 Light Field Camera 获取额外的角度信息。

然后比较各方案在新视角、新照明，以及同时改变视角和照明时的预测能力。

这能够回答一个很有研究价值的问题：

**当采集预算有限时，应该把更多测量资源分配给空间位置、观察角度，还是照明方向？**

---

**八、我的最终判断**

如果你只是想用光场相机的一张照片重建 3DGS，目前已有相当直接的工作。

如果你想用四维 Gaussian 表示 Light Field，SMoE 和最新的 LFP 也已经提供了非常相关的理论基础。

但如果你的目标是：

> **将场景、光传输和相机的光学响应统一起来，用显式 Gaussian 表达，并从一次或有限次光场曝光中恢复。**

我认为这个方向值得继续深入。

在这次检索范围内，我还没有找到一篇经过核实的工作，同时完整实现了这些目标，并在自然场景的真实微透镜 RAW 数据上验证了新视角与新光照的联合泛化。这还不足以证明首创性，部分论文也只能获取公开摘要。

我会优先从 **Direction 2 的数学建模和 Direction 1 的实验验证** 开始，最终向 Direction 3 发展。因为这里最有潜力的贡献，可能恰好来自你所关注的 imaging physics。

</details>

### 05　统一光场与高斯表示，加入时间后能保留多少信息？

> **用户**　2026-12-13 15:56
> 我认为你对这些文献的判断可能还不够好。我认为光场到Gaussian但你这个推导其实还挺好的。我觉得你可以再继续深入推导一下，看看能够得到什么有用的结论。然后因为它们本质上其实都是对同一个东西的描述。为什么会有两套表达方式呢？它们其实在某种程度上是可以统一的。也就是说它们其实是一个东西。所以没必要用光场去做Gaussian或者 3D Gaussian去重做光场。它们其实可以有一个非常直观的表达式的吧。所以在这种基础上，如果是4D的 4D的Gaussian,那么 light field会变成什么样呢？我认为你可以考虑一下这些东西会怎么变吧。那如果是这样的话，它里面到底包含了多少信息，我觉得也可以显示地分析一下。如果能用上 sparse manifold transform就更好了。你觉得这是一种有效的分析方式吗？但是我觉得在加入 SMT之前，我觉得还可以请你深入调研一下它的像我之前说的它们之间的关系到底是什么。或者说这些东西的核心的逻辑到底在哪里？我认为它们都是一种不关心场景具体是什么的，而是一种只要我能看到是什么样就是什么样。它是一种以人类为视角的对世界的观察，而不是一种比如说像点云这种对场景的一种追求。这里面在哲学上有什么原理吗？或者说是相关的工作吗？我觉得你可以从更加高屋建瓴一点去分析这个问题，而不是陷入到某些具体的技术，就像你之前给我这几篇文章一样。我认为它们都不怎么样。所以我希望你可以做出一些更好的、更有insightful的工作
>

<details><summary>工作进度 · 10 条</summary>

这次我会从“哪些场景对观察者来说完全一样”出发，先推导光场和高斯表达在哪些条件下等价、哪些信息会丢失，再判断 SMT 能分析什么。我也会查图形学、视觉科学和哲学里直接讨论这个问题的原始工作。

我看到了你在 SMT 项目里写的两个判断，渲染等价的扰动应当被忽略，但有物理后果的差异要保留。这正好给“同一个东西”提供了可检验的定义。我会用 PDF 技能把推导、反例和数值检验整理成一份能独立读的研究笔记。

我找到了一个比“两个表示能互相转换”更强的检验。让一个三维高斯有真实纵深，再问一个四维光线高斯能否完整表示它。结果是，中心轨迹可以完全一样，但宽度随视角的变化会被丢掉。这个差异可以精确写出来。

我把四维的两种含义分开算了。对 $(x,y,z,t)$ 时空高斯，动态光场里会出现“视角 × 时间”的交叉项。它直接携带轴向速度。我构造了两个反向运动的例子，压成同一个五维高斯后完全分不出来，保留这个交叉项就能区分。

更根本的反例也成立。两团没有纹理的粒子可以向相反方向旋转，却在每个时刻、每个视角都给出相同的光场。区别藏在“哪个粒子去了哪里”。这给 SMT 划出了一条边界，也解释了为什么视图预测和物体追踪需要不同的验证。

采样推导给出了一个可以直接检验的区别。两个对称视角能测出中心深度，却可能把厚度和横向宽度混在一起。加一个中心视角就能拆开它们。我会把这类结论各自依赖的假设写清楚。

在粒子反例里，我又算了一步。只要让一条明暗条纹附着在粒子上，之后从正面测一次亮度重心，就能判定原先所有视角都看不出的运动方向。这个结果把“观察者能做什么”变成了一个具体的实验变量。

我把“包含多少信息”拆成了三个可计算的问题。一个基元能识别几个参数，噪声下这些参数能测多准，以及一项具体判断能获得多少比特。在两种运动等概率的例子里，完整被动光场给出 0 比特，理想标记后一次测量就能给出 1 比特。

我找到了一个更直接的统一式。把同一光场贴到任意深度的平面上，只要允许颜色随方向变化，所有视图都能原样重现。再问哪个平面上的颜色最少依赖方向，就能推回深度公式。这也解释了高斯模型里几何和方向颜色为什么会互相补偿。

推导和数值检查已经通过。我也核对了一个容易误用的结论。文中“三个斜率足够”指单个透明高斯的完整平行投影，不能直接套到三张自然场景照片上。笔记里已把这个限制和真实 3DGS 的渲染近似分开写明。

</details>

<details><summary>**Codex · 完整答复**</summary>

我重新想了一遍这个问题。我觉得上一轮调研最大的问题，是把 Light Field 和 Gaussian Splatting 当成了两个已经独立成立的技术方向，然后寻找它们的交集。这样其实绕过了你真正感兴趣的问题。

**如果我们从视觉本身出发，为什么世界可以同时被表达成光场、几何、Gaussian，甚至神经网络？这些表达中，究竟什么东西保持不变？**

我为此写了一份 14 页的研究笔记，包含完整推导、反例、数值验证，以及我认为值得继续研究的方向。

本机文件 · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/observer-geometry/output/pdf/observation.pdf`

另附可编辑的 Markdown、推导源码和独立数值验证程序。

本机文件 · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/observer-geometry/output/pdf/observation-source.zip`

下面是我认为最有意思的几个结论。

---

**一、Geometry 可能是 Light Field 的一种最简解释**

这是我这次推导中最喜欢的部分。

假设我们已经拥有完整的四维光场，记作

$$
L(x,s),\qquad x,s\in\mathbb R^2
$$

其中 $x$ 是光线经过参考平面的位置，$s$ 是光线斜率。

现在我可以在**任意深度** $d$ 放置一块平面，赋予平面上每个点一个与方向有关的颜色函数。

$$
F_d(p,s)=L(p-ds,s)
$$

那么必然有

$$
\boxed{L(x,s)=F_d(x+ds,s)}
$$

这是一个恒等式。

它意味着，只要允许足够复杂的方向颜色函数，我可以把一整个房间、一座城市，甚至一个包含复杂遮挡的自然场景，全部表达在一块平面上。

而且在允许的观察范围内，每个视角都完全正确。

这与早期的 [Surface Light Fields](https://cseweb.ucsd.edu/~ravir/6998/papers/p287-wood.pdf) 和 [NeRF++ 中的 Shape-Radiance Ambiguity](https://arxiv.org/abs/2010.07492) 有直接联系。

那为什么我们还会得到几何？

假设我们希望空间中每个位置所记录的颜色，尽可能少地依赖观察方向。可以定义

$$
E(d)=\int_\Omega
\left\|D_sL-dD_xL\right\|^2
$$

求解后得到

$$
\boxed{
d^*=
\frac{\int_\Omega\langle D_sL,D_xL\rangle}
{\int_\Omega\|D_xL\|^2}
}
$$

对于有纹理的、正对参考面的朗伯表面，这就是它的真实深度。

进一步还能得到

$$
E(d)=E(d^*)+
(d-d^*)^2\int_\Omega\|D_xL\|^2
$$

这个结果很漂亮。

- 纹理越丰富，错误几何带来的表达代价越高。
- 无纹理区域，深度可以变得完全不可辨识。
- 镜面反射可能让最优深度落在虚像所在的位置。
**几何可以被理解为一种使外观表达变得简单的坐标选择。**

这也解释了为什么 3DGS 会同时包含空间位置、协方差和 spherical harmonics。它允许模型在空间结构和方向外观之间分配表达能力。

当然，这里的最简性目标是我用来分析问题的数学模型，标准 3DGS 并没有直接优化这个目标。

**二、那么一个 Gaussian 的 Light Field 到底长什么样？**

在无吸收、无遮挡、线性发光的理想模型中，设一个三维 Gaussian 为

$$
\begin{pmatrix}P\\Z\end{pmatrix}
\sim\mathcal N
\left(
\begin{pmatrix}p\\z_0\end{pmatrix},
\begin{pmatrix}
A&b\\
b^\top&c
\end{pmatrix}
\right)
$$

其中 $c$ 是它的纵深方差。

光线空间中的位置满足

$$
X=P-Zs
$$

因此可以直接得到

$$
\boxed{
L(x,s)=
\mathcal N_2
\left(
x;\
p-z_0s,\
A-bs^\top-sb^\top+css^\top
\right)
}
$$

这个式子已经把空间高斯和光场统一了。

更重要的是，它揭示了几何信息在光场中的位置。

| 光场中的变化 | 对应的空间信息 |
|---|---|
| 中心位置 | 横向位置 |
| 中心随方向的一阶变化 | 深度 |
| 宽度随方向的一阶变化 | 空间倾斜 |
| 宽度随方向的二阶变化 | 纵深方差 |

这里还有一个需要修正的直觉。

**一个具有真实纵深的 3D Gaussian，通常不能精确表达为单个光线空间的 4D Gaussian。**

原因是联合 Gaussian 的条件协方差不随条件变量变化，而这里存在 $css^\top$。

在高斯角度采样窗下，它可以精确表达为一族按照深度连续混合的 4D Gaussian。

这比简单地建立 3D Gaussian 和 4D Gaussian 的一一映射更有意义。

**三、如果第四维是时间，会发生什么？**

这是另一个很值得继续做的方向。

考虑真正的时空 Gaussian

$$
G(X,Y,Z,t)
$$

类似于 [Yang 等人的原生 4D Gaussian](https://arxiv.org/abs/2310.10642)。

它对应的动态光场具有五个自变量

$$
L(x,y,s,u,t)
$$

在前面的模型下，令其空间中心以速度 $(v_p,v_z)$ 运动，可以推导出光场中的中心轨迹

$$
\boxed{
m(s,t)=p-z_0s+v_pt-v_zst
}
$$

注意最后一项。

$$
\boxed{-v_zst}
$$

它是视角和时间的乘积。

于是

$$
\boxed{
\frac{\partial^2m}{\partial s\,\partial t}
=-v_z
}
$$

这意味着，**朝向观察者或者远离观察者的运动，可以直接编码在视角与时间的混合导数中。**

更有意思的是，我构造了两个例子。

| 统计量 | 向远处运动 | 向近处运动 |
|---|---|---|
| 轴向速度 | +0.6 | −0.6 |
| $E[X]$ | 0 | 0 |
| $E[X^2]$ | 4.49 | 4.49 |
| $E[XS]$ | −2 | −2 |
| $E[XT]$ | 0 | 0 |
| $E[XST]$ | **−0.6** | **+0.6** |

两个运动的全部联合一阶与二阶统计量都一样。

但三阶混合矩直接给出了相反的运动方向。

如果把它们压缩成单个匹配均值和协方差的五维 Gaussian，这个信息就丢失了。

**四、Light Field 到底包含多少信息？**

我对单个归一化 Gaussian 做了一个明确的自由度计算，并使用数值程序验证了投影算子的秩。

| 模型 | 原始自由度 | 光场联合一、二阶矩 | 1 个斜率 | 2 个斜率 | 3 个斜率 |
|---|---|---|---|---|---|
| 3D Gaussian | 9 | 6 | 5 | 8 | 9 |
| 时空 4D Gaussian | 14 | 10 | 9 | 13 | 14 |

这里暂时排除了颜色、透明度、复杂遮挡与基元对应问题。每个斜率指完整的平行射线投影，动态情形还包含完整时间信息。

所以三个斜率的结论不能直接推广到三张自然照片。

另外，通过 Fisher Information 分析还可以得到，在薄层、对称采样与固定光子预算的近似下，

$$
\mathcal I_{\text{depth}}
\propto\operatorname{Var}(s)
$$

$$
\mathcal I_{\text{thickness}}
\propto\operatorname{Var}(s^2)
$$

这带来一个很实际的结论。

**一台为测量深度而优化的光场相机，未必是一台适合测量物体厚度的光场相机。**

如果只采样两个对称端点，深度信息很强，但 $s^2$ 恒定，厚度和横向宽度会发生混淆。

这也是我认为自然场景光场相机仍有研究价值的原因之一。它可以控制我们实际获得哪些方向上的观测信息。

**五、我发现了一个更根本的问题**

假设你拥有无限空间分辨率、无限角度分辨率、无限时间分辨率的动态光场。

你是否已经完整地知道了世界？

答案仍然可能是否定的。

我构造了一个六维的位置与速度联合分布

$$
(R,V)\sim\mathcal N(\mu,\Sigma)
$$

所有粒子做匀速直线运动

$$
R_t=R+tV
$$

定义

$$
A=\operatorname{Cov}(R),\quad
B=\operatorname{Cov}(R,V),\quad
D=\operatorname{Cov}(V)
$$

那么任意时刻的空间协方差为

$$
\boxed{
C(t)=A+t(B+B^\top)+t^2D
}
$$

你会发现，$B$ 的反对称部分完全消失了。

我可以构造两团没有纹理标记的连续发光粒子，具有完全相反的平均角动量，但在所有时间、所有视角产生逐点相同的光场。

即使直接给你每一时刻完整的三维密度，你也无法区分它们。

然而，如果我在初始时刻给粒子写入一个随粒子移动的亮度条纹，再从正面测量一次亮度重心，就可以区分这两个世界。

在等概率、无噪声的二元判断下，

| 观测方式 | 获得的旋向信息 |
|---|---|
| 单张照片 | 0 bit |
| 完整静态光场 | 0 bit |
| 无限分辨率的动态光场 | 0 bit |
| 完整时间序列的三维密度 | 0 bit |
| 持久标记后的一次重心测量 | **1 bit** |

这是整篇笔记里我认为最深的结果。

它说明，观察世界的能力取决于我们能够对世界提出什么样的问题。

---

**六、这里面确实有很深的哲学联系**

我认为以下四条思想线索尤其值得读。

| 思想 | 与这个问题的联系 |
|---|---|
| [Husserl 的现象学](https://plato.stanford.edu/entries/husserl/) | 一个物体如何通过无数不同侧面的显现，被经验为同一个对象 |
| [Gibson 的生态光学](https://plato.stanford.edu/entries/action-perception/) | 观察者运动时，变化的光学结构中包含哪些不变量 |
| [O'Regan 与 Noë 的感觉运动理论](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/sensorimotor-account-of-vision-and-visual-consciousness/BA1638CB7389102A12B336CE687EC270) | 视觉与掌握动作所引起的感觉变化规律之间的关系 |
| [Predictive Representations of State](https://papers.nips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf) | 用未来可能观测的预测来定义系统状态 |

尤其是最后一个，我觉得它非常接近你想要的数学框架。

我们可以定义一个世界 $W$，观察者允许进行的查询集合为 $Q$。

那么世界的视觉表达可以统一写成

$$
\boxed{
\mathcal O_W:q\longmapsto
\mathrm{Law}(Y\mid W,q)
}
$$

两个世界的等价关系为

$$
W_1\sim_Q W_2
\iff
\forall q\in Q,\;
\mathcal O_{W_1}(q)=\mathcal O_{W_2}(q)
$$

在这个框架里，

- 一张照片对应非常有限的查询集合。
- Light Field 对应一族光线查询。
- Dynamic Light Field 增加了时间查询。
- Reflectance Field 增加了照明查询。
- 物理世界模型进一步增加触碰、施力、碰撞等查询。
Gaussian 则提供了一种组织和计算这些查询结果的方式。

**一个世界的表达能够在什么意义上等同于世界，取决于我们允许观察者做什么。**

我认为这比直接讨论 Gaussian 有没有记录真实场景，更接近问题的核心。

---

**七、最后再回到 Sparse Manifold Transform**

我认为 SMT 在这里有价值，而且前面的推导已经指出了一个非常具体的研究机会。

原始 [Sparse Manifold Transform](https://proceedings.neurips.cc/paper_files/paper/2018/file/8e19a39c36b8e5e3afd2a3b2692aea96-Paper.pdf) 希望通过稀疏表达和嵌入，使连续变化的轨迹在新空间中尽可能线性。

但刚才得到的动态光场轨迹为

$$
m(s,t)=p-z_0s+v_pt-v_zst
$$

它满足

$$
\partial_{ss}m=0,\qquad
\partial_{tt}m=0
$$

同时

$$
\partial_{st}m=-v_z
$$

也就是说，分别沿观察方向和时间方向，它已经是直的。

如果我们要求它在所有联合方向上都变直，就可能把真正有物理意义的轴向运动消掉。

对应的函数空间可以精确写成

$$
\boxed{
\ker D_{ss}\cap\ker D_{tt}
=
\operatorname{span}\{1,s,t,st\}
}
$$

我会由此考虑一种针对观察动作结构设计的 SMT。分别约束各个方向上的变化，同时保护这些具有物理意义的混合项。这个结论目前适用于重心等直接读出量，非线性隐藏表示还需要进一步实验。

这可能成为一个很好的研究问题。

> **一个好的视觉表征，应当消除哪些由观察者变化引起的冗余，同时保留哪些能够揭示世界结构的变化？**

如果沿着这个方向继续，我建议将研究顺序定为

1. **Observational equivalence**
哪些不同的世界对观察者完全相同？
2. **Information and identifiability**
不同观察方式究竟能够辨识哪些自由度？
3. **Geometry as representation**
什么样的空间结构能最简单地解释这些观测？
4. **Sparse Manifold Transform**
如何学习一个紧凑、稳定、保留所需预测能力的表达？
我现在更倾向于认为，Light Field 可以成为这个研究的数学起点，Gaussian 是其中一种具有很强几何先验的表达，SMT 则有机会解释我们如何从大量可能的观察中形成结构化的内部表征。

这次的解析模型和数值反例已经验证通过。涉及 SMT 的新目标尚未训练，也没有在真实自然场景上验证。我将这些内容作为研究假设保留在笔记里，没有将它们当成已有的实验结论。

</details>

### 06　从 3D Gaussian 可以得到光场，还值得研究什么？

> **用户**　2026-12-13 18:42
> 我说的3D Gaussian和4D Gaussian是指的是3D Gaussian能不能变成一个光场。但看起来好像已经统一了。那你觉得还有研究的必要吗？
>

<details><summary>工作进度 · 1 条</summary>

我会按你澄清的方向，专门查从已有 3DGS 得到光场的工作，再判断哪些部分已经解决，哪些问题还值得投入。

</details>

<details><summary>**Codex · 完整答复**</summary>

我的判断是，**如果研究目标仅仅是证明 3D Gaussian 可以表达为 Light Field，我不会建议把它作为一个独立的 PhD research topic。**

但是，我认为我们刚才的推导实际上打开了一个比这个问题更值得研究的方向。

**1. 哪部分问题已经解决了？**

从数学上看，给定一个 Gaussian 场景 $G$，以及一个渲染算子 $\mathcal R$，我们可以定义

$$
L(u,v,s,t)=\mathcal R(G,r_{u,v,s,t})
$$

只要渲染满足光线一致性，它就自然定义了一个四维光场。

从工程上看，也已经有相当成熟的工作了。

- [CoherentRaster，SIGGRAPH 2026](https://arxiv.org/abs/2605.04509)，直接从 3DGS 高效渲染光场显示器所需的内容。
- [NVIDIA G2LF，HPG 2026](https://research.nvidia.com/labs/amri/projects/g2lf/)，已经实现了 45 个视角、超过 200 FPS 的实时渲染。
所以单纯研究 Gaussian → Light Field 的转换，创新空间比较有限。

**2. 但是，统一之后还有一个更重要的问题**

我认为应该把问题倒过来思考。

**如果 3D Gaussian 和 Light Field 描述的是同一个可观察世界，那么它们各自引入了多少冗余，又分别保留了什么信息？**

考虑下面这张表。

| 表达 | 如何组织世界的信息 |
|---|---|
| Image | 按像素组织 |
| Light Field | 按光线组织 |
| 3D Gaussian | 按空间基元组织 |
| 4D Gaussian | 按时空基元组织 |
| NeRF | 按连续函数组织 |

它们可以产生完全相同的视觉观测，但内部表达的复杂度可能相差几个数量级。

这让我想到一个更根本的问题。

**一个自然场景的视觉信息，究竟需要多少个独立自由度？**

假设一个光场包含

$$
1024\times1024\times 15\times15\times3
$$

个数值，大约是七亿个标量。

但它显然不具有七亿个独立自由度。因为不同光线之间高度相关，同一个物体会在不同视角反复出现。

那么 Gaussian 是否恰恰是在利用这些相关性？

反过来，我们是否可以仅仅从自然光场的统计规律中，让类似 Gaussian、深度、表面、物体这样的结构自然涌现？

我觉得这才是有意思的研究。

**3. 我甚至觉得 Geometry 可以被重新定义**

前面我们推导了

$$
D_sL=zD_xL
$$

这意味着，在局部朗伯表面的条件下，深度是光场不同方向变化率之间的关系。

我们可以进一步提出一个假设。

> Geometry 是自然视觉信号中，能够最大程度消除跨视角冗余的一种潜在结构。

如果这个假设成立，那么可以进一步思考：

- 为什么自然视觉系统会产生深度知觉？
- 为什么三维空间是如此高效的一种视觉表达？
- 为什么不同视角下的图像会被归属于同一个物体？
- Objectness 是否也可以从这种统计结构中产生？
这里已经开始和 efficient coding、稀疏编码、生态视觉理论以及计算神经科学产生联系了。

这也是我觉得它和你研究的 SMT 真正能够结合的地方。

**4. 我会怎么设计这个研究？**

我会把不同方向的研究价值做如下排序。

| 研究问题 | 我的评价 |
|---|---|
| 3DGS 转换成 Light Field | ★★ |
| 更高效率地渲染 Light Field | ★★★ |
| Gaussian 和 Light Field 的解析统一 | ★★★ |
| 自然光场的内在维度与信息容量 | ★★★★★ |
| 从自然光场统计中涌现几何结构 | ★★★★★ |
| 从动态光场中涌现物体与运动结构 | ★★★★★ |

其中最后两个方向，我认为尤其值得你考虑。

我们甚至可以暂时完全不使用 Gaussian。

直接从自然光场出发，学习

$$
L\xrightarrow{\text{Sparse Coding}}\alpha
\xrightarrow{\text{SMT}}\beta
$$

然后观察 $\beta$ 中是否自然出现了

- Depth
- Surface orientation
- Occlusion
- Motion
- Object identity
再将 Gaussian 作为一种已经具有明确几何先验的表达，与学习出来的表示进行比较。

这里需要强调，这些是待验证的研究假设，现阶段还不能断言 SMT 能够自然恢复这些结构。

---

**5. 我最想建议你思考的问题**

过去计算机视觉和图形学的大部分工作，可以归纳为

$$
\text{Images}\longrightarrow
\text{3D World}\longrightarrow
\text{Novel Images}
$$

但我们已经知道，Light Field 可以绕过显式三维重建，直接完成视图合成。

那么一个非常基础的问题就出现了。

**既然视觉预测不一定需要显式的三维世界模型，为什么人类视觉系统仍然发展出了如此强烈的三维空间知觉？**

是因为三维几何提供了更高效的压缩？

是因为它能够支持更好的预测？

还是因为它能够支持物体交互、运动控制和因果推理？

这三个目标可能分别要求不同的内部表示。

如果让我给这个研究方向起一个暂定的题目，我会叫它

**The Emergence of Geometry from the Statistical Structure of Natural Light Fields**

**从自然光场的统计结构中涌现几何。**

我觉得 Gaussian 与 Light Field 的统一，可以作为这项研究的理论起点。真正值得研究的，是为什么一个观察世界的系统最终会选择某一种表达世界的方式。

</details>

### 07　没有三维先验，几何为什么会涌现？

> **用户**　2026-12-13 18:46
> 我觉得从自然光场的统计结构中涌现几何这个想法挺有意思的。你先不考虑 SMT，深入调研一下有没有人做过类似的工作。如果我们完全不引入三维几何的先验，仅仅是为了更高效地表达自然光场，为什么会涌现出三维几何呢？ 还有关于上一次你回答的第第六个里面这些哲学联系，这是个框架中我们可以如何去利用这个框架
>

<details><summary>工作进度 · 3 条</summary>

我会先查有没有研究只用自然光场或双目图像做压缩、稀疏编码或预测，再看它们究竟学到了视差、深度，还是可跨视角复用的三维结构。哲学部分我会把上次的四条线索落到可验证的研究问题上。

我找到了一处会改变选题判断的区别。2013 年已有研究直接从四维光场学习压缩字典。2016 年一篇标题更接近你问题的论文，反而是先给字典写入已知视差，再从编码估计深度。我会把“从数据学出来”和“研究者事先放进去”逐篇分开。

我在验证一个反例。把所有场景的视点都按同一规则重排，理论上的最优压缩率可以完全不变，但“水平和垂直视差能否由同一个深度解释”会改变。这个对照能帮我们区分压缩目标本身和模型对视角邻近关系的利用。

</details>

本轮在调研中中断。完整答复见下一轮「继续」。

### 08　继续讨论几何涌现、压缩实验与观察者的角色

> **用户**　2026-12-13 21:01
> 继续
>

<details><summary>工作进度 · 4 条</summary>

穷举检查通过了。两个模型各有 11,500 种等概率光场，水平和垂直单独看的统计分布完全一致。把水平学到的位移规律原样用于垂直方向，成功率却分别是 100% 和 20%。我会继续把这个结论和真实光场上的验证方案连起来。

我又做了一个盲测。算法只看到展平的 625 个数，没拿到像素坐标、视角顺序、深度标签或类别数。它把模拟数据准确分成了五组，但重排视角后分组也完全一样。这给出了一个具体例子，说明“发现五类视差”和“知道哪一类更近”之间还差什么。

我把分组进一步做成了可解码的压缩实验。用 500 个模拟光场学习字典后，两个世界各自留出的 11,000 个光场都能无损恢复。更有意思的是，两边逐样本的码流完全相同，差别只在解码字典里。这说明要判断几何学在了哪里，得把编码和解码一起看。

我把正面机制也写进了笔记。在一个受限的平移模型里，每个点用一个数、所有点共用一组相机变化，就能解释整张位移表。这个数对应逆深度。关键的实验是把对应关系也拿掉，检验模型能否直接从像素发现这种分工。

</details>

<details><summary>**Codex · 完整答复**</summary>

我这次深入调研之后，对这个问题的判断发生了一些变化。

我依然认为 **The Emergence of Geometry from the Statistical Structure of Natural Light Fields** 是一个值得研究的方向。但我现在认为，里面最有价值的科学问题比我们之前设想的更深一层。

**为什么一个观察视觉世界的系统，在追求高效表达的过程中，会发现空间、距离和几何这些概念？这些概念是数据本身所蕴含的，还是观察者为了理解数据而构造出来的？**

我整理了一份包含 29 个文献及理论来源的研究笔记，还实际做了三个小型数学实验来检验这个想法。

- 阅读完整研究笔记（含数学推导和实验设计） · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/geometry-emergence/natural-light-fields.html`
- 下载研究笔记、Markdown 和可复现实验代码 · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/geometry-emergence/light-field-emergence.zip`
这次我完全没有引入 SMT。

---

**一、有没有人已经做过这件事？**

有。而且有几篇非常值得认真阅读的文章。但我暂时没有找到完全回答这个问题的研究。

**1. 最直接相关的工作，早在 2000 年就出现了**

**Hoyer & Hyvärinen, 2000**

[Independent component analysis applied to feature extraction from colour and stereo images](https://pubmed.ncbi.nlm.nih.gov/11014668/)

他们做的事情非常符合我们的思路。

将自然双目图像输入 ICA，让模型寻找统计独立的成分，没有提供深度标签。

结果自然出现了对不同 binocular disparity 具有选择性的感受野。

这相当于把经典的自然图像统计研究向前推进了一步。

| 输入 | 学习原则 | 涌现的结构 |
|---|---|---|
| 自然灰度图像 | ICA / Sparse Coding | Gabor-like filters |
| 自然彩色图像 | ICA | 颜色对立通道 |
| 自然双目图像 | ICA | Binocular disparity selectivity |
| 自然四维光场 | Efficient coding | **？** |

最后一行就是我认为值得继续研究的地方。

2015 年，[Hunter & Hibbard](https://pubmed.ncbi.nlm.nih.gov/26381837/) 对这种双目独立成分做了更详细的研究，发现很多性质和真实视觉神经元相似，同时也存在重要差异。

这说明高效编码已经能够解释一部分立体视觉，但距离完整的空间知觉仍有距离。

**2. 最接近我们设想的 Light Field 工作**

**Marwah et al., SIGGRAPH 2013**

[Compressive Light Field Photography using Overcomplete Dictionaries and Optimized Projections](https://cseweb.ucsd.edu/~viscomp/classes/cse274/fa21/papers/a46-marwah.pdf)

**我建议你重点看这篇的 Section 3.3、Section 4.1 和 Figure 4。**

他们直接对四维自然光场的 patch 进行字典学习。

$$
\min_{D,A}\|L-DA\|_F^2
$$

$$
\text{subject to}\qquad \|\alpha_i\|_0\le k
$$

在字典学习这一步，他们没有给每一个原子规定深度。

结果发现了一些具有 shear、rotation 和高维边缘结构的 light field atoms。

这实际上已经非常接近我们想象的第一步。

但他们主要关心的是计算成像、压缩和重建性能，没有继续追问：

- 这些 atoms 是否形成了有序的深度空间？
- 不同纹理在相同深度时，是否共享某种内部表达？
- 这些表达能否预测新的观察动作？
- 三维结构到底在什么条件下出现？
**3. 一篇标题特别符合，却需要谨慎理解的工作**

**Johannsen et al., CVPR 2016**

[What Sparse Light Field Coding Reveals about Scene Structure](https://openaccess.thecvf.com/content_cvpr_2016/papers/Johannsen_What_Sparse_Light_CVPR_2016_paper.pdf)

我仔细检查了他们构造字典的方法。

他们先学习中心视角的二维字典，然后根据预先选择的 disparity，将这些 atoms 扩展到四维光场。

这样当然可以通过 sparse coefficients 恢复 depth。

更值得注意的是，作者明确讨论了直接学习四维字典的局限，指出这种学习方式无法保证原子保留可解释的深度与方向关系。

**这恰好给我们的研究提出了一个尚待解决的问题。**

为什么自然光场的统计结构有时能使几何出现，有时又不能？

**4. 我找到的一篇很有启发性的最新工作**

**RePT, 2026**

[3D Geometry Emerges from 2D Relational Pretraining](https://arxiv.org/abs/2611.31601)

这篇预印本研究的是，通过二维观测之间的关系学习，能否涌现三维几何。

作者发现，学习出来的 16 维关系表示中，可以通过一个简单的线性映射读出三维位移的长度和角度，并且能跨场景迁移。

然而，他们使用了二维点对应关系和加法结构。主实验还使用深度与位姿离线生成点轨迹，另有纯 RGB 追踪的对照实验。[具体方法与局限性](https://arxiv.org/html/2611.31601v1)

它给我的启发是，**学习观测之间的关系，可能比单纯学习如何重建观测，更容易产生几何结构。**

---

**二、为什么压缩可能导致几何的涌现？**

我们先做一个思想实验。

假设一个系统从出生开始接收到大量自然光场，但它不知道什么是：

- 三维空间
- 相机
- 光线
- 深度
- 透视投影
- 物体
它只知道自己不断接收到一组高维数字。

它的任务非常简单。

**用尽可能少的资源记录这些数字。**

**第一层，重复出现的纹理**

假设一张桌子从 100 个视角被观察到。

如果分别储存这 100 张图像，桌子上的木纹会重复储存很多次。

如果系统发现这些木纹具有某种稳定的对应关系，它可以只存储一次纹理，再记录纹理如何随观察位置变化。

$$
I_b(x)=T(x-db)
$$

其中 $T$ 是纹理，$b$ 是观察位置的变化。

系统可以通过寻找最简单的变化规律，实现数据复用。

在特定相机条件下，这里的 $d$ 正好对应

$$
d=\frac{f}{Z}
$$

也就是逆深度乘以焦距。

这里已经出现了一个非常重要的可能性。

**Depth 可能是描述视觉变化的一种经济参数。**

**第二层，为什么会出现一个共同的深度变量？**

这个问题比发现视差更有意思。

假设我们有 $N$ 个可观察的局部特征，从 $K$ 个不同位置观察它们。

我们可以记录每个特征在所有视角下的位移。

$$
M=
\begin{bmatrix}
\Delta x_{11}&\cdots&\Delta x_{1K}\\
\Delta x_{21}&\cdots&\Delta x_{2K}\\
\vdots&&\vdots\\
\Delta x_{N1}&\cdots&\Delta x_{NK}
\end{bmatrix}
$$

在相机平行平移等理想条件下，这个矩阵具有一个非常特殊的结构。

$$
\boxed{M=dB^\top}
$$

其中

- $d$ 描述每个局部位置自身的属性。
- $B$ 描述所有位置共同经历的观察变化。
如果考虑二维位移，原本需要 $2NK$ 个参数，现在只需要

$$
N+2K-1
$$

个独立参数。

举个例子。

|  | 独立参数量 |
|---|---|
| 10,000 个特征，100 个视角，直接记录二维位移 | 2,000,000 |
| 提取共享变化规律之后 | 10,199 |

接近 196 倍的自由度差异。

一个普通的低秩分解算法，即使完全不知道 depth 是什么，也有充分理由发现这种因子结构。

这和经典的 [Tomasi & Kanade, 1992](https://cs.brown.edu/courses/cs143/2011/proj5/Tomasi_Kanade_IJCV_1992.pdf) 的思想有联系。

但这里必须承认一个限制。我们已经帮助系统获得了特征对应关系。

真正困难的问题是，它能否直接从原始观测中发现这些关系。

**三、我做了一个完全不告诉模型几何的实验**

为了检验这个想法，我构造了一个极简的视觉世界。

- 每张图像是 $5\times5$ 个像素。
- 每个光场包含 $5\times5$ 个观察位置。
- 每个表面具有不同的随机纹理。
- 总共有五种不同的视差。
- 使用周期边界避免裁剪问题。
共生成 11,500 个光场。

然后我把每一个光场打平成一个长度为 625 的向量。

**算法甚至不知道这个向量原来是四维的。**

它也不知道哪些数字来自相同的视角、哪些数字是相邻像素。

我采用一个利用中心化相关性的简单统计分组方法，然后寻找每一组中可以合并的冗余变量。

实际运行的结果如下。

| 项目 | 结果 |
|---|---|
| 自动发现的类别数 | 5 |
| 每个类别包含的光场 | 2,300 |
| 与真实视差类别对应的纯度 | 100% |
| 每组发现的共享变量数 | 25 |

接着我把它做成了一个真正可以编码和解码的压缩系统。

| 项目 | 结果 |
|---|---|
| 训练光场 | 500 |
| 未见纹理的测试光场 | 11,000 |
| 原始每个光场 | 625 bits |
| 每个光场的定长编码 | 14 bits |
| 分摊共享字典之后 | 15.44 bits |
| 无损恢复成功率 | 100% |

这个结果说明，在这种特殊的理想数据中，系统可以通过寻找统计冗余，自行发现不同的视差类别。

不过这个实验利用了无噪声、精确重复以及特殊的周期结构。分组规则也是我选择的统计偏好。它还不能证明真实自然光场会产生同样的结果。

更重要的是，接下来发生了一件让我重新思考这个问题的事情。

---

**四、压缩本身可能永远无法保证三维几何的出现**

我又构造了另一个世界。

在第一个世界中，水平方向和垂直方向的视差由同一个数决定。

$$
d_x=d_y=d
$$

在第二个世界中，我对所有光场的垂直视点做了一次固定的重排。

$$
d_x=d,\qquad d_y=2d\pmod5
$$

这两个世界具有完全相同的水平边缘统计，也具有完全相同的垂直边缘统计。

但在原本规定的观察坐标下，它们具有不同的跨方向变化规律。

结果如下。

|  | 世界 A | 世界 B |
|---|---|---|
| 信息熵 | 13.489 bits | 13.489 bits |
| 发现的类别数 | 5 | 5 |
| 压缩后的码长 | 14 bits | 14 bits |
| 无损重建 | 100% | 100% |
| 水平位移直接预测垂直位移 | 100% | 20% |

甚至两个压缩系统生成的逐样本二进制码流都完全相同。区别被保存在各自的解码字典里面。

这个现象可以进一步推广到一个一般性的数学命题。

对于任意固定的视角置换矩阵 $P$，如果使用均匀的像素平方误差，并且不限制编码器与解码器的复杂度，那么

$$
\boxed{R_L(D)=R_{PL}(D)}
$$

也就是它们的最优 Rate-Distortion Function 完全一样。

因为原本的编码器和解码器可以简单地写成

$$
E'=EP^{-1},\qquad G'=PG
$$

这个结论也适用于真实数字光场。

它意味着，纯粹追求最短码长，并不能决定哪个视角应该与哪个视角相邻。固定置换还可以被解释为观察地址的重新定义。

这也是为什么我现在认为需要区分下面四层意义上的几何涌现。

| 层次 | 系统获得的能力 |
|---|---|
| Level 1 | 能够区分不同视差类别 |
| Level 2 | 知道这些类别之间的远近顺序 |
| Level 3 | 能利用共同变量预测不同方向的观察变化 |
| Level 4 | 能建立统一的三维距离、角度和空间关系 |

我目前的实验在理想条件下达到了第一层。

**从第一层到第四层，可能就是一项完整的研究计划。**

---

**五、上次提到的哲学框架，到底可以怎么用？**

我现在觉得这个哲学框架恰好可以帮助我们解决上面的困难。

其中有一个上次没有重点介绍的人，我认为尤其重要。

**1. Henri Poincaré —— 空间是如何被发现的？**

庞加莱曾经讨论过这样一个问题。

一个从来没有被告知空间存在的观察者，如何通过自身的感觉经验建立空间概念？

他非常重视一种现象，即某些由外界引起的感觉变化，可以通过观察者自身的运动来补偿。

例如：

- 桌子向左移动。
- 我自己向左移动。
- 原来的视觉关系可能得到恢复。
观察者可以逐渐发现，这些看起来完全不同的感觉变化之间具有稳定的变换关系。

[Stanford Encyclopedia of Philosophy 关于庞加莱的讨论](https://plato.stanford.edu/entries/poincare/)

这条思想甚至已经被转化为计算研究。

**Philipona, O'Regan & Nadal, 2003**

[Is There Something Out There? Inferring Space from Sensorimotor Dependencies](https://redwood.berkeley.edu/wp-content/uploads/2020/08/philipona-oregan-nadal-out-there.pdf)

**Laflaquière & Garcia Ortiz, NeurIPS 2019**

[Unsupervised Emergence of Egocentric Spatial Structure from Sensorimotor Prediction](https://proceedings.neurips.cc/paper_files/paper/2019/file/0dd1bc593a91620daecf7723d2235624-Paper.pdf)

**尤其推荐你阅读第二篇。**

他们研究了一个不知道外部空间结构的智能体，如何通过预测感觉运动变化，逐渐获得传感器位置的拓扑关系和度量规律。

这个方向和我们现在讨论的问题非常接近，只是他们关注的是观察者自身所在的空间。

**2. 把上一次的四个哲学方向转化为实验**

| 理论 | 对研究提出的问题 | 可以做的实验 |
|---|---|---|
| [Husserl 现象学](https://plato.stanford.edu/entries/husserl/) | 为什么不同侧面的显现属于同一个对象？ | 给系统看正面相同、侧面不同的物体，逐步增加观察 |
| [Gibson 生态光学](https://monoskop.org/images/1/12/Gibson_James_J_1972_2002_A_Theory_of_Direct_Visual_Perception.pdf) | 视觉变化中有哪些稳定的不变量？ | 固定几何改变纹理，固定纹理改变几何 |
| [Sensorimotor Contingencies](https://pubmed.ncbi.nlm.nih.gov/12239892/) | 知觉是否来自对动作与感觉变化规律的掌握？ | 比较正确动作配对、随机动作配对和无动作信息 |
| [Predictive State Representations](https://papers.nips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf) | 什么信息足以预测未来可能的观察？ | 在不同表示容量下，测试未见观察动作的预测 |

这几种哲学思想可以帮助我们设计不同的学习条件和评价标准。

**3. 一个非常具体的例子**

回到我刚才构造的两个世界 A 和 B。

假设你不知道自己生活在哪一个世界，两个世界的先验概率相等。

你想通过移动观察位置，判断自己所在的世界。

我计算了以下信息量。

| 观察方式 | 关于世界类型的信息 |
|---|---|
| 只看中心图像 | 0 bit |
| 任意多次水平移动 | 0 bit |
| 任意多次垂直移动 | 0 bit |
| 水平和垂直各移动一步 | **0.8 bit** |

为什么会这样？

因为两个世界单独沿任何一个坐标轴看，都有完全相同的统计分布。

只有同时观察两个方向，才可能发现它们之间的关联规律。

$$
I(W;Y_x\mid X)=0
$$

$$
I(W;Y_y\mid X)=0
$$

但是

$$
\boxed{
I(W;Y_x,Y_y\mid X)=0.8\ \mathrm{bit}
}
$$

这里的 $W$ 表示世界的生成规则，$X$ 是中心图像。

**两个单独看都无法回答问题的观察，联合起来却能够发现一条关于世界结构的规律。**

这就是我认为哲学框架可以转化成具体信息论研究的地方。

---

**六、我现在最建议你做的研究**

如果继续推进，我会设计四个递进的实验条件。

所有模型使用相同的自然光场数据。

| 实验 | 模型已知的信息 | 学习目标 |
|---|---|---|
| A | 完全打平的匿名信号 | 压缩与重建 |
| B | 知道哪些像素属于同一幅图像 | 压缩与重建 |
| C | 知道不同视角之间的邻接关系 | 压缩与重建 |
| D | 知道观察者采取了什么动作 | 压缩与未来观测预测 |

前面三个条件可以完全不提供三维坐标、视差、深度、相机投影矩阵或几何损失函数。

我们再逐步测量模型是否获得了视差选择性、深度排序、跨方向预测以及度量几何。

自然数据可以从 [Stanford Lytro Light Field Archive](https://lightfields.stanford.edu/LF2016.html) 和 [Stanford Light Field Archive](https://lightfield.stanford.edu/data/LF/) 开始。使用 [HCI 4D Light Field Benchmark](https://lightfield-analysis.uni-konstanz.de/) 进行有几何真值的独立验证。需要特别控制光场相机解码、校正和视角排列已经引入的先验。

最终可以将整个研究写成一个统一的目标。

$$
\boxed{
\min I(H;C)+
\lambda\mathbb E_{q\sim\pi}
[-\log p(Y_q\mid C,q)]
}
$$

其中

- $H$ 是观察者已经获得的经验。
- $C$ 是观察者建立的内部表示。
- $q$ 是未来可能采取的观察动作。
- $Y_q$ 是这个动作产生的视觉结果。
- $\pi$ 是观察者可能采取的动作分布。
这个目标与 [Predictive Rate-Distortion Theory](https://redwood.berkeley.edu/wp-content/uploads/2018/01/marzen2016predictive.pdf) 有直接的思想联系。

我们需要把它和纯粹的压缩目标进行独立比较。

---

**七、我目前受到的最大启发**

我甚至觉得可以把最初的研究标题稍微修改一下。

**From Natural Light Fields to the Emergence of Visual Space**

**从自然光场到视觉空间的涌现。**

因为现在真正吸引我的已经是三个层次的问题。

**第一，世界为什么具有可以被压缩的视觉结构？**

**第二，为什么这种结构可以被组织成几何？**

**第三，观察者的行为如何决定他最终获得的空间表达？**

这三者分别联系着自然图像统计、信息论和知觉哲学。

还有一篇我非常推荐你回去看的文章，是 Horace Barlow 在 2001 年写的 [Redundancy Reduction Revisited](https://pubmed.ncbi.nlm.nih.gov/11563528/)。

他在回顾自己早期提出的理论时，反思了对于压缩编码和神经元数量经济性的过度强调，同时依然认为冗余是理解知觉与推理的重要线索。

我觉得这恰好是我们现在走到的位置。

**自然光场中的冗余，本身就记录了世界的结构。**

如何消除冗余，是一个编码问题。

如何理解冗余为什么存在，是一个知觉问题。

如何利用这些规律预测自己下一步会看到什么，则可能是空间概念形成的开始。

</details>

### 09　Barlow《Redundancy Reduction Revisited》中英对照

> **用户**　2026-12-13 22:00
> [Redundancy Reduction Revisited](https://pubmed.ncbi.nlm.nih.gov/11563528/)给我中英双语的翻译这篇 '/Users/katz/Downloads/Redundancy reduction revisited.pdf'
>

<details><summary>工作进度 · 5 条</summary>

我会用你下载的 PDF 作为原文，先核对页数和文字提取质量，再按段落做中英对照，保留章节、图注和原文页码，方便你边读边核查。

原文共 13 页，正文没有图表。我会保留第 2 节那些以批评意见为标题的小节，避免读者把它们误认成 Barlow 的结论。原稿的收稿日期印作不存在的“11 月 31 日”，译文会照录并加注。

正文已译到第 4 节。这里我把 “hidden redundancy” 译作“隐性冗余”，把 “manifest redundancy” 译作“显性冗余”，并区分了节省神经元总数、减少同时活跃的神经元和节省神经冲动次数。作者的论证很依赖这几处区别。

正文、致谢和 37 条参考文献的题名都已译完。第 5.2 节把似然称为公式右侧“第二项”，但原式把它列在第一项。我会保留原文措辞，并用独立译注指出位置差异，方便你核对。

中英对照版已排成 20 页，左栏英文、右栏中文，页脚标明对应的原刊页码。我会再逐段检查文本有没有遗漏，并附一个可切换中英对照、仅中文或仅英文的阅读版。

</details>

<details><summary>**Codex · 完整答复**</summary>

已完成 Horace Barlow（2001）的《Redundancy Reduction Revisited》（再论冗余削减）全文翻译。

**PDF 中英对照版**，共 20 页，左栏英文原文，右栏中文译文，保留章节、公式、原刊页码及全部 37 条参考文献。

本机文件 · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/barlow-bilingual/output/pdf/Barlow-2001-bilingual.pdf`

**网页版**，支持切换中英对照、纯中文和纯英文，以及章节跳转。

本机文件 · `/Users/katz/.codex/visualizations/2026/12/13/01a26e67-a452-7742-8bca-2b5597df6f03/barlow-bilingual/output/pdf/Barlow-2001-reading.html`

结合我们之前的讨论，我尤其建议精读以下三节。

- **2.7** 压缩表征不适合大脑
- **3** 为什么冗余依然重要
- **4** 在呈现消息的同时显明其中的冗余
特别是第四节。Barlow 提出了将隐性冗余转化为显性冗余的思想，这可能会改变我们此前关于自然光场、几何涌现和高效编码的研究假设。

</details>

### 10　高级神经元更多，表征还需要简洁吗？

> **用户**　2026-12-13 22:36
> 你帮我理解一下这个文章 我大致浏览了一下 但还是不是很懂 高级神经元远大于感光细胞 说明表征并不一定是简洁的吗
>

<details><summary>**Codex · 完整答复**</summary>

对，你已经抓住了这篇文章最重要的转折点之一。不过 Barlow 的思考比“表征不一定是简洁的”还要更进一步。

**他开始怀疑，节省表征所需要的神经元数量，究竟是不是大脑应该追求的目标。**

我们可以沿着他的思考过程，一步一步理解这篇文章。

**一、Barlow 最初相信什么？**

在 1961 年，Barlow 提出了经典的 Redundancy Reduction Hypothesis（冗余削减假说）。

他的出发点非常自然。

自然世界存在大量冗余。例如：

- 相邻像素的颜色往往相似。
- 连续两帧图像往往相似。
- 左右眼看到的世界高度相关。
- 同一个物体从不同角度观察具有大量重复信息。
既然如此，大脑为什么要重复记录这些信息呢？

一个理想的视觉系统似乎应该不断消除冗余，最终获得一个高度紧凑的内部表示。

```
自然世界
    ↓
大量冗余的感觉输入
    ↓
消除空间冗余
    ↓
消除时间冗余
    ↓
消除更高阶的统计冗余
    ↓
高度紧凑的内部表征
```

这其实和我们之前讨论的 Efficient Coding、自然光场压缩非常接近。

如果沿着这个逻辑推下去，我们很容易认为，视觉系统越往高级走，所需要的表示维度应该越低。

但后来神经科学的发现让他开始怀疑这个观点。

**二、为什么神经元的数量让他产生了怀疑？**

这里有一个细节需要纠正一下。

Barlow 在第 2.6 节直接比较的是视网膜神经节细胞与初级视皮层神经元的数量，并非直接比较感光细胞。

按照他在 2001 年文章中引用的估计：

| 视觉系统 | 数量 |
|---|---|
| 双眼视网膜神经节细胞 | 约 200 万 |
| 初级视皮层 V1 神经元 | 约 10 亿 |
| 数量比例 | 约 500 倍 |

本机原文 · `/Users/katz/Downloads/Redundancy reduction revisited.pdf`

而且 V1 还只是初级视皮层。

这就产生了一个很奇怪的现象。

```
             视网膜
          ● ● ● ● ●
               ↓
             视神经
            ● ● ●
               ↓
               V1
    ● ● ● ● ● ● ● ● ● ● ●
    ● ● ● ● ● ● ● ● ● ● ●
    ● ● ● ● ● ● ● ● ● ● ●
    ● ● ● ● ● ● ● ● ● ● ●
```

如果大脑的主要目标是压缩信息，为什么还要把一个相对低维的输入映射到如此高维的空间中？

而且根据数据处理不等式，对于不引入额外信息来源的处理过程，

$$
I(W;Y)\leq I(W;X)
$$

其中 $W$ 是外部世界，$X$ 是感觉输入，$Y$ 是加工后的神经表征。

处理本身无法凭空创造关于外部世界的信息。

那么，一个拥有更大信息容量的系统，为什么要表达相同甚至更少的信息？

Barlow 意识到，这种扩张本身可能具有重要价值。

当然，神经元数量无法单独决定信息容量，还要考虑发放率、相关性、噪声等因素。Barlow 在文章中也专门讨论了这个问题。

**三、一个简单的例子，理解为什么冗余可能是有用的**

假设世界上只有八种不同的物体。

我们希望设计一个神经系统来表示它们。

**方案 A：最紧凑的编码**

只需要三个二元神经元。

| 物体 | Neuron 1 | Neuron 2 | Neuron 3 |
|---|---|---|---|
| 苹果 | 0 | 0 | 0 |
| 香蕉 | 0 | 0 | 1 |
| 橘子 | 0 | 1 | 0 |
| 西瓜 | 0 | 1 | 1 |
| 猫 | 1 | 0 | 0 |
| 狗 | 1 | 0 | 1 |
| 老虎 | 1 | 1 | 0 |
| 狮子 | 1 | 1 | 1 |

这是非常高效的编码。

$$
\log_2 8=3
$$

对于等概率出现的八个物体，它已经达到了无损定长编码的理论下限。

**方案 B：高度冗余的编码**

我们使用八个神经元，每个神经元负责一个物体。

| 物体 | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 |
|---|---|---|---|---|---|---|---|---|
| 苹果 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 香蕉 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 橘子 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 西瓜 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 猫 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 狗 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 老虎 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 狮子 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

显然，这种 one-hot representation 使用了更多神经元。

但是现在考虑一个对动物非常重要的问题。

**我过去遇到老虎的概率是多少？**

在方案 B 中，我只需要统计 N7 的激活频率。

$$
P(\text{Tiger})=P(N_7=1)
$$

在方案 A 中，我需要统计三个神经元的联合活动。

$$
P(\text{Tiger})=P(N_1=1,N_2=1,N_3=0)
$$

只知道三个神经元各自的平均激活频率，通常无法恢复这个联合概率。

当然，可以额外建立一个检测这种联合活动的神经元。

但你会发现，我们又开始增加神经元了。

**这正是 Barlow 在第 2.7 节试图说明的问题。**

一个适合储存和传输信息的编码，可能给概率估计、学习和决策带来很大的计算困难。

---

**四、所以他究竟反对什么？他还支持 Sparse Coding 吗？**

这一点非常重要。

Barlow 在这篇文章里区分了两种不同的经济性。

|  | Economy of neurons | Economy of impulses |
|---|---|---|
| 中文 | 节省神经元数量 | 节省神经冲动次数 |
| 优化目标 | 使用尽量少的神经元 | 使用尽量少的神经活动 |
| 表征维度 | 较低 | 可以非常高 |
| 神经元同时激活比例 | 往往较高 | 较低 |
| 对应思想 | 紧凑编码 | 稀疏编码 |

回到刚才的例子。

假设八个物体等概率出现。

|  | 紧凑编码 | One-hot 编码 |
|---|---|---|
| 神经元总数 | 3 | 8 |
| 平均激活神经元数 | 1.5 | 1 |
| 平均激活比例 | 50% | 12.5% |
| 联合熵 | 3 bits | 3 bits |
| 单个物体出现频率的估计 | 需要联合统计 | 直接统计 |

这就出现了一件看似矛盾的事情。

**一个表征可以同时是高维的、冗余的、稀疏的，而且在某些计算任务上非常高效。**

所以 Barlow 并没有放弃稀疏表征的思想。他重新思考了稀疏表征为什么有用。

**五、整篇文章最核心的思想其实在第四节**

我认为你应该特别注意他所说的两个概念。

- **Hidden Redundancy，隐性冗余**
- **Manifest Redundancy，显性冗余**
我们再考虑一个例子。

假设一个视觉系统中有两个神经元。

- $N_1$ 表示红色。
- $N_2$ 表示圆形。
现在有两个不同的环境。

| 环境 A | 环境 B |
|---|---|
| 50% 红色圆形 | 50% 红色方形 |
| 50% 蓝色方形 | 50% 蓝色圆形 |

对于这两个环境，都有

$$
P(\text{Red})=0.5
$$

$$
P(\text{Circle})=0.5
$$

如果你只统计这两个神经元各自的活动，根本无法区分这两个世界。

但是它们的联合统计完全不同。

$$
P_A(\text{Red},\text{Circle})=0.5
$$

$$
P_B(\text{Red},\text{Circle})=0
$$

现在我们增加一个神经元。

$$
N_3=N_1\land N_2
$$

它专门检测红色圆形。

于是

$$
P_A(N_3=1)=0.5
$$

$$
P_B(N_3=1)=0
$$

这个神经元没有创造任何新的信息，因为它完全由原来的两个神经元决定。

从信息论上看，

$$
H(N_1,N_2,N_3)=H(N_1,N_2)
$$

但是，原来隐藏在两个神经元联合分布中的统计关系，现在只需要观察一个神经元就可以知道了。

**我们增加了表征的冗余，却降低了获取某种知识的难度。**

这就是 Barlow 后期思想中最让我感兴趣的部分。

他的观点从原来的

> Redundancy Reduction
> 削减冗余

逐渐转向了

> Making hidden redundancy explicit
> 使隐藏的冗余显现出来

**六、这和我们前面讨论的自然光场有什么关系？**

我觉得这里有一个非常深刻的联系。

假设我们拥有一个自然光场

$$
L(x,y,u,v)
$$

其中包含大量不同角度的图像。

Depth 信息在哪里？

它隐藏在不同光线之间的统计关系中。

例如前面我们推导过的

$$
D_sL=zD_xL
$$

在相应的朗伯表面假设下，我们可以通过这些关系恢复深度。

假设一个视觉系统在接收光场之后，额外建立了一张深度图。

$$
L\longrightarrow (L,D)
$$

其中

$$
D=f(L)
$$

由于深度是从原始输入确定性计算出来的，对离散变量而言，

$$
H(L,D)=H(L)
$$

但是显然，表示 $(L,D)$ 使用了更多的存储维度。

从追求最紧凑存储的角度来看，这张额外的深度图是冗余的。

从 Barlow 这篇文章的角度来看，这个额外的表征可能恰恰具有非常重要的意义。

它让原本隐藏在大量光线联合关系中的几何结构，变成了一个可以直接访问的变量。

之后，如果系统需要判断：

- 哪个物体更近？
- 我伸手能否碰到它？
- 这个物体会不会撞到我？
- 相机移动之后它会出现在哪里？
就可以直接使用这个变量。

这里是我基于 Barlow 思想对光场问题的延伸，并非他在原文中讨论过的具体模型。

---

**七、这甚至改变了我对我们之前研究方向的看法**

之前我们提出的问题是：

> 为什么一个追求高效压缩的视觉系统，会自然涌现出三维几何？

读完 Barlow 之后，我觉得还有一个可能更加根本的问题。

> **为什么一个需要理解世界并根据观察作出决策的系统，会把隐藏在视觉信号中的统计依赖关系，显式地表征为几何？**

这两种假说实际上可以产生不同的实验预测。

|  | Compression Hypothesis | Barlow-inspired Hypothesis |
|---|---|---|
| 几何的价值 | 减少表示所需的信息量 | 让隐藏的统计结构易于访问 |
| 优化目标 | 更短的码长 | 更有效的推断与学习 |
| 是否允许增加维度 | 可以，但要考虑编码代价 | 完全允许 |
| 对冗余的态度 | 尽量消除可压缩的冗余 | 使隐性依赖显式化 |
| 几何的评价标准 | Rate-Distortion | 可读出性、预测能力、统计效率 |

这也是为什么我现在觉得，你最初提出的 Light Field 与 3D Gaussian 的关系，还有一层值得研究的含义。

Light Field 中已经包含了一定条件下可以恢复的几何信息。Gaussian、Depth、Surface 等表征，可以将其中某些关系显式化，使它们更容易被后续计算利用。

---

**所以回到你最开始的问题。**

高级视觉区域拥有大量神经元，确实提示我们，大脑未必追求表征维度上的简洁。

但它仍然可能追求另外一种简洁性。

**让一个原本需要非常复杂的计算才能回答的问题，变成一个通过非常简单的操作就能回答的问题。**

我认为这才是这篇文章最值得带走的思想。

</details>

### 11　稀疏编码、显式与隐式表征，到底编码了什么？

> **用户**　2026-12-14 12:53
> 我现在认为光场也许并不是最重要的，3D Gaussian 也可能不是最重要的，它们只是一些表达方式而已。
>
> 我觉得最关键的是里面的原理以及稀疏编码，还有我们是否要显式地编码或者隐式地编码。这些东西，我们到底编码到了什么？
>

<details><summary>工作进度 · 1 条</summary>

我会沿着你最后那句“到底编码了什么”来讲，用同一个例子分清信息被保留、变得容易读出，以及真的被后续计算用到这三件事，再看稀疏性在其中起什么作用。

</details>

<details><summary>**Codex · 完整答复**</summary>

我觉得我们现在终于接近了这个问题最核心的地方。

Light Field、3D Gaussian、NeRF、Point Cloud，甚至我们经常讨论的 Neural Representation，都可以看作不同的编码方式。

如果暂时把这些具体技术全部拿掉，我们面对的是一个更基础的问题：

> **一个智能系统接收到来自外部世界的高维信号之后，为什么要形成内部表征？这个表征究竟应该编码什么？**

我认为这里有几个经常被混在一起、实际上却相当独立的问题。

**一、我们到底编码了什么？**

假设外部世界是 $W$，我们的感官接收到的信号是 $X$，内部表征是 $Z$。

$$
W \longrightarrow X \longrightarrow Z
$$

一般的计算机视觉研究关注如何获得一个好的 $Z$。

但是一个好的 $Z$ 可以有完全不同的含义。

| 编码对象 | 表征的内容 | 典型例子 |
|---|---|---|
| Signal | 我接收到了什么信号 | Pixel、波形 |
| Feature | 信号中存在什么局部结构 | Edge、Gabor filter |
| Statistical dependency | 哪些信号之间存在依赖关系 | Correlation、Disparity |
| Latent cause | 什么潜在因素产生了这些信号 | Depth、Motion、Illumination |
| Object | 哪些变化属于同一个实体 | Object representation |
| Transformation | 世界在某种变化下如何改变 | Translation、Rotation |
| Belief | 关于世界的哪些假设可能成立 | Posterior distribution |
| Affordance | 我可以对这个世界做什么 | 可抓取性、可通行性 |

这些层次之间没有必然的一一对应关系。

一个系统完全可能重建所有它观察到的图像，却不知道其中存在物体。

也可能准确预测物体的运动，却没有显式的三维坐标。

所以我认为，在研究 representation 之前，我们首先需要回答：

**我们希望哪些原本隐藏在观测中的关系，成为表征中可以直接访问的量？**

---

**二、Explicit 和 Implicit 到底有什么区别？**

这是我认为最值得深入的地方。

我们经常说：

- NeRF 是 implicit representation。
- 3D Gaussian 是 explicit representation。
- Depth map 是 explicit geometry。
但从更基础的角度来看，这种分类有些粗糙。

因为**显式与隐式是相对于某个具体变量，以及读取它所需要的计算而言的。**

举一个非常简单的例子。

假设有一个光点，在两个时刻分别位于位置 $x_1$ 和 $x_2$。

我们可以有两种表示。

**Representation A**

$$
Z_A=(x_1,x_2)
$$

**Representation B**

$$
Z_B=(x_1,x_2-x_1)
$$

它们包含完全相同的信息，而且可以无损地相互转换。

但它们显式表达的东西不同。

| 想知道的量 | Representation A | Representation B |
|---|---|---|
| 初始位置 | 直接读取 | 直接读取 |
| 最终位置 | 直接读取 | 需要加法 |
| 位移 | 需要减法 | 直接读取 |
| 信息总量 | 相同 | 相同 |
| 变量数量 | 2 | 2 |

我们没有创造任何新的信息，也没有压缩任何信息。

我们只是改变了**哪些计算已经在表征形成的过程中完成了**。

这让我倾向于这样理解：

> **Representation 是对某些计算结果的保存。**

把一个变量显式编码出来，意味着系统提前完成了某种计算，使后续的使用者无须每次都从原始信号重新推导它。

---

**三、Sparse Coding 在这个框架下到底做了什么？**

我们回到 Olshausen 和 Field 在 1996 年的经典工作。

[Emergence of simple-cell receptive field properties by learning a sparse code for natural images](https://www.nature.com/articles/381607a0)

最经典的 Sparse Coding 可以写成

$$
\mathbf{x}\approx D\boldsymbol{\alpha}
$$

$$
\min_{D,\alpha}
\mathbb E_x\left[
\|x-D\alpha\|_2^2+
\lambda\|\alpha\|_1
\right]
$$

假设字典中的原子经过归一化。

我们通常会说，它学习了一组能够稀疏表示自然图像的 basis。

但我觉得，更值得关注的是这里有**两种性质完全不同的知识**。

**1. Dictionary 编码了世界长期稳定的统计规律**

$$
D=[\phi_1,\phi_2,\ldots,\phi_n]
$$

例如：

- 自然图像中经常出现边缘。
- 相邻像素存在统计依赖。
- 边缘具有方向性。
- 某些局部结构经常重复出现。
这些规律通过长期学习，被储存在字典中。

**2. Sparse coefficients 编码了当前观测中哪些规律出现了**

$$
\alpha=(0,0,1.3,0,0,-0.8,\ldots)
$$

它描述的是当前这个具体样本采用了哪些字典原子，以及采用的强度。

|  | Dictionary $D$ | Coefficients $\alpha$ |
|---|---|---|
| 变化速度 | 慢 | 快 |
| 编码内容 | 跨样本共享的规律 | 当前观测的具体状态 |
| 生物学类比 | 突触连接 | 神经活动 |
| 学习过程 | Learning | Inference |

这个区分非常重要。

因为我们经常只分析神经元的 activation，试图从中发现世界的结构。

**但世界的一部分结构，可能已经被编码在神经元之间的连接关系里。**

这和我们之前做的光场压缩实验有一个非常直接的联系。两个世界产生了完全相同的逐样本码流，而不同的空间关系保存在各自的解码字典中。

所以如果我们只研究 latent code，很可能会遗漏最重要的东西。

---

**四、稀疏性是否意味着我们获得了显式表征？**

我认为这是一个需要特别小心的问题。

答案是：**不一定。**

我们可以构造三种不同的编码。

假设一个物体在两个时刻的位置分别是 $i,j$，每个位置有 100 种可能性。

令 $e_i$ 表示第 $i$ 个位置对应的 one-hot vector。

**编码 A：显式地表示两个位置**

$$
Z_A=(e_i,e_j)
$$

**编码 B：显式地表示初始位置与位移**

$$
Z_B=(e_i,e_{j-i})
$$

为简单起见，假设位置和位移都定义在一个循环空间里。

**编码 C：给每一种位置组合一个神经元**

$$
Z_C=e_{(i,j)}
$$

现在对比它们。

|  | A | B | C |
|---|---|---|---|
| 总神经元数量 | 200 | 200 | 10,000 |
| 活跃神经元数量 | 2 | 2 | 1 |
| 激活比例 | 1% | 1% | 0.01% |
| 信息是否完整 | 是 | 是 | 是 |
| 位移是否可直接线性读出 | 否 | 是 | 是 |
| 是否具有可复用的位移单元 | 否 | 是 | 否 |

其中 C 是最稀疏的。

但它可能也是最不容易泛化的一种表达，因为每一种具体组合都需要单独的单元。

A 和 B 的稀疏性完全相同。

然而 B 已经显式地表达了运动关系，而 A 仍然需要额外计算。

这说明至少存在几个独立的性质：

- Sparsity，稀疏性
- Explicitness，显式程度
- Disentanglement，解耦程度
- Compositionality，组合性
- Generalization，泛化能力
它们之间可能相互促进，但不存在简单的等价关系。

**仅仅让 representation 变得更加 sparse，并不能决定系统最终编码的是位置、运动、物体，还是某种毫无语义的组合。**

---

**五、我觉得 Barlow 真正关心的是 Statistical Dependency**

重新回到他的文章。

Barlow 在 2001 年提出，感觉编码应当使原本隐藏的冗余变得明确、可以识别和利用。[Redundancy Reduction Revisited](https://pubmed.ncbi.nlm.nih.gov/11563528/)

我们可以进一步发展这个思想。

假设有一组感觉变量：

$$
X=(X_1,X_2,\ldots,X_n)
$$

它们之间存在复杂的统计依赖关系。

$$
P(X_1,\ldots,X_n)
\neq
\prod_iP(X_i)
$$

这些依赖从哪里来？

一种可能的原因是，它们受到某些共同的潜在因素影响。

$$
P(X)=\int P(Z)P(X\mid Z)\,dZ
$$

例如：

| 观测中存在的统计依赖 | 可能产生这种依赖的潜在因素 |
|---|---|
| 相邻像素的亮度相关 | 同一个表面 |
| 左右眼中的纹理相关 | 同一个空间位置的物体 |
| 多个像素具有相同运动趋势 | 刚体运动 |
| 整个场景的亮度共同变化 | 光照变化 |
| 多个身体部位协同运动 | 同一个运动主体 |
| 某些事件具有稳定的时间顺序 | 动力学或因果机制 |

那么，视觉系统可以通过学习一个新的变量 $Z$，来解释原本分散在许多观察中的依赖关系。

假设一个物体上的一万个像素都在共同移动。

系统大致有两种表达方式。

**第一种**

记录一万个像素各自的运动。

**第二种**

记录一个物体及其运动，同时记录这些像素与该物体的关系。

第二种表达建立了一个新的变量。

这个变量可能就是我们所说的 Object。

因此，我现在有一个更感兴趣的假设：

> **视觉表征学习的一个核心目标，可能是发现能够解释大量观测变量之间统计依赖的共享潜在因素，并使这些因素可以被单独访问和操作。**

在这个意义上，Edge、Depth、Motion 和 Object 都可能是这一原则在不同层次上的体现。

当然，统计依赖本身无法唯一确定真实的物理原因。这仍然需要额外的约束、跨环境验证以及干预实验。

---

**六、怎样严格地定义一个变量是否被编码了？**

这个问题实际上已经有一些相当有价值的理论工作。

我特别推荐你阅读这篇：

**A Theory of Usable Information Under Computational Constraints**

[Xu et al., ICLR 2020](https://arxiv.org/abs/2002.10689)

我觉得这篇文章非常适合接在 Barlow 后面阅读。

传统 Shannon Information Theory 关注

$$
I(Z;Y)
$$

如果 $Y$ 是深度，$Z$ 是视觉表示，我们可以问 $Z$ 中含有多少关于深度的信息。

但这里存在一个问题。

完整的多视角图像可能已经包含了足够恢复某些深度的信息。

经过一个神经网络之后，

$$
X\longrightarrow Z
$$

根据数据处理不等式，

$$
I(Z;Y)\leq I(X;Y)
$$

那为什么我们还需要深度网络？

因为提取信息需要计算。

这篇文章引入了 Predictive $\mathcal V$-Information。

其核心是限制一个观察者能够使用的计算函数集合 $\mathcal V$。

$$
H_{\mathcal V}(Y\mid Z)
=
\inf_{f\in\mathcal V}
\mathbb E[-\log_2f(Z)(Y)]
$$

进而定义

$$
\boxed{
I_{\mathcal V}(Z\rightarrow Y)
=
H_{\mathcal V}(Y\mid\varnothing)
-
H_{\mathcal V}(Y\mid Z)
}
$$

现在，假设这个观察者只有非常简单的线性计算能力。

完全可能出现

$$
I_{\mathrm{linear}}(Z;Y)
>
I_{\mathrm{linear}}(X;Y)
$$

即使

$$
I(Z;Y)\leq I(X;Y)
$$

依然成立。

这件事情非常有意思。

**神经系统可以在不增加 Shannon 信息量的情况下，增加一个受计算能力限制的观察者所能够利用的信息。**

我认为这给 Barlow 的 hidden redundancy 和 manifest redundancy 提供了一种很有潜力的现代数学解释。

两套理论的定义并不完全相同，但它们之间有非常自然的联系。

---

**七、显式编码究竟应该发生在什么时候？**

我觉得我们还可以提出一个更进一步的问题。

如果某个变量能够从已有表示中计算出来，那么为什么还要显式存储它？

这里可以考虑一个很简单的计算成本模型。

假设系统需要使用某个变量 $Y$，共使用 $N$ 次。

如果隐式表示，每次都需要重新计算：

$$
C_{\mathrm{implicit}}
=
N C_{\mathrm{compute}}
$$

如果显式表示，计算一次并存储，以后直接读取：

$$
C_{\mathrm{explicit}}
=
C_{\mathrm{compute}}
+C_{\mathrm{store}}
+NC_{\mathrm{read}}
$$

那么，当

$$
\boxed{
N(C_{\mathrm{compute}}-C_{\mathrm{read}})
>
C_{\mathrm{compute}}+C_{\mathrm{store}}
}
$$

显式编码就更有优势。

这是一个简化模型，暂时忽略了变量更新、噪声和保持成本。

但是它给出了一个非常直观的研究假设。

**一个变量被使用得越频繁、从原始观测中计算它越困难、它对不同任务越具有共享价值，系统就越有理由将它显式编码。**

例如 depth。

Depth 可以被大量任务共同使用：

- Motion prediction
- Navigation
- Grasping
- Occlusion reasoning
- Object segmentation
- Collision avoidance
- Novel view prediction
那么，即使某种视觉系统完全可以在没有显式 depth map 的情况下预测未来图像，它依然有可能为了跨任务的计算效率而发展出显式的深度表征。

这甚至可能是我们理解高级视觉表征的一个重要方向。

---

**八、如果是我，我现在会怎样重新定义这个研究**

我会暂时放下具体的 Light Field 与 Gaussian，把问题分成以下四层。

**Level 1 — What information is present?**

原始观测中究竟包含哪些信息？

这个问题属于 Information Theory 和 Identifiability。

**Level 2 — What statistical structure is discovered?**

系统通过学习发现了哪些统计规律？

这个问题涉及 Efficient Coding、Sparse Coding 和 Statistical Learning。

**Level 3 — What information becomes explicit?**

哪些原本需要复杂联合计算才能获取的信息，经过表征学习以后能够被简单地读取？

这个问题涉及 Representation Geometry、Usable Information 和 Computational Complexity。

**Level 4 — What information is actually used?**

已经能够从内部表征中读取的变量，是否真的参与了预测、学习与决策？

这个问题需要因果干预。能够训练一个 probe 恢复某个变量，并不能证明原系统实际使用了它。相关方法可以参考 [Amnesic Probing](https://aclanthology.org/2021.tacl-1.10/)。

---

**我现在最感兴趣的一个研究假设**

如果要把我们这几天的讨论凝练成一句话，我会写成：

> **The emergence of explicit representations from implicit statistical dependencies.**
> **显式表征如何从隐含的统计依赖关系中涌现。**
>

这比单纯研究几何从自然光场中涌现具有更广泛的意义。

因为我们可以同时研究：

- Edge 如何从像素之间的统计依赖中涌现。
- Depth 如何从不同观察方向的统计依赖中涌现。
- Motion 如何从时间上的统计依赖中涌现。
- Object 如何从多个特征的共同变化中涌现。
- 物理规律如何从不同事件之间反复出现的关系中涌现。
这些问题或许存在共同的数学结构。

而 Sparse Coding 在这里扮演的角色也需要重新审视。它提供了一种选择性激活和分配表达资源的机制，但它为什么会选择某些具有物理意义的变量，以及这些变量为何要显式存在，仍然需要解释。

**我认为最根本的问题已经从“How do we encode the world?”进一步走向了“Which aspects of the world deserve an explicit representation, and why?”**

世界中的哪些结构值得被单独表征出来？为什么？

这可能才是贯穿我们之前所有讨论的那个问题。

</details>

### 12　LLM 的能力为什么会涌现？

> **用户**　2026-12-16 00:56
> 你认为llm的涌现是因为什么?
>

<details><summary>工作进度 · 2 条</summary>

我会把“模型内部学会了新算法”和“我们突然测到它会做某件事”分开，查一下两边的实验证据，再联系前面讨论的稀疏编码和显式表征，讲讲我的判断。

我查到一个和光场问题很接近的例子。模型只看黑白棋的落子序列，内部却能读出棋盘。更有意思的是，用“我方／对方”来描述棋子，棋盘更容易读出来。这个结果能帮我们区分模型学到了什么，以及它为什么会突然表现出来。

</details>

<details><summary>**Codex · 完整答复**</summary>

我最近越来越倾向于一个观点，**LLM 的涌现，本质上可能与我们之前讨论的自然光场中为什么会涌现出三维几何，是同一个科学问题。**

它们都在问，当一个系统试图更加有效地表达自然界产生的数据时，为什么会自发地发现那些生成数据的隐藏结构？

甚至我觉得，沿着 Barlow 的《Redundancy Reduction Revisited》继续思考，我们可以得到一个相当有意思的理论框架。

**1. 为什么预测下一个 Token 会产生智能？**

假设有这样几个句子。

> John put the apple into the box.
> John moved the box into the kitchen.
> Where is the apple?

模型当然可以通过记忆大量类似的语句完成预测。

但是，如果它在内部形成了一种关于**物体、容器、空间关系、状态变化**的表征，那么它就可以利用同一套机制处理无数类似的问题。

这里有两个不同层次的学习。

- 学习数据之间的统计关系。
- 学习能够产生这些统计关系的共同机制。
第二种方式具有极强的可复用性。

假设自然语言是由某些隐藏变量 $Z$ 产生的。

$$
Z\longrightarrow X_1,X_2,\ldots,X_n
$$

那么预测下一个词可以写成

$$
P(X_{t+1}\mid X_{\leq t})
=
\int
P(X_{t+1}\mid Z,X_{\leq t})
P(Z\mid X_{\leq t})\,dZ
$$

其中 $Z$ 可能包含：

- 当前谈论的对象
- 物理世界的状态
- 说话人的意图
- 某个数学规则
- 一个程序的执行状态
- 当前任务的性质
如果模型能够推断出这些隐藏变量，它就可以同时改善大量不同位置的预测。

**这意味着，虽然训练目标只要求预测下一个 Token，但理解隐藏结构本身就具有预测价值。**

当然，这个公式描述了一种可能的计算方式，并不能证明 Transformer 一定进行了这样的贝叶斯推断。

**2. 一个我认为非常重要的实验**

有一篇论文非常值得你看。

[Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task — ICLR 2023](https://arxiv.org/abs/2210.13382)

研究者训练了一个 GPT 模型，让它学习黑白棋（Othello）的落子序列。

输入大概是这样的。

```
D3 C3 C4 C5 B5 ...
```

模型没有被直接告知：

- 棋盘是二维的
- 哪些位置存在棋子
- 棋子的颜色
- 黑白棋的翻转规则
- 什么是合法落子
它只需要预测下一步。

然而，研究者发现，在模型内部的神经活动中，可以恢复出当前棋盘的状态。进一步干预这些内部表征，还能够按照预期改变模型的落子预测。

这件事情非常有意思。

```
真实世界

    棋盘状态
        ↓
    落子序列
        ↓
    Transformer
        ↓
    内部棋盘表征
        ↓
    下一步预测
```

模型通过观察世界产生的数据，在内部重新构建了某种世界的结构。

更有意思的是后续论文：

[Emergent Linear Representations in World Models of Self-Supervised Sequence Models — 2023](https://arxiv.org/abs/2309.00941)

研究者发现，如果使用「我的棋子／对手的棋子」这个坐标系描述棋盘状态，它可以非常容易地从神经网络中线性读出。此前使用黑棋／白棋的方式则需要更复杂的解码。

这意味着什么？

**模型所发现的表征，可能天然地依赖于观察者的位置以及它需要完成的计算。**

这和你之前关于光场的哲学思考非常接近。

世界可以有很多种等价的描述方式，而系统可能会选择一种对自身预测和行动最方便的描述方式。

---

**3. 那么，为什么这种能力会突然涌现？**

我认为至少有三种机制，需要分别讨论。

**3.1 共享结构随着数据规模增加而变得更加有价值**

考虑两种编码方式。

第一种直接记录每一个观察结果，其描述长度为

$$
L_1=Nl
$$

第二种学习一个共享的生成规则，随后只记录每个样本特有的信息。

$$
L_2=K+N\epsilon
$$

其中：

- $N$ 是样本数量
- $l$ 是直接记录单个样本的成本
- $K$ 是描述共享规则的成本
- $\epsilon$ 是利用规则后剩余的编码成本
当

$$
N>\frac{K}{l-\epsilon}
$$

学习共享规则就变得更加经济。

举一个简单的例子，假设 $K=1000$，$l=10$，$\epsilon=1$。

| 样本数量 | 直接记忆 | 学习规则 |
|---|---|---|
| 10 | **100** | 1010 |
| 50 | **500** | 1050 |
| 100 | **1000** | 1100 |
| 200 | 2000 | **1200** |
| 1000 | 10000 | **2000** |

这里出现了一个临界点。

数据量达到一定规模以后，最经济的表征方式发生了改变。

这就是 Minimum Description Length（MDL，最小描述长度）提供的一种解释。

如果把它应用到 LLM 上，可以提出这样的假设：

> 随着数据规模和模型容量增长，某些抽象概念、语法结构、推理规则逐渐获得足够高的复用价值，从而值得被模型学习。

这是我的理论直觉。这个简单模型并不能直接证明 SGD 一定会找到最短描述，也无法直接预测真实 LLM 的涌现规模。

但它解释了一个非常关键的问题。

**为什么数据量的增加可能改变最优表征的性质？**

**3.2 多个计算结构之间存在相互依赖**

另一种更加接近神经网络内部机制的解释来自 Induction Head。

[In-context Learning and Induction Heads — Olsson et al., 2022](https://arxiv.org/abs/2209.11895)

假设输入是

```
A → B
C → D
E → F
A → ?
```

为了预测 B，模型需要完成一些相互配合的计算。

1. 发现当前的 A 在之前出现过。
2. 找到之前 A 后面的内容。
3. 将对应的 B 传递到当前预测位置。
这些能力单独存在时，可能对最终预测帮助很小。一旦它们能够协同工作，就形成了一种通用的计算方法。

研究者发现，Induction Head 的形成与模型上下文学习能力的快速增长同时发生。在小型模型中，他们还提供了较强的因果证据。

后续的研究进一步验证了这种机制。

[What needs to go right for an induction head? — ICML 2024](https://proceedings.mlr.press/v235/singh24c.html)

研究者通过控制合成数据训练过程中的内部激活，识别出了三个相互作用的子回路，共同促成这种能力的形成。

我认为这里存在一个非常重要的思想。

**神经网络不仅可以学习新的表征，还可以学习操作这些表征的算法。**

前者是 representation，后者是 computation。

当两者能够组合时，就可能产生新的行为能力。

**3.3 我们评价能力的方式也会制造涌现**

还有一部分涌现来自测量方式。

假设解决一道数学题需要连续正确完成 20 个步骤，每一步在此前正确的条件下，成功率均为 $p$。

那么整道题正确的概率是

$$
P_{\text{success}}=p^{20}
$$

| 单步正确率 | 整体正确率 |
|---|---|
| 70% | 0.08% |
| 80% | 1.15% |
| 85% | 3.88% |
| 90% | 12.16% |
| 95% | 35.85% |
| 98% | 66.76% |
| 99% | 81.79% |

底层能力可以一直平稳地增长，最终的任务成功率却呈现出非常明显的突破。

这也是 [Are Emergent Abilities of Large Language Models a Mirage? — NeurIPS 2023](https://arxiv.org/abs/2304.15004) 所讨论的问题。

所以，我认为有些涌现确实对应着内部计算机制的形成，有些则体现了我们观察和评价能力的方式。两者完全可以同时存在。

---

**4. 回到 Barlow，涌现和稀疏编码到底有什么关系？**

这是我个人最感兴趣的部分。

我们之前讨论过，Barlow 后期重新审视了自己的冗余消除理论。他意识到，神经系统的价值很大程度上来自发现和利用自然信号之间的统计依赖关系。[Barlow, 2001](https://pubmed.ncbi.nlm.nih.gov/11563528/)

假设有一个自然信号集合：

$$
X=(x_1,x_2,\ldots,x_n)
$$

这些变量之间存在大量复杂的高阶统计关系。

神经网络通过某种变换

$$
Z=f_\theta(X)
$$

使得这些原本分散在不同观测中的关系，可以被后续神经元更加容易地使用。

例如：

| 原始观测 | 隐藏的统计关系 | 可能涌现的表征 |
|---|---|---|
| 局部像素 | 空间相关性 | 边缘、纹理 |
| 多视角图像 | 跨视角对应关系 | 深度、三维几何 |
| 视频序列 | 时间连续性 | 运动、物体持续性 |
| 棋谱 | 状态转移规律 | 棋盘状态 |
| 自然语言 | 跨句子的语义依赖 | 对象、概念、关系 |
| 大量程序 | 可重复的计算结构 | 算法、执行状态 |

这里可以重新理解你之前问的「显式编码和隐式编码」。

假设模型输入中已经包含了计算某个答案所需要的全部信息，那么经过确定性的神经网络变换，按照数据处理不等式，

$$
I(Z;Y)\leq I(X;Y)
$$

模型内部没有凭空创造关于答案的新信息。

但是，**信息的可用性可以增加。**

例如一道数学题：

$$
127\times 83
$$

与

$$
10541
$$

对于一个掌握乘法规则、计算资源无限的观察者，两者包含关于计算结果的等价信息。

但是对于计算资源有限的观察者，两种表达方式的使用成本完全不同。

这也是 [A Theory of Usable Information Under Computational Constraints — ICLR 2020](https://arxiv.org/abs/2002.10689) 提出的 Predictive $\mathcal V$-Information 所试图形式化的问题。

这让我倾向于把三个概念分开。

| 概念 | 它所回答的问题 |
|---|---|
| Compression | 表达这些信息需要多少资源？ |
| Sparse coding | 表达一次观察需要激活多少个单元？ |
| Explicit representation | 提取某种信息需要多少额外计算？ |

它们相互关联，却可以独立变化。

一个系统完全可能通过增加神经元数量、扩大表征维度、降低单次激活密度，使某些抽象关系变得更加容易访问。

这也解释了为什么高级视觉皮层拥有大量神经元，仍然可能符合有效编码的思想。

**5. 我认为更深层的统一原理是 Predictive Representation**

这里有一个理论，我觉得你尤其值得深入研究。

来自计算力学（Computational Mechanics）的 **Causal States**。

[Shalizi & Crutchfield — Computational Mechanics: Pattern and Prediction, Structure and Simplicity, 2001](https://bactra.org/research/cmppss.pdf)

它的核心思想非常漂亮。

假设我们拥有两段完全不同的历史观测 $h_1,h_2$。

如果它们对所有未来观测给出相同的概率分布，

$$
h_1\sim h_2
\quad\Longleftrightarrow\quad
P(X_{\mathrm{future}}\mid h_1)
=
P(X_{\mathrm{future}}\mid h_2)
$$

那么从预测的角度，它们可以被视为同一个状态。

由此，我们可以直接从观测的统计结构中定义出一个隐藏状态。

$$
Z=\epsilon(h)
$$

这个定义甚至不需要事先告诉系统什么是物体、空间、时间或者语义。

它只要求找出哪些过去的差异会对未来产生影响。

**放到我们之前讨论的光场问题中**

假设存在一个场景，我们从不同的位置观察它。

$$
X_i=\mathcal R(S,v_i)
$$

其中 $S$ 是场景，$v_i$ 是观察位置。

如果希望根据已经观察到的内容，预测任意新的观察位置所能看到的内容，那么系统需要寻找一种表征 $Z$，使得

$$
P(X_{\mathrm{new}}\mid X_{1:n},v_{1:n},v_{\mathrm{new}})
\approx
P(X_{\mathrm{new}}\mid Z,v_{\mathrm{new}})
$$

在适当的自然场景统计和成像条件下，三维几何可能就是一种非常有效的 $Z$。

**放到 LLM 中**

$$
P(X_{\mathrm{future}}\mid X_{\mathrm{past}})
\approx
P(X_{\mathrm{future}}\mid Z)
$$

语义、对象、关系、规则、程序状态，都可能成为这样的 $Z$。

两者拥有几乎相同的数学结构。

当然，预测充分性并不能保证唯一地恢复物理世界。不同的内部结构可能具有完全相同的预测能力。

这恰恰是一个值得研究的问题。

---

**6. 我现在对涌现的理解**

我会尝试将整个过程概括为：

$$
\boxed{
\begin{aligned}
&\text{自然世界的生成规律}\\
&\downarrow\\
&\text{观测数据中的统计依赖}\\
&\downarrow\\
&\text{有限资源下的预测与编码}\\
&\downarrow\\
&\text{可复用的内部表征}\\
&\downarrow\\
&\text{操作这些表征的计算机制}\\
&\downarrow\\
&\text{新的可观察能力}
\end{aligned}
}
$$

规模在这里提供了更多数据、更大的表征容量和更多学习复杂计算结构的机会。数据分布、网络结构以及优化过程共同决定最终会涌现出什么。

例如，DeepMind 的研究就发现，训练数据中类别的长尾分布、局部聚集以及含义随上下文变化等性质，都会显著影响 Transformer 是否形成上下文学习能力。[Chan et al., NeurIPS 2022](https://arxiv.org/abs/2205.05055)

这也是为什么我认为，仅仅研究 Scaling Law 还不足以解释智能。

---

**7. 对你目前研究方向的一点想法**

我觉得你可以考虑一个比研究 Light Field、3D Gaussian 或者 Sparse Coding 本身更加基础的问题。

**Under what conditions does efficient prediction lead to the emergence of structured representations?**

**在什么条件下，高效预测会导致结构化表征的自发涌现？**

可以进一步拆分成三个科研问题。

1. **What emerges?**
哪些隐藏变量会从自然数据的统计结构中涌现出来？
2. **Why does it emerge?**
哪些统计性质、资源约束和学习目标，使这些变量成为有价值的表征？
3. **When does it become explicit?**
一个原本隐含于观测数据中的结构，在什么条件下会变得可以被简单的神经计算直接读取和使用？
我甚至认为第三个问题尤其有价值。

因为真实世界的几何本来就隐含在多视角图像之中，棋盘本来就隐含在棋谱之中，数学结果本来就隐含在数学表达式之中。

**涌现最值得研究的地方，也许就在于信息从隐含存在到可以直接参与计算的转变。**

如果沿着这个方向发展，光场会成为一个非常好的实验系统。相比于自然语言，它拥有更加明确的物理生成过程、可控制的统计分布，以及可以定量验证的隐藏结构。

我们甚至可以利用光场来研究一个更加普遍的智能原理：

**一个从来没有被告知世界是什么的系统，仅仅通过学习如何预测自己的下一次观察，能够在多大程度上发现世界的结构？**

</details>
