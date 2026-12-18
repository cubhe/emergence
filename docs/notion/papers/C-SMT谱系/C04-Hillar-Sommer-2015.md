# C04｜Hillar & Sommer 2015｜When Can Dictionary Learning Uniquely Recover Sparse Data from Subsamples?｜字典学习何时能从子采样数据中唯一地恢复稀疏数据？

> Notion 原页：https://www.notion.so/43851f3253a9811b9ee8e5b0e0907af3

> 🧭 **作者与谱系**：Christopher J. Hillar（数学家，MSRI / UC Berkeley Redwood Center）、Friedrich T. Sommer（UC Berkeley Redwood Center 教授，与 Olshausen 长期合作）。属「Redwood Center 稀疏编码数学基础线」。
> **学术脉络**：为稀疏字典学习（A01、C02、C03）补上严格可辨识性定理，证明无噪子采样下满足 spark 条件与支撑集覆盖时，字典解仅差置换与缩放——为“商空间坐标唯一性”与稀疏编码可恢复性提供基石。
>
> **引用数量**：52 次（OpenAlex，2026-12）
>

**原文**：Hillar & Sommer, *When can dictionary learning uniquely recover sparse data from subsamples?*, IEEE Transactions on Information Theory 61(11):6290–6297, 2015。[arXiv:1106.3616](https://arxiv.org/abs/1106.3616)

**形式**：中文解读 + 全文中英对照，PDF 共 15 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `C04-hillar-sommer-2015-dictionary-uniqueness.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 学到的稀疏码何时只差置换与缩放？</b></summary>

*When are learned sparse codes unique up to relabeling and scale?*

**问题与直觉 · Question**

设想一个下游脑区只收到上游稀疏码的随机压缩，并学习一个能重建所收信号的字典。它能否找回上游的码？据这份解读，Hillar 与 Sommer 用数学证明回答了这个问题。若生成矩阵 A 满足 spark 条件，且样本覆盖全部 k 元支撑集（非零元位置的集合），那么任何用 k-稀疏码精确重建数据的解，都与真实 A 和真码只差置换加逐列缩放。

Imagine a downstream brain area that receives only a random compression of a sparse upstream code and learns a dictionary that reconstructs its input. Can it recover the upstream code? According to this guide, Hillar and Sommer answer with a mathematical proof. Suppose the generating matrix A meets the spark condition and the samples cover every k-element support, meaning every set of nonzero positions. Then any exact k-sparse reconstruction matches the true A and true codes up to permutation and per-column scaling.

**方法 · Method**

由于 Aa = (AD⁻¹Pᵀ)(PDa)，唯一性只能在置换矩阵 P 与可逆对角矩阵 D 的意义下成立。spark 条件要求 A 的任意 2k 列线性无关。引理 1 指出，若 A 每 k 列张成的子空间都等于 B 某 k 列张成的子空间，就可以对只差一个下标的集合求交，逐步降低 k，直到单列一一对应。每个支撑上处于一般位置的样本会张满对应子空间，鸽巢原理则保证这种对应存在。

Because Aa = (AD⁻¹Pᵀ)(PDa), uniqueness can only hold up to a permutation matrix P and an invertible diagonal matrix D. The spark condition requires any 2k columns of A to be linearly independent. Lemma 1 says that if each span of k columns of A equals some span of k columns of B, intersecting spans of sets that differ by one index lowers k step by step until single columns match. Generic samples on each support fill its span, and pigeonhole counting guarantees the matching.

**关键证据 · Evidence**

最清楚的比较在样本数上。对固定且满足 spark 条件的 A，定理 2 在每个支撑集上抽 k+1 个样本，非零值取自 [0, 1] 均匀分布，共 N = (k+1)·C(m,k) 个样本，其中 C(m,k) 为支撑集个数。这样以概率 1 得到唯一编码。Aharon、Elad 与 Bruckstein 2006 需要同样多的样本，却还要求 B 满足 spark 条件，并对 bᵢ 另加四条假设。这表明，对所恢复的解只需更弱的假设就能保证可辨识性。

The clearest comparison concerns sample count. For a fixed A that meets the spark condition, Theorem 2 draws k+1 samples on each support, with nonzero values uniform on [0, 1]. That gives N = (k+1)·C(m,k) samples, where C(m,k) counts the supports, and uniqueness holds with probability 1. Aharon, Elad and Bruckstein (2006) needed as many samples but also required B to satisfy the spark condition, plus four further assumptions on bᵢ. This shows identifiability under weaker assumptions about the recovered solution.

**再看一步 · A second result**

图 1 取自作者此前的工作，用来说明理论。研究者用高斯随机矩阵 Φ 把 16×16 自然图像块压缩 2 倍，学到的字典列看上去像随机噪声。把推断出的码与未压缩的图像块做互相关后，又出现了熟悉的 Gabor 状感受野。这说明字典看起来毫无结构时，码仍可能携带原始空间的稀疏结构。不过互相关只是描述性的读出，无法说明下游是否真正使用了这些码。

Figure 1, taken from the authors' earlier work, illustrates the theory. The authors compressed sixteen-by-sixteen natural image patches twofold with a Gaussian random matrix Φ, and the learned dictionary columns looked like random noise. Cross-correlating the inferred codes with the uncompressed patches recovered familiar Gabor-like receptive fields. This shows that a dictionary can look structureless while the code still carries the sparse structure of the original space. The cross-correlation is only a descriptive readout, so it cannot show whether anything downstream uses these codes.

**结论边界 · Limits**

所有定理都要求 Aaᵢ = Bbᵢ 严格成立、码严格 k-稀疏且没有噪声，作者把含噪情形留作后续工作。样本必须覆盖全部支撑集，解读者估计 m = 256、k = 10 时支撑集数约为 10¹⁷ 量级。解读者还质疑随机支撑情形下的样本估算，并算出 T = 10、k = 1、β = 0.1、N = 200 时失败概率约为 0.60。此外，唯一性并不保证非凸的学习算法能找到这个解。

All theorems require Aaᵢ = Bbᵢ to hold exactly, with strictly k-sparse codes and no noise, and the authors leave the noisy case to future work. Samples must cover every support, and the guide's author estimates that m = 256 and k = 10 give on the order of 10¹⁷ supports. The guide also disputes the random-support sample estimate, computing a failure probability near 0.60 for T = 10, k = 1, β = 0.1 and N = 200. Uniqueness also does not guarantee that nonconvex learning finds that solution.

**实验设想 · Proposed test**

取 m = 10、k = 2，在 45 个支撑集上各抽 k+1 个样本，共 135 个。操纵的变量是高斯生成矩阵 A 的行数 n，从 3 增加到 6。n = 3 时任意四列必然线性相关，spark 条件不成立。各个 n 下的样本、算法与初始化完全相同。指标是经最佳置换与缩放匹配后的码相关。若相关在 n = 4 处跃升，支持 spark 条件驱动可辨识性。若重建精确而码不匹配，则提示优化失败或真正的非唯一解。

Fix m = 10 and k = 2, and draw k+1 samples on each of the 45 supports, giving 135 samples. The manipulated variable is the number of rows n of a Gaussian A, from 3 to 6. At n = 3 any four columns are dependent, so the spark condition fails. Samples, algorithm and initializations stay identical across n. The metric is code correlation after optimal permutation and scaling. A jump at n = 4 would favor spark-driven identifiability. Exact reconstruction with mismatched codes would indicate optimization failure or true non-uniqueness.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://arxiv.org/pdf/1106.3616v5)

</details>

## 解读

### 一句话结论

如果数据是由一个满足压缩感知 spark 条件的矩阵 $A$ 乘上 $k$-稀疏码生成的，而且样本足够多、覆盖了所有可能的支撑集，那么任何一个能用 $k$-稀疏码精确重建这些数据的字典学习解，都必然和真实的 $A$ 及真实的码只差一个置换加逐列缩放。这是严格的数学证明（定理 1–3），不是实验结论；但所需样本数随 $\binom{m}{k}$ 组合爆炸，只覆盖无噪声、精确重建的情形，也不涉及算法能否收敛。

### 这篇在回答什么问题

压缩感知回答的是：已知 $A$，能不能从低维测量 $y=Aa$ 恢复稀疏的 $a$。字典学习更难：$A$ 也不知道，只给一堆 $y$，要同时找出 $A$ 和所有 $a$。作者问两件事：需要多少样本，才能保证无论用什么稀疏约束算法，只要重建成功，学到的东西就是真实的那一个？隐表征可以过完备到什么程度仍然唯一？

动机来自神经科学。作者此前提出：一个脑区只有少数神经元向下游投射，等于对高维稀疏表征做了一次随机压缩 $\Phi$；如果下游只靠「把收到的压缩信号重建好」来做字典学习，它能不能找回上游的完整稀疏表征？本文给出这个设想的唯一性保证。

### 核心想法和方法

**生成模型与歧义。** 数据 $y_i = A a_i$，$A\in\mathbb{R}^{n\times m}$，$a_i$ 至多 $k$ 个非零元。置换矩阵 $P$ 和可逆对角矩阵 $D$ 总能给出另一组等价分解：

$$
A a = (A D^{-1} P^\top)(P D a)
$$

所以「唯一」只能指在置换和缩放意义下唯一（定义 1）。

**spark 条件。** 要求 $A$ 在 $k$-稀疏向量集合上是单射：$A a_1 = A a_2$ 且两者都是 $k$-稀疏，则 $a_1=a_2$。等价说法是 $A$ 的任意 $2k$ 列线性无关。当 $n \ge C k \log(m/k)$ 时，多种随机矩阵几乎必然满足它。

**问题 1 的形式化。** 若另有矩阵 $B$（不要求满足 spark 条件）和 $k$-稀疏的 $b_i$ 使 $A a_i = B b_i$ 对全部 $i$ 成立，能否推出

$$
A = B P D, \qquad b_i = P D a_i \quad (i=1,\dots,N)?
$$

**主引理（引理 1）。** 这是全文的发动机：如果存在一个从 $k$ 元下标集到 $k$ 元下标集的映射 $\pi$，使得对每个 $k$ 元集合 $S$，$A$ 的列 $A_S$ 张成的子空间都等于 $B_{\pi(S)}$ 张成的子空间，那么 $A=BPD$。证明对 $k$ 归纳：把两个只差一个元素的 $k$ 元集合对应的子空间求交，得到 $k-1$ 元集合之间的对应，一路降到 $k=1$，此时每列只能对应另一个字典的一列乘一个非零数。

**样本怎样逼出这些子空间。** 只要每个支撑集上有足够多「一般位置」的样本，它们就张满那个 $k$ 维子空间 $\mathrm{Span}\{A_S\}$。另一个分解 $B$ 也只能用 $k$-稀疏码，于是由鸽巢原理，某个 $B$ 的支撑 $S'$ 必须容纳至少 $k$ 个来自同一 $S$ 的样本，从而两个子空间相等，引理 1 生效。

### 关键结果

- **定理 1（确定性，第 I、II 节）**：存在 $N = k\binom{m}{k}^2$ 个 $k$-稀疏向量，与 $A$ 无关，对每个满足 spark 条件的 $A$ 都保证唯一稀疏编码。构造用范德蒙矩阵的列作为非零值，每个支撑集重复 $k\binom{m}{k}$ 次。
- **定理 2（第 III 节）**：先固定 $A$，每个支撑集上随机抽 $k+1$ 个样本（非零值独立取自 $[0,1]$ 均匀分布），共 $N=(k+1)\binom{m}{k}$，以概率 1 唯一。
- **定理 3（第 III 节）**：同样的随机样本，以概率 1 满足：除一个测度为零的代数集 $Z$ 外的所有 $A$ 都唯一。
- **支撑随机均匀抽取时（第 IV 节末）**：作者声称取 $N = \frac{k+1}{\beta}\binom{m}{k}$，失败概率约不超过 $\beta$。这一步只是渐近估算，而且我核算后认为推导有问题：按作者自己的计数式，$r$ 是 $T-1$ 个约为 $1+(k+1)/\alpha$ 的因子之积，失败概率应约为 $1-e^{-(k+1)T/\alpha}$，作者丢了一个因子 $T$（例如 $T=10,k=1,\beta=0.1,N=200$ 时按其公式精确算出的失败概率约 0.60）。若改用「每个样本独立均匀选支撑」的真实抽样，小规模模拟中这个 $N$ 又绰绰有余。所以这一条只能当量级参考（详见逐节讲解第 IV 节）。
- **推论 1（第 II 节）**：满足 spark 条件、且把每个 $k$-稀疏向量都映到 $k$-稀疏向量的方阵，只能是 $PD$。
- **与前人比较（第 I 节）**：Aharon、Elad、Bruckstein 2006 的定理 3 同样需要 $(k+1)\binom{m}{k}$ 个样本，但还要求 $B$ 满足 spark 条件、$b_i$ 满足四条额外假设；本文除了要求 $b_i$ 是 $k$-稀疏之外，去掉了对 $B$ 和 $b_i$ 的全部要求。确定性界也比作者 2011 年用拉姆齐理论得到的界大幅收紧（第 V 节）。
### 假设和局限

- **精确、无噪声。** 所有定理都要求 $A a_i = B b_i$ 严格成立，码严格 $k$-稀疏。作者在第 III 节末承认带噪声的版本留给后续工作。
- **样本要覆盖全部** $\binom{m}{k}$ **个支撑集。** 这是证明的结构性需要。$m=256$、$k=10$ 时 $\binom{m}{k}$ 约为 $10^{17}$ 量级，样本界在实践中没有意义（数量是我自己估算的）。作者自己也说实验中需要的数据少得多（第 V 节）。
- **只讲唯一性，不讲可达性。** 字典学习是非凸的，算法是否收敛到全局解不在本文范围内。
- **线性生成模型。** 没有平移、旋转等结构化变换；在卷积式字典里，平移后的原子高度相干，spark 条件对小 $n$ 未必成立（这是我的判断）。
- 图 1 来自作者以前的工作 [17]、[18]，海马 LFP 的应用来自 [19]；本文本身没有新实验。
### 和「SMT / 涌现」课题的关系

- **编码了什么、哪些是规范自由度（问题 1、5）。** 本文把稀疏编码的规范群说得非常干净：$PD$，即置换加逐列缩放。除此之外，码是可辨识的。这正是「去掉自由度后的商空间坐标」的一个最简单的严格例子。SMT 第一层就是稀疏编码，所以 SMT 里「稀疏码可以拿来比较」的前提，在理想条件下就是这篇保证的。
- **相机分解世界模型（问题 4）。** 把 $\Phi$ 看成相机算子、$\Psi$ 看成世界的稀疏字典，$A=\Phi\Psi$。定理说：只要 $\Phi\Psi$ 满足 spark 条件，从相机测量直接做字典学习就能找回世界的稀疏码；但学到的字典 $B=\Phi\Psi D^{-1}P^\top$ 看起来可能毫无结构（图 1a）。「字典看起来像随机噪声」不代表没学到东西——这是区分「测到的」和「推断的」的一个好例子。
- **不告诉你像素邻接（问题 3）。** 打乱像素等于取 $\Phi$ 为置换矩阵，它可逆且保持 spark 条件，所以码完全不变，只是字典的行被打乱。我认为：拓扑信息不在码里，而在字典的行之间；要恢复拓扑必须另外利用字典行（或像素之间）的统计，例如 Le Roux 等 2007 年从像素相关恢复二维拓扑的做法。本文本身不讨论这一点。
- **measure（问题 6）。** 本文没有提出度量，但由「在 $PD$ 意义下唯一」可以直接导出一个可操作的度量（我的建议）：把学到的码与真码（或两种相机下学到的码）做最佳置换匹配、去掉尺度后，看相关系数。这就是 ICA 可辨识性文献里常用的匹配平均相关。
- **位移实验（问题 2）。** 本文不分离 what 和 where。我认为它可以当反面基线：纯线性稀疏模型会把「同一纹理的不同位移」学成不同原子，位移码不能跨纹理复用。可以拿来和 Cadieu & Olshausen 2012 的双线性模型对照。
### 可以动手的小实验

1. **样本数与唯一性的相变。** 取 $m=10$、$k=2$、$n=6$，$A$ 为高斯随机矩阵，按定理 2 每个支撑集抽 3 个样本（共 135 个），再分别做 $N$ 从 20 到 300 的均匀随机抽样版本。用任意字典学习算法（交替 OMP + 最小二乘即可）多次随机初始化。测量：重建误差、字典列与真字典列在最佳匹配后的最小绝对余弦、码的匹配相关。预期：$N$ 远小于 135 时已经大多成功（作者说实验需求更少）；若出现重建误差接近零但字典不匹配的情况，就说明找到了真正的非唯一解，检查此时样本是否没覆盖某些支撑集。
2. **不同相机下码的一致性。** 在 5×5×5×5 的玩具光场里，用少量稀疏原子生成光场 $L=\Psi a$；分别用两种相机 $\Phi_1$（只取中心视角）和 $\Phi_2$（随机投影，$n\approx 100$）测量，各自做字典学习。测量：两组码在置换和缩放匹配后的相关；用码与完整光场做互相关能否找回 $\Psi$。预期：$\Phi_2$ 下码与真码高度一致、字典看起来随机；$\Phi_1$ 若丢掉了区分某些原子的视差信息，$\Phi_1\Psi$ 会违反 spark 条件，对应原子会被合并——这直接告诉你「哪些世界状态被这台相机测到」。
### 阅读指引

先读第 I 节（问题设定、式 (2)–(7)、表 I、图 1），再读第 II 节开头 $k=1$ 的例子和引理 1 的陈述，然后看定理 1 的证明（只有一段）。第 III 节读定理陈述和那个 $g(A,a)=A-a$ 的小例子，它解释了「对所有 $A$」与「几乎所有 $A$」的区别。第 IV 节的多项式论证和样本数估算可以略读。第 V 节讨论很短，值得读完，尤其是神经科学和海马 LFP 的应用。附录是引理 1 的归纳证明，末尾的例 1（$n=m=3$、$k=2$）很好地演示了证明过程，想理解引理 1 的话看这个例子就够了。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| sparse dictionary learning (SDL) | 稀疏字典学习 | 同时学字典和稀疏码 |
| generation matrix | 生成矩阵 | 真实的 $A=\Phi\Psi$ |
| k-sparse | $k$-稀疏 | 至多 $k$ 个非零元 |
| support set | 支撑集 | 非零元的下标集合 |
| unique sparse coding | 唯一稀疏编码 | 置换和缩放意义下唯一 |
| spark condition | spark 条件 | 任意 $2k$ 列线性无关 |
| compressed sensing | 压缩感知 | 已知 $A$ 恢复稀疏码 |
| compression matrix | 压缩矩阵 | $\Phi$ |
| permutation matrix | 置换矩阵 | $P$ |
| invertible diagonal matrix | 可逆对角矩阵 | $D$ |
| general linear position | 一般线性位置 | 任意 $k$ 个向量线性无关 |
| pigeonhole principle | 鸽巢原理 | 定理 1 的关键步骤 |
| algebraic set | 代数集 | 多项式方程组的零点集 |
| Lebesgue measure zero | 勒贝格测度为零 | 「几乎所有」的例外集 |
| restricted isometry property | 限制等距性质 | 比 spark 更强的条件 |
| overcomplete | 过完备 | $m>n$ |
| efficient coding | 高效编码 | 冗余削减理论 |
| local field potential | 局部场电位 | 海马电极的混合信号 |

## 逐节解读

### §I 引言：从压缩感知到字典学习的唯一性

**这一节做了什么。** 作者先介绍稀疏编码的基本框架：编码步骤从数据 $y$ 得到稀疏码 $b=f(y)$，重建步骤用 $\hat y = Bb$ 还原（式 (1)）。如果重建误差为零，就认为 $b$ 和 $B$ 抓住了数据的结构。随后假设数据确实由 $y=Aa$ 生成（式 (2)），$A$ 是 $n\times m$ 矩阵，$a$ 是稀疏的。核心问题是：要多少数据，自监督学习才能唯一地找回 $A$ 和 $a$；以及 $m$ 可以比 $n$ 大多少。

**和压缩感知的关系。** 压缩感知里 $x=\Psi a$，测量为 $y=\Phi x$，于是 $A=\Phi\Psi$（式 (3)）。只要测量维数满足 $n\ge Ck\log(m/k)$（式 (4)），就能从 $y$ 恢复 $a$。保证这一点的典型条件是 spark 条件（式 (5)）：两个 $k$-稀疏向量被 $A$ 映到同一点，则它们相等。作者指出，这相当于用「任意 $2k$ 列之间足够不相干」代替了方阵的可逆性，而且即使在式 (4) 接近取等号的临界区，许多随机矩阵族也以很高概率满足它。

**为什么只能「在对称性下唯一」。** 对任意置换 $P$ 和可逆对角 $D$，把 $A$ 换成 $AD^{-1}P^\top$、把 $a$ 换成 $PDa$，乘积不变。所以定义 1 把「唯一稀疏编码」定义为：任何其他 $k$-稀疏分解都与原分解只差统一的置换和缩放。问题 1 由此提出：若 $Aa_i = Bb_i$（式 (6)），何时能推出 $A=BPD$ 且 $b_i=PDa_i$（式 (7)）。注意 $B$ 不需要满足 spark 条件，这是本文比前人强的地方。

**表 I 怎么看。** 左列是样本的产生方式（确定性构造、给定 $A$ 后每个支撑集随机抽 $k+1$ 个、给定 $A$ 后均匀随机抽支撑、以及两种与 $A$ 无关的随机版本），右列是对应的充分样本数：确定性为 $k\binom{m}{k}^2$；每支撑集抽 $k+1$ 个为 $(k+1)\binom{m}{k}$，以概率 1 成立；完全随机抽支撑为 $\frac{k+1}{\beta}\binom{m}{k}$，以概率 $1-\beta$ 成立。表注说明「随机抽取」指非零值独立取自 $[0,1]$ 均匀分布。

**图 1 怎么看。** 两幅子图都来自作者以前的工作 [17]、[18]。左图是在 2 倍压缩空间里（16×16 自然图像块乘一个高斯随机矩阵 $\Phi$）学到的字典列，看上去就是随机噪声。右图是把压缩后推断出的码与原始、未压缩的图像块做互相关，结果重新出现了熟悉的 Gabor 状感受野。含义：压缩空间里的字典不可解释，但码本身就是原始空间的稀疏码，只差置换和缩放。

**与前人的比较。** 最一般的已有结果是 Aharon、Elad、Bruckstein 2006 的定理 3，用奇异值分解论证，样本数也是 $(k+1)\binom{m}{k}$，但额外要求 $B$ 满足 spark 条件，并要求 $b_i$ 支撑恰好为 $k$、每个支撑至少 $k+1$ 个、同支撑的 $k+1$ 个张成 $k$ 维、不同支撑的张成 $k+1$ 维（脚注 3）。本文声称在对恢复出的码和字典的假设上做到最弱，但样本数仍有改进空间。

### §II 确定性唯一性定理

$k=1$ **的热身。** 取 $a_i=e_i$（标准基），共 $m$ 个样本。另一种 1-稀疏分解意味着 $Ae_i = c_i B e_{\pi(i)}$（式 (8)）。$c_i$ 不能为零，否则 $A$ 有零列，违反 spark 条件；$\pi$ 必须单射，否则 $A$ 的两列成比例，同样违反 spark 条件。于是 $\pi$ 是置换，把 $c_i$ 排成对角阵 $D$、把 $e_{\pi(i)}$ 排成 $P$（式 (9)），即得 $A=BPD$。再由 spark 条件，$b_i = PDa_i$ 自动成立——这一步对一般 $k$ 也适用：只要证出 $A=BPD$，码的恢复是免费的。

**引理 1（主引理）。** 设 $A$ 满足 spark 条件，$\pi$ 把每个 $k$ 元下标集映到某个 $k$ 元下标集，且

$$
\mathrm{Span}\{A_S\} = \mathrm{Span}\{B_{\pi(S)}\}\quad \text{对所有 } S\in\tbinom{[m]}{k} \qquad (10)
$$

则 $A=BPD$，并且 $B$ 也满足 spark 条件。难点在于：$k>1$ 时，子空间对应关系不直接给出列对应关系，需要组合论证（证明放在附录）。

**定理 1 的证明思路。** 第一步，造出 $N = k\binom{m}{k}^2$ 个处于一般线性位置的 $\mathbb{R}^k$ 向量：取互不相同的数 $\alpha_1,\dots,\alpha_N$，矩阵 $V$ 的第 $(i,j)$ 元为 $\alpha_j^{\,i}$，任意 $k$ 列组成的子式是（带列缩放的）范德蒙行列式，非零。〔我认为：由于指数从 1 而不是 0 开始，这个子式等于范德蒙行列式再乘上所选 $\alpha_j$ 之积，所以还需要各 $\alpha_j\ne0$；原文只写「互不相同」，这是一个小疏漏，不影响结论。〕第二步，把这些向量依次填到各个支撑集上，使每个支撑集分到 $k\binom{m}{k}$ 个样本。第三步，同支撑集的任意 $k$ 个样本经过 $A$ 后张满 $\mathrm{Span}\{A_S\}$。第四步，在另一分解里，同一个 $S$ 的 $k\binom{m}{k}$ 个样本被分配到最多 $\binom{m}{k}$ 个 $B$ 的支撑上，按鸽巢原理至少 $k$ 个落在同一个 $S'$ 上，因此 $\mathrm{Span}\{A_S\}\subseteq\mathrm{Span}\{B_{S'}\}$；后者至多 $k$ 维，所以相等。最后用引理 1。

要点：样本只依赖 $m$、$k$，与 $A$ 无关，对每一个满足 spark 条件的 $A$ 都成立。

**推论 1。** 作者顺手解了自己在《美国数学月刊》出的一道题：满足 spark 条件、且把所有 $k$-稀疏向量映为 $k$-稀疏向量的 $n\times n$ 矩阵，必为 $PD$。证明就是令 $B=I$、$b_i=Aa_i$，套用定理 1。

### §III 概率版本的定理陈述

**定义 2（随机抽取）。** 给定支撑集时，$k$ 个非零值独立取自 $[0,1]$ 均匀分布；不给定时，先在 $T=\binom{m}{k}$ 个支撑集中均匀选一个。

**定理 2。** 固定满足 spark 条件的 $A$。每个支撑集随机抽 $k+1$ 个样本，则以概率 1 得到唯一稀疏编码。样本数从 $k\binom{m}{k}^2$ 降到 $(k+1)\binom{m}{k}$。

**推论 2。** 若 $m,n,k$ 满足式 (4)，随机 $A$ 以概率 1 满足 spark 条件，再用定理 2 即得唯一性。这部分回答了引言里「能过完备到什么程度」的问题：量级上由压缩感知的 $n\gtrsim k\log(m/k)$ 决定。

**定理 3 与推论 3。** 先抽样本、后看 $A$：以概率 1，抽出的样本使得除一个测度为零的代数集 $Z$ 外的一切 $A$ 都给出唯一编码。脚注 5 说明 spark 条件本身就由多项式定义，所以 $Z$ 可以把它吸收进去。

**一个容易误解的地方。** 定理 2、3 不能推出定理 1。作者用 $g(A,a)=A-a$（$A,a\in[0,1]$）说明：(i)「存在一个 $a$ 对所有 $A$ 都有 $g\ne 0$」是假的；(ii)「固定 $A$，随机 $a$ 几乎必然 $g\ne0$」是真的；(iii)「随机 $a$ 几乎必然对几乎所有 $A$ 有 $g\ne0$」也是真的。定理 2、3 分别对应 (ii)、(iii)，定理 1 是 (i) 型的强结论，在这个问题上恰好成立，这并不平凡。

**关于噪声。** 作者提到前人实验 [16]、[18] 显示带测量误差时字典学习仍能成功，因此推测噪声版本的定理成立，但本文没有证明。

### §IV 概率定理的证明

**代数视角。** 把 $A$ 的 $nm$ 个元素和每个样本的 $k$ 个非零值都当作未定元，样本集写成式 (11)、(12)：每个支撑集 $S$ 上有 $k+1$ 个向量 $a_{S,\ell}$。思路沿用 Aharon 等人：用足够多的「一般」向量覆盖每个由 $k$ 列张成的子空间。

**命题 1。** 非零多项式的零点集测度为零（对实解析函数也成立），可对变量个数归纳并用 Fubini 定理证明。这意味着要证「几乎必然非零」，只需找出一个让多项式非零的取值。

**引理 2。** 任取 $k$ 个样本排成矩阵 $M$，令 $g$ 为其所有 $k\times k$ 子式的平方和；$g\ne0$ 当且仅当这 $k$ 列线性无关。取值使 $M$ 恰好是 $A$ 的 $k$ 个不同列，即可让 $g\ne0$。所以以概率 1，任意 $k$ 个样本线性无关。

**引理 3。** 类似地用 $(k+1)\times(k+1)$ 子式平方和 $h$：若 $k+1$ 个样本的支撑并集超过 $k$ 个下标，则能让 $h\ne0$。所以以概率 1，$k+1$ 个样本线性相关只可能发生在它们支撑完全相同时。

**定理 2 的证明。** 对每个 $S$，记 $J(S)$ 为另一分解中支撑包含于 $S$ 的样本下标。这些样本至多张成 $k$ 维，结合引理 3，$|J(S)|$ 要么不超过 $k$，要么这些样本在原分解里同支撑，而每个支撑只有 $k+1$ 个样本。总数 $(k+1)\binom{m}{k}$ 正好用完，于是每个 $|J(S)|=k+1$，由此得到支撑集之间的双射，满足式 (10)，套用引理 1。〔原文此处总数写成 $\binom{n}{k}$，按上下文应为 $\binom{m}{k}$，疑为笔误。〕

**定理 3 的证明。** 同样的多项式 $g$、$h$ 看作 $A$ 的多项式：对几乎所有样本取值，它们不是零多项式，于是对几乎所有 $A$ 非零。

**随机支撑时需要多少样本。** 作者用隔板法数 $N$ 个样本在 $T$ 个支撑集上的分配方式，求「每个支撑集至少 $k+1$ 个」的比例，失败概率记作 $q=1-1/r$，其中

$$
r=\prod_{i=1}^{T-1}\Bigl(1+\frac{k+1}{\alpha-k-i/T}\Bigr),\qquad N=\alpha T.
$$

作者把乘积展开到一阶，再用积分估计求和，得出 $q\approx (k+1)/\alpha$，从而 $N\ge \frac{k+1}{\beta}T$ 时失败概率约不超过 $\beta$。

我认为这段推导有两个问题。第一，乘积有 $T-1$ 个因子，每个约为 $1+(k+1)/\alpha$，所以 $r\approx e^{(k+1)T/\alpha}$，$q\approx 1-e^{-(k+1)T/\alpha}$；作者在用积分近似求和时漏掉了一个因子 $T$（和式约等于 $T$ 乘以积分），一阶展开的余项也与 $T$ 有关。我按原文的计数式精确计算：$T=10$、$k=1$、$\beta=0.1$、$N=200$ 时 $q\approx0.60$；$T=45$、$k=2$、$\beta=0.1$、$N=1350$ 时 $q\approx0.99$，都远大于 $\beta$。第二，隔板计数把所有分配方式当作等可能，这和「每个样本独立均匀选支撑」的多项分布不同。在多项分布下，同样这几组 $N$ 的蒙特卡洛模拟中失败率为 0，说明真实情形下作者的 $N$ 在小规模时绰绰有余；但当 $k$ 很小而 $T$ 极大时，按集卡问题的经验，需要的样本数应带一个 $\log T$ 量级的因子，$\frac{k+1}{\beta}T$ 并不总是够。结论：这一段只能当量级参考，不是可靠的界。

**推论 2、3 的证明梗概。** 压缩感知理论保证满足式 (4) 时存在 RIP 矩阵，由此可构造一个在一般矩阵上不恒为零、且恰在 spark 条件失败时为零的多项式，于是几乎所有 $A$ 满足 spark 条件。

### §V 讨论

**界的层级。** 对所有 $A$ 的确定性保证（定理 1）比对固定 $A$（定理 2）或几乎所有 $A$（定理 3）的概率保证需要更多样本。确定性界比作者 2011 年用拉姆齐理论得到的界大幅收紧。

**开放问题。** 一是界还能收紧多少：在中等压缩下，实验所需数据比这里的估计少。二是收敛：字典学习通常非凸，本文只保证「若重建成功则唯一」，并不保证算法能找到那个解。

**数学方法上的评论。** 用随机性构造难以显式构造的组合对象，是 Szele 和 Erdős 开创的概率方法；作者把定理 1 的确定性构造与确定性构造最优 RIP 矩阵这一未解难题相类比。

**对应用的含义。** 过完备的可行范围由推论 2、3 给出。另一个提醒是：字典看不出明显结构，不能说明学习失败。在压缩情形下，学到的 $B = \Phi\Psi D^{-1}P^\top$ 可能看似随机，但码是正确的（图 1）。作者还推测，先用随机矩阵压缩再做字典学习可以减少参数、加快训练。

**对神经科学的含义。** 一个脑区里向外投射的神经元只占少数，形成信息瓶颈。若上游放电是稀疏向量 $a$，投射是线性压缩 $\Phi$，下游通过突触学习做过完备字典学习，那么只要它把收到的压缩信号重建好，就必然找回上游的稀疏表征。与经典高效编码的区别在于学习目标：经典理论重建感觉信号本身，这里只重建本地可得的压缩信号；不压缩时两者一致。

**数据分析应用。** 海马里相邻细胞并不编码相邻位置，所以局部场电位看起来没有位置选择性。作者引用 Agarwal 等 2014 的工作：对大鼠海马多电极 LFP 做字典学习，提取出的稀疏成分具有位置选择性，铺满整个环境并能精确定位动物。唯一性保证的意义在于：这些成分反映的是数据本身的结构，而不是某个特定算法的偶然产物。

### 附录 引理 1 的证明

**两个辅助事实（引理 4）。** 若矩阵 $M$ 任意 $\ell+1$ 列线性无关，则两个 $\ell$ 元下标集张成同一子空间时必相等（式 (13)）。若 $M$ 满足 spark 条件，则两个 $k$ 元集合交集对应的子空间等于各自子空间的交（式 (14)）。

**归纳步骤。** 对 $k$ 归纳。先由式 (13) 得 $\pi$ 单射、从而双射，进而 $B$ 的任意 $k$ 列线性无关。然后为每个 $(k-1)$ 元集合 $S$ 构造对应：取两个 $k$ 元集合 $S\cup\{r\}$ 与 $S\cup\{s\}$（这里用到 $k<m$），记 $\alpha=\pi^{-1}$，把它们在 $\alpha$ 下的像求交。式 (16) 左边 $\mathrm{Span}\{B_S,B_r\}\cap\mathrm{Span}\{B_S,B_s\}$ 至少 $k-1$ 维，而两个像不同，所以交集恰有 $k-1$ 个元素，得到映射 $\gamma$ 使 $\mathrm{Span}\{B_S\}=\mathrm{Span}\{A_{\gamma(S)}\}$。再用式 (13) 证 $\gamma$ 单射，于是 $\tau=\gamma^{-1}$ 满足 $k-1$ 情形的假设，归纳到 $k=1$ 即完成。

**例 1。** $n=m=3$、$k=2$：$\pi$ 把 $\{1,2\}\mapsto\{2,3\}$，$\{1,3\}\mapsto\{1,2\}$，$\{2,3\}\mapsto\{1,3\}$。按证明求交得 $\gamma(\{1\})=\{3\}$、$\gamma(\{2\})=\{1\}$、$\gamma(\{3\})=\{2\}$，对应的置换是 $1\to2\to3\to1$ 的轮换。作者还猜测引理 1 可推广到拟阵，未给出。
