# A18｜Joseph et al. 2026｜Interpreting Physics in Video World Models｜视频世界模型如何表征物理量

> Notion 原页：https://www.notion.so/43951f3253a98130884acbae7ea46bd1

> 🧭 **视频模型里藏着物理引擎变量吗？**  Do video encoders hold compact physics-engine variables?

**Interpreting Physics in Video World Models**  ·  ICML 2026

Sonia Joseph, Quentin Garrido, Randall Balestriero, Matthew Kowal, Thomas Fel, Shahab Bakhtiari, Blake Richards, Mike Rabbat

**原文**  [arXiv 2602.07050](https://arxiv.org/abs/2602.07050)　·　[PDF](https://arxiv.org/pdf/2602.07050)

**形式**　中英双语精读 2 页 + 本页全文左英右中双栏对照（含摘要、§1–§10 全部正文、影响声明与全部附录 A–C、表 1–4、图注 1–24），另附英文原文 33 页。精读由 Opus 5.5 起草、Codex 校订；页内全文中英对照按所附英文 PDF（arXiv 2602.07050）逐段精译校对。

> 📎 *pdf: `A18-joseph-2026-video-physics.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A18-arXiv-2602.07050.pdf`* — Interpreting Physics in Video World Models （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 视频模型里藏着物理引擎变量吗？</summary>

**直觉与问题 · Question**　原文 2, 5 页

设想一个在地面上滚动的球。在V-JEPA 2和VideoMAE-v2-G内部，线性读出从早期层就能得到球有多快，但球朝哪个方向运动要到约三分之一深度才可读。作者称这一过渡为“物理涌现区”。论文追问这些模型是否带有紧凑、可复用的物理变量。作者认为证据更支持分布式、任务特定的编码，这一结论建立在探针与干预之上。

Picture a ball rolling across a floor. Inside V-JEPA 2 and VideoMAE-v2-G, a linear readout recovers how fast it moves from early layers. Which way it moves becomes readable only near one-third depth, a transition the authors call the Physics Emergence Zone. They ask whether such models carry compact, reusable physics variables. They argue the evidence favors distributed, task-specific codes, an interpretation built on probes and interventions.

**研究方法 · Method**　原文 3–4 页

编码器保持冻结。作者在每一层的残差流上训练线性探针，输入是时空图块的均值池化，并辅以保留图块结构的注意力MLP探针。预测目标包括IntPhys的可能与不可能标签，以及Kubric合成小球视频中已知的速度v=(vx, vy)、速率r=‖v‖、方向θ和加速度。线性探针只说明信息可被线性读出，并不说明编码器使用了它，线性探针失败也不等于信息不存在。

The encoders stay frozen. At every layer the authors read the residual stream with linear probes on mean-pooled space–time patches, plus attentive-MLP probes that keep patch structure. Targets are IntPhys possible-versus-impossible labels and Kubric ball videos with known velocity v=(vx, vy), speed r=‖v‖, direction θ and acceleration. A linear probe shows what is linearly accessible. It does not show that the encoder uses that information, and a failed linear probe does not show absence.

**关键证据 · Evidence**　原文 6, 28 页

表2对局部注意力做了因果干预。仅在V-JEPA 2的物理涌现区内抑制近邻注意力，基线方向R²为0.97，IntPhys准确率78.3%，ImageNet准确率33.7%。时间抑制（t=3个时间块）后分别为0.83、51.9%和30.3%，时空联合抑制（s=3个图块，t=1）后为0.14、61.7%和33.1%。这说明该区的局部时空注意力支撑了运动与合理性的探针读数，而静态分类读数变化较小。

Table 2 tests local attention causally. Suppressing nearby attention only inside the Physics Emergence Zone of V-JEPA 2, baseline direction R² was 0.97, IntPhys accuracy 78.3% and ImageNet accuracy 33.7%. Temporal suppression (t=3 tubelets) gave 0.83, 51.9% and 30.3%. Combined suppression (s=3 patches, t=1) gave 0.14, 61.7% and 33.1%. This shows that probe readouts of motion and plausibility depend on local spatiotemporal attention there, while the static classification readout changes less.

**再看一步 · Second result**　原文 7, 31–33 页

操控实验补充了干预层面的证据。反复训练线性探针并投影掉其方向，结果显示方向在图 22 的停止阈值下可由数十个正交方向读出。在V-JEPA 2-L第8层，用20个训练集探针张成的子空间改写激活后，独立评估探针（图 24）相对90°目标的误差从82.9°降到11.9°，只用1至5个探针时误差仍高于50°。成功由探针判定，模型行为是否随之改变尚未检验。

Steering adds interventional evidence. Repeatedly training linear probes and projecting out their directions suggests direction spans dozens of directions under the stopping rule in Fig. 22. At layer 8 of V-JEPA 2-L, rewriting activations within a subspace built from 20 train-set probes cut a held-out probe’s error (Fig. 24) to the 90° target from 82.9° to 11.9°, while 1–5 probes left error above 50°. Success is judged by a probe, so behavioral change remains untested.

**结论边界 · Limits**　原文 6, 25 页

正交结论依赖探针权重。方向与IntPhys子空间的平均主角度为69°至75°，重叠7%至13%，与d=1024中同维随机子空间的基线相当（表3）。但二分类IntPhys探针只需少数判别方向，模型仍可能以非线性方式把方向信息送入合理性判断。结果还来自冻结编码器和仅含8个方向的合成小球，这组方向操控尚未检验训练动态与自然视频上的泛化。

The orthogonality claim rests on probe weights. Mean principal angles between direction and IntPhys subspaces were 69°–75°, with 7–13% overlap, matching the random baseline for subspaces of that size in d=1024 (Table 3). Yet a binary IntPhys probe needs only a few discriminative directions, so the model could still route direction information nonlinearly into plausibility judgments. Results also come from frozen encoders and a synthetic ball with eight directions, leaving training dynamics and generalization of this steering test to natural videos open.

**实验设想 · Proposed test**　未实施

我们建议在V-JEPA 2-L第8层，对IntPhys时空连续性片段在断点前把方向子空间读出的方向旋转180°。对照组在同维随机子空间中施加等范数操控。指标是违背预期框架中预测器的潜空间惊讶值。若只有真实操控改变惊讶值，说明方向信息被预测所使用，尽管探针子空间近乎正交。若两者都无影响，还需区分编码冗余、干预失效和任务不依赖方向。

We propose steering the direction subspace at layer 8 of V-JEPA 2-L in IntPhys spatiotemporal-continuity clips, rotating decoded direction by 180° before the breakpoint. The control applies equal-norm steering in a random subspace of matched dimension. The metric is the predictor's latent surprise from the violation-of-expectation setup. If only true steering shifts surprise, prediction uses direction despite nearly orthogonal probe subspaces. A null result leaves redundancy, an ineffective edit and non-use open.

</details>

### 一句话结论

视频编码器中的运动方向可以线性读出，可靠改变独立探针的读数却需要同时干预许多特征。

### 这篇在回答什么问题

设想一个在地面上滚动的球。在V-JEPA 2和VideoMAE-v2-G内部，线性读出从早期层就能得到球有多快，但球朝哪个方向运动要到约三分之一深度才可读。作者称这一过渡为“物理涌现区”。论文追问这些模型是否带有紧凑、可复用的物理变量。作者认为证据更支持分布式、任务特定的编码，这一结论建立在探针与干预之上。

### 核心想法和方法

编码器保持冻结。作者在每一层的残差流上训练线性探针，输入是时空图块的均值池化，并辅以保留图块结构的注意力MLP探针。预测目标包括IntPhys的可能与不可能标签，以及Kubric合成小球视频中已知的速度v=(vx, vy)、速率r=‖v‖、方向θ和加速度。线性探针只说明信息可被线性读出，并不说明编码器使用了它，线性探针失败也不等于信息不存在。

### 关键结果

表2对局部注意力做了因果干预。仅在V-JEPA 2的物理涌现区内抑制近邻注意力，基线方向R²为0.97，IntPhys准确率78.3%，ImageNet准确率33.7%。时间抑制（t=3个时间块）后分别为0.83、51.9%和30.3%，时空联合抑制（s=3个图块，t=1）后为0.14、61.7%和33.1%。这说明该区的局部时空注意力支撑了运动与合理性的探针读数，而静态分类读数变化较小。

操控实验补充了干预层面的证据。反复训练线性探针并投影掉其方向，结果显示方向在图 22 的停止阈值下可由数十个正交方向读出。在V-JEPA 2-L第8层，用20个训练集探针张成的子空间改写激活后，独立评估探针（图 24）相对90°目标的误差从82.9°降到11.9°，只用1至5个探针时误差仍高于50°。成功由探针判定，模型行为是否随之改变尚未检验。

### 假设和局限

正交结论依赖探针权重。方向与IntPhys子空间的平均主角度为69°至75°，重叠7%至13%，与d=1024中同维随机子空间的基线相当（表3）。但二分类IntPhys探针只需少数判别方向，模型仍可能以非线性方式把方向信息送入合理性判断。结果还来自冻结编码器和仅含8个方向的合成小球，这组方向操控尚未检验训练动态与自然视频上的泛化。

### 和「SMT / 涌现」课题的关系

方向只需要一个角度来描述，八个等概率方向只有 3 bit。估计方向的正交读出个数还取决于噪声与停止阈值。把这个数当作信息量，会混淆编码冗余与独立变量的数量。

### 可以动手的小实验

本笔记提出的实验，尚未执行。我们建议在V-JEPA 2-L第8层，对IntPhys时空连续性片段在断点前把方向子空间读出的方向旋转180°。对照组在同维随机子空间中施加等范数操控。指标是违背预期框架中预测器的潜空间惊讶值。若只有真实操控改变惊讶值，说明方向信息被预测所使用，尽管探针子空间近乎正交。若两者都无影响，还需区分编码冗余、干预失效和任务不依赖方向。

### 阅读指引

先看第 6 页表 2，再对照附录图 22 和图 24。改变探针读数与改变预测行为使用不同的评分标准。

### 术语表

线性探针 Linear probe · 在冻结激活上学习的线性读出。

激活操控 Activation steering · 主动修改中间特征，再在独立指标上测量效果。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)

---

## 全文中英对照 · Full-Text Bilingual Edition

### Abstract ｜ 摘要

A long-standing question in physical reasoning is whether video-based models need to rely on factorized representations of physical variables in order to make physically accurate predictions, or whether they can implicitly represent such variables in a task-specific, distributed manner. While modern video world models achieve strong performance on intuitive physics benchmarks, it remains unclear which of these representational regimes they implement internally. Here, we present the first interpretability study to directly examine physical representations inside large-scale video encoders. Using layerwise probing, subspace geometry, patch-level decoding, and targeted attention ablations, we characterize where physical information becomes accessible and how it is organized within encoder-based video transformers.

物理推理领域一个由来已久的问题是：基于视频的模型是否需要依赖物理变量的分解表征才能做出物理上准确的预测，抑或它们能够以分布式、任务特定的方式隐式地表征这些变量。尽管现代视频世界模型在直觉物理基准测试中取得了强劲表现，但它们在内部究竟实现了哪一种表征机制仍不清楚。本文提出了首个直接剖析大规模视频编码器内部物理表征的可解释性研究。借助逐层探针、子空间几何分析、图块级解码以及定向注意力消融，我们刻画了物理信息在基于编码器的视频 Transformer 中于何处变得可获取，以及它是如何组织的。

Across architectures, we identify a sharp intermediate-depth transition—which we call the Physics Emergence Zone—at which physical variables become accessible. Physics-related representations peak shortly after this transition and degrade toward the output layers. Decomposing motion into explicit variables, we find that scalar quantities such as speed and acceleration are available from early layers onwards, whereas motion direction becomes accessible only at the Physics Emergence Zone. Notably, we find that direction is encoded through a high-dimensional population structure with circular geometry, requiring coordinated multi-feature intervention to control. These findings suggest that modern video models do not use factorized representations of physical variables like a classical physics engine. Instead, they use a distributed representation that is nonetheless sufficient for making physical predictions.

在多种架构中，我们均发现了一个位于中间深度的陡峭转变——我们称之为物理涌现区（Physics Emergence Zone）——物理变量正是在此处变得可获取。与物理相关的表征在这一转变之后不久达到峰值，并朝着输出层逐渐退化。将运动分解为显式变量后，我们发现速率和加速度等标量从早期层起便可获取，而运动方向仅在物理涌现区才变得可获取。值得注意的是，我们发现方向是通过一种具有环形几何的高维群体结构进行编码的，需要跨多个特征的协同干预才能加以控制。这些发现表明，现代视频模型并不像经典物理引擎那样使用物理变量的分解表征；相反，它们采用了一种分布式表征，尽管如此，这种表征仍足以做出物理预测。

### 1. Introduction ｜ 1. 引言

Despite rapid progress in video modeling, it remains unclear whether—and how—video world models represent physical information internally. Prior work has largely addressed this question indirectly, evaluating downstream performance on physics benchmarks while treating the model as a black box (Yi et al., 2020; Garrido et al., 2025; Motamed et al., 2025). As a result, we lack answers to fundamental representational questions: Where in the network physical information is constructed (if at all)? How it is organized across layers and patches? What geometric form does it take?

尽管视频建模取得了飞速进展，但视频世界模型在内部是否——以及如何——表征物理信息仍不明确。先前的研究大多以间接方式探讨这一问题，即把模型视为黑箱，仅通过物理基准上的下游性能对其进行评估 (Yi et al., 2020; Garrido et al., 2025; Motamed et al., 2025)。因此，我们仍缺乏对若干基础表征问题的回答：物理信息在网络的何处构建（如果确实构建了的话）？它在不同层和图块之间是如何组织的？它呈现何种几何形态？

Understanding this internal organization has implications beyond benchmark accuracy. A model that infers stable physical structure from video could aid scientific modeling in regimes where analytic simulators are incomplete or unavailable, including climate systems, fluid dynamics, and materials science. Models that infer physical variables in a factorized manner—i.e., with distinct representations for quantities such as direction or momentum—could provide interpretable windows into the governing dynamics of the system being modeled rather than black-box predictions alone. These questions closely mirror debates from cognitive science, where accounts of physics representation are often divided between physics engine-based views, which posit compact and reusable latent state variables (Battaglia et al., 2013; Ullman et al., 2017), and heuristic-based views, which emphasize domain-specific rules or perceptual shortcuts without an explicit physics engine (Siegler, 1976; Vasta & Liben, 1996; Davis et al., 2017).

理解这种内部组织方式的意义远不止于基准测试的准确率。一个能够从视频中推断稳定物理结构的模型，可以在解析模拟器不完备或不可用的领域助力科学建模，包括气候系统、流体力学和材料科学。以分解方式推断物理变量的模型——即为方向或动量等物理量建立彼此独立的表征——能够为洞察所建模系统的控制动力学提供可解释的窗口，而不仅仅是输出黑箱预测。这些问题与认知科学中的争论高度呼应：在认知科学中，关于物理表征的解释通常分为基于物理引擎的观点与基于启发式的观点，前者假定存在紧凑且可复用的潜状态变量 (Battaglia et al., 2013; Ullman et al., 2017)，而后者则强调无需显式物理引擎的领域特定规则或感知捷径 (Siegler, 1976; Vasta & Liben, 1996; Davis et al., 2017)。

In this paper, we present one of the first interpretability analyses of physical variables in video world models. Using layerwise probing, subspace analysis, and targeted ablations, we map where physical information becomes accessible, how it is structured, and what computational substrate supports it.

在本文中，我们提出了首批针对视频世界模型中物理变量的可解释性分析之一。借助逐层探针、子空间分析和定向消融，我们刻画了物理信息在何处变得可获取、如何组织结构，以及由何种计算基底所支撑。

Physical reasoning in video world models is not formally defined, but broadly refers to the ability to infer object properties, dynamics, and interactions, such as solidity, continuity, and causality (Xue et al., 2023). To this end, we narrow our focus to two complementary diagnostic tasks designed to examine the internal organization supporting physically coherent behavior. First, we analyze a physics task in which models distinguish possible from impossible videos (Riochet et al., 2021; Garrido et al., 2025), capturing coarse-grained physical features including object permanence, shape constancy, and spatiotemporal continuity. Second, to enable fine-grained analysis with ground-truth physical variables, we construct a synthetic toy-ball dataset with precisely controlled velocity and acceleration. Rather than aiming for exhaustive coverage of physical reasoning, we examine in-depth how physical information is structured, transformed, and reused for these two tasks on two state-of-the-art video encoders, V-JEPA 2 (Large, Huge, and Giant) (Assran et al., 2025) and VideoMAE-v2 G (Wang et al., 2023).

