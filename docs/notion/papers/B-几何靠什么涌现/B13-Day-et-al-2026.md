# B13｜Day et al. 2026｜Three-Dimensional Object Perception Can Emerge From Predictive Learning｜三维物体感知可由预测学习涌现

> Notion 原页：https://www.notion.so/43a51f3253a98136975adff374364272

> 🧭 **核心问题**：婴儿在没有任何类别标签、像素分割标注或激光雷达深度监督的情况下，仅凭视觉输入流与自身运动（传出副本），能否通过「预测下一帧视觉输入」这一目标，同时涌现出单图物体分割、深度感知与 3D 物体定位能力？核心知识理论中的刚体性等先验在此过程中究竟扮演何种角色？
> *Core Question*: Under infant-like constraints—using only visual sequences and self-motion (efference copies) without labels, masks, or depth supervision—can predictive learning jointly give rise to single-image object segmentation, depth perception, and 3D object localization, and what role do core-knowledge principles such as rigidity play?
>

### 基本信息

- **英文标题**：Three-Dimensional Object Perception Can Emerge From Predictive Learning（arXiv 预印本原题：*Learning 3D object-centric representation through prediction*）
- **中文标题**：三维物体感知可由预测学习涌现
- **作者**：John Day, Tushar Arora, Jirui Liu, Li Erran Li, Ming Bo Cai（University of Tokyo IRCN / Boston University / University of Miami / Tsinghua University / AWS AI）
- **年份**：2026（正式发表 2026 年 6–7 月；预印本 2024 年 3 月）
- **会议或期刊**：*Developmental Science*（Vol. 29, Issue 4, 2026）
- **发表状态**：**已正式发表**（Developmental Science 2026）；⚠️ **核验说明**：正式发表于 *Developmental Science* 2026，本解读核验依据为作者公开的 `arXiv:2403.03730` 预印本 21 页全文 + PubMed 正式摘要，正式期刊排版页码或细节可能略有修订。
- **DOI / arXiv / PMID**：`DOI: 10.1111/desc.70218` ｜ `PMID: 42237862` ｜ `arXiv:2403.03730`
- **原文链接**：[Wiley / Developmental Science](https://doi.org/10.1111/desc.70218) ｜ [PubMed](https://pubmed.ncbi.nlm.nih.gov/42237862/) ｜ [arXiv 预印本](https://arxiv.org/abs/2403.03730)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF（`arXiv:2403.03730` 预印本 21 页全文及全部补充材料 + PubMed 2026 正式摘要）生成；含双语精读 PDF 与预印本原文 PDF。
> 📎 *pdf: `B13-day-2026-3d-object-perception-predictive-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `B13-day-2026-3d-object-perception-predictive.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Abstract, Sec. 1, preprint pp. 1–2; PubMed 2026)*

婴儿在出生后最初几个月内，无需物体类别标签、像素级分割标注或外部深度传感器，就能发展出三维深度感知与物体分割能力。发育心理学的核心知识理论（Spelke, 1990）认为，婴儿借助内聚性（cohesion）、连续性（continuity）、刚体性（rigidity）与接触（contact）等物理原则来推断物体，但仅靠婴儿行为实验很难检验这些原则在计算上是否**充分**，以及驱动学习的教学信号究竟从何而来。本文提出核心假说：**「物体」这一心智构造之所以涌现，是为了高效地预测未来视觉输入**。如果物体以刚体方式整体运动，大脑只需追踪少量整体运动参数而非成千上万个独立像素，就能大幅压缩下一帧预测误差。作者由此设计了受婴儿生态约束的深度网络 OPPLE（Object Perception by Predictive LEarning），检验仅靠视觉图像序列与自身运动（运动传出副本），能否无监督地同时学出单图物体分割、深度感知与 3D 定位。

