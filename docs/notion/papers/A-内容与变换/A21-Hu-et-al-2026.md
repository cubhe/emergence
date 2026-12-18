# A21｜Hu et al. 2026｜Language Models Represent and Transform Concepts with Shared Geometry｜语言模型表征和变换概念时共享的几何结构

> Notion 原页：https://www.notion.so/43951f3253a981419352e33d8e587e55

> 🧭 **上下文如何移动概念，各模型移动方式相同吗？**  Does context move concepts the same way across language models?

**Language Models Represent and Transform Concepts with Shared Geometry**  ·  arXiv 2026

Zhimin Hu, Lanhao Niu, Sashank Varma

**原文**  [arXiv 2607.04525](https://arxiv.org/abs/2607.04525)　·　[PDF](https://arxiv.org/pdf/2607.04525)

**形式**　中英双语精读 2 页，另附英文原文 15 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `A21-hu-2026-shared-geometry.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A21-Original.pdf`* — Language Models Represent and Transform Concepts with Shared Geometry （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 上下文如何移动概念，各模型移动方式相同吗？</summary>

**直觉与问题 · Question**　原文 1–2 页

作者追问，语言模型中的概念是否是一个固定向量。设想把“地毯”和“信念”这类词先放进中性提示句，再放进描述感官属性的提示句，词的隐藏状态都会移动。图1显示这类位移在不同词之间大小与方向各异。论文主张这种差异有语义组织，且概念及其位移的相对几何在六个模型家族间共享。

The authors ask whether a concept in a language model is a fixed vector. Imagine placing words such as carpet or belief first in a neutral prompt, then in a prompt about sensory properties. Each word's hidden state shifts. Figure 1 shows that these shifts differ in size and direction across words. The paper claims the differences are semantically organized and that relational geometry of concepts and shifts is shared across six model families.

**研究方法 · Method**　原文 2–3 页

每个词w在其词元位置读取某层隐藏状态。式4定义位移φ(w,τ) = r(w,τ) − r(w,τ0)，即五种框架模板之一下的状态减去中性模板τ0下的状态。全体词的位移构成向量场。作者用无偏CKA比较两模型的成对相似结构，它不受旋转与缩放影响。他们还用主子空间间的Grassmann距离比较方向，两者都经200次置换校准。

Each word w is read out at its token position. Eq. 4 defines the displacement φ(w,τ) = r(w,τ) − r(w,τ0), which subtracts the state in the neutral template τ0 from the state in one of five framing templates. Across words these arrows form a vector field. Models are compared with unbiased CKA, which matches pairwise similarity patterns despite rotation or scaling, and with Grassmann distance between principal subspaces. Both are calibrated by 200 permutations.

**关键证据 · Evidence**　原文 6–7 页

图4检验迁移。词表按80/20划分，目标模型中测试词的位移由其训练词位移加权求和来预测，权重取自Qwen2.5-7B位移间的余弦相似度（式12）。在Llama3.1-8B、Ministral3-8B与Gemma2-9B的25%、50%、75%深度上，幅值秩相关与去均值后的残差余弦均为正，打乱权重与高斯基线接近零。这说明关系结构跨模型携带预测信息。

Figure 4 tests transfer. Words are split 80/20. A held-out word's displacement in a target model is predicted as a weighted sum of training displacements in that target, with weights from cosine similarities among Qwen2.5-7B displacements (Eq. 12). For Llama3.1-8B, Ministral3-8B and Gemma2-9B at 25%, 50% and 75% depth, magnitude rank correlation and mean-removed residual cosine are positive, while shuffled-weight and Gaussian baselines sit near zero.

**再看一步 · Second result**　原文 4–5 页

表1显示位移的变异与词汇属性相关。在四个模型和三个深度上，词汇密度（Word2Vec中与其他词的平均余弦相似度）与位移幅值的Spearman ρ介于−0.22与−0.32之间，具体性与方向偏离的ρ介于−0.21与−0.41之间，均p < 0.001。图6中第一主成分仅解释0.073至0.146的位移方差，因此单一引导向量会丢掉有结构的残差。

Table 1 shows the variation tracks lexical properties. Across four models and three depths, lexical density, the mean cosine similarity to other words in Word2Vec, correlates with displacement magnitude at Spearman ρ between −0.22 and −0.32. Concreteness correlates with directional deviation at ρ between −0.21 and −0.41, all p < 0.001. The first principal component (Fig. 6) explains only 0.073 to 0.146 of displacement variance. A single steering vector thus leaves a structured residual.

**结论边界 · Limits**　原文 5, 8 页

证据属于相关性且依赖模板。图3中与Qwen2.5-32B的变换场CKA随MMLU变化的相关为r = 0.779（p < 0.001），强于随规模的r = 0.314（p = 0.236）。但作者承认能力与训练数据质量可能混杂。文中没有干预检验模型下游是否使用这些位移。五个固定英语模板、基座解码器模型与中间层也限定了结论，视觉模型尚未检验。

The evidence is correlational and template-based. In Figure 3, transformation-field CKA with Qwen2.5-32B tracks MMLU at r = 0.779, p < 0.001, more strongly than size at r = 0.314, p = 0.236. The authors note that capability and training-data quality may be confounded. No intervention tests whether models use these displacements downstream. Five fixed English templates, base decoder-only models and intermediate layers also bound the claims, and vision models remain untested.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。式12把某种上下文框架当作一种操作，借用近邻词的位移即可施加到新词上。这提示跨情境复用更依赖项目间关系的保持，较少依赖单一共享方向。就可塑性而言，学到新项目与近邻的关系或许就足以继承该操作。不过这种可预测性并不表明模型或大脑真的执行该操作，也不表明它可被线性读出。

Our interpretation. The transport in Eq. 12 treats a context framing as an operation applied to a new word by borrowing its neighbors' shifts. That suggests reuse depends on preserved relations among items more than on one shared direction. For plasticity, learning a new item's relations could then suffice to inherit the operation. Such predictability does not show that a model or brain applies the operation, nor that it is linearly decodable.

</details>

### 一句话结论

上下文对不同概念造成的位移具有可迁移的统计结构。用一个模型估出的位移关系，能帮助预测另一模型中留出的词如何移动。

### 这篇在回答什么问题

作者追问，语言模型中的概念是否是一个固定向量。设想把“地毯”和“信念”这类词先放进中性提示句，再放进描述感官属性的提示句，词的隐藏状态都会移动。图1显示这类位移在不同词之间大小与方向各异。论文主张这种差异有语义组织，且概念及其位移的相对几何在六个模型家族间共享。

### 核心想法和方法

每个词w在其词元位置读取某层隐藏状态。式4定义位移φ(w,τ) = r(w,τ) − r(w,τ0)，即五种框架模板之一下的状态减去中性模板τ0下的状态。全体词的位移构成向量场。作者用无偏CKA比较两模型的成对相似结构，它不受旋转与缩放影响。他们还用主子空间间的Grassmann距离比较方向，两者都经200次置换校准。

### 关键结果

图4检验迁移。词表按80/20划分，目标模型中测试词的位移由其训练词位移加权求和来预测，权重取自Qwen2.5-7B位移间的余弦相似度（式12）。在Llama3.1-8B、Ministral3-8B与Gemma2-9B的25%、50%、75%深度上，幅值秩相关与去均值后的残差余弦均为正，打乱权重与高斯基线接近零。这说明关系结构跨模型携带预测信息。

表1显示位移的变异与词汇属性相关。在四个模型和三个深度上，词汇密度（Word2Vec中与其他词的平均余弦相似度）与位移幅值的Spearman ρ介于−0.22与−0.32之间，具体性与方向偏离的ρ介于−0.21与−0.41之间，均p < 0.001。图6中第一主成分仅解释0.073至0.146的位移方差，因此单一引导向量会丢掉有结构的残差。

### 假设和局限

证据属于相关性且依赖模板。图3中与Qwen2.5-32B的变换场CKA随MMLU变化的相关为r = 0.779（p < 0.001），强于随规模的r = 0.314（p = 0.236）。但作者承认能力与训练数据质量可能混杂。文中没有干预检验模型下游是否使用这些位移。五个固定英语模板、基座解码器模型与中间层也限定了结论，视觉模型尚未检验。

### 和「SMT / 涌现」课题的关系

第 4 节提出用变换来研究表征。这里已经出现了跨模型位移预测的证据，但仍需区分可预测的位移和可以移植的计算。可接着读 D11。

### 延伸解读

以下为我们的解读。式12把某种上下文框架当作一种操作，借用近邻词的位移即可施加到新词上。这提示跨情境复用更依赖项目间关系的保持，较少依赖单一共享方向。就可塑性而言，学到新项目与近邻的关系或许就足以继承该操作。不过这种可预测性并不表明模型或大脑真的执行该操作，也不表明它可被线性读出。

### 阅读指引

先看表 1 中位移与词汇属性的关系，再对照式 12 和图 4 的留出词预测。注意哪些位移来自目标模型。

### 术语表

concept manifold　概念流形，同一概念在多种语境中的表示集合。

displacement　位移，同一概念在不同条件下表示的差向量。

held-out concepts　留出概念，不参与拟合的测试词。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981acac93de5f69773f70)
