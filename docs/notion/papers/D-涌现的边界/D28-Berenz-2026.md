# D28｜Berenz 2026｜Successive Capacity Growth: Task-Complexity-Driven Width and Depth Expansion for Vision Transformer Encoders in JEPA World Models｜渐进式容量增长：JEPA 世界模型中由任务复杂度驱动的视觉 Transformer 编码器宽度与深度扩张

> Notion 原页：https://www.notion.so/43a51f3253a9813993b5f68fbce715a8

> 🧭 **核心问题**：JEPA 世界模型的视觉 Transformer 编码器能否摒弃事前固定的最大容量配置，转而从极小起点（1 头、2 层、283K 参数）出发，依托保函数扩张与在线试错验证机制，按任务复杂度自适应触发宽度或深度扩容？
> **Core Question**: Instead of pre-allocating fixed maximum-capacity Vision Transformer encoders in JEPA world models, can an encoder start from a minimal backbone (1 head, 2 layers, 283K parameters) and adaptively grow in width or depth via function-preserving expansions driven by an online task-agnostic test-and-verify trigger?

### 基本信息

- **英文标题**：Successive Capacity Growth: Task-Complexity-Driven Width and Depth Expansion for Vision Transformer Encoders in JEPA World Models
- **中文标题**：渐进式容量增长：JEPA 世界模型中由任务复杂度驱动的视觉 Transformer 编码器宽度与深度扩张
- **作者**：Frederik Berenz（[121-labs.com](http://121-labs.com/), Remscheid, Germany）
- **年份**：2026
- **会议或期刊**：arXiv Preprint (`cs.CV`)
- **发表状态**：Preprint（arXiv v4 修订版，2026-09-04；初版 2026-08-27，全文 12 页、2 图、6 表）
- **DOI / arXiv**：`doi:10.48550/arxiv.2608.27367` ｜ `arXiv:2608.27367v4`
- **原文链接**：[arXiv 摘要页](https://arxiv.org/abs/2608.27367) ｜ [arXiv PDF](https://arxiv.org/pdf/2608.27367.pdf)
- **代码 / 项目主页**：[https://github.com/121-labs/ViT-Expansion-in-JEPA-WM](https://github.com/121-labs/ViT-Expansion-in-JEPA-WM)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF 生成；本页包含双语精读 PDF、原文 PDF 折叠附件与完整中文深度解读。
- **专题导航**：[From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) ｜ [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
> 📎 *pdf: `D28-successive-capacity-growth-jepa-2026-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D28-successive-capacity-growth-jepa-2026.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Sec. 1, Sec. 3.4 RQ4c, pp. 1–3, 9)*

**中文**：基于联合嵌入预测架构（JEPA）的世界模型——例如近期提出的 LeWorldModel（LeWM, Maes et al., 2026）——仅用下一帧嵌入预测损失与防坍缩正则 SIGReg（Balestriero & LeCun, 2025）即可从原始像素稳定端到端训练，无需 EMA 或 stop-gradient。然而，这类世界模型普遍预先固定编码器尺寸（如 LeWM 的 12 层、3 头、$d_{\mathrm{model}}=192$、约 5.7M 参数的 ViT-Tiny）。作者对固定大编码器的逐层残差分析揭示出严重冗余：第 3–12 层的残差比从 **0.9 骤降至 0.15**，层间余弦相似度高达 **0.99**，大量深层块退化为近恒等映射（pp. 2, 9）。这暴露了一个根本矛盾：**编码器容量是在训练前凭经验硬编码的，而非由任务内在复杂度驱动的**——2 维导航任务与 60 维 30 物体动力学任务被迫共享同一 5.7M 编码器，在简单任务上浪费算力甚至引发过拟合，在复杂任务上又可能容量不足。已有渐进增长方法（Net2Net、bert2BERT、LiGO 等）要么依赖预设时间表、要么需要独立增长阶段，均缺乏与任务无关的在线触发机制。本文要回答：能否让 JEPA 编码器从极小起点（1 头、2 层、$d_{\mathrm{model}}=64$、283K 参数）出发，在正常训练中通过无损试错自动判断「何时该扩」以及「该扩宽还是扩深」？

**English**: Joint-Embedding Predictive Architecture (JEPA) world models such as LeWorldModel (LeWM; Maes et al., 2026) train stably end-to-end from raw pixels using only a next-embedding prediction loss and the Sketched Isotropic Gaussian Regularizer (SIGReg; Balestriero & LeCun, 2025), without EMA or stop-gradient. Yet they pre-allocate fixed-size encoders (e.g., LeWM's 12-layer, 3-head, $d_{\mathrm{model}}=192$, ~5.7M-parameter ViT-Tiny). Per-layer residual analysis reveals severe over-provisioning: layers 3–12 exhibit residual ratios dropping from **0.9 to 0.15** and inter-layer cosine similarities reaching **0.99**, wasting most depth on near-identity maps (pp. 2, 9). The core issue is that **encoder capacity is chosen a priori rather than demanded by the task**: a 2D navigation environment and a 60D 30-object physics environment share the same 5.7M encoder, wasting compute (and risking overfitting) on simple tasks while potentially under-serving complex ones. Prior growing methods (Net2Net, bert2BERT, LiGO) rely on predefined schedules or separate growth phases without an online task-agnostic trigger. This paper asks whether a JEPA encoder can start minimal (1 head, 2 layers, $d_{\mathrm{model}}=64$, 283K parameters) and dynamically decide when and along which axis—width or depth—to grow during standard training.

#### 02. 核心方法 / Method *(Sec. 2.1–2.4, Alg. 1, App. A Table 6, pp. 3–6, 12)*

**中文**：作者在 LeWM 框架下提出**渐进式容量增长（Successive Capacity Growth, SCG）**。训练目标保持 LeWM 不变（Eq. 1, p. 3）：在 5 帧跳采样的 4 帧子轨迹上最小化 $L_{\mathrm{total}} = L_{\mathrm{pred}} + \lambda \cdot L_{\mathrm{SIGReg}}(Z)$（$\lambda=0.1$，$L_{\mathrm{pred}}$ 为 3 步潜空间 MSE，SIGReg 通过特征函数匹配的 Epps-Pulley 正态性检验强制各投影维度统计独立且防止表征坍缩，梯度同时流经预测端与目标端）。编码器从 **1 头、2 层、**$d_{\mathrm{model}}=64$**（283K 参数）**起步，投影器（CLS $\to$ 192 维 Linear+BN）与预测器（256 隐维 MLP）架构固定。SCG 由三部分耦合而成（Sec. 2.2–2.4, Alg. 1, pp. 4–6）：（1）**比特精确的保函数扩张**：**宽度扩张**新增 1 个注意力头（$d_{\mathrm{model}}$ 增 64），复制前 64 维拼接 Patch/CLS/位置嵌入与 MLP、复制 head 0 的 QKV 权重，并将**新头输出投影行与投影器新增输入列严格置零**，构造 $W' = \begin{pmatrix} W & 0 \\ C_w & 0 \end{pmatrix}$ 确保 $f_{W'}(x) = f_W(x)$；**深度扩张**插入 1 个**恒等初始化的 Transformer 块**（注意力输出投影与 MLP $W_2$ 权重与偏置全置 0，LayerNorm 置 weight=1, bias=0），使 $g(y)=y$ 从而 $f \circ g \circ h = f \circ h$。（2）**任务无关的「测试-验证-回滚」触发器**：每个有效轮次末监测纯预测损失 $L_{\mathrm{pred}}$；若最近 2 轮 $L_{\mathrm{pred}}$ 中位数相对此前 2 轮改善 $\le 2\%$，即深拷贝模型与完整 AdamW 优化器状态（含动量），先试探宽度扩张 2 个测试轮（不计入 50 有效轮次预算）；若 $L_{\mathrm{pred}}$ 下降 $>2\%$ 则保留并设 2 轮冷却期，否则精确回滚并改试深度扩张 2 轮；若两者均失败则回滚并标记为已收敛。（3）**容量瓶颈分解（Sec. 2.4）**：区分**表征瓶颈**（需扩宽+SIGReg）与**计算瓶颈**（需扩深增组合深度），通过顺序试错自动辨识。

**English**: Building on LeWM, the authors propose **Successive Capacity Growth (SCG)**. The objective matches LeWM (Eq. 1, p. 3): over 4-frame sub-trajectories (frame skip 5), minimize $L_{\mathrm{total}} = L_{\mathrm{pred}} + \lambda \cdot L_{\mathrm{SIGReg}}(Z)$ ($\lambda=0.1$, where $L_{\mathrm{pred}}$ is 3-step latent MSE and SIGReg applies Epps-Pulley characteristic-function normality matching without stop-gradient). Starting from **1 head, 2 layers,** $d_{\mathrm{model}}=64$ **(283K parameters)** with a fixed 192D projector and 256-hidden MLP predictor, SCG couples three components (Sec. 2.2–2.4, Alg. 1, pp. 4–6): (1) **Bit-exact function-preserving expansion**: **Width expansion** adds one attention head ($d_{\mathrm{model}}$ += 64) by concatenating copies of the first 64 dims for patch/CLS/pos embeddings and MLP, copying head 0's QKV weights, and **zero-initializing the new head's output projection rows and projector input columns**, giving $W' = \begin{pmatrix} W & 0 \\ C_w & 0 \end{pmatrix}$ with $f_{W'}(x) = f_W(x)$; **Depth expansion** inserts an **identity-initialized Transformer block** (zeroed attention output projection and MLP $W_2$, identity LayerNorms) so $g(y)=y$ and $f \circ g \circ h = f \circ h$. (2) **Task-agnostic Test-and-Verify with Rollback**: when median $L_{\mathrm{pred}}$ over the last 2 epochs improves by $\le 2\%$ over the preceding 2 epochs, SCG deep-copies model and AdamW optimizer states, trials width expansion for 2 test epochs (excluded from the 50 effective-epoch budget), and keeps it (with 2-epoch cooldown) iff $L_{\mathrm{pred}}$ drops $>2\%$; otherwise it rolls back exactly and trials depth expansion for 2 epochs; if both fail, it rolls back and marks `converged=True`. (3) **Capacity bottleneck decomposition (Sec. 2.4)**: plateaus stem from either a **representational bottleneck** (width + SIGReg) or a **computational bottleneck** (hierarchical depth).

#### 03. 关键证据 / Key Evidence *(Sec. 3.1–3.3, 3.5, Tables 1–5, Figs. 1–2, pp. 6–9)*

**中文**：在三个复杂度递增的合成环境（200 轨迹 $\times$ 200 步、30% 数据比例、3 种子 3072/42/123、50 有效轮次）上对比 **Fixed Small**（283K）、**SCG** 与 **Fixed Large**（5.7M, LeWM ViT-Tiny）：（1）**任务复杂度驱动的差异化扩容与精度跃升（Tables 1–3, Figs. 1–2）**：在 **Two-Room（2D 状态 + 4 静态彩色干扰物）**上，SCG 平均 $L_{\mathrm{pred}}$ 达 **0.000279**，较 Fixed Small（0.000547）降 **49.0%**，甚至比 20 倍参数的 Fixed Large（0.000362）还低 **~23%**；seed 42 于第 ~15 轮自动扩宽（$d_{\mathrm{model}}\; 64\to 128$，647K），将损失由 0.000749 压至 **0.000176**（降 **76.5%**），另两颗种子 0 扩容收敛。在 **Push-T（5D 状态）**上，三颗种子全部 0 扩容收敛（283K，平均 $L_{\mathrm{pred}}=0.003534$ vs Fixed Small 0.003775）。在 **30-Object（60D 多物体动力学）**上，SCG 平均 $L_{\mathrm{pred}}$ 达 **0.006666**，较 Fixed Small（0.008368）降 **20.3%**（Fixed Large 为 0.005080）；seeds 3072（第 ~20 轮，降 17.8%）与 123（降 38.8%）自动触发**深度扩张（2$\to$3 层，333K）**，seed 42 在 50 轮内未达平台。（2）**56 倍参数效率（Table 5, p. 9）**：在 30-Object 上，Fixed Large 多花 **+5.4M 参数**降损 0.0033，SCG 仅多花 **+50K 参数**（占 Fixed Large 的 5.8%）即降损 0.0017，单位新增参数效率高出 **~56$\times$**。（3）**比特精确保函数与新增容量即刻生效（Table 4, p. 8）**：6 次独立验证（2 数据集 $\times$ 3 种子）中，扩宽与扩深均满足 `fp_ratio = 1.0`、`abs_diff = 0.0`、`CLS diff = 0.0`、`Block diffs = [0.0, 0.0]`；继续训练后新头与原头余弦相似度由 **1.0 分化至 0.91–0.99**，新深层块残差比由 **0.0 升至 0.22**。

**English**: Across three synthetic environments (200 episodes $\times$ 200 steps, 30% data, 3 seeds [3072, 42, 123], 50 effective epochs) comparing **Fixed Small** (283K), **SCG**, and **Fixed Large** (5.7M, LeWM ViT-Tiny): (1) **Task-appropriate growth & loss gains (Tables 1–3, Figs. 1–2)**: On **Two-Room (2D + 4 static distractors)**, SCG achieves avg $L_{\mathrm{pred}}$ **0.000279**, beating Fixed Small (0.000547) by **49.0%** and Fixed Large (0.000362) by **~23%**; seed 42 triggers width expansion ($d_{\mathrm{model}}\; 64\to 128$, 647K) around epoch ~15, dropping loss from 0.000749 to **0.000176** (**−76.5%**), while two seeds converge with 0 expansions. On **Push-T (5D)**, all 3 seeds converge with 0 expansions (283K; avg 0.003534 vs Fixed Small 0.003775). On **30-Object (60D)**, SCG reaches **0.006666**, improving **20.3%** over Fixed Small (0.008368; Fixed Large 0.005080); seeds 3072 (~epoch 20, −17.8%) and 123 (−38.8%) trigger **depth expansion (2$\to$3 layers, 333K)**, while seed 42 never plateaus in 50 epochs. (2) **56$\times$ parameter efficiency (Table 5, p. 9)**: On 30-Object, Fixed Large adds **+5.4M params** for a 0.0033 loss drop, whereas SCG adds **+50K params** (5.8% of Fixed Large) for a 0.0017 drop—**~56$\times$ higher predictive gain per parameter**. (3) **Bit-exact preservation & immediate activation (Table 4, p. 8)**: Across 6 validation runs, both width and depth expansions yield `fp_ratio = 1.0`, `abs_diff = 0.0`, `CLS diff = 0.0`, `Block diffs = [0.0, 0.0]`; post-expansion, new-head cosine similarity diverges **1.0** $\to$ **0.91–0.99** and the new block's residual ratio rises **0.0** $\to$ **0.22**.

#### 04. 进一步发现 / Further Findings *(Sec. 3.4–3.5, Sec. 5, pp. 8–10)*

**中文**：（1）**为何必须用纯** $L_{\mathrm{pred}}$ **而非总损失或有效秩触发（RQ4a & RQ4b, p. 8）**：使用总损失 $L_{\mathrm{total}}$ 会因 SIGReg 独立波动产生误触发，而纯 $L_{\mathrm{pred}}$ 将误报压至 **0/9 次运行**；此外，**2D 与 60D 任务的表征有效秩（effective rank）均压缩至约 3**，说明神经网络天然压缩有效秩，无法充当容量瓶颈探测器。（2）**过度配置惩罚（Over-Provisioning Penalty, Sec. 3.5 & 5, pp. 9–10）**：在 2D Two-Room 上，仅用 11% 参数量（647K）的 SCG（seed 42, 0.000176）显著击败 5.7M 的 Fixed Large（0.000362），提示在简单任务上过配参数不仅浪费算力，还会拟合干扰噪声、恶化高维优化地形。（3）**目标有序学习（Target-Ordered Learning, Sec. 5, p. 10）**：作者提出 SCG 迫使网络以「先扩宽吸收独立低层因子、再扩深建构高层组合抽象」的秩序生长非冗余语义表征，替代「先给满最大容量再期待自组织」的旧范式。

**English**: (1) **Pure** $L_{\mathrm{pred}}$ **vs. total loss and effective rank (RQ4a & RQ4b, p. 8)**: Total loss triggers false positives from SIGReg fluctuations, whereas pure $L_{\mathrm{pred}}$ achieves **0/9 false positives**. Remarkably, **effective rank** $\approx 3$ **on both 2D and 60D tasks**—networks compress representations irrespective of task dimensionality, making effective rank unreliable as a growth signal. (2) **Over-provisioning penalty (Sec. 3.5 & 5, pp. 9–10)**: On 2D Two-Room, SCG (seed 42, 647K = 11% of Fixed Large, 0.000176) beats 5.7M Fixed Large (0.000362), showing excess capacity can degrade accuracy by fitting distractors and complicating optimization. (3) **Target-ordered learning (Sec. 5, p. 10)**: SCG enforces an orderly hierarchy—width for independent low-level factors, depth for higher-order compositions—shifting away from pre-allocating maximum capacity.

#### 05. 假设与局限 / Assumptions and Limitations *(Sec. 3.2, Sec. 4, Table 3, pp. 7, 10)*

**中文**：（1）**合成环境、无下游规划评估且规模小（Sec. 4, p. 10）**：仅测试 3 个合成环境与最大 5.7M 模型，未在真实视频或 ViT-Base（86M）上验证，且缺失世界模型最核心的 **CEM 下游规划成功率评测**。（2）**种子敏感性与「零扩容差异」的统计细节（Table 3, p. 7）**：每任务仅 3 种子、实际触发扩容次数少（Two-Room 仅 1/3 扩宽、30-Object 仅 2/3 扩深、seed 42 50 轮未平台）；且在 0 扩容的 Two-Room seed 123（0.000169 vs 0.000390）与 Push-T 全部种子上 SCG 与 Fixed Small 仍存在明显数值差异（可能源于回滚期间数据加载器/RNG 状态推进或并行执行方差），需更多种子与严格 RNG 快照校验。（3）**「宽度优先」顺序偏置与单步扩容上限**：Algorithm 1 固定先试宽度后试深度，且全部运行最多仅扩容 1 次，尚未验证多轮连续生长的长期稳定性；同时 2D 任务扩宽（可能因 4 个静态干扰物）与 60D 任务在 $d_{\mathrm{model}}=64$ 下直接扩深缺乏表征探针实证。（4）**缺乏对新增容量语义功能的深层解剖**：除余弦相似度（1.0 $\to$ 0.91–0.99）与残差比（0.0 $\to$ 0.22）外，未探查新头/新层具体编码了哪些物理变量，以及旧容量是否发生功能重组。

**English**: (1) **Synthetic benchmarks, no planning evaluation, small scale (Sec. 4, p. 10)**: Limited to 3 synthetic tasks up to 5.7M params with no real video, ViT-Base (86M), or **downstream CEM planning success metrics**. (2) **Seed sensitivity and zero-expansion variance (Table 3, p. 7)**: Only 3 seeds per task with few expansion events (1/3 widen on Two-Room, 2/3 deepen on 30-Object); notably, even 0-expansion runs (Two-Room seed 123: 0.000169 vs 0.000390; Push-T avg −6.4%) diverge from Fixed Small, pointing to dataloader/RNG advancement during rollback trials or execution variance. (3) **Width-first ordering bias and single-step growth**: Algorithm 1 always tests width before depth, and no run exceeds 1 expansion, leaving multi-stage growth unvalidated; why 2D widens (likely visual distractors) while 60D deepens at $d_{\mathrm{model}}=64$ lacks probing confirmation. (4) **No fine-grained functional probing of grown units**: Beyond cosine similarity (1.0 $\to$ 0.91–0.99) and residual ratio (0.0 $\to$ 0.22), what semantic functions new heads/blocks acquire—and how existing units reorganize—remains unexplored.

#### 06. 延伸解读 / Research Commentary *(Synthesis · D15, D06, D19 & Discussion 01 Sec. 13)*

**中文**：【原论文结论】Berenz (2026) 在 LeWM-JEPA 世界模型中验证了保函数渐进容量增长（SCG）：从 283K 参数起步，借助纯预测损失驱动的试错回滚与 SIGReg 防坍缩约束，编码器可按需触发宽度或深度扩容，在 2D 与 60D 任务上分别相对固定小模型降损 49.0% 与 20.3%，并以约 56 倍于固定大模型的参数效率逼近其性能。【延伸思考】尽管本文是 12 页的轻量预印本，它为我们的研究提供了**「可控表征涌现显微镜」**，直接连接 **D15（I-JEPA）**、**D06（可言说表征先于工作空间功能）**、**D19（叠加相变）**与**讨论 01 第 13 节学习过程追踪路线**：在 D15 等固定大编码器中，所有头与层从第 0 步起混杂演化，极难因果辨识新增自由度的功能；而 SCG 的**比特精确扩容时刻** $t^*$ 构成了天然的准实验断点——在 $t^*$ 前旧网络被压至预测平台（呼应 D19 的叠加瓶颈），在 $t^*$ 瞬间无损注入零输出新头或恒等新块后，沿 $t^* \to t^*+\Delta t$ 逐梯度步追踪，即可直接检验旧表征是否发生**分化卸载**、新容量究竟是先形成线性可解码的物理几何还是先服务于单步预测（直接呼应 D06），以及多轮扩容中宽度与深度如何交替刻画状态维度与交互阶数。

**English**: [Paper Conclusion] Berenz (2026) demonstrates Successive Capacity Growth (SCG) in LeWM-JEPA world models: starting from 283K parameters with bit-exact function-preserving width/depth expansions, pure $L_{\mathrm{pred}}$ test-and-verify rollback, and SIGReg anti-collapse, SCG cuts loss by 49.0% (2D) and 20.3% (60D) over the fixed small baseline at ~56$\times$ the parameter efficiency of the fixed large model. [Research Commentary] Though a compact preprint, D28 offers a clean <b>'controlled microscope for representational emergence'</b> linking <b>D15 (I-JEPA)</b>, <b>D06 (reportable representations preceding workspace function)</b>, <b>D19 (superposition phase transitions)</b>, and <b>Discussion 01 Section 13 (learning-trajectory tracking)</b>. Unlike fixed encoders (D15) where all units co-evolve from step 0, SCG's <b>bit-exact expansion point $t^$</b> creates a quasi-experimental discontinuity: pre-$*t^*$ capacity sits at a predictive plateau (echoing D19's bottleneck), and tracking post-$t^*$ trajectories reveals whether pre-existing units **differentiate and offload superposed factors** onto new capacity, and whether linearly decodable physical geometry emerges inside the new head/block *before* mature downstream control utility (echoing D06).

</details>

---

### 一句话结论

Berenz（2026）在 LeWorldModel-JEPA 世界模型中提出**渐进式容量增长（SCG）**：让视觉 Transformer 编码器从极小起点（1 头、2 层、283K 参数）出发，凭借比特精确的保函数扩宽/扩深变换、纯预测损失驱动的试错回滚与 SIGReg 防坍缩正则，按任务复杂度自适应触发扩容，在 2D 导航上降损 49.0%（并反超 5.7M 固定大模型 23%），在 60D 多物体动力学上降损 20.3% 且单位新增参数效率达到固定大模型的约 56 倍。

### 这篇论文在回答什么问题

基于联合嵌入预测架构（JEPA, LeCun 2022; **D15** I-JEPA）的世界模型近期取得了重要稳定化突破：LeWorldModel（LeWM, Maes et al., 2026）证明只需「潜空间一步预测损失 + 特征函数正态性正则 SIGReg」两项损失，无需动量编码器（EMA）或 stop-gradient，即可从原始像素端到端训练约 15M 参数的世界模型，规划速度比基础模型世界模型快 48 倍。

然而，作者对 LeWM 标配的 5.7M 固定 ViT-Tiny 编码器（12 层、3 头、$d_{\mathrm{model}}=192$）做逐层残差分析后，发现了一个触目惊心的结构浪费：**第 3–12 层的残差贡献比从 0.9 一路跌至 0.15，相邻层激活的余弦相似度高达 0.99**（pp. 2, 9）——绝大部分深层块都在做近恒等变换。究其根源，现代世界模型**在训练之前就硬编码了最大编码器容量**：无论任务是 2 维状态的平面导航，还是 60 维状态的 30 物体交互动力学，都一刀切地分配同样的 5.7M 编码器。

与此同时，既有动态成长架构存在明显缺口：

- **预设时间表方法**（Progressive GAN, bert2BERT）在固定 epoch 硬性增层，无法感知任务是否真的需要更多容量；
- **双阶段成长方法**（LiGO）需要独立的成长训练阶段，且针对固定目标尺寸；
- **保函数变换理论**（Net2Net, Gesmundo & Maile 2023）提供了数学构造工具，却缺少一套**无需针对每个数据集调参、且失败可安全回滚的在线触发策略**。
因此，本文聚焦一个核心架构问题：**能否将「比特精确的保函数宽度/深度扩张」与「任务无关的在线测试-验证-回滚机制」无缝嵌入 SIGReg 稳定的 JEPA 训练流程中，让编码器从 283K 参数的极小内核出发，只在预测瓶颈真正出现时按需生长宽度或深度？**

### 核心想法与数学方法

#### 1. LeWM-JEPA 训练目标与固定外围架构（Sec. 2.1, Eq. 1, App. A Table 6, pp. 3, 12）

给定像素观测 $o_t \in \mathbb{R}^{3 \times 224 \times 224}$ 与动作 $a_t$，ViT 编码器（patch size 14，共 257 tokens，pre-norm 结构，$d_{\mathrm{head}}=64$，$d_{\mathrm{model}} = \text{num\_heads} \times 64$，MLP ratio 4）输出 CLS 嵌入 $z_t = f_{\mathrm{enc}}(o_t) \in \mathbb{R}^{d_{\mathrm{model}}}$；投影器 $f_{\mathrm{proj}}$（Linear + BatchNorm）将其映射到固定 192 维 $z_t^{\mathrm{proj}} \in \mathbb{R}^{192}$；预测器 $f_{\mathrm{pred}}$（固定 256 隐维 MLP + BatchNorm + GELU，动作嵌入 64 维）预测下一时间步嵌入 $\hat{z}_{t+1} = f_{\mathrm{pred}}(z_t, a_t)$。

在 5 帧跳采样的 4 帧子轨迹上，LeWM 总损失函数为（Eq. 1, p. 3）：

$$
L_{\mathrm{total}} = \underbrace{\frac{1}{3} \sum_{i=0}^{2} \mathrm{MSE}(\hat{z}_{i+1}, z_{i+1})}_{L_{\mathrm{pred}}} + \lambda \cdot L_{\mathrm{SIGReg}}(Z), \qquad Z = [z_0^{\mathrm{proj}}; \dots; z_3^{\mathrm{proj}}], \quad \lambda = 0.1
$$

其中 **SIGReg**（Sketched Isotropic Gaussian Regularizer, Balestriero & LeCun 2025，`sketch_dim=64`, `num_knots=17`）通过特征函数匹配的 Epps-Pulley 正态性检验，迫使编码器投影分布趋向各向同性高斯分布。关键在于：**LeWM 不对目标嵌入** $z_{i+1}$ **施加 stop-gradient，也不使用 EMA 目标编码器**——这种简洁无双分支同步问题的动力学，使在线修改编码器架构而不错乱预测器成为可能，同时 SIGReg 确保新增语义维度统计独立、不坍缩为旧维度的冗余副本。

#### 2. 容量瓶颈的二分理论框架（Sec. 2.4, p. 5）

作者在理论上把 JEPA 编码器的预测损失平台期拆分为两种正交的容量瓶颈：

1. **表征瓶颈（Representational Bottleneck）**：当任务隐状态的内禀维度超出编码器表征维数 $d_{\mathrm{model}}$ 时，多个独立变化因子被迫挤入同一潜子空间导致信息混叠；唯有通过**宽度扩张**（增加注意力头数与 $d_{\mathrm{model}}$）并配合 SIGReg 去相关才能化解。
2. **计算瓶颈（Computational Bottleneck）**：当状态因子已有足够维数容纳、但动力学演化涉及因子间的高阶非线性交互（如多体物理碰撞与耦合）时，浅层网络缺乏组合表达深度；唯有通过**深度扩张**（增加 Transformer 块）才能化解。
#### 3. 比特精确的保函数宽度与深度扩张（Sec. 2.3–2.4, pp. 4–5）

- **宽度扩张（Width Expansion，+1 注意力头，**$d_{\mathrm{model}} \to d_{\mathrm{model}} + 64$**）**：
  - Patch embedding、CLS token 与位置编码：拼接前 64 维的副本；
  - 新注意力头的 $Q, K, V$ 投影矩阵：完整复制 head 0 的 $Q, K, V$ 权重（提供有意义的特征提取起点，而非破坏性随机噪声）；
  - 新注意力头的输出投影行（Output projection rows）：**严格初始化为 0**；
  - MLP 层：复制前 64 维构造新增输入/输出通道；
  - 投影器（Projector）：在新增的 64 个输入列上**零填充（zero-padding）**。
写成扩张权重分块矩阵即：
  $$
  W' = \begin{pmatrix} W & 0 \\ C_w & 0 \end{pmatrix} \implies f_{W'}(x) = f_W(x), \quad \forall x
  $$

  扩张瞬间新头对前向输出零贡献，但反向传播时梯度可经零投影通道流入新头并打破对称性，使其逐渐偏离 head 0 并习得新特征。

- **深度扩张（Depth Expansion，+1 Transformer 块）**：
  - 新块注意力输出投影：weights $= 0$, bias $= 0 \implies \mathrm{Attn}(y) = 0$；
  - 新块 MLP 第二层 $W_2$：weights $= 0$, bias $= 0 \implies \mathrm{MLP}(y) = 0$；
  - LayerNorm：weight $= 1$, bias $= 0$。
配合 pre-norm 残差连接，新块精确实现恒等映射 $g(y) = y$，由函数复合结合律立得：
  $$
  f \circ g \circ h = f \circ h
  $$

  保证架构手术前后损失地形与隐层激活**比特级一致**。

#### 4. 任务无关的「测试-验证-回滚」触发机制（Sec. 2.2–2.4, Alg. 1, pp. 4–6）

SCG 从极小编码器（**1 头、2 层、**$d_{\mathrm{model}}=64$**、283K 参数**）起步，在每个有效轮次末（未收敛且冷却期 `cooldown == 0` 时）执行：

1. **平台期检测**：仅监测纯预测损失 $L_{\mathrm{pred}}$（剔除 SIGReg 波动）。若最近 2 轮 $L_{\mathrm{pred}}$ 的中位数相对此前 2 轮中位数改善 $\le 2\%$，判定进入平台期。
2. **完整状态快照**：深拷贝保存当前模型参数 $M_{\mathrm{saved}}$ 与**完整 AdamW 优化器状态** $\omega_{\mathrm{saved}}$**（含一阶/二阶动量向量）**，记录 $\ell_{\mathrm{pre}} = L_{\mathrm{pred}}$。
3. **先试宽度**：调用 `M.expand_width()`，训练 2 个**测试轮次**（不计入 50 轮有效训练预算，保证与固定基线有效训练步数完全公平），得 $\ell_{\mathrm{post}}$。若 $\ell_{\mathrm{post}} < 0.98 \cdot \ell_{\mathrm{pre}}$（改善 $>2\%$），则保留宽度扩张并设 `cooldown = 2` 轮。
4. **失败回滚并试深度**：若宽度试探未达 $>2\%$ 改善，精确恢复 $(M, \omega) \leftarrow \mathrm{deepcopy}(M_{\mathrm{saved}}, \omega_{\mathrm{saved}})$，保证优化轨迹丝毫不受失败试探污染；随后调用 `M.expand_depth()` 并训练 2 个测试轮次，同样以 $\ell_{\mathrm{post}} < 0.98 \cdot \ell_{\mathrm{pre}}$ 判定是否保留。
5. **收敛终止**：若宽、深两种试探均未达标，回滚并标记 `converged = True`，停止一切后续扩容试探。
每次平台期最多增加 4 个测试轮次（2 宽 + 2 深），且 $2\%$ 既是平台期阈值也是验证改善阈值，作者视其为固定相对收敛判据而非需逐任务搜索的超参数。

### 实验设计与关键结果

#### 1. 实验设置（Sec. 3.1, App. A–B, pp. 6, 12）

- **三类复杂度递增的合成环境**（每环境 200 条轨迹 $\times$ 200 步、30% 数据比例、5 帧跳、4 帧子轨迹、$224\times 224$ 像素）：
  1. **Two-Room（2D 状态）**：智能体在带墙与门的二维网格导航，5 个离散动作，场景含 **4 个静态彩色物体作为视觉干扰物**；
  2. **Push-T（5D 状态）**：圆形智能体推动 T 形积木，2D 连续动作，状态为智能体 $(x,y)$ + 积木 $(x,y,\theta)$，确定性物理；
  3. **30-Object Dynamics（60D 状态）**：30 个具有各自质量与方向偏置的物体受全局 2D 连续力驱动，确定性物理，编码器需追踪 60 维独立状态。
- **三种模型配置**：**Fixed Small**（1 头、2 层、$d_{\mathrm{model}}=64$、283K）；**Fixed Large**（3 头、12 层、$d_{\mathrm{model}}=192$、5.7M，对应 LeWM ViT-Tiny）；**SCG**（从 Fixed Small 起步自适应扩容）。
- **训练协议**：AdamW（`lr=3e-4`, 500 步线性预热，`weight_decay=0.05`），batch size 128，50 个有效轮次，梯度裁剪 `max_norm=1.0`，3 颗随机种子（3072, 42, 123），单卡 NVIDIA RTX A6000。
#### 2. 主结果：任务自适应扩容、56 倍参数效率与过度配置惩罚（Sec. 3.2 & 3.5, Tables 1–3, 5, Figs. 1–2, pp. 7–9）

| 任务（状态维数） | 配置 | 平均 $L_{\mathrm{pred}}$ | 参数量 | 相对 Fixed Small 改善 | 触发扩容情况（3 种子） |
|---|---|---|---|---|---|
| **Two-Room (2D)** | Fixed Small | 0.000547 | 283K | — | 0 |
| **Two-Room (2D)** | **SCG** | **0.000279** | 283K–647K | **−49.0%**（并胜 Fixed Large **~23%**） | seed 42 扩宽（$64\to 128$，约第 15 轮）；另 2 种子 0 扩容收敛 |
| **Two-Room (2D)** | Fixed Large | 0.000362 | 5.7M | −33.8% | 0 |
| **Push-T (5D)** | Fixed Small | 0.003775 | 283K | — | 0 |
| **Push-T (5D)** | **SCG** | **0.003534** | 283K | **−6.4%** | 全部 3 种子 0 扩容收敛 |
| **Push-T (5D)** | Fixed Large | 0.003059 | 5.7M | −19.0% | 0 |
| **30-Object (60D)** | Fixed Small | 0.008368 | 283K | — | 0 |
| **30-Object (60D)** | **SCG** | **0.006666** | 333K | **−20.3%** | seeds 3072（第 ~20 轮）、123 扩深（$2\to 3$ 层）；seed 42 未达平台 |
| **30-Object (60D)** | Fixed Large | 0.005080 | 5.7M | −39.3% | 0 |

- **逐种子细节（Table 3, p. 7）**：
  - Two-Room seed 42 触发单次宽度扩张后，损失从 Fixed Small 的 0.000749 暴降至 **0.000176（−76.5%）**，以仅 11% 的参数量大幅反超 Fixed Large（0.000362），直观印证了作者提出的**过度配置惩罚（over-provisioning penalty）**——在简单低维任务上，超大编码器的冗余参数更容易拟合干扰噪声并拖累优化地形。
  - 30-Object 中，seed 3072 扩深使损失从 0.008831 降至 **0.007256（−17.8%）**，seed 123 扩深使损失从 0.008926 降至 **0.005456（−38.8%）**。
- **56 倍参数效率（Table 5, p. 9）**：在 30-Object 任务上，Fixed Large 相比 Fixed Small 多增 **5.4M 参数**换取 0.0033 损失下降，而 SCG 仅多增 **50K 参数**（总计 333K，仅占 Fixed Large 的 5.8%）即换取 0.0017 损失下降，单位新增参数的减损效率达到 Fixed Large 的 $\approx 56\times$（$(0.0017/50\text{K}) / (0.0033/5.4\text{M}) \approx 55.6$）。
#### 3. 比特精确保函数与新增容量激活验证（Sec. 3.3, Table 4, p. 8）

在 6 次独立校验（2 数据集 $\times$ 3 种子）中，宽度扩张（$1 \to 2$ 头）与深度扩张（$2 \to 3$ 层）均精确达成：

- 损失比 `fp_ratio = 1.0`，绝对差 `abs_diff = 0.0`，CLS 表征差 `0.0`，所有块输出差 `[0.0, 0.0]`。
- 扩容后继续训练时，新增参数立即发挥作用：新注意力头从初始拷贝迅速分化（与 head 0 的余弦相似度由 **1.0 降至 0.91–0.99**），新插入 Transformer 块的残差比由 **0.0 攀升至 0.22**。
#### 4. 关键消融发现（Sec. 3.4, pp. 8–9）

- **RQ4a（纯** $L_{\mathrm{pred}}$ **消除误触发）**：用总损失 $L_{\mathrm{total}}$ 检测平台期会因 SIGReg 独立波动导致误扩容；改用纯 $L_{\mathrm{pred}}$ 后，全部 9 次运行实现 **0 次误触发**。
- **RQ4b（有效秩不适合作为容量信号）**：无论在 2D 的 Two-Room 还是 60D 的 30-Object 任务上，编码器输出表征的**有效秩均压缩至约 3（**$\text{effective rank} \approx 3$**）**，说明表征静态秩反映的是网络的压缩偏置而非任务是否欠配，必须借助动态预测损失试错判断。
- **RQ4c（固定大 ViT 的严重深层冗余）**：Fixed Large（12 层 ViT-Tiny）的第 3–12 层残差比从 0.9 单调跌至 0.15，层间余弦相似度高达 0.99，从侧面坐实了「事前分配 12 层存在巨量无效计算」。
### 假设与局限性

1. **仅在 3 个合成环境验证，且缺失下游规划评测（Sec. 4, p. 10）**：未测试真实视觉复杂度数据（如自然视频、机器人真机图像）或 ViT-Base（86M）级别模型；更重要的是，JEPA 世界模型的核心应用是通过交叉熵方法（CEM）做潜空间规划控制，本文仅报告潜空间预测 MSE $L_{\mathrm{pred}}$，尚未证明更小的 SCG 编码器在下游规划成功率上不输于 5.7M 固定大模型。
2. **细读 Table 3 暴露的小样本与「零扩容差异」疑点（p. 7）**：每任务仅 3 颗种子，真正保留扩容的运行仅占 3/9（Two-Room 1 次扩宽、30-Object 2 次扩深；30-Object seed 42 在 50 轮内从未平台因而未扩容）。更值得警惕的是，在 **0 次保留扩容**的运行中，SCG 与 Fixed Small 的最终 $L_{\mathrm{pred}}$ 仍出现显著偏离——例如 Two-Room seed 123（SCG 0.000169 vs Fixed Small 0.000390）与 Push-T 全三颗种子（平均低 6.4%，但 seed 3072 反高于基线 0.003934 vs 0.003490）。既然参数与优化器已深拷贝回滚，这种差异大概率源于失败试探轮次推进了 DataLoader/CUDA 随机数生成器状态，或是 `ThreadPoolExecutor` 多线程并发带来的非确定性。这提示在正式基准化时，必须将 RNG 与数据流游标一并纳入回滚快照并扩大种子规模。
3. **「先宽后深」硬编码偏置与仅验证了单步扩容**：Algorithm 1 永远优先试探宽度，且全部 9 次实验最多只扩容 1 次（0 或 1 步），尚未检验复杂任务上连续触发 3–5 次宽/深交替扩张的长期稳定性。此外，为何 2D Two-Room 反而触发扩宽（大概率是为了把 4 个静态彩色视觉干扰物从 2D 状态中剥离出去，而非 2D 状态本身超出了 64 维）、而 60D 30-Object 在 $d_{\mathrm{model}}=64$ 下直接跳过扩宽触发扩深（尽管有效秩仅约 3！），原文仅给出高层理论诠释，尚未用表征解码实验证实。
4. **固定投影器与预测器构成的潜在外围瓶颈**：SCG 仅动态生长编码器，而投影器输出固定为 192 维、预测器固定为 256 隐维 MLP；当编码器持续扩宽或任务动力学极复杂时，瓶颈可能转移到预测器而非编码器，此时继续扩容编码器将失效。
### 和我的研究有什么关系

虽然 D28 是一篇轻量级的工程与概念验证预印本，但它在我们的整体研究版图中占据了一个**独一无二的方法论生态位**——将 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) 与 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)（特别是**第 13 节「学习过程追踪路线」**）直接耦合到了可操作的实验范式上：

1. **与 D15（I-JEPA）的互补：从「固定冗余表征」到「最小可控生长表征」**：D15（Assran et al., 2023）确立了在潜空间直接预测语义表征（而非像素重建）可避开低层像素细节、涌现高层语义结构，但固定尺寸的大 ViT 编码器天然包含大量冗余头与近恒等深层块（正如 D28 RQ4c 所量化：残差比跌至 0.15、层间余弦达 0.99）。D28 证明，在 SIGReg 防坍缩护航下，JEPA 世界模型完全可以从 283K 参数的极简胚芽启动，按预测需求一步步生长，从而把「冗余从何而来」变成了一个可精确观测与操控的实验变量。
2. **与 D19（叠加相变）与 D27（固定参数扩张）的机制互文**：D28 在 Sec. 2.4 提出的「表征瓶颈（扩宽）vs 计算瓶颈（扩深）」与我们在 D27、D19 中讨论的叠加干扰相变形成绝佳对照。当 283K 小编码器在 30-Object 或 Two-Room 上撞上预测平台期时，它实质上正处于受限容量的强压缩/强叠加区（尤其值得注意的是 RQ4b 发现 60D 任务上有效秩也被压到仅约 3！）。有趣的是，D27 是通过固定参数把神经元「横向切分」来降干扰，而 D28 是在保函数零扰动瞬间「纵向/横向注入新自由度」——两者一静一动，分别测试了「重排已有突触」与「增补新结构槽位」如何解除表征瓶颈。
3. **核心研究抓手：借 SCG 精准解剖「扩容后内部表征的分化重组」与「新增容量的功能归属」（呼应 D06 与 讨论 01 第 13 节）**：
  - **为何固定大模型难以追踪表征涌现？** 在标准固定 ViT 中，所有注意力头和 12 个 Transformer 块从第 0 步起同时参与梯度竞争，功能分化与表征涌现高度纠缠，很难做干净的因果归因。
  - **SCG 提供了近乎完美的「准实验断点（Quasi-Experimental Discontinuity）」**：设某次保函数扩容发生在精确时刻 $t^*$。在 $t^*$ 之前，所有物理状态信息都已被挤压在旧的 1 个头与 2 个块中，且优化已进入稳态平台；在 $t^*$ 瞬间，新加入的 head 1（初始输出恒为 0）或 block 3（初始恒等映射）是一块**完全洁净的白板**，且没有破坏任何既有表征几何。
  - **由此可以设计极锋利的学习过程追踪实验（直击讨论 01 第 13 节与 D06）**：
    - **检验 1（分化重组 vs 残差补丁）**：在 $t^*$ 前后逐 step 测量旧头（head 0）与新头（head 1）对真实物理状态（如智能体坐标、干扰物位置、30 物体各自位置与动量）的线性探针 $R^2$、注意力图谱与互信息。如果扩容触发的是**表征分化重组（representational differentiation）**，我们会看到 head 0 原本混杂编码的多个因子中有一部分「卸载」并迁移到 head 1（head 0 对某些因子的解码下降而 head 1 上升，整体正交性与特征容量跃升）；如果只是**残差补丁（residual patching）**，则 head 0 基本冻结，head 1 仅拟合此前学不到的高频误差。
    - **检验 2（呼应 D06：可言说/可解码表征是否先于功能就位？）**：D06 指出，神经网络中线性可解码的「可言说表征」往往先于其在全局工作空间/下游任务中真正发挥功能而形成。在 SCG 的 $t^* \to t^* + 2\text{ epochs}$ 窗口内，新插入的深度块残差比从 0.0 逐步爬升至 0.22（或新头余弦相似度从 1.0 分化至 0.91）。我们可以同步追踪「新块内部隐状态的物理交互特征线性解码精度」与「新块对 $L_{\mathrm{pred}}$ 及下游 CEM 规划的因果消融贡献」的时间差——从而在单次可控扩容的微观时间尺度上，直接检验「表征先行、功能随后」的涌现时序假说！
### 延伸思考

- **【原论文结论】**在 LeWM-JEPA 世界模型中，从 1 头 2 层（283K）起步的 SCG 通过比特精确的保函数扩宽/扩深与纯 $L_{\mathrm{pred}}$ 试错回滚，可在 2D 与 60D 合成任务上自动选择匹配瓶颈的扩容轴（分别降损 49.0% 与 20.3%），在 60D 上实现约 56 倍于固定大模型的参数效率，并在 2D 上凭借避免过度配置惩罚反超 5.7M 固定大模型 23%；同时揭示固定 12 层 ViT 第 3–12 层高度冗余（残差比 $0.9 \to 0.15$）且表征有效秩在 2D 与 60D 上均压缩至约 3。
- **【我们的推测 1】用「有效秩** $\approx 3$ **却需扩深」反推潜空间非线性叠加几何**：RQ4b 报告了一个极其反直觉的细节——即便在 60 维状态的 30-Object 任务上，编码器输出的有效秩也只有约 3，而且 SCG 拒绝了扩宽（$d_{\mathrm{model}}\; 64 \to 128$）却接受了扩深（$2 \to 3$ 层）！我们推测，这很可能说明在 30-Object 中 60 个状态维并非被线性正交地展开在 192 维投影空间中，而是通过**高度非线性的流形折叠或叠加编码**压缩进了低有效秩子空间；浅层 2 块无法完成从像素到该非线性折叠动力学流形的映射，因此增加第 3 块深度立竿见影地降低了预测误差。若对 SCG 扩深前后的 30-Object 表征同时测算**线性探针** $R^2$**、非线性 MLP 探针** $R^2$ **与局域内禀维度（TwoNN）**，就能直接看清第 3 层块到底是在「展开线性可解的物理因子」，还是在「精炼预测所需的低维非线性动力学流形」。
- **【我们的推测 2】双向「宽度优先 vs 深度优先」对称消融 + 动态神经分裂（结合 D27）**：因为 SCG 的 Algorithm 1 硬编码了先试宽度、失败再试深度，在同时存在轻度表征瓶颈与重度计算瓶颈的任务上，可能会因宽度侥幸过 2% 阈值而错失收益更大的深度扩张。若改为并行/对称试探宽与深并择优保留，甚至在宽度扩容时把 D28 的「新增稠密头」与 **D27 的「固定参数稀疏神经元分裂（FPE）」**结合——先尝试零增参的稀疏神经元分裂释放叠加干扰，仅当无增参分裂触顶后再注入新参数头或新深度块——即可构建出一条从「重排已有连接 $\to$ 增宽独立通道 $\to$ 增深组合层次」的三级可控生长谱系。
- **【我们的推测 3】把 SCG 扩容事件转化为「涌现相变」的在线探针实验室**：在讨论 01 第 13 节的学习过程追踪路线中，我们一直希望捕捉表征从「散乱统计相关」跃迁为「可复用几何变换」的瞬间。SCG 恰好把原本模糊的训练过程切分出了由预测平台期界定的清晰阶段（Phase 0: 最小核收敛 $\to$ 扩容脉冲 $t^*$ $\to$ Phase 1: 扩容后功能分化与新平台）。如果在一个包含多物体交互 + 可组合新任务的 JEPA 基准上，记录每次 $t^*$ 前后的表征分化、零样本规划迁移率与神经正交性，就有望直接观测到「新容量何时只是过拟合冗余、何时真正催生出可跨任务复用的新抽象维度」。
### 阅读指引

- **快速抓主线（10 分钟）**：读 Abstract 与 Section 1（关注固定 12 层 ViT 第 3–12 层残差比 $0.9 \to 0.15$ 的动机），直接看 Algorithm 1（p. 5）与 Table 1、Table 3、Table 5（pp. 7, 9）以及 Fig. 1（p. 8），即可掌握核心机制与全部主实验结果。
- **深度抠细节与批判性审读（25 分钟）**：细读 Section 2.1–2.4（Eq. 1、宽/深保函数构造与瓶颈二分理论）、Section 3.3–3.4（Table 4 比特精确保函数、RQ4a 纯 $L_{\mathrm{pred}}$ 触发与 RQ4b 有效秩 $\approx 3$ 的深刻发现），并重点对照 Table 3 审视 0 扩容种子与 Fixed Small 的微小偏差，以及 Section 4–5 的局限与「目标有序学习」讨论。
- **避坑提示**：注意本文所有性能指标均为潜空间预测 MSE（$L_{\mathrm{pred}}$），尚未包含下游 CEM 控制规划成功率；且每任务仅 3 颗种子、最多仅扩容 1 次，在引用其 49% / 23% / 56$\times$ 数据时应如实交代单种子触发与合成环境前提。
### 中英术语表

| 英文术语 | 中文译名 | 本文中的具体含义 |
|---|---|---|
| Joint-Embedding Predictive Architecture (JEPA) | 联合嵌入预测架构 | 在抽象潜表征空间而非像素空间预测未来观测嵌入的自监督世界模型框架（LeCun, 2022） |
| LeWorldModel (LeWM) | LeWM 世界模型 | Maes et al. (2026) 提出的无 EMA、无 stop-gradient 端到端像素 JEPA 世界模型，仅含预测 MSE 与 SIGReg 两项损失 |
| Sketched Isotropic Gaussian Regularizer (SIGReg) | 草图各向同性高斯正则器 | 基于特征函数匹配 Epps-Pulley 正态性检验的防坍缩正则项（Balestriero & LeCun, 2025），强制潜空间各维度统计独立 |
| Successive Capacity Growth (SCG) | 渐进式容量增长 | 本文提出的自适应编码器生长框架：从 283K 极小 ViT 起步，按预测损失平台期触发保函数扩宽或扩深并支持精确回滚 |
| Function-preserving expansion | 保函数扩张 | 改变网络宽度或深度后在全部输入上严格保持前向输出与损失不变（`fp_ratio = 1.0, abs_diff = 0.0`）的架构变换 |
| Test-and-verify with rollback | 测试-验证-回滚机制 | 在平台期深拷贝权重与优化器状态后试探扩容 2 轮，仅当 $L_{\mathrm{pred}}$ 改善 $>2\%$ 时保留、否则无损回滚的在线触发策略 |
| Representational vs. computational bottleneck | 表征瓶颈 vs. 计算瓶颈 | 本文对预测平台期的理论二分：前者因潜空间维数不足需扩宽，后者因高阶非线性组合深度不足需扩深 |
| Residual ratio | 残差比 | 衡量 Transformer 块非线性变换输出相对残差流输入幅值比例的指标，用于量化层冗余度与新增深层块的激活程度 |
| Effective rank | 有效秩 | 衡量表征协方差谱分布有效维度的指标；本文发现 2D 与 60D 任务均压缩至 $\approx 3$，故不适合作为扩容触发信号 |
| Over-provisioning penalty | 过度配置惩罚 | 当模型容量远超任务内在复杂度时，冗余参数拟合干扰噪声并恶化优化地形、导致大模型预测性能反不如紧凑模型的现象 |
| Target-ordered learning | 目标有序学习 | 按任务需求先后逐级增长低层独立维度（宽）与高层组合抽象（深），而非事前一次性分配冗余容量的有序学习范式 |