Within the first months of life, human infants acquire 3D depth perception and object segmentation without category labels, pixel masks, or lidar depth. Core knowledge theory (Spelke, 1990) proposes that infants rely on principles such as cohesion, continuity, rigidity, and contact, yet behavioral studies alone cannot test whether these principles are computationally sufficient or what learning signal drives acquisition. The authors hypothesize that *the mental construct of discrete objects emerges to serve efficient prediction of future visual input*: if an object moves rigidly, predicting all its surface pixels reduces to tracking a handful of object-level motion parameters. To test this, they build OPPLE (Object Perception by Predictive LEarning), trained under infant-like constraints using only image sequences and observer self-motion (efference copies) to jointly learn single-image object segmentation, depth estimation, and 3D localization.

#### 02. 核心方法 / Method *(Sec. 2, Fig. 1, Supp. Sec. 2 & 4, preprint pp. 2–5, Supp pp. 5–9)*

OPPLE 包含三个联合训练的子网络，测试时仅需**单张图像**即可推断：（1）**深度感知网络** $h_{\theta_{\text{depth}}}$（标准 U-Net）从 $I^{(t)}$ 估计像素深度 $\hat{D}^{(t)}$；（2）**物体提取网络** $f_{\theta_{\text{obj}}}$（含 ASPP 的改进 U-Net + LSTM）从单帧顺序输出至多 $K$ 个物体的表征向量 $z_k$（含 10 维身份码）、3D 位置 $\hat{x}_k$、偏航角概率分布 $p_{\phi_k}$，再经解码器竞争生成像素级概率分割图 $\pi_{1:K+1}$；（3）**基于物体的想象网络** $g_{\theta_{\text{imag}}}$（改进 U-Net），在给定物体分割图像、对数深度与自身/物体运动后，隐式预测下一帧无法由几何扭曲覆盖的区域（如去遮挡暴露的新背景）。训练使用三帧序列 $I^{(t-1:t+1)}$ 与已知自身运动 $(v_{\text{obs}}, \omega_{\text{obs}})$ 及相机内参，通过 10 维身份码的 RBF 距离做**跨帧软匹配**（$r_{kl}$）估计物体速度与角速度，再经刚体光流扭曲预测 $I'_{\text{Warp}}$ 与想象预测 $I'_{\text{Imag}}$ 按覆盖权重 $W_{\text{Warp}}$ 融合得到最终预测 $I'^{(t+1)}$，端到端最小化图像预测 MSE 及四项自一致性与防坍缩正则（$\lambda = 1.0$）。

OPPLE comprises three jointly trained networks that operate on *single images* at test time: (1) a U-Net *Depth Perception Network* $h_{\theta_{\text{depth}}}$; (2) a modified U-Net with ASPP and an LSTM *Object Extraction Network* $f_{\theta_{\text{obj}}}$ sequentially outputting up to $K$ object codes $z_k$ (including a 10-D identity code), 3D locations $\hat{x}_k$, yaw pose distributions $p_{\phi_k}$, and softmax segmentation maps $\pi_{1:K+1}$; and (3) an *Object-based Imagination Network* $g_{\theta_{\text{imag}}}$ predicting RGB, depth, and occupancy for disoccluded regions. During training on triplets $I^{(t-1:t+1)}$ with known egomotion and camera intrinsics, objects across $t-1$ and $t$ are linked via *RBF soft-matching* ($r_{kl}$) on their 10-D identity codes to estimate object velocities without fixed slot ordering. Rigid-body optical-flow warping $I'_{\text{Warp}}$ is blended with $I'_{\text{Imag}}$ via coverage weights $W_{\text{Warp}}$ (Eq. 3), optimized end-to-end with next-frame MSE plus four consistency and anti-collapse regularizers ($\lambda = 1.0$, Eq. 4).

#### 03. 关键证据 / Key Evidence *(Sec. 3.1–3.3, Table 3, Fig. 2–3, Supp. Fig. S1–S4, preprint pp. 5–7, Supp pp. 1–4)*

