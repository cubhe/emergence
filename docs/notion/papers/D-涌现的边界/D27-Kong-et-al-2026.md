# D27｜Kong et al. 2026｜Expand Neurons, Not Parameters｜扩张神经元，而非参数

> Notion 原页：https://www.notion.so/43a51f3253a9814196e8c2137200f3c3

> 🧭 **核心问题**：在不增加网络非零参数总量的前提下，仅把固定数量的权重边缘重新分配给更多稀疏子神经元，能否系统性地缓解特征叠加（superposition）引发的表征干扰，并借此提升任务性能？
> **Core Question**: Without increasing a network's total number of non-zero parameters, can redistributing a fixed budget of weight edges across more sparse sub-neurons systematically reduce superposition-induced feature interference and thereby improve task performance?

### 基本信息

- **英文标题**：Expand Neurons, Not Parameters
- **中文标题**：扩张神经元，而非参数
- **作者**：Linghao Kong*, Inimai Subramanian*, Yonadav Shavit, Micah Adler, Dan Alistarh, Nir Shavit（*共同第一作者；MIT、Independent Researcher、Institute of Science and Technology Austria [ISTA]、Red Hat AI）
- **年份**：2026
- **会议或期刊**：43rd International Conference on Machine Learning (ICML 2026), Seoul, South Korea, PMLR 306 (`kong26f`)
- **发表状态**：ICML 2026 正式发表（Published, PMLR v306, 2026-09-29，全文 33 页）
- **DOI / arXiv**：`doi:10.48550/arxiv.2510.04500` ｜ `arXiv:2510.04500` ｜ PMLR v306 `kong26f`
- **原文链接**：[PMLR 页面](https://proceedings.mlr.press/v306/kong26f.html) ｜ [PMLR PDF](https://proceedings.mlr.press/v306/kong26f/kong26f.pdf)
- **代码 / 项目主页**：[https://github.com/Shavit-Lab/Expand-Neurons](https://github.com/Shavit-Lab/Expand-Neurons)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读 PDF、原文 PDF 折叠附件与完整中文深度解读。
- **专题导航**：[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) ｜ [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
> 📎 *pdf: `D27-kong-2026-expand-neurons-not-parameters-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D27-kong-2026-expand-neurons-not-parameters.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Sec. 1, Fig. 1, Fig. A1, pp. 1–2, 4, 13)*

**中文**：深度学习的传统缩放直觉往往将「模型规模」等同于「参数总量」，但在机制可解释性视角下，神经网络性能受限的一个核心根源在于**多义神经元（polysemantic neurons）**与**表征叠加（superposition）**：当待编码的特征数量远超隐藏层神经元数量时，多个无关特征被迫共享同一神经元，彼此在梯度更新与激活读出中产生**特征干扰（feature interference）**，既损害可解释性，也压低任务精度（Elhage et al., 2022; Adler & Shavit, 2024; Liu et al., 2025 [D18]）。作者由此提出了一个极其干净且此前常被混淆的控制变量问题：**如果严格锁定网络中的非零参数总数** $P$ **不变，仅把这些参数边缘重新切分到更多的隐藏神经元上，网络性能会发生什么变化？**这实质上把以往捆绑在一起的**神经元数量（neuron count）**与**非零参数数量（non-zero parameter count）**解耦为两条独立的架构轴。此外，由于现代 AI 加速器上推理与训练的主要瓶颈往往是**非零参数的内存搬运（memory movement）**而非原始算力，这种「扩神经元不扩参数」的稀疏宽度路径同时具备机制解释力与硬件亲和潜力。

**English**: Conventional scaling intuitions equate model scale with total parameter count, yet mechanistic interpretability points to a deeper bottleneck: **polysemantic neurons** and **superposition**. When the number of features exceeds available hidden units, distinct features are forced to share the same neurons, inducing **feature interference** during both gradient updates and readout that degrades interpretability and accuracy alike (Elhage et al., 2022; Adler & Shavit, 2024; Liu et al., 2025 [D18]). This motivates a sharp, controlled question: **If we hold the total number of non-zero parameters** $P$ **strictly fixed and simply reallocate those edges across more hidden neurons, does performance improve?** Doing so decouples **neuron count** from **non-zero parameter count** as a distinct axis of neural architecture. Moreover, because memory movement of non-zero weights—rather than raw compute—often dominates modern accelerator bottlenecks, widening networks into sparser units at fixed non-zero parameter budget offers an interpretability-grounded direction naturally aligned with hardware constraints.

#### 02. 核心方法 / Method *(Sec. 2–3, App. A.1–A.3, A.5, A.8.1, pp. 2–4, 13–18, 26)*

**中文**：作者提出**固定参数扩张（Fixed Parameter Expansion, FPE）**作为受控机制探针（Sec. 2.2, Alg. A1, pp. 2–3, 13）。考虑基线稠密单隐层 MLP：$z = W_2 \cdot \mathrm{ReLU}(W_1 x + b_1) + b_2$，其中输入维度为 $d$、隐藏神经元数为 $h$、输出类数为 $C$。先将稠密基线预训练 25 轮（达到最终收敛精度的 $\ge 95\%$，App. A.3.3 p. 15），再对给定整数扩张倍数 $\alpha > 1$ 执行三步变换：（1）**不相交输入切分（disjoint edge partitioning）**：将每个原神经元 $n_i$ 的权重行 $w_i$ 复制为 $\alpha$ 个子神经元（总宽度 $h' = \alpha h$），并把 $d$ 个输入维度划分为 $\alpha$ 个互不相交的二值掩码 $m_i^{(k)} \in \{0,1\}^d$（满足 $\sum_{k=1}^{\alpha} m_i^{(k)} = \mathbf{1}_d$ 且非零数近乎相等），使同一父神经元分裂出的子神经元互不共享输入特征，$W_1'$ 非零参数总量严格等于 $W_1$，偏置 $b_1$ 复制给各子神经元；（2）**输出层重稀疏化（re-sparsification）**：将 $W_2$ 的每列复制 $\alpha$ 份至 $W_2' \in \mathbb{R}^{C \times \alpha h}$，产生 $\Delta = (\alpha - 1) h \cdot C$ 个多余参数，随后按最小幅值剪除 $W_1'$ 与 $W_2'$ 中的冗余权重，使总非零参数数重新 $\le P$，此后固定稀疏掩码 $M_1, M_2$（或在 App. A.8.2 中进一步结合动态重连）再微调 25 轮，与继续训练 25 轮（共 50 轮）的稠密基线严格对齐。掩码构造分为三种：**子句切分（Clause-split）**、**Gram 矩阵聚类切分（Gram-split）**（对 $G = W_1^\top W_1$ 行做 k-means 聚类）与**随机切分（Random-split）**。对 5/7/9 层深层 MLP（App. A.8.1 p. 26）采用**交替扩张策略**且不扩张分类头。理论上（Sec. 3 & App. A.5, pp. 3, 18），在 $C$ 个 $k$-字面子句、共 $m$ 个字面的 DNF 任务上，将 $r$ 个稠密神经元随机稀疏化为 $\alpha r$ 个度为 $d = m/\alpha$ 的神经元，全覆盖概率下界为 $1 - C e^{-r/\alpha^{k-1}}$（需 $r > \alpha^{k-1}\ln(C/\epsilon)$），而期望子句碰撞数之比骤降至 $E_{\mathrm{FPE}}/E_{\mathrm{dense}} \approx \alpha^{-(2k-1)}$。

**English**: The authors introduce **Fixed Parameter Expansion (FPE)** as a controlled experimental probe (Sec. 2.2, Alg. A1, pp. 2–3, 13). Starting from a dense single-hidden-layer MLP $z = W_2 \cdot \mathrm{ReLU}(W_1 x + b_1) + b_2$ with input dimension $d$, width $h$, and $C$ outputs, the dense baseline is pre-trained for 25 epochs (reaching $\ge 95\%$ of converged accuracy, App. A.3.3 p. 15). For an integer expansion factor $\alpha > 1$, FPE applies: (1) **Disjoint edge partitioning**: each neuron $n_i$ is duplicated into $\alpha$ sub-neurons ($h' = \alpha h$), partitioning the $d$ input coordinates into $\alpha$ disjoint binary masks $m_i^{(k)} \in \{0,1\}^d$ ($\sum_{k=1}^{\alpha} m_i^{(k)} = \mathbf{1}_d$) of roughly equal non-zero count, preserving $W_1$'s exact non-zero count while copying biases; (2) **Re-sparsification**: duplicating columns of $W_2$ into $W_2' \in \mathbb{R}^{C \times \alpha h}$ creates $\Delta = (\alpha - 1) h \cdot C$ excess weights, which are pruned by smallest magnitude across $W_1'$ and $W_2'$ back to total budget $\le P$; masks $M_1, M_2$ are then frozen (except in App. A.8.2 dynamic rewiring) and both models are fine-tuned for 25 more epochs (50 total). Three mask schemes are evaluated: **Clause-split**, **Gram-split** (k-means clustering rows of $G = W_1^\top W_1$), and **Random-split**. Deeper 5/7/9-layer MLPs use **alternating expansion** leaving the classification head untouched (App. A.8.1 p. 26). Theoretically (Sec. 3 & App. A.5, pp. 3, 18), for a DNF with $C$ clauses of $k$ literals over $m$ variables, expanding $r$ dense neurons into $\alpha r$ sparse neurons of degree $d = m/\alpha$ maintains full clause coverage with probability $\ge 1 - C e^{-r/\alpha^{k-1}}$ (requiring $r > \alpha^{k-1}\ln(C/\epsilon)$) while cutting expected pairwise clause collisions by $E_{\mathrm{FPE}}/E_{\mathrm{dense}} \approx \alpha^{-(2k-1)}$.

#### 03. 关键证据 / Key Evidence *(Sec. 4–5, Figs. 1–6, Tables A1–A11, pp. 4–9, 19–25)*

**中文**：（1）**布尔 DNF 个案与机制解纠缠（Sec. 4.1–4.2, Figs. 1–3, Tables A1–A2, pp. 4–6, 19）**：在 8 子句 $\times$ 4 字面（32 字面）的 DNF 任务与 $h=8$ 神经元基线上，$\alpha=2$ 的 FPE 将测试精度从稠密的 **78.7%** 提升至随机切分的 **88.7%** 与子句切分的 **99.4%**；Gram 矩阵 $G = W_1^\top W_1$ 从仅在子句 2/4/6/7 呈现清晰「软逻辑与（soft-AND）」编码，转变为全部 8 个子句均呈尖锐块对角结构（Fig. 1）。在 $h=8$、字面数由 12 增至 128 的扫描中（Tables A1–A2），总特征容量 $\sum C_i$（Scherlis et al., 2022）在 128 字面时由稠密的 **7.699** 跃升至子句切分的 **16.87** 与随机切分的 **13.80**，平均神经元余弦相似度由 **0.262** 骤降至 **0.105 / 0.108**，且二者变化倍数与精度提升呈强线性回归相关（Fig. 3c）。（2）**高叠加压力区增益最大（Sec. 4.2 & 5.3, Figs. 2c, 6d, Table A7, pp. 5, 8–9, 22）**：在 CIFAR-100 嵌套 40/60/80/100 类扫描中（Table A7），同步增加类别数与宽度可维持显著增益——例如 $h=10$ 时，40 类下 FPE 仅提升约 $+0.8\text{--}0.9$ 个百分点（76.92% $\to$ 77.74%/77.81%），100 类下则跃升 $+5.8\text{--}5.9$ **个百分点**（62.87% $\to$ 68.68%/68.77%）。（3）**固定表征真实视觉基准全面有效（Sec. 5.1, Fig. 4, Tables A3–A6, pp. 6–7, 21–22）**：在相同非零参数下，**FashionMNIST**（$h=3$）由 **63.5%** 升至 **79.1%/79.8%**；**CLIP CIFAR-100**（$h=4$）由 **32.7%** 升至 **50.8%/51.3%**，$h=32$ 时 $\alpha=4$ 随机 FPE 等效于 $\ge 1.2\times$ 非零参数的稠密模型（Fig. 6a）；**CLIP ImageNet-100**（$h=3$）由 **38.5%** 升至 **59.5%/60.3%**；5 层 MLP 的 **CLIP ImageNet-1k**（Table A6）全宽度稳步优于稠密基线（如 $h=8$: 23.8% $\to$ 25.1%）；但在固定表征上 **Gram-split 与 Random-split 几乎持平**。（4）**端到端联合表征学习中增益仍显著（Sec. 5.2, Fig. 5, Tables A8–A11, pp. 7–8, 23–25）**：布尔任务前置可训练嵌入层 $E$ 后，$h=8$ 下子句由 4 增至 32（Table A9）始终维持 $+5\text{--}7$ 个百分点优势（32 子句：76.6% $\to$ 83.7%/84.0%）；原始图像 **CIFAR-100 + 可训练 3-block VGG 式 CNN + MLP** 上（Tables A10–A11），窄瓶颈稠密模型坍缩至随机猜测（1.0%），而 FPE 挽救并大幅拉升精度：嵌入维 256 时 $h=4$ 由 **1.0%** 升至 **30.9%（Gram）/ 27.0%（Random）**、$h=8$ 由 **14.1%** 升至 **48.4% / 47.9%**；嵌入维 512 时 $h=8$ 由 **1.0%** 升至 **42.3%（Gram）vs 14.9%（Random）**。

**English**: (1) **Boolean DNF case study & mechanistic disentanglement (Sec. 4.1–4.2, Figs. 1–3, Tables A1–A2, pp. 4–6, 19)**: On an 8-clause $\times$ 4-literal DNF with $h=8$ neurons, $\alpha=2$ FPE lifts test accuracy from **78.7%** (dense) to **88.7%** (random-split) and **99.4%** (clause-split), converting a diffuse Gram matrix $G = W_1^\top W_1$ (clear soft-AND codes only on clauses 2, 4, 6, 7) into crisp block-diagonal codes for all 8 clauses (Fig. 1). Sweeping 12–128 literals at $h=8$ (Tables A1–A2), total feature capacity $\sum C_i$ at 128 literals jumps from **7.699** (dense) to **16.87** (clause-split) and **13.80** (random-split), while mean neuron cosine similarity drops from **0.262** to **0.105 / 0.108**; both fold-changes correlate tightly with accuracy gains (Fig. 3c). (2) **Gains peak under high superposition load (Sec. 4.2 & 5.3, Figs. 2c, 6d, Table A7, pp. 5, 8–9, 22)**: On nested 40/60/80/100-class CIFAR-100 sweeps (Table A7), scaling class demand alongside width preserves FPE gains: at $h=10$, FPE adds ~+0.8–0.9 pp at 40 classes (76.92% $\to$ 77.74%/77.81%) versus **+5.8–5.9 pp** at 100 classes (62.87% $\to$ 68.68%/68.77%). (3) **Consistent gains on frozen-representation vision benchmarks (Sec. 5.1, Fig. 4, Tables A3–A6, pp. 6–7, 21–22)**: At matched non-zero parameters, **FashionMNIST** ($h=3$) rises from **63.5%** to **79.1%/79.8%**; **CLIP CIFAR-100** ($h=4$) jumps from **32.7%** to **50.8%/51.3%**, with $\alpha=4$ random FPE at $h=32$ matching dense models having $\ge 1.2\times$ more non-zero weights (Fig. 6a); **CLIP ImageNet-100** ($h=3$) climbs from **38.5%** to **59.5%/60.3%**; and a 5-layer MLP on **CLIP ImageNet-1k** (Table A6) improves across all widths (e.g., $h=8$: 23.8% $\to$ 25.1%), though **Gram-split and Random-split perform comparably** on frozen features. (4) **Gains persist under joint representation & classifier learning (Sec. 5.2, Fig. 5, Tables A8–A11, pp. 7–8, 23–25)**: With a trainable linear embedding $E$ on Boolean DNF ($h=8$, Table A9), FPE keeps a $+5\text{--}7$ pp lead up to 32 clauses (76.6% $\to$ 83.7%/84.0%). On raw **CIFAR-100 with a jointly trained 3-block VGG-style CNN + MLP** (Tables A10–A11), narrow dense models collapse to chance (1.0%) while FPE rescues accuracy: at embedding dim 256, $h=4$ rises from **1.0%** to **30.9% (Gram) / 27.0% (Random)** and $h=8$ from **14.1%** to **48.4% / 47.9%**; at dim 512, $h=8$ rises from **1.0%** to **42.3% (Gram) vs 14.9% (Random)**.

#### 04. 进一步发现 / Further Findings *(Sec. 5.3, App. A.8–A.9, Figs. 6, A6–A8, Tables A12–A15, pp. 8–9, 26–33)*

**中文**：（1）**不相交支撑划分是关键——DropConnect 对照排除了「单纯变宽或正则化」假说（App. A.8.4, Fig. A6, Tables A14–A15, pp. 28–30）**：单掩码非不相交 FPE（Single Mask DropConnect）在 $h=8, 16$ 落后于 FPE（64.8% vs 65.8%；71.8% vs 72.8%），并在 $h=32\text{--}128$ 甚至低于稠密基线（如 $h=32$: 76.0% vs 稠密 76.4% vs FPE 77.1%）；标准 DropConnect（测试时使用稠密缩放权重 $p W_1'$）在所有宽度上均落后于稠密与 FPE（如 $h=4$: 32.2% vs 稠密 32.7% vs FPE 51.2%）。这铁证收益源于**不相交边缘分配削减特征碰撞**。（2）**深层交替扩张、动态掩码重连与 2:4 结构化稀疏（App. A.8.1–A.8.3, Tables A12–A13, pp. 26–27）**：5/7/9 层 CIFAR-100 CLIP MLP（$\alpha=2$, 30 trials）在 $h=4$ 下相对提升达 **+28%、+34%、+104%**；结合类似 RigL 的周期动态掩码重连，在 $h=4/8/16$ 上较一次性随机 FPE 再增 **+4.5% / +1.9% / +0.5%**（相对稠密达 +53% / +14% / +3.0%）；采用 NVIDIA Ampere 原生支持的 **2:4 结构化稀疏**（$h=8, \alpha=2$）达 **61.67%**（+14.42% RI），几乎追平无结构随机 FPE 的 **61.92%**（+14.89% RI），额外存储仅需每权重 $\log_2 \alpha$ 比特。（3）**分裂时机与电路级证据（Sec. 5.3 Fig. 6b, App. A.9 Figs. A7–A8, pp. 8–9, 31–33）**：相同总轮次下**更早实施 FPE 分裂**精度最高；电路追踪证实子句切分 FPE 系统降低**边级碰撞率**（$\ge 2$ 子句共用边比例）并提高 Gram 矩阵 k-means 聚类的成对一致率与 ARI。

**English**: (1) **Disjoint support partitioning—not widening or regularization alone—drives the gain (App. A.8.4, Fig. A6, Tables A14–A15, pp. 28–30)**: Single-Mask (non-disjoint) DropConnect trails FPE at $h=8, 16$ (64.8% vs 65.8%; 71.8% vs 72.8%) and falls below the dense baseline at $h=32\text{--}128$ (e.g., $h=32$: 76.0% vs dense 76.4% vs FPE 77.1%); Standard DropConnect (dense scaled weights $p W_1'$ at inference) underperforms both dense and FPE at every width (e.g., $h=4$: 32.2% vs dense 32.7% vs FPE 51.2%). (2) **Deeper alternating MLPs, dynamic rewiring, and 2:4 structured sparsity (App. A.8.1–A.8.3, Tables A12–A13, pp. 26–27)**: Alternating FPE ($\alpha=2$, 30 trials) on 5-, 7-, and 9-layer CIFAR-100 CLIP MLPs achieves **+28%, +34%, and +104%** relative gains at $h=4$. RigL-inspired periodic rewiring adds another **+4.5% / +1.9% / +0.5%** over one-shot random FPE at $h=4/8/16$ (+53% / +14% / +3.0% over dense). NVIDIA Ampere-compatible **2:4 structured sparsity** ($h=8, \alpha=2$) reaches **61.67%** (+14.42% RI), nearly matching unstructured random FPE (**61.92%**, +14.89% RI), with only $\log_2 \alpha$ index bits per non-zero weight. (3) **Split timing and circuit-level evidence (Sec. 5.3 Fig. 6b, App. A.9 Figs. A7–A8, pp. 8–9, 31–33)**: Under equal total epochs, **earlier splitting** achieves the best accuracy; circuit tracing confirms lower **edge-level collision rates** and higher k-means Gram-matrix clustering Pairwise Agreement and ARI.

#### 05. 假设与局限 / Assumptions and Limitations *(Sec. 1, 5.1, 7, App. A.5, A.8.3, pp. 2, 7, 9, 18, 27)*

**中文**：（1）**规模与架构覆盖尚属机理验证阶段**：全部实验聚焦于小型 MLP（多数单隐层、最深 9 层）与小型 3-block CNN 分类头，尚未验证于现代 Transformer（注意力块、残差流、大词表 LLM）及深度方向扩容。（2）**增益高度局限于「强叠加/窄瓶颈」区间**：当隐藏宽度足够大、稠密模型已不处于叠加受限状态时，FPE 相对收益迅速趋近于零（如 CIFAR-100 CLIP 在 $h=128$ 仅 79.2% $\to$ 79.3%/79.4%，Table A4；5 层 ImageNet-1k 在 $h=16$ 仅 46.9% $\to$ 47.0%，Table A6）；布尔固定特征在 $h=8$ 超过约 16 子句后收益亦进入平台期（Fig. 2b）。（3）**真实数据特征分组启发式仍显粗糙**：固定表征视觉基准上 Gram 聚类未显著超越纯随机切分，作者坦言简单的 $W_1^\top W_1$ 聚类未能还原自然数据的真实特征分解，需结合 SAE 等工具。（4）**理论假设与实现落差及硬件墙**：App. A.5 推导基于**有放回独立抽样**与单调只读无变量复用 DNF，形式上更贴近非不相交基线，而实证中非不相交基线在大宽度下反不如稠密模型（Table A14），因此严格不相交性的真实动力学优势尚待更精细理论刻画；同时前向激活内存随 $\alpha$ 增长，实际端到端加速依赖稀疏核成熟度。

**English**: (1) **Small-scale, proof-of-concept scope**: All experiments cover small MLPs (mostly 1 hidden layer, up to 9 layers) and a lightweight 3-block CNN classifier head, leaving Transformers, attention/MLP blocks at LLM scale, and depth-wise expansion untested. (2) **Gains concentrate in severe superposition regimes**: Once width suffices for the dense baseline, FPE gains diminish toward zero (e.g., CIFAR-100 CLIP at $h=128$: 79.2% $\to$ 79.3%/79.4%, Table A4; 5-layer ImageNet-1k at $h=16$: 46.9% $\to$ 47.0%, Table A6), and Boolean fixed-feature gains plateau beyond ~16 clauses at $h=8$ (Fig. 2b). (3) **Approximate feature-grouping heuristics on real data**: On frozen vision embeddings, Gram-matrix clustering matches rather than beats random disjoint splitting, indicating $W_1^\top W_1$ row clustering does not recover true natural features; stronger discovery tools like SAEs are needed. (4) **Theory-implementation gap and hardware overhead**: Appendix A.5 assumes **with-replacement independent sampling** on monotone read-once DNFs—closer to the non-disjoint baseline that empirically underperforms dense models at larger widths (Table A14)—leaving the dynamical role of strict disjointness under-theorized; practically, activation memory scales with $\alpha$ and wall-clock speedups rely on sparse kernels.

#### 06. 延伸解读 / Research Commentary *(Synthesis · D18, D19, G06, G19, G21)*

**中文**：【原论文结论】Kong 等人（ICML 2026）在严格固定非零参数总量的条件下证明，将权重边不相交地分散到更多神经元上（FPE），可按 $\alpha^{-(2k-1)}$ 削减期望特征碰撞、提升特征容量并降低权重余弦相似度，从而在布尔逻辑与多组真实视觉任务的高叠加区间显著提升精度，确立了「神经元数量」作为独立于「参数数量」的性能维度。【延伸思考】在专题「From Redundancy to Emergence」中，D27 精准拆解了长期被混为一谈的三维坐标：**非零参数量** $P$**（连接预算）**、**神经元数量** $h'$**（非线性计算单元数）**与**表征维度** $d$**（输入/潜流形维数）**。它与 **D18（Liu, Liu & Gore 2025）** 形成直接对话：D18 推导出叠加态干扰导致损失按 $1/m$ 缩放，但未将单元数与参数量解耦；D27 证明即便 $P$ 恒定，单靠增加稀疏 ReLU 单元数即可有效击穿叠加干扰（并呼应 **D19, Guo et al. 2026** 以「特征-单元比」为序参量的叠加相变）。同时，这与神经科学三条经典脉络高度同构：**G06（Barlow 2001）** 的神经元冗余扩张与脉冲经济、**G19（Doi & Lewicki 2004）** 的资源受限过完备稀疏编码、以及 **G21（Babadi & Sompolinsky 2014）** 的稀疏随机扩张降重叠机制——随机不相交 FPE 堪称生物感官皮层「固定突触预算 + 宽稀疏神经元群」原则在人工网络中的直接实证。

**English**: [Paper Conclusion] Kong et al. (ICML 2026) prove that holding total non-zero parameters strictly constant while partitioning edges disjointly across more neurons (FPE) cuts expected collisions as $\alpha^{-(2k-1)}$, raises feature capacity, lowers cosine similarity, and delivers large accuracy gains in high-superposition regimes—establishing neuron count as an axis distinct from parameter count. [Research Commentary] Within our 'From Redundancy to Emergence' framework, D27 separates three often-conflated axes: **non-zero parameter count** $P$ (synaptic budget), **neuron count** $h'$ (nonlinear gating units), and **representation dimension** $d$ (input/latent subspace dimensionality). Directly conversing with **D18 (Liu, Liu & Gore, 2025)**—which tied $1/m$ loss scaling to superposition interference without decoupling weights from units—D27 shows that expanding ReLU unit count at fixed $P$ directly mitigates superposition, echoing **D19's (Guo et al., 2026)** feature-to-unit phase boundaries. Strikingly, it also mirrors three neuroscience pillars: **G06 (Barlow, 2001)** on cortical neuron expansion and spike economy, **G19 (Doi & Lewicki, 2004)** on overcomplete sparse coding, and **G21 (Babadi & Sompolinsky, 2014)** on sparse random expansion reducing pattern overlap—making random disjoint FPE an artificial-network realization of biology's 'fixed synaptic budget, wide sparse neuron population' principle.

</details>

---

### 一句话结论

Kong 等人（ICML 2026）提出**固定参数扩张（FPE）**，通过理论推导与布尔/视觉基准实验证明：在严格保持非零参数总量不变的前提下，将权重边不相交地重新分配给更多稀疏子神经元即可按 $\alpha^{-(2k-1)}$ 大幅削减特征碰撞与多义性干扰，在强叠加瓶颈区将精度提升数十个百分点乃至挽救坍缩模型，确立了「神经元数量」作为独立于「参数数量」的核心架构维度。

### 这篇论文在回答什么问题

传统深度学习缩放律几乎默认「更多性能 = 更多非零参数」，然而机制可解释性（mechanistic interpretability）与稀疏子网络两条研究脉络却共同指向了一个被忽视的自由度：

1. **表征叠加与边级竞争（Superposition & Edge Competition）**：从 Elhage et al. (2022) 的叠加假说、Liu, Liu & Gore (2025, **D18**) 的叠加缩放律，到 Adler & Shavit (2024)、Hänni et al. (2024) 与 Adler et al. (2025) 的**特征通道编码（feature channel coding）**理论，均表明特征不仅在「神经元行」上拥挤，更在「权重边」上竞争；当特征数远超神经元数时，多义神经元（polysemantic neurons）引入剧烈干扰并压低精度。
2. **彩票假说与稀疏结构（Lottery Tickets & Sparsity）**：Frankle & Carbin (2018) 等工作提示，决定性能的关键往往是稀疏连接拓扑结构而非稠密参数量。
3. **硬件内存墙（Memory Movement Bottleneck）**：在现代 GPU/AI 加速器上，推理与训练的主要瓶颈日益转为**非零权重的显存搬运**而非原始 FLOPs（Rajbhandari et al., 2021）。
由此，作者提出了一个极其干净的受控科学问题：**若严格固定网络中非零参数的总数** $P$ **不变，仅仅通过「神经元分裂 + 边不相交切分」把同一份参数预算分散到更多（更稀疏的）隐藏神经元上，是否就能系统性降低表征干扰、提升特征容量，并直接转化为更高的任务准确率？** 换言之，本文旨在把长期混为一谈的三个概念——**神经元数量（neuron count,** $h'$**）**、**非零参数数量（parameter count,** $P$**）**与**表征维度（representation dimension,** $d$**）**——在实验与理论上严格剥离。

### 核心想法与数学方法

#### 1. 基线架构与三变量严格解耦（Sec. 2.1, p. 2）

基础实验平台为单隐层前馈 ReLU 分类器（ImageNet-1k 与深度实验扩展为 5/7/9 层 MLP；端到端联合学习实验前置可训练线性嵌入层 $E$ 或 3-block VGG 式 CNN 骨干）：

$$
z = W_2 \cdot \mathrm{ReLU}(W_1 x + b_1) + b_2, \qquad x \in \mathbb{R}^d,\; W_1 \in \mathbb{R}^{h \times d},\; W_2 \in \mathbb{R}^{C \times h}
$$

这里三个结构变量被清晰区分：

- **输入/表征维度** $d$：特征向量的环境空间维数（例如布尔任务中的字面数 $m$、CLIP ViT-B/16 的 512 维嵌入、CNN 的 256/512 维特征输出）；
- **隐藏神经元数量** $h$**（扩张后** $h' = \alpha h$**）**：执行逐单元 ReLU 非线性门控的物理计算单元数；
- **非零参数总数** $P$：$\|M_1\|_0 + \|M_2\|_0$（加上偏置），决定权重存储与内存搬运开销。
FPE 的核心控制实验正是：**固定** $d$ **与非零参数总量** $P$**，仅将** $h \to \alpha h$**（**$\alpha \in \{2, 4\}$**）**，从而纯净检验「神经元数量」对叠加干扰的独立因果效应。

#### 2. 固定参数扩张（FPE）与重稀疏化流程（Sec. 2.2, Alg. A1, pp. 2–3, 13）

给定先经 25 轮预训练（已达收敛精度 $\ge 95\%$，App. A.3.3 p. 15）的稠密基线模型与整数扩张倍数 $\alpha > 1$：

1. **输入权重不相交切分（Disjoint Edge Partitioning）**：将 $W_1 \in \mathbb{R}^{h \times d}$ 扩展为 $W_1' \in \mathbb{R}^{\alpha h \times d}$ 与稀疏掩码 $M_1 \in \{0,1\}^{\alpha h \times d}$。对每个原神经元 $n_i$（权重行 $w_i$），将其复制为 $\alpha$ 个子神经元，并将 $d$ 个输入坐标划分为 $\alpha$ 个**互不相交**且非零数近乎相等的二值掩码 $m_i^{(k)} \in \{0,1\}^d$：
  $$
  \sum_{k=1}^{\alpha} m_i^{(k)} = \mathbf{1}_d, \qquad m_i^{(k)} \odot m_i^{(l)} = \mathbf{0} \;\; (k \ne l)
  $$

  第 $k$ 个子神经元接收掩码后权重 $m_i^{(k)} \odot w_i$ 并继承原偏置 $b_{1,i}$。由此，任意两个同源子神经元绝不共享输入坐标，且 $\|M_1\|_0 = h d$ 严格不变。

2. **输出层复制与全局重稀疏化（Re-sparsification）**：将 $W_2 \in \mathbb{R}^{C \times h}$ 的每列复制 $\alpha$ 份得到 $W_2' \in \mathbb{R}^{C \times \alpha h}$（$b_2'$ 直接复制），这一步引入了 $\Delta = (\alpha - 1) h \cdot C$ 个多余参数（Alg. A1 第 8 行，p. 13）。为严格保持非零参数总量 $\le P$，按全局最小幅值剪除 $W_1'$ 与 $W_2'$ 中合计 $\Delta$ 个权重并更新掩码 $M_1', M_2'$。常规 FPE 在初始化后冻结掩码，与稠密基线同步再微调 25 轮（共 50 轮）。
3. **三种输入切分策略**：
  - **Clause-split（子句感知切分）**：在布尔 DNF 任务上利用真值子句结构，把同一子句的 $k=4$ 个字面完整分到同一个子神经元；
  - **Gram-split（Gram 矩阵聚类切分）**：在真实视觉任务上计算预训练首层权重 Gram 矩阵 $G = W_1^\top W_1 \in \mathbb{R}^{d \times d}$，对其行做 k-means 聚类，把同簇高度相关的输入维度打包并均衡分配到各子神经元；
  - **Random-split（随机不相交切分）**：不依赖任何先验结构，纯随机执行不相交划分。
4. **深层交替扩张（App. A.8.1, p. 26）**：对于 5、7、9 层 MLP（含激活前 LayerNorm），若连续每层都扩张会导致过度稀疏与维度爆炸，因此作者采用**交替扩张**：将第 $i$ 层由 $h \to \alpha h$，对第 $i+1$ 层输入维度同步调整并重稀疏化、但**不扩张第** $i+1$ **层神经元数**，然后在第 $i+2$ 层再次扩张，且**不扩张最终分类头**（从而支持 ImageNet-1k 的 1,000 类高维输出）。
#### 3. 理论分析：覆盖保持与碰撞指数级削减（Sec. 3 & App. A.5, pp. 3, 18）

考虑一个单调只读布尔析取范式（DNF）任务：共 $m$ 个正字面，划分为 $C = m/k$ 个互不重叠的合取子句，每子句含 $k$ 个字面（实验中 $k=4$），例如 $(x_1 \wedge x_2 \wedge x_3 \wedge x_4) \vee (x_5 \wedge x_6 \wedge x_7 \wedge x_8) \vee \cdots$。每个子句是一个独立特征，单个神经元通过 4 个正权重 + 负偏置 + 正输出权重即可实现「软逻辑与（soft-AND）」门控（Sec. 4.1, p. 4）。

对比两个总非零权重均为 $r m$ 的网络：

- **稠密网络**：$r$ 个神经元，每个连接全部 $m$ 个字面；
- **随机稀疏扩张网络（FPE 理论模型，为简化分析允许神经元间有放回独立抽样）**：$\alpha r$ 个神经元，每个随机连接 $d = m/\alpha$ 个字面。
**（1）子句全覆盖概率下界（Clause Coverage）**：单个稀疏神经元同时连到某一特定 $k$-字面子句全部字面的概率为：

$$
p = \frac{\binom{m-k}{d-k}}{\binom{m}{d}} = \frac{d!(m-k)!}{m!(d-k)!} \approx \left(\frac{d}{m}\right)^k = \alpha^{-k}
$$

对单个子句 $S_i$，全部 $\alpha r$ 个神经元均未覆盖它的概率为 $(1-p)^{\alpha r}$。由联合界（union bound），全部 $C$ 个子句均至少被一个神经元覆盖的概率满足：

$$
\Pr[\text{all clauses covered}] \ge 1 - C(1 - p)^{\alpha r} \approx 1 - C \exp\left(-\alpha r \cdot \alpha^{-k}\right) = 1 - C \exp\left(-\frac{r}{\alpha^{k-1}}\right)
$$

若要求漏覆盖风险 $< \epsilon$，只需原宽度满足：

$$
r > \alpha^{k-1} \ln\left(\frac{C}{\epsilon}\right)
$$

可见覆盖条件对子句数 $C$ 仅是对数依赖，容易满足。

**（2）子句碰撞的剧烈衰减（Collision Reduction）**：若同一神经元同时覆盖两个不同子句 $S, T$，训练时其权重将承受互相冲突的梯度，构成「干扰/碰撞事件」。稠密网络中每个神经元均覆盖所有 $\binom{C}{2}$ 对子句，故期望碰撞数为 $E_{\mathrm{dense}} = r \binom{C}{2}$。在 FPE 网络中，单个神经元同时覆盖 $S, T$ 共 $2k$ 个字面的概率为：

$$
p' = \frac{\binom{m-2k}{d-2k}}{\binom{m}{d}} \approx \left(\frac{d}{m}\right)^{2k} = \alpha^{-2k}
$$

因此期望碰撞数 $E_{\mathrm{FPE}} = \alpha r \binom{C}{2} p'$，与稠密网络的碰撞比值为：

$$
\frac{E_{\mathrm{FPE}}}{E_{\mathrm{dense}}} = \alpha p' \approx \frac{1}{\alpha^{2k-1}}
$$

直观上，第一个字面可落入任意子神经元，其余 $2k-1$ 个字面必须全部命中该子神经元仅占 $1/\alpha$ 的非零权重槽位，因此碰撞率随 $\alpha$ 按 $2k-1$ 次幂崩塌（$k=4, \alpha=2$ 时即降为 $1/128$）！结合 Adler et al. (2025) 的**特征通道编码（feature channel coding）**视角，固定参数扩宽实质上增加了可用于排布稀疏符号模式编码的矩阵行数，大幅降低了编码冲突概率。

#### 4. 机制干扰度量指标（Sec. 4.2 & App. A.9, pp. 5–6, 31–32）

- **特征容量（Feature Capacity, Scherlis et al., 2022）**：对第 $i$ 个特征（子句），定义其独占表征空间占比为：
  $$
  C_i = \frac{(W_{\cdot,i} \cdot W_{\cdot,i})^2}{\sum_j (W_{\cdot,i} \cdot W_{\cdot,j})^2}
  $$

  并求和 $\sum_i C_i$ 衡量全局有效容量（越高代表多义性与干扰越低）。

- **平均神经元余弦相似度（Mean Cosine Similarity）**：计算所有不同隐藏神经元权重向量对之间余弦相似度的均值（越低代表神经元越正交、越专职）。
- **边级碰撞率与 Gram 聚类恢复度（App. A.9）**：追踪激活满足子句的隐层边缘中「被 $\ge 2$ 个子句共用」的边缘占比（Collision Rate），以及对 $G = W_1^\top W_1$ 做 k-means 聚类后相对真实子句划分的成对一致率（Pairwise Agreement）与调整兰德指数（ARI）。
### 实验设计与关键结果

#### 1. 布尔 DNF 任务：个案解纠缠、叠加相图与机制强相关（Sec. 4, Figs. 1–3, Tables A1–A2, pp. 4–6, 17, 19）

- **8 子句** $\times$ **4 字面个案（Fig. 1, Fig. A2, p. 4）**：基线稠密网络含 $h=8$ 神经元，以 $\alpha=2$ 扩张至 16 个稀疏子神经元（相同非零参数量）。测试精度由稠密的 **78.7%** 跃升至随机切分的 **88.7%** 与子句切分的 **99.4%**。可视化首层 Gram 矩阵 $G = W_1^\top W_1$ 可见：稠密模型仅对子句 2、4、6、7 形成了清晰编码，其余子句弥散纠缠；而子句切分 FPE 对全部 8 个子句均形成锐利的块对角「软逻辑与」编码；随机切分虽块结构较弱，但已显著缓解纠缠。
- **特征容量倍增与余弦相似度腰斩（Fig. 3, Tables A1–A2, pp. 6, 19）**：固定原宽度 $h=8$、扫描字面数 $m \in \{12, 24, 32, 40, 60, 80, 100, 128\}$（3–32 子句，5 trials）：
  - 在 32 字面（8 子句）时，总特征容量由稠密 $3.944 \pm 0.409$ 升至 Clause-split $6.977 \pm 0.426$ / Random-split $6.848 \pm 0.568$；在 128 字面（32 子句）时由 $7.699 \pm 1.029$ 飙升至 $16.87 \pm 0.926$（超过 $2\times$！）与 $13.80 \pm 1.037$。
  - 平均神经元余弦相似度在 32 字面时由 $0.291 \pm 0.230$ 降至 $0.150 \pm 0.072$ **/** $0.171 \pm 0.092$；128 字面时由 $0.262 \pm 0.081$ 降至 $0.105 \pm 0.031$ **/** $0.108 \pm 0.027$。
  - 最小二乘回归显示，跨宽度变化时，相对精度增益与「特征容量变化倍数（正相关）」及「余弦相似度变化倍数（负相关）」紧密耦合（Fig. 3c），给出「干扰削减 $\leftrightarrow$ 性能提升」的直接机制关联。
- **二维叠加压力热图与饱和边界（Fig. 2, p. 5）**：固定 8 子句增大神经元数，FPE 增益单调递减（叠加压力缓解）；固定 8 神经元增大子句数，增益先快速上升，但在约 16 子句之后进入平台期（单靠分裂亦难以完全解耦过多子句）；当子句数与神经元数**同步沿对角线放大**时，FPE 增益持续存在（Fig. 2c）。
- **电路级边碰撞与聚类指标（App. A.9, Figs. A7–A8, pp. 31–33）**：10 trials 扫描证实，子句切分 FPE 在整个低中宽度区间持续取得更低的边级碰撞率以及更高的 Gram 聚类成对一致率与 ARI。
#### 2. 真实视觉基准（固定表征）：全面提点且随机切分即生效（Sec. 5.1 & 5.3, Figs. 4, 6, Tables A3–A7, pp. 6–9, 21–22）

在 FashionMNIST（原始展平灰度图）及 frozen CLIP ViT-B/16 特征的 CIFAR-100、ImageNet-100（均用单隐层 MLP）与 ImageNet-1k（5 层 MLP）上（10 trials）：

| 数据集与模型 | 预扩张宽度 $h$ | Dense 精度 | Gram-Split FPE | Random-Split FPE | 关键观察 |
|---|---|---|---|---|---|
| **FashionMNIST**（Table A3, p. 21） | 3 / 4 / 10 | 63.5% / 78.6% / 85.2% | **79.1%** / 83.7% / 86.2% | **79.8%** / 83.8% / 86.1% | $h=3$ 绝对提点 +16.3 pp |
| **CLIP CIFAR-100**（Table A4, p. 21） | 4 / 8 / 32 / 128 | 32.7% / 57.8% / 76.4% / 79.2% | **50.8%** / 65.7% / 77.0% / 79.4% | **51.3%** / 65.9% / 77.1% / 79.3% | $h=4$ 相对提升 +57%；$h=32$ ($\alpha=4$) 等效 $\ge 1.2\times$ 参数稠密模型（Fig. 6a） |
| **CLIP ImageNet-100**（Table A5, p. 22） | 3 / 4 / 8 / 16 | 38.5% / 57.0% / 81.6% / 88.6% | **59.5%** / 71.4% / 84.7% / 89.1% | **60.3%** / 71.5% / 84.7% / 89.2% | $h=3$ 绝对提点 +21.8 pp |
| **CLIP ImageNet-1k**（5L MLP, Table A6, p. 22） | 6 / 8 / 10 / 16 | 13.0% / 23.8% / 30.6% / 46.9% | — | **13.9%** / 25.1% / 31.9% / 47.0% | 1,000 类高维输出交替扩张仍稳步领先 |

- **同步放大特征需求（类别数）与宽度（Fig. 6d, Table A7, pp. 8–9, 22）**：在 CIFAR-100 上构造嵌套的 40/60/80/100 类子集。固定 $h=10$，随类别数由 40 增至 100，FPE 增益从 $+0.82/+0.89$ pp（76.92% $\to$ 77.74%/77.81%）扩大至 $+5.81/+5.90$ **pp**（62.87% $\to$ 68.68%/68.77%）；在 $h=25$ 时，40 类下几乎无增益（$+0.02/+0.15$ pp），而 100 类下仍有 $+0.79/+0.93$ pp（75.26% $\to$ 76.05%/76.19%）。这强有力地证明 **FPE 靶向的是「特征/神经元比（叠加压力）」，而不仅仅是小模型特例**。
- **分裂时机与权重正交性（Fig. 6b–c, p. 9）**：相同 50 轮总预算下，越早执行 FPE 分裂（减少预训练、增加分裂后微调），最终精度越高，说明尽早消除碰撞有助于特征分化；且所有宽度上 $\alpha \in \{2, 4\}$ 的随机 FPE 均持续保持更低的平均权重余弦相似度。
#### 3. 端到端联合表征学习：拯救窄瓶颈坍缩，且 Gram 聚类在特定瓶颈显威（Sec. 5.2, Fig. 5, App. A.7.1, Tables A8–A11, pp. 7–8, 23–25）

- **布尔 DNF + 可训练线性嵌入层** $E$（$z = W_2 \mathrm{ReLU}(W_1 E x + b_1) + b_2$，Tables A8–A9, pp. 24–25）：8 子句下 $h=4$ 由 70.3% 升至 78.2%（Gram）/ 76.3%（Random），至 $h=32$ 仍有 +3 pp 优势（91.6% $\to$ 94.6%/94.4%）。更关键的是，固定 $h=8$ 将子句由 4 增至 32（Table A9），稠密精度跌至 76.6%，而 FPE 始终稳健维持 **+5–7 个百分点**领先（32 子句达 83.7%/84.0%），说明当上游嵌入 $E$ 可协同适应时，FPE 在极高特征数下不再迅速饱和。
- **原始图像 CIFAR-100 + 可训练 3-block VGG 式 CNN 骨干 + MLP**（Tables A10–A11, p. 25）：
  - **嵌入维 256（Table A10）**：$h=4$ 时稠密模型彻底坍缩至随机猜测（$1.0 \pm 0.0\%$），FPE 将其拉升至 $30.9 \pm 3.6\%$**（Gram）** 与 $27.0 \pm 3.8\%$**（Random）**；$h=8$ 时由 $14.1 \pm 6.3\%$ 暴涨至 $48.4 \pm 0.7\%$ **/** $47.9 \pm 0.9\%$；$h=16$ 由 48.0% 升至 50.8%/50.9%。
  - **嵌入维 512（Table A11）**：稠密在 $h=4, 8$ 均坍缩至 $1.0\%$，此时 **Gram-Split 展现出压倒 Random-Split 的巨大优势**：$h=4$ 下 Gram 达 $21.7 \pm 2.6\%$ vs Random 仅 $3.7 \pm 1.3\%$；$h=8$ 下 Gram 达 $42.3 \pm 1.9\%$ vs Random $14.9 \pm 4.4\%$；到 $h=16$ 时二者会合至 $50.4\% / 50.0\%$（vs Dense $13.8\%$）。这说明在端到端高维特征联合演化且瓶颈极端收窄时，Gram 矩阵聚类捕获的相关特征分组具有实质性的优化挽救作用！
#### 4. 深层扩展、动态重连、2:4 硬件稀疏与 DropConnect 机制对照（App. A.8, Figs. A6, Tables A12–A15, pp. 26–30）

- **5/7/9 层深层 MLP 交替扩张（Table A12, p. 26，CIFAR-100 CLIP，**$\alpha=2$**，30 trials）**：在 $h=4$ 时相对提升随深度激增——5 层 **+28%**、7 层 **+34%**、9 层高达 **+104%**；$h=8$ 时为 +2.6% / +11% / +8.7%；$h=16$ 时为 +0.2% / +0.8% / +1.4%。
- **动态掩码重连（RigL-inspired, App. A.8.2, p. 27）**：周期性随机解冻部分权重并重剪等量最小幅值权重，在 $h=4, 8, 16$ 上较一次性随机 FPE 额外提升 **+4.5%、+1.9%、+0.5%**（相对稠密达 +53%、+14%、+3.0%）。
- **2:4 结构化稀疏硬件兼容（Table A13, p. 27）**：在 NVIDIA Ampere 原生加速的 2:4 稀疏模式下（$h=8, \alpha=2$，CIFAR-100），2:4 FPE 达 **61.67%**（+14.42% RI），几乎无损追平无结构随机 FPE（**61.92%**，+14.89% RI），对照稠密基线 53.89%。且权重归属索引仅需 $\log_2 \alpha$ 比特/非零权重（App. A.8.3）。
- **DropConnect 机制消融（App. A.8.4, Fig. A6, Tables A14–A15, pp. 28–30）**：
  - **Single-Mask (非不相交) DropConnect（Table A14）**：与 FPE 同宽度、同单神经元度数、同总非零参数，唯独允许子神经元输入支撑重叠。在 $h=4$ 持平（51.0% vs 50.9%），但在 $h=8, 16$ 落后于 FPE（64.8% vs 65.8%；71.8% vs 72.8%），到 $h=32, 64, 128$ 甚至**劣于稠密基线**（如 $h=32$: 76.0% vs Dense 76.4% vs FPE 77.1%）。
  - **Standard DropConnect（Table A15）**：训练时每步重采样掩码、测试时用稠密缩放权重 $W_{1,\mathrm{TEST}} = p W_1'$。尽管测试时有效非零参数多出数倍，却在**所有宽度上全面低于稠密与 FPE**（$h=4$: 32.2% vs Dense 32.7% vs FPE 51.2%；$h=8$: 54.9% vs 57.8% vs 65.7%；$h=32$: 75.1% vs 76.4% vs 77.0%）。
  - **核心结论**：真正起效的并非「单纯变宽」或「权重随机失活正则」，而是 FPE 的**确定性、不相交输入支撑分配**所带来的特征碰撞削减！
### 假设与局限性

1. **模型规模与架构尚未触及 Transformer 与大语言模型**：作者坦承 FPE 目前是受控机制验证（proof of concept），实验集中于小型 MLP（多数单隐层、最深 9 层）与 3-block CNN 分类头；对于具有残差流、多头注意力、SwiGLU MLP 以及跨层特征复用的现代 Transformer 架构，以及深度方向扩容，尚未给出实证。
2. **强叠加依赖性导致宽模型收益递减**：在固定任务复杂度下，只要基线神经元数足以容纳核心特征，FPE 相对增益迅速收敛至零（如 Table A4 中 CIFAR-100 $h=128$ 仅 +0.1–0.2 pp，Table A6 中 ImageNet-1k $h=16$ 仅 +0.1 pp）。这意味着在真实大模型中，FPE 的价值取决于「大模型是否仍处于持续的强叠加状态」（即任务特征总数远超隐藏宽度的长尾区间）。
3. **理论模型与严格不相交实现之间存在形式落差**：App. A.5 的理论证明为了计算方便采用了**有放回独立抽样**（允许不同神经元支撑重叠，且假定无变量复用的单调只读 DNF），作者自己也注明该推导形式上更贴近非不相交基线（Sec. A.5, p. 18）。然而实证中（Table A14）非不相交基线在 $h \ge 32$ 反而输给稠密基线，唯有严格不相交的 FPE 持续胜出——这说明「不相交支撑保证全输入覆盖（无输入坐标被意外丢弃）+ 子神经元梯度严格解耦」的理论刻画尚待补强。
4. **真实特征分解启发式有限与激活内存开销**：在固定 CLIP 表征上 Gram-split 与 Random-split 几乎无差别，说明简单的 $W_1^\top W_1$ 聚类并未还原自然语义特征（如何利用稀疏自编码器 SAE 指导神经元分裂是极具潜力的后续方向）。同时，尽管非零权重存储保持恒定，前向激活张量内存随 $\alpha$ 线性增加，且真正转化为推理墙钟时间加速仍依赖 2:4 或低稀疏度矩阵乘法内核的工程成熟度。
### 和我的研究有什么关系

本论文是专题 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) 的核心实证锚点之一，直接回应了我们在 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md) 中关于「冗余如何促成低干扰、可复用表征」的根本追问：

1. **严格区分三个常被混为一谈的尺度变量：神经元数量、参数数量与表征维度**：
  - **表征维度（representation dimension,** $d$**）**刻画输入或残差流所处的线性嵌入空间维数，决定了正交/准正交特征向量的几何打包上限（Johnson-Lindenstrauss 引理意义下）；
  - **非零参数数量（parameter count,** $P$**）**刻画突触/连接总预算，决定信息路由带宽与模型显存墙；
  - **神经元数量（neuron count,** $h'$**）**刻画独立非线性阈值门控（ReLU）的物理单元数，决定了网络能同时独立计算多少个非冲突特征通道（Adler et al., 2025）。
D27 干净地固定了 $d$ 与 $P$、单独拨动 $h'$，证明**即使不增加任何突触参数，也不扩张输入维度，单靠把固定突触分散到更多非线性门控单元上，就能实质性提升有效特征容量与任务性能**。
2. **与 D18（Liu, Liu & Gore 2025）和 D19（Guo et al. 2026）的直接对话**：
  - D27 正文多处直接引用了 **D18（Liu, Liu & Gore 2025）**。D18 在稠密玩具模型中提出神经缩放律的本质机制是叠加干扰随瓶颈维数 $m$ 按 $1/m$ 衰减，但在稠密网络里 $m$ 增长与参数量增长是强绑定的；D27 相当于在 D18 的机制上做了一把手术刀式拆分——证明真正抑制叠加干扰的序参量是**有效特征-神经元负载比与单神经元支撑碰撞率**，而非稠密参数总量本身。
  - 结合 **D19（Guo et al. 2026）** 的叠加相变图景（模型随特征数/神经元数比值在单义相、强叠加相与记忆/干扰相之间发生相变），D27 的 Fig. 2c（神经元数 $\times$ 子句数热图）与 Table A7（宽度 $\times$ 类别数）实际上是在用受控结构干预，把处于「强叠加/高干扰相」的窄稠密模型，在不增参数的前提下横向推向更接近「低碰撞/准单义相」的工作区。
3. **与神经科学经典脉络 G06、G19、G21 的跨学科同构**：
  - **G06（Barlow 2001）** 修正了早年的纯压缩冗余削减假说，提出皮层从感觉输入到高层存在剧烈的**神经元数量扩张（expansion）**，其目的不是浪费，而是以极低放电率的「脉冲经济」实现统计去相关与表征清晰化；
  - **G19（Doi & Lewicki 2004）** 从信息论证明，在有限表征资源与噪声约束下，**过完备稀疏编码（overcomplete sparse coding）**比紧致正交编码更能抵抗干扰与信息损失；
  - **G21（Babadi & Sompolinsky 2014）** 精确刻画了小脑颗粒层与嗅觉梨状皮层中「高维稀疏扩张 + 极低突触连接度（固定输入度随机投影）」如何把高重叠输入模式映射到近正交的稀疏神经元群中，从而大幅降低读出干扰。
  - **D27 的 Random-Split FPE 正是 G06 + G19 + G21 生物原则在现代 ReLU 网络上的精准数学与实证对应**：大脑受代谢与轴突体积限制无法构建全连接稠密矩阵（即突触参数预算 $P$ 受限），于是选择把有限突触高度稀疏地分散到海量神经元上（扩张 $h'$ 而非 $P$），哪怕连接高度随机，只要连接稀疏且支撑分散，就能以指数级威力（$\alpha^{-(2k-1)}$）消除特征碰撞！
### 延伸思考

- **【原论文结论】**在严格固定非零参数总量下，通过不相交输入切分与重稀疏化将神经元数量扩张 $\alpha$ 倍（FPE），可将布尔 DNF 期望子句碰撞率压低至 $\alpha^{-(2k-1)}$，同步提高特征容量 $\sum C_i$、降低权重余弦相似度与边级碰撞率，并在布尔逻辑、固定 CLIP 视觉特征、端到端 CNN 联合训练以及 5–9 层深层 MLP 与 2:4 结构化稀疏设置下显著提升高叠加区间的任务精度；而允许支撑重叠的非不相交对照与 DropConnect 对照则无效甚至退化。
- **【我们的推测 1】Transformer MLP 层的「无增参神经元扩张」与 MoE/稀疏 FFN 的统一诠释**：现代大语言模型 Transformer 中 2/3 的参数集中在 FFN（MLP）层，而 SAE 研究已表明 FFN 神经元处于极端叠加态（特征数远超 $d_{\mathrm{ff}}$）。若把 FPE 的思想迁移至 Transformer FFN——固定 $W_{\mathrm{in}}, W_{\mathrm{out}}$ 的非零权重数，将隐藏神经元 $d_{\mathrm{ff}}$ 稀疏扩张 4–8 倍并配以 2:4 硬件稀疏或条件路由——它实际上把**细粒度 Mixture-of-Experts（MoE）**与**稀疏字典/单义神经元架构**纳入了同一理论框架：MoE 的本质收益之一，或许并非单纯「更多总参数」，而是为每个输入 token 提供了更低碰撞、更专职的稀疏神经元通道（减少叠加干扰）。
- **【我们的推测 2】固定参数下的「有效神经缩放律」修正**：若如 D18 所言缩放律由叠加干扰主导，而 D27 表明在固定非零参数 $P$ 下增加稀疏神经元数 $h'$ 可显著降低干扰（例如 Fig. 6a 中 FPE 等效于 $\ge 1.2\times$ 参数的稠密模型），那么经典 Chinchilla/Kaplan 缩放律 $L(P) \propto P^{-\beta}$ 中的前置系数甚至有效指数，可能隐含了「稠密架构下 $h \propto \sqrt{P}$ 的次优绑定」。一旦允许稀疏宽扩张（$h' \gg \sqrt{P}$），在相同显存搬运预算 $P$ 下，Pareto 前沿有望系统性下移。
- **【我们的推测 3】用 SAE 特征引导的「语义手术式 FPE」**：D27 在固定视觉特征上发现 Gram-split 与 Random-split 效果相近，但在端到端 CNN 512 维窄瓶颈（Table A11）中 Gram-split 却以 42.3% 大胜 Random-split 的 14.9%。这暗示一旦切分能对齐真实的共激活特征簇，收益远高于盲目随机分裂。若先用稀疏自编码器（SAE）或激活协方差图谱识别出多义神经元承载的 $K$ 个语义方向，再按这 $K$ 个语义簇的输入归因（attribution）实施定向不相交 FPE 分裂，极可能在复杂自然语言与视觉大模型上实现「既提性能、又直接生成原生单义神经元」的双重突破。
### 阅读指引

- **快速抓主线（15 分钟）**：先读 Abstract 与 Section 1（理解「扩神经元而非参数」为何既是机制可解释性问题也是加速器内存墙问题），看 Fig. 1（p. 4，一目了然的 Gram 矩阵块对角解纠缠），再扫 Section 3（p. 3 的 $\alpha^{-(2k-1)}$ 碰撞直觉）与 Fig. 4、Fig. 6（pp. 7, 9）。
- **深度抠理论与严谨消融（45 分钟）**：精读 Section 2.2 与 Algorithm A1（pp. 2–3, 13，看清重稀疏化 $\Delta = (\alpha-1)hC$ 的细节）、Appendix A.5（p. 18，完整覆盖联合界与碰撞比推导）、Appendix A.8.4（pp. 28–30，Tables A14–A15 证明为何 DropConnect 与非不相交 FPE 都不行）、Appendix A.7.1（Tables A10–A11，留意 CNN 512 维窄瓶颈下 Gram-split 大胜 Random-split 的关键细节）以及 Appendix A.9（pp. 31–33，边级碰撞率与 ARI 电路分析）。
- **避坑提示**：注意正文 p. 3 写多余参数为 $(\alpha-1)C$ 是按单神经元口吻简写，总计多余参数应以 Algorithm A1（p. 13）的 $\Delta = (\alpha-1)h \cdot C$ 为准；同时切勿过度外推至已过参数化的宽网络——本文的强增益严格集中在「特征数远超神经元数」的强叠加区。
### 中英术语表

| 英文术语 | 中文译名 | 本文中的具体含义 |
|---|---|---|
| Fixed Parameter Expansion (FPE) | 固定参数扩张 | 在保持网络非零参数总量 $P$ 严格不变的前提下，将原神经元复制并按不相交输入掩码切分为 $\alpha$ 倍稀疏子神经元的架构变换方法 |
| Polysemantic neuron | 多义神经元 | 同时编码并响应多个无关语义特征的单个隐藏神经元，导致特征间相互干扰 |
| Superposition / Interference | 表征叠加 / 表征干扰 | 特征数量超过可用神经元数量时，多特征被迫共享同一神经元或权重边所引发的梯度冲突与激活串扰 |
| Disjoint edge partitioning | 不相交边切分 | 将单个原神经元的 $d$ 个输入权重坐标划分为 $\alpha$ 个互不重叠的二值掩码子集（$\sum_k m_i^{(k)} = \mathbf{1}_d$），确保同源子神经元不共享输入特征 |
| Re-sparsification | 重稀疏化 | 复制输出层矩阵 $W_2$ 产生 $\Delta = (\alpha-1)hC$ 个多余参数后，按全局最小幅值剪枝使总非零参数恢复至原预算 $P$ 的步骤 |
| Feature channel coding | 特征通道编码 | Adler et al. (2025) 提出的理论视角：抽象特征由共享特定权重符号模式的一组神经元通道编码实现 |
| Soft logical AND | 软逻辑与 | ReLU 神经元通过 4 个正输入权重 + 负偏置 + 正输出权重实现仅当全部 4 个子句字面激活时才发放的门控机制 |
| Feature capacity ($C_i$) | 特征容量 | Scherlis et al. (2022) 定义的单特征独占表征空间占比 $(W_{\cdot,i}\cdot W_{\cdot,i})^2 / \sum_j (W_{\cdot,i}\cdot W_{\cdot,j})^2$，越大说明叠加干扰越低 |
| First-layer Gram matrix ($G = W_1^\top W_1$) | 首层权重 Gram 矩阵 | 刻画第一层权重在输入特征空间中内积结构的对称矩阵，块对角化程度直接反映特征解纠缠水平 |
| 2:4 structured sparsity | 2:4 结构化稀疏 | 每 4 个连续权重中恰好保留 2 个非零值的半结构化稀疏模式，受 NVIDIA Ampere 等现代加速器原生硬件加速支持 |
| Edge-level collision rate | 边级碰撞率 | 隐层电路分析中同时被 $\ge 2$ 个不同子句计算所共用的隐藏层边缘占比，越低表示电路分离越干净 |
