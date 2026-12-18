# G04｜Yao et al. 2024｜Multi-View Causal Representation Learning with Partial Observability｜部分可观测条件下的多视图因果表征学习

> Notion 原页：https://www.notion.so/43951f3253a981d4bc5ef0ac9a2dd128

> 🧭 **作者与谱系**：Dingling Yao（ISTA Locatello 组）、Danru Xu、Sébastien Lachapelle、Sara Magliacane、Julius von Kügelgen（ETH Zurich）、Francesco Locatello（ISTA 教授）。属「Tübingen / ISTA 因果表征学习学派」。
> **学术脉络**：von Kügelgen et al.（A03）原班核心作者的大一统续作，把双视图内容-风格可辨识性推广到任意多视图、部分可观测与因果相关潜变量，用单编码器 + 内容选择器 + 辅助投影头与“可辨识代数”统一涵盖多视图非线性 ICA 与多模态对齐。
>
> **引用数量**：115 次（OpenAlex，2026-12）
>

**原文**：Dingling Yao, Danru Xu, Sébastien Lachapelle, Sara Magliacane, Perouz Taslakian, Georg Martius, Julius von Kügelgen, Francesco Locatello, *Multi-View Causal Representation Learning with Partial Observability*, ICLR 2024。[arXiv:2311.04056](https://arxiv.org/abs/2311.04056)

**形式**：中文解读 + 全文中英对照，PDF 共 19 页（基于公开原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页放深度解读。）

> 📎 *pdf: `G04-yao-2024-multiview-causal-representation.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 部分视角能共同揭示哪些隐藏因素？</b></summary>

*Which hidden factors can a set of partial views jointly reveal?*

**问题与直觉 · Question**　原文 PDF · Paper 1–2

设想一位病人分别做了X光、核磁共振和验血，每项检查只反映同一健康状态的一部分。作者追问，在这种部分且非线性的观测下，哪些隐藏因素能被恢复。其核心主张是，任意一组视角共享的潜在信息都可以借助对比学习学到，每个视角只需一个编码器。学到的结果与真值只差一个光滑可逆变换，即使潜变量之间存在因果关联也成立。

Imagine one patient examined with an X-ray, an MRI and a blood test. Each exam reveals only part of the same fixed health state. The authors ask which hidden factors can be recovered from such partial, nonlinear views. Their main claim is that the latent information shared by any subset of views can be learned with contrastive learning and one encoder per view. The result matches the truth up to a smooth invertible transform, even when the latents are causally related.

**方法 · Method**　原文 PDF · Paper 3–4

每个视角x_k由一个光滑可逆映射f_k生成，只依赖本视角的潜变量z_Sk。一组视角都依赖的潜变量称为“内容”。训练时，编码器一方面让不同视角的输出彼此对齐，从而排除非共享的“风格”，另一方面最大化各输出的熵，迫使编码均匀分布并因此可逆。后续定理改为每个视角配一个编码器，再用二值选择器读出所有共享块。

Each view x_k is produced by a smooth invertible map f_k that depends only on that view's own latents z_Sk. The content of a group of views is the set of latents that all of them depend on. Training makes the encoders' outputs match across views, which removes non-shared style. It also maximizes the entropy of each output, which forces a uniform and therefore invertible code. A later theorem gives each view one encoder and uses binary selectors to read out every shared block.

**关键证据 · Evidence**　原文 PDF · Paper 8

在按四视角、六潜变量示例构造的合成实验中，独立的高斯潜变量经随机初始化的可逆MLP混合。作者用核岭回归从学得表示预测真实潜变量。各视角子集的内容变量R²约为1，独立风格变量的R²约为0（图2）。这表明在受控条件下，表示保留了共享块并排除了独立风格，与定理一致。但非线性探针得到的R²并不说明内容可以线性读出。

In a synthetic test built on the four-view, six-latent example, independent Gaussian latents were mixed by randomly initialized invertible MLPs. The authors used kernel ridge regression to predict the true latents from the learned codes. Content latents reached an R² near 1 for every view subset, and independent style latents an R² near 0 (Fig. 2). In this controlled setting, the code keeps the shared block and excludes independent style, as the theorems predict. However, R² from a nonlinear probe does not establish linear accessibility.

**再看一步 · A second result**　原文 PDF · Paper 9

在Multimodal3DIdent数据上，作者使用两张图像视角和一段文本描述。每个视角训练一个编码器，只训练一次，便读出四个内容块，涵盖图像对、两个图文对以及三者的共享部分（图3）。此处假定真实内容索引已知。单次训练即重现了两种既有成对方法的表现。这一点很重要，因为若为每个视角子集分别训练，所需编码器数量会随视角数呈指数增长。

On Multimodal3DIdent, the authors used two image views and one text caption. They trained one encoder per view in a single run and read out four content blocks. These covered the image pair, the two image-text pairs and the part shared by all three views (Fig. 3). Ground-truth content indices were assumed known here. The single run reproduced the behavior of two earlier pairwise methods. This matters because training separately for each view subset would require exponentially many encoders.

**结论边界 · Limits**　原文 PDF · Paper 28–29

理论假设混合映射光滑可逆，潜变量连续且密度处处为正，各视角的内容取值完全相同，且在无限数据下可达全局最优。实际中，Causal3DIdent的新视角是在有限数据集中检索最接近的图像得到的，共享内容只能近似一致。作者认为这削弱了对物体色调的预测。此外，当潜变量存在因果依赖时，风格可由内容预测，因此高R²无法区分真实编码与相关性。

The theory assumes smooth invertible mixing, continuous latents with positive density, content values that are exactly equal across views, and a global optimum reached with unlimited data. In practice, new Causal3DIdent views were obtained by retrieving the nearest image from a finite dataset, so shared content matched only approximately. The authors suspect this weakened prediction of object hues. In addition, when latents are causally dependent, style becomes predictable from content. A high R² therefore cannot separate genuine encoding from correlation.

**实验设想 · Proposed test**

我们建议在四视角合成设置中，通过Σz设定风格z3与内容z1、z2之间的多个相关强度。训练后固定z1和z2，只重采样z3并重新生成x1，测量内容编码的变化。对照组是从真实内容预测风格所得的R²。若编码保持不变，且风格R²与对照一致，则高R²源于相关性。若编码随之改变，则说明风格信息泄漏进了内容块。

We propose using Σz to set several strengths of correlation between style z3 and content z1, z2 in the four-view synthetic setup. After training, we would hold z1 and z2 fixed, resample only z3, regenerate x1 and measure how much the content code changes. The control is the R² obtained when predicting style from the true content. If the code stays fixed and style R² matches the control, the high R² reflects correlation. If the code shifts, style information has leaked into the content block.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/abs/2311.04056)

</details>

## 解读

### 一句话结论

本文为**部分可观测条件下的多视图因果表征学习**建立了一套统一的可辨识性理论：只要多个同时观测的视图各自是潜在因果变量某个子集的光滑可逆非线性混合，就能仅用「每视图单一编码器 + 二值内容选择器 + 辅助投影熵正则」的对比学习目标，在光滑双射（块可辨识）意义下同时恢复任意视图子集的共享信息块（Theorem 3.2、Theorem 3.8）。在此基础上，作者提出基于交、补、并规则的「可辨识代数」（Corollaries 3.9–3.11），直接由数据生成图判别哪些潜在变量或子块可以被分离，并以单一证明将多视图非线性 ICA、弱监督解耦与跨模态内容-风格辨识纳入特例（Table 1）。就证据强度而言，其理论结论在理想连续无噪设定下严密完整，但实验验证仍主要停留在合成数值数据与受控渲染/多模态基准（MPI3D complex、3DIdent、Multimodal3DIdent），且实际实现需用 InfoNCE / BarlowTwins 与连续松弛（或已知内容索引）替代难以求解的非凸 $L_0$ 正则目标。

### 这篇在回答什么问题

单视图非线性潜变量模型普遍不可辨识；既有**多视图**理论大多局限于**两个视图**或所有视图的**单一全局交集**，且常假设潜变量相互独立、全视图全可观测，或把非共享的“风格”丢弃。本文追问：**在允许任意数量视图、潜变量因果相关、且每视图仅观测潜变量子集的温和假设下，哪些潜在变量子块能仅靠观测数据被辨识？能否只用每视图一个编码器，在一次训练中同时把所有视图子集的共享块都提取出来？**

### 核心想法和方法

#### 1. 部分可观测多视图生成模型（§2）

潜变量 $z = (z_1, \dots, z_N) \sim p_z$ 允许任意因果依赖；第 $k$ 个视图仅依赖索引子集 $S_k \subseteq [N]$：

$$
z \sim p_z, \qquad x_k := f_k(z_{S_k}) \quad \forall k \in [K]
$$

**Assumption 2.1** 要求每个混合函数 $f_k$ 为微分同胚（光滑可逆）、$p_z$ 光滑且几乎处处为正。对任意 $|V_i| \ge 2$ 的视图子集 $V_i \in \mathcal{V}$，定义其相对**内容块**（Eq. 2.2）：

$$
C_i = \bigcap_{k \in V_i} S_k
$$

目标为**块可辨识性（Definition 2.3）**：$\hat{c} = g(x) = h(c)$，其中 $h$ 为光滑可逆双射。

#### 2. 每视图单编码器 + 内容选择器 + 辅助投影（Theorem 3.8）

为避免对每个子集重复训练组合数量级的编码器（Theorem 3.2 的局限），作者引入：

1. **视图特定编码器** $r_k: \mathcal{X}_k \to \mathcal{Z}_{S_k}$（仅需已知各视图潜维 $|S_k|$，无需预知 $|C_i|$）；
2. **二值内容选择器** $\phi^{(i,k)} \in \{0,1\}^{|S_k|}$，经选择算子 $\phi^{(i,k)} \oslash r_k(x_k)$ 抽取共享坐标块；
3. **辅助投影函数** $t_k: \mathcal{Z}_{S_k} \to (0,1)^{|S_k|}$（Definition 3.6）——关键洞见在于把微分熵最大化施加在 $t_k \circ r_k$ 而非 $r_k$ 本身，从而既强制 $r_k$ 可逆、又避免强迫 $r_k$ 各分量均匀独立而破坏因果依赖潜变量的块解耦。
结合**信息共享正则项** $\mathrm{Reg}(\Phi) := -\sum_{V_i \in \mathcal{V}} \sum_{k \in V_i} \|\phi^{(i,k)}\|_0$（鼓励尽可能多选共享维），核心约束优化目标（Eqs. 3.2–3.3）为：

$$
\min \mathrm{Reg}(\Phi) \qquad \text{s.t.} \qquad R, \Phi, T \in \arg\min \mathcal{L}(R, \Phi, T)
$$

$$
\mathcal{L}(R, \Phi, T) = \sum_{V_i \in \mathcal{V}} \sum_{\substack{k, k' \in V_i \\ k < k'}} \mathbb{E}\left[\|\phi^{(i,k)} \oslash r_k(x_k) - \phi^{(i,k')} \oslash r_{k'}(x_{k'})\|_2^2\right] - \sum_{k \in V} H(t_k \circ r_k(x_k))
$$

Theorem 3.8 证明其全局最优解对所有 $V_i \in \mathcal{V}$ 均实现 $z_{C_i}$ 的块辨识。

#### 3. 可辨识代数（Corollaries 3.9–3.11）

对已块辨识的 $z_{C_1}, z_{C_2}$：

- **交集（Cor. 3.9）**：无需独立性假设，$z_{C_1 \cap C_2}$ 必可块辨识；
- **补集（Cor. 3.10）**：若 $C_1 \cap C_2 \perp C_1 \setminus C_2$，则 $z_{C_1 \setminus C_2}$ 可块辨识；
- **并集（Cor. 3.11）**：若交集与两补集相互独立，则 $z_{C_1 \cup C_2}$ 可块辨识。
### 关键结果

- **统一理论版图（§4，Table 1）**：以单一证明统一涵盖多视图非线性 ICA、弱监督解耦及双视图/跨模态内容-风格辨识。
- **数值验证（§5.1，Figure 2）**：在 $K=4, N=6$ 可逆 MLP 合成数据上，跨全部视图子集的内容块核岭回归 $R^2 \approx 1.0$，对独立风格变量 $R^2 \approx 0.0$。
- **纯编码器自监督解耦显著超越重建式 VAE（§5.2，Table 2）**：DCI 解耦指标上，MPI3D complex 为 $0.42 \pm 0.020$ **vs.** $0.11 \pm 0.008$（Ada-GVAE）；3DIdent 为 $0.30 \pm 0.04$ **vs.** $0.09 \pm 0.019$。
- **三视图多模态一次训练复现两类基准（§5.3，Figure 3）**：在 Multimodal3DIdent 上一次训练同时提取 4 个共享块，单次运行复现 von Kügelgen 2021 与 Daunhawer 2023。
- **因果依赖多任务解耦（§5.4）**：在线性与非线性标签分类任务上，1k 步内均达 $0.99$ 准确率。
### 假设和局限

1. **强无噪微分同胚假设（Asm. 2.1）**：无法直接覆盖存在观测噪声、遮挡/多对一投影或离散潜变量的真实场景。
2. **已知视图潜维** $|S_k|$ **与** $O(2^K)$ **视图子集组合开销**。
3. **非凸** $L_0$ **正则与实践松弛鸿沟**：实践需依赖 InfoNCE / BarlowTwins 与 Gumbel-Softmax（或正文 §5.3 中的已知内容索引）。
4. **块内仍留光滑双射自由度，且补集/并集规则要求内容与风格统计独立**；同时标准核岭回归 $R^2$ 在因果耦合下易产生「伪辨识」假阳性（§5）。
### 和「SMT / 涌现」课题的关系

*(以下延伸均属读者推论。)*

1. **与 SMT 的规范自由度对比**：多视图部分可观测性回答了「靠视图交集能把哪些因子分块」，但块内止步于光滑双射 $h$；SMT 的局部光滑流形与线性群算子则进一步将块内规范自由度压低至仿射或正交群。
2. **与光场 / 3DGS 的可辨识性**：多相机光场天然是部分可观测多视图（共见静态几何 = 全局交集，局部视相关/半遮挡面 = 局部子集内容），但遮挡使渲染映射不再是全局微分同胚，仍需结合物理渲染前向模型约束 3DGS 的连续规范自由度。
3. **与跨纹理位移互换实验（what/where 分离）**：当 what 与 where 存在统计/因果耦合时，同分布 $R^2$ 会误报解耦；跨纹理位移互换正是打破耦合分布、检验 Theorem 3.8 是否真正隔离目标块的分布外干预探针。
4. **对预测学习与表征涌现度量的启示**：Table 2 显示潜空间对齐远胜像素重建，且辅助投影 $t_k$ 提示防坍缩正则应加在投影头而非主表征层，以免摧毁涌现的因果结构。
### 可以动手的小实验

1. **因果耦合下的跨纹理-位移互换与辅助投影消融**：构造三视图合成图像（$(x_0,x_1)$ 共享 where、$(x_0,x_2)$ 共享 what），扫描因果耦合强度 $\rho \in \{0, 0.5, 0.85\}$，对比有/无辅助投影头 $t_0$ 的同分布 $R^2$ 与分布外互换漂移度 $\Delta_{\text{where}}$。若高 $\rho$ 下去投影头后 $\Delta_{\text{where}}$ 显著恶化，则实证验证 Definition 3.6 的必要性。
2. **多视角遮挡光场玩具场景**：在 $K=4, N=6$ 的 2D 高斯可微渲染场景上扫描自遮挡比例 $p_{\text{occ}} \in \{0\%, 15\%, 40\%\}$，测 $R^2$ 矩阵与 Gumbel-Softmax 选择器 $\Phi$ 恢复 F1，标定 Asm. 2.1 在遮挡渲染下的失效边界。
### 阅读指引

- **建议精读**：§2（Fig. 1 与 Example 2.1）→ §3（Thm. 3.2 → Def. 3.3–3.7 → 第 5 页 *What is missing?* 辅助投影洞见 → Thm. 3.8 → Cor. 3.9–3.11）→ §4 Table 1 & §5.1–5.3。
- **可跳读**：§1 背景文献、§4 逐段文字对照及 §5.4 补充验证。
### 术语表

| English | 中文 | 说明 |
|---|---|---|
| Partial Observability | 部分可观测性 | 每个视图仅依赖全部潜变量的一个子集 $z_{S_k}$。 |
| Mixing Function | 混合函数 | 将潜变量子集映射为观测的光滑可逆函数 $f_k$。 |
| Diffeomorphism | 微分同胚 | 光滑且具有光滑逆的双射。 |
| Content Block | 内容块 | 视图子集 $V_i$ 共同依赖的潜变量交集 $z_{C_i}$。 |
| Style Variables | 风格变量 | 相对于特定视图子集的非共享潜变量 $z_{S_k \setminus C_i}$。 |
| Block-Identifiability | 块可辨识性 | 学得表征与真实块相差一个光滑可逆双射 $h$。 |
| View-Specific Encoder | 视图特定编码器 | 每视图单一编码器 $r_k$，同时支撑全部子集内容提取。 |
| Content Selector | 内容选择器 | 二值向量 $\phi^{(i,k)}$，用 $\oslash$ 抽取子集共享坐标。 |
| Auxiliary Projection | 辅助投影函数 | $t_k$，使熵最大化不破坏因果相关潜变量的块解耦。 |
| Information-Sharing Regularizer | 信息共享正则项 | $-\sum \|\phi^{(i,k)}\|_0$，自动发现未知共享维数。 |
| Identifiability Algebra | 可辨识代数 | 由交、补、并规则（Cor. 3.9–3.11）组成的图判据。 |
| Differential Entropy | 微分熵 | 连续分布熵；在 $(0,1)^d$ 最大化诱导均匀分布以保可逆性。 |
| Causal Representation Learning (CRL) | 因果表征学习 | 放宽潜变量独立假设的因果潜变量恢复范式。 |
| Post-Nonlinear Model | 后非线性模型 | 加性噪声结构方程经逐维非线性混合的模型。 |
| DCI Disentanglement | DCI 解耦指标 | 衡量表征各维与单一真实潜因子对应度的指标。 |
