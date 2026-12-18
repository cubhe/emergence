# A23｜Brown et al. 2026｜Unbundling Multimodal Vision Encoding｜拆解多模态模型中视觉编码的作用

> Notion 原页：https://www.notion.so/43951f3253a9810fbc6bf033e5a9ff9f

> 🧭 **视觉编码器真正贡献的是哪一部分？**  Which part of a vision encoder actually helps multimodal models?

**Unbundling Multimodal Vision Encoding**  ·  arXiv 2026

Ellis Brown, Chris Hoang, Shengyi Qian, Shang-Wen Li, Mike Lewis, Marjan Ghazvininejad, Luke Zettlemoyer, Lucas Beyer, Mengye Ren, Jakob Verbeek, Saining Xie, Hu Xu

**原文**  [arXiv 2611.17334](https://arxiv.org/abs/2611.17334)　·　[PDF](https://arxiv.org/pdf/2611.17334)

**形式**　中英双语精读 2 页，另附英文原文 53 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `A23-brown-2026-vision-encoding.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `A23-Original.pdf`* — Unbundling Multimodal Vision Encoding （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 视觉编码器真正贡献的是哪一部分？</summary>

**直觉与问题 · Question**　原文 1, 3 页

作者把视觉编码器拆成三个选择，即上游预训练的视觉先验、只供视觉token使用的专用参数，以及这些参数位于视觉与文本交互之前。设想把编码器的0.4B参数改作无编码器模型的共享骨干参数，它能追上吗？作者报告不能，而总计算量相同时，从零训练的编码器与预训练编码器相当。

The paper argues that a vision encoder packages three separable choices, a prior from upstream pretraining, parameters used only by vision tokens, and placement of those parameters before vision and text interact. A useful puzzle follows. If an encoder-free model receives the encoder's 0.4B parameters as shared backbone weights, does it catch up? The authors report it does not, while a from-scratch encoder matches pretrained ones at equal total compute.

**研究方法 · Method**　原文 5, 8 页

所有组件均在共同数据上从零训练，按全生命周期计算量C=ΣC_s比较，即各训练阶段（含编码器预训练）FLOPs之和（式1）。in-fusion在选定骨干层加视觉专用权重，P(z_i)=W_P z_i+m_i ΔW_P z_i，视觉token的m_i为1（式2）。

Every component, the language backbone included, is trained from scratch on common data. Recipes are compared at matched lifetime compute, C = ΣC_s, the FLOPs summed over all training stages including encoder pretraining (Eq. 1). The in-fusion recipe adds vision-only weights to selected backbone layers, P(z_i) = W_P z_i + m_i ΔW_P z_i, where m_i equals 1 for vision tokens (Eq. 2).

**关键证据 · Evidence**　原文 7 页

表2中，1.7B骨干、2.6×10²¹生命周期FLOPs下，从零编码器Avg VQA为44.4%，无编码器为39.0%。把0.4B参数加为共享宽度、深度或两者后仅38.6–38.8%，Avg Text升至51.2–51.4%。此条件下预算专供视觉对VQA更有益。

In Table 2, with a 1.7B backbone at 2.6×10²¹ lifetime FLOPs, the scratch encoder reaches 44.4% Avg VQA and encoder-free 39.0%. Adding the encoder's 0.4B parameters as shared width, depth, or both yields only 38.6–38.8%, while Avg Text rises to 51.2–51.4%. Under these conditions, the same budget helps VQA more when reserved for vision tokens.

**再看一步 · Second result**　原文 11, 32 页

图8中，1.7B骨干多模态训练固定2.7×10²¹FLOPs，MetaCLIP预训练从1.4增至9.0×10²¹FLOPs，ImageNet线性探针精度由80.4%升至84.4%，Avg VQA却以最短预训练最高（43.2%对41.6%）。可读性提高未带来VQA提升。

In Figure 8, multimodal training on a 1.7B backbone is fixed at 2.7×10²¹ FLOPs while MetaCLIP pretraining grows from 1.4 to 9.0×10²¹ FLOPs. ImageNet linear-probe accuracy rises from 80.4% to 84.4%, yet Avg VQA is highest after the shortest pretraining, 43.2% versus 41.6% (Table 18). Better linear readability did not yield better VQA here.

**结论边界 · Limits**　原文 35, 36 页

无编码器劣势依赖条件。分层MLP补丁嵌入把640×640图像压缩成同样256个token时，Avg VQA与从零编码器同为40.2%，224×224时却比默认嵌入低3.1分（表21）。把编码器学习率降至0.01×会抹去大部分优势（表22）。额外数据预训练的编码器未测。

The encoder-free deficit depends on conditions. A hierarchical MLP patch embedding matches the scratch encoder at 40.2% Avg VQA when it compresses 640×640 images into the same 256 tokens, yet scores 3.1 points below the default embedding at 224×224 (Table 21). Lowering the encoder's learning rate to 0.01× erases most of its lead (Table 22). Encoders pretrained on extra data were not tested.

**延伸解读 · Commentary**　本笔记

我们的解读。专用参数、训练目标和计算分配都可能改变视觉信息的可用性。延长对比预训练提高了分类可读性，问答却未获益。图 18 里，图像描述损失与平均视觉问答表现相关（r = −0.96）。这个相关性没有直接测量隐藏状态的预测几何。

Our interpretation. Dedicated parameters, objectives and compute allocation can all change access to visual information. Longer contrastive pretraining improved linear classification while VQA failed to improve. Caption loss tracked average VQA performance (r = −0.96, Figure 18). This correlation leaves the predictive geometry of the hidden states unmeasured.

</details>

### 一句话结论

在控制训练开销的多模态比较中，视觉专用参数的配置会影响问答性能。更强的图像分类读出未必带来更好的视觉问答。

### 这篇在回答什么问题

作者把视觉编码器拆成三个选择，即上游预训练的视觉先验、只供视觉token使用的专用参数，以及这些参数位于视觉与文本交互之前。设想把编码器的0.4B参数改作无编码器模型的共享骨干参数，它能追上吗？作者报告不能，而总计算量相同时，从零训练的编码器与预训练编码器相当。

### 核心想法和方法

所有组件均在共同数据上从零训练，按全生命周期计算量C=ΣC_s比较，即各训练阶段（含编码器预训练）FLOPs之和（式1）。in-fusion在选定骨干层加视觉专用权重，P(z_i)=W_P z_i+m_i ΔW_P z_i，视觉token的m_i为1（式2）。

### 关键结果

表2中，1.7B骨干、2.6×10²¹生命周期FLOPs下，从零编码器Avg VQA为44.4%，无编码器为39.0%。把0.4B参数加为共享宽度、深度或两者后仅38.6–38.8%，Avg Text升至51.2–51.4%。此条件下预算专供视觉对VQA更有益。

图8中，1.7B骨干多模态训练固定2.7×10²¹FLOPs，MetaCLIP预训练从1.4增至9.0×10²¹FLOPs，ImageNet线性探针精度由80.4%升至84.4%，Avg VQA却以最短预训练最高（43.2%对41.6%）。可读性提高未带来VQA提升。

### 假设和局限

无编码器劣势依赖条件。分层MLP补丁嵌入把640×640图像压缩成同样256个token时，Avg VQA与从零编码器同为40.2%，224×224时却比默认嵌入低3.1分（表21）。把编码器学习率降至0.01×会抹去大部分优势（表22）。额外数据预训练的编码器未测。

### 和「SMT / 涌现」课题的关系

和 A22 对读，先分清独立编码器、视觉专用参数和额外预训练。再把图 8 对应到讨论里的三个层次，能读出类别只回答了第一个问题。

### 延伸解读

我们的解读。专用参数、训练目标和计算分配都可能改变视觉信息的可用性。延长对比预训练提高了分类可读性，问答却未获益。图 18 里，图像描述损失与平均视觉问答表现相关（r = −0.96）。这个相关性没有直接测量隐藏状态的预测几何。

### 阅读指引

从式 1 确定计算量口径，再读表 2 的参数分配。沿图 8 看分类与问答如何分离，最后看表 21、22 的分辨率和学习率条件。

### 术语表

lifecycle FLOPs　包含预训练在内的各阶段浮点运算总量。

in-fusion　在主干内部给视觉词元配置额外权重。

VQA　根据图像回答自然语言问题。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981e28379c36ac32f395d)
