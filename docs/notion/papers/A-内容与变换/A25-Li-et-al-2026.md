# A25｜Li et al. 2026｜Physical Laws without Physics Loss? Probing Learned Dynamics in Video World Models through Forced Response｜无物理损失也能学出物理定律吗？通过受迫响应探测视频世界模型的习得动力学

> Notion 原页：https://www.notion.so/43a51f3253a981dca6a7e90d31971883

> 🧭 **核心问题**：仅用标准视频生成目标（flow-matching 损失、无任何物理方程损失）训练的视频世界模型，究竟是真的学到了底层的物理动力学定律，还是仅仅在像素层面模仿训练视频的运动外观？当生成视频违背物理时，缺陷究竟出在「没学到定律」「没从像素估出状态」还是「跨窗口状态传播失真」？
> *Core Question*: Do video world models trained solely with a flow-matching loss (and no physics loss) genuinely learn governing physical laws or merely imitate motion appearance, and when a rollout fails, is the fault in the learned law, single-frame state estimation, or cross-window state propagation?
>

### 基本信息

- **英文标题**：Physical Laws without Physics Loss? Probing Learned Dynamics in Video World Models through Forced Response
- **中文标题**：无物理损失也能学出物理定律吗？通过受迫响应探测视频世界模型的习得动力学
- **作者**：Yutao Li, Chen Wang*, Wangmeng Zuo, Hui Li*（Harbin Institute of Technology）
- **年份**：2026（2026 年 11 月发布）
- **会议或期刊**：arXiv preprint
- **发表状态**：Preprint（arXiv v1，11 页）
- **DOI / arXiv**：`arXiv:2611.25626`
- **原文链接**：[https://arxiv.org/abs/2611.25626](https://arxiv.org/abs/2611.25626)
- **形式与附件状态**：由 Gemini (Antigravity) 深度阅读原始 PDF（11 页全文、全部公式、Table 1–2 与 Fig. 1–7）生成；含双语精读 PDF 与英文原文 PDF。
> 📎 *pdf: `A25-li-2026-physical-laws-forced-response-bilingual.pdf`* （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A25-li-2026-physical-laws-forced-response.pdf`* （Notion 附件，未随仓库导出）

</details>

<details><summary><b>中英双语精读 · Bilingual Deep Reading Guide</b></summary>

#### 01. 直觉与问题 / Research Question *(Abstract, Sec. 1–2, pp. 1–2)*

视频生成模型正被广泛视为「世界模型」，但仅靠整体运动误差或视觉外观分数（LPIPS、VBench）无法回答核心问题：它们究竟学到了物理定律，还是只是重放训练视频中的运动外观？作者指出既有评测存在两大盲区：其一，真实激励下小振幅线性摆动占据主导，会掩盖模型是否违背刚杆几何约束或高阶非线性项；其二，单一总分混杂了力学上截然不同的三种能力——**复现控制定律（law）**、**从像素推断状态（state estimation）**与**跨窗口传播状态（state propagation）**。一个戏剧性悖论直击要害：在地震摇晃悬挂吊灯任务中，Hunyuan 的 LPIPS 甚至优于 Wan，但从 60° 静止释放时 Wan 正常摆动、Hunyuan 却悬空静止；然而只要给 Hunyuan 看 2 秒抵达同一姿态的真实历史视频，它立刻准确摆动并展现非线性周期拉长！论文由此建立毫米级精度的受控受迫响应实验室，逐阶拆解定律、状态与传播。

Video generators are increasingly viewed as world models, yet aggregate motion or visual scores (LPIPS, VBench) cannot distinguish genuine physical laws from visual motion imitation. Existing benchmarks suffer from two blind spots: small-amplitude linear motion dominates overall displacement and hides higher-order failures, and a single score conflates three distinct mechanical abilities—*reproducing a governing law*, *inferring state from pixels*, and *propagating state across autoregressive windows*. A striking paradox crystallizes this: Hunyuan beats Wan in LPIPS yet freezes in midair when released from rest at 60°; show Hunyuan just 2 s of true swing history ending in that exact pose, however, and it swings immediately with nonlinear period lengthening. The authors build a millimeter-accurate forced-response laboratory to separate law, state, and propagation.

#### 02. 核心方法 / Method *(Sec. 3–4, Fig. 2, Eq. 1–2, pp. 2–4)*

研究以受水平地震支座激励 $u(t)$（120 Hz）的刚性复摆为基准系统（式 1：$\ddot{\theta} + 2\zeta\omega_n\dot{\theta} + \omega_n^2\sin\theta = -(\ddot{u}/L_d)\cos\theta$，$\zeta=0.005$），在 $224\times 160$ 正交侧视图（1 像素 = 20.4 mm，模板匹配+ECC 追踪误差 $< 1.7\text{ mm}$）渲染 12 s、24 fps 视频。训练集 5,206 段（91 条地震、15 栋建筑、8 种吊灯、5 种等效长度 $0.81\text{–}1.51\text{ m}$），测试集 600 例（含 400 例未见地震/建筑/外推长度 $0.70\text{–}1.76\text{ m}$/5 种非灯具物体）。通过统一的双路视觉—数值条件接口（Fig. 2），将 6 个 I2V 骨干（Wan、Hunyuan、Helios、Cosmos、Kandinsky、SANA）改造为 $6 \times 2\text{ s}$ 自回归世界模型（2 步 UniPC，引导尺度 1），冻结基础权重，**仅训练 rank-16 注意力 LoRA 与零初始化投影，且仅用前/背景加权（0.7/0.3）的 flow-matching 损失（式 2），不加任何物理损失**。按泰勒阶次设计三层探针（Table 2）：Tier 1 $O(\theta_0)$ 线性共振 $|H(\Omega)|$；Tier 2 $O(\theta_0^2)$ 刚杆圆弧约束（$\mu, b, R_{\text{arc}}$）；Tier 3 $O(\theta_0^3)$ 非线性软化周期拉长比例 $\eta$。

The laboratory models a rigid compound pendulum under horizontal earthquake support excitation $u(t)$ at 120 Hz (Eq. 1, $\zeta = 0.005$), rendered in 12 s, 24 fps orthographic videos ($224\times 160$ px, 20.4 mm/px; tracking error $< 1.7$ mm). Training uses 5,206 videos; testing uses 600 cases including 400 unseen excitations, buildings, extrapolated lengths ($0.70\text{–}1.76$ m), and 5 non-lamp objects. Through one *dual visual–numeric conditioning interface* (Fig. 2), six I2V backbones (Wan, Hunyuan, Helios, Cosmos, Kandinsky, SANA) are adapted for $6 \times 2$ s autoregressive rollouts (2-step UniPC, guidance scale 1) with frozen base weights, training only rank-16 attention LoRA and zero-init projections using a *flow-matching loss alone* (Eq. 2). Dynamics are probed order by order (Table 2): Tier 1 $O(\theta_0)$ linear resonance $|H(\Omega)|$; Tier 2 $O(\theta_0^2)$ rigid-rod arc constraint ($\mu, b, R_{\text{arc}}$); and Tier 3 $O(\theta_0^3)$ nonlinear softening $\eta$.

#### 03. 关键证据 / Key Evidence *(Sec. 5–6, Table 1, Fig. 1, 3, 4, pp. 4–5)*

反事实激励干预（在 6 s 处对 24 个未见案例减半、切换或骤停，共 63 条分支）证明模型并非重放训练视频：Wan 准确跟随 **60/63** 条分支，其余四家 53–63，SANA 为 27（Fig. 3b–e）。在 400 例未见集上，Wan 水平误差仅 **18.7 mm**（不足 1 像素），而 Cosmos（LPIPS 0.0187）与 Hunyuan（0.0196）外观优于 Wan（0.0262），运动误差却更大（24.9 / 22.3 mm）。三层动力学探测表明：**Tier 1 线性共振（100% 信号）** **6/6** 骨干均复现（共振峰误差 0.1–6%）；**Tier 2 圆弧约束（5.8% 平方位移信号）** 全部骨干在 $2f_n$ 相位锁定（$|\mu|<4^\circ, b=0.95\text{–}0.97$ vs 替代 0.12），**5/6** 满足 $R_{\text{arc}}<0.5$（Wan 0.21，SANA 0.64 失败）；**Tier 3 非线性软化（仅占训练平方位移 0.74%，主要在 1.0% 超 45° 窗口）** 在给定 2 s 历史后，**5/6** 骨干全种子复现周期拉长（中位数 $\eta = 0.60\text{–}1.32$，16–20/20 次释放更贴近真值），且将历史换为线性等周期摆仅令 $\eta$ 降 0.02–0.20 并在 6 s 内消退，排除了周期复制。

Counterfactual edits at 6 s (63 branches) rule out replay: Wan tracks *60/63* branches, four others 53–63, and SANA 27 (Fig. 3b–e). On 400 unseen cases (Table 1), Wan achieves sub-pixel horizontal error (*18.7 mm*), while Cosmos (0.0187) and Hunyuan (0.0196) beat Wan (0.0262) in LPIPS despite larger motion errors. Order-by-order probes show: *Tier 1 linear resonance (100% signal)*: *6/6* pass (within 0.1–6% at resonance); *Tier 2 arc constraint (5.8% signal)*: all six phase-lock at $2f_n$ ($|\mu|<4^\circ, b=0.95\text{–}0.97$), and *5/6* keep $R_{\text{arc}}<0.5$ (Wan 0.21; SANA 0.64 fails); *Tier 3 nonlinear softening (0.74% training signal)*: given a 2 s history, *5/6* pass across every seed (median $\eta=0.60\text{–}1.32$), and swapping in a linear-period history drops $\eta$ by only 0.02–0.20 and fades within 6 s, ruling out period copying.

#### 04. 进一步发现 / Further Findings *(Sec. 7–9, Fig. 5–7, Eq. 6, pp. 6–8)*

第一，**定律需要状态，固有周期来自像素（Sec. 7, Fig. 5）**：撤去历史做单帧释放（45°/60°）时，仅 **Wan（1/6）** 在 3/4 种子中复现软化（阻尼比 $\hat{\zeta}=0.0053$ vs 真值 $0.005$），Hunyuan 与 Helios 在 60° 全部 40 次释放中静止。在错误数值摆长（统一 1.134 m）冲突测试下，骨干忽略错误数值、从图像推断复摆质量分布周期（$r=0.90\text{–}0.99$）；在未见多物体（$N=2,3$）场景中各物体按自身周期独立摆动（$r=0.92\text{–}0.96$）；Wan 在 0.70/1.76 m 外推误差 $\le 6.3\%$，并零样本迁移到真实吊灯照片（1.44–1.63 m vs 几何 1.41–1.57 m）。相反，两个**从零训练基线**虽验证误差低 0.46–0.56 倍且有历史能软化，却在单帧大角度与多物体场景全面崩溃（3 物体坍缩为 1 个）。第二，**生成与滚动力学（Sec. 8, Fig. 6）**：式（6）解释了为何确定性动力学偏好 2 步采样、引导尺度 1 与学习率退火（降误差 46–56%）；潜帧奈奎斯特频率 $f_{\text{Ny}}=f_{\text{lat}}/2$ 决定激励跟踪上限；真值历史消除 **61–76%** 误差，干净重渲染几乎无效，且滚动步长如同数值积分器步长（短步长使阻尼增至 2–5 倍）。第三，**双摆与摇摆块（Sec. 9, Fig. 7）**：单个三系统 Wan 学会双摆耦合模态与摇摆块起翘/周期拉长（$\eta_2=0.72$），但暴露了对**瞬态碰撞**的漏学（VAE 保留 $\eta_3=1.03$，滚动仅 0.31）。

First, *a law needs a state, and natural period comes from pixels (Sec. 7, Fig. 5)*: on single-frame releases (45°/60°), only *Wan (1/6)* reproduces softening (3/4 seeds; $\hat{\zeta}=0.0053$ vs. $0.005$), while Hunyuan and Helios freeze at 60°. Under wrong numeric lengths (1.134 m), backbones infer compound-pendulum period from the image ($r=0.90\text{–}0.99$), track independent periods for $N=2,3$ objects ($r=0.92\text{–}0.96$), extrapolate to 0.70/1.76 m ($\le 6.3\%$ error), and transfer zero-shot to a real lamp photo. Two *from-scratch baselines* fit validation data better (0.46–0.56× error) yet collapse on single-frame large angles and merge 3 objects into 1. Second, *rollout mechanics (Sec. 8, Fig. 6)*: Eq. (6) justifies 2-step sampling, guidance scale 1, and LR annealing (46–56% error drop); $f_{\text{Ny}}=f_{\text{lat}}/2$ limits excitation bandwidth; oracle history removes *61–76%* of error whereas clean re-rendering barely helps; and shorter rollout strides amplify numerical damping 2–5×. Third, *extensions (Sec. 9, Fig. 7)*: one three-system Wan learns double-pendulum modes and rocking-block uplift/period growth ($\eta_2=0.72$), yet misses *brief impacts* (rollout $\eta_3=0.31$ vs. VAE $1.03$).

#### 05. 假设与局限 / Assumptions and Limitations *(Sec. 3–4, 8–10, pp. 3, 7–8)*

第一，数据限于正交侧视、纯黑背景、无透视畸变的低自由度平面刚体力学。第二，依赖精确 120 Hz 数值激励与隐藏物体的支座视频，且教师强制训练导致微小的 3–5% 潜帧相位滞后在长滚动中线性累积，瞬态碰撞事件训练信号不足。第三，研究以未见反事实与外推行为定义定律习得，尚未解剖 Transformer 内部权重与潜空间的神经实现机制。

First, the laboratory is restricted to orthographic black-background planar rigid-body mechanics. Second, conditioning relies on exact 120 Hz numeric streams and object-hidden support videos, and teacher-forcing training lets 3–5% latent-frame phase lags accumulate linearly while brief impacts remain under-weighted. Third, laws are probed behaviorally via counterfactuals and extrapolation rather than via internal circuit dissection.

#### 06. 延伸解读 / Research Commentary *(Synthesis & Research Connection)*

这是对「When Does a Relation Become a Representation?」与纯视觉像素预测（A01、A18、C11–C13、讨论 01 第 13 节）极具冲击力的实证基准：它证明仅凭流匹配像素预测（无物理损失），就能让仅占训练信号 0.74% 的三阶非线性动力学涌现为可外推、跨物体复用的物理定律；同时把「定律」「初态推断」与「跨窗状态传播」彻底拆开，揭示预训练视觉表征是打通单帧像素→物理状态的决定性桥梁，并为世界模型评测提供了超越 RMSE/LPIPS 的分阶力学探针范式。

This is a landmark empirical study for 'When Does a Relation Become a Representation?' and pure visual prediction (A01, A18, C11–C13, Discussion 01 Sec. 13): it shows that flow-matching alone crystallizes a third-order nonlinear law (0.74% training signal) into extrapolative, cross-object reusable dynamics, while cleanly separating *law*, *single-frame state estimation* (where pretrained vision backbones prove essential), and *cross-window state propagation* (where rollouts behave like numerical integrators).

</details>

---

### 一句话结论

本文构建地震受迫响应受控实验，仅用 flow-matching 损失微调 6 个视频生成骨干，按泰勒阶次分三层探测其习得动力学：6/6 学会线性共振、5/6 学会刚杆圆弧约束与仅占训练信号 0.74% 的非线性软化，但单帧初态估计与瞬态碰撞传播仍易失效。

### 这篇论文在回答什么问题

视频生成模型常被宣称是潜在的「物理世界模型」，但仅靠整体轨迹误差（RMSE）或视觉质量分数（LPIPS、VBench）无法回答一个根本问题：**没有物理损失、仅靠预测像素的视频模型，究竟是真的学会了物理控制方程，还是只是在视觉上模仿训练视频的运动样式？**

作者指出既有基准有两大盲区（pp. 1–2）：

1. **高阶定律被低阶主导信号淹没**：在真实激励下，小振幅线性运动占绝对主导，总误差很小也可能完全违背刚杆几何约束或高阶非线性动力学。
2. **三种力学能力被混为一谈**：一段视频「看起来不符合物理」，原因可能是（a）没学到控制定律，（b）没能从像素准确推断初始状态（位置、速度、固有周期），或（c）自回归跨窗口传播状态时失真。
### 核心想法与数学方法

#### 1. 受控受迫响应实验室与基准方程（Sec. 3, Eq. 1, pp. 2–3）

以受水平地震支座激励 $u(t)$（120 Hz）的刚性悬挂复摆为核心系统，其摆角 $\theta(t)$ 严格满足非线性二阶微分方程：

$$
\ddot{\theta} + 2\zeta\omega_n\dot{\theta} + \omega_n^2\sin\theta = -\frac{\ddot{u}}{L_d}\cos\theta
$$

其中 $\omega_n^2 = g/L_d$，阻尼比 $\zeta = 0.005$，等效摆长 $L_d = I_p/(md_c) = d_c + I_c/(md_c)$ 取决于整个刚体的质量分布；追踪点相对支座的水平与垂直位移为 $\tilde{x} = x - u = D\sin\theta$、$z = D(1-\cos\theta)$。由于线性冲激响应衰减时间 $1/(\zeta\omega_n) \approx 58\text{–}78\text{ s}$ 远超单个 2 s 生成窗口，每个窗口必须忠实继承上一窗口的运动状态。

#### 2. 统一双路视觉—数值条件接口与纯 Flow-Matching 微调（Sec. 4, Fig. 2, Eq. 2, p. 3）

将 6 个主流 I2V 骨干（**Wan2.2-I2V-A14B**、**HunyuanVideo-1.5**、**Helios-Base**、**Cosmos3-Nano**、**Kandinsky WM 1.0**、**SANA-Video 2.0**）接入同一接口：

- **视觉流**：输入历史帧 $H_w$ 以及隐藏物体后的支座运动视频 $S_w$（带掩码 $M_w$），标示激励作用点而不泄露物体运动；
- **数值流**：将每个潜帧内的 20 个 120 Hz 样本 $(u, \Delta u)$ 与长度 $(L_d, \ell)$ 经零初始化两层 MLP 映射为单个无空间索引 token，加到该潜帧所有 token 上。
- **训练目标**：冻结基础权重 $\Theta_0$，仅训练 rank-16 注意力 LoRA 与零初始化投影（共 37,248 步），仅使用前景/背景加权（0.7 / 0.3）的 flow-matching 损失，**无任何物理损失项**：
$$
\phi^* = \arg\min_\phi \mathbb{E}_{i,w,\sigma,\epsilon}\Big[L_{\text{fg/bg}}\big(v_{\Theta_0,\phi}(a), \epsilon - z_0\big)\Big]
$$

自回归滚动为 $6 \times 2\text{ s}$（步长 48 帧），采用 2 步 UniPC 采样、引导尺度 $\gamma = 1$。

#### 3. 按泰勒展开逐阶设计的三层动力学探针（Sec. 6, Table 2, Eqs. 3–5, pp. 4–5）

- **Tier 1** $O(\theta_0)$ **线性共振**：定义无量纲频率 $\Omega = f/f_n$，绝对位移传递率为
$$
H(\Omega) = 1 + \frac{D}{L_d}\frac{\Omega^2}{1 - \Omega^2 + 2i\zeta\Omega}
$$

检验模型是否复现 $\Omega \ll 1$ 跟随、$\Omega \approx 1$ 共振放大与 $\Omega > \sqrt{2}$ 高频隔离三个区段。

- **Tier 2** $O(\theta_0^2)$ **刚杆圆弧约束**：水平激励下，垂直上升完全来自刚杆圆弧几何：
$$
z = D - \sqrt{D^2 - \tilde{x}^2} \simeq \frac{\tilde{x}^2}{2D} = \frac{A^2}{4D}(1 + \cos 2\phi)
$$

用 $2f_n$ 频带相位差 $\mu$、二次相位耦合交叉双相干 $b \le 1$ 及相对圆弧偏离 $R_{\text{arc}}$（圆弧上为 0，不上升为 1）联合检验。

- **Tier 3** $O(\theta_0^3)$ **非线性软化**：因 $|\sin\theta| < |\theta|$，回复力随振幅软化，无阻尼周期随初始角 $\theta_0$ 拉长：
$$
T(\theta_0) = \frac{2T_n}{\pi}K\!\left(\sin\frac{\theta_0}{2}\right) = T_n\left(1 + \frac{\theta_0^2}{16} + \cdots\right), \quad \omega \simeq \omega_n\!\left(1 - \frac{\bar{z}}{4D}\right)
$$

从 $10^\circ$ 到 $60^\circ$ 周期拉长 **7.1%**。在无激励自由释放下，以 Lomb–Scargle 周期图估计周期比 $R_T = \hat{T}(\theta_0)/\hat{T}(10^\circ)$，定义软化复现度 $\eta = (R_T^{\text{gen}}-1)/(R_T^{\text{true}}-1)$（精确为 1，线性摆为 0）。

#### 4. 确定性动力学误差预算（Sec. 8, Eq. 6, p. 7）

记条件协方差为 $\Lambda$、$N$ 步采样引入的方差比例为 $\rho_N$、引导分支差为 $D_\gamma$、权重优化超额误差为 $E_\phi$，则均方潜误差近似分解为：

$$
\mathbb{E}\|\hat{z} - z_0\|^2 \simeq (1 + \rho_N)\operatorname{tr}\Lambda + (\gamma - 1)^2 D_\gamma^2 + E_\phi
$$

该式直接推出确定性视频动力学应采用**少采样步数**（2 步 UniPC 满足 $\rho_2 \le 1/4$）、**引导尺度** $\gamma = 1$ 与**学习率退火**（压低 $E_\phi$）。

### 实验设计与关键结果

#### 1. 数据与追踪精度（pp. 3–4）

5,206 段训练视频（91 条地震、15 栋建筑、8 种吊灯、$L_d \in [0.81, 1.51]\text{ m}$）；600 例测试（200 训练参考 + 400 未见，改变地震、建筑、外推长度 $0.70\text{–}1.76\text{ m}$ 或 5 种非灯具物体）。$224\times 160$ 正交视图每像素 20.4 mm，模板匹配 + ECC 追踪器在真值视频上均值误差 $< 1.7\text{ mm}$（不足 0.1 像素）。微调后 VBench-I2V 八维度配对自助检验排除所有 6 个骨干超过 2.88% 的画质退化。

#### 2. 六骨干总表与三层探测结果（Table 1, Fig. 3–4, pp. 4–5）

| 骨干 | 未见 $\text{RMSE}_x$ (mm) ↓ | $\text{RMSE}_z$ (mm) ↓ | 中位 $Q_x$ ↓ | LPIPS ↓ | Tier 1 | Tier 2 | Tier 3 (2s 历史) | Tier $3^*$ (单帧) |
|---|---|---|---|---|---|---|---|---|
| **Wan** | **18.7** | **5.65** | **0.232** | 0.0262 | ✓ | ✓ (0.21) | ✓ | **✓ (3/4 种子)** |
| Hunyuan | 22.3 | 6.86 | 0.262 | 0.0196 | ✓ | ✓ (0.31) | ✓ | × (60° 全静止) |
| Helios | 24.3 | 7.77 | 0.305 | 0.0249 | ✓ | ✓ (0.43) | ✓ | × (60° 全静止) |
| Cosmos | 24.9 | 7.04 | 0.294 | **0.0187** | ✓ | ✓ (0.37) | ✓ | × |
| Kandinsky | 25.7 | 9.18 | 0.319 | 0.0415 | ✓ | ✓ (0.45) | ✓ | × |
| SANA | 62.0 | 13.23 | 0.743 | 0.0369 | ✓ | × (0.64) | × (仅 45°) | × |

- **反事实激励编辑（63 分支）**：在 6 s 处减半/切换/骤停激励，Wan 准确跟随 **60/63** 条分支，其余四家 53–63，SANA 27（Fig. 3b–e）。
- **极微弱训练信号仍被学会**：按平方位移计，Tier 1/2/3 在 2 s 训练窗内的信号占比分别为 **100%、5.8%、0.74%**（Tier 3 几乎全集中在仅占 1.0% 的超 $45^\circ$ 窗口），却有 5/6 骨干给定 2 s 历史后在所有种子中复现软化（中位 $\eta \in [0.60, 1.32]$，16–20/20 次释放更贴近真值）。将历史换成「等周期线性摆」仅使 $\eta$ 下降 0.02–0.20 且 6 s 内消退，证明软化来自模型自身动力学而非复制历史周期。
#### 3. 状态估计、像素读周期与跨场景泛化（Sec. 7, Fig. 5, pp. 6–7）

- **单帧释放分化**：无历史从 $45^\circ/60^\circ$ 释放时，仅 Wan 复现软化（11–18/20 次贴近真值），且测得单帧阻尼比 $\hat{\zeta} = 0.0053$（真值 $0.005$，既不在输入也不在损失中！），而 Kandinsky、Helios、SANA 的摆动大多自发发散。
- **固有周期直接来自图像**：将数值流强行固定为错误长度 $1.134\text{ m}$（真实 $L_d \in [0.70, 1.76]\text{ m}$），各骨干拟合摆长仍与真值强相关（$r = 0.90\text{–}0.99$），且遵循复摆质量分布（回归斜率 $-0.03\text{–}0.02$，质点近似应为 1）；Wan 误差保持 38–39 mm，而用错误数值积分 ODE 误差飙升至 175–214 mm。
- **未见多物体与外推**：从未见过的多物体（$N=2,3$）在同一激励下各自按自身图像摆长独立摆动（Wan/Helios/Hunyuan $r=0.92\text{–}0.96$）；在 $0.70\text{ m}$ 与 $1.76\text{ m}$ 外推区间 Wan 中位误差 $\le 6.3\%$（距最近训练长度 14–17%）；零微调输入真实吊灯照片，Wan 拟合摆长 $1.44\text{–}1.63\text{ m}$ 吻合几何估计 $1.41\text{–}1.57\text{ m}$。
- **从零训练基线的惨败**：确定性潜预测器与从零训练的小 Wan 在验证集误差仅为 Wan 的 0.46–0.56 倍，且给定历史也能通过软化测试，但单帧 $45^\circ/60^\circ$ 释放无法保形、外推仅 14–18/36 成功（Wan 36/36），且将 3 物体坍缩为 1 个中央物体（Fig. 5e）。
#### 4. 生成与自回归滚动的力学诊断（Sec. 8–9, Fig. 6–7, pp. 7–8）

- **潜帧奈奎斯特极限**：支座相干度在 $< 0.6 f_{\text{Ny}}$ 保持 $\ge 0.96$，在 $> 1.25 f_{\text{Ny}}$ 跌至 $\le 0.15$（解释 8× 时间压缩的 SANA 单窗误差高 2.47 倍）。学习率退火在 4,000 步内将 4 个骨干误差压低 46–56%（Wan 从 25.8 mm 降至 18.7 mm）。
- **历史传递的是状态而非外观**：真值历史消除 **61–76%** 水平误差；冻结真值历史使误差暴增一个量级；延迟 2 帧的真值历史使 5 个骨干误差甚至超过自身滚动；将自身滚动重渲染为干净像素帧却几乎不降误差（Fig. 6c）。
- **滚动步长 = 数值积分步长**：缩短窗口步长（从 48 帧缩至 12 帧）使估计阻尼升高至多 2 倍（Wan）与 5 倍（三系统 Wan），而软化仍保持（Fig. 6d）。
- **双摆与摇摆块扩展**：同一三系统 Wan 在双摆上尖端误差 25.5 mm（固定杆 121.6 mm），复现双共振与反共振、双圆弧与软化；在摇摆块上复现起翘时机与半周期拉长（$\eta_2=0.72$），但暴露**瞬态碰撞失真**：真值经 VAE 保留碰撞角速度跌落 $\eta_3 = 1.03$，滚动仅达 **0.31**（即使给真值历史仍不足 0.5，Fig. 7b）。
### 假设与局限性

1. **理想化平面观测环境**：纯黑背景正交侧视、无透视畸变与复杂遮挡，且限定于低自由度平面确定性刚体动力学，距离开放世界 3D 非刚体与多体接触仍有距离。
2. **特权条件流与教师强制误差累积**：依赖精确 120 Hz 支座数值激励与隐藏物体的支座视频；训练仅喂真值历史（teacher forcing），导致每窗 3–5% 潜帧相位滞后线性累积，且瞬态非光滑碰撞缺乏专门的采样/损失加权（如 Diffusion Forcing / Self Forcing 尚未结合测试）。
3. **输入—输出行为探测**：论文以反事实与外推服从控制方程来界定「定律习得」（p. 2），尚未打开 Transformer 黑箱探究这些高阶动力学和质量分布感知在内部表征空间中的几何组织形式。
### 和我的研究有什么关系

- **对「When Does a Relation Become a Representation?」最锋利的正面证词**：仅凭像素/潜空间 flow-matching 预测损失（零物理损失），视频世界模型就将训练集中仅占 **0.74%** 平方位移的三阶非线性动力学关系（软化）与质量分布规律，压缩成了可外推、可跨未见物体（甚至真实照片）复用的内在物理表征！这直接反驳了「纯像素预测只能死记表象」的悲观论断（呼应 A01、A18 及讨论 01 第 13 节）。
- **将「关系/定律」「像素→状态表征」「状态传播」清晰三分**：从零训练的小模型证明了「在固定布局下拟合动力学关系」很容易，但唯有大规模预训练的视觉表征（Wan）才能把**像素→物理状态（初态 + 复摆等效摆长 + 多物体解耦）**泛化到未见姿态、多物体与真实照片。这为我们在研究中区分「关系算子的存在」与「承载该关系的状态表征是否可跨载体辨识」（联系 A24、B13、G06、G10）提供了绝佳范例。
- **世界模型评测方法论升级（联系 C11–C13, Vafa 2024/2025）**：Table 1 与 Sec. 9 反复证明，低误差可能掩盖失败的定律（如摇摆块给真值历史后总误差大降却仍漏掉碰撞），高误差也可能掩盖完好的定律（如去掉小残差适配器误差增 4.5 倍但三层定律全保）。未来我们在评测自监督视频/世界模型时，必须引入类似的**反事实干预 + 分阶探针 + 历史控制**三件套。
### 延伸思考

- **原论文结论**：无物理损失的 flow-matching 训练足以让多数视频骨干（5/6）学会线性共振、刚杆圆弧与仅占 0.74% 信号的非线性软化；单帧初态估计与未见场景外推强依赖预训练视频先验（仅 Wan 过单帧软化）；自回归滚动如同数值积分器，传递的是动力学状态，且当前框架对持续动力学（软化）远比对瞬态事件（碰撞）学得忠实。
- **我们的推测（非原论文直接证明）**：
  1. *为什么 0.74% 的微弱信号能被学出，而瞬态碰撞学不好？* 非线性软化在每个周期持续调制相位累积（经数个周期后相位漂移 $\theta_0^2\omega_n t/16$ 会转化为可观的像素级位置错位，放大了流匹配梯度）；而摇摆块碰撞只发生在单帧内，在 4× 时间压缩的潜空间里被平滑成一个孤立的瞬时跳变，梯度占比被时间降采样与均匀采样严重稀释。
  2. *与神经表征几何的结合*：若对 Wan 的中间层潜变量做线性探针或因果干预（类似 A24 与 D25），极有可能在其中定位出显式编码 $(L_d, \theta, \dot{\theta})$ 的低维因子化子空间——检验 Hunyuan 在 60° 单帧释放时「静止」究竟是该子空间读不出 $\theta=60^\circ$，还是读出了却把 $\dot{\theta}$ 误判为锁定态，将是极具价值的机理后续实验。
### 阅读指引

- **高效精读（15 分钟）**：Fig. 1（p. 1，全篇精华一图看懂）→ Table 1 & Sec. 6（pp. 4–5，三层探针与 0.74% 信号的震撼发现）→ Sec. 7 & Fig. 5（pp. 6–7，单帧分化、图像读周期、从零基线对比与真实照片迁移）→ Sec. 8–9 & Fig. 6–7（pp. 7–8，误差预算式 6、历史干预、步长阻尼与瞬态碰撞盲区）。
- **细节核验**：Eq. (1)–(6) 非常精炼，建议逐式核对，尤其是 Eq. (3)–(5) 的三阶泰勒展开构造与 Eq. (6) 的采样误差分解。
### 中英术语表

| 英文术语 | 中文译名 | 本文含义 |
|---|---|---|
| Forced response | 受迫响应 | 物理系统在外部非平稳激励（如地震支座摇晃）驱动下的动力学响应 |
| Dual visual–numeric conditioning | 双路视觉—数值条件控制 | 同时通过支座视频（提供空间位置）与 120 Hz 数值 token（提供高频激励）驱动视频骨干 |
| Flow-matching loss | 流匹配损失 | 本文唯一使用的视频生成训练目标（无任何物理方程残差项） |
| Linear resonance / Transmissibility $H(\Omega)$ | 线性共振 / 传递率 | Tier 1 $O(\theta_0)$ 探针，衡量输出绝对位移与支座激励的频域幅值比 |
| Arc constraint / Cross-bicoherence $b$ | 圆弧约束 / 交叉双相干 | Tier 2 $O(\theta_0^2)$ 探针，检验垂直上升是否在 $2f_n$ 与水平摆动二次相位锁定并贴合刚杆圆弧 |
| Nonlinear softening ($\eta$) | 非线性软化 | Tier 3 $O(\theta_0^3)$ 探针，大摆角下回复力软化导致的周期随振幅拉长现象 |
| Latent Nyquist frequency ($f_{\text{Ny}}$) | 潜帧奈奎斯特频率 | $f_{\text{lat}}/2$，决定视频模型单窗口能忠实跟踪的最高激励频率 |
| Oracle history / Teacher forcing | 真值历史 / 教师强制 | 训练或诊断时向当前窗口喂入真实历史帧而非模型自回归生成的历史帧 |