视频世界模型中的物理推理尚无形式化定义，但广义上指推断物体属性、动力学及交互（如实体性、连续性和因果性）的能力 (Xue et al., 2023)。为此，我们将研究聚焦于两项互补的诊断任务，旨在考察支撑物理连贯行为的内部表征组织。首先，我们分析一项要求模型区分物理可能与不可能视频的物理任务 (Riochet et al., 2021; Garrido et al., 2025)，该任务捕捉包括物体恒存性、形状恒常性和时空连续性在内的粗粒度物理特征。其次，为了基于真值物理变量开展细粒度分析，我们构建了一个精确控制速度与加速度的合成玩具球数据集。我们并不追求对物理推理进行穷尽式覆盖，而是在两种最先进的视频编码器——V-JEPA 2（Large、Huge 与 Giant）(Assran et al., 2025) 和 VideoMAE-v2 G (Wang et al., 2023)——上，深入探究物理信息在这两项任务中是如何组织、变换和复用的。

**Table 1.** We consider five distinct possible representations of physics inside video world models. Our findings favor distributed, task-specific representations instead of physics-engine-style assumptions (see Section 8.1 for a discussion).

**表 1.** 我们考察了视频世界模型内部五种不同的潜在物理表征形式。我们的发现支持分布式、任务特定的表征，而非物理引擎式的假设（详见第 8.1 节的讨论）。

| Physics-engine assumption | Interpretability prediction | Our finding |
|---|---|---|
| Staged derivation | Acceleration is derived from velocity intermediates | Acceleration is decodable at the same stage as velocity without an explicit intermediate velocity state (Sec. 5.2) |
| Cartesian representation | Motion encoded as $(v_x, v_y)$ | Polar factorization (speed, direction) dominates (Sec. 5.3) |
| Shared latent physics | Motion variables reused across physical tasks | Direction and intuitive-physics subspaces are nearly orthogonal (Sec. 6.2) |
| Compact state variables | Motion variables occupy low-dimensional subspaces | Direction spans tens of approximately orthogonal components, steering requires dozens of dimensions (Sec. 7.2) |
| Object-centric state slots | Motion decodable from specific spatial or temporal patches | Direction becomes spatially redundant across patches post-Physics Emergence Zone (App. C.5) |

| 物理引擎假设 | 可解释性预测 | 我们的发现 |
|---|---|---|
| 分阶段推导 | 加速度由速度中间态推导而来 | 加速度与速度在同一阶段即可解码，无需显式的速度中间状态（第 5.2 节） |
| 笛卡尔表征 | 运动被编码为 $(v_x, v_y)$ | 极坐标分解（速率、方向）占主导地位（第 5.3 节） |
| 共享物理潜变量 | 运动变量在不同物理任务间复用 | 方向子空间与直觉物理子空间近似正交（第 6.2 节） |
| 紧凑状态变量 | 运动变量占据低维子空间 | 方向跨越数十个近似正交的分量，操控需要数十个维度（第 7.2 节） |
| 以物体为中心的状态槽 | 运动可从特定的空间或时间图块中解码 | 在物理涌现区之后，方向信息在各图块间变得空间冗余（附录 C.5） |

Across all of the models tested, the representation of physics-related information emerges sharply at approximately one-third depth—a transition we call the Physics Emergence Zone. The representation of physical variables then peaks in the middle layers, and degrades toward the output. Decomposing motion into finer-grained variables, we find that scalar quantities like speed and acceleration are accessible at the earliest layers, while directional information becomes accessible only at the Physics Emergence Zone. Acceleration does not require an explicit velocity intermediate and can be approximated directly by a single MLP. Direction is a reliable diagnostic of the transition, co-emerging with the ability to distinguish physically impossible videos from physically plausible ones, and with performance on temporal reasoning tasks, such as detecting shuffled videos.

在所有受测模型中，与物理相关信息的表征都在大约三分之一深度处急剧涌现——我们将这一转变称为物理涌现区。物理变量的表征随后在中间层达到峰值，并向输出层逐渐退化。将运动分解为更细粒度的变量后，我们发现速率和加速度等标量在最早期层便可获取，而方向信息仅在物理涌现区才变得可获取。加速度并不需要显式的速度中间表征，单个 MLP 即可直接对其进行近似。方向是这一转变的可靠诊断指标，它与区分物理不可能视频和物理合理视频的能力，以及在时间推理任务（例如检测顺序打乱的视频）上的表现共同涌现。

We next examine the relationship between possible–impossible physics judgments and motion direction. Under a physics-engine view with compact, reusable latent states, direction would be expected to support both tasks. Instead, despite their co-emergence, direction and possible–impossible judgments occupy nearly orthogonal representational subspaces, indicating task-specific representations rather than shared latent variables. Both tasks nevertheless rely on a shared circuit-level substrate: attention heads within the Physics Emergence Zone that exhibit unusually local spatiotemporal processing. Suppressing local processing of these heads in the Physics Emergence Zone substantially degrades physics and temporal reasoning performance yet leaves static tasks such as ImageNet classification largely unaffected, showing their critical role in spatiotemporal processing. In addition, we show that motion direction is represented as a high-dimensional population code with circular geometry, reminiscent of population codes in motion neuroscience, requiring coordinated intervention across dozens of dimensions, in contrast to the low-dimensional steering in language models. Overall, our results particularly favor task-specific physical representations over compact, reusable state variables (Tab. 1).

接下来，我们考察物理可能与不可能判断和运动方向之间的关系。在假定存在紧凑、可复用潜状态的物理引擎观点下，方向理应同时支撑这两项任务。然而，尽管二者共同涌现，方向与物理可能与不可能判断却占据了近似正交的表征子空间，这表明模型形成的是任务特定的表征，而非共享的潜变量。尽管如此，这两项任务仍依赖于一种共享的回路级基底：位于物理涌现区内、展现出异常局部的时空处理特性的注意力头。抑制物理涌现区内这些注意力头的局部处理会大幅削弱物理与时间推理性能，却基本不影响 ImageNet 分类等静态任务，从而证明了它们在时空处理中的关键作用。此外，我们证明运动方向被表征为一种具有环形几何的高维群体编码，这令人联想到运动神经科学中的群体编码；与语言模型中的低维操控不同，它需要跨数十个维度的协同干预。总体而言，我们的结果尤为支持任务特定的物理表征，而非紧凑、可复用的状态变量（表 1）。

### 2. Related Work ｜ 2. 相关工作

We situate our work within prior research on video world models, physical reasoning, and interpretability of video transformers.

我们将本研究置于视频世界模型、物理推理以及视频 Transformer 可解释性等既有研究的脉络之中。

#### 2.1. Video world models ｜ 2.1. 视频世界模型

A world model is a learned system whose internal representations capture reusable environmental structure to support prediction, imagination, or planning (Ha & Schmidhuber, 2018). In visual domains, this role is increasingly fulfilled by large-scale unsupervised video models spanning video prediction, robotics, and generative modeling (Ding et al., 2025; Li et al., 2025; Kong et al., 2025).

世界模型是一种通过学习构建的系统，其内部表征能够捕获可复用的环境结构，从而支持预测、想象或规划 (Ha & Schmidhuber, 2018)。在视觉领域，这一角色正日益由大规模无监督视频模型承担，涵盖视频预测、机器人学与生成建模等方向 (Ding et al., 2025; Li et al., 2025; Kong et al., 2025)。

While recent advances include diffusion-based generators (Ho et al., 2022; Blattmann et al., 2023), their computation is distributed across denoising steps, complicating representation-level analysis. We therefore focus on encoder-based video world models such as VideoMAE-v2 (Wang et al., 2023) and V-JEPA 2 (Assran et al., 2025), whose persistent intermediate representations provide a natural substrate for studying internal physical structure beyond behavioral performance.

尽管近期进展涵盖了基于扩散的生成模型 (Ho et al., 2022; Blattmann et al., 2023)，但这类模型的计算分散在多个去噪步骤之中，使表征层面的分析变得复杂。因此，我们聚焦于基于编码器的视频世界模型，如 VideoMAE-v2 (Wang et al., 2023) 和 V-JEPA 2 (Assran et al., 2025)；它们持久存在的中间表征为在行为表现之外研究内部物理结构提供了天然载体。

#### 2.2. Physical reasoning in video models and cognitive science ｜ 2.2. 视频模型与认知科学中的物理推理

Physical reasoning concerns the ability to infer object properties and interactions such as solidity, continuity, and causality (Xue et al., 2023). Despite strong predictive performance, video world models exhibit systematic failures on physical reasoning benchmarks. Models underperform on causal and counterfactual questions in CLEVRER (Yi et al., 2020), show brittleness under violation-of-expectation tests in IntPhys and IntPhys2 (Riochet et al., 2020; Bordes et al., 2025), and fail to generalize in interactive environments such as PHYRE (Bakhtin et al., 2019). Notably, perceptual realism is only weakly correlated with physical correctness (Motamed et al., 2025), raising the question of what internal representations may support physical reasoning.

物理推理涉及推断物体属性及其相互作用（如实体性、连续性和因果性）的能力 (Xue et al., 2023)。尽管具备强劲的预测性能，视频世界模型在物理推理基准测试中仍表现出系统性失效。模型在 CLEVRER (Yi et al., 2020) 的因果与反事实问题上表现不佳，在 IntPhys 与 IntPhys2 (Riochet et al., 2020; Bordes et al., 2025) 的违背预期测试中表现出脆弱性，并且在 PHYRE (Bakhtin et al., 2019) 等交互式环境中难以泛化。值得注意的是，感知逼真度与物理正确性之间仅存在弱相关 (Motamed et al., 2025)，这引出了一个核心问题：究竟是何种内部表征在支撑物理推理。

In parallel, a central debate in cognitive science concerns the representational form of physical reasoning in humans: whether physical judgments rely on compact, reusable latent states—often described as an intuitive physics engine (McCloskey, 1983; Battaglia et al., 2013; Ullman et al., 2017)—or instead arise from heuristic, domain-specific reasoning (Siegler, 1976; Vasta & Liben, 1996; Davis et al., 2017). Several reviews frame this distinction as a continuum rather than a dichotomy (Kubricht et al., 2017; Smith et al., 2023). Our work engages this debate at the representational level by analyzing how physical information is organized within video world models.

与此同时，认知科学中的一个核心争论关乎人类物理推理的表征形式：物理判断究竟依赖于紧凑、可复用的潜在状态——通常被描述为直觉物理引擎 (McCloskey, 1983; Battaglia et al., 2013; Ullman et al., 2017)——还是源于启发式、领域特定的推理 (Siegler, 1976; Vasta & Liben, 1996; Davis et al., 2017)。多篇综述将这一区分界定为连续谱而非二元对立 (Kubricht et al., 2017; Smith et al., 2023)。本研究通过分析物理信息在视频世界模型内部的组织方式，从表征层面回应了这一争论。

#### 2.3. Interpretability for video encoders ｜ 2.3. 视频编码器的可解释性

Most previous interpretability work has focused on text and images, with comparatively limited attention to video due to its higher dimensionality and temporal complexity. Existing video interpretability studies typically rely on proxy tasks or diagnostic benchmarks to assess whether models capture dynamic information, or on visualization-based approaches such as activation maximization and clustering of intermediate representations (Ghodrati et al., 2018; Hadji & Wildes, 2018; Choi et al., 2019; Buch et al., 2022; Kowal et al., 2024). These analyses have revealed strong biases toward static appearance in many video models. However, while prior work can quantify or visualize temporal concepts, it does not characterize the representational form used to construct such concepts. In contrast, we perform targeted interpretability analyses to determine where and how physical information is organized within video encoders.

以往的大多数可解释性研究主要集中在文本和图像领域，而由于视频具有更高的维度和时序复杂性，针对视频的研究相对有限。现有的视频可解释性研究通常依赖代理任务或诊断基准来评估模型是否捕获了动态信息，或者采用基于可视化的方法，如激活最大化以及对中间表征的聚类分析 (Ghodrati et al., 2018; Hadji & Wildes, 2018; Choi et al., 2019; Buch et al., 2022; Kowal et al., 2024)。这些分析揭示了许多视频模型对静态外观存在强烈偏好。然而，尽管已有工作能够量化或可视化时序概念，却未能刻画用于构建这些概念的表征形式。相比之下，我们开展了有针对性的可解释性分析，以明确物理信息在视频编码器内部位于何处以及如何组织。

### 3. Models and Probing Methodology ｜ 3. 模型与探针方法

We study two state-of-the-art video transformer architectures and evaluate physical reasoning using a layer-wise probing methodology.

我们研究了两种最先进的视频 Transformer 架构，并采用逐层探针方法评估其物理推理能力。

#### 3.1. Models ｜ 3.1. 模型

Based on the Joint Embedding Predictive Architecture, V-JEPA 2 (Assran et al., 2025) trains an encoder $f_\theta$ to map spatiotemporal patches to latent representations, while a predictor $g_\phi$ forecasts representations of masked or future patches. This predictive objective encourages temporally structured features over low-level appearance. The architecture extends a vision transformer to video using space–time patches with RoPE embeddings. We analyze the frozen pretrained encoder $f_\theta$.

基于联合嵌入预测架构（Joint Embedding Predictive Architecture），V-JEPA 2 (Assran et al., 2025) 训练一个编码器 $f_\theta$ 将时空图块映射为潜在表征，同时由一个预测器 $g_\phi$ 预测被掩码或未来图块的表征。这种预测目标促使模型学习具有时序结构的特征，而非低层外观特征。该架构采用带有 RoPE 嵌入的时空图块，将视觉 Transformer 扩展至视频领域。我们对冻结的预训练编码器 $f_\theta$ 进行分析。

In contrast to V-JEPA 2’s latent prediction objective, VideoMAE V2 (Wang et al., 2023) employs masked autoencoding: a large fraction of patches is masked and an encoder-decoder reconstructs the missing pixels, with only the encoder retained after pretraining. This pixel-level reconstruction loss directly incentivizes the preservation of visual detail. We analyze the frozen pretrained encoder and contrast its internal representations with those learned by V-JEPA 2.

与 V-JEPA 2 的潜在预测目标不同，VideoMAE V2 (Wang et al., 2023) 采用掩码自编码范式：将很大比例的图块掩码，由编码器-解码器重建缺失像素，并在预训练后仅保留编码器。这种像素级重建损失直接激励模型保留视觉细节。我们分析了该冻结的预训练编码器，并将其内部表征与 V-JEPA 2 学得的表征进行对比。

#### 3.2. Probing methodology ｜ 3.2. 探针方法

To localize where physical information appears in the network, we probe the residual stream at every layer. We primarily use linear probes on mean-pooled space–time patches, which provide a direct readout of what is linearly available in the representation rather than computed by the probe. Because pooling can obscure spatial or temporal structure, we complement these with patch-preserving attentive-mlp probes and interpret both jointly. This setup allows us to first identify where intuitive physics emerges, and then isolate the motion variables and mechanisms that support it. Probe training details are provided in Appendix B.

为了定位物理信息在网络中出现的位置，我们对每一层的残差流进行探针分析。我们主要在均值池化的时空图块上使用线性探针，以直接读出表征中线性可得的信息，而非由探针额外计算得出的信息。由于池化可能会掩盖空间或时间结构，我们进一步以保留图块的注意力 MLP 探针作为补充，并对两者的结果进行联合解读。这一设置使我们能够首先定位直觉物理涌现的位置，随后分离出支撑直觉物理的运动变量与机制。探针训练的详细配置见附录 B。

### 4. The Physics Emergence Zone ｜ 4. 物理涌现区

To distinguish between physically possible and impossible sequences a model must integrate multiple perceptual cues, capturing sensitivities such as object permanence and spatiotemporal continuity (Baillargeon & DeVos, 1991; Wilcox, 1999; Spelke et al., 1995). Although video transformers can succeed on intuitive physics benchmarks (Garrido et al., 2025), behavioral performance alone does not reveal where the ability to identify impossible physical sequences emerges internally. In this section, we localize the emergence of this ability across layers and subsequently decompose it into explicit motion variables in Section 5.

要区分物理上可能与不可能的视频序列，模型必须整合多种感知线索，并捕获物体恒存性与时空连续性等物理敏感性 (Baillargeon & DeVos, 1991; Wilcox, 1999; Spelke et al., 1995)。尽管视频 Transformer 能够在直觉物理基准测试中取得成功 (Garrido et al., 2025)，但仅凭行为表现并不能揭示识别不可能物理序列的能力在模型内部何处涌现。在本节中，我们逐层定位了这一能力的涌现位置，随后将在第 5 节中将其分解为显式的运动变量。

