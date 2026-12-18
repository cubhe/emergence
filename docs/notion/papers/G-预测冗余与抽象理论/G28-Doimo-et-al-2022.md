# G28｜Doimo et al. 2022｜Redundant representations help generalization in wide neural networks｜冗余表征如何助力宽神经网络泛化

> Notion 原页：https://www.notion.so/43a51f3253a9815e9140fa79ef6ef80a

> 🧭 **核心问题**：当过参数化深度神经网络达到训练集零误差插值后，继续增宽为何还能打破经典偏差-方差权衡、使泛化误差以 $W^{-1/2}$ 持续下降？网络内部究竟形成了怎样的表征结构来支撑这种「良性过拟合」？
> **Core Question**: Once an over-parameterized deep neural network interpolates its training data with zero error, why does further widening continue to reduce generalization error as $W^{-1/2}$ in defiance of the classical bias-variance trade-off, and what internal representational structure drives this benign overfitting?

### 基本信息

- **英文标题**：Redundant representations help generalization in wide neural networks
- **中文标题**：冗余表征如何助力宽神经网络泛化
- **作者**：Diego Doimo, Aldo Glielmo, Sebastian Goldt, Alessandro Laio（SISSA 国际高等研究院；Aldo Glielmo 兼署意大利银行）
- **年份**：2022（arXiv 首版 2021-06-07，v4 修订版 2023-04-29）
- **会议或期刊**：36th Conference on Neural Information Processing Systems (NeurIPS 2022) / Advances in Neural Information Processing Systems 35 (2022)
- **发表状态**：NeurIPS 2022 正式发表（全文 19 页：正文 pp. 1–10、参考文献 pp. 10–13、Checklist pp. 13–14、附录 A–B pp. 15–19）
- **DOI / arXiv**：arXiv:2106.03485v4 ｜ DOI: 10.52202/068431-1429
- **原文链接**：[arXiv 摘要页](https://arxiv.org/abs/2106.03485) ｜ [arXiv PDF](https://arxiv.org/pdf/2106.03485.pdf)
- **代码 / 项目主页**：[GitHub: diegodoimo/redundant_representation](https://github.com/diegodoimo/redundant_representation)（原文 Sec. 2.2, p. 4）
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读 PDF、原文 PDF 折叠附件与完整中文深度解读。
- **专题导航**：[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) ｜ [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
> 📎 *pdf: `G28-doimo-2021-redundant-representations-wide-nn-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G28-doimo-2021-redundant-representations-wide-nn.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(§1, Fig. 1, pp. 1–3)*

**中文**：深度神经网络（DNN）在参数量远超训练样本数、足以实现零训练误差插值（interpolation）后，继续增加网络宽度反而会持续改善测试性能，这直接违背了经典的偏差-方差权衡（bias-variance trade-off），被称为**良性过拟合（benign overfitting）**。尽管隐式偏置（implicit bias）与可解模型理论已取得诸多进展，但一个核心实证问题依然悬而未决：在真实深度网络（如 Wide-ResNet、DenseNet）的训练终点，其内部表征究竟发生了什么结构变化，使得测试误差超过插值阈值后仍按 $\text{error} - \text{error}_\infty \propto W^{-1/2}$ 持续衰减？作者从**末层隐藏表征（last hidden layer representation）**切入，提出了一个极为直观的「克隆假说（clone mechanism）」（Fig. 1c）：当网络较窄（$W < W^*$）时，新增神经元用于拟合数据中的新特征；而当宽度超过临界值 $W^*$ 后，额外神经元不再去过拟合无关噪声特征，而是复制（clone）已有任务相关特征的统计独立估计。末层由此分裂为越来越多携带相同信息、仅相差不相关随机噪声的等价子群体（**clones**），网络在预测时相当于对 $n = W / w_c^*$ 个克隆做**隐式集成平均（implicit ensembling）**，自然产生 $n^{-1/2} \propto W^{-1/2}$ 的误差衰减。

**English**: Over-parameterized deep neural networks (DNNs) achieve zero training error yet continue improving test accuracy as width grows well beyond the interpolation threshold—defying the classical bias-variance trade-off in a phenomenon termed **benign overfitting**. Despite progress on SGD's implicit bias and solvable models, a concrete empirical question remains: what internal representational structure emerges inside realistic deep networks (e.g., Wide-ResNet, DenseNet) that causes test error to keep decaying as $\text{error} - \text{error}_\infty \propto W^{-1/2}$ past interpolation? Probing the **last hidden layer representation**, the authors propose a clean **clone mechanism** (Fig. 1c): below a critical width $W^*$, adding neurons fits new features of the data; beyond $W^*$, additional neurons stop overfitting task-irrelevant patterns and instead replicate already-learned salient features with statistically independent noise. The final layer thus partitions into $n = W / w_c^*$ equivalent sub-representations (**clones**), allowing a single wide network to perform **implicit ensembling** and reduce error at the Monte Carlo rate $n^{-1/2} \propto W^{-1/2}$.

#### 02. 核心方法 / Method *(§2, Eqs. 1–2, App. A, pp. 3–4, 15)*

**中文**：研究横跨四类架构与数据集（§2.1，App. A）：（1）**pMNIST**（MNIST 投影到前 10 个主成分做奇偶二分类），采用 5 层全连接网络 FC5（4 个等宽隐藏层，最大 $W = 512$，hinge loss + Adam，权重衰减 $10^{-2}$，5000 epochs）；（2）**CIFAR-10 / CIFAR-100** 上的 **Wide-ResNet-28**（$\text{WR28-}n$，末层宽度 $W = 64\cdot n$，CIFAR-10 最大 $\text{WR28-8}$ 即 $W = 512$，CIFAR-100 最大 $\text{WR28-16}$ 即 $W = 1024$）与 **DenseNet40-BC**（$c \in \{16, 32, 64, 128, 256\}$，$W = 5.5\cdot c$，最大 $W = 1408$），使用 SGD + momentum 0.9 + 余弦退火 + 权重衰减（典型 $5\times 10^{-4}$）；（3）**ImageNet** 上的全层按比例扩宽 **ResNet50**（$c \in \{0.25, 0.5, 1, 2, 4\}$，$W = 2048\cdot c$，最大 $W = 8192$，混合精度训练 120 epochs）。核心探测实验由三项无微调诊断组成（§2.2, §3）：（1）**随机子块截断（Chunking）**：从最宽网络末层随机保留 $w_c$ 个神经元并置零其余神经元且**不做任何微调**（每宽度采样 500 个子块），对照独立训练的同宽网络及 20 个最宽网络集成的渐近误差 $\text{error}_\infty$（DenseNet40 为 10 个，ResNet50-4 为 4 个）；（2）**线性重构解释方差（Eq. 1）**：用岭回归（$\lambda = 10^{-8}$）拟合 $\hat{x}^{(W)} = A x^{(w)}$，以方差加权 $R^2$ 评估子块重构全层的能力，并对照 TwoNN 估计的末层内禀维度（ID）；（3）**残差平均相关性（Eq. 2）**：计算残差相关矩阵 $\rho_{ij} = C_{ij} / \sqrt{C_{ii} C_{jj} + 10^{-8}}$ 的非对角绝对值均值（跨 100 个随机子块平均），检验克隆间误差是否退化为独立随机噪声。

**English**: The study spans four architecture–dataset pairs (§2.1, App. A): (1) **pMNIST** (parity classification on top-10 MNIST PCs) with 5-layer fully connected nets FC5 ($W$ up to 512, hinge loss, Adam, weight decay $10^{-2}$, 5000 epochs); (2) **CIFAR-10/100** with **Wide-ResNet-28** ($\text{WR28-}n$, $W = 64\cdot n$, up to $W = 512$ on CIFAR-10 and $W = 1024$ on CIFAR-100) and **DenseNet40-BC** ($W = 5.5\cdot c$, up to $W = 1408$), trained with SGD + momentum 0.9 + cosine schedule + weight decay ($5\times 10^{-4}$); (3) **ImageNet** with uniformly widened **ResNet50** ($W = 2048\cdot c$, up to $W = 8192$, 120 epochs). Three zero-finetuning diagnostics probe the final hidden layer (§2.2, §3): (1) **Random Chunking**, retaining $w_c$ randomly chosen neurons and zeroing the rest without retraining (500 draws per $w_c$) against full networks and ensemble asymptote $\text{error}_\infty$ (20 models for FC5/WR28, 10 for DenseNet40, 4 for ResNet50-4); (2) **Linear Reconstruction** $R^2$ **(Eq. 1)** via ridge regression ($\lambda = 10^{-8}$) $\hat{x}^{(W)} = A x^{(w)}$, reporting variance-weighted $R^2$ alongside intrinsic dimension (ID); and (3) **Residual Mean Correlation (Eq. 2)**, averaging $|\rho_{ij}| = |C_{ij}|/\sqrt{C_{ii} C_{jj} + 10^{-8}}$ over off-diagonal entries (100 random chunks) to test whether inter-chunk residuals reduce to uncorrelated noise.

#### 03. 关键证据 / Key Evidence *(§3, Figs. 1–7, Table 1, pp. 2, 4–8, 15)*

**中文**：（1）**跨架构与任务的** $W^{-1/2}$ **与** $w_c^{-1/2}$ **同步标度律（Figs. 1b, 2–3）**：在 pMNIST（FC5）、CIFAR-10（WR28 与 DenseNet40）与 CIFAR-100（WR28）上，完整网络的超额测试误差均近似按 $\text{error} - \text{error}_\infty \propto W^{-1/2}$ 衰减。从最宽网络随机抽取大小 $w_c$ 的子块时，在低于临界宽度 $w_c^*$ 时误差下降快于 $w_c^{-1/2}$，而一旦 $w_c \ge w_c^*$，单个随机子块的测试误差曲线几乎与从零独立训练的同宽完整网络重合，并遵循相同的 $w_c^{-1/2}$ 幂律。（2）**冗余克隆的三大定量特征（Fig. 4）**：当子块超过临界克隆尺寸（正文 §3 报告 $w_c^* \approx 50$ [pMNIST]、$100$ [CIFAR-10 WR28]、$200$ [CIFAR-100 WR28]；Fig. S5 精细标定为 $64$、$128$ 与 DenseNet40 的 $170/250$）时，三条判据同时满足：（i）**零训练误差插值**：仅靠 $w_c > w_c^*$ 的随机子块即可近 100% 拟合训练集；（ii）**近乎完美的线性重构**：$R^2$ 在极小宽度（$w_c < 6 / 20 / 60$）线性陡升后迅速饱和趋近 1，反映末层极低的内禀维度（pMNIST $\text{ID}=2$、CIFAR-10 $\text{ID}=12$、CIFAR-100 $\text{ID}=14$，远小于 $w_c^*$）；（iii）**残差去相关**：$w_c < w_c^*$ 时残差大且高度相关（遗漏关键特征），而 $w_c > w_c^*$ 后残差平均相关性骤降至接近 0，证实任意两个克隆仅相差近似独立的随机噪声。（3）**正则化与插值的双重必要性（Figs. 6–7, Fig. S3）**：在 CIFAR-10 上去掉权重衰减（WR28-8 与 DenseNet40）后，子块误差不再服从 $w_c^{-1/2}$，残差平均相关性全程维持高位几乎不降；在 ImageNet 上将 ResNet50 扩宽至 $W = 8192$（top-1 测试准确率从 67.0% 升至 79.5%，Table 1），由于训练 top-1 误差仍高达 $\sim 8\%$（未达插值），同样观测不到 $w_c^{-1/2}$ 标度与残差去相关，4096 神经元子块仍不足以重构全部任务相关变化。

**English**: (1) **Matched** $W^{-1/2}$ **and** $w_c^{-1/2}$ **Scaling (Figs. 1b, 2–3)**: Across pMNIST (FC5), CIFAR-10 (WR28, DenseNet40), and CIFAR-100 (WR28), full networks obey $\text{error} - \text{error}_\infty \propto W^{-1/2}$. Random chunks of size $w_c$ from the widest network decay steeper than $w_c^{-1/2}$ below $w_c^*$, then match the accuracy and $w_c^{-1/2}$ scaling of independently trained full networks of width $W = w_c$ for $w_c \ge w_c^*$. (2) **Three Quantitative Signatures of Clones (Fig. 4)**: Beyond the critical clone size ($w_c^* \approx 50$ for pMNIST, $\sim 100$ for CIFAR-10 WR28, $\sim 200$ for CIFAR-100 WR28 in §3; refined in Fig. S5 as $64$, $128$, and $170/250$ for DenseNet40), three signatures co-occur: (i) **Zero-error interpolation** by random chunks alone; (ii) **Near-perfect linear reconstruction** ($R^2 \to 1$ well below $W$, after linear growth for $w_c < 6/20/60$), grounded in low intrinsic dimension ($\text{ID} = 2, 12, 14$, far below $w_c^*$); and (iii) **Residual decorrelation**, where mean off-diagonal residual correlation drops to near zero above $w_c^*$. (3) **Dual Necessity of Regularization and Interpolation (Figs. 6–7, Fig. S3)**: Removing weight decay on CIFAR-10 (WR28-8 and DenseNet40) destroys $w_c^{-1/2}$ chunk scaling and keeps residual correlation persistently high throughout training. Likewise, on ImageNet, even a 4×-widened ResNet50 ($W = 8192$, top-1 test accuracy rising from 67.0% to 79.5%, Table 1) retains $\sim 8\%$ training error (non-interpolating), exhibits steeper-than-$w_c^{-1/2}$ chunk decay, and shows no residual decorrelation.

#### 04. 进一步发现 / Further Findings *(§3–§4, Fig. 5, App. B Figs. S1–S5, pp. 6–7, 9–10, 16–19)*

**中文**：（1）**克隆形成的两阶段训练动力学（Fig. 5, Figs. S1–S2）**：在 WR28-8（CIFAR-10）上，**阶段一（0–160 epochs）**残差平均相关性持续下降（$w_c > 64$ 尤为显著），贡献绝大部分测试误差下降，直至第 160 epoch 完整网络达到零训练误差；**阶段二（160–180 epochs）**完整网络训练误差已为零、残差相关性已稳定，继续训练使克隆子块（$w_c = 128, 256$）的训练误差进一步压降至零，测试误差仍小幅改善；180 epoch 后两者同步饱和。CIFAR-100（Fig. S1）复现了相同动力学：第 150 epoch 完整网络训练误差已 $< 0.1\%$，但直至第 185 epoch 测试误差仍从 $0.194$ 降至 $0.1765$，同步伴随着 $128/256$ 尺寸子块训练误差跌破 $0.5\%$。（2）**全局过参数化而非仅末层加宽（§4, Fig. S4）**：在 DenseNet40 末层加入 $1\times 1$ 卷积瓶颈锁死末层为 128 通道、仅扩宽全部中间层时（Fig. S4a），测试误差仍按 $w_c^{-1/2}$ 衰减且克隆尺寸大幅缩至 $w_c^* \approx 16$（训练误差 $< 5\times 10^{-3}$，$w_c=16$ 时 $R^2=0.912$，$w_c=32$ 时 $0.98$）；反之仅扩宽窄网络 WR28-1 的末层时（Fig. S4b），测试误差几乎平坦不变。这证明克隆涌现依赖**全网络容量**。（3）**交叉熵偏差-方差峰值与自发 Dropout 稳定性（§4, Fig. S5）**：采用 Yang et al. (2020) 方法（5 个互不相交的 10,000 样本子集 $\times 4$ 次重复 = 20 轮训练）分解交叉熵测试损失，发现方差在 $W_{\text{peak}} = 32$（CIFAR-10 WR28）、$64$（CIFAR-100 WR28）与 $88$（CIFAR-10 DenseNet40）处达峰后随宽度单调下降；克隆临界尺寸 $w_c^*$（$64$、$128$、$170/250$）恰好约等于 $2 W_{\text{peak}}$，与完整网络插值宽度高度吻合，且在**无 Dropout** 的条件下自发实现了类似 $\epsilon$-dropout stability 的鲁棒性。

**English**: (1) **Two-Stage Training Dynamics of Clone Formation (Fig. 5, Figs. S1–S2)**: On WR28-8 (CIFAR-10), **Phase 1 (epochs 0–160)** steadily lowers residual mean correlation (especially for $w_c > 64$) and accounts for most test-error improvement until the full network reaches zero training error at epoch 160; **Phase 2 (epochs 160–180)** drives clone subsets ($w_c = 128, 256$) to zero training error alongside a modest test-error drop before both saturate after epoch 180. CIFAR-100 (Fig. S1) mirrors this: past epoch 150 (full train error $< 0.1\%$), test error falls from $0.194$ to $0.1765$ through epoch 185 as $128/256$-neuron chunks drop below $0.5\%$ training error. (2) **Whole-Network Over-Parameterization vs. Last-Layer Width (Fig. S4)**: Fixing DenseNet40's final layer to 128 channels via a $1\times 1$ conv bottleneck while widening intermediate layers preserves $w_c^{-1/2}$ scaling and compresses clone size to $w_c^* \approx 16$ (train error $< 5\times 10^{-3}$, $R^2 = 0.912$ at 16, $0.98$ at 32; Fig. S4a). Conversely, widening only the final layer of narrow WR28-1 yields flat test error (Fig. S4b), confirming whole-network capacity is essential. (3) **Bias-Variance Peak & Spontaneous Dropout Stability (Fig. S5)**: Cross-entropy bias-variance decomposition (Yang et al., 2020; 5 disjoint 10k subsets $\times$ 4 repeats = 20 runs) shows variance peaking at $W_{\text{peak}} = 32$ (CIFAR-10 WR28), $64$ (CIFAR-100 WR28), and $88$ (CIFAR-10 DenseNet40) before decreasing with width. Clone onset ($w_c^* = 64, 128, 170/250$) sits consistently at $\approx 2 W_{\text{peak}}$, aligning with interpolation and yielding spontaneous $\epsilon$-dropout stability without explicit dropout.

#### 05. 假设与局限 / Assumptions and Limitations *(§3–§4, Figs. 6–7, App. B, pp. 7–10, 17–19)*

**中文**：（1）**缺乏第一性原理的理论推导**：论文借用平均场「去噪解（denoising solutions）」与独立集成 $n^{-1/2}$ 类比来解释 $W^{-1/2}$ 衰减，但未从带权重衰减的 SGD 动力学严格推导出权重衰减为何消除残差相关性，也未解析阐明为何无权重衰减的 NTK/平均场（Geiger et al., 2020）呈 $W^{-1}$ 而带权重衰减的特征学习呈 $W^{-1/2}$（§4）。（2）**高度依赖「插值 + 显式权重衰减」双重前提**：在非插值大规模任务（如 ImageNet ResNet50-4 即使 $W = 8192$ 仍有 $\sim 8\%$ 训练误差，以及单轮预训练的现代 LLM）或无权重衰减设定中，克隆冗余与 $w_c^{-1/2}$ 标度均消失，无法直接解释非插值缩放律。（3）**仅探测末层线性重构与随机子块**：分析局限于末层随机子块，未追踪中间层克隆如何逐层演化，也未检测单个神经元间是否存在离散功能聚类（cliques）或成对克隆拓扑。（4）**架构与任务范围受限**：仅覆盖 MLP 与经典 CNN 的视觉监督分类，尚未拓展至 Transformer 或生成式预训练模型。

**English**: (1) **Phenomenological Rather Than First-Principles Theory**: Invoking mean-field 'denoising solutions' and $n^{-1/2}$ ensembling intuition, the paper does not derive from weight-decayed SGD dynamics why weight decay suppresses residual correlation, nor why feature learning with weight decay gives $W^{-1/2}$ while unregularized NTK/mean-field analyses (Geiger et al., 2020) yield $W^{-1}$ (§4). (2) **Strict Dependence on Interpolation and Weight Decay**: Clone redundancy and $w_c^{-1/2}$ scaling disappear without weight decay (Figs. 6, S3) and whenever interpolation is not reached—as on ImageNet ResNet50-4 ($\sim 8\%$ training error even at $W = 8192$, Fig. 7)—limiting applicability to under-interpolating foundation-model pretraining. (3) **Final-Layer Focus & Unstructured Random Subsets**: Diagnostics examine only linear reconstructions of final-layer random chunks, leaving layer-by-layer redundancy propagation and discrete neuron-level clique topology unexplored. (4) **Limited Architecture and Task Scope**: Experiments are restricted to MLPs and CNNs on supervised vision classification, leaving Transformers and generative models untested.

#### 06. 延伸解读 / Research Commentary *(Synthesis · G06, G18–G21, G23, D26)*

**中文**：【原论文结论】在存在权重衰减且达到零训练误差插值的宽深度网络中，末层超过临界宽度 $w_c^*$ 后自发分化为 $n = W/w_c^*$ 个携带相同低维信息、残差统计独立的「克隆」子表征，通过隐式集成平均驱动泛化误差按 $W^{-1/2}$ 持续下降，从而为良性过拟合提供了一条具象的表征级机制。【延伸解读】置于我们论文库的 G 组冗余脉络中，G28 精准填补了从生物神经编码到现代深度学习标度律的缺口：G06（Barlow 2001）反思「冗余削减」并强调皮层扩张通过冗余让统计规律显式可辨识，G19（Doi & Lewicki 2004）证明过完备编码抗神经噪声，G18、G20、G21、G23 分别刻画了分布式计数精度极限、冗余加速学习、稀疏扩张分离流形与多刺激消歧；而 G28 锁定了**后插值阶段的统计去噪冗余**，并以 Fig. S4 证明克隆独立性必须靠全网络容量铸就而非单靠读出层加宽。更进一步，将 G28 与 D26（Dravid et al. 2026）并置，恰好勾画出专题页「从冗余到涌现」的**两极相图**：当有效数据特征数饱和于网络容量之下（插值态，G28），新增宽度复制已有特征形成克隆降方差；当数据特征数持续超过神经元数（永续叠加态 $A(N) > N$，D26），新增宽度则被长尾叠加特征吞噬，单义共享神经元仅呈亚线性 $N^{1/\beta}$ 增长并发生选择性极化。

**English**: [Paper Conclusion] In wide, weight-decayed DNNs that reach zero training error, the final hidden layer spontaneously splits beyond a critical width $w_c^*$ into $n = W/w_c^*$ statistically independent 'clones' of the same low-dimensional data manifold, driving a $W^{-1/2}$ test-error decay via implicit ensembling and offering a concrete representational mechanism for benign overfitting. [Research Commentary] Within our G-group redundancy lineage, G28 links classic neural-coding principles to modern scaling laws: whereas G06 (Barlow 2001) revisited redundancy for making statistical regularities explicit, G19 (Doi & Lewicki 2004) showed overcomplete denoising, and G18/G20/G21/G23 analyzed counting accuracy, learning-speed boosts, sparse-expansion separability, and multi-stimulus disambiguation, G28 isolates **post-interpolation statistical denoising redundancy**—and Fig. S4 proves whole-network over-parameterization (not readout width alone) is needed to synthesize independent clones. Juxtaposing G28 with D26 (Dravid et al. 2026) maps the two-regime phase diagram of 'From Redundancy to Emergence': when effective features saturate below width (interpolating regime, G28), extra width clones existing features to cut variance; when active features outnumber neurons ($A(N) > N$, persistent superposition, D26), extra width absorbs tail features while monosemantic Rosetta Neurons scale only sublinearly as $N^{1/\beta}$ and polarize in selectivity.

</details>

---

### 一句话结论

Doimo 等人（NeurIPS 2022）证明，在采用权重衰减并训练至零误差插值的宽深度网络中，末层隐藏表征超过临界尺寸 $w_c^*$ 后会自发分化为约 $n = W / w_c^*$ 个携带相同低维信息、误差统计独立的**克隆（clones）**，单模型借此对冗余子表征执行隐式集成平均，从而在过参数化区以 $W^{-1/2}$ 持续降低测试误差。

### 这篇论文在回答什么问题

现代深度神经网络（DNN）在参数规模远超训练样本数、足以完美插值（甚至记忆随机标签）之后，继续增大宽度反而持续提升泛化能力，这打破了经典的 U 形偏差-方差权衡，被称为**良性过拟合（benign overfitting）**或双下降（double descent）的过参数化改善区。

尽管前人从随机梯度下降（SGD）的隐式偏置、神经正切核（NTK）或随机特征可解模型角度刻画了过参数化泛化，但在**真实深度网络的特征学习（feature learning）与权重衰减设定下**，仍有三个核心问题缺乏具象的表征级解释：

1. 为什么在跨越插值阈值之后，宽网络（如 Wide-ResNet、DenseNet）的超额测试误差 $\text{error}(W) - \text{error}_\infty$ 会持续按近似 $W^{-1/2}$ 幂律下降？
2. 超过插值所需最小宽度 $W^*$ 的那部分「多余神经元」到底在学什么——它们是在拟合训练集的无关细节，还是在组织某种特定几何结构？
3. 这种内部表征结构在训练过程中何时涌现？它对显式正则化（权重衰减）、零训练误差插值以及中间层宽度有怎样的因果依赖？
### 核心想法与数学方法

#### 1. 「克隆机制」与 $W^{-1/2}$ 隐式集成直觉（§1, Fig. 1, pp. 1–3）

作者的核心洞见极其清晰：考虑将同一训练任务在独立初始化与 SGD 随机性下训练 $m$ 个宽度为 $w_c^*$ 的独立模型并做集成平均，由于各模型预测误差近似独立，集成统计误差按 $m^{-1/2}$ 衰减。如果一个宽度为 $W$ 的**单一**深度网络在末层隐藏表征中能自发演化出

$$
n = \frac{W}{w_c^*}
$$

个互为等价拷贝、但携带**统计独立残差噪声**的神经元子集（作者称为**克隆, clones**），那么线性分类头对全层 $W$ 个神经元加权求和的过程，本质上就等价于对 $n$ 个独立估计量做隐式集成平均，从而使超额泛化误差按中心极限定理标度率衰减：

$$
\text{error}(W) - \text{error}_\infty \propto n^{-1/2} \propto W^{-1/2}
$$

其中 $\text{error}_\infty$ 经验上由最宽网络的大规模独立集成（20 个最宽模型；DenseNet40 为 10 个，ResNet50-4 为 4 个）的平均测试误差来近似。

#### 2. 随机子块截断（Random Chunking）探测实验（§3, pp. 2, 4）

为直接检验单一宽网络末层是否真的可分解为若干等价子表征，作者提出**零微调子块截断实验**：

- 给定已训练好的最宽网络（末层宽度 $W$），随机抽取 $w_c$ 个末层神经元构成一个**子块（chunk）**；
- 将末层其余 $W - w_c$ 个神经元的激活直接置零，**完全不微调任何权重**（保持之前所有层和输出层权重不变）；
- 对每个 $w_c$ 独立采样 500 个随机子块，测量平均训练误差与测试误差，并与从零独立训练的同宽完整网络（宽度 $W = w_c$）直接对比。
若网络末层确实由独立克隆构成，则当 $w_c$ 超过临界克隆尺寸 $w_c^*$ 后，随机子块的表现应与同宽完整网络几乎一致，且遵循相同的 $w_c^{-1/2}$ 误差衰减律。

#### 3. 线性重构 $R^2$ 与残差相关性统计检验（§2.2, Eqs. 1–2, pp. 3–4）

仅看分类误差还不足以证明任意两个子块携带「相同信息 + 统计独立噪声」。作者为此设计了严格的线性重构与残差统计诊断：

1. **线性映射重构全层表征（Eq. 1）**：从完整末层激活 $x^{(W)} \in \mathbb{R}^W$ 中随机取大小为 $w$ 的子块激活 $x^{(w)} \in \mathbb{R}^w$，通过岭回归（正则系数固定为 $10^{-8}$）求解 $W \times w$ 线性矩阵 $A$ 以最小化重构均方误差 $\|x^{(W)} - \hat{x}^{(W)}\|_2^2$：
$$
\hat{x}^{(W)} = A x^{(w)}
$$

以各输出坐标的方差加权平均 $R^2$ 衡量信息完整度（当 $R^2 \approx 1$ 时，说明子块已完整捕获全层数据流形的主要变化方向）。

1. **残差协方差与平均非对角相关性（Eq. 2）**：记重构残差为 $r = x^{(W)} - \hat{x}^{(W)}$，计算其 $W \times W$ 协方差矩阵 $C_{ij}$，并构造带数值稳定项的残差相关矩阵：
$$
\rho_{ij} = \frac{C_{ij}}{\sqrt{C_{ii} C_{jj} + 10^{-8}}}
$$

作者定义**平均相关性（mean correlation）**为所有非对角元素绝对值的均值 $\frac{1}{W(W-1)}\sum_{i\neq j} |\rho_{ij}|$（在 100 个随机子块上取平均）：

- 若 $w_c < w_c^*$：子块遗漏了任务相关的系统性特征，这些缺失特征会在多个未选中神经元中同步产生系统性残差，导致残差幅度大且**平均相关性高**；
- 若 $w_c \ge w_c^*$：子块已完整覆盖低维数据流形，残差退化为各神经元上互不相关的微小随机噪声，导致$R^2 \to 1$ **且残差平均相关性趋近于 0**。
#### 4. 实验模型与训练配置（§2.1, App. A, Table 1, pp. 3, 15）

- **pMNIST + FC5**：将 MNIST 投影至前 10 个主成分进行奇偶二分类（沿用 Geiger et al. 2020 协议），4 个等宽隐藏层（最宽 $W=512$），hinge loss，Adam，batch size 256，lr $10^{-3}$，weight decay $10^{-2}$，5000 epochs。
- **CIFAR-10 / CIFAR-100 + Wide-ResNet-28（WR28-**$n$**）**：末层全局平均池化后宽度 $W = 64n$。CIFAR-10 覆盖 $n \in \{0.25, 0.5, 1, 2, 4, 8\}$（最宽 $W=512$），CIFAR-100 覆盖 $n \in \{1, 2, 4, 8, 16\}$（最宽 $W=1024$）；SGD（momentum 0.9，batch size 128，余弦退火 lr 0.1，200 epochs），权重衰减 $5\times 10^{-4}$（CIFAR-100 对 $n=\{1,2,4,8,16\}$ 分别取 $\{10,7,5,5,5\}\times 10^{-4}$）及网格搜索的 label smoothing。
- **CIFAR-10 + DenseNet40-BC**：输入通道数 $c = 2k \in \{16, 32, 64, 128, 256\}$，末层特征数 $W = 5.5c$（最宽 $W=1408$），weight decay $5\times 10^{-4}$，label smoothing $0.05$。
- **ImageNet + ResNet50-**$c$：将 stem 之后**所有层**通道数统一乘以 $c \in \{0.25, 0.5, 1, 2, 4\}$，使末层池化后宽度为 $W = 2048c$（最宽 $W = 8192$，是标准 Wide-ResNet50-2 末层宽度的 4 倍）；混合精度训练 120 epochs，总 batch size 1024，weight decay $4\times 10^{-5}$，label smoothing 0.1。
### 实验设计与关键结果

#### 1. 完整网络与随机子块的 $W^{-1/2} / w_c^{-1/2}$ 标度律（Figs. 1b, 2–3, Table 1, pp. 2, 4–5, 15）

- 在 pMNIST（FC5）、CIFAR-10（WR28 与 DenseNet40，最高测试准确率分别达 **96.1%** 与 **96.0%**）以及 CIFAR-100（WR28，最高测试准确率 **81.9%**）上，完整网络的超额测试误差 $\text{error} - \text{error}_\infty$ 均稳定服从近似 $W^{-1/2}$ 衰减（Fig. 2）。
- 对最宽网络做无微调随机截断（Fig. 1b, Fig. 3）呈现清晰的两区相变：当 $w_c < w_c^*$ 时，子块测试误差衰减**快于** $w_c^{-1/2}$（新增神经元在补齐缺失特征）；而当 $w_c \ge w_c^*$ 时，随机子块的测试误差不仅与从零训练的同宽完整网络（$W = w_c$）高度贴合，而且沿着完全相同的 $w_c^{-1/2}$ 幂律下降。
#### 2. 冗余克隆的三大定量判据与低内禀维度（Fig. 4, pp. 5–6）

在 pMNIST（$W=512$）、CIFAR-10 WR28（$W=512$）与 CIFAR-100 WR28（$W=1024$）上，克隆态由三条互锁的经验特征共同定义：

1. **随机子块即可零误差插值（Fig. 4a–c）**：当 $w_c > w_c^*$（正文 §3 给出经验阈值 $w_c^* \sim 50$ [pMNIST]、$100$ [CIFAR-10]、$200$ [CIFAR-100]；附录 Fig. S5 精细标定为 $64$、$128$ 及 DenseNet40 的 $170/250$），仅凭随机保留的子块即可在训练集上达到近 100% 准确率。
2. **极少神经元即可近乎完美线性重构全层（Fig. 4d–f 蓝线）**：当 $w_c$ 极小时（pMNIST $< 6$、CIFAR-10 $< 20$、CIFAR-100 $< 60$），$R^2$ 随 $w_c$ 近似线性陡升；随后在远小于 $W$ 的 $w_c^*$ 附近便迅速逼近 $R^2 \approx 1$。作者指出其几何根源在于末层极低的**内禀维度（Intrinsic Dimension, ID**，按 Ansuini et al. 2019 测算）：pMNIST 仅为 **2**，CIFAR-10 为 **12**，CIFAR-100 为 **14**，均远小于 $w_c^*$，为克隆尺寸提供了几何下界。
3. **残差平均相关性坍塌至零（Fig. 4d–f 绿线）**：$w_c < w_c^*$ 时残差不仅大而且强相关；跨过 $w_c^*$ 后，非对角残差平均相关性骤降至接近 0，直接验证了不同克隆之间的差异确实可视为统计独立随机噪声。
#### 3. 克隆形成的两阶段训练动力学（Fig. 5, Figs. S1–S2, pp. 6–7, 16–17）

追踪 WR28-8 在 CIFAR-10 上整个 200 epoch 训练轨迹（Fig. 5）揭示了极其清晰的两阶段涌现动力学：

- **第一阶段（Epoch 0–160）：流形对齐与残差去相关**。随着训练推进，不同尺寸子块的残差平均相关性持续下降（$w_c > 64$ 降幅尤为明显），至第 160 epoch 达到底部且此后不再显著变化；与此同时，完整网络恰好在第 160 epoch 达到零训练误差，这一阶段贡献了绝大部分的测试误差下降。
- **第二阶段（Epoch 160–180）：克隆精细化与额外泛化收益**。完整网络已实现零训练误差，但此时尺寸为 64–256 的子块仍有非零训练误差（例如第 150 epoch 时 $w_c=64$ 的训练误差仍与测试误差相当）。继续训练 20 个 epoch 后，$w_c = 128, 256$ 的克隆子块训练误差陆续压降至**精确为零**，$w_c = 64$ 进入平台期；**在此 160–180 epoch 窗口内，完整网络的测试误差仍在持续小幅下降**！第 180 epoch 所有克隆定型后，测试误差亦停止改善。
- **CIFAR-100 与 DenseNet40 复现（Figs. S1–S2）**：在 WR28-8（CIFAR-100）上，第 150 epoch 完整网络训练误差已稳居 $< 0.1\%$，但在第 150–185 epoch 之间，随着 $w_c = 128/256$ 子块的训练误差跌破 $0.5\%$（更小子块仍 $> 5\%$），完整网络测试误差继续从 **0.194 降至 0.1765**（下降 1.75 个百分点）。
#### 4. 双重必要条件：去掉权重衰减或无法插值时克隆彻底消失（Figs. 6–7, Fig. S3, pp. 7–8, 17）

- **无权重衰减的破坏性对照（Fig. 6, Fig. S3）**：在 CIFAR-10 上对 WR28-8 与 DenseNet40-BC ($k=128$) 关闭权重衰减后，尽管宽度远超插值阈值，随机子块的测试误差不再呈现 $w_c^{-1/2}$ 标度（衰减更陡），且残差平均相关性在整个训练过程中几乎保持恒定高位，远高于有权重衰减时的水平。这证明**显式正则化（权重衰减）是促使神经元去相关并分裂为独立克隆的必要条件**。
- **非插值大数据集的负例：ImageNet 上的 ResNet50（Fig. 7, Table 1）**：即便将 ResNet50 全层扩宽 4 倍至 $W = 8192$（top-1 测试准确率从 RN50-0.25 的 67.0% 提升至 RN50-4 的 79.5%），其训练集 top-1 误差仍高达 $\sim 8\%$，未达到零误差插值。此时随机子块测试误差衰减陡于 $w_c^{-1/2}$，残差平均相关性随训练并不下降，连 4096 神经元子块都无法完整重构全层任务变化——说明在 ImageNet 上 8192 维末层仍不足以进入冗余克隆区。
#### 5. 全网络宽度控制实验与交叉熵偏差-方差分解（Figs. S4–S5, pp. 9, 18–19）

- **中间层宽度 vs. 末层宽度解耦（Fig. S4）**：
  - Fig. S4a：在 DenseNet40 末端插入 $1\times 1$ 卷积瓶颈，把末层宽度**锁死在 128 通道**，仅扩宽全部中间层。结果测试误差依然按 $w_c^{-1/2}$ 衰减，且克隆尺寸大幅压缩至 $w_c^* \approx 16$（vs. 无瓶颈时的 ~350）：16 个随机神经元即可插值训练集（误差 $< 5\times 10^{-3}$），线性重构 $R^2 = 0.912$（$w_c=32$ 时达 $0.98$）。
  - Fig. S4b：反之，保持窄网络 WR28-1 主体不变，仅增大末层卷积通道数，测试误差几乎完全平坦不变。这说明**产生统计独立克隆的能力是整个网络过参数化的涌现属性，而非末层维度的平凡产物**。
- **交叉熵偏差-方差分解（Fig. S5）**：用 Yang et al. (2020) 方法（将训练集分为 5 个 10,000 样本互斥子集，重复 4 次共 20 次独立训练，统一权重衰减 $5\times 10^{-4}$、label smoothing 0）估计偏差平方与方差，发现方差先升后降，峰值分别出现在 $W_{\text{peak}} = 32$（CIFAR-10 WR28）、$64$（CIFAR-100 WR28）和 $88$（CIFAR-10 DenseNet40），随后随宽度增大单调下降；而临界克隆尺寸 $w_c^*$（$64$、$128$、$170/250$）在所有架构上都恰好位于约 $2 W_{\text{peak}}$ 处，与完整网络的插值宽度重合。
### 假设与局限性

1. **缺乏针对权重衰减与** $W^{-1/2}$ **指数的第一性原理理论推导**：论文讨论了平均场两层网络中的「去噪解（denoising solutions）」与分布不动点（Mei et al., 2018; Rotskoff & Vanden-Eijnden, 2018; Chizat & Bach, 2018 等），但并未从优化动力学严格证明权重衰减为何会驱动残差去相关。正如作者在 §4 坦承，Geiger et al. (2020) 在无权重衰减的 NTK 与平均场机制下得到的是 $W^{-1}$ 误差衰减，而本文在特征学习+权重衰减下观测到 $W^{-1/2}$——权重衰减究竟如何改写标度指数仍是开放理论问题。
2. **严格局限于「零误差插值 + 显式权重衰减」区**：一旦训练未达零误差（如 ImageNet 上的 ResNet50-4，或现代大语言模型的单轮/近单轮大规模预训练）或缺少权重衰减，克隆机制便不再出现。因此该机制解释的是经典过参数化监督学习中的良性过拟合，而非所有神经缩放律的普适原因。
3. **仅做末层随机子块的线性探测**：全文实验聚焦于最终池化/隐藏层，未量化中间层表征冗余是如何逐层生成和传递的；同时仅把克隆定义为随机抽取的 $w_c$ 神经元子集，未进一步识别神经元之间是否存在细粒度的离散簇（cliques）或一对一拷贝关系。
4. **架构与任务覆盖面窄**：仅验证了 FC5、Wide-ResNet-28、DenseNet40 与 ResNet50 在视觉分类（pMNIST、CIFAR、ImageNet）上的表现，未测试 Transformer、残差流注意力机制或自回归语言建模。
### 和我的研究有什么关系

围绕专题页 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) 以及核心问题「何时关系成为表征」，G28 是 **G 组（冗余编码）**锚点 **G06** 下最直接连接现代深度网络标度律的实证基石，与论文库中多篇核心文献构成精确对照：

1. **与 G06（Barlow 2001）与 G19（Doi & Lewicki 2004）的直接呼应**：
  - **G06（Barlow 2001）**修正了自己 1961 年经典的「冗余削减假说」，提出大脑皮层相比外周感觉输入的巨大神经元扩张并非低效浪费，而是利用冗余编码让高阶统计规律更易于线性检测与学习。
  - **G19（Doi & Lewicki 2004）**从信息论证明，当神经元存在内部通道噪声时，过完备稀疏编码通过多个冗余基向量共同承载同一信号能极大提升抗噪保真度。
  - **G28 的精准推进**：G28 在真实深度 CNN 中首次用三大定量判据（零误差插值 + $R^2 \to 1$ + 残差相关性 $\to 0$）证实，当末层神经元数远超数据内禀维度（$\text{ID}=12\text{--}14 \ll W=512\text{--}1408$）且施加权重衰减时，SGD 自发构造出 $n = W/w_c^*$ 个低维流形的噪声独立克隆，把「隐式集成抗噪」落地为可测的 $W^{-1/2}$ 泛化标度与方差下降（Fig. S5）。
2. **与 G18、G20、G21、G23 的功能边界精细区分**：
  - **G18（Gardner-Medwin & Barlow 2001）**研究分布式神经表征中的计数精度与容量上限（偏重编码容量界限）；
  - **G20（Takiyama & Okada 2012）**证明共享相似调谐的冗余神经元群体可显著加快突触学习速度（偏重**优化/学习动力学加速**）；
  - **G21（Babadi & Sompolinsky 2014）**分析感觉皮层维数扩张配合稀疏性如何把复杂输入流形展开为线性可分几何（偏重**前向几何展开与可分性**）；
  - **G23（Johnston & Freedman 2023）**证明当多个刺激同时呈现时，高维非线性冗余表征可用于消除混叠歧义（偏重**多刺激消歧**）；
  - **G28 的独特生态位**：与上述聚焦于学习提速、几何展开或多刺激消歧的工作不同，G28 刻画的是**训练末期（跨越插值后）后端表征的统计去噪冗余**——并且通过 Fig. S4 揭示了一条极为深刻的结构法则：冗余克隆的独立噪声并非末层局部「硬凑」出来的，而必须由**全网络中间层共同过参数化**才能锻造出统计独立的估计路径（锁死末层为 128 维但扩宽中间层仍产生克隆，且 $w_c^*$ 骤降至 16；只扩宽末层则完全无效）。
3. **与 D26（Dravid et al. 2026）及 D18/D19（叠加缩放律）构成完整相图的两极**：
  - **G28 所在相区（特征饱和 / 插值冗余态）**：任务有效特征维度固定且较低（如 CIFAR-10 的 $\text{ID}=12$），网络宽度 $W$ 足以越过插值门槛 $W^*$；此时多余神经元无新特征可学，在权重衰减约束下转向**克隆已有特征、降低估计方差**（良性过拟合）。
  - **D26 / D18 / D19 所在相区（永续叠加态，**$A(N) > N$**）**：如大规模语言模型或 ImageNet/互联网视觉预训练，数据分布中的有效特征数随规模持续超过神经元数，模型永远达不到真正的零误差插值（正如 G28 自己发现的 ImageNet ResNet50-4 负例！）。在此相区，新增宽度不会用来克隆已有特征，而是吸收更多长尾特征进入叠加态，仅让头部高重要性特征以亚线性 $N^{1/\beta}$ 纯化为跨模型共享的 Rosetta 神经元并引发**神经元极化效应**。
  - **统一视角**：G28 的 ImageNet 负例（Fig. 7）恰好就是从「冗余克隆相（G28）」跨入「永续叠加相（D26）」的相变临界边界！
### 延伸思考

- **【原论文结论】**在存在权重衰减并训练至零误差插值的宽深度网络中，末层超过临界尺寸 $w_c^*$ 的随机子块形成携带相同低维信息、残差统计独立的克隆；克隆分两阶段涌现（先残差去相关至全网插值，再压缩克隆自身训练误差至零），依赖全网络过参数化而非仅末层宽度，并在无权重衰减或未插值（ImageNet）时消失。
- **【我们的推测 1】权重衰减为何是「残差去相关」的开关？**：从优化几何来看，无权重衰减的交叉熵/间隔损失在达到零训练误差后允许少数神经元凭巨大权重主导分类（隐式最大间隔偏置集中于少量特征方向），其余神经元处于惰性或强共线状态，因此去掉部分神经元会破坏预测且残差高度相关；而 $L_2$ 权重衰减（$\frac{\lambda}{2}\|w\|_2^2$）严格惩罚单个大权重，根据柯西-施瓦茨不等式，将相同输出信号均匀摊分到 $n$ 个平行克隆通道上能将总权重平方和缩小 $1/n$ 倍！因此权重衰减在数学上直接偏好「等权复制 + 分散误差」的克隆均衡解，这或许能将 G28 的实证现象与平均场 $L_2$ 正则最优解严格联通。
- **【我们的推测 2】G28 的「阶段二（Epoch 160–180）」与 Grokking / 延迟泛化的结构同构**：在 Fig. 5 与 Fig. S1 中，完整网络训练误差已经归零后，继续在权重衰减下训练仍能把子块训练误差压向零并带来额外 1–2% 的测试准确率提升。这种「训练误差归零后，权重衰减继续重组内部冗余结构从而提升泛化」的动力学，与 Grokking 中「记忆完成后，权重衰减清除冗余噪声、提纯规范电路」共享同一物理驱动力——区别在于，Grokking 是在小数据算法任务上从过拟合记忆相变到低维规范电路，而 G28 是在自然图像上从单个不稳定插值解弛豫为多克隆均衡集成。
- **【我们的推测 3】用 G28 的残差相关性指标统一诊断 Transformer 中的「克隆 vs. 叠加」**：可将 Eq. 2 的随机子块线性重构 $R^2$ 与非对角残差相关性移植到不同规模语言模型（如 Pythia 14M–12B）的 MLP 层，并分别在 Rosetta 神经元子集与非 Rosetta 神经元子集上测算——若我们的相图推测正确，则随着数据复杂度相对模型宽度变化，高重复任务/过训练小任务上应出现 G28 式克隆去相关，而大语料预训练中非 Rosetta 群体应始终停留在高残差相关的叠加态。
### 阅读指引

- **快速抓核心（10 分钟）**：精读 Abstract、Fig. 1（完整呈现克隆机制与 $w_c^{-1/2}$ 对比）与 §3 中 Fig. 4 的三大冗余判据，即可掌握全文主旨。
- **深度抠控制实验与边界条件（30 分钟）**：依次细读 §2.2（Eqs. 1–2 的岭回归重构与残差相关性定义）、Fig. 5（两阶段训练动力学，重点看 epoch 160–180）、Figs. 6–7（无权重衰减与 ImageNet 非插值两大关键负例），以及附录 B 的 Fig. S4（末层瓶颈 vs. 仅扩宽末层）与 Fig. S5（交叉熵偏差-方差峰值与 $w_c^* \approx 2 W_{\text{peak}}$）。
- **避坑提示**：注意正文 §3（p. 5）给出的 $w_c^*$（50 / 100 / 200）为按 100% 训练集拟合读出的近似量级，而附录 Fig. S5（p. 19）结合偏差-方差峰值与 Fig. 3/4 给出了更精细的标定值（64 / 128 / 170–250），两者量级一致但不要混用；此外，本文的 ResNet50-$c$ 扩宽了 stem 后的**全部层**（使末层达 $W=8192$），不同于标准 Wide-ResNet50-2 固定末层为 2048。
### 中英术语表

| 英文术语 | 中文译名 | 本文中的具体含义 |
|---|---|---|
| Benign overfitting | 良性过拟合 | 过参数化网络在训练集上达到零误差插值后，继续增加参数量反而持续降低测试误差的现象 |
| Chunk | 神经元子块 | 从宽网络末层隐藏表征中无放回随机保留的 $w_c$ 个神经元子集（其余置零且不做微调） |
| Clone | 克隆（等价冗余子表征） | 尺寸达到或超过临界值 $w_c^*$ 的神经元子块，满足零训练误差、$R^2 \approx 1$ 重构全层及残差统计独立 |
| Critical clone size ($w_c^*$) | 临界克隆尺寸 | 子块足以插值训练集、残差去相关且误差开始按 $w_c^{-1/2}$ 衰减的最小神经元数，约为方差峰宽度的 2 倍 |
| Implicit ensembling | 隐式集成 | 单一宽网络在预测时对末层内部自发形成的 $n = W/w_c^*$ 个独立克隆做加权平均，产生 $W^{-1/2}$ 误差衰减 |
| Linear reconstruction $R^2$ | 线性重构解释方差 | 用岭回归（$\lambda = 10^{-8}$）从 $w_c$ 子块线性预测全部 $W$ 维末层激活的方差加权 $R^2$（Eq. 1） |
| Mean residual correlation | 残差平均相关性 | 线性重构残差相关矩阵 $\rho_{ij}$ 非对角元素绝对值的均值（Eq. 2），趋近 0 表示克隆间仅差独立噪声 |
| Intrinsic dimension (ID) | 内禀维度 | 数据表征流形所需的最小局域自由度（pMNIST 为 2、CIFAR-10 为 12、CIFAR-100 为 14），构成 $w_c^*$ 的几何下界 |
| $\epsilon$-dropout stability | $\epsilon$-随机失活稳定性 | 随机移除各层一半神经元后训练损失变化不超过 $\epsilon$ 的性质，宽正则化网络无需显式 Dropout 即可自发呈现 |
| Denoising solutions | 去噪解 | 平均场理论中两层宽网络在无限数据极限下通过多个神经元复制关键特征形成的最优分布不动点 |