在 Unity 构建的复杂表面纹理 3D 房间数据集（90k 场景、275k 有效三元组，128×128 分辨率，3 物体，4000 张测试图）上，OPPLE 同步涌现出三项单图感知能力：其一，**物体分割大幅领先既有无监督 OCRL 基线（Table 3）**，OPPLE 达到 **ARI-fg =** $0.58 \pm 0.07$**、IoU =** $0.45 \pm 0.02$（6 种子），显著超越 MONet-bigger（0.36 / 0.20）、Slot-Attention（0.28 / 0.27）、Slot-Attention-128（0.34 / 0.38）、SLATE（0.30 / 0.20）、AMD（0.19 / 0.02）以及测试时还需视频输入的 3D 模型 O3V（0.37 / 0.22）；消融光流扭曲模块会使分割暴跌至 0.23 / 0.23，移除正则项（$\lambda=0$）降至 0.50 / 0.40。其二，**单图深度感知与 3D 定位（Fig. 3）**：深度估计与真值相关性达 $r = 0.92$（在环绕平移运动视差更强的 GQN/ROOMS 上达 $r = 0.99$，Supp. Fig. S4）；3D 定位极角相关性 $r = 0.86$、距离相关性 $r = 0.51$。PubMed 正式摘要补充指出，模型内部物体表征反映了物体形状与纹理。

On a custom Unity 3D room dataset with complex textures (90k scenes, 275k triplets at 128×128, 3 objects, 4000 test images), OPPLE jointly acquires all three single-image perceptual abilities: (1) *Object segmentation outperforms prior unsupervised OCRL baselines (Table 3)*, achieving *ARI-fg =* $0.58 \pm 0.07$ and *IoU =* $0.45 \pm 0.02$ (6 seeds), beating MONet-bigger (0.36 / 0.20), Slot-Attention (0.28 / 0.27), Slot-Attention-128 (0.34 / 0.38), SLATE (0.30 / 0.20), AMD (0.19 / 0.02), and video-dependent O3V (0.37 / 0.22); ablating warping collapses performance to 0.23 / 0.23, and setting $\lambda=0$ drops it to 0.50 / 0.40. (2) *Single-image depth and 3D localization (Fig. 3)*: depth correlates with ground truth at $r = 0.92$ (and $r = 0.99$ excluding sky on GQN/ROOMS, Supp. Fig. S4), while 3D localization achieves $r = 0.86$ for viewing angle and $r = 0.51$ for distance. The published 2026 abstract further notes that internal object representations reflect shapes and textures.

#### 04. 进一步发现 / Further Findings *(Sec. 3.4, Sec. 4, Supp. Sec. 5–6, preprint pp. 7–8, Supp pp. 9–11)*

最关键的理论消融在于**放松硬编码物理方程（Sec. 3.4, Supp. Sec. 5）**：当作者用联合训练的残差神经网络（3 层 16 单元 FC + 两个 [64,64,32,4] CNN）取代解析的「自身运动表观位移方程」与「刚体像素运动方程」后，出现了清晰的**功能解离**——**2D 物体分割完全保留**（ARI-fg = 0.58，IoU = 0.44），而**深度感知与 3D 定位显著退化**（全局深度相关从 0.92 跌至 $r = 0.33$；全物体极角降至 $r = 0.62$、距离降至 $r = -0.01$，仅在 IoU $> 0.5$ 的物体上保留极角 $r = 0.79$、距离 $r = 0.48$）。此外，在含重力与 3D 欧拉旋转的 **MOVi-E**（3 物体）上（Supp. Sec. 6），分割降至 ARI-fg = 0.38、IoU = 0.44，因重力下同步下落使不同物体速度相近而被合并进同一掩码。这印证：在测试环境中，内聚性、连续性与刚体性（无需接触原则）足以支撑 3D 物体感知涌现，而刚体先验对 3D 几何校准至关重要。

Replacing the analytical equations for egomotion-induced apparent motion and rigid-body pixel motion with jointly learned residual networks (Sec. 3.4, Supp. Sec. 5) produces a sharp *functional dissociation*: *2D object segmentation is preserved* (ARI-fg = 0.58, IoU = 0.44), whereas *depth (*$r = 0.33$*) and 3D localization degrade substantially* (overall angle $r = 0.62$, distance $r = -0.01$; for IoU $> 0.5$ objects, angle $r = 0.79$, distance $r = 0.48$). On 3-object *MOVi-E* with gravity and 3D Euler rotations (Supp. Sec. 6), segmentation drops to ARI-fg = 0.38 / IoU = 0.44 because synchronized gravitational fall causes distinct objects to share velocities and merge into one mask. Thus cohesion, continuity, and rigidity (without contact) suffice in the tested regime, with rigidity playing a pivotal role in 3D metric calibration.