**Figure 1.** The Physics Emergence Zone consistently emerges one-third in the model’s layers. We probe performance on V-JEPA 2 (Large, Huge, and Giant) and VideoMAEv2-G across all layers for the possible-vs-impossible physical reasoning task. The shaded area is the emergence zone one-third through the network, where the network starts performing well on the task for linear probes (left) and attentive-MLP probes (right). For full results, including for the VideoMAE-v2 family, see Appendix C.1.

**图 1.** 物理涌现区稳定地出现在模型层数的三分之一深度处。我们在物理可能与不可能的推理任务上，对 V-JEPA 2（Large、Huge 和 Giant）以及 VideoMAEv2-G 的所有网络层进行了探针性能评估。阴影区域标示位于网络三分之一深度处的涌现区，在该区域中，无论使用线性探针（左）还是注意力 MLP 探针（右），网络均开始在该任务上表现出良好性能。包括 VideoMAE-v2 系列在内的完整结果参见附录 C.1。

#### 4.1. Dataset ｜ 4.1. 数据集

To test for the ability to distinguish physically possible vs. impossible sequences, we probe each layer using linear classifiers trained on the IntPhys dataset (Riochet et al., 2021), training the probe on a binary classification task between matched possible and impossible video pairs. Impossible variants violate core physical constraints, including object permanence (objects spontaneously appear or disappear), shape constancy (a cube transforms into a cone), or spatiotemporal continuity (trajectory reversals). Crucially, possible and impossible videos differ only at a single “breakpoint” frame, ensuring that successful classification requires representations that integrate high-level motion dynamics rather than visual cues like texture or color. See Appendix Fig. 5 for dataset examples.

为了检验模型区分物理可能与不可能序列的能力，我们使用在 IntPhys 数据集（Riochet et al., 2021）上训练的线性分类器对每一层进行探测，在成对匹配的物理可能与不可能视频之间训练二分类探针。物理不可能变体违背了核心物理约束，包括物体恒存性（物体凭空出现或消失）、形状恒常性（立方体转变为圆锥体）或时空连续性（轨迹反转）。至关重要的是，物理可能与不可能视频仅在单个“断点”帧处存在差异，这确保了成功分类需要能够整合高层运动动力学的表征，而非依赖纹理或颜色等视觉线索。数据集示例见附录图 5。

#### 4.2. Distinction between possible and impossible physics emerges one-third through model ｜ 4.2. 物理可能与不可能的区分在模型三分之一深度处涌现

Across all V-JEPA 2 model scales (Large, Huge, and Giant), probe accuracies exhibit a remarkably sharp and consistent transition from near chance ($\sim 50\%$) to high performance ($\sim 85\text{–}95\%$) at approximately one-third of the depth through the encoder (Fig. 1). We refer to this consistent one-third depth transition as the Physics Emergence Zone. The location of the Physics Emergence Zone is remarkably consistent across model sizes, indicating a shared computational regime rather than architecture- or scale-specific behavior. VideoMAE-v2-G also exhibits a similar depth-dependent transition; meanwhile, smaller VideoMAE-v2 variants fail to exhibit reliable emergence, potentially due to differences in model capacity, dataset size, or training objective (Appendix C.1).

在所有 V-JEPA 2 模型规模（Large、Huge 和 Giant）中，探针准确率都在编码器约三分之一深度处呈现出极为陡峭且一致的跃迁，从接近随机水平（$\sim 50\%$）跃升至高准确率（$\sim 85\text{–}95\%$）（图 1）。我们将这一在三分之一深度处一致出现的跃迁区域称为物理涌现区。物理涌现区的位置在不同模型尺寸间高度一致，表明这是一种共享的计算机制，而非特定于架构或规模的行为。VideoMAE-v2-G 也表现出类似的深度相关跃迁；与此同时，规模较小的 VideoMAE-v2 变体未能展现出可靠的涌现现象，这可能源于模型容量、数据集规模或训练目标上的差异（附录 C.1）。

Breaking down by different types of violations of physics reveals a similar pattern across object permanence, shape constancy, and spatiotemporal continuity (Appendix Fig. 10), which indicates that the Physics Emergence Zone is not unique to a single type of violation of the laws of physics.

按不同类型的物理违背进行拆分后，物体恒存性、形状恒常性和时空连续性呈现出相似的模式（附录图 10），这表明物理涌现区并非某一种物理定律违背所特有。

In addition, perhaps counterintuitively, the best possible-vs-impossible physics representations are strongest at intermediate depth: probe accuracy peaks in the middle third of the encoder and degrades toward the output. This indicates that final-layer features do not necessarily preserve the most informative physical structure, consistent with prior findings that intermediate representations can outperform final layers for downstream perception tasks in vision encoders (Bolya et al., 2025). We show that the intermediate representations of the encoder lead to better performance on a downstream intuitive task in Appendix C.1.4.

此外，或许有悖直觉的是，最佳的物理可能与不可能表征在中间深度处最为显著：探针准确率在编码器中间三分之一区域达到峰值，并向输出端逐渐下降。这表明最后一层特征未必保留了最具信息量的物理结构，这与先前关于视觉编码器中中间层表征在下游感知任务上可优于最后一层的研究发现一致（Bolya et al., 2025）。我们在附录 C.1.4 中展示了编码器的中间层表征能够在下游直觉任务上取得更好的性能。

### 5. Velocity and Acceleration in the Physics Emergence Zone ｜ 5. 物理涌现区中的速度与加速度

Our results demonstrate where the models we are testing can distinguish possible from impossible physics events, but not which physical quantities contribute to that capability. To move beyond coarse behavioral signatures, we turn to explicit physical variables that admit clear ground truth. We focus on Cartesian representations for velocity $v_t = (v_{x,t}, v_{y,t})$ and acceleration $a_t = (a_{x,t}, a_{y,t})$, and their polar decompositions, speed $r_t = \|v_t\|_2$, motion direction $\theta_t$, and acceleration magnitude $\|a_t\|_2$.

我们的结果表明了受测模型在何处能够区分物理可能与不可能事件，但尚未揭示哪些物理量促成了这一能力。为了超越粗粒度的行为特征，我们转向具有明确真值的显式物理变量。我们重点考察速度 $v_t = (v_{x,t}, v_{y,t})$ 和加速度 $a_t = (a_{x,t}, a_{y,t})$ 的笛卡尔表征，以及它们的极坐标分解，即速率 $r_t = \|v_t\|_2$、运动方向 $\theta_t$ 和加速度幅值 $\|a_t\|_2$。

#### 5.1. Synthetic toy ball dataset ｜ 5.1. 合成小球玩具数据集

We generate synthetic single-ball videos using the Kubric simulator (Greff et al., 2022) with controlled motion parameters (Fig. 2a). The ball follows straight-line trajectories under either constant velocity or externally induced acceleration, with all other factors held fixed. Ground-truth motion variables are measured in pixels per frame, enabling targeted probing of $v_t$, $a_t$, $r_t$, $\theta_t$, and $\|a_t\|_2$. Full dataset details are provided in Appendix A.1.2.

我们使用 Kubric 模拟器（Greff et al., 2022）生成具有受控运动参数的合成单球视频（图 2a）。小球在匀速或外力诱发的加速度作用下沿直线轨迹运动，其余所有因素均保持固定。真值运动变量以像素每帧为单位进行度量，从而能够对 $v_t$、$a_t$、$r_t$、$\theta_t$ 和 $\|a_t\|_2$ 进行有针对性的探测。完整的数据集细节见附录 A.1.2。

**Figure 2.** Motion property encoding across layers. (a) Example from our synthetic ball rolling dataset showing motion direction $\theta$. (b) Cartesian representations ($v_x, a_x$) show similar layer-wise emergence patterns, with acceleration available at the same time as velocity. (c) Polar representations (speed, direction, acceleration magnitude) across layer fraction. Direction is only available at the Physics Emergence Zone, while magnitudes are available early.

**图 2.** 跨层的运动属性编码。(a) 来自我们合成滚球数据集的示例，展示了运动方向 $\theta$。(b) 笛卡尔表征（$v_x, a_x$）表现出相似的逐层涌现模式，加速度与速度同时可用。(c) 跨层深度比例的极坐标表征（速率、方向、加速度幅值）。方向仅在物理涌现区可用，而幅值在浅层即可获得。

#### 5.2. Cartesian representation: acceleration does not rely on velocity ｜ 5.2. 笛卡尔表征：加速度不依赖于速度

Both Cartesian velocity $(v_x, v_y)$ and acceleration $(a_x, a_y)$ exhibit a transition at the Physics Emergence Zone (Fig. 2b). Notably, acceleration is also decodable with high $R^2$ from early layers, indicating that acceleration-like signals can be extracted directly from local features without relying on explicit intermediate velocity representations. However, Cartesian variables entangle motion magnitude and direction, making it unclear which aspects of motion are constructed at this stage.

笛卡尔速度 $(v_x, v_y)$ 与加速度 $(a_x, a_y)$ 均在物理涌现区表现出跃迁（图 2b）。值得注意的是，加速度在浅层中也能以较高的 $R^2$ 被解码，这表明类加速度信号可直接从局部特征中提取，而无需依赖显式的中间速度表征。然而，笛卡尔变量将运动幅值与方向纠缠在一起，使得这一阶段究竟构建了运动的哪些方面尚不明确。

#### 5.3. Polar representation: speed emerges early, while direction emerges at the Physics Emergence Zone ｜ 5.3. 极坐标表征：速率在浅层涌现，而方向在物理涌现区涌现

To disentangle magnitude and direction, we reparameterize motion in polar coordinates. Under this decomposition, speed and acceleration magnitude are available from early layers, while directional information becomes reliably decodable only at the Physics Emergence Zone (Fig. 2c). This pattern indicates that the transition is more strongly associated with the emergence of direction rather than of scalar motion quantities. We do a deeper dive into the mechanism behind the globalization of direction in Appendix C.5.

为了解耦幅值与方向，我们在极坐标系中对运动进行重新参数化。在此分解下，速率与加速度幅值从浅层起即可获得，而方向信息仅在物理涌现区才变得可被可靠地解码（图 2c）。这一模式表明，该跃迁与方向信息的涌现关联更为紧密，而非标量运动量的涌现。我们在附录 C.5 中对方向全局化背后的机制进行了更深入的探讨。

The growing availability of direction in the Physics Emergence Zone persists on the multi-object dataset CLEVRER (Yi et al., 2020), in which object-level probes recover the same Physics Emergence Zone signature across object types and model scales (Appendix Fig. 13b), indicating that direction emergence generalizes beyond single-object motion. For per-object results, see Appendix C.3.

方向信息在物理涌现区中不断增强的可用性在多物体数据集 CLEVRER（Yi et al., 2020）上依然成立：物体级探针在不同物体类型和模型规模下均复现了相同的物理涌现区特征（附录图 13b），这表明方向的涌现能够泛化到单物体运动之外。各物体的详细结果见附录 C.3。

Interestingly, the early availability of speed and the later emergence of direction mirror the motion-processing hierarchy in biological vision: speed-sensitive motion energy appears early, while higher-order pooling gives rise to position-invariant direction selectivity at later stages (Pasternak & Tadin, 2020; Born & Bradley, 2005).

有趣的是，速率的早期可用性与方向的较晚涌现呼应了生物视觉中的运动处理层级：对速率敏感的运动能量在早期阶段即已出现，而高阶池化在更晚的阶段产生位置不变的方向选择性（Pasternak & Tadin, 2020; Born & Bradley, 2005）。

### 6. What is the Relationship between Possible-vs-Impossible Physics and Direction? ｜ 6. 物理可能与不可能和方向之间有何关系？

So far, we have shown that representations for possible-vs-impossible physics judgments and motion direction emerge at the same Physics Emergence Zone, but their internal relationship remains unclear. We consider three competing hypotheses about the relationship of the two representations: (i) their co-emergence reflects a generic depth-dependent effect across many tasks, including tasks not related to physical information; (ii) direction is compositionally reused to support possible-vs-impossible judgments, akin to a physics engine, or similarly, both tasks rely on the same underlying latent feature (e.g. spatiotemporal features that are more fine-grained than motion direction); or (iii) the two tasks depend on shared circuit-level computation without any representational overlap in latent space.

迄今为止，我们已经证明物理可能与不可能判断的表征与运动方向表征在同一物理涌现区涌现，但二者之间的内在关系尚不明确。针对这两种表征之间的关系，我们提出三种相互竞争的假设：(i) 它们的共同涌现反映了跨多种任务的通用深度相关效应，包括与物理信息无关的任务；(ii) 方向表征以组合方式被复用以支持物理可能与不可能判断（类似于物理引擎），或类似地，两项任务依赖于相同的底层潜在特征（例如比运动方向更细粒度的时空特征）；或 (iii) 两项任务依赖于共享的环路级计算，而在潜空间中不存在任何表征重叠。

In this section, we evaluate each hypothesis. We find that the Physics Emergence Zone is specific to temporally structured tasks, which rules out a generic depth effect. We further show that direction and possible-vs-impossible judgments occupy distinct representational subspaces, which rules out variable reuse and shared underlying latent features. Finally, we identify a shared circuit-level substrate—local spatiotemporal processing in attention heads within the Physics Emergence Zone that supports both tasks, which provides the strongest evidence for the last hypothesis.

在本节中，我们对上述每一种假设逐一进行检验。我们发现物理涌现区特异于具有时间结构的任务，从而排除了通用深度效应。我们进一步表明，方向与物理可能与不可能判断占据彼此独立的表征子空间，从而排除了变量复用以及共享底层潜在特征的可能性。最后，我们识别出一种共享的环路级基底——即物理涌现区内注意力头中的局部时空处理，它同时支持这两项任务，从而为最后一种假设提供了最有力的证据。

#### 6.1. The Physics Emergence Zone is specific to tasks requiring spatiotemporal processing ｜ 6.1. 物理涌现区特定于需要时空处理的任务

We first test whether the Physics Emergence Zone reflects a generic depth-dependent pattern, or whether it is selectively associated with tasks that impose specific temporal constraints. To this end, we apply the same layerwise probing analysis to several control tasks, including CLEVRER object counting (Yi et al., 2020), ImageNet classification (Deng et al., 2009), Something-Something-v2 (SSv2) video classification (Goyal et al., 2017), and shuffled versus non-shuffled video discrimination.

我们首先检验物理涌现区反映的是一种通用的深度依赖模式，还是选择性地与施加特定时间约束的任务相关。为此，我们将相同的逐层探针分析应用于若干对照任务，包括 CLEVRER 物体计数 (Yi et al., 2020)、ImageNet 分类 (Deng et al., 2009)、Something-Something-v2 (SSv2) 视频分类 (Goyal et al., 2017)，以及打乱与未打乱视频的判别任务。

Although CLEVRER counting and SSv2 operate on video input, neither task necessarily requires coherent object-level motion or stable direction representations, and can in principle be supported by frame-level information or short-range temporal cues. In contrast, both IntPhys possible–impossible discrimination and shuffled-video detection impose global coherence constraints over time: IntPhys requires maintaining physically consistent object trajectories, while shuffled-video detection requires sensitivity to global temporal order.

尽管 CLEVRER 物体计数和 SSv2 均以视频为输入，但这两项任务未必需要连贯的物体级运动或稳定的运动方向表征，原则上仅凭帧级信息或短程时间线索即可完成。相比之下，IntPhys 的物理可能与不可能判别以及打乱视频检测均在时间维度上施加了全局连贯性约束：IntPhys 需要维持物理上一致的物体轨迹，而打乱视频检测则需要对全局时间顺序保持敏感。

Consistent with this distinction, neither CLEVRER counting nor SSv2 exhibits the characteristic one-third emergence signature (Appendix Fig. 12), whereas shuffled-video detection shows a similar emergence pattern. These results suggest that the Physics Emergence Zone is not a generic property of video processing or network depth, but is selectively associated with global spatiotemporal coherence.

与这一区分相一致，CLEVRER 物体计数和 SSv2 均未表现出特征性的三分之一深度涌现标志（附录图 12），而打乱视频检测则呈现出类似的涌现模式。这些结果表明，物理涌现区并非视频处理或网络深度的通用属性，而是选择性地与全局时空连贯性相关。

#### 6.2. Possible-vs-impossible physics and motion direction do not overlap in latent space ｜ 6.2. 物理可能与不可能判别和运动方向在潜空间中互不重叠

Next, we test whether the possible-vs-impossible and direction tasks share representational space: either the more general possible-vs-impossible physics task compositionally reusing direction, or both tasks relying on the same underlying feature. Both mechanisms would be similar to physics simulators, in which a general and shared set of underlying features generates a variety of physical behavior.

