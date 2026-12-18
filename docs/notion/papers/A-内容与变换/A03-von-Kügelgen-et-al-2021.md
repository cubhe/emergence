# A03｜von Kügelgen et al. 2021｜Self-Supervised Learning with Data Augmentations Provably Isolates Content from Style｜基于数据增强的自监督学习可证明地把内容与风格分离

> Notion 原页：https://www.notion.so/43851f3253a981748f41d05b82274aab

> 🧭 **作者与谱系**：Julius von Kügelgen（剑桥 / MPI Tübingen，现 ETH Zurich 教授）、Bernhard Schölkopf（MPI Tübingen 所长，因果机器学习权威）、Francesco Locatello（现 ISTA 教授）等。属「Tübingen 因果表征学习与可辨识性学派」。
> **学术脉络**：在 Locatello (2019) 证明纯无监督解耦一般不可辨识之后，开创了自监督“内容-风格块可辨识性”理论浪潮；随后原班核心作者在 Yao et al.（G04）中将其从双视图推广到任意多视图、部分可观测与因果相关潜变量。
>
> **引用数量**：471 次（OpenAlex，2026-12；原 24 篇中引用 Top 5 支柱文献）
>

**原文**：von Kügelgen, Sharma, Gresele, Brendel, Schölkopf, Besserve, Locatello, *Self-Supervised Learning with Data Augmentations Provably Isolates Content from Style*, NeurIPS 2021。[arXiv:2106.04619](https://arxiv.org/abs/2106.04619)

**形式**：中文解读 + 全文中英对照，PDF 共 17 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `A03-von-kugelgen-2021-content-style.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 仅靠数据增强能把内容与风格分开吗？</b></summary>

*Can augmentations alone isolate content from style?*

**问题与直觉 · Question**

据这份解读（定理4.4），设想同一只兔子的两张增强照片。颜色扰动改了色相，物体类别在两个视图间始终不变。若增强只改动部分风格隐变量，而内容严格不变，那么「对齐加最大熵」目标（InfoNCE渐近即为此形式）在全局最优处恢复出内容的可逆函数。隐变量之间还可以有统计或因果依赖。可逆并不保证线性可读。

The guide reports a sharp claim about contrastive learning (Theorem 4.4). Picture two augmented photos of one bunny. Color jitter changes its hue, yet the object class never changes between views. If augmentations alter only a subset of style latents while content stays fixed, an alignment-plus-entropy objective, which InfoNCE approximates asymptotically, recovers an invertible function of content at the global optimum. Latents may depend on each other statistically or causally. Invertibility alone does not promise a linear readout.

**方法 · Method**

增强被写成隐空间里的条件分布。隐变量z=(c,s)从pz抽取，经光滑可逆的渲染函数f得到x=f(z)。第二个视图保留内容c，先抽一个风格下标子集A，只让s_A按连续条件密度重抽。编码器g输出到(0,1)^nc，最小化E‖g(x)−g(x̃)‖²−H(g(x))，其中H为微分熵。对齐项排除对风格的依赖，熵项防止丢掉内容。

Augmentation is modeled in latent space. A latent z = (c, s) is drawn from pz and rendered by a smooth invertible f into x = f(z). The second view keeps content c, samples a subset A of style indices, and resamples only s_A with a continuous conditional density. The encoder g maps into (0,1)^nc and minimizes E‖g(x) − g(x̃)‖² − H(g(x)), where H is differential entropy. Alignment rules out style dependence, and the entropy term prevents discarding content.

**关键证据 · Evidence**

合成数据中nc=ns=5，f为3层MLP，编码器用InfoNCE训练。据解读，核岭回归读出的R²（解释方差比例，无单位）在四种生成过程下，内容依次为1.00、1.00、0.98、0.99。风格为0.07、0.06，块内统计依赖时升到0.37，风格因果依赖内容时为0.80。最后一种情形用线性回归读内容仍有0.98。

On synthetic data with nc = ns = 5, a 3-layer MLP as f, and an InfoNCE-trained encoder, the guide reports kernel ridge R² (a unitless fraction of variance explained) across four generative processes. Content R² was 1.00, 1.00, 0.98 and 0.99. Style R² was 0.07 and 0.06, then rose to 0.37 with within-block dependence and 0.80 when style causally depended on content. In that last case, a linear readout still gave content R² of 0.98.

**再看一步 · A second result**

在Causal3DIdent上，编码器为ResNet18，dim ĉ固定为8。只用颜色扰动时，三个色相的R²都不超过0.10，物体位置保留为0.61。大裁剪丢掉位置，背景色相保留为1.00。只有裁剪加颜色扰动时类别才能可靠读出（大裁剪0.97，小裁剪1.00），单用任一种只有0.14–0.42。作者解释为两种增强分别去掉不同因子，只剩类别不变。

In Causal3DIdent, the augmentation choice shapes what counts as content. With a ResNet18 encoder and dim ĉ fixed at 8, color jitter alone pushed three hue R² values to 0.10 or below while object position kept 0.61. Large crops discarded position but kept background hue at 1.00. Class became reliably readable only with crop plus color jitter, 0.97 for large and 1.00 for small crops, versus 0.14–0.42 with either alone. The authors explain that each augmentation removes different factors, leaving class invariant.

**结论边界 · Limits**

理论要求f为微分同胚、隐变量连续、nc已知，并在无限样本和全局最优下成立。条件(iii)要求每个风格维度以局部满支撑变化。作者承认图像级增强可能违反它。颜色扰动约引入3维颜色自由度，数据只有1维色相，图像被推出11维数据流形，网络可能学到捷径。风格R²升高也可能源于内容本可预测风格，而定理只保证可逆。

The theory assumes a diffeomorphic f, continuous latents, a known nc, infinite samples and a global optimum. Condition (iii) requires each style dimension to vary with locally full support. The authors concede that image-level augmentations may break this. Color jitter adds about 3 color degrees of freedom while the data have 1 hue dimension, pushing images off the 11-dimensional data manifold, so networks may learn shortcuts. Rising style R² could also reflect content predicting style, and the theorem promises only invertibility.

**实验设想 · Proposed test**

我们提议检验从ĉ读出的风格来自共享隐结构还是泄漏。在§5.1合成设定中，把决定风格均值依赖内容程度的系数B从零调到原值，固定dim ĉ=5、负样本数K和随机种子。对照是用真实c做核岭回归预测s的R²上限。指标是ĉ读风格的R²与该上限之差，以及读残差s−E[s|c]的R²。两者都近零，说明风格经内容推断而来。残差R²升高则表明风格泄漏进ĉ。

We test whether style readable from ĉ reflects shared structure or leakage. In the §5.1 synthetic setup, scale B, the content-to-style-mean coefficient, from zero to its original value, holding dim ĉ = 5, the negative-sample count K and seeds fixed. The control is kernel ridge R² predicting s from the true c. Metrics are the gap between ĉ's style R² and this ceiling, and R² on the residual s − E[s|c]. Near-zero values mean style is inferred via content. Rising residual R² means leakage.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/abs/2106.04619)

</details>

## 解读

### 一句话结论

如果每次数据增强只改动隐变量里的一部分（风格），而另一部分（内容）在两个视图之间严格不变，那么「对齐 + 最大熵」这类目标（渐近地就是 SimCLR 用的 InfoNCE）在全局最优处恢复出的表征，恰好是内容块的一个可逆函数，不含风格，也允许隐变量之间有任意统计和因果依赖（定理 4.4）。证据是严格的可辨识性证明，加上合成数据（内容 $R^2\approx1$）和一个自建 3D 渲染数据集上的实验；但实验也显示真实的图像级增强往往不满足理论假设，「什么是内容」完全由增强方式隐式决定。

### 这篇在回答什么问题

对比学习靠人工设计的增强（裁剪、颜色扰动、旋转）取得了很好的表现，但理论上不清楚它到底学到了什么。以往的非线性 ICA 和多视图解耦工作假设隐变量相互独立，并且要求每个因子都有机会在视图间改变，目标是把每个因子逐个分出来。作者认为这和增强的实际用法相反：增强的意图是保持语义不变，只扰动「无关」部分。于是问题变成：只给成对视图、不给标签，能否证明编码器恰好提取出不变的那一块，而且在隐变量互相依赖时仍然成立？

### 核心想法和方法

把增强写成隐空间里的条件分布，而不是像素层面的变换。生成过程为

$$
z=(c,s)\sim p_z,\quad x=f(z),\qquad \tilde z = (c,\tilde s),\quad \tilde x = f(\tilde z)
$$

其中 $c\in\mathbb{R}^{n_c}$ 是内容，$s\in\mathbb{R}^{n_s}$ 是风格，$f$ 是光滑可逆的渲染（混合）函数。增强时先按分布 $p_A$ 抽一个风格下标子集 $A$，只让 $s_A$ 按连续条件密度变化，其余风格和全部内容保持不变（假设 3.1、3.2）。$p_z$ 可以不分解，因果上允许 $c\to s$。从因果角度看，一个增强视图就是对风格做软干预后得到的反事实。

可辨识性目标放宽为「块可辨识」：学到的 $\hat c=g(x)_{1:n_c}$ 只要满足 $\hat c=h(c)$，且 $h$ 可逆即可，不要求逐维对上。

三个定理逐步贴近实践：生成式模型匹配似然（定理 4.2）；可逆编码器只做前 $n_c$ 维对齐（定理 4.3）；非可逆编码器 $g:\mathcal X\to(0,1)^{n_c}$ 最小化

$$
\mathcal L_{\text{AlignMaxEnt}}(g)=\mathbb E_{(x,\tilde x)}\big[\lVert g(x)-g(\tilde x)\rVert_2^2\big]-H\big(g(x)\big)
$$

（定理 4.4），其中 $H$ 是微分熵。证明分三步：(1) 用 Darmois 构造把 $c$ 映成均匀分布，说明全局最优可以达到，因此任何最优解都必须在视图间不变且输出均匀；(2) 反证：若 $h$ 依赖某个风格分量，由于该分量以正概率在一个开集内变化，不变性会在正测度集合上被破坏；(3) 把 $p_c$ 推成均匀分布的光滑映射必定可逆。关键假设是 (iii)：每个风格维度都以正概率属于某个变化子集，而且变化在局部满支撑。

### 关键结果

1. 合成数据（§5.1）：$n_c=n_s=5$，3 层 MLP 作 $f$，InfoNCE 训练。四种生成过程下内容的非线性 $R^2$ 为 1.00、1.00、0.98、0.99；风格从 0.07、0.06 升到 0.37（块内统计依赖）和 0.80（风格因果依赖内容）。附录表 5 用线性回归读内容，最后一行仍有 0.98。
2. 风格 $R^2$ 升高不是失败（附录 C.1）：依赖降低了有效维数，多余容量被拿去编码风格；当 $s$ 线性依赖 $c$ 时，从内容本来就能预测一部分风格。
3. Causal3DIdent（§5.2，表 1）：7 类物体，10 个连续隐变量加类别，带因果图。只用颜色扰动时，三个色相的 $R^2\le0.10$，被当成风格丢掉，物体位置保留（0.61）。大裁剪丢掉位置，背景色相保留（1.00）。只有「裁剪 + 颜色扰动」时类别才能可靠读出（大裁剪 0.97，小裁剪 1.00），单用任一种增强只有 0.14–0.42。
4. 图像级旋转同时改变物体旋转和位置，不等价于只改旋转隐变量（表 1）；隐空间变换各行的类别 $R^2$ 都是 1.00。
5. 维度消融（§5.3、附录图 10）：$\dim\hat c<n_c$ 时学到内容的低维混合；$\dim\hat c>n_c$ 时多出的维度会编码风格，因为这样能提高熵。
### 假设和局限

- 理论要求 $f$ 是微分同胚、隐变量连续、在全局最优和无限样本下成立。Causal3DIdent 有离散的类别变量，熵项也只能用有限负样本近似（合成实验 $K=6144$）。
- 假设 (iii) 要求风格变化在局部满支撑。作者在 §6 自己承认，图像级增强会以相关方式同时改变多个因子，还会把图像推出 11 维的数据流形（颜色扰动引入大约 3 维颜色自由度，而数据只有 1 维色相），这时网络会编码捷径。
- 结论只到「可逆函数」为止，不说内容以什么几何编码；线性可读出是实验观察（表 5），不是定理保证。
- 定理 4.3 和 4.4 写的是「条件 (i)–(iv)」，但定理 4.2 只列出 (i)–(iii)，应是笔误。
- 我认为最弱的一环在于内容维数 $n_c$ 要事先知道，而实验中固定 $\dim\hat c=8$。多余维度编码风格这一现象说明，实践中「块可辨识」很依赖维数选对。
### 和「SMT / 涌现」课题的关系

- **位移实验的直接理论对照。** 把「纹理」当内容、「位移」当风格（或反过来），本文告诉你：如果训练对只改位移，对齐加熵的目标就能证明式地把纹理块隔离出来，而且与位移无关。你想要的是反方向：位移编码能否跨纹理互换。本文只保证不变块可辨识，不保证变化块的结构。这正好划出你的互换下界需要补的那一半：需要额外的等变结构（例如 SMT 用二阶时间差分把变换拉直、线性化的思路，或 Memisevic 一类的关系模型），而不是只靠不变性。
- **规范自由度的精确表述。** 定义 4.1 把「可辨识」明确为「差一个可逆映射」。这和「splats 是测量」的商空间思路是对应的：真正可辨识的是商掉 $\mathrm{Diff}(\mathbb R^{n_c})$ 之后的东西，坐标本身不可辨识。可以借这个定义来写你的 3DGS 规范自由度论证。
- **measure 的候选。** 作者用核岭回归 $R^2$（非线性）和线性 $R^2$ 两档读出，正好对应你三个候选里的「线性可读出」及其非线性放宽，同时报告「应被丢弃的因子读不出」。这种双向打分（内容高、风格低）比单向线性探针更能说明分离，可以直接借到 Othello-GPT 的探针讨论里。
- **「增强隐式定义内容」**（§6）对你的光场设定是一个警示：在 5×5×5×5 玩具世界里，你选哪种扰动（视角平移、像素置换），就等于定义了什么是世界状态。
- 不同点：本文假设渲染 $f$ 可逆且非线性未知；你的 $I=\Phi(\theta)L$ 是已知线性投影，可辨识性条件会强得多，可以把本文当作最弱情形的下界参考。
### 可以动手的小实验

1. **内容/风格互换测试。** 生成 $c\sim\mathcal N(0,I_2)$ 作纹理参数，$s\in\mathbb R^2$ 作位移，用固定的随机 3 层 LeakyReLU MLP 混成 20 维观测。训练对只改 $s$，用 InfoNCE（负 L2 相似度）训练输出 2 维的编码器。测：(a) 核岭回归从 $\hat c$ 读 $c$ 和 $s$ 的 $R^2$；(b) 另训一个只改 $c$ 的模型得到 $\hat s$，检验同一位移在不同纹理下的 $\hat s$ 差异，即跨内容方差占总方差的比例。预期 (a) 给出约 1 和约 0；(b) 不受定理保证。如果 (b) 也接近 0，说明在因子独立时互换性是免费得到的；再加入 $s$ 依赖 $c$，看互换性何时破坏，可以和你推的下界对照。
2. **违反假设 (iii)。** 同样的设定，让两个风格维度总是按固定比例一起变（变化支撑落在一条直线上），观察内容 $R^2$ 是否下降、风格是否漏进 $\hat c$。若仍能分离，说明满支撑条件偏保守；若分离失败，则支持作者在 §6 对图像增强的解释。
### 阅读指引

先读 §3（假设 3.1、3.2 和图 1），再读定理 4.4 及其直觉段，然后看 §5.1 的嵌入表和表 1。§2 的综述熟悉对比学习的话可以跳过；定理 4.2 和 4.3 可以只看陈述。§6 的「理论与实践」一段值得细读。附录 A.1 第 2 步是全文唯一真正新的证明技巧；附录 C.1 解释了风格 $R^2$ 升高的原因；附录 D 有合成数据的完整生成参数（Wishart 协方差、条件数筛选），复现时需要。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| content / style | 内容 / 风格 | 视图间不变 / 可变的隐变量块 |
| block-identifiability | 块可辨识性 | 推断块是真块的可逆函数 |
| data augmentation | 数据增强 | 图像层面的随机变换 |
| latent transformation | 隐空间变换 | 直接改隐变量再渲染 |
| mixing function | 混合函数 | 隐变量到观测的映射 $f$ |
| diffeomorphism | 微分同胚 | 光滑可逆且逆光滑 |
| soft intervention | 软干预 | 改变生成机制 |
| counterfactual | 反事实 | 固定外生噪声后的干预结果 |
| contrastive learning | 对比学习 |  |
| alignment / uniformity | 对齐 / 均匀性 | InfoNCE 的两项 |
| entropy regularisation | 熵正则化 | 防止表征坍缩 |
| collapsed representation | 表征坍缩 | 退化的常数解 |
| Darmois construction | Darmois 构造 | 映到均匀分布的逐维 CDF |
| redundancy reduction | 冗余削减 | BarlowTwins 的去相关项 |
| kernel ridge regression | 核岭回归 | 非线性读出 |
| shortcut | 捷径 | 非预期线索 |
| independent subspace analysis | 独立子空间分析 | 恢复变量块 |

## 逐节解读

### §摘要与 §1 引言：为什么要换一个视角

作者从一个观察出发：视觉自监督学习主要靠联合嵌入，即让同一张图的两个增强视图在表征空间里靠近；而增强本身被设计成保留语义、扰动无关属性。这种做法在实践中很成功，但缺少理论解释。论文的切入点是把增强过程写成隐变量模型，然后问可辨识性：在什么条件下，学到的表征能证明式地对应到真实隐变量。

和以往非线性 ICA、多视图解耦工作相比，作者强调两点不同（图 1 是一个三节点示意：内容 $c$ 指向风格 $s$，两者共同生成原图 $x$；风格被改成 $\tilde s$ 后，用同一个 $f$ 生成增强图 $\tilde x$）：

- 不假设隐变量相互独立，允许统计依赖，也允许 $c\to s$ 的因果依赖；
- 不要求每个因子都会变，而是把隐空间切成两块：始终共享的内容，以及可变的风格。
贡献列了三条：三个可辨识性定理（定理 4.4 被说成是对 SimCLR 和 InfoNCE 有效性的理论解释）；合成数据验证；新数据集 Causal3DIdent 以及对常用增强的系统评估。脚注 1 指出自然视频里的隐变量确实存在依赖，这是放弃独立性假设的经验动机。

### §2 预备知识：对比学习与可辨识性

**联合嵌入式自监督学习。** 每个样本抽两次变换 $t,t'\sim p_t$，得到两个视图，再经编码器映到表征，并要求它们相似（余弦相似度或负 L2 距离）。只追求相似会坍缩到常数解。避免坍缩有两条路：对比学习用负样本把不同样本推开；正则化类方法（BYOL、SimSiam 的结构性正则，BarlowTwins 让互相关矩阵接近单位阵）不用负样本。

**InfoNCE（式 1）。** 可以理解为 $K$ 类逻辑回归，也是视图间互信息的下界。按 Wang & Isola 的分解，分子对应「对齐」，分母对应「均匀性」；$K\to\infty$ 时分母是表征熵的非参数估计。所以作者把 InfoNCE 读成「对齐 + 近似熵正则化」，这是后面把定理 4.4 连到 SimCLR 的桥梁。

**可辨识性。** 非线性 ICA 设 $x=f(z)$。在 i.i.d. 数据、没有额外假设时不可辨识（Hyvärinen & Pajunen 的负面结果）；引入辅助变量（时间戳、环境编号）使源条件独立后，可以借对比学习实现可辨识。最接近本文的是「第二视图」类工作：$\tilde z$ 是 $z$ 的逐元素扰动，或者与 $z$ 共享一个随机子集。它们都假设任何独立因子都可能变化，并想逐个恢复因子。作者指出，这个假设与增强「共享语义」的初衷不符。

### §3 问题设定：把增强搬到隐空间

**生成过程（式 2）。** $z\sim p_z$，$x=f(z)$。$z$ 取值于 $\mathbb R^n$ 中一个开的单连通集合；$f$ 光滑可逆，所以观测虽在高维 $\mathbb R^d$ 中，实际上只是一个 $n$ 维子流形（脚注 4）。

**以表征为中心的增强观。** 增强视图 $\tilde x=f(\tilde z)$ 用同一个渲染函数生成，只是输入换成修改后的 $\tilde z$。像素层面的变换分布 $p_t$ 由此诱导出隐空间条件分布 $p_{\tilde z|z}$。这一步是全文的建模关键：它把裁剪、调色这些操作统一成「对隐变量的局部修改」。这个对应在实践中是否成立，作者留到 §5 用数据检验。

**划分与两个假设。** $z=(c,s)$，前 $n_c$ 维是内容，后 $n_s$ 维是风格。

- 假设 3.1（内容不变）：$p_{\tilde z|z}(\tilde z|z)=\delta(\tilde c-c)\,p_{\tilde s|s}(\tilde s|s)$。
- 假设 3.2（风格变化）：先抽子集 $A\sim p_A$，只有 $s_A$ 按连续密度变化，补集 $A^c$ 中的风格保持原值。
这比「所有风格每次都变」宽松：颜色扰动不必影响位置，翻转不必影响颜色。生成增强视图的完整过程见式 (3)。边缘分布 $p_z$ 可以任意，不要求分解。

**因果解释。** 写成结构因果模型：$c:=f_c(u_c)$，$s:=f_s(c,u_s)$，外生噪声相互独立。增强对应对 $s$ 的软干预：把机制换成 $\tilde f_s(c,u_s,u_A)$，固定事实的外生噪声后得到反事实观测。于是一对视图就是「事实 + 风格反事实」。作者顺带区分了 ReLIC：后者也把增强看成对风格的干预，但假设内容与风格独立，也没有讨论可辨识性。

### §4 理论：内容块的可辨识性

**定义 4.1（块可辨识）。** 若 $\hat c=g(x)_{1:n_c}$ 与真内容之间存在可逆的 $h:\mathbb R^{n_c}\to\mathbb R^{n_c}$，使 $\hat c=h(c)$，就称 $g$ 块辨识了内容。意思是 $\hat c$ 含有全部内容信息，并且只含内容信息；它不要求逐维对应。这和独立子空间分析相近，但后者假设块之间独立，通常也不在多视图设定下讨论。

**定理 4.2（生成式）。** 条件：(i) $f$ 是微分同胚；(ii) $p_z$ 光滑且几乎处处为正；(iii) 每个风格分量都以正概率出现在某个变化子集里，条件密度光滑，并且在原值附近的一个开集上为正。若一个同结构的生成模型满足这些条件，并且精确匹配成对数据的似然，则 $\hat f^{-1}$ 块辨识内容。证明分两步。第一步：$h=g\circ f$ 光滑可逆，且前 $n_c$ 维在视图间几乎必然不变。第二步是本文新的技巧（脚注 8）：反证，若 $h$ 的内容部分依赖某个风格分量，由 (ii)(iii) 可找到一个正测度区域，使该分量在其中变化并改变输出，与不变性矛盾。作者自己指出，生成式建模难以扩展到高维图像，所以这个结果主要是理论上的起点，可能与 GroupVAE、AdaGVAE 一类方法相关。

**定理 4.3（可逆编码器）。** 若 $g$ 光滑可逆，只需最小化前 $n_c$ 维的平方对齐误差（式 4）。$f^{-1}$ 能把误差降到零，所以任何最小化者都满足同样的不变性，再套用第二步即可。这里可逆性的作用是防止坍缩。代价是需要流模型或其他强制可逆的结构，而 SimCLR、BYOL 等方法都不用可逆编码器。

**定理 4.4（非可逆编码器 + 最大熵）。** 这是最贴近实践的结果。$g$ 输出到 $(0,1)^{n_c}$，目标是对齐误差减去输出的微分熵（式 5）。证明分三步：

1. 用 Darmois 构造（逐维条件累积分布函数）得到 $d$，把 $c$ 映成均匀分布。$d\circ f^{-1}_{1:n_c}$ 的对齐项为零，熵在单位立方体上取到最大值，所以它是全局最优；任何其他最优解也必须既不变、又输出均匀分布。
2. 同定理 4.2 的第二步：输出不能依赖风格。
3. 一个把 $p_c$ 推成均匀分布的光滑映射必定可逆（借用 Zimmermann et al. 的结果）。
直觉：只依赖 $c$ 的函数天然满足对齐，而熵项奖励保留尽可能多的信息，所以最优解会保留全部内容、丢掉全部风格。

**与现有方法的联系。** InfoNCE 渐近地等于对齐加熵正则化，所以在本文假设下，SimCLR 会渐近地分离出增强从不改变的那部分。用 SimCLR 做 ImageNet 分类效果好，可以解释为在「裁剪 + 调色」下物体类别恰好是内容。BarlowTwins 只有正样本，加上去相关项；作者指出，定理 4.4 证明里构造的解，以及式 (5) 的任何其他最小化者，都能达到 BarlowTwins 目标的全局最优，但反过来不一定成立。

容易误解的地方：定理 4.3 和 4.4 的陈述写「条件 (i)–(iv)」，而定理 4.2 只列了三条，应为笔误。另外，三个定理都需要已知 $n_c$。

### §5 实验

#### §5.1 合成数据

设定：$n_c=n_s=5$；$c\sim\mathcal N(0,\Sigma_c)$，$s\mid c\sim\mathcal N(a+Bc,\Sigma_s)$；$f$ 是 3 层 LeakyReLU MLP，权重按条件数筛选以保证可逆。每个风格维度独立抛同一枚有偏硬币，决定是否变化；变化服从以原值为中心的高斯。编码器用 InfoNCE 训练，相似度取负 L2（附录 D：7 层 MLP，$K=6144$，30 万步）。评估用高斯核的核岭回归，从 $\hat c$ 预测真值 $c$ 和 $s$，报告 $R^2$。

结果是一个四行嵌入表，三个开关依次打开：变化概率从 1.0 降到 0.75、块内统计依赖、风格对内容的因果依赖。内容 $R^2$ 始终在 0.98–1.00；风格 $R^2$ 依次为 0.07、0.06、0.37、0.80。风格上升不说明分离失败，附录 C.1 给了两个原因：依赖降低了有效维数，于是 5 维中多出来的容量去编码了风格；在因果依赖下，$s$ 的均值是 $c$ 的线性函数，从完整的内容本来就能预测部分风格。附录表 5 改用线性回归，内容 $R^2$ 仍在 0.97–1.00。

#### §5.2 Causal3DIdent

**数据集。** 在 3DIdent（Blender 渲染的 $224\times224$ 图像，单一茶壶）的基础上加了 6 类物体（兔、龙、牛、犰狳、马、头像），并施加因果图（图 2 左；图 2 右是每类两张样例）。类别和环境变量（聚光灯位置、聚光灯色相、背景色相）独立采样；物体的位置、旋转和色相依赖类别和环境。例如兔子的色相以背景和灯光色相为中心，模拟野兔的保护色（附录 B 用三张表给出各依赖的具体函数）。

**设定。** 编码器为 ResNet18 加一层全连接，用 InfoNCE（余弦相似度）在两个增强视图上训练，$\dim\hat c$ 固定为 8（嵌入小图显示结果对 4–12 之间的取值大体不敏感）。增强包括裁剪缩放翻转（大裁剪面积占 0.8–1.0，小裁剪占 0.08–1.0）、颜色扰动、旋转 90°/180°/270°。对照组是隐空间变换：直接重采样指定的隐变量，再从数据集中找最近邻渲染。类别用线性逻辑回归读出，其他变量用核岭回归。

**表 1 的读法。** 行是生成视图的方式（DA 为增强，LT 为隐空间变换），列是类别、两类位置、三类色相、旋转。粗体表示 $R^2\ge0.5$（被当作内容保留），红色表示 $R^2<0.25$（被当作风格丢弃）。要点：

- 颜色扰动与「改色相」相似：三个色相的 $R^2$ 都不超过 0.10（物体 0.10、聚光灯 0.01、背景 0.01），物体位置保留（0.61）。
- 裁剪与「改位置」相似：位置被丢弃，背景色相保留（1.00）；大裁剪时物体色相也保留（0.87），小裁剪时连它也丢了。
- 图像级旋转不同于「改旋转」：它同时打乱旋转和位置。
- 隐空间变换的每一行，类别 $R^2$ 都是 1.00；增强中只有「裁剪 + 颜色扰动」能可靠读出类别（0.97 / 1.00），这与 SimCLR 在 ImageNet 上的消融结论一致。原因是两种增强分别丢掉了色相和位置/旋转，合起来只剩类别是不变的。
作者归纳为三点：很难设计只让特定因子不变的图像级增强；增强与对应的隐空间变换对各组变量的影响大体相似；分类效果好的增强组合会让除类别外的所有因子都变化。

#### §5.3 补充实验

- 合成数据上的维数消融（附录图 10，四个子图对应表中四种生成过程，横轴为 $\dim\hat c$ 从 1 到 9）：维数不足时学到内容的混合；维数过多时多出的维度编码风格。
- 把 SimCLR 换成 BarlowTwins，趋势基本相同（附录 C.2，另做了正则系数放大一个数量级的稳健性检查）。
- 在 MPI3D-real（超过 100 万张机械臂移动物体的真实照片，$64\times64$）上重复，趋势相近，但作者特别注明有保留：有监督的完整性检查表明，物体形状和大小即使看原图也读不准（附录表 13）。
### §6 讨论

**理论与实践的差距。** 只用一种增强时，类别本应是内容却读不出来，作者解释为网络学到了捷径。具体原因有三：图像级增强会把图像推出 11 维的数据流形，例如颜色扰动大约引入 3 维颜色变化，而数据只有 1 维色相；增强常以相关方式同时改多个因子，可能违反假设 (iii) 的局部满支撑；类别是离散变量，而理论假设隐变量连续。此外，理论只在无限样本和全局最优处成立，实际优化非凸，熵项也要用有限负样本近似。用两个增强视图通常比「原图 + 增强图」好，作者的解释是：两视图的风格差异是两个变化子集的并集，变化更充分；而定理对这种情形同样成立。

**超越熵正则。** BYOL、SimSiam 的结构性正则能否也解释为熵最大化，作者列为开放问题。

**增强隐式定义了内容。** 内容的定义就是「所有视图都不变的部分」，所以选什么增强就决定了内容与风格怎么划分。在医学影像等高风险领域要格外小心；对具体下游任务，风格变量可能和任务相关，丢掉它会损失预测性能；但如果下游任务任意、风格可能被对抗性地改变，作者引用前人结果说明只用内容是最优的。

**「什么」与「怎样」。** 本文回答表征里有什么信息，不回答信息如何编码。另一条研究线（Arora、Tosh、Lee 等人）研究线性读出的样本复杂度，但需要视图在给定任务时条件独立一类的假设，本文的设定不满足这些假设。

**结论。** 作者声称两个「首次」：隐变量任意依赖下的可辨识性结果；在连续真值因子上（而不仅是分类上）评估增强效果的实证研究。他们还强调，以往的可辨识性结果靠「变化」作学习信号，本文则同时利用「不变性」，去辨识视图间始终共享的部分。
