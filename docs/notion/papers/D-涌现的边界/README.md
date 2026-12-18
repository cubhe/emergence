# D｜涌现的边界

> Notion 原页：https://www.notion.so/43951f3253a9814a8656c7d01f566d50

可以先读 [D04 的 Othello-GPT](D04-Li-et-al-2023.md)，看只读棋谱的模型能否学到棋盘。再读 D01 的世界模型评估、D02 的归纳偏置探针和 D03 的信念状态几何，比较“读得出”“用得上”和“预测未来时保留了哪些区别”。

本组论文编号为 D01、D02……，正文里互相引用也这样写。

接着读 D05 的雅可比透镜、D06 的训练检查点和 D07 的思维语言边界。D05 与 D06 合起来区分了读出概念、改变答案和跨任务调用；D07 则从认知哲学角度说明话语式工作空间不限于陈述真值命题，还包含参与推论后果关系的疑问与指令结构。  推导见 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md) 第 10 节。

D16–D19 连接自监督冗余削减、稀疏探针与神经缩放律：D16（Barlow Twins）展示固定主干维度下继续扩大非线性投影头仍能提升表征，D17 在 Pythia 70M–6.9B 中实证早期层多义叠加与随规模并行的量化涌现和特征分裂，D18 与 D19 则建立叠加态干扰导出稳健 $1/m$ 宽度缩放律及部分-完整表征连续相变的解析框架。后续新增的 D26–D28 进一步推进容量与规模分化问题：D26（NeurIPS 2026）在最大 30B 语言与 5B 视觉模型中揭示跨模型 Rosetta 神经元的亚线性幂律与选择性极化效应，D27（ICML 2026）通过固定参数扩张将「神经元数、参数量与表征维度」解耦，D28 则提供从 283K 起步的 JEPA 编码器保函数渐进扩容实验框架。与 G06、G18–G24、G28 的统一推导见 [From Redundancy to Emergence｜从冗余到涌现：神经元扩张、表征干扰与 Scaling Laws](../../discussions/From-Redundancy-to-Emergence.md) 及 [💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md) 第 12–13 节。

**关系到复用与信念几何**　建议先读 D20–D22（接续 D04）：D20 证明代码大模型在共享后缀形成可加解耦且可跨语言组合复用的抽象程序表征，D21 通过因果抽象与激活修补揭示 Llama 3.1 405B 同时运行前瞻与回溯双组合推理机制，D22 系统消融证明数据多样性而非 Transformer 架构偏置主导符号机制涌现。再读 D23–D25（接续 D03）：D23 建立 GHMM 多因子正交子空间直和分解，D24 推广到闭环反馈交互智能体的张量积因子化信念与粗粒化维度反转，D25 则在真实开源 LLM 上验证上下文信念状态几何及其因果操控。