接下来，我们检验物理可能与不可能任务与运动方向任务是否共享表征空间：要么更通用的物理可能与不可能任务以组合方式复用运动方向表征，要么两项任务依赖于相同的底层特征。这两种机制都将类似于物理模拟器——在物理模拟器中，一组通用且共享的底层特征会生成多种多样的物理行为。

We look at the geometric relationship between their decoding subspaces to find minimal overlap: principal angles between motion and IntPhys subspaces average $69^\circ\text{–}83^\circ$, with direction closer to IntPhys ($69^\circ$) than speed ($81^\circ$). Projection overlap is low—only $7\text{–}13\%$ of the IntPhys subspace projects onto direction, and $< 3\%$ onto speed, statistically indistinguishable from random projections (Bjorck & Golub, 1973). For a full account of our method and results, see Appendix C.4. Thus, despite becoming accessible with a probe at the same depth, the two capabilities occupy nearly orthogonal representational subspaces, ruling out representational reuse and shared latent-variable explanations.

我们考察了它们解码子空间之间的几何关系，发现其重叠极小：运动子空间与 IntPhys 子空间之间的主角度平均为 $69^\circ\text{–}83^\circ$，其中运动方向（$69^\circ$）比速率（$81^\circ$）更接近 IntPhys。投影重叠同样很低——IntPhys 子空间仅有 $7\text{–}13\%$ 投影到运动方向上，投影到速率上的比例则 $< 3\%$，在统计上与随机投影无异 (Bjorck & Golub, 1973)。关于我们的方法与结果的完整说明，参见附录 C.4。因此，尽管这两种能力在相同深度处均可通过探针读出，它们却占据着近乎正交的表征子空间，从而排除了表征复用和共享潜变量的解释。

#### 6.3. Local attention heads in the Physics Emergence Zone underpin spatiotemporal processing ｜ 6.3. 物理涌现区中的局部注意力头支撑时空处理

In the previous section, we established that the internal representations of the possible-vs-impossible physics task and direction are task-specific, without feature reuse between tasks. Still, the two tasks show a shared emergence pattern in the Physics Emergence Zone, which suggests that they may share an underlying computational process—for example, the same attention heads or MLP mechanisms may be responsible for both tasks. Our results from Section 6.1 suggest that the Physics Emergence Zone contains a mechanism that is unique to spatiotemporal processing.

在上一节中，我们证实物理可能与不可能任务与运动方向任务的内部表征是任务特定的，任务之间不存在特征复用。尽管如此，这两项任务在物理涌现区中呈现出共同的涌现模式，这表明它们可能共享某种底层的计算过程——例如，相同的注意力头或 MLP 机制可能同时负责这两项任务。我们在第 6.1 节中的结果也表明，物理涌现区包含一种时空处理所特有的机制。

Given that attention heads mediate spatiotemporal processing in transformers across patches, we analyze attention head distance across layers. We find that attention heads outside of the Physics Emergence Zone show relatively homogeneous attention profiles. However, uniquely at the Physics Emergence Zone, unusually spatiotemporally local attention heads emerge alongside longer-range heads, resulting in a sharp increase in attention head diversity as measured by distance (Fig. 3). Our method of measuring attention head distance is in Appendix C.6.

鉴于在 Transformer 中注意力头介导跨图块的时空处理，我们分析了各层的注意力头距离。我们发现，位于物理涌现区之外的注意力头表现出相对均一的注意力分布模式。然而，唯独在物理涌现区中，异常局部的时空注意力头与更长程的注意力头并存涌现，导致按距离衡量的注意力头多样性急剧增加（图 3）。我们衡量注意力头距离的方法见附录 C.6。

**Figure 3.** Spatiotemporally local attention heads crop up uniquely at the Physics Emergence Zone. Per-head attention locality heatmap showing the coexistence of local and long-range heads at this stage. See Appendix Fig. 19 for a line plot of attention distance.

**图 3.** 时空局部注意力头唯独在物理涌现区中涌现。逐头注意力局部性热图显示了该阶段局部注意力头与长程注意力头的共存。注意力距离的折线图参见附录图 19。

**Table 2.** Local attention suppression at the Physics Emergence Zone degrades performance. Direction and intuitive physics degrade strongly under spatiotemporal local attention suppression on the Physics Emergence Zone, while ImageNet performance remains largely unchanged. For a full spatiotemporal sweep across a variety of $s$ and $t$, see Appendix Tab. 4.

**表 2.** 在物理涌现区进行局部注意力抑制会降低模型性能。在物理涌现区实施时空局部注意力抑制后，运动方向与直觉物理性能均大幅下降，而 ImageNet 性能基本保持不变。关于不同 $s$ 和 $t$ 取值的完整时空扫描结果，参见附录表 4。

| 条件 | 运动方向 ($R^2$) | IntPhys (%) | INet (%) |
|---|---|---|---|
| 基线 | 0.97 | 78.3 | 33.7 |
| 空间 ($s=7$) | 0.93 | 62.2 | 33.5 |
| 时间 ($t=3$) | 0.83 | 51.9 | 30.3 |
| 组合 ($s=3, t=1$) | 0.14 | 61.7 | 33.1 |

We next test whether local attention is functionally responsible for spatiotemporal processing by suppressing local attention exclusively in the Physics Emergence Zone (Appendix C.6). Our targeted suppression produces severe degradation in both direction decoding and possible-vs-impossible discrimination, while leaving the static task of ImageNet classification largely unaffected (Tab. 2).

接下来，我们仅在物理涌现区中抑制局部注意力（附录 C.6），以检验局部注意力是否在功能上负责时空处理。我们的定向抑制导致运动方向解码和物理可能与不可能判别的性能均出现严重退化，而静态任务 ImageNet 分类则基本未受影响（表 2）。

Our results identify a shared computational mechanism at the Physics Emergence Zone that supports the possible-vs-impossible physics and motion direction tasks without requiring shared representational subspaces. Our analysis focuses on coarse spatiotemporal reasoning; other compositional physical computations, such as contact dynamics or force-based inference, may rely on additional mechanisms not examined here.

我们的研究结果在物理涌现区中识别出一种共享的计算机制，它无需共享表征子空间即可同时支撑物理可能与不可能任务及运动方向任务。我们的分析聚焦于粗粒度的时空推理；其他组合式物理计算（如接触动力学或基于力的推理）可能依赖于本文尚未考察的其他机制。

### 7. Steering the Direction Variable ｜ 7. 操控方向变量

**Figure 4.** Direction neurons form a ring-shaped population code with structured redundancy. (a) At the one-third emergence zone, direction-selective MLP units tile the full angular space and organize into a circular population code. (b) Individual neurons exhibit smooth, sinusoidal tuning to motion direction. (c) Probe accuracy across successive orthogonalizations exhibits a sawtooth pattern, indicating structured redundancy consistent with paired (e.g., sine–cosine) feature encodings.

**图 4.** 方向神经元形成了具有结构化冗余的环形群体编码。(a) 在三分之一深度涌现区中，具有方向选择性的 MLP 单元铺满整个角度空间，并组织成环形群体编码。(b) 单个神经元对运动方向表现出平滑的正弦调谐。(c) 连续正交化过程中的探针准确率呈现出锯齿状模式，表明存在与成对（如正弦–余弦）特征编码相一致的结构化冗余。

One gold standard in interpretability is the ability to steer representations in latent space to change the model’s prediction, establishing the feature’s causal impact on the output (Turner et al., 2024; Panickssery et al., 2024; Zou et al., 2025). In the following section, we attempt to steer motion direction to change the decoding. We find a rich and counterintuitive set of behaviors for the representation of direction: circular population geometry, “sawtooth” sin-cosine encoding, and successful steering only along manipulating dozens of orthogonal probe dimensions.

可解释性研究的一项黄金标准，是能够在潜空间中操控表征以改变模型的预测结果，从而确立该特征对输出的因果影响 (Turner et al., 2024; Panickssery et al., 2024; Zou et al., 2025)。在下一节中，我们尝试操控运动方向表征以改变解码结果。我们发现运动方向的表征展现出了一系列丰富且反直觉的特性：环形群体几何、“锯齿状”正弦–余弦编码，以及仅在操纵数十个正交探针维度时才能实现成功操控。

#### 7.1. Direction neurons form a ring-shaped population code at the Physics Emergence Zone ｜ 7.1. 方向神经元在物理涌现区形成环形群体编码

We find that MLP layers (`fc1`/`fc2`) at the end of the Physics Emergence Zone selectively encode motion direction (Fig. 4a), with most units strongly direction-tuned (high GLM $R^2$), and preferred directions tiling $360^\circ$ (Fig. 4b). At the population level, direction-selective features organize into a unit-circle geometry that is absent in early layers and emerges sharply at the transition (Appendix Fig. 20), consistent with a circular population code in motion neuroscience (Jazayeri & Movshon, 2006). We do not observe an analogous circular organization for speed, indicating a qualitative difference between direction and speed (Appendix Fig. 21). For our full methodology, see Appendix C.7.

我们发现，位于物理涌现区末端的 MLP 层（`fc1`/`fc2`）选择性地编码运动方向（图 4a），其中大多数单元表现出强烈的方向调谐（较高的广义线性模型 GLM $R^2$），且偏好方向铺满 $360^\circ$（图 4b）。在群体层面上，方向选择性特征组织为一种单位圆几何结构，该结构在浅层中并不存在，而在过渡处急剧涌现（附录图 20），这与运动神经科学中的环形群体编码相一致 (Jazayeri & Movshon, 2006)。我们并未在速率表征中观察到类似的环形组织结构，这表明运动方向与速率之间存在质的差异（附录图 21）。完整方法详见附录 C.7。

However, manipulating only the unit-circle subspace does not effectively steer direction, suggesting that direction is embedded in a higher-dimensional representation beyond a single unit circle. We test this hypothesis in the next section.

然而，仅操控单位圆子空间并不能有效操控运动方向，这表明方向嵌入在一个超越单个单位圆的更高维表征之中。我们将在下一节中检验这一假设。

#### 7.2. Physics-related variables require many tens of directions to steer ｜ 7.2. 操控物理相关变量需要数十个方向

To estimate the dimensionality of motion direction, we iteratively train linear probes, orthogonalize each probe direction, and retrain on the residual representation until performance reaches chance, a method closely related to prior work on iterative nullspace projection and amnesic probing (Ravfogel et al., 2020). We describe our method in detail in Appendix C.11.

为估计运动方向的维度，我们迭代地训练线性探针，将每个探针方向正交化，并在残差表征上重新训练，直至性能降至随机水平；该方法与此前关于迭代零空间投影和遗忘探针（amnesic probing）的研究密切相关 (Ravfogel et al., 2020)。我们在附录 C.11 中详细介绍了该方法。

We find that speed, direction, and possible-vs-impossible representations are encoded in high-dimensional subspaces. Possible-impossible discrimination requires approximately 20 independent features at the Physics Emergence Zone, while direction decoding requires roughly 40–50 features, increasing to up to 80 near the output layers (Appendix Fig. 22). Interestingly, probe performance exhibits a characteristic sawtooth pattern across successive orthogonalizations (Fig. 4c), consistent with direction being encoded via approximately sinusoidal feature pairs (e.g., sine–cosine components)—a pattern that we see uniquely in motion direction and not speed (Appendix Fig. 23).

我们发现，速率、运动方向以及物理可能与不可能的表征均编码于高维子空间中。在物理涌现区，物理可能与不可能的区分需要约 20 个独立特征，而方向解码则需要约 40–50 个特征，并在接近输出层时增加至多达 80 个（附录图 22）。有趣的是，在连续正交化过程中，探针性能呈现出特征性的锯齿状模式（图 4c），这与方向通过近似正弦特征对（例如正弦–余弦分量）进行编码一致——这一模式仅见于运动方向，而不见于速率（附录图 23）。

We next examine whether the high-dimensional direction representation can be causally controlled along its many feature dimensions. In line with the previous section’s results about manipulating the unit circle in the MLP layers, steering along a single feature direction or probe axis produces little to no change in decoded motion direction. In contrast, coordinated interventions across increasing numbers of orthogonal probe directions yield smooth and monotonic reductions in mean angular error (Appendix, Fig. 24). When steering across all probe directions at layer 8, we achieve $< 0.5^\circ$ error to target angles, compared to $> 80^\circ$ for single-probe interventions (Appendix C.12). Effective steering therefore requires manipulating a large fraction of the representational subspace, rather than modifying any individual feature.

接下来，我们考察这一高维方向表征能否沿着其众多特征维度进行因果控制。与上一节关于操控 MLP 层中单位圆的结果一致，仅沿单一特征方向或探针轴进行操控几乎不会或完全不会改变解码出的运动方向。相比之下，在数量不断增加的正交探针方向上进行协同干预，可使平均角度误差平滑且单调地降低（附录图 24）。在第 8 层跨所有探针方向进行操控时，我们实现了与目标角度之间 $< 0.5^\circ$ 的误差，而单探针干预的误差则 $> 80^\circ$（附录 C.12）。因此，有效的操控需要操纵表征子空间中的很大一部分，而非修改任何单个特征。

Surprisingly, unlike language models, where semantic concepts often align with single or low-rank directions, even complex behaviors such as refusal can often be controlled via a single activation direction or a small set of vectors (Turner et al., 2024; Panickssery et al., 2024; Zou et al., 2025; Arditi et al., 2024), motion direction in video encoders requires coordinated high-dimensional steering.

令人惊讶的是，与语言模型不同——在语言模型中，语义概念通常与单一方向或低秩方向对齐，甚至连拒绝（refusal）等复杂行为也往往可通过单一激活方向或少量向量加以控制 (Turner et al., 2024; Panickssery et al., 2024; Zou et al., 2025; Arditi et al., 2024)——视频编码器中的运动方向则需要协同的高维操控。

### 8. Discussion ｜ 8. 讨论

Our goal in this work was to characterize the representational form through which physical information is made available internally.

本研究旨在刻画模型内部使物理信息变得可用的表征形式。

#### 8.1. Intuitive physics in cognitive science ｜ 8.1. 认知科学中的直觉物理

A central debate in cognitive science concerns whether intuitive physics relies on compact, reusable latent state variables—akin to a physics engine—or on distributed, task-specific computations (Battaglia et al., 2013; Ullman et al., 2017; Davis et al., 2017). Our results support the latter at the representational level. Despite strong physical behavior, we find no evidence for shared, low-dimensional latent variables: motion direction and possible–impossible judgments occupy nearly orthogonal subspaces, and direction itself requires high-dimensional coordinated steering (Tab. 1). These findings are difficult to reconcile with physics-engine-style representations and instead support distributed, task-specific representations built atop shared spatiotemporal computation.

认知科学中的一个核心争论在于：直觉物理究竟依赖于紧凑、可复用的潜状态变量——类似于物理引擎——还是依赖于分布式、任务特定的计算 (Battaglia et al., 2013; Ullman et al., 2017; Davis et al., 2017)。我们的结果在表征层面上支持后者。尽管模型展现出强大的物理行为表现，我们却未发现共享、低维潜变量的证据：运动方向与物理可能与不可能判断占据着近乎正交的子空间，且方向本身需要高维协同操控（表 1）。这些发现难以与物理引擎式的表征相协调，而是支持建立在共享时空计算之上的分布式、任务特定的表征。

#### 8.2. Connections to neuroscience ｜ 8.2. 与神经科学的联系

The organization of motion direction we observe closely parallels biological vision. In primate cortex, direction-selective neurons tile angular space and direction is represented as a circular population code rather than an explicit latent variable (Albright, 1984; Jazayeri & Movshon, 2006). Similarly, direction in video world models emerges as a distributed circular geometry. Moreover, the early availability of speed and later emergence of direction mirror the motion-processing hierarchy in cortex, where direction selectivity arises through higher-order pooling (Born & Bradley, 2005; Pasternak & Tadin, 2020). Together, these parallels suggest that video world models may provide an ideal complementary substrate for studying findings in neuroscience.

我们观察到的运动方向组织方式与生物视觉高度相似。在灵长类大脑皮层中，方向选择性神经元铺满角度空间，运动方向以环形群体编码而非显式潜变量的形式进行表征 (Albright, 1984; Jazayeri & Movshon, 2006)。类似地，视频世界模型中的方向也涌现为一种分布式的环形几何结构。此外，速率的早期可用性与方向的较晚涌现，呼应了大脑皮层中的运动处理层级——在皮层中，方向选择性是通过高阶池化产生的 (Born & Bradley, 2005; Pasternak & Tadin, 2020)。综合来看，这些相似性表明，视频世界模型或许能为研究神经科学中的发现提供一个理想的互补载体。

#### 8.3. Applications to physics simulators ｜ 8.3. 在物理模拟器中的应用

