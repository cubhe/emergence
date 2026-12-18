# A20｜Todd et al. 2024｜Function Vectors in Large Language Models｜大语言模型中的函数向量

> Notion 原页：https://www.notion.so/43951f3253a981e2be96f3c328c84623

> 🧭 **一个隐藏向量能告诉模型该做哪种任务吗？**  Can a single hidden vector tell a model which task to run?

**Function Vectors in Large Language Models**  ·  ICLR 2024

Eric Todd, Millicent L. Li, Arnab Sen Sharma, Aaron Mueller, Byron C. Wallace, David Bau

**原文**  [arXiv 2310.15213](https://arxiv.org/abs/2310.15213)　·　[PDF](https://arxiv.org/pdf/2310.15213)

**形式**　中英双语精读 2 页，另附英文原文 52 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `A20-todd-2024-function-vectors.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A20-arXiv-2310.15213.pdf`* — Function Vectors in Large Language Models （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 一个隐藏向量能告诉模型该做哪种任务吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

设想GPT-J读到arrive对depart、small对big这样的词对，并要续写同样的规律。作者追问，隐藏状态里是否存在代表任务本身、且与具体词语无关的成分。他们主张少数注意力头会传递一个紧凑的“函数向量”。从反义词提示中提取它，再加到“The word fast means”这类无关句子里，即使没有任何示例，模型也倾向输出slow（图1）。

Suppose GPT-J reads word pairs such as arrive and depart, small and big, and must continue the pattern. The authors ask whether its hidden states encode the task itself, apart from any particular word. They claim that a few attention heads carry a compact function vector. Extracted from antonym prompts and added to an unrelated sentence like 'The word fast means', with no examples present, it pushes the model toward 'slow' (Figure 1).

**研究方法 · Method**　原文 3–4 页

关键步骤是因果中介分析，即替换某个组件并测量输出变化。作者先在任务的干净10样例提示上，平均每个注意力头的输出。再把这个均值植入标签被打乱的提示，记录正确答案概率的提升（式3），并跨任务平均（式4）。把排名最高的头（GPT-J中为10个）的均值输出相加，就得到函数向量vt（式5），随后把它加到某一层的隐藏状态上。

The key move is causal mediation, meaning a component is swapped while the change in output is measured. For each attention head, the authors average its output over clean 10-shot prompts for a task. They insert that mean into prompts with shuffled labels and record the gain in probability of the correct answer (Eq. 3), averaged over tasks (Eq. 4). Summing the mean outputs of the top heads, 10 in GPT-J, gives the function vector vt (Eq. 5), which is added to one layer's hidden state.

**关键证据 · Evidence**　原文 5 页

表2给出最直接的对比。在GPT-J第9层加入函数向量后，只含查询的零样本提示上，六项任务的平均top-1准确率从5.5 ± 0.8%升至57.5 ± 1.7%，而简单的层平均向量只有9.5 ± 1.8%。Llama 2（70B）从8.2 ± 0.7%升至83.8 ± 0.7%。结果取5个随机种子，仅限模型在10样例下答对的查询。这说明该向量足以改变行为，但并未证明ICL必须依赖它。

In Table 2, for GPT-J with the vector added at layer 9 to zero-shot prompts, average top-1 accuracy over six tasks rose from 5.5 ± 0.8% to 57.5 ± 1.7%, while the plain layer-average vector reached 9.5 ± 1.8%. Llama 2 (70B) rose from 8.2 ± 0.7% to 83.8 ± 0.7%. Results use five seeds and queries the model solves with 10-shot prompts. This shows the vector can shift behavior. It does not show that ICL needs it.

**再看一步 · Second result**　原文 7–8 页

表6把“可读出”与“被使用”区分开。将vt直接经输出层解码，常能看到任务词，例如Country-Capital解码出各国首都。作者再优化出解码分布与前100个词或全部词相匹配的向量（式6），KL散度接近零。反义词任务中，零样本准确率在vt下为48.2 ± 2.0%，匹配前100词为4.8 ± 2.0%，匹配全部词为39.6 ± 2.6%。可读的词表信息并不能完全解释其因果作用。

Table 6 separates readout from use. Decoding vt through the output layer often lists task words, such as capital cities for Country-Capital. The authors optimized vectors whose decoded distribution matches the top 100 tokens or all tokens (Eq. 6), with near-zero KL divergence. For Antonym, zero-shot accuracy was 48.2 ± 2.0% with vt, 4.8 ± 2.0% with the top-100 match and 39.6 ± 2.6% with the full match. Readable vocabulary content does not fully account for the vector's causal effect.

**结论边界 · Limits**　原文 17, 29 页

部分结论属于作者的解释。作者把后层效应接近零解读为任务依赖中间层的非线性计算（附录A）。另一种较简单的解释是，跨层相加注意力头输出依赖残差空间在相邻层间共享的假设，其依据是层可互换的观察（附录B），离源层较远时该假设可能失效。失败案例同样存在。图12显示在GPT-J中，Lowercase-First-Letter、Person-Sport、Synonym与Sentiment几乎不受影响。

Several conclusions rest on interpretation. The authors read the near-zero effect at late layers as evidence of mid-layer nonlinear computation (Appendix A). A simpler alternative is that summing head outputs across layers assumes a shared residual space, an assumption justified by layer-swapping observations (Appendix B), and it may hold poorly far from the source layers. Failures are real too. Figure 12 shows little effect for Lowercase-First-Letter, Person-Sport, Synonym and Sentiment in GPT-J.

**实验设想 · Proposed test**　未实施

我们询问Next-Item与Previous-Item是否只差一个共享的“方向”潜变量，因为两者输出词大量重合（图27）。在GPT-J第9层，把α·v_next + (1−α)·v_prev加到Sunday这类边界零样本查询上，α从0扫到1。对照组按相同范数混合式6的全词表重建向量。指标为“下一个”与“上一个”答案比例及Δlogprob（式17）。若仅函数向量出现急剧切换，提示存在超出词表的类别变量。若两条曲线相近，则输出统计可能已足够。

We ask whether Next-Item and Previous-Item differ by a shared latent for direction, since their output words largely overlap (Figure 27). At GPT-J layer 9, add α·v_next + (1−α)·v_prev to zero-shot boundary queries like Sunday, sweeping α from 0 to 1. The control mixes the full-vocabulary reconstructions from Eq. 6 at matched norm. We measure next versus previous answer rates and Δlogprob (Eq. 17). A sharp switch only for FVs suggests a categorical variable beyond vocabulary. Similar curves suggest output statistics suffice.

</details>

### 一句话结论

从少数注意力头提取的函数向量能把部分任务迁移到新提示中。注入成功说明它能驱动行为，必要性仍待检验。

### 这篇在回答什么问题

设想GPT-J读到arrive对depart、small对big这样的词对，并要续写同样的规律。作者追问，隐藏状态里是否存在代表任务本身、且与具体词语无关的成分。他们主张少数注意力头会传递一个紧凑的“函数向量”。从反义词提示中提取它，再加到“The word fast means”这类无关句子里，即使没有任何示例，模型也倾向输出slow（图1）。

### 核心想法和方法

关键步骤是因果中介分析，即替换某个组件并测量输出变化。作者先在任务的干净10样例提示上，平均每个注意力头的输出。再把这个均值植入标签被打乱的提示，记录正确答案概率的提升（式3），并跨任务平均（式4）。把排名最高的头（GPT-J中为10个）的均值输出相加，就得到函数向量vt（式5），随后把它加到某一层的隐藏状态上。

### 关键结果

表2给出最直接的对比。在GPT-J第9层加入函数向量后，只含查询的零样本提示上，六项任务的平均top-1准确率从5.5 ± 0.8%升至57.5 ± 1.7%，而简单的层平均向量只有9.5 ± 1.8%。Llama 2（70B）从8.2 ± 0.7%升至83.8 ± 0.7%。结果取5个随机种子，仅限模型在10样例下答对的查询。这说明该向量足以改变行为，但并未证明ICL必须依赖它。

表6把“可读出”与“被使用”区分开。将vt直接经输出层解码，常能看到任务词，例如Country-Capital解码出各国首都。作者再优化出解码分布与前100个词或全部词相匹配的向量（式6），KL散度接近零。反义词任务中，零样本准确率在vt下为48.2 ± 2.0%，匹配前100词为4.8 ± 2.0%，匹配全部词为39.6 ± 2.6%。可读的词表信息并不能完全解释其因果作用。

### 假设和局限

部分结论属于作者的解释。作者把后层效应接近零解读为任务依赖中间层的非线性计算（附录A）。另一种较简单的解释是，跨层相加注意力头输出依赖残差空间在相邻层间共享的假设，其依据是层可互换的观察（附录B），离源层较远时该假设可能失效。失败案例同样存在。图12显示在GPT-J中，Lowercase-First-Letter、Person-Sport、Synonym与Sentiment几乎不受影响。

### 和「SMT / 涌现」课题的关系

和 A19 对读。先固定提取位置，再换任务、词汇和目标查询。若只换词表就失效，向量可能传递了答案分布。若还能把相反操作的效果迁移到新输入，才有更强的证据支持规则复用。

### 可以动手的小实验

本笔记提出的实验，尚未执行。我们询问Next-Item与Previous-Item是否只差一个共享的“方向”潜变量，因为两者输出词大量重合（图27）。在GPT-J第9层，把α·v_next + (1−α)·v_prev加到Sunday这类边界零样本查询上，α从0扫到1。对照组按相同范数混合式6的全词表重建向量。指标为“下一个”与“上一个”答案比例及Δlogprob（式17）。若仅函数向量出现急剧切换，提示存在超出词表的类别变量。若两条曲线相近，则输出统计可能已足够。

### 阅读指引

先看图 1，再读第 5 页表 2 的筛选条件和第 7–8 页表 6 的词表对照。

### 术语表

因果中介分析 Causal mediation analysis · 通过替换组件输出测量它对行为的影响。

函数向量 Function vector · 从上下文中提取、可在另一输入中调用任务的激活方向。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)