#### 05. 假设与局限 / Assumptions and Limitations *(Sec. 2.1, 2.3, 3.2, 4, Supp. Sec. 4–6, preprint pp. 2–8, Supp pp. 6–11)*

第一，即使在放松版中，模型仍假设已知相机内参（焦距 $f$）、精确连续自身运动 $(v_{\text{obs}}, \omega_{\text{obs}})$、物体匀速惯性运动与单槽位单速度，并依赖四项人工正则。第二，主数据集物体仅在水平面匀速平移和偏航旋转（无垂直运动故缺乏高度教学信号，p. 6），且排除物体间或与相机碰撞的三元组（Supp. p. 6）。第三，实验限于最多 $K=3$ 个物体槽位，未在真实自然视频上测试，也未直接定量拟合婴儿行为数据。

First, even the relaxed variant assumes known camera intrinsics, exact continuous egomotion, constant-velocity inertia, one velocity per slot, and four hand-crafted regularizers. Second, main-dataset objects move only horizontally at constant speeds (no vertical teaching signal, p. 6) and collision triplets are excluded (Supp. p. 6). Third, experiments cap slots at $K=3$ without real-world video evaluation or direct quantitative fitting to infant behavioral data.

#### 06. 延伸解读 / Research Commentary *(Synthesis & Research Connection)*

OPPLE 为「关系何时成为表征」提供了清晰例证：下一帧像素 MSE 从未标注「物体」，但当系统必须用低维物体级运动参数解释高维像素光流时，「物体掩码」「深度」与「3D 坐标」作为最小化预测误差的必要潜变量被迫涌现。更关键的是 Sec. 3.4 的解离：去掉刚体运动方程后，2D 分割依然保留（ARI-fg = 0.58），但 3D 深度与距离几乎崩溃——这与 B02（Laflaquière 2019）和可辨识性理论（G06/G10）形成精准呼应：纯像素预测足以诱发分组/拓扑表征，但 3D 度量几何的稳定涌现需要足够强的变换群约束（刚体性与自身运动视差）。

OPPLE vividly illustrates how relations crystallize into representations: pixel MSE never labels 'objects,' yet explaining dense pixel flow via low-dimensional object-level motion forces masks, depth, and 3D coordinates to emerge. Crucially, the Sec. 3.4 dissociation—preserving 2D segmentation while collapsing 3D depth/distance when rigidity is relaxed—mirrors B02 (Laflaquière 2019) and identifiability theory (G06/G10): pure pixel prediction yields grouping/topology, whereas metric 3D geometry demands strong transformation-group constraints.

</details>

---

### 一句话结论

本文提出无监督预测模型 OPPLE，仅利用三帧图像序列与自身运动，通过光流扭曲与想象双路径预测下一帧，在复杂纹理虚拟环境中同步涌现单图物体分割（ARI-fg=0.58）、深度估计（$r=0.92$）与 3D 定位；放松刚体运动假设会损伤深度与 3D 定位，但保留 2D 分割。

### 这篇论文在回答什么问题

发育心理学长期围绕两个问题争论：其一，人类婴儿如何在没有类别标签、像素掩码和激光雷达深度的前提下，在出生后最初几个月就获得 3D 深度感知、物体分割与 3D 定位？其二，Spelke 核心知识理论提出的内聚性（cohesion）、连续性（continuity）、刚体性（rigidity）与接触（contact）原则，在计算上究竟哪几条是**充分**的，又由什么学习信号驱动？

现有计算机视觉中的无监督物体中心表征学习（OCRL，如 MONet、Slot-Attention、SLATE、O3V、SAVi++）要么只在纯色/简单纹理场景有效、无法处理复杂表面纹理，要么依赖外部光流/深度监督或测试时必须输入视频（Table 1–2，p. 2）。本文检验一个统一假说：**「物体」是大脑为高效预测未来视觉输入而演化出的潜变量构造**，仅用「视觉序列 + 自身运动（传出副本）」的预测学习即可同步涌现上述三种单图感知能力。