- 📄 [D01｜Vafa et al. 2024｜Evaluating the World Model Implicit in a Generative Model｜评估生成模型中隐含的世界模型](D01-Vafa-et-al-2024.md)
- 📄 [D02｜Vafa et al. 2025｜What Has a Foundation Model Found? Using Inductive Bias to Probe for World Models｜基础模型究竟学到了什么？用归纳偏置探测世界模型](D02-Vafa-et-al-2025.md)
- 📄 [D03｜Shai et al. 2024｜Transformers Represent Belief State Geometry in Their Residual Stream｜Transformer 在残差流中表征信念状态几何](D03-Shai-et-al-2024.md)
- 📄 [D04｜Li et al. 2023｜Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task｜涌现的世界表征：在合成任务上探究序列模型](D04-Li-et-al-2023.md)
- 📄 [D05｜Gurnee et al. 2026｜Verbalizable Representations Form a Global Workspace in Language Models｜语言模型中可言说的表征如何形成全局工作空间](D05-Gurnee-et-al-2026.md)
- 📄 [D06｜Dabir et al. 2026｜Verbalizable Representations Emerge Before Workspace Functions in Language Models｜在语言模型中，可言说的表征先于工作空间功能出现](D06-Dabir-et-al-2026.md)
- 📄 [D07｜Murillo Vargas 2026｜How Language-Like is the Language of Thought?｜思维语言究竟有多像语言？](D07-Murillo-Vargas-2026.md)
- 📄 [D08｜Engels et al. 2025｜Not All Language Model Features Are One-Dimensionally Linear｜语言模型中的特征可以是多维的](D08-Engels-et-al-2025.md)
- 📄 [D09｜Feucht et al. 2026｜Arithmetic in the Wild: Llama uses Base-10 Addition to Reason About Cyclic Concepts｜Llama 如何用十进制加法推理周期概念](D09-Feucht-et-al-2026.md)
- 📄 [D10｜Gupta et al. 2026｜Spokes, not a Ring: Revisiting the Weekday Manifold in Language Models｜重新审视语言模型的星期流形](D10-Gupta-et-al-2026.md)
- 📄 [D11｜Desai & Pendharkar 2026｜Artificial Unintelligence? Operation Mismatch Limits Circuits' Use of Shared Representational Structure｜操作不匹配如何限制回路复用共享表征](D11-Desai-Pendharkar-2026.md)
- 📄 [D12｜Kirillov et al. 2023｜Segment Anything｜SAM 如何根据提示分割图像中的对象](D12-Kirillov-et-al-2023.md)
- 📄 [D13｜Yang et al. 2024｜Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data｜Depth Anything 如何利用大规模无标注数据学习深度](D13-Yang-et-al-2024.md)
- 📄 [D14｜Caron et al. 2021｜Emerging Properties in Self-Supervised Vision Transformers｜自监督视觉 Transformer 中涌现的性质](D14-Caron-et-al-2021.md)
- 📄 [D15｜Assran et al. 2023｜Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture｜用联合嵌入预测架构进行图像自监督学习](D15-Assran-et-al-2023.md)
- 📄 [D16｜Zbontar et al. 2021｜Barlow Twins: Self-Supervised Learning via Redundancy Reduction｜Barlow Twins：通过冗余削减进行自监督学习](D16-Zbontar-et-al-2021.md)
- 📄 [D17｜Gurnee et al. 2023｜Finding Neurons in a Haystack: Case Studies with Sparse Probing｜大海捞针找神经元：基于稀疏探针的案例研究](D17-Gurnee-et-al-2023.md)
- 📄 [D18｜Liu, Liu & Gore 2025｜Superposition Yields Robust Neural Scaling｜表征叠加产生稳健的神经缩放律](D18-Liu-Liu-Gore-2025.md)
- 📄 [D19｜Guo, Liu & Gore 2026｜Emergent Phases of Superposition: From Partial to Full Representation｜表征叠加的涌现相变：从部分表征到完整表征](D19-Guo-Liu-Gore-2026.md)
- 📄 [D20｜Christensen et al. 2026｜LLMs program using Reusable and Composable Abstract Representations｜大语言模型使用可复用且可组合的抽象表征进行编程](D20-Christensen-et-al-2026.md)
- 📄 [D21｜Han et al. 2026｜Language models use both proactive and retroactive mechanisms to make compositional inferences｜大语言模型同时使用前瞻与回溯机制进行组合推理](D21-Han-et-al-2026.md)
- 📄 [D22｜Li & Webb 2026｜What drives the emergence of symbolic mechanisms in large language models?｜是什么驱动了大语言模型中符号机制的涌现？](D22-Li-Webb-2026.md)
- 📄 [D23｜Shai et al. 2026｜Transformers learn factored representations｜Transformer 学习因子化表征](D23-Shai-et-al-2026.md)
- 📄 [D25｜Balcells et al. 2026｜Large Language Models Develop Belief State Geometry In-Context｜大语言模型在上下文中形成信念状态几何](D25-Balcells-et-al-2026.md)
- 📄 [D24｜Ehrlich et al. 2026｜Beliefs in feedback: Factored representations of interacting agents in transformers｜反馈中的信念：Transformer 对交互智能体的因子化表征](D24-Ehrlich-et-al-2026.md)
- 📄 [D26｜Dravid et al. 2026｜Neuron Populations Exhibit Divergent Selectivity with Scale｜神经元群体随规模呈现分化的选择性](D26-Dravid-et-al-2026.md)
- 📄 [D27｜Kong et al. 2026｜Expand Neurons, Not Parameters｜扩张神经元，而非参数](D27-Kong-et-al-2026.md)
- 📄 [D28｜Berenz 2026｜Successive Capacity Growth: Task-Complexity-Driven Width and Depth Expansion for Vision Transformer Encoders in JEPA World Models｜渐进式容量增长：JEPA 世界模型中由任务复杂度驱动的视觉 Transformer 编码器宽度与深度扩张](D28-Berenz-2026.md)