Recent work on physics steering shows that a transformer trained on PDE simulations (not video) can admit low-dimensional activation interventions corresponding to interpretable physical phenomena (McCabe et al., 2025). In contrast, our results show that our video world models encode motion variables in distributed, high-dimensional geometries, suggesting that whether learned models expose compact, interpretable “state variables” is not guaranteed, but depends critically on training domain and objective.

近期关于物理操控的研究表明，在偏微分方程（PDE）模拟（而非视频）上训练的 Transformer 可以支持与可解释物理现象相对应的低维激活干预 (McCabe et al., 2025)。相比之下，我们的结果表明，我们的视频世界模型在分布式的高维几何结构中编码运动变量，这说明学得的模型是否会暴露出紧凑、可解释的“状态变量”并非必然，而是关键取决于训练领域与训练目标。

### 9. Limitations ｜ 9. 局限性

Our analysis is limited to encoder-based video transformers trained with masked objectives; autoregressive or diffusion video models may exhibit different representational structure. We focus on possible–impossible discrimination and controlled motion variables, which probe core spatiotemporal sensitivity but do not isolate richer physical computations such as contact dynamics, force inference, or long-horizon interaction. Our methods characterize representational accessibility and coarse causal influence rather than a complete circuit-level mechanism, and our synthetic toy-ball dataset may not reflect how physical structure is represented in natural video.

我们的分析仅限于采用掩码目标训练的基于编码器的视频 Transformer；自回归或扩散视频模型可能会呈现出不同的表征结构。我们聚焦于物理可能与不可能的区分以及受控的运动变量，这些任务探测了核心的时空敏感性，但并未分离出更丰富的物理计算，例如接触动力学、力推断或长时程交互。我们的方法刻画的是表征可及性与粗粒度的因果影响，而非完整的电路级机制，并且我们的合成玩具球数据集可能无法反映自然视频中物理结构的表征方式。

### 10. Conclusion ｜ 10. 结论

We map where and how physics-relevant information appears inside large-scale video encoders. Across V-JEPA 2 and VideoMAE-v2 G, both possible–impossible discrimination and motion direction emerge at a sharp mid-depth transition—the Physics Emergence Zone—after which physics signals peak and then weaken toward the output layers. Motion decomposition reveals a clear asymmetry: scalar magnitudes are available early, while direction becomes linearly accessible only at this transition. Although these abilities co-emerge, direction and possible–impossible judgments occupy nearly orthogonal representational subspaces, while both depend causally on localized spatiotemporal attention. Direction itself is encoded as a high-dimensional, unit circle population code that resists low-dimensional steering. These findings argue against compact, reusable latent physics state and instead support a distributed, task-specific representational regime, in favor of heuristic-based accounts of intuitive physics proposed in cognitive science.

我们系统绘制了大规模视频编码器内部物理相关信息出现的位置与表征方式。在 V-JEPA 2 和 VideoMAE-v2 G 中，物理可能与不可能的区分以及运动方向均在网络中段的一处陡峭跃迁——即“物理涌现区”——处涌现；此后物理信号达到峰值，并随网络趋近输出层而减弱。运动分解揭示了一种清晰的非对称性：标量幅值在浅层即可获取，而运动方向直到该跃迁处才变得线性可读出。尽管这两种能力共同涌现，运动方向与物理可能与不可能判断占据着近乎正交的表征子空间，但二者在因果上均依赖于局部时空注意力。运动方向本身被编码为一种高维的单位圆群体编码，能够抵抗低维操控。这些发现反驳了紧凑、可复用的潜在物理状态假说，转而支持分布式、任务特定的表征机制，并与认知科学中提出的基于启发式的直觉物理理论相契合。

### Impact Statement ｜ 影响声明

This paper presents work whose goal is to advance the field of Machine Learning. There are many potential societal consequences of our work, none of which we feel must be specifically highlighted here.

本文呈现的工作旨在推动机器学习领域的发展。我们的工作可能带来诸多潜在的社会影响，但在此我们认为没有哪一项需要特别强调。

---

## 附录中英对照 · Appendices Bilingual Edition

### Appendix A. Experimental Details ｜ 附录 A. 实验细节

#### A.1. Dataset Details ｜ A.1. 数据集细节

**A.1.1. Intuitive Physics ｜ A.1.1. 直觉物理**

**Figure 5.** A possible and impossible example from each fold of IntPhys.

**图 5.** 来自 IntPhys 各个折（fold）的一个物理可能示例与一个物理不可能示例。

**A.1.2. Synthetic Ball Dataset ｜ A.1.2. 合成球体数据集**

We generate two controlled synthetic motion datasets using the Kubric physics simulator (Greff et al., 2022) to study representations of constant-velocity and uniformly accelerated motion. All videos depict a single sphere moving along straight-line trajectories with known ground-truth dynamics.

我们使用 Kubric 物理模拟器 (Greff et al., 2022) 生成了两个受控的合成运动数据集，以研究匀速运动和匀加速运动的表征。所有视频均描绘一个球体沿已知真实动力学参数的直线轨迹运动。

**Velocity dataset.** The velocity dataset contains 392 videos ($8$ directions $\times$ $7$ speeds $\times$ $7$ start positions), each 16 frames long at 24 fps (0.67 s), rendered at $256 \times 256$ resolution. Motion directions are $\theta \in \{0^\circ, 45^\circ, \dots, 315^\circ\}$, with speed magnitudes $v \in \{1, \dots, 7\}\text{ m/s}$. Start positions are sampled uniformly from $[-2, 2]^2\text{ m}$ for each $(\theta, v)$ pair.

**速度数据集。** 速度数据集包含 392 段视频（$8$ 个方向 $\times$ $7$ 种速率 $\times$ $7$ 个起始位置），每段视频长 16 帧，帧率为 24 fps（0.67 s），渲染分辨率为 $256 \times 256$。运动方向为 $\theta \in \{0^\circ, 45^\circ, \dots, 315^\circ\}$，速率大小为 $v \in \{1, \dots, 7\}\text{ m/s}$。对于每一对 $(\theta, v)$，起始位置均从 $[-2, 2]^2\text{ m}$ 中均匀采样。

Scenes are generated using Kubric (Greff et al., 2022), with physics simulated in PyBullet 3.2.5 and rendering performed in Blender 2.93. Each scene contains a sphere (radius 0.3 m, mass 1.0 kg), a static $8 \times 8\text{ m}$ floor plane, a fixed overhead perspective camera at $(0, 0, 10)\text{ m}$, and a single directional light.

场景使用 Kubric (Greff et al., 2022) 生成，其中物理模拟在 PyBullet 3.2.5 中完成，渲染在 Blender 2.93 中进行。每个场景包含一个球体（半径 0.3 m，质量 1.0 kg）、一块静止的 $8 \times 8\text{ m}$ 地面平面、一台固定于 $(0, 0, 10)\text{ m}$ 处的俯视透视相机以及一盏单一平行光光源。

All friction terms (lateral, rolling, spinning) and restitution are set to zero. The sphere is initialized with nonzero velocity $v$ in direction $\theta$, and no external forces are applied, yielding uniform linear motion throughout the sequence ($\Delta v = 0$).

所有摩擦项（滑动摩擦、滚动摩擦、自旋摩擦）及恢复系数均设为零。球体初始化时具有沿方向 $\theta$ 的非零速度 $v$，且不施加任何外力，从而在整个序列中保持匀速直线运动（$\Delta v = 0$）。

**Acceleration dataset.** The acceleration dataset consists of 280 videos ($8$ directions $\times$ $5$ accelerations $\times$ $7$ start positions) with identical temporal and spatial resolution. Motion directions follow the same $\theta$ set as above, with acceleration magnitudes $a \in \{2, 4, 6, 8, 10\}\text{ m/s}^2$. Start positions are sampled uniformly from $[-2, 2]^2\text{ m}$ for each $(\theta, a)$ pair.

**加速度数据集。** 加速度数据集由 280 段视频组成（$8$ 个方向 $\times$ $5$ 种加速度 $\times$ $7$ 个起始位置），具有相同的时间和空间分辨率。运动方向采用与上述相同的 $\theta$ 集合，加速度大小为 $a \in \{2, 4, 6, 8, 10\}\text{ m/s}^2$。对于每一对 $(\theta, a)$，起始位置均从 $[-2, 2]^2\text{ m}$ 中均匀采样。

The sphere is initialized at rest and subjected to a constant external force $F = ma$ applied at each timestep in direction $\theta$. Physics is simulated at 240 Hz (10 substeps per rendered frame). Under frictionless conditions, measured accelerations match target values within $10^{-4}\text{ m/s}^2$, verified via finite differences of recorded velocities. Rendering, scene configuration, and annotations are identical to the velocity dataset.

球体初始化为静止状态，并在每个时间步受到沿方向 $\theta$ 施加的恒定外力 $F = ma$ 作用。物理模拟以 240 Hz 进行（每渲染帧包含 10 个子步）。在无摩擦条件下，经由记录速度的有限差分验证，实测加速度与目标值的误差在 $10^{-4}\text{ m/s}^2$ 以内。渲染方式、场景配置及标注均与速度数据集一致。

### Appendix B. Probe Training Details ｜ 附录 B. 探针训练细节

For all experiments, we trained linear probes of the form $f(h_\ell) = W h_\ell + b$ on spatiotemporally pooled activations from each layer $\ell \in \{0, \dots, n-1\}$ of the frozen $n$-layer encoder. We performed a hyperparameter sweep over 20 configurations, with learning rates $\{10^{-4}, 3 \times 10^{-4}, 10^{-3}, 3 \times 10^{-3}, 5 \times 10^{-3}\}$ and weight decay $\{0.01, 0.1, 0.4, 0.8\}$, selecting the best model based on validation performance. We used 5-fold grouped cross-validation and report results as mean $\pm$ standard deviation across folds.

在所有实验中，我们在冻结的 $n$ 层编码器每一层 $\ell \in \{0, \dots, n-1\}$ 的时空池化激活上，训练形式为 $f(h_\ell) = W h_\ell + b$ 的线性探针。我们对 20 组超参数配置进行了网格搜索，学习率取自 $\{10^{-4}, 3 \times 10^{-4}, 10^{-3}, 3 \times 10^{-3}, 5 \times 10^{-3}\}$，权重衰减取自 $\{0.01, 0.1, 0.4, 0.8\}$，并依据验证集性能选择最佳模型。我们采用 5 折分组交叉验证，并以各折的均值 $\pm$ 标准差报告结果。

### Appendix C. Additional Experiments ｜ 附录 C. 补充实验

#### C.1. Possible-vs-impossible physics task ｜ C.1. 物理可能与不可能任务

**C.1.1. Full Results for Linear Probe ｜ C.1.1. 线性探针的完整结果**

**Figure 6.** Full results for the linear probe on all sizes of V-JEPA 2.

**图 6.** V-JEPA 2 所有模型规模上的线性探针完整结果。

**Figure 7.** Full results for the linear probe on all sizes of VideoMAE-v2.

**图 7.** VideoMAE-v2 所有模型规模上的线性探针完整结果。

**C.1.2. Full Results for Attentive-MLP Probe ｜ C.1.2. 注意力 MLP 探针的完整结果**

**Figure 8.** Full results for the attentive-mlp probe on all sizes of V-JEPA 2.

**图 8.** V-JEPA 2 所有模型规模上的注意力 MLP 探针完整结果。

**Figure 9.** Full results for attentive-mlp probe on all sizes of VideoMAE-v2.

**图 9.** VideoMAE-v2 所有模型规模上的注意力 MLP 探针完整结果。

**C.1.3. Consistency Across Possible-vs-Impossible Physics Sub-Tasks ｜ C.1.3. 物理可能与不可能各子任务间的一致性**

**Figure 10.** Intuitive physics results broken down by subtasks of object permanence, shape constancy, and spatiotemporal continuity.

**图 10.** 按物体恒存性、形状恒常性和时空连续性子任务拆分的直觉物理结果。

In Section 4.2, we show a distinct emergence pattern one-third through the network for the possible vs. impossible physics task. The IntPhys (Riochet et al., 2021) dataset is further divided into three sub-tasks capturing object permanence, shape constancy, and spatiotemporal continuity. Therefore, a natural next question is whether each sub-task has a unique emergence signature.

在第 4.2 节中，我们展示了物理可能与不可能任务在网络三分之一深度处呈现出显著的涌现模式。IntPhys (Riochet et al., 2021) 数据集进一步划分为三个子任务，分别对应物体恒存性、形状恒常性和时空连续性。因此，一个自然的后续问题是：每个子任务是否各自具有独特的涌现特征。

Probe performance by subtask reveals the same one-third emergence pattern across all three principles: object permanence, shape constancy, and spatiotemporal continuity (Figure 10). This universality suggests that the models may have the same underlying processing for possible vs. impossible tasks.

按子任务拆分的探针性能表明，物体恒存性、形状恒常性和时空连续性这三项物理原理呈现出相同的三分之一深度涌现模式（图 10）。这种普遍性表明，模型在处理各类物理可能与不可能任务时可能采用相同的底层处理机制。

**C.1.4. The Middle Layer Possible-vs-Impossible Physics Representations Generalize to Better Performance on a Downstream Intuitive Physics Task ｜ C.1.4. 中间层的物理可能与不可能表征可泛化并在下游直觉物理任务上取得更优性能**

In Section 5.3, we show that perhaps counterintuitively strongest representations for the possible vs. impossible intuitive physics task are at the center of the network across model sizes and architectures. Our findings echo past results in which intermediate instead of final representations were seen to be useful on certain tasks for contrastively trained vision-language models (Bolya et al., 2025). Similarly, using intermediate instead of end representations may be useful in tasks like using V-JEPA-2 representations to improve the physics plausibility of video generative models (Yuan et al., 2025).

在第 5.3 节中，我们展示了跨越不同模型规模和架构、或许有悖直觉的一个现象：物理可能与不可能直觉物理任务的最强表征位于网络中部。我们的发现呼应了先前的研究结果，即在对比学习训练的视觉语言模型中，某些任务上中间层表征比最终层表征更为有效 (Bolya et al., 2025)。类似地，在诸如利用 V-JEPA 2 表征提升视频生成模型物理合理性等任务中 (Yuan et al., 2025)，使用中间层而非末端层的表征可能会更有帮助。

To confirm this hypothesis, we trained from scratch a V-JEPA 2 large predictor on the representations of every layer on the violation-of-expectation framework taken from (Garrido et al., 2025). This downstream task measures the plausibility of the next-frame, and it is a more real-world task than our previous set-up.

为验证这一假设，我们在取自 (Garrido et al., 2025) 的违背预期框架下，基于编码器每一层的表征从零开始训练了一个 V-JEPA 2 Large 预测器。该下游任务衡量下一帧的合理性，相较于我们此前的实验设置更贴近真实世界任务。

We confirm that the middle one third of the network yields the best predictivity on the task (Appendix Figure 11). This suggests that for future tasks involving training on physical representations, the center of the network may be more optimal than the end of the network, where performance degrades.

我们证实，网络的中间三分之一区域在该任务上取得了最佳预测性能（附录图 11）。这表明，对于未来需要基于物理表征进行训练的任务而言，网络中部的表征可能比性能出现退化的网络末端表征更为理想。

**Figure 11.** Downstream performance of the V-JEPA 2 Large predictor on the violation-of-expectation intuitive physics set-up. Representations from the middle layers of the encoder provide the best performance compared to final layers.

**图 11.** V-JEPA 2 Large 预测器在违背预期直觉物理设置下的下游性能。与最终层相比，来自编码器中间层的表征提供了最佳性能。

Interestingly, we also notice that even early layers that give poor performance on only the encoder suddenly perform well (Layer 0). This is likely because the predictor itself is learning from the representation.

有趣的是，我们还注意到，即使是在仅使用编码器时表现不佳的浅层（第 0 层）也突然取得了良好表现。这很可能是因为预测器自身正在从该表征中进行学习。

Future interpretability work will need to investigate why this is the case; we hypothesize it may be related to feature object binding, in which velocity information is most “bound” to the corresponding object. At the end of the network, information is catered to the optimization objective of predicting the next frame in latent space, not necessarily to preserving object-level information.

未来的可解释性研究需要进一步探究造成这一现象的原因；我们推测这可能与特征-物体绑定（feature object binding）有关，即速度信息在此时与对应物体的“绑定”最为紧密。而在网络末端，表征信息服务于在潜空间中预测下一帧的优化目标，未必会保留物体层级的信息。

#### C.2. Task-Specificity of Physics Emergence Zone ｜ C.2. 物理涌现区的任务特异性

**Figure 12.** Layer-wise probe performance on control tasks. Object counting, image classification, and standard video classification do not exhibit the one-third emergence signature, indicating it is not a generic depth effect. Only shuffled video detection shows a similar pattern, consistent with relying on temporal order.

