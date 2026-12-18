# D03｜Shai et al. 2024｜Transformers Represent Belief State Geometry in Their Residual Stream｜Transformer 在残差流中表征信念状态几何

> Notion 原页：https://www.notion.so/43851f3253a981658494d774a30fd44a

> 🧭 **作者与谱系**：Adam S. Shai（Simplex / PIBBSS）、Sarah Marzen（Pitzer College，Crutchfield 合作者/前博士生）、Lucas Teixeira、Alexander Gietelink Oldenziel（UCL）、Paul M. Riechers（UC Davis 物理博士，Crutchfield 门生）。属「计算力学 → 大模型机制可解释性学派」。
> **学术脉络**：直接把 Shalizi & Crutchfield（G01）的计算力学与 ε-机理论搬进 Transformer 残差流，证明仅凭 next-token 预测即可在线性子空间涌现分形信念状态几何；与 Vafa et al.（D01、D02）构成对大模型内部世界结构的互补检验。
>
> **引用数量**：131 次（OpenAlex，2026-12）
>

**原文**：Shai, Marzen, Teixeira, Oldenziel, Riechers, *Transformers Represent Belief State Geometry in their Residual Stream*, NeurIPS 2024。[arXiv:2405.15943](https://arxiv.org/abs/2405.15943)

**形式**：中文解读 + 全文中英对照，PDF 共 14 页（基于本地原刊 PDF 整理，供个人研究阅读；全文左英右中逐段对照在 PDF 里，本页保留深度解读与逐节讲解）。

> 📎 *pdf: `D03-shai-2024-belief-state-geometry.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 下一个词元预测会学到隐藏信念吗？</b></summary>

*Does next-token training plant hidden beliefs in a transformer?*

**问题与直觉 · Question**

据这份中文解读，Shai 等人用已知隐马尔可夫模型（HMM）生成的序列训练小型 transformer。他们报告，用一个仿射映射就能从残差流读出最优观察者的信念状态，也就是对隐状态的后验分布。设想一个依次输出0、1和随机比特的循环过程。只看到一段序列时，你对现在处在哪一步只有分级的猜测，这些猜测在单纯形里的排布就是要检验的几何。

According to this Chinese guide to Shai et al., small transformers were trained on sequences from known hidden Markov models (HMMs). The authors report that an affine map reads the optimal observer's belief state, meaning the posterior over hidden states, out of the residual stream. Picture a cycle that emits 0, 1, then a random bit. After seeing a short stretch of it, you hold only a graded guess about where you are. The arrangement of those guesses in a simplex is the geometry under test.

**方法 · Method**

每个词元 x 对应一个矩阵 T(x)，其元素是从状态 si 发出 x 并转到 sj 的联合概率。信念 η 从平稳分布 π 出发，看到 x 后按 η′ = ηT(x) / ηT(x)1 更新，分母就是看到 x 的概率。所有可达信念构成混合态表示（MSP）。作者再用普通最小二乘拟合 b ≈ Wa + c，把残差流激活 a 映射到完整的理论信念向量 b。

Each token x has a matrix T(x) whose entries give the joint probability of emitting x and moving from state si to sj. The belief η starts at the stationary distribution π and updates as η′ = ηT(x) / ηT(x)1 after seeing x, where the denominator is the probability of x. All reachable beliefs form the mixed-state presentation (MSP). The authors then fit an ordinary least-squares map b ≈ Wa + c from residual-stream activations a to the full theoretical belief vector b.

**关键证据 · Evidence**

RRXOR 分析能区分两种解释。该过程先发两个随机比特，再发它们的异或。它的 MSP 有 36 个信念，位于 4-单纯形，很多信念对下一个比特的预测相同。在各层拼接的激活上，表征两两距离由真实信念距离解释时 R² = 0.95，由下一个词元概率距离解释时仅 R² = 0.31。这提示残差流保留了下一个词元层面无法区分的信息。

The guide singles out the RRXOR analysis as the most convincing. RRXOR emits two random bits followed by their XOR. Its MSP has 36 beliefs in a 4-simplex, and many of them predict the same next bit. Using activations concatenated across layers, pairwise distances between model representations were explained by true belief distances with R² = 0.95, but by next-token probability distances with only R² = 0.31. This suggests the residual stream keeps distinctions that the next token alone cannot reveal.

**再看一步 · A second result**

Mess3 有 3 个状态、3 个词元。从最后一层 64 维残差流回归出的 2 维投影重现了分形信念几何，层归一化前 MSE 约 0.0004，之后约 0.0003。只用 20% 的输入拟合、在其余 80% 上检验，误差相近。打乱输入与信念的配对后，点全部塌到单纯形中心。两类对照各重复 1000 次。这回应了高维数据总能投影成任意形状的质疑。

Mess3 has 3 states and 3 tokens. A 2-dimensional projection regressed from the 64-dimensional final-layer residual stream reproduces the fractal belief geometry, with MSE about 0.0004 before layer normalization and about 0.0003 after. Fitting on 20% of inputs and testing on the other 80% gave similar error. Shuffling input-belief pairs collapsed all points to the simplex center. Each control was repeated 1000 times. This answers the worry that high-dimensional data can be projected into any desired shape.

**结论边界 · Limits**

解读作者认为 Mess3 的结果偏弱。按其依附录矩阵的计算，Mess3 的信念与下一个词元分布可以线性互推，所以最后一层只要表征了输出分布，信念就几乎顺带可读。RRXOR 的读出依赖估计约两三百维的拼接激活去拟合 36 个信念点，且未报告交叉验证，有过拟合风险。人工构造的 RRXOR transformer 以非线性方式存储信念，本文也未找到贝叶斯更新回路。

The guide's author judges the Mess3 result weaker than it appears. By their own calculation from the appendix matrices, Mess3 beliefs and next-token distributions are linearly interconvertible, so a final layer that encodes the output distribution may expose belief almost for free. The RRXOR readout fits 36 belief points using an estimated two to three hundred concatenated dimensions, with no reported cross-validation, which risks overfitting. A hand-built RRXOR transformer stores beliefs nonlinearly, and no Bayesian-update circuit was found.

**实验设想 · Proposed test**

我们提议在4层 RRXOR 模型上做因果检验。选出对下一个比特预测相同、对更远比特预测不同的信念对，在中间层沿交叉验证后的探针方向推动激活。对照为等范数随机方向，以及由打乱配对拟合出的方向。指标是下一位置与其后两个位置预测分布的 KL 变化。若只有远处预测改变，说明下游在使用该信念，若都不变，则信息可读却未被使用。

We propose a causal test in the 4-layer RRXOR model. Select belief pairs that predict the same next bit but different later bits. In a middle layer, shift activations along the cross-validated probe direction that separates them. Controls are equal-norm random directions and directions fit on shuffled pairs. The metric is the KL change in predicted distributions at the next position versus two positions later. A selective change at the later position suggests downstream use of the belief. No change suggests readable but unused information.

依据初版中文导读 PDF 整理。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://proceedings.neurips.cc/paper_files/paper/2024/file/8936fa1691764912d9519e1b5673ea66-Paper-Conference.pdf)

</details>

## 解读

### 一句话结论

用已知隐马尔可夫模型（HMM）生成的序列训练小型 transformer。作者发现，用一个仿射映射就能从残差流里读出最优观察者的信念状态（对隐状态的后验分布），连 Mess3 过程那种分形的信念几何也能读出来；对 RRXOR 过程，读出的几何还保留了下一个词元预测区分不了的信息。证据来自两个只有 3–5 个状态的玩具过程和一个 4 层、64 维的模型，属于「干净但规模很小」的正面证据。

### 这篇在回答什么问题

用下一个词元预测训练出来的网络，内部到底学到了什么结构？「随机鹦鹉」和「世界模型」都是直觉说法。作者借用计算力学给出一个可以事先算出来的答案：要做最优预测，光知道生成机制还不够，还要随着上下文不断更新「我现在处在哪个隐状态」的信念。所以网络里应该能找到这套信念更新的几何，也就是混合态表示（MSP）。他们要检验的是：这个几何是否真的线性地出现在残差流里。

### 核心想法和方法

**数据。** 训练数据由边发射 HMM 生成。每个词元 $x$ 对应一个转移矩阵 $T^{(x)}$，其元素 $T^{(x)}_{ij}=\Pr(x, s_j \mid s_i)$ 是「当前在状态 $s_i$，发出 $x$ 并转到 $s_j$」的联合概率。

**信念更新。** 信念 $\eta$ 是隐状态上的概率行向量。看到词元 $x$ 后：

$$
\eta' = \frac{\eta\, T^{(x)}}{\eta\, T^{(x)} \mathbf{1}}
$$

分母是看到 $x$ 的概率，$\mathbf{1}$ 是全 1 列向量。从平稳分布 $\pi$ 出发，把整段上下文的矩阵依次连乘再归一化，就得到这段上下文对应的信念（式 (2)）。所有可达的信念点构成 MSP；把它们画进 $\lvert S\rvert-1$ 维概率单纯形，就是「信念状态几何」。不同信念可以给出相同的下一个词元分布，但对整个未来的预测不同（Z1R 例子，图 3D）。

**探针。** 对每个输入序列的每个位置，取残差流激活 $a\in\mathbb{R}^{d_{\text{resid}}}$，配上理论算出的信念 $b\in\mathbb{R}^{\lvert S\rvert}$，做普通最小二乘：

$$
\min_{W,c}\sum_i \lVert b_i - (W a_i + c)\rVert^2
$$

$W$ 是 $\lvert S\rvert\times d_{\text{resid}}$ 的矩阵，$c$ 是偏置（附录 A.5）。然后把投影后的激活点画进单纯形，和真实几何比对。

**模型。** 4 层，每层 1 个注意力头，$d_{\text{model}}=64$，MLP 256 维，上下文长度 10，SGD，学习率 0.01（附录 A.6）。

### 关键结果

1. **Mess3 的分形能线性读出**（§3.1，图 5）：在最后一层（反嵌入之前）的 64 维残差流里找到一个 2 维子空间，投影后的点重现了真实信念的分形。用层归一化之后的激活也一样，MSE 约 0.0003，归一化之前约 0.0004（图 S1）。
2. **对照实验**（图 6）：分形在训练中逐渐出现（6A）；只用 20% 的样本拟合、在其余 80% 上检验，MSE 和全量拟合相近（6B、6D）；打乱输入和信念的对应关系后，所有点塌到单纯形中心（6C）。打乱和划分各重复了 1000 次（A.7）。
3. **读出质量跟损失走**（图 S2）：验证损失越接近理论最优，回归 MSE 越低，Mess3 和 RRXOR 都是如此。
4. **超出下一个词元的信息**（§3.2，图 7D）：RRXOR 的 MSP 有 36 个信念状态，位于 4-单纯形里，其中很多状态的下一个词元预测相同。模型内表征的两两距离，用真实信念距离解释时 $R^2=0.95$，用下一个词元概率的距离解释只有 $R^2=0.31$。Mess3 不存在这种差别。
5. **信念可以分散在多层**（§3.3，图 7E）：RRXOR 的信念几何在任何单独一层（包括最后一层）都读不好，把各层残差流拼接起来才能读出。Mess3 的信念几何在各层都存在，并一直保持到最后一层。
### 假设和局限

- 只有两个主过程（Mess3、RRXOR），状态数 3–5，词表 2–3 个词元，上下文长度 10；作者自己在 §4.4 承认了规模问题。
- 真实信念必须能精确算出来。过程一大就算不了，作者也没有给出替代的验证方法。
- 文中没有报告多个随机种子，图 6D 的 MSE 具体数值只在图里，正文没有给。
- 我认为 Mess3 的结果没有看上去那么强。Mess3 有 3 个词元，下一个词元的分布是 $p=\eta M$，其中 $M$ 的第 $x$ 列是 $T^{(x)}\mathbf{1}$。我按附录 A.3 的矩阵算过，$M$ 的对角元是 0.7725，非对角元是 0.11375，可逆，所以信念和下一个词元分布一一对应、可以线性互推。只要最后一层表征了下一个词元分布，信念就几乎「顺带」可以读出（残差流到概率之间还隔着层归一化和 softmax，并不严格线性，所以也不是完全平凡）。这也解释了图 7D 里 Mess3 的两个 $R^2$ 为什么都高。真正有区分度的是 RRXOR。它的证据来自多层拼接后的激活：4 层各 64 维，拼起来应在两三百维，但正文没写确切维数，也没说是否包括嵌入层。用这么多维去拟合 36 个不同的信念点，而交叉验证只对 Mess3 报告过，所以 RRXOR 的过拟合风险更值得追问。
- 「线性」是经验发现，不是必然结论：§4.1 提到，有人手工构造了一个解 RRXOR 的 transformer，里面的信念就不是线性表征的。
- 本文只证明了信念被表征出来，没有找到实现贝叶斯更新的回路（§4.4）。
### 和「SMT / 涌现」课题的关系

- **「到底编码了什么」有了可计算的标准答案。** 网络编码的不是隐状态本身，而是隐状态上的后验，也就是最小充分统计量。§4.1 指出，同一个随机过程可以由无穷多个 HMM 生成，但信念几何落在最小预测模型（ε-机的因果态）上，这是一个规范无关的对象。我认为这和「Splats are measurements」的商空间想法是同一类思路：因果态就是把「对未来预测相同的过去」粘在一起得到的商。另外，探针是仿射的，所以按这套方法，可辨识的只是信念点集在仿射变换下的形状，残差流里的坐标本身不可辨识（这一点是我的推论，论文没有讨论）。
- **给「线性可读出」这个度量加上了对照。** 打乱对照（图 6C）、20/80 交叉验证、「表征距离和真实信念距离的 $R^2$ 对比表征距离和下一个词元距离的 $R^2$」这三样，可以直接搬进你的 measure 设计。最后一种尤其有用：它能区分「编码了世界状态」和「只编码了输出」。
- **测到的 / 推断的 / 幻觉出来的。** 信念单纯形的顶点是「确定知道」，内部是「推断中」。$I=\Phi(\theta)L$ 的世界模型如果用 HMM 风格的生成器来写，就可以对每个上下文位置算出理论后验，检查模型的置信是否和它一致。
- **讲 Othello-GPT 时可以用。** 附录 A.2 给出一个解释：在完全信息棋类里，盘面唯一决定未来的分布，所以信念状态就是盘面，这说明盘面为什么会被线性表征。作者也指出，真实棋类的信念单纯形维度会超过残差流维度，网络必须压缩。这可以作为 Othello-GPT 的理论背景。我认为它同时也是一个反问：Othello 盘面是确定的，没有「推断中的不确定性」，所以测不出信念几何里最有意思的那部分。
- **和位移实验的不同。** 本文的隐变量是单一的离散状态，没有「内容 × 变换」的分解，不能直接回答位移编码能否跨纹理互换。但可以设计一个乘积型 HMM，用它来检验分解（见下）。
### 可以动手的小实验

1. **复现 + 加一个下一个词元基线。** 用附录 A.3 的 Mess3 和 RRXOR 矩阵生成数据，训练一个同规模的小 transformer 或 GRU。论文训练了 1,000,000 个批次（附录 A.6），复现时可以先少训一些，看验证损失接近理论最优即可；模型很小，单卡或 CPU 都能跑。测：逐层和拼接后的探针 MSE；打乱对照；表征距离对信念距离的 $R^2$，以及对下一个词元概率距离的 $R^2$。预期：RRXOR 前者高、后者低。如果 RRXOR 的两个 $R^2$ 差不多，说明网络只学到了输出层面的统计，「信念几何」的说法在该设置下站不住。
2. **乘积过程检验「what / where 分解」。** 构造两个相互独立的 Mess3 过程，每一步的词元是两者词元的二元组（9 个词元）。联合信念在 8 维单纯形里，但因为独立，它等于两个 2-单纯形的乘积。测：两个边缘信念能否分别从两个近似正交的子空间里线性读出；读出时需要的维数是接近 4 还是接近 8。预期如果网络发现了分解，就用约 4 维，而且两个子空间互相独立。如果它用的是联合的 8 维表征，那就是「内容和变换不会自动分开」的一个干净反例。之后把其中一个因子换成「平移」、另一个换成「纹理」，就接上你的光场玩具世界。
### 阅读指引

先看图 3（Z1R 的 MSP 和单纯形读法）和 §2.2 的式 (1)(2)，这是全文的理论核心。然后看图 5、图 6（Mess3 主结果和对照），再看图 7（RRXOR，最有信息量的一张图）。§4.1 解释为什么网络会学到整个未来的信息，值得细读。§4.2、§4.3 偏展望，可以略读。附录 A.2 讨论 Othello、HMM 学习上限和元学习，讲 Othello-GPT 时有用；A.3 给出两个过程的转移矩阵，复现时需要；A.6 是训练超参数。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| belief state | 信念状态 | 对隐状态的后验分布 $\eta$ |
| belief state geometry | 信念状态几何 | 信念点在单纯形中的排布 |
| mixed-state presentation (MSP) | 混合态表示（MSP） | 以信念为状态的 HMM，刻画最优预测 |
| meta-dynamics | 元动力学 | 信念随观测的演化 |
| computational mechanics | 计算力学 | 研究最优预测结构的理论 |
| ε-machine | ε-机 | 最小最优预测模型 |
| causal state | 因果态 | 未来分布相同的过去的等价类 |
| synchronization | 同步 | 通过上下文逐渐确定隐状态 |
| hidden Markov model (HMM) | 隐马尔可夫模型 | 数据生成过程 |
| probability simplex | 概率单纯形 | 所有概率向量构成的集合 |
| residual stream | 残差流 | transformer 各层累加的主干向量 |
| unembedding | 反嵌入 | 残差流到 logits 的映射 |
| affine map | 仿射映射 | 本文探针 $b\approx Wa+c$ |
| shuffle control | 打乱对照 | 打乱输入和信念的配对 |
| next-token degeneracy | 下一个词元简并 | 不同信念给出相同的下一个词元分布 |
| Mess3 process | Mess3 过程 | 3 状态、3 词元，信念几何是分形 |
| RRXOR process | RRXOR 过程 | 随机、随机、异或，36 个信念状态 |
| fractal | 分形 | 自相似的信念点集 |
| stationary distribution | 平稳分布 | 初始信念 $\pi$ |
| minimal sufficient statistic | 最小充分统计量 | 预测未来所需的最少历史信息 |

## 逐节解读

### 摘要与 §1 引言：问题和主张

作者想回答的是：下一个词元预测把什么结构「训练进」了网络。他们的回答是：数据生成过程隐状态上的信念更新元动力学。这里的「元」指的是，被建模的不是世界状态本身，而是观察者对世界状态的信念如何随上下文变化。全文的主张有三层：(1) 信念状态被线性表征在残差流里，即使几何是分形；(2) 信念可能在最后一层，也可能分散在多层；(3) 这些信念包含整个未来的信息，超出了训练目标本身的下一个词元。图 1 是全文的缩影：上半部分是理论预测的分形，下半部分是训练过程中残差流投影逐渐长出同样的分形。

### §2.1 数据生成过程

训练数据来自边发射 HMM：词元在隐状态之间的转移边上发出。每个词元 $x$ 有一个矩阵 $T^{(x)}$，元素是「从 $s_i$ 出发、发出 $x$、到达 $s_j$」的联合概率。所有词元的矩阵加起来 $T=\sum_x T^{(x)}$ 是普通的状态转移矩阵。

示例是 Z1R 过程（图 2）：三个状态循环，依次输出 0、1、随机比特，所以序列形如 …01R01R…。脚注 2 指出，只要允许状态无穷多、非遍历、初始分布任意，HMM 并不限制数据的复杂度。

### §2.2 混合态表示（MSP）

这一节是理论核心。作者区分两件事：一是学到生成结构，二是在给定有限观测时推断「现在处在哪个状态」。计算力学的已知结论是，预测往往比生成更难：即使知道生成机制，还要做后一种推断。

后一种推断用信念状态 $\eta$（隐状态上的概率行向量）来刻画。更新规则是贝叶斯公式的矩阵形式：

$$
\eta' = \frac{\eta\, T^{(x)}}{\eta\, T^{(x)}\mathbf{1}}
$$

一整段上下文对应矩阵连乘后的归一化结果，初始信念取平稳分布 $\pi$（$T$ 的特征值 1 对应的左特征向量）。这个更新过程本身又是一个 HMM：节点是信念，边是词元，转移概率是 $\eta T^{(x)}\mathbf{1}$。这就是 MSP。

**图 3 怎么看。** (A) 是 Z1R 的生成结构；(B) 是它的 MSP，节点用到达该信念的最短词元串标记，比如 $\eta^{10}$；(C) 说明怎么在三角形单纯形里读出一个信念：点到三条边的垂直距离就是三个状态的概率，顶点表示完全确定；(D) 把 Z1R 所有信念画进三角形。关键观察是 $\pi$、$\eta^{10}$、$\eta^{01}$ 三个信念对下一个词元给出相同的预测，但它们是不同的点，因为对更远的未来预测不同。

**容易误解的地方。** 「信念状态几何」指的是所有可达信念点在单纯形中的排布，不是 HMM 的状态图。

### §2.3 在残差流里找单纯形

方法很简单（图 4）：枚举所有可能的输入序列和所有上下文位置，记录残差流激活（单层或多层拼接）。每个输入都有一个理论信念（多个输入可能对应同一个信念，脚注 3）。然后用普通线性回归拟合仿射映射 $b\approx Wa+c$，最小化 MSE，再把投影后的点画进单纯形。注意：探针的目标是完整的概率向量，而不是隐状态的 one-hot 标签。

### §3.1 Mess3：分形能被线性读出

Mess3 有 3 个隐状态、3 个词元 {A, B, C}，信念几何是三角形里的自相似分形（图 5B，颜色就是把信念向量直接当 RGB 用）。在最后一层、层归一化和反嵌入之前，从 64 维残差流里回归出一个 2 维子空间，投影后的点重现了分形（图 5C）。用层归一化之后的激活结果相同（脚注 4、图 S1）。

**图 6 的四个对照：**

- (A) 训练过程中的快照：分形是逐渐出现的，说明它不是架构或初始化自带的；
- (B) 只用 20% 的输入-激活对拟合回归，在其余 80% 上作图，几何依旧清楚；
- (C) 保持信念点集的形状，但打乱它和输入的对应关系，回归结果全部塌到单纯形中心。这个对照回答了「高维数据总能投影成任何想要的形状」的质疑；
- (D) MSE 随训练下降，交叉验证和全量拟合的误差相近。
图 S2 还显示，验证损失越接近理论最优（归一化为 1），回归 MSE 越低。

### §3.2 RRXOR：超出下一个词元的信息

RRXOR 每三个比特一组：前两个随机，第三个是前两个的异或。它的两两相关为零，结构全在高阶。MSP 有 36 个信念，位于 4-单纯形里（说明生成器有 5 个状态，转移矩阵见附录 A.3）。许多信念对下一个比特给出相同的预测。

结果：只用最后一层读不出信念几何，把所有层拼接后能读出（图 7C，小点是单个激活，大点是同一信念下激活的质心）。

**图 7D 是全文最有说服力的分析。** 对每一对信念，计算三种距离：真实信念之间的欧氏距离、模型表征之间的距离、真实下一个词元分布之间的距离。在 RRXOR 上，表征距离和信念距离的 $R^2=0.95$，和下一个词元距离的 $R^2=0.31$；在 Mess3 上两者都高。这说明 RRXOR 的残差流保留了下一个词元层面已经区分不了的信息。

### §3.3 信念可以分散在多层

图 7E 逐层给出回归 MSE，最右边一栏是拼接结果。Mess3 在各层都能读出信念，并且一直保持到最后一层；RRXOR 在任何单层都读不好，只有拼接后才行。作者的解释是：如果几个信念在下一个词元上是简并的，那么到反嵌入之前就没有必要再把它们分开，区分信息可以在中间层存在、在最后一层被合并。

### §4.1 讨论：为什么会出现信念几何

- **生成器不唯一，预测几何唯一。** 同一个随机过程可以由无穷多个 HMM 生成，但未来分布空间里有一个规范的向量空间表示，对应最小的预测模型。常返的信念状态就是 ε-机的因果态。生成需要的机制往往比预测需要的小得多。
- **与架构的关系。** 作者预期结论只依赖两点：有残差流，以及用未来词元预测做预训练。他们提到，后续工作已在 RNN 上看到同样的几何（文献 [26]，一次黑客松提交），并预期 Mamba 也会如此。
- **为什么要学整个未来。** 两个信念现在给出相同的下一个词元分布，但再看几步之后可能就不同了。如果现在丢掉这个差别，以后的预测就会出错。这对应 Shalizi & Crutchfield 的推论 2：对 RNN 来说，最优预测要求隐状态保留对整个未来有用的全部历史信息。作者把它推广成一个关于 transformer 的假说：这些信息分布在每个位置的各层残差流中。这和 Future Lens 的观察一致：对远处词元的预测能力在中间层达到峰值。
- **线性不是必然的。** 有人手工设计了一个解 RRXOR 的 transformer，其中的信念不是线性表征的。所以 SGD 训练出线性表征，是一个非平凡的经验事实。
### §4.2–4.3 进一步推论；什么是特征

作者推测：达到最小损失所需的残差流维数，至少等于最小生成模型的状态数；用率失真理论可以预测训练中几何如何演化。他们还把不同用户看成非遍历过程的不同遍历分量：模型要在上下文里同时同步到「哪个用户」和「该用户的当前状态」，由此可以预测适应速度。这些都是推测，没有实验。

关于特征：MSP 给出了「网络被要求完成的计算」的真值，但信念状态和特征不一定一一对应，二者的映射作为开放问题留给后续工作。

### §4.4 局限

作者自己列出的局限包括：只有 3–5 个状态、2–3 个词元的过程；真实棋类或自然语言的信念单纯形维度会超过残差流维度，网络只能压缩表征；状态多时无法计算真实信念；只研究了平稳遍历过程；没有直接找到实现贝叶斯更新的回路；实际模型并非最优预测器。他们还论证：任何词元序列数据，只要允许无穷状态、非平稳和非遍历，都可以看成 HMM 生成的（例如括号匹配用一条无穷状态链表示）；而且无论生成器是什么，最优预测器的结构本身就是 HMM。他们因此预期自然语言模型中也会有某种自相似的信念折叠，但这一点只停留在定性论证。

### §5 结论

结论重申：训练数据的结构决定了激活的几何；残差流线性表征了信念几何，因此网络学到的超出了下一个词元。

### 附录要点

- **A.1** 图 S1（层归一化前后，MSE 0.0004 和 0.0003）、图 S2（损失和 MSE 的关系）。
- **A.2 相关工作。** Future Lens；LLM 中星期几表征呈环形；Othello 的盘面表征。作者认为，在完全信息棋类里信念就是盘面，所以盘面被表征是本框架的特例。还讨论了 transformer 学 HMM 的深度上界：transformer 学到的是展开后的 MSP。此外强调分词方式决定了要学的计算结构，并把 MSP 和元学习中的充分统计量状态机联系起来。
- **A.3** Mess3 和 RRXOR 的转移矩阵。
- **A.4–A.5** 单纯形定义和回归目标。
- **A.6** 模型和训练：上下文长度 10，ReLU，4 层，每层 1 个头，头维度 8，模型维度 64，MLP 256 维；SGD，批大小 64，学习率 0.01，无权重衰减，训练 1,000,000 轮（原文写 epochs；因为每批都重新采样，实际相当于更新步数）；每批从平稳分布出发重新采样 64 条序列；用 TransformerLens 实现。
- **A.7** 打乱对照和交叉验证各重复 1000 次。
- **A.8** 复现说明（代码仓库里的 notebook 和训练脚本）。
