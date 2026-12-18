# 3DGS 共享物理表征（Splats Are Measurements）

> Notion 原页：https://www.notion.so/3c651f3253a980fda74cef01b2f228db

- 目前论文最大的写作问题不是“不够漂亮”，而是主角太多：carrier quotient、response quotient、dynamic binding、hybrid atlas 都在争夺
中心位置。若目标是提高发表概率，我会把全文重写成一个单主张故事，并把机制图册降为应用与远景；下面我先用最邻近的 3DGS 动力学论文
校准差异，再给出可直接照着改的标题、摘要、章节和图表方案。
◦ Searching the web

- Searched the web for [https://arxiv.org/abs/2311.12198](https://arxiv.org/abs/2311.12198)
─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────

- 如果目标首先是“把论文发出来”，目前论文需要的不是局部润色，而是更换主叙事。现稿把 carrier quotient、response quotient、dynamic
binding、hybrid atlas 同时作为主角，显得宏大但分散。我的建议是保留约 30% 的理论和材料，重组 70% 的故事。
### 新的唯一主张

> 3DGS 是逐场景、非唯一的渲染测量载体；我们把可变基数的 Gaussian measure 转换为跨独立拟合、跨时间和跨场景共享的物理表征。

最适合全文反复使用的句子是：

> Splats are measurements; quotient coordinates are representations.

开篇可以直接写：

> 3DGS is commonly called a representation—but a representation for what? It faithfully reconstructs one scene, yet two
> optimizations of the same physical scene may produce incompatible primitive sets. A representation for learning physical laws
> must remain comparable across these realizations.

这个 hook 比直接介绍 mechanism atlas 强很多。

### 标题建议

首选：

> Splats Are Measurements, Not States: Learning Shared Physical Representations from 3D Gaussian Measures

或者保留当前风格：

> From Splats to States: Learning Quotient Representations for Physical Dynamics

From Splats to Laws 有点过大，因为当前还没有真正完成 law discovery；States 更准确，也更容易防守。

### 现有内容如何取舍

当前内容                          新论文中的位置
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Carrier non-identifiability       全文核心问题
────────────────────────────────  ────────────────────────────────────
Gaussian measure、共享加性读出    核心方法
────────────────────────────────  ────────────────────────────────────
Split/clone invariance            核心理论和实验
────────────────────────────────  ────────────────────────────────────
Sufficiency、防止常数表示         核心训练约束
────────────────────────────────  ────────────────────────────────────
真实 3DGS token 与写回            核心系统证据
────────────────────────────────  ────────────────────────────────────
P6 straightness 失败              Introduction 中一段动机 + ablation
────────────────────────────────  ────────────────────────────────────
Intervention/action prediction    用来证明表征保留物理信息
────────────────────────────────  ────────────────────────────────────
Response Gram / MA1               附录或删除
────────────────────────────────  ────────────────────────────────────
MA2 dynamic binding               附录中的未来应用
────────────────────────────────  ────────────────────────────────────
Hybrid atlas、guard/reset         移出主文，放 Discussion
────────────────────────────────  ────────────────────────────────────
大量机制识别理论                  缩成一小节 downstream extension

最重要的调整是：机制学习不再是论文的主贡献，而是证明这个表示“有用且包含物理信息”的下游任务。

### 方法只保留一个核心公式

## [

\mu=\sum_i m_i\delta_{z_i},
\qquad
\beta_u

## F_\theta(\mu_u)

\sum_i \pi_{ui}m_i p_\theta(\tilde z_i).
]

围绕它讲清楚四件事：

1. (\mu) 是逐场景 3DGS measurement posterior；
2. (p_\theta) 跨位置、时间和场景共享；
3. 加性使其对排列及共址质量守恒 split/merge 精确不变；
4. sufficiency 和 action prediction 防止 (\beta) 塌缩。
这里必须明确定义“共享表征”：

- 参数跨场景共享；
- 输出坐标跨场景可比较；
- 对 carrier nuisance 稳定；
- 保留预测和干预所需信息；
- 能迁移到未见场景和动作。
这可以避免审稿人用“3DGS 本来就是 representation”进行语义反驳。

### 建议的新摘要

下面这个版本可以直接作为英文摘要骨架，结果位置暂时保留：