**图 12.** 对照任务上的逐层探针性能。物体计数、图像分类与标准视频分类均未表现出三分之一深度处的涌现特征，表明这并非普遍的深度效应。仅有打乱视频检测呈现出类似的模式，这与其依赖时间顺序的特点一致。

#### C.3. Direction validation on multi-object scenes ｜ C.3. 多物体场景下的方向验证

In Section 5.3, we validated the emergence of direction for multi-object scenes like the CLEVRER dataset to discover that the Physics Emergence Zone signature was consistent across model architectures (Fig. 13) (Yi et al., 2020). This Appendix section contains additional results, including a per-object breakdown for accuracy.

在第 5.3 节中，我们在 CLEVRER 数据集等多物体场景中验证了方向的涌现，发现物理涌现区特征在不同模型架构间保持一致（图 13）(Yi et al., 2020)。本附录小节包含更多补充结果，包括逐物体的准确率细分。

**Figure 13.** CLEVRER dataset: (a) Sample video frames. The first six frames of the CLEVRER video dataset, which shows objects of various colors, shapes, and textures moving across the screen. We train per-object probes on each of the objects to detect its direction. (b) Per-object direction results.

**图 13.** CLEVRER 数据集：(a) 示例视频帧。展示 CLEVRER 视频数据集的前六帧，其中各种颜色、形状和纹理的物体在屏幕上移动。我们为每个物体分别训练逐物体探针以检测其方向。(b) 逐物体方向结果。

**Figure 14.** Full results for linear probes for all 48 objects of CLEVRER. Each gray line is an object and the blue is the average across all objects. Error bars are from k-fold cross validation.

**图 14.** CLEVRER 全部 48 个物体的线性探针完整结果。每条灰线代表一个物体，蓝线表示所有物体的平均值。误差棒来自 k 折交叉验证。

**Figure 15.** Results for CLEVRER velocity per-object linear probe $R^2$ grouped by cube, cylinder, and sphere shape across all model types.

**图 15.** 所有模型类型下，按立方体、圆柱体和球体形状分组的 CLEVRER 速度逐物体线性探针 $R^2$ 结果。

**Figure 16.** Results for CLEVRER velocity per-object linear probe $R^2$ grouped by metal and rubber material across all model types.

**图 16.** 所有模型类型下，按金属和橡胶材质分组的 CLEVRER 速度逐物体线性探针 $R^2$ 结果。

**Figure 17.** CLEVRER velocity linear probe $R^2$ heatmaps across layers and object types for all models: (a) VideoMAE-v2-G, (b) V-JEPA 2-G, (c) V-JEPA 2-H, (d) V-JEPA 2-L.

**图 17.** 所有模型跨层与跨物体类型的 CLEVRER 速度线性探针 $R^2$ 热图：(a) VideoMAE-v2-G，(b) V-JEPA 2-G，(c) V-JEPA 2-H，(d) V-JEPA 2-L。

#### C.4. Subspace Overlap Analysis ｜ C.4. 子空间重叠分析

In Section 6.2, we examined the relationship between the direction and intuitive physics subtasks to determine whether there is significant representational reuse or shared feature space.

在第 6.2 节中，我们考察了方向与直觉物理子任务之间的关系，以确定是否存在显著的表征复用或共享特征空间。

To quantify the relationship between motion encoding and intuitive physics reasoning, we measure the overlap between the subspaces spanned by direction probes, speed probes, and IntPhys probes across layers.

为了量化运动编码与直觉物理推理之间的关系，我们测量了各层中由方向探针、速率探针和 IntPhys 探针所张成子空间之间的重叠程度。

**Method.** For each layer $\ell$, we collect the weight vectors from trained probes. For direction (velocity $\theta$) probes, we use circular regression weights $W_{\text{dir}} \in \mathbb{R}^{2 \times d}$ (sine and cosine components) from each spatial position, yielding a matrix of probe weights. For speed and IntPhys probes, we collect the linear regression weights $w \in \mathbb{R}^d$. We construct orthonormal bases $Q_A, Q_B$ for each subspace via QR decomposition of the stacked weight matrices. We compute three metrics to characterize subspace relationships:

- **Principal angles.** The principal angles $\theta_1, \dots, \theta_k$ between subspaces $A$ and $B$ are computed via the singular value decomposition of $Q_A^\top Q_B$, where $\cos(\theta_i) = \sigma_i$ (Bjorck & Golub, 1973). We report the mean principal angle $\bar{\theta} = \frac{1}{k} \sum_{i=1}^k \theta_i$.
- **Projection overlap.** The fraction of subspace $B$ captured by subspace $A$ is:
$$
\text{Overlap}(A \leftarrow B) = \frac{\|Q_A^\top Q_B\|_F^2}{\dim(B)} \tag{1}
$$

This measures how much of $B$’s variance lies within $A$.

- **Grassmann distance.** The geodesic distance on the Grassmann manifold:
$$
d_G(A, B) = \sqrt{\sum_{i=1}^k \theta_i^2} \tag{2}
$$

**方法。** 对于每一层 $\ell$，我们收集已训练探针的权重向量。对于方向（速度 $\theta$）探针，我们使用来自各个空间位置的环形回归权重 $W_{\text{dir}} \in \mathbb{R}^{2 \times d}$（正弦和余弦分量），从而得到一个探针权重矩阵。对于速率和 IntPhys 探针，我们收集线性回归权重 $w \in \mathbb{R}^d$。我们对堆叠后的权重矩阵进行 QR 分解，为每个子空间构建标准正交基 $Q_A, Q_B$。我们计算三个指标来刻画子空间之间的关系：

- **主角度。** 子空间 $A$ 与 $B$ 之间的主角度 $\theta_1, \dots, \theta_k$ 通过对 $Q_A^\top Q_B$ 进行奇异值分解来计算，其中 $\cos(\theta_i) = \sigma_i$ (Bjorck & Golub, 1973)。我们报告平均主角度 $\bar{\theta} = \frac{1}{k} \sum_{i=1}^k \theta_i$。
- **投影重叠。** 子空间 $B$ 中被子空间 $A$ 捕获的比例为：
$$
\text{Overlap}(A \leftarrow B) = \frac{\|Q_A^\top Q_B\|_F^2}{\dim(B)} \tag{1}
$$

该指标衡量了 $B$ 的方差中有多少落在 $A$ 之内。

- **格拉斯曼距离。** 格拉斯曼流形上的测地距离为：
$$
d_G(A, B) = \sqrt{\sum_{i=1}^k \theta_i^2} \tag{2}
$$

**Random Baseline.** To assess whether observed overlaps reflect meaningful structure or merely geometric coincidence, we compare against the expected overlap for random subspaces. For two random subspaces $A$ and $B$ with dimensions $k_A$ and $k_B$ in an ambient space of dimension $d$, the expected projection overlap is (Vershynin, 2018):

$$
\mathbb{E}[\text{Overlap}(A \leftarrow B)] = \frac{k_A}{d} \tag{3}
$$

Intuitively, a random $k_A$-dimensional subspace captures a fraction $k_A / d$ of any random direction’s variance. For V-JEPA 2-L with embedding dimension $d = 1024$:

- Direction subspace ($k = 66\text{–}136$): expected random overlap $= 6.4\text{–}13.3\%$
- Speed subspace ($k = 21\text{–}29$): expected random overlap $= 2.1\text{–}2.8\%$
- IntPhys subspace ($k = 7\text{–}15$): expected random overlap $= 0.7\text{–}1.5\%$
**随机基线。** 为了评估观测到的重叠究竟反映了有意义的结构，还是仅仅出于几何巧合，我们将其与随机子空间的期望重叠进行比较。对于维度为 $d$ 的环境空间中的两个随机子空间 $A$ 和 $B$（维度分别为 $k_A$ 和 $k_B$），其期望投影重叠为 (Vershynin, 2018)：

$$
\mathbb{E}[\text{Overlap}(A \leftarrow B)] = \frac{k_A}{d} \tag{3}
$$

直观而言，一个随机的 $k_A$ 维子空间会捕获任意随机方向方差的 $k_A / d$。对于嵌入维度为 $d = 1024$ 的 V-JEPA 2-L：

- 方向子空间（$k = 66\text{–}136$）：期望随机重叠 $= 6.4\text{–}13.3\%$
- 速率子空间（$k = 21\text{–}29$）：期望随机重叠 $= 2.1\text{–}2.8\%$
- IntPhys 子空间（$k = 7\text{–}15$）：期望随机重叠 $= 0.7\text{–}1.5\%$
**Results.** Table 3 shows the subspace overlap between motion encoding (direction and speed) and IntPhys reasoning across layers. The direction subspace is high-dimensional ($66\text{–}136$ dimensions), speed is lower-dimensional ($21\text{–}29$ dimensions), while IntPhys is compact ($7\text{–}15$ dimensions). Direction and IntPhys subspaces maintain mean principal angles of $69^\circ\text{–}75^\circ$, with direction$\to$IntPhys overlap of $7\text{–}13\%$. Speed and IntPhys subspaces are more orthogonal ($80^\circ\text{–}83^\circ$), with overlap below $3\%$. Critically, these observed overlaps match the random baselines: direction$\to$IntPhys overlap ($7\text{–}13\%$) aligns with the expected $6\text{–}13\%$ for random subspaces of equivalent dimension, and speed$\to$IntPhys overlap ($2\text{–}3\%$) matches the expected $2\text{–}3\%$. This correspondence with chance-level overlap indicates that the motion and IntPhys subspaces share no more structure than would be expected from arbitrary subspaces of the same dimensionality. Despite both capabilities becoming decodable at similar depths in the network, they occupy nearly orthogonal representational subspaces, ruling out representational reuse and shared latent-variable explanations.

**结果。** 表 3 展示了各层中运动编码（方向与速率）与 IntPhys 推理之间的子空间重叠情况。方向子空间具有较高维度（$66\text{–}136$ 维），速率子空间维度较低（$21\text{–}29$ 维），而 IntPhys 子空间则较为紧凑（$7\text{–}15$ 维）。方向与 IntPhys 子空间保持着 $69^\circ\text{–}75^\circ$ 的平均主角度，方向$\to$IntPhys 的重叠度为 $7\text{–}13\%$。速率与 IntPhys 子空间更加正交（$80^\circ\text{–}83^\circ$），重叠度低于 $3\%$。关键在于，这些观测到的重叠度与随机基线相吻合：方向$\to$IntPhys 的重叠度（$7\text{–}13\%$）与同维度随机子空间的期望值 $6\text{–}13\%$ 一致，速率$\to$IntPhys 的重叠度（$2\text{–}3\%$）也与期望值 $2\text{–}3\%$ 匹配。这种与随机水平重叠的吻合表明，运动子空间与 IntPhys 子空间之间并不共享超出同维度任意子空间所预期的额外结构。尽管这两种能力在网络相近深度处均变得可解码，但它们占据着近乎正交的表征子空间，从而排除了表征复用与共享潜变量的解释。

**Table 3.** Subspace overlap between motion encoding (direction/speed) and IntPhys probes (V-JEPA v2-L, $d = 1024$). $\text{Overlap}_{A \to B}$ measures the fraction of subspace $B$ captured by subspace $A$.

**表 3.** 运动编码（方向/速率）与 IntPhys 探针之间的子空间重叠（V-JEPA v2-L，$d = 1024$）。$\text{Overlap}_{A \to B}$ 衡量子空间 $A$ 捕获子空间 $B$ 的比例。

| 层 | 方向维度 | IP 维度（方向 vs IP） | 夹角 ($^\circ$) | 方向→IP 重叠 | IP→方向 重叠 | 速率维度 | IP 维度（速率 vs IP） | 夹角 ($^\circ$) | 速率→IP 重叠 | IP→速率 重叠 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 30 | 1 | 79.1 | 0.036 | 0.001 | 25 | 1 | 81.8 | 0.020 | 0.001 |
| 1 | 30 | 1 | 79.6 | 0.033 | 0.001 | 24 | 1 | 82.4 | 0.017 | 0.001 |
| 2 | 14 | 1 | 81.7 | 0.021 | 0.001 | 25 | 1 | 80.3 | 0.028 | 0.001 |
| 3 | 114 | 1 | 70.6 | 0.110 | 0.001 | 17 | 1 | 82.8 | 0.016 | 0.001 |
| 4 | 94 | 1 | 72.8 | 0.088 | 0.001 | 19 | 1 | 82.0 | 0.019 | 0.001 |
| 5 | 62 | 7 | 75.7 | 0.064 | 0.007 | 16 | 7 | 83.5 | 0.015 | 0.007 |
| 6 | 96 | 5 | 71.4 | 0.104 | 0.005 | 20 | 5 | 80.9 | 0.027 | 0.007 |
| 7 | 78 | 11 | 74.6 | 0.073 | 0.010 | 26 | 11 | 81.9 | 0.022 | 0.009 |
| 8 | 136 | 15 | 69.1 | 0.129 | 0.014 | 28 | 15 | 80.7 | 0.030 | 0.016 |
| 9 | 122 | 13 | 70.7 | 0.112 | 0.012 | 21 | 13 | 82.4 | 0.021 | 0.013 |
| 10 | 66 | 12 | 75.2 | 0.069 | 0.012 | 29 | 12 | 81.6 | 0.025 | 0.010 |
| 11 | 120 | 10 | 70.2 | 0.117 | 0.010 | 26 | 10 | 81.2 | 0.027 | 0.010 |
| 12 | 122 | 14 | 69.9 | 0.121 | 0.014 | 22 | 14 | 82.4 | 0.021 | 0.013 |
| 13 | 128 | 13 | 70.0 | 0.119 | 0.012 | 20 | 13 | 82.2 | 0.023 | 0.015 |
| 14 | 100 | 9 | 71.4 | 0.103 | 0.009 | 21 | 9 | 82.6 | 0.018 | 0.008 |
| 15 | 122 | 9 | 70.7 | 0.111 | 0.008 | 26 | 9 | 81.4 | 0.025 | 0.008 |
| 16 | 128 | 14 | 69.7 | 0.122 | 0.013 | 23 | 14 | 81.9 | 0.023 | 0.014 |
| 17 | 128 | 11 | 68.9 | 0.132 | 0.011 | 21 | 11 | 81.9 | 0.023 | 0.012 |
| 18 | 128 | 13 | 69.0 | 0.131 | 0.013 | 24 | 13 | 81.9 | 0.022 | 0.012 |
| 19 | 128 | 7 | 69.0 | 0.130 | 0.007 | 26 | 7 | 81.1 | 0.026 | 0.007 |
| 20 | 400 | 6 | 51.6 | 0.386 | 0.006 | 25 | 6 | 81.3 | 0.026 | 0.006 |
| 21 | 400 | 19 | 51.5 | 0.388 | 0.018 | 26 | 19 | 80.9 | 0.030 | 0.022 |
| 22 | 400 | 6 | 51.6 | 0.386 | 0.006 | 30 | 6 | 79.6 | 0.034 | 0.007 |
| 23 | 400 | 32 | 51.5 | 0.389 | 0.031 | 31 | 32 | 81.3 | 0.030 | 0.031 |

#### C.5. Direction moves to per-patch encoding ｜ C.5. 方向转为逐图块编码

In Section 5.3, we showed that direction uniquely arises at the Physics Emergence Zone compared to other physics-related information like scalar speed and scalar acceleration. The one-third emergence zone appears consistently across tasks and datasets, suggesting that it reflects a structural change in the representation rather than a task-specific artifact. We therefore ask what changes in the representation itself when physical information, specifically direction, becomes decodable.

在第 5.3 节中，我们证明，相较于标量速率和标量加速度等其他与物理相关的信息，方向独特地在物理涌现区出现。这一位于三分之一深度处的涌现区在不同任务和数据集上均稳定出现，表明它反映的是表征本身的结构性变化，而非特定任务所致的伪影。因此，我们进一步探讨：当物理信息（具体而言即方向）变得可解码时，表征自身究竟发生了什么变化。

From a patch-level perspective, we find that direction-related signals are already present in early layers, but remain tightly coupled to specific spatial locations. Direction information is fragmented across patches, such that no single patch contains sufficient information to support reliable decoding or spatial generalization. Mean-pooled probes can nevertheless achieve modest performance by linearly combining these fragmented signals across the frame (Figure 18a).

从图块层面来看，我们发现与方向相关的信号在浅层就已经存在，但仍与特定的空间位置紧密耦合。方向信息零散分布于各个图块之中，以至于没有任何单个图块包含足够的信息来支持可靠解码或空间泛化。尽管如此，均值池化探针仍可通过对整帧中这些零散信号进行线性组合，取得一定程度的性能（图 18a）。

