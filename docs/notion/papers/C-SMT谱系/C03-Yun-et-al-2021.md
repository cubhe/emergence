# C03｜Yun et al. 2021｜Transformer Visualization via Dictionary Learning: Contextualized Embedding as a Linear Superposition of Transformer Factors｜用字典学习可视化 Transformer：把上下文嵌入看作 transformer 因子的线性叠加

> Notion 原页：https://www.notion.so/43851f3253a9813cb025d23d50eab1d2

> 🧭 **作者与谱系**：Zeyu Yun（UC Berkeley）、Yubei Chen（Meta FAIR / UC Davis）、Bruno A. Olshausen（UC Berkeley Redwood Center）、Yann LeCun（NYU / Meta）。属「Berkeley Redwood Center 稀疏字典学派」。
> **学术脉络**：将 Redwood Center 的非负稀疏编码直接应用于 BERT 各层残差流，是后来 Anthropic / OpenAI 稀疏自编码器（SAE）机制可解释性路线的早期原型，也是 SMT（C02）第一步在语言模型上的直接实践。
>
> **引用数量**：154 次（OpenAlex，2026-12）
>

**原文**：Zeyu Yun, Yubei Chen, Bruno Olshausen, Yann LeCun, *Transformer visualization via dictionary learning: contextualized embedding as a linear superposition of transformer factors*, DeeLIO Workshop @ NAACL 2021。[ACL Anthology](https://aclanthology.org/2021.deelio-1.1/)

**形式**：中文解读 + 全文中英对照，PDF 共 18 页。**许可**：CC BY 4.0（ACL Anthology 版）。全文中英对照在 PDF 里，本页只放解读。

> 📎 *pdf: `C03-yun-2021-transformer-dictionary.pdf`* （Notion 附件，未随仓库导出）

<details><summary><b>双语解读 · 一个无监督字典因子能读出词义吗？</b></summary>

*Can one unsupervised dictionary factor read out word sense?*

**问题与直觉 · Question**　对照 PDF · Reading edition 1, 10

据这份中英对照解读，Yun 等人把 BERT-base 各层的词向量都看作一组共享字典原子的稀疏非负叠加，这些原子称为 transformer 因子。以单词 left 为例，第0层某个因子对它的各种词义都有响应。据报告，到第4层激活最高的样例都是“离开”义。核心问题是，不预设标签的分解能否揭示这类结构在哪一层出现。

According to this bilingual guide, Yun and colleagues model every BERT-base token vector, from any layer, as a sparse nonnegative sum of shared dictionary atoms called transformer factors. Take the word 'left'. At layer 0 one factor responds to all its senses. By layer 4 its top examples reportedly all mean leaving. The question is whether an unsupervised decomposition can reveal where such structure emerges without predefined labels.

**方法 · Method**　对照 PDF · Reading edition 7–8

每个嵌入写作 x = Φα + ε，且 α ≥ 0。Φ 是过完备字典，列数 m 大于维度 d。α 是用 FISTA 推断的稀疏系数，ε 是小的高斯噪声。作者用跳跃连接使每层成为此前修改量之和来论证所有层共用一个字典。某因子在第 l 层的重要性分数是该层最大的1000个系数的平均，沿层画出即为 IS 曲线。

Each embedding x is written as x = Φα + ε with α ≥ 0. Φ is an overcomplete dictionary whose m columns exceed the embedding dimension d. α holds sparse coefficients inferred with FISTA, and ε is small Gaussian noise. One dictionary serves all layers, justified by skip connections making each layer a running sum of edits. A factor's importance score at layer l averages its 1000 largest coefficients there. Plotting it across layers gives the IS curve.

**关键证据 · Evidence**　对照 PDF · Reading edition 11–12

作者借助 Brown 语料库的词性标注，判断某个 left 是否为动词。用第4层因子30的激活做逻辑回归，精确率、召回率和 F1 分别为97.2%、95.8%和96.5%。平均感知机词性标注器为92.7%、95.5%和94.1%，微调的 BERT-base 为97.5%、95.2%和96.3%。这说明单个无监督坐标就能线性读出这一区分。解读者指出 F1 仅高0.2个百分点，且未报告样本数。

Using Brown corpus part-of-speech tags, the authors ask whether a given 'left' is a verb. Logistic regression on factor 30's activation at layer 4 reaches precision, recall and F1 of 97.2%, 95.8% and 96.5%. An averaged perceptron tagger scores 92.7%, 95.5% and 94.1%, and fine-tuned BERT-base scores 97.5%, 95.2% and 96.3%. This shows a single unsupervised coordinate is linearly readable for this distinction. The guide notes the F1 edge is only 0.2 points, with no sample size reported.

**再看一步 · A second result**　对照 PDF · Reading edition 2

解读还报告了对构造句子的分级检验。对“连续形容词”因子35，第8层激活在原句上为9.5，换成别的形容词为9.2，换成负面形容词为8.2，换成中性形容词为6.2，用 [UNK] 遮住形容词为5.3，随机句为0.0。由于直接改动了输入，这比只看最高激活样例更进一步。它表明激活随与模式的接近程度变化，但不能说明下游是否使用该因子。

The guide also reports a graded test on constructed sentences. For a consecutive-adjective factor, factor 35, layer-8 activation is 9.5 on the original sentence and 9.2 with other adjectives. It is 8.2 with negative adjectives, 6.2 with neutral ones, 5.3 when adjectives are masked with [UNK], and 0.0 for a random sentence. Because the input is edited directly, this goes beyond browsing top activations. It shows activation tracking closeness to the pattern, though it says nothing about downstream use.

**结论边界 · Limits**　对照 PDF · Reading edition 2, 7

整篇的关键假设是各层共享一个字典，正文只说经实验验证，没有给出重建误差。字典大小、稀疏惩罚和训练语料均未报告，展示的因子也很少。一个具体的替代解释是，因子30追踪的是 left 所处的句法位置，例如紧跟主语名词，而非词义本身。区分动词与其他词性属于词性解码，可读出也不等于模型依赖它。

The key assumption, one dictionary shared across layers, is backed in the text only by a statement that experiments verified it, with no reconstruction error reported. Dictionary size, sparsity penalty and training corpus are absent, and few factors are shown. A concrete alternative is that factor 30 tracks the syntactic slot of 'left', such as following a subject noun, rather than lexical sense. Separating verbs from other tags is part-of-speech decoding, and readability does not show the model relies on it.

**实验设想 · Proposed test**

我们提议对因子30做因果检验。在第4层，从 Brown 语料中每个 left 词元上减去其重建贡献，也就是 α30 乘以该原子。公平对照是去除一个随机因子或有监督探针方向，并缩放到相同向量范数。指标是 left 附近词义诊断词（如 room 与 side）遮蔽预测对数概率的变化。若选择性下降，说明下游用到该因子。若几乎不变，说明它可读但冗余。

We propose a causal follow-up on factor 30. At layer 4, subtract its reconstructed contribution, α30 times its atom, from every 'left' token in Brown sentences. The fair control removes a random factor or the supervised probe direction, rescaled to equal vector norm. The metric is the change in BERT's masked-prediction log-probability for sense-diagnostic words near 'left', such as 'room' versus 'side'. A selective drop implies the factor is used downstream. Little change implies it is readable yet redundant.

页码依中英对照读本的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. [论文来源](https://aclanthology.org/2021.deelio-1.1.pdf)

</details>

## 解读

### 一句话结论

作者把 BERT-base 各层的词向量放在一起，学一个共享的非负稀疏字典，每个字典原子叫一个「transformer 因子」。用激活最高的样例来可视化这些因子，可以看到三个层级的结构：词级消歧（低层）、句子级模式（中层）、长程依赖（高层）。证据大部分是定性的可视化，加上少量定量核对：单个因子做「left 是不是动词」的二分类，F1 达到 96.5%（表 2）；表 3 统计了 10 个中层因子的模式纯度。这篇工作是后来「稀疏自编码器（SAE）解释残差流」路线的早期原型。

### 这篇在回答什么问题

探测任务（probing）只能检验我们事先想到的结构，不能发现预料之外的结构，也很难定位信息是在哪一层学到的（第 1 节列出的三点局限）。作者想要一个**无监督**的工具：不预设标签，直接把隐表征分解成可以解释的基本成分，再看每个成分在哪一层出现。

### 核心想法和方法

**假设**：任意一层的上下文嵌入 $x$ 都是少数几个非负「因子」的叠加。

$$
x = \Phi \alpha + \epsilon, \quad \alpha \succeq 0
$$

其中 $\Phi \in \mathbb{R}^{d\times m}$ 是字典，$m > d$（过完备），每一列 $\Phi_{:,c}$ 是一个 transformer 因子；$\alpha$ 是稀疏非负系数，由 FISTA 推断；$\epsilon$ 是小的高斯噪声。

**一个字典管所有层**：作者的理由是跳跃连接让每一层都是此前各层修改量的累加（第 2 节、图 1），所以各层可以共用同一组基。他们说用实验验证了这一点，但正文没有给出对比数字。

**重要性分数**：对因子 $c$ 和层 $l$，取该层激活最大的 1000 个系数求平均：

$$
I_c^{(l)} = \frac{1}{1000}\sum_{x \in X_c^{(l)}} \alpha_c(x)
$$

把 $I_c^{(l)}$ 对 $l$ 画出来就是 IS 曲线。曲线峰值在前面的层，就算低层级因子；峰值在后面的层，就算中层或高层（图 2）。中层和高层的 IS 曲线形状相似，只能靠人看样例来区分。

**LIME 显著性图**：把句子里随机几个位置换成 [UNK]，用岭回归拟合 $\alpha_{c,i}^{(l)}$ 对各位置的线性依赖，得到每个词元的贡献（第 3 节末尾、图 7、图 8）。

### 关键结果

1. **词级消歧逐层完成**（图 3、图 4）：因子 $\Phi_{:,30}$ 在第 0 层对各种词义的 left 都有响应；到第 2 层大多数是「离开」义；第 4 层激活最高的样例全部是「离开」义（注意：图 3 第三栏的子图标注写的是 layer 6，图注和正文写的是第 4 层，原文自相矛盾；第 2 节还把这个因子误写成因子 17）。用 Brown 语料库的词性标注核对：第 0 层动词和非动词的平均激活没有差别，第 4 层两类几乎可以用这一维线性分开（图 4b）。
2. **单个无监督因子和有监督分类器打平**（表 2）：在「left 是否为动词」任务上，用第 4 层 $\Phi_{:,30}$ 的激活做逻辑回归，P/R/F1 = 97.2/95.8/96.5%；平均感知机词性标注器是 92.7/95.5/94.1%，微调过的 BERT-base 是 97.5/95.2/96.3%。召回率和 F1 略高（F1 只高 0.2 个百分点），精确率反而比微调 BERT 低 0.3。作者说它「更好」，我认为更准确的说法是「不输」。
3. **中层因子有出人意料的模式**（表 3）：例如「带括号的单位换算」（$\Phi_{:,13}$，前 200 个样例的纯度在 L4/L6/L8/L10 分别是 0/0/64.5/95.5%），「缩写的机构名」（$\Phi_{:,184}$，0/15.5/39.0/63.0%）。多数中层模式在第 4 或第 6 层开始出现。
4. **构造样例的检验**（表 4）：「连续形容词」因子 $\Phi_{:,35}$ 在原句上的第 8 层激活是 9.5，换成别的形容词是 9.2，换成负面形容词是 8.2，换成中性形容词是 6.2，用 [UNK] 遮住形容词是 5.3，随机句是 0.0。越接近这个模式，激活越高。
5. **高层因子**（图 7、图 8）：$\Phi_{:,297}$ 对文中重复出现的片段有响应，作者称之为「重复模式检测器」；$\Phi_{:,322}$ 对传记开头（姓名、出生年月、亲属、职业）有响应。这些只有两个样例加上 LIME 图，属于定性证据。
### 假设和局限

- 正文没有给出字典大小 $m$、稀疏惩罚系数、训练语料和样本量（作者说细节在附录 C，但 ACL 版没有附录）。从样例里的 @-@ 记号看，我认为语料是 WikiText，但这只是推测。
- 「各层共享一个字典」是整篇的关键假设，正文只有一句「我们用实验验证了」，没有给出重建误差之类的数字。
- 只展示了少量因子。作者自己承认有挑樱桃式选择的风险，办法是提供一个网站，但这不能替代系统的统计。表 3 的「纯度」是人工标注的，没有说明标注者人数，也没有一致性检验。
- 低、中、高层级的划分一半靠 IS 曲线，一半靠人看样例。「高层级＝长程依赖」更多是解释，不是测量结果。
- 表 2 只测了一个词（left）的一种区分，没有给出样本数和误差范围，F1 的差距只有 0.2 个百分点，不足以说明「消歧普遍在前几层完成」，也不足以说明单个因子「优于」有监督分类器。
- 讨论部分说可以推广到 ResNet、ViT，但文中没有做相关实验。
### 和「SMT / 涌现」课题的关系

- **同一批作者，同一套工具**：Yubei Chen 和 Olshausen 也是 SMT 的作者。这篇实际上就是 SMT 第一步（稀疏编码）用在 transformer 隐状态上，只是没有做第二步的流形嵌入。读者可以把它当作「只有 what、没有 where」的基线：它找到了离散的语义原子，但没有研究原子之间的连续结构，也没有研究位移这类变换。
- **对问题 1 和 5（可辨识性、规范自由度）**：字典学习的解本来只能确定到「排列 + 正缩放」为止。非负约束去掉了符号翻转，但缩放和排列仍然是规范自由度。论文用的是系数的相对大小（取前 1000 个），所以对缩放不敏感，这和「真正的表征是去掉规范自由度之后的坐标」的想法一致。但跨层共享基意味着作者额外假设了各层之间没有旋转，这一点值得在课题里单独检验。
- **对问题 6（涌现的度量）**：IS 曲线本身就是「某个特征在哪一层涌现」的一种测量。表 2 的做法，也就是一个无监督方向加一维逻辑回归，正好是「线性可读出」这个候选度量的极简版：不训练探针，只读一个坐标。可以拿它和 Othello-GPT 的线性探针做对照：探针是有监督的、要预先给标签；字典因子是无监督的，但需要人去解释。
- **给 Othello-GPT 报告的素材**：Nanda 等人发现「我方/对方」基底比「黑/白」基底更线性可读。这类基底选择问题正好可以用本文的方法来回答：在 Othello-GPT 残差流上学非负字典，看因子自然对齐到哪种基底。这也是后来 SAE 工作的出发点。
- **和读者设定不同的地方**：本文的输入是离散词元，模型是有跳跃连接的深网络。读者的玩具光场是连续信号，可能没有层级结构，所以 IS 曲线那部分不一定能直接用上。
### 可以动手的小实验

1. **复现「left」消歧，并检验共享字典的假设。** 输入：bert-base-uncased，大约 5 万个句子（任意维基文本），收集 0–12 层的全部词元向量，各层抽样 2 万个。用 sklearn 的 MiniBatchDictionaryLearning（positive_code=True，m=1000 到 2000）学两种字典：一种所有层共享，一种每层单独学。要测的量：(a) 两种字典在同样稀疏度下的相对重建误差；(b) 共享字典里与「left 动词」相关的那个因子，它的 IS 曲线和 Brown 语料上的一维 F1 随层的变化。预期：共享字典的误差只比单独字典略高；F1 在第 2–4 层很快升到 0.9 以上。如果共享字典的误差明显更高，说明「层间共用一组基」不成立，残差流在层间有旋转，那么跨层比较因子就要先做对齐。
2. **把 IS 曲线用到玩具光场上。** 在 5×5 像素 × 5×5 视角的光场上训练一个小的残差 MLP 或小 transformer，目标是预测被遮住的视角。在各层的隐状态上学一个共享的非负字典，看有没有因子的 IS 曲线峰值靠后，并且它的激活和视差（深度）线性相关。如果有，就得到了一个「几何在第几层涌现」的无监督测量；如果所有因子都在第一层达到峰值，说明这个任务太浅，或者几何信息不是以稀疏方式编码的。
### 阅读指引

先读第 2 节（方法只有一页），再看图 2（IS 曲线）、图 3、图 4 和表 2（消歧的定量证据），然后看表 3 和表 4。图 7、图 8 和高层级那一段可以快速浏览，因为证据比较弱。第 1 节的文献回顾可以跳过。ACL Anthology 版没有附录。正文提到的附录 C（非负稀疏编码的训练细节）、附录 F 和 G（更多中层、高层样例），以及 LIME 的推导，都只在 arXiv 版（2103.15949）里，本 PDF 没有收录，也没有翻译。表 1、表 3、表 4 用的是原文截图，表里的英文例句没有翻译。

### 术语表

| English | 中文 | 说明 |
|---|---|---|
| transformer factor | transformer 因子 | 字典的一列 $\Phi_{:,c}$ |
| dictionary learning | 字典学习 | 同时学字典和稀疏系数 |
| non-negative sparse coding | 非负稀疏编码 | 系数约束为非负 |
| overcomplete | 过完备 | 原子数 $m$ 大于维度 $d$ |
| contextualized embedding | 上下文嵌入 | 同一个词在不同句子里的向量不同 |
| linear superposition | 线性叠加 |  |
| importance score (IS) | 重要性分数（IS） | 某层前 1000 个最大激活的平均 |
| IS curve | IS 曲线 | IS 随层号的变化 |
| polysemy disambiguation | 一词多义消歧 |  |
| probing task | 探测任务 | 用辅助分类器检验表征 |
| saliency map | 显著性图 | LIME 给出的逐词元贡献 |
| ridge regression | 岭回归 |  |
| skip connection | 跳跃连接 | 残差连接 |
| long-range dependency | 长程依赖 |  |
| repetitive pattern detector | 重复模式检测器 | $\Phi_{:,297}$ |
| adversarial text | 对抗文本 | 这里指人工构造的近似样例 |
| linearly separable | 线性可分 |  |
| word-piece tokenizer | WordPiece 分词器 |  |
| whole word tokenizer | 整词分词器 | 与 WordPiece 相对 |
| logistic regression | 逻辑回归 | 表 2 中用单个因子激活做二分类 |
| inverse problem | 逆问题 | 由 $x$ 推断稀疏系数 $\alpha$ |
| hierarchical representation | 层级化表征 |  |
| attention weights | 注意力权重 |  |
