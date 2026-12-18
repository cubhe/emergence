# D09｜Feucht et al. 2026｜Arithmetic in the Wild: Llama uses Base-10 Addition to Reason About Cyclic Concepts｜Llama 如何用十进制加法推理周期概念

> Notion 原页：https://www.notion.so/43951f3253a9813c805feaf6917fd4a6

> 🧭 **日历推算为何要先做十进制加法？**  Why does Llama add in base 10 to count months?

**Arithmetic in the Wild: Llama uses Base-10 Addition to Reason About Cyclic Concepts**  ·  arXiv 2026

Sheridan Feucht, Tal Haklay, Usha Bhalla, Daniel Wurgaft, Can Rager, Raphaël Sarfati, Jack Merullo, Thomas McGrath, Owen Lewis, Ekdeep Singh Lubana, Thomas Fel, Atticus Geiger

**原文**  [arXiv 2605.01148](https://arxiv.org/abs/2605.01148)　·　[PDF](https://arxiv.org/pdf/2605.01148)

**形式**　中英双语精读 2 页，另附英文原文 62 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `D09-feucht-2026-arithmetic.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `D09-Original.pdf`* — Arithmetic in the Wild: Llama uses Base-10 Addition to Reason About Cyclic Concepts （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 日历推算为何要先做十进制加法？</summary>

**直觉与问题 · Question**　原文 1, 3 页

问Llama-3.1-8B“八月之后六个月是几月”。它对月份的表征呈圆环状，人们自然以为它会在12格的表盘上转六步。作者却认为，模型先在普通数字空间算出6+8=14，再在较深层把14映射为二月。论文追问的是，表征的几何结构是否决定了使用它的计算。

Ask Llama-3.1-8B what month comes six months after August. Its month representations lie on a circle, so one might expect a rotation of six steps on a 12-month dial. The authors instead argue that the model first adds 6+8=14 in ordinary number space and then maps 14 to February in later layers. The paper asks whether the geometry of a representation dictates the computation that uses it.

**研究方法 · Method**　原文 2–3 页

分布式对齐搜索（DAS）在残差流中学习一个k维子空间R，使两条提示交换该子空间后，即h=h_o+R(Rᵀh_c−Rᵀh_o)，输出按假设的因果模型改变，以交换干预准确率（IIA）衡量。各任务分开训练后，输入概念与偏移量在第18层MLP前可修补，输出概念在其后可修补（图2）。

Distributed alignment search (DAS) learns a k-dimensional subspace R of the residual stream. Swapping that subspace between two prompts, h=h_o+R(Rᵀh_c−Rᵀh_o), should change the output as a hypothesized causal model predicts. Success is scored by interchange intervention accuracy (IIA). With DAS trained separately for each task, input concept and offset are patchable before the layer 18 MLP, and the output concept becomes patchable after it (Figure 2).

**关键证据 · Evidence**　原文 4–5 页

图5最有说服力。在第18层把月份提示的共享子空间修补进a+b=提示，模型在超过60%的样例中输出预测的取模前之和（计入114这类+100回声），且从未输出月份。对模型答错的月份提示，修补后有63%的干预显露出正确的和。这指向一个中间和，而后续映射可能出错。

Figure 5 gives the sharpest test. Patching the shared subspace from a months prompt into an a+b= prompt at layer 18 makes the model output the predicted pre-modulo sum in over 60% of examples. This count includes +100 echoes such as 114 for 14, and the patch never makes the model output a month. For months prompts the model answered wrongly, the correct sum surfaced in 63% of interventions. This points to an intermediate sum that the later mapping can mishandle.

**再看一步 · Second result**　原文 8, 10 页

第5节在第18层MLP找到28个神经元，约占该层0.2%。将其置零后加法准确率由95%降至24%，只保留它们仍有86%（表6）。它们按2至100的不同周期分簇，各自写入对应的傅里叶平面（图8）。消融两个奇偶神经元会让月份预测偏向奇偶性错误的邻近答案（图11），说明多个周期使答案更精确。

Section 5 identifies 28 layer-18 MLP neurons, about 0.2% of that layer. Zero-ablating them drops addition accuracy from 95% to 24%, and keeping only these neurons retains 86% (Table 6). They form clusters with periods from 2 to 100, and each cluster writes to its matching Fourier plane (Figure 8). Ablating two parity neurons shifts month predictions toward neighbors with the wrong parity (Figure 11), which suggests that multiple periods sharpen the answer.

**结论边界 · Limits**　原文 3, 45 页

第18层不见圆环的结论依赖在前五个主成分内拟合的圆形探针，若圆环是非线性的或分布在更多维度上，就可能被漏掉（图3）。傅里叶引导需要缩放因子α = 10，且在“一月之后三个月”等提示上失败（图38）。星期任务还需临时设定+4对齐（附录E），从和到概念的映射也尚未分析。

The claim that no circle appears at layer 18 rests on circular probes fit within the top five principal components. A circle that is nonlinear or spread over more dimensions could therefore be missed (Figure 3). Fourier steering needed a scaling factor of α = 10 and failed on some prompts, such as three months after January (Figure 38). Weekdays also required an ad hoc +4 alignment (Appendix E), and the authors leave the mapping from sum to concept unanalyzed.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。同一加法器能服务月份、星期、小时和数字，是因为各任务先把输入转成共享的数字编码，再由任务专属的读出恢复循环。复用因此需要公共的中间格式和独立的映射，绕回错误恰出在映射一环。学习新的循环领域或许只需新增读出。此处的共享子空间并不表明大脑以同样方式复用运算。

Our interpretation. One adder can serve months, weekdays, hours and digits because each task first converts its inputs into a shared numeric code, and a task-specific readout then restores the cycle. Reuse therefore needs a common intermediate format plus a separate mapping, and wrap-around errors arise in that mapping. Learning a new cyclic domain might only require a new readout. The shared subspaces found in this model do not show that brains reuse operations in the same way.

</details>

### 一句话结论

在文中考察的 Llama 模型和任务中，某些周期问题先借助十进制加法得到中间和，再把和映回月份等周期标签。

### 这篇在回答什么问题

问Llama-3.1-8B“八月之后六个月是几月”。它对月份的表征呈圆环状，人们自然以为它会在12格的表盘上转六步。作者却认为，模型先在普通数字空间算出6+8=14，再在较深层把14映射为二月。论文追问的是，表征的几何结构是否决定了使用它的计算。

### 核心想法和方法

分布式对齐搜索（DAS）在残差流中学习一个k维子空间R，使两条提示交换该子空间后，即h=h_o+R(Rᵀh_c−Rᵀh_o)，输出按假设的因果模型改变，以交换干预准确率（IIA）衡量。各任务分开训练后，输入概念与偏移量在第18层MLP前可修补，输出概念在其后可修补（图2）。

### 关键结果

图5最有说服力。在第18层把月份提示的共享子空间修补进a+b=提示，模型在超过60%的样例中输出预测的取模前之和（计入114这类+100回声），且从未输出月份。对模型答错的月份提示，修补后有63%的干预显露出正确的和。这指向一个中间和，而后续映射可能出错。

第5节在第18层MLP找到28个神经元，约占该层0.2%。将其置零后加法准确率由95%降至24%，只保留它们仍有86%（表6）。它们按2至100的不同周期分簇，各自写入对应的傅里叶平面（图8）。消融两个奇偶神经元会让月份预测偏向奇偶性错误的邻近答案（图11），说明多个周期使答案更精确。

### 假设和局限

第18层不见圆环的结论依赖在前五个主成分内拟合的圆形探针，若圆环是非线性的或分布在更多维度上，就可能被漏掉（图3）。傅里叶引导需要缩放因子α = 10，且在“一月之后三个月”等提示上失败（图38）。星期任务还需临时设定+4对齐（附录E），从和到概念的映射也尚未分析。

### 和「SMT / 涌现」课题的关系

第 5 节反例把几何与更新分开。这里给出一个真实语言模型中的对应情形，输入输出有周期，执行中间步骤的回路却可跨周期任务使用。

### 延伸解读

以下为我们的解读。同一加法器能服务月份、星期、小时和数字，是因为各任务先把输入转成共享的数字编码，再由任务专属的读出恢复循环。复用因此需要公共的中间格式和独立的映射，绕回错误恰出在映射一环。学习新的循环领域或许只需新增读出。此处的共享子空间并不表明大脑以同样方式复用运算。

### 阅读指引

从图 5 的中间和开始，回读如何选共享子空间。再看表 6 和图 11 如何分别考察整体消融与特定周期的错误。

### 术语表

cyclic concept　周期概念，如按年重复的月份。

causal abstraction　因果抽象，比较网络内部干预与高层算法步骤。

Fourier feature　傅里叶特征，用周期分量表示数值规律。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981689503c5ade95861ab)