Around the one-third emergence zone, this structure changes sharply. Direction information becomes broadly distributed across patches, with a marked increase in redundancy and spatial spread. At this stage, individual patches begin to carry sufficient information to support reliable direction decoding on their own. This transition explains why per-patch probe performance rises abruptly at the emergence zone, while mean-pooled performance improves more gradually (Figures 18a, b).

在三分之一深度处的涌现区附近，这一结构发生了剧烈转变。方向信息开始广泛分布于各个图块之中，其冗余度与空间扩散范围均显著增加。在这一阶段，单个图块开始携带足够的信息，能够独立支持可靠的方向解码。这一转变解释了为何逐图块探针的性能在涌现区陡然上升，而均值池化探针的性能提升则相对平缓（图 18a、b）。

This representational shift also enables spatial generalization (Figure 18b). Probes trained on direction information from one region of the frame begin to generalize to unseen regions only after the emergence zone, indicating that direction is no longer tied to specific spatial coordinates. Instead, it becomes encoded in a globally accessible form that survives pooling operations and supports position-invariant decoding.

这种表征转变同样促成了空间泛化（图 18b）。基于视频帧某一区域的方向信息训练得到的探针，只有在经过涌现区之后才开始能够泛化到未见过的区域，这表明方向不再绑定于特定的空间坐标。相反，它以一种全局可访问的形式被编码，能够在池化操作后得以保留，并支持位置不变的解码。

Together, these results indicate that the emergence zone corresponds to a transition from local, retinotopic direction signals to a globally distributed representation. This local-to-global shift is reminiscent of the V1$\to$MT hierarchy in biological vision, where early motion signals are spatially localized and later representations pool over space to yield position-invariant direction selectivity.

综上所述，这些结果表明，涌现区对应着从局部、视网膜拓扑的（retinotopic）方向信号向全局分布式表征的转变。这种从局部到全局的转换令人联想到生物视觉中的 V1$\to$MT 层级结构：在生物视觉中，早期的运动信号在空间上是局域化的，而后续表征通过对空间进行池化，从而产生位置不变的方向选择性。

**Figure 18.** Direction representations transition from local to global at the one-third emergence zone. Results are shown for the synthetic velocity dataset using V-JEPA 2-L. (a) Per-patch linear probe performance across layers. Mean-pooled probes achieve moderate performance earlier by aggregating weak signals across patches, whereas per-patch probes become reliable only at the emergence zone. (b) Spatial generalization performance for probes trained on one half of the frame and evaluated on the other half. Generalization improves sharply at the emergence zone. (c) Per-patch decoding heatmaps illustrate a sharp transition between Layers 7 and 8, where direction becomes decodable from individual patches.

**图 18.** 方向表征在三分之一深度处的涌现区从局部转变为全局。结果基于 V-JEPA 2-L 在合成速度数据集上的实验得出。(a) 跨层的逐图块线性探针性能。均值池化探针通过聚合跨图块的微弱信号，在更早的层即取得中等性能；而逐图块探针直到涌现区才变得可靠。(b) 在视频帧的一半区域上训练、在另一半区域上评估的探针的空间泛化性能。泛化能力在涌现区急剧提升。(c) 逐图块解码热力图展示了第 7 层与第 8 层之间的剧烈转变，此后方向信息便可从单个图块中解码得出。

#### C.6. Attention Distance Analysis ｜ C.6. 注意力距离分析

In Section 6.3, we looked at how the shared attention head spatiotemporal processing impacted the possible-vs-impossible physics task. We analyze how ablating local attention in V-JEPA v2 affects physics encoding across four tasks: direction prediction ($R^2$), IntPhys accuracy, per-patch direction decoding ($R^2$), and ImageNet classification accuracy. V-JEPA v2 uses tubelet embedding with temporal stride 2, so 16 input frames are encoded into 8 temporal tokens. The model processes $T \times N = 8 \times 196 = 1568$ tokens, where each tubelet covers 2 consecutive frames and $N = 196$ is the spatial patch count ($14 \times 14$ grid from $224 \times 224$ images with $16 \times 16$ patches).

在第 6.3 节中，我们考察了共享注意力头的时空处理如何影响物理可能与不可能任务。我们分析了在 V-JEPA v2 中消融局部注意力如何影响四项任务上的物理编码：方向预测（$R^2$）、IntPhys 准确率、逐图块方向解码（$R^2$）以及 ImageNet 分类准确率。V-JEPA v2 采用时间步幅为 2 的时空管块（tubelet）嵌入，因此 16 帧输入被编码为 8 个时间词元（token）。该模型共处理 $T \times N = 8 \times 196 = 1568$ 个词元，其中每个时空管块覆盖 2 个连续帧，而 $N = 196$ 为空间图块数量（由 $224 \times 224$ 图像以 $16 \times 16$ 大小的图块划分而成的 $14 \times 14$ 网格）。

We define spatial distance between patches as Euclidean distance in patch coordinates: $d_s(i, j) = \sqrt{(x_i - x_j)^2 + (y_i - y_j)^2}$, measured in patch units (maximum $\sim 18$ on the diagonal). Temporal distance is the tubelet difference: $d_t(i, j) = |t_i - t_j|$, ranging from $0$ to $7$ tubelets.

我们将图块之间的空间距离定义为图块坐标下的欧氏距离：$d_s(i, j) = \sqrt{(x_i - x_j)^2 + (y_i - y_j)^2}$，以图块为单位度量（对角线方向上最大为 $\sim 18$）。时间距离定义为时空管块之差：$d_t(i, j) = |t_i - t_j|$，取值范围为 $0$ 到 $7$ 个时空管块。

To test whether local attention is causally important for physics encoding, we ablate attention by masking weights to nearby tokens and renormalizing the remainder. For spatial threshold $s$, we zero all attention where $d_s(q, k) \le s$; for temporal threshold $t$, we zero attention where $d_t(q, k) \le t$. We evaluate three regimes: (1) spatial-only ablation with $s \in \{1, 3, 5, 7, 9, 11, 13\}$ patches; (2) temporal-only ablation with $t \in \{1, 2, 3, 4, 5, 6\}$ tubelets; and (3) combined spatiotemporal ablation with paired thresholds.

为了检验局部注意力对物理编码是否具有因果重要性，我们通过掩蔽指向邻近词元的注意力权重并对剩余权重重新归一化来实现注意力消融。对于空间阈值 $s$，我们将所有满足 $d_s(q, k) \le s$ 的注意力置零；对于时间阈值 $t$，我们将所有满足 $d_t(q, k) \le t$ 的注意力置零。我们评估了三种设置：（1）仅空间消融，其中 $s \in \{1, 3, 5, 7, 9, 11, 13\}$ 个图块；（2）仅时间消融，其中 $t \in \{1, 2, 3, 4, 5, 6\}$ 个时空管块；以及（3）采用配对阈值的联合时空消融。

Large performance drops after ablation indicate reliance on local attention at that scale. Spatial ablation minimally affects direction $R^2$ but degrades per-patch localization; temporal ablation strongly impacts both direction and IntPhys; combined ablation destroys direction encoding entirely.

消融后出现的显著性能下降表明模型依赖于该尺度上的局部注意力。空间消融对方向 $R^2$ 的影响微乎其微，但会降低逐图块定位性能；时间消融同时强烈影响方向预测和 IntPhys 表现；而联合消融则会彻底破坏方向编码。

**Figure 19.** In the physics emergence zone, the average attention head distance drops, and head specialization spikes as local heads emerge among the longer distance heads.

**图 19.** 在物理涌现区中，平均注意力头距离下降，且随着局部注意力头在较长距离注意力头之间涌现，注意力头的特化程度急剧上升。

**Table 4.** Effect of ablating local attention at varying spatial ($s$, in patches) and temporal ($t$, in tubelets) thresholds. Spatial ablation minimally affects direction $R^2$ but degrades per-patch localization; temporal ablation strongly impacts both direction and IntPhys; combined spatiotemporal ablation destroys direction encoding entirely while IntPhys and ImageNet degrade more gradually.

**表 4.** 在不同空间阈值（$s$，单位为图块）和时间阈值（$t$，单位为时空管块）下消融局部注意力的影响。空间消融对方向 $R^2$ 的影响微乎其微，但会降低逐图块定位性能；时间消融同时强烈影响方向预测和 IntPhys 表现；联合时空消融会彻底破坏方向编码，而 IntPhys 和 ImageNet 性能则呈更渐进的下降。

| 条件 | 参数 | 方向 $R^2$ | IntPhys 准确率 | 逐图块 $R^2$ | ImageNet 准确率 |
|---|---|---|---|---|---|
| 基线 | $s=0, t=0$ | 0.97 | 78.3 | 0.72 | 33.7 |
| 仅空间消融（保留时间） | $s=1$ | 0.96 | 71.4 | 0.65 | 33.8 |
| 仅空间消融（保留时间） | $s=3$ | 0.95 | 67.2 | 0.53 | 33.3 |
| 仅空间消融（保留时间） | $s=5$ | 0.95 | 63.9 | 0.43 | 33.5 |
| 仅空间消融（保留时间） | $s=7$ | 0.93 | 62.2 | 0.30 | 33.5 |
| 仅空间消融（保留时间） | $s=9$ | 0.92 | 60.6 | 0.14 | 33.8 |
| 仅空间消融（保留时间） | $s=11$ | 0.91 | 61.1 | <0 | 33.7 |
| 仅空间消融（保留时间） | $s=13$ | 0.88 | 60.8 | <0 | 33.9 |
| 仅时间消融（保留空间） | $t=1$ | 0.94 | 76.4 | 0.64 | 33.3 |
| 仅时间消融（保留空间） | $t=2$ | 0.85 | 60.6 | 0.48 | 33.0 |
| 仅时间消融（保留空间） | $t=3$ | 0.83 | 51.9 | 0.41 | 30.3 |
| 仅时间消融（保留空间） | $t=4$ | 0.82 | 50.6 | 0.36 | 28.0 |
| 仅时间消融（保留空间） | $t=5$ | 0.81 | 50.8 | 0.29 | 27.0 |
| 仅时间消融（保留空间） | $t=6$ | 0.80 | 50.8 | 0.24 | 25.6 |
| 联合时空消融（空间与时间均剔除） | $s=3, t=1$ | 0.14 | 61.7 | <0 | 33.1 |
| 联合时空消融（空间与时间均剔除） | $s=5, t=2$ | <0 | 60.3 | <0 | 31.8 |
| 联合时空消融（空间与时间均剔除） | $s=7, t=3$ | <0 | 56.4 | <0 | 29.7 |
| 联合时空消融（空间与时间均剔除） | $s=9, t=4$ | <0 | 56.7 | <0 | 27.3 |
| 联合时空消融（空间与时间均剔除） | $s=11, t=5$ | <0 | 58.1 | <0 | 19.5 |
| 联合时空消融（空间与时间均剔除） | $s=13, t=6$ | <0 | 50.8 | <0 | 11.2 |

#### C.7. Direction Tuning Analysis ｜ C.7. 方向调谐分析

In Section 7.1, we identified that the Physics Emergence Zone has circular population geometry for direction tuning in its MLP neurons. To characterize the direction selectivity of individual neurons within V-JEPA 2, we fit generalized linear models (GLMs) to predict each neuron’s activation from the stimulus direction. For each neuron $i$ at each spatiotemporal position (patch $\times$ frame), we model the activation $y$ as a linear function of direction $\theta$:

$$
y = \beta_0 + \beta_{\cos} \cos(\theta) + \beta_{\sin} \sin(\theta) + \epsilon \tag{4}
$$

where $\theta \in [-\pi, \pi]$ is the motion direction in radians. This sinusoidal basis captures smooth, circular tuning curves commonly observed in biological direction-selective neurons.

在第 7.1 节中，我们发现物理涌现区中 MLP 神经元的方向调谐具有环形群体几何。为了刻画 V-JEPA 2 中单个神经元的方向选择性，我们拟合广义线性模型（GLM），以根据刺激方向预测每个神经元的激活值。对于位于每个时空位置（图块 $\times$ 帧）的每个神经元 $i$，我们将激活值 $y$ 建模为方向 $\theta$ 的线性函数：

$$
y = \beta_0 + \beta_{\cos} \cos(\theta) + \beta_{\sin} \sin(\theta) + \epsilon \tag{4}
$$

其中 $\theta \in [-\pi, \pi]$ 是以弧度表示的运动方向。该正弦基函数能够捕捉生物方向选择性神经元中常见的平滑、环形调谐曲线。

We evaluate each neuron’s direction tuning strength using cross-validated $\Delta R^2$, computed via $k$-fold cross-validation ($k = 5$). For each fold, we fit the GLM on training samples and compute the coefficient of determination on held-out validation samples. The cross-validated $\Delta R^2$ quantifies how much variance in the neuron’s response is explained by direction, while guarding against overfitting. We regularize the GLM with ridge regression ($\alpha = 10^{-3}$) to ensure numerical stability.

我们使用经由 $k$ 折交叉验证（$k = 5$）计算得到的交叉验证 $\Delta R^2$ 来评估每个神经元的方向调谐强度。在每一折中，我们在训练样本上拟合 GLM，并在留出的验证样本上计算决定系数。交叉验证 $\Delta R^2$ 量化了神经元响应中有多少方差可由方向解释，同时防止过拟合。我们采用岭回归（$\alpha = 10^{-3}$）对 GLM 进行正则化，以确保数值稳定性。

To extract each neuron’s preferred direction (PD), we fit the GLM on the full dataset and compute:

$$
\text{PD}_i = \operatorname{arctan2}(\beta_{\sin}, \beta_{\cos}) \tag{5}
$$

This yields the direction that maximally activates each neuron. We also compute the direction tuning gain as $\sqrt{\beta_{\cos}^2 + \beta_{\sin}^2}$, which reflects the amplitude of the neuron’s direction modulation.

为了提取每个神经元的偏好方向（PD），我们在完整数据集上拟合 GLM 并计算：

$$
\text{PD}_i = \operatorname{arctan2}(\beta_{\sin}, \beta_{\cos}) \tag{5}
$$

由此可得到能够最大程度激活每个神经元的方向。我们还计算方向调谐增益 $\sqrt{\beta_{\cos}^2 + \beta_{\sin}^2}$，以反映该神经元方向调制的幅度。

To visualize the population-level direction tuning, we construct heatmaps with neurons on the vertical axis and preferred direction (binned into 24 bins spanning $[-\pi, \pi]$) on the horizontal axis. For each neuron, we assign its cross-validated $\Delta R^2$ to its corresponding preferred direction bin. When multiple spatiotemporal positions for the same neuron fall into the same bin, we aggregate using the maximum $\Delta R^2$ across positions. Neurons are sorted vertically by their peak preferred direction bin, then by tuning strength within each bin. The resulting heatmap reveals whether the network contains a diverse population of direction-tuned neurons spanning all directions, or whether direction tuning is sparse or concentrated at particular angles.

为了可视化群体层面的方向调谐，我们构建了热力图，纵轴表示神经元，横轴表示偏好方向（在 $[-\pi, \pi]$ 范围内划分为 24 个区间）。对于每个神经元，我们将其交叉验证 $\Delta R^2$ 分配到对应的偏好方向区间中。当同一神经元的多个时空位置落入同一区间时，我们取各位置中的最大 $\Delta R^2$ 进行聚合。神经元在纵轴上首先按其峰值偏好方向区间排序，随后在每个区间内按调谐强度排序。所得热力图揭示了网络究竟是包含覆盖所有方向的多样化方向调谐神经元群体，还是其方向调谐较为稀疏或仅集中于特定角度。

We further find that the circular population code only emerges at the Physics Emergence Zone, and that it is not present at the early layers, with disorganized direction tuning in Layer 0 (Appendix Fig. 20).

我们进一步发现，环形群体编码仅在物理涌现区中涌现，而并不存在于早期层中，在第 0 层中方向调谐呈杂乱无序状态（附录图 20）。

**Figure 20.** Direction tuning vectors show that direction tuning is sporadic and disorganized at Layer 0, but has emerged in neat organization by Layer 8 of the Physics Emergence Zone.

**图 20.** 方向调谐向量表明，在第 0 层中方向调谐零散且杂乱无序，但到物理涌现区的第 8 层时已涌现出整齐有序的组织结构。

#### C.8. Speed Tuning Analysis ｜ C.8. 速率调谐分析

To characterize speed selectivity, we fit a separate GLM for each neuron predicting activation from stimulus speed. We use a quadratic model to capture neurons with preferred speeds at intermediate values:

$$
y = \beta_0 + \beta_r \cdot r + \beta_{r^2} \cdot r^2 + \epsilon \tag{6}
$$