### 核心想法与数学方法

#### 1. 三网络单图推断架构（Sec. 2.1–2.2, Fig. 1, pp. 2–4）

测试时仅输入单张图像 $I^{(t)} \in \mathbb{R}^{w\times h\times 3}$：

- **深度感知网络** $h_{\theta_{\text{depth}}}$（标准 U-Net）：推断像素深度图 $\hat{D}^{(t)} = h_{\theta_{\text{depth}}}(I^{(t)})$（式 2）。
- **物体提取网络** $f_{\theta_{\text{obj}}}$（编码器含 ASPP 扩展感受野 + LSTM + 1 层 FC + 共享解码器）：输出至多 $K$ 个物体的表征向量 $z^{(t)}_k$（含 10 维身份码）、3D 坐标 $\hat{x}^{(t)}_k$、离散化 $b$ 桶偏航角概率分布 $p^{(t)}_{\phi_k} \in \mathbb{R}^b$，以及经 softmax 竞争得到的像素级概率分割图 $\pi^{(t)}_{1:K+1}$（含背景类 $K+1$，式 1）。
- **基于物体的想象网络** $g_{\theta_{\text{imag}}}$（改进 U-Net）：将 $I^{(t)} \odot \pi^{(t)}_k$、$\log(D^{(t)}) \odot \pi^{(t)}_k$ 与自身及物体运动速度拼接，隐式预测下一帧各物体的 RGB、深度与占位概率（用于补全去遮挡等无法由当前帧扭曲预测的区域）。
#### 2. 跨帧软匹配与贝叶斯运动估计（Sec. 2.3, Supp. Sec. 4.1, pp. 3–4, Supp pp. 6–7）

由于 LSTM 在相邻帧输出物体的槽位顺序不固定，作者计算第 $t$ 帧物体 $k$ 与第 $t-1$ 帧所有候选物体 $l$ 在 10 维身份码上的 RBF 相似度并归一化为软匹配权重 $r_{kl}$。先用相机自身运动 $(v^{(t-1)}_{\text{obs}}, \omega^{(t-1)}_{\text{obs}})$ 补偿表观位移 $\hat{x}^{t-1\to t}_l = M_{-\omega^{(t-1)}_{\text{obs}}}(\hat{x}^{(t-1)}_l - v^{(t-1)}_{\text{obs}})$，再按 $r_{kl}$ 加权得到物体平动速度 $\hat{v}^{(t)}_k$；角速度 $\omega^{(t)}_k$ 则通过偏航角分布卷积似然与偏向慢旋转的 von Mises 先验求后验，并用群体向量码（population vector code）取点估计。

#### 3. 刚体 3D 光流扭曲与双路径融合（Sec. 2.3, Supp. Sec. 4.2–4.3, pp. 4–5, Supp pp. 7–9）

由深度 $\hat{D}^{(t)}(i,j)$ 与相机焦距 $f$ 反投影得到像素 3D 坐标 $\hat{m}^{(t)}_{(i,j)}$。在刚体惯性假设下，若该像素属于物体 $k$，其在 $t+1$ 帧的预测 3D 坐标为：

$$
m'^{(t+1)}_{k,(i,j)} = M_{-\omega^{(t)}_{\text{obs}}}\Big[M_{\hat{\omega}^{(t)}_k}\big(\hat{m}^{(t)}_{(i,j)} - \hat{x}^{(t)}_k\big) + \hat{x}^{(t)}_k + \hat{v}^{(t)}_k - v^{(t)}_{\text{obs}}\Big]
$$

投影回像素平面 $(i'^{(t+1)}_k, j'^{(t+1)}_k)$ 后，以权重 $w_k(i,j,p,q) = \pi^{(t)}_{kij} \cdot e^{-\beta D'^{(t+1)}_k(i,j)} \cdot \max(1-|i'^{(t+1)}_k-p|,0)\max(1-|j'^{(t+1)}_k-q|,0)$ 双线性溅射（其中 $e^{-\beta D'}$ 软近似近处物体遮挡远处物体），合成扭曲预测 $I'^{(t+1)}_{\text{Warp}}$。最终预测按落点覆盖权重 $W_{\text{Warp}}$ 与想象分支融合（式 3）：