> 3D Gaussian Splatting is often treated as a scene representation, yet its primitives are optimized independently for each
> scene and are non-canonical under permutation, splitting, cloning, and pruning. Consequently, raw splats provide an effective
> rendering carrier but not a shared state space in which physical dynamics can transfer. We introduce a shared functional
> representation of weighted Gaussian measures that maps variable-cardinality carriers to comparable local coordinates.
> Additive probes provide exact invariance to permutation and co-located mass-preserving split/merge, while cross-realization
> consistency, predictive sufficiency, and action-response objectives prevent information collapse. Unlike methods that attach
> physical identity directly to persistent Gaussians, our representation does not assume primitive correspondence and maps
> predicted physical updates back to the original renderer. Across independently fitted carriers, held-out actions, and real
> interaction sequences, [RESULTS REQUIRED].

### Figure 1 必须重画

Figure 1 应当一眼讲完整故事：

同一物理场景
├── 3DGS fit A：50k splats
├── 3DGS fit B：80k splats
└── 3DGS fit C：不同 split/prune history
↓ shared Fθ
相同/接近的 β state
↓ dynamics/action
held-out future prediction
↓ transport/write-back
各自原始 3DGS renderer

旁边再放一个反例：

被动图像/轨迹相似

- 干预响应不同
→ β 必须保留差异
这张图应该取代当前复杂的 mechanism-atlas 图。

### 主实验必须围绕“表征”设计

至少需要四个主问题：

#### E1：同一个世界的不同 3DGS 拟合是否得到相同表征？

对同一场景改变：

- 训练随机种子；
- Gaussian 初始化数量；
- ADC/split/prune schedule；
- 相机训练子集；
- 训练步数或实现。
比较 representation drift、same-state retrieval 和 carrier-OOD 泛化。

#### E2：稳定性是不是来自信息删除？

同时报告：

- effective rank；
-状态/geometry reconstruction；
- held-out action prediction；
- future dynamics；
- constant、low-rank 和 random representation controls。
#### E3：共享 (F_\theta) 是否真的优于简单聚合？

基线：

- raw Gaussian matching；
- fixed moments；
- random DeepSets；
- learned DeepSets/Set Transformer；
- per-scene (F_\theta)；
- persistent control particles；
- capacity-matched downstream encoder。
如果 learned shared (F_\theta) 不能超过 fixed moments，这篇论文的学习贡献就不成立。

#### E4：真实 3DGS 能否形成闭环？

使用已有真实链路展示：

RGB → independently fitted 3DGS
→ shared representation
→ held-out action prediction
→ physical update
→ original Gaussian PLY write-back
→ geometry / future-view evaluation

当前单 episode 的 0.07554 → 0.02322 m 可以作为 pilot，但投稿需要扩展到多个独立 episode。

### 理论只需要三个漂亮结果

1. 对排列、零质量原子和共址质量守恒 split/merge 的精确不变性；
2. 对实际位置发生变化的 split，误差由 (p_\theta) 的 Hessian 和 split covariance 控制的二阶近似；
3. invariance 不能单独保证表征质量，因此必须与 sufficiency 或 task prediction 联合。
这三条已经足够形成完整理论故事。Response Gram、Ho–Kalman、hybrid identification 会让论文像两三篇工作拼接在一起。

### Related Work 的对比句

已有方法往往将 Gaussian 直接物理化：PhysGaussian ([https://arxiv.org/abs/2311.12198](https://arxiv.org/abs/2311.12198)) 让渲染与模拟共享 Gaussian
kernels，GS-Dynamics ([https://arxiv.org/abs/2410.18912](https://arxiv.org/abs/2410.18912)) 在 downsampled control particles 上学习动力学，PIDG
([https://arxiv.org/abs/2511.06299](https://arxiv.org/abs/2511.06299)) 将 Gaussian 视为 Lagrangian material points。

你的区别应该写成：

> Prior work physicalizes individual splats or persistent control particles. We instead treat splats as a non-canonical
> measurement carrier and learn a shared representation of their equivalence class.

这句话就是 Related Work 的核心。

### 最终论文结构

1. Introduction：3DGS 有参数，但没有跨场景共享坐标；
2. Problem：carrier non-identifiability；
3. Method：Gaussian measure + shared functional readout；
4. Theory：exact/approximate refinement stability；
5. Experiments：independent refits、sufficiency、action transfer、real write-back；
6. Related Work；
7. Limitations and Conclusion；
8. Appendix：MA1、MA2、mechanism atlas 作为扩展。
最关键的一点是：漂亮故事不能替代 learned (F_\theta) 的证据。当前固定质量聚合和精确 clone 测试证明接口正确，但真正决定能否发表的
是：

> 一个共享学习的 (F_\theta)，是否在独立 3DGS 重建之间比固定矩、随机 DeepSets 和普通集合网络更稳定，同时更好地保留 held-out
> physical response。

只要这个主结果成立，整篇论文会从“宏大的未来计划”变成一篇集中、容易理解、也更容易评审的 representation-learning 论文。