where $r \ge 0$ is the speed magnitude. The quadratic term allows the model to capture neurons that respond maximally at a particular speed rather than monotonically increasing or decreasing with speed.

为了刻画速率选择性，我们为每个神经元单独拟合一个广义线性模型（GLM），以根据刺激速率预测其激活值。我们采用二次模型以捕捉偏好速率位于中间取值的神经元：

$$
y = \beta_0 + \beta_r \cdot r + \beta_{r^2} \cdot r^2 + \epsilon \tag{6}
$$

其中 $r \ge 0$ 为速率大小。二次项使模型能够捕捉在特定速率下达到最大响应、而非随速率单调递增或递减的神经元。

As with direction tuning, we evaluate speed tuning strength using cross-validated $\Delta R^2$ with $k$-fold cross-validation ($k = 5$) and ridge regularization ($\alpha = 10^{-3}$). To extract each neuron’s preferred speed, we compute the vertex of the fitted parabola:

$$
r_i^* = -\frac{\beta_r}{2\beta_{r^2}} \tag{7}
$$

This preferred speed is only well-defined when $\beta_{r^2} < 0$ (i.e., the parabola opens downward, indicating a true peak). We clip $r^*$ to lie within the observed speed range $[r_{\min}, r_{\max}]$. The speed tuning gain is defined as $|\beta_r|$, reflecting the neuron’s sensitivity to speed changes.

与方向调谐相同，我们采用 $k$ 折交叉验证（$k = 5$）和岭正则化（$\alpha = 10^{-3}$）下的交叉验证 $\Delta R^2$ 来评估速率调谐强度。为提取每个神经元的偏好速率，我们计算拟合抛物线的顶点：

$$
r_i^* = -\frac{\beta_r}{2\beta_{r^2}} \tag{7}
$$

该偏好速率仅在 $\beta_{r^2} < 0$（即抛物线开口向下，表明存在真实峰值）时具有明确定义。我们将 $r^*$ 裁剪至观测到的速率范围 $[r_{\min}, r_{\max}]$ 内。速率调谐增益定义为 $|\beta_r|$，反映神经元对速率变化的敏感度。

Population heatmaps for speed tuning follow the same construction as for direction: neurons are binned by their preferred speed (24 bins spanning the 1st to 99th percentile of observed preferred speeds), with cross-validated $\Delta R^2$ aggregated via maximum within each bin. Neurons are sorted by their peak preferred speed bin. These heatmaps reveal whether the network contains a continuum of speed-tuned neurons or whether speed encoding is concentrated at particular values.

速率调谐的群体热图采用与方向调谐相同的构建方式：神经元按其偏好速率进行分箱（在观测偏好速率的第 1 至第 99 百分位之间划分为 24 个箱），并在每个箱内取交叉验证 $\Delta R^2$ 的最大值进行聚合。神经元按其峰值偏好速率所在的箱进行排序。这些热图揭示了网络中是否包含连续分布的速率调谐神经元，抑或速率编码集中在某些特定数值上。

**Figure 21.** Heatmap of preferred speed for V-JEPA 2 L.

**图 21.** V-JEPA 2 L 的偏好速率热图。

#### C.9. High feature dimensionality of physics-related representations ｜ C.9. 物理相关表征的高特征维度

In Section 7.2, we discuss the high feature dimensionality of physics-related information.

在第 7.2 节中，我们讨论了物理相关信息的高特征维度。

**Figure 22.** Estimated feature dimensionality of decoded variables across tasks, measured by the number of orthogonal linear probes trainable before performance approaches chance (Direction: $R^2 < 0.3$; Speed: $R^2 < 0.1$; IntPhys: accuracy $< 55\%$). Physical variables require tens of independent features.

**图 22.** 各任务中解码变量的估计特征维度，通过在性能趋近随机水平前可训练的正交线性探针数量来衡量（方向：$R^2 < 0.3$；速率：$R^2 < 0.1$；IntPhys：准确率 $< 55\%$）。物理变量需要数十个独立特征。

#### C.10. Speed representations do not have sawtooth pattern ｜ C.10. 速率表征不具有锯齿状模式

**Figure 23.** Direction shows a jagged sawtooth pattern, while speed does not.

**图 23.** 方向呈现出尖锐的锯齿状模式，而速率则没有。

#### C.11. Orthogonal Probe Sequence Method ｜ C.11. 正交探针序列方法

To measure the dimensionality of motion and physics representations, we train sequences of linear probes on progressively orthogonalized activation subspaces. This procedure quantifies how many independent directions in activation space encode a given variable.

为衡量运动与物理表征的维度，我们在逐步正交化的激活子空间上训练线性探针序列。该流程量化了激活空间中有多少个独立方向编码了给定变量。

**Procedure.** For a layer with activations $X \in \mathbb{R}^{N \times d}$ (where $N$ is the number of samples and $d = 1024$ is the embedding dimension), we iteratively:

1. Train a linear probe $P_k$ on the current activations $X^{(k)}$ to predict the target variable (direction $\theta$, speed, or IntPhys label).
2. Extract the probe weights $W_k$ and compute an orthonormal basis via QR decomposition.
3. Project out the learned direction: $X^{(k+1)} = X^{(k)} - X^{(k)} Q_k Q_k^\top$, where $Q_k$ is the orthonormal basis of $W_k$.
4. Repeat until probe performance falls below threshold.
The number of probes trained before reaching chance-level performance indicates the effective dimensionality of the representation for that variable.

**流程。** 对于激活为 $X \in \mathbb{R}^{N \times d}$（其中 $N$ 为样本数，$d = 1024$ 为嵌入维度）的某一层，我们迭代执行以下步骤：

1. 在当前激活 $X^{(k)}$ 上训练一个线性探针 $P_k$，以预测目标变量（方向 $\theta$、速率或 IntPhys 标签）。
2. 提取探针权重 $W_k$，并通过 QR 分解计算标准正交基。
3. 将已学方向投影去除：$X^{(k+1)} = X^{(k)} - X^{(k)} Q_k Q_k^\top$，其中 $Q_k$ 为 $W_k$ 的标准正交基。
4. 重复上述步骤，直至探针性能降至阈值以下。
在达到随机水平性能前所训练的探针数量即表明该变量表征的有效维度。

**Probe Architecture.** All probes are single-layer linear models:

- Direction ($\theta$): Circular regression with outputs $(\sin\theta, \cos\theta)$, trained with MSE loss.
- Speed: Linear regression with scalar output, trained with MSE loss.
- IntPhys: Binary logistic regression (possible vs. impossible), trained with cross-entropy loss.
**探针架构。** 所有探针均为单层线性模型：

- 方向（$\theta$）：输出为 $(\sin\theta, \cos\theta)$ 的环形回归，采用 MSE 损失训练。
- 速率：标量输出的线性回归，采用 MSE 损失训练。
- IntPhys：二元逻辑回归（物理可能与不可能），采用交叉熵损失训练。
**Training Details.** Probes are trained using Adam optimizer with learning rate $\eta = 10^{-3}$ and weight decay $\lambda = 10^{-4}$ for 100 epochs (direction) or 50 epochs (speed, IntPhys). We use an 80/20 train/test split with a fixed random seed for reproducibility.

**训练细节。** 探针使用 Adam 优化器进行训练，学习率 $\eta = 10^{-3}$，权重衰减 $\lambda = 10^{-4}$，训练轮数为 100 个 epoch（方向）或 50 个 epoch（速率、IntPhys）。我们采用 80/20 的训练/测试集划分，并固定随机种子以确保可复现性。

**Stopping Criteria.** The probe sequence terminates when performance approaches chance level:

- Direction: $R^2 < 0.1$ or circular MAE $> 80^\circ$ (chance $\approx 90^\circ$)
- Speed: $R^2 < 0.05$ or MAE $> 90\%$ of random baseline
- IntPhys: Accuracy $< 55\%$ or AUC $< 0.55$ (chance $= 50\%$)
**停止准则。** 当性能趋近随机水平时，探针序列终止：

- 方向：$R^2 < 0.1$ 或环形 MAE $> 80^\circ$（随机水平 $\approx 90^\circ$）
- 速率：$R^2 < 0.05$ 或 MAE 高于随机基线的 $90\%$
- IntPhys：准确率 $< 55\%$ 或 AUC $< 0.55$（随机水平 $= 50\%$）
**Subspace Dimensionality.** The total number of probes $K$ trained before stopping defines the subspace dimensionality. For direction probes (with 2D output for $\sin / \cos$), the effective dimensionality is $2K$. For speed and IntPhys probes (1D output), the dimensionality equals $K$. Across layers $0\text{–}23$, we find direction subspaces of dimension $14\text{–}136$, speed subspaces of dimension $16\text{–}31$, and IntPhys subspaces of dimension $1\text{–}15$ (Table 3).

**子空间维度。** 在停止前训练的探针总数 $K$ 定义了子空间维度。对于方向探针（具有对应 $\sin / \cos$ 的二维输出），有效维度为 $2K$。对于速率和 IntPhys 探针（一维输出），维度等于 $K$。在第 $0\text{–}23$ 层中，我们发现方向子空间的维度为 $14\text{–}136$，速率子空间的维度为 $16\text{–}31$，而 IntPhys 子空间的维度为 $1\text{–}15$（表 3）。

#### C.12. Steering ｜ C.12. 操控

In Section 7.2, we show that internal representations of physics variables are surprisingly high-dimensional. Here we verify that the identified direction subspace causally controls direction encoding through activation steering experiments with proper held-out evaluation.

在第 7.2 节中，我们展示了物理变量的内部表征具有惊人的高维度。此处，我们通过带有恰当留出评估的激活操控实验，验证所识别的方向子空间对方向编码具有因果控制作用。

**Subspace Construction.** From the orthogonal probe sequence (Appendix C.11), we obtain $K$ probes with weights $W_k \in \mathbb{R}^{2 \times d}$ predicting $[\sin\theta, \cos\theta]$. We construct an orthonormal basis $V \in \mathbb{R}^{d \times 2K}$ for the direction subspace by stacking the probe weight matrices and applying QR decomposition:

$$
V, \_ = \text{QR}\left([W_1^\top, W_2^\top, \dots, W_K^\top]\right) \tag{8}
$$

**子空间构建。** 通过正交探针序列（附录 C.11），我们获得 $K$ 个权重为 $W_k \in \mathbb{R}^{2 \times d}$、用于预测 $[\sin\theta, \cos\theta]$ 的探针。我们将各探针权重矩阵堆叠并应用 QR 分解，从而构建方向子空间的标准正交基 $V \in \mathbb{R}^{d \times 2K}$：

$$
V, \_ = \text{QR}\left([W_1^\top, W_2^\top, \dots, W_K^\top]\right) \tag{8}
$$

**Steering Procedure.** Given activations $x \in \mathbb{R}^d$ and target angle $\theta^*$, we:

1. Project activations onto the direction subspace: $c = V^\top x$, $x_\perp = x - Vc$
2. Solve for target coordinates $c^*$ via least squares such that all probes predict $\theta^*$
3. Reconstruct steered activations: $x^* = V c^* + x_\perp$
**操控流程。** 给定激活 $x \in \mathbb{R}^d$ 与目标角度 $\theta^*$，我们执行以下步骤：

1. 将激活投影至方向子空间：$c = V^\top x$，$x_\perp = x - Vc$
2. 通过最小二乘法求解目标坐标 $c^*$，使所有探针均预测 $\theta^*$
3. 重构操控后的激活：$x^* = V c^* + x_\perp$
**Generalization Experiment.** To verify that steering affects the true direction representation—not just the specific probes used for steering—we design a held-out evaluation protocol:

1. Split the dataset into disjoint train (70%, 240 videos) and test (30%, 103 videos) sets
2. Train steering probes on train set activations using the orthogonal probe sequence (25 probes until $R^2 < 0.1$)
3. Train a held-out evaluation probe on test set activations only ($R^2 = 0.99$)
4. Apply steering (constructed from train-set probes) to test set activations
5. Evaluate whether the held-out probe reads the target direction from steered activations
This protocol ensures the evaluation probe has never seen the steering probes or the activations used to construct the steering subspace, providing a true test of generalization.

**泛化实验。** 为验证操控影响的是真实的方向表征——而非仅仅影响用于操控的特定探针——我们设计了一套留出评估方案：

1. 将数据集划分为互不相交的训练集（70%，240 段视频）和测试集（30%，103 段视频）
2. 使用正交探针序列在训练集激活上训练操控探针（训练 25 个探针直至 $R^2 < 0.1$）
3. 仅在测试集激活上训练一个留出评估探针（$R^2 = 0.99$）
4. 将（由训练集探针构建的）操控应用于测试集激活
5. 评估留出探针是否能从操控后的激活中读出目标方向
该方案确保评估探针从未接触过操控探针或用于构建操控子空间的激活，从而提供了对泛化能力的真实检验。

**Results.** We steer videos with 8 discrete motion directions ($0^\circ, 45^\circ, 90^\circ, \dots, 315^\circ$) toward a single target angle $\theta^* = 90^\circ$. This requires angular shifts ranging from $0^\circ$ (for videos already at $90^\circ$) to $180^\circ$ (for videos at $270^\circ$), with an average shift of approximately $90^\circ$. At layer 8 of V-JEPA 2-L:

- **Baseline (no steering):** The held-out probe reads the true direction with $\text{MAE} = 4.9^\circ$ to ground truth, but $\text{MAE} = 82.9^\circ$ to the target angle (as expected given the average angular distance).
- **After steering with 20 probes:** The held-out probe reads $\text{MAE} = 11.9^\circ$ to the target, demonstrating that steering generalizes to a probe trained on entirely different data—a $71^\circ$ improvement over baseline.
**结果。** 我们将包含 8 个离散运动方向（$0^\circ, 45^\circ, 90^\circ, \dots, 315^\circ$）的视频统一操控至单一目标角度 $\theta^* = 90^\circ$。这需要从 $0^\circ$（对于原本即处于 $90^\circ$ 的视频）到 $180^\circ$（对于处于 $270^\circ$ 的视频）不等的角度偏移，平均偏移约为 $90^\circ$。在 V-JEPA 2-L 的第 8 层：

- **基线（无操控）：** 留出探针读出的真实方向与真实标签之间的误差为 $\text{MAE} = 4.9^\circ$，而与目标角度之间的误差为 $\text{MAE} = 82.9^\circ$（鉴于平均角度距离，这符合预期）。
- **使用 20 个探针操控后：** 留出探针读出结果与目标角度之间的误差降至 $\text{MAE} = 11.9^\circ$，表明操控能够泛化至在完全不同数据上训练的探针——较基线改善了 $71^\circ$。
Figure 24 shows that effective steering requires coordinated intervention across many orthogonal directions: steering with only 1–5 probes yields modest improvement ($\text{MAE} > 50^\circ$), while steering with $\sim 20$ probes achieves $\text{MAE} \approx 12^\circ$. Importantly, as MAE to the target decreases, MAE to the true labels increases correspondingly, confirming that we are genuinely shifting the representation toward the target direction rather than simply injecting the target into a separate subspace.

图 24 表明，有效的操控需要跨越众多正交方向进行协同干预：仅使用 1–5 个探针进行操控仅能带来有限的改善（$\text{MAE} > 50^\circ$），而使用 $\sim 20$ 个探针进行操控则可实现 $\text{MAE} \approx 12^\circ$。重要的是，随着与目标角度之间 MAE 的降低，与真实标签之间的 MAE 也相应升高，这证实我们确实是在将表征向目标方向迁移，而不仅仅是把目标信息注入到一个单独的子空间中。

**Figure 24.** Steering generalizes to held-out data and probes. We train orthogonal probes on the train set (70%) and a separate evaluation probe on the test set (30%). Videos span 8 motion directions ($0^\circ\text{–}315^\circ$), all steered toward target $\theta^* = 90^\circ$. After steering test activations using $N$ train-set probes, the held-out probe (trained only on test data) reads the target direction with MAE decreasing from $82.9^\circ$ (baseline) to $11.9^\circ$ with 20 probes. Layer 8, V-JEPA 2-L.

**图 24.** 操控能够泛化至留出数据与探针。我们在训练集（70%）上训练正交探针，并在测试集（30%）上训练一个独立的评估探针。视频涵盖 8 个运动方向（$0^\circ\text{–}315^\circ$），均被操控至目标角度 $\theta^* = 90^\circ$。使用 $N$ 个训练集探针对测试集激活进行操控后，留出探针（仅在测试数据上训练）读出目标方向的 MAE 从 $82.9^\circ$（基线）降至使用 20 个探针时的 $11.9^\circ$。第 8 层，V-JEPA 2-L。