$$
I'^{(t+1)} = I'^{(t+1)}_{\text{Warp}} \odot W_{\text{Warp}} + I'^{(t+1)}_{\text{Imag}} \odot (1 - W_{\text{Warp}})
$$

#### 4. 总训练目标（Eq. 4, p. 5）

所有子网络端到端联合优化（$\lambda = 1.0$）：

$$
L = L_{\text{image}} + \lambda\big(L_{\text{location}} + L_{\text{pose}} + L_{\text{center}} + L_{\text{collapse}}\big)
$$

其中 $L_{\text{image}} = \mathrm{MSE}(I'^{(t+1)}, I^{(t+1)})$ 为主教学信号；$L_{\text{location}}$ 与 $L_{\text{pose}}$（JS 散度）约束由 $t-1,t$ 预测的 $t+1$ 空间状态与由 $t+1$ 单帧推断的状态自一致；$L_{\text{center}} = \sum_k \|\hat{x}_k - \sum_{i,j}\hat{m}_{i,j}\pi_{kij}\|_2^2$ 约束物体中心靠近其像素质心；$L_{\text{collapse}} = -\min(\delta, \|\hat{x}_k - \hat{x}_{k,\text{batchshuffle}}\|_1)$ 防止跨场景坐标坍缩到常数。

### 实验设计与关键结果

#### 1. 数据集与训练配置（Sec. 2.4, Supp. Sec. 3, p. 5, Supp pp. 5–6）

- **主数据集（自定义复杂纹理 Unity 房间）**：90° FOV 虚拟相机水平小步平移与偏航，房间与 3 个随机形状/尺寸物体均贴复杂多样纹理（弥补 CLEVR/GQN 纯色局限），每场景渲染 7 帧，剔除碰撞后得 90k 场景、275k 有效三元组（$512\times 512$ 下采样至 $128\times 128$），测试集 4000 张单图。Adam（$\mathrm{lr}=3\times 10^{-4}$，batch=20，55 epochs，RTX 6000 约 8 天）。
- **附加评测集**：GQN/ROOMS（环绕轨道相机）与 MOVi-E（3 物体，含重力与 3D 欧拉角旋转）。
#### 2. 复杂纹理物体分割对比与消融（Table 3, Fig. 2, p. 6）

| 模型 | ARI-fg | IoU | 备注 |
|---|---|---|---|
| MONet-bigger | 0.36 | 0.20 | 依赖颜色聚块，复杂纹理失效（原版 0.27 / 0.12） |
| Slot-Attention | $0.28 \pm 0.12$ (4) | $0.27 \pm 0.08$ (4) | 易将背景相似纹理块误聚为物体 |
| Slot-Attention-128 | 0.34 | 0.38 | 增宽至 128 维训练 15 天 |
| SLATE | 0.30 | 0.20 | 偏向分割背景色块而忽略前景物体 |
| AMD | 0.19 | 0.02 | 仅预测 2D 单向量，受相机旋转边界光流主导 |
| O3V | $0.37 \pm 0.01$ (3) | $0.22 \pm 0.10$ (3) | 测试时需多帧视频输入，深度模糊（Supp. Fig. S8） |
| **OPPLE（完整版）** | $0.58 \pm 0.07$ **(6)** | $0.45 \pm 0.02$ **(6)** | **仅需单图推断，全面领先** |
| OPPLE（无扭曲模块） | 0.23 | 0.23 | 证明几何光流扭曲是分割涌现的核心驱动 |
| OPPLE（无正则 $\lambda=0$） | 0.50 | 0.40 | 自一致性与防坍缩正则明显增益 |
| OPPLE（放松刚体与表观运动） | 0.58 | 0.44 | **2D 分割几乎无损！** |

#### 3. 单图深度感知与 3D 定位（Sec. 3.2–3.3, Fig. 3, Supp. Sec. 1.3, pp. 6–7, Supp p. 3）

- **深度感知**：复杂纹理主集上单图推断深度与真值相关 $r = 0.92$（物体深度略向后方墙面偏移，且训练时网络先学背景全局深度再学前景物体深度）；在相机沿圆环平行于成像平面运动（视差更强）的 GQN/ROOMS 上深度相关高达 $r = 0.99$（不含天空，Supp. Fig. S4），同时物体分割达 ARI-fg = 0.37、IoU = 0.34。
- **3D 物体定位**：极角（视角）相关 $r = 0.86$，距离相关 $r = 0.51$；近处、较大物体因光流信号更强，分割 IoU 与 3D 定位均更准确（Fig. 3D）。
#### 4. 放松刚体运动与表观运动假设的解离（Sec. 3.4, Supp. Sec. 5, p. 7, Supp pp. 9–10）

用 3 层 16 单元残差 FC 替代自身运动表观位移方程、用两个 `[64,64,32,4]` 残差 CNN 分别替代物体与背景的刚体像素运动方程后：

- **2D 物体分割几乎不变**：ARI-fg = 0.58，IoU = 0.44；
- **深度与 3D 定位明显退化**：全局深度相关骤降至 $r = 0.33$（主要无法准确学习背景深度）；全物体极角降至 $r = 0.62$、距离降至 $r = -0.01$（筛选分割良好 IoU $> 0.5$ 的物体后，极角 $r = 0.79$、距离 $r = 0.48$，Fig. S6）。
#### 5. MOVi-E 重力场景局限（Supp. Sec. 6, Supp pp. 10–11）

扩展至 3D 欧拉角（正余弦预测旋转矩阵）并在 3 物体 MOVi-E 上测试，得 ARI-fg = 0.38、IoU = 0.44。原因在于重力作用下多物体同步下落、运动速度相近，基于运动一致性划分物体的机制容易将它们并入同一掩码。

### 假设与局限性

1. **相机内参、自身运动与惯性假设**：即使放松版仍假设已知精确相机焦距 $f$ 与连续自身运动 $(v_{\text{obs}}, \omega_{\text{obs}})$，且假定物体在三帧内匀速惯性运动、每个槽位只有一个刚体速度，并依赖 4 项人工正则。
2. **运动维度与碰撞剔除**：主数据集物体无垂直运动（导致网络无高度教学信号，p. 6），训练刻意过滤掉了物体间或与相机碰撞的三元组（Supp. p. 6），因此尚未检验「接触原则」在碰撞场景中的必要性。
3. **槽位容量与真实场景鸿沟**：实验仅设最大槽位数 $K=3$，尚未在真实自然视频或高复杂度多物体遮挡场景验证；同时本解读核验依据为 21 页预印本与 PubMed 2026 正式摘要，正式期刊排版版（*Developmental Science* 29(4)）在形状/纹理表征分析与行文组织上可能略有扩充。
### 和我的研究有什么关系

- **对「When Does a Relation Become a Representation?」的直接机制拆解**：OPPLE 展示了「关系 → 表征」的极佳例子——像素之间的协同运动关系（所有属于同一刚体的像素共享同一组 6-DoF 运动参数）在下一帧预测误差的压力下，被迫凝结为显式的物体掩码 $\pi_k$、深度图 $\hat{D}$ 和 3D 坐标 $\hat{x}_k$。没有光流扭曲这一利用协同运动关系的瓶颈，分割直接从 0.58 跌至 0.23。
- **与 B02（Laflaquière 2019 自身运动与空间结构）及可辨识性理论（G06/G10）的惊人呼应**：Laflaquière (2019) 证明仅靠静态自身运动预测只能涌现 2D 拓扑，必须叠加环境刚体平移才能涌现欧氏度量。B13 的 Sec. 3.4 消融在 3D 物体场景中复现了完全同构的层级分化：**放松刚体运动方程后，2D 分割（拓扑/分组）毫发无损（0.58），但 3D 深度与距离（连续度量几何）瞬间退化（**$0.92 \to 0.33$**，**$0.51 \to -0.01$**）**！这说明「分组关系」只需较弱的预测一致性即可辨识，而「3D 度量表征」高度依赖刚体变换群约束。
- **与 A01、A18、C11–C13 及讨论 01 第 13 节（纯视觉像素预测与运动复用）的对照**：A01 与 C11–C13（如极坐标预测）是在无物体槽位的像素/滤波层面上做局部相位/运动复用；B13 则走到了**对象级运动复用**——用同一个物体级运动算子 $(\hat{v}_k, \hat{\omega}_k)$ 复用到该物体掩码内的所有像素上。两者对比清晰地标出了从「局部纹理运动预测」跃迁到「3D 对象中心世界模型」所需付出的结构先验代价（槽位竞争 + 软匹配 + 刚体几何）。
### 延伸思考

- **原论文结论**：预测学习配合内聚性、连续性与刚体性（无需接触原则）足以在复杂纹理虚拟环境中无监督涌现单图物体分割、深度感知与 3D 定位；光流扭曲模块对分割至关重要；放松刚体与表观运动解析方程后，2D 分割保留而深度与 3D 定位受损。
- **我们的推测（非原论文直接证明）**：
  1. *为何放松版仍能保住 2D 分割？* 即使 CNN 没学出精确的 3D 欧氏刚体方程，它依然能学出「同一掩码内像素共享低维 2D/仿射流场」的局部平滑映射，这就足以靠运动差异把前景物体从背景切出来；但由于缺乏刚体投影的全局几何约束，深度 $D$ 与速度 $v$ 之间出现尺度/非线性规范自由度（gauge ambiguity），导致深度相关暴跌至 0.33。
  2. *从硬编码到可辨识涌现的桥梁*：如果在放松版中不硬编码刚体矩阵，而是施加更弱的群等变约束（例如要求像素位移算子满足 $\mathrm{SE}(3)$ 组合律或时间可逆性），是否能在不写死公式的情况下恢复 $r > 0.85$ 的 3D 深度与定位？这将是检验「群结构本身是否足以替代显式物理方程」的理想实验。
### 阅读指引

- **核心速读（15 分钟）**：PubMed 2026 正式摘要（核对发育心理学核心知识框架）→ 预印本 Fig. 1 & Sec. 2.2–2.3（pp. 2–5，理解扭曲 + 想象双路径与软匹配）→ Table 3 & Fig. 3（pp. 6–7，核心定量结果）→ Sec. 3.4 & Supp. Sec. 5（p. 7, Supp pp. 9–10，最精彩的放松刚体假设功能解离）。
- **细节核验**：Supp. Sec. 4.1–4.3（Supp pp. 6–9）给出完整旋转矩阵、von Mises 姿态推断与双线性遮挡溅射权重公式；Supp. Sec. 6（Supp pp. 10–11）展示 MOVi-E 重力同步下落失效案例，非常有助于理解纯运动分组的边界。
### 中英术语表

| 英文术语 | 中文译名 | 本文含义 |
|---|---|---|
| Object Perception by Predictive LEarning (OPPLE) | 预测学习物体感知模型 | 本文提出的无监督三网络单图 3D 物体感知与预测架构 |
| Core knowledge theory | 核心知识理论 | Spelke (1990) 提出的婴儿先天物体认知原则（内聚、连续、刚体、接触） |
| Efference copy | 运动传出副本 | 大脑发往感觉皮层的自身运动指令副本，本文对应已知相机自身运动 |
| Object-centric representation learning (OCRL) | 物体中心表征学习 | 将场景分解为独立对象槽位表征的无监督/自监督学习范式 |
| Warping-based prediction | 基于扭曲的预测 | 利用推断深度与物体/自身运动计算光流、将当前帧像素溅射到下一帧的几何预测分支 |
| Object-based imagination | 基于物体的想象 | 用 U-Net 按场景统计规律补全去遮挡等无法由扭曲预测区域的隐式分支 |
| Soft-matching (RBF) | 跨帧软匹配 | 用 10 维物体身份码的径向基函数距离在相邻帧间概率关联同一物体 |
| ARI-fg | 前景调整兰德指数 | 衡量无监督前景物体分割与真值掩码一致性的标准指标 |
