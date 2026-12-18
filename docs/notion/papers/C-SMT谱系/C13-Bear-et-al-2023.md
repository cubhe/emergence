# C13｜Bear et al. 2023｜Unifying (Machine) Vision via Counterfactual World Modeling｜用反事实世界建模统一机器视觉

> Notion 原页：https://www.notion.so/43951f3253a98114afaad0f44c51c679

> 🧭 **扰动一个预测器能读出光流与物体吗？**  Can poking a video predictor reveal flow, objects and depth?

**Unifying (Machine) Vision via Counterfactual World Modeling**  ·  arXiv 2023

Daniel M. Bear, Kevin Feigelis, Honglin Chen, Wanhee Lee, Rahul Venkatesh, Klemen Kotar, Alex Durango, Daniel L. K. Yamins

**原文**  [arXiv 2306.01828](https://arxiv.org/abs/2306.01828)　·　[PDF](https://arxiv.org/pdf/2306.01828)

**形式**　中英双语精读 2 页，另附英文原文 22 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `C13-bear-2023-counterfactual-world-modeling.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `C13-Original.pdf`* — Unifying (Machine) Vision via Counterfactual World Modeling （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 扰动一个预测器能读出光流与物体吗？</summary>

**直觉与问题 · Question**　原文 1, 3 页

这篇论文主张，一个只用无标签视频训练的预测网络Ψ，经“反事实提示”即可零样本给出光流、遮挡、物体分割和相对深度。设想在马身上点一个小色块，再让模型预测下一帧，色块会随马移动吗？作者提出，比较模型对真实输入与轻微改动输入的预测，是读取这类视觉量的通用接口。

The paper claims that one prediction network Ψ, trained only on unlabeled video, can be prompted zero-shot to yield optical flow, occlusion, object segments and relative depth. Picture a small coloured dot painted on a horse. If the model predicts the next frame, does the dot travel with the horse? The authors propose that comparing predictions on real versus slightly altered inputs is a general interface to such visual quantities.

**研究方法 · Method**　原文 4–5 页

关键一步是结构化遮蔽。输入是一对时间相近的RGB帧，第一帧全部可见，第二帧只露出约1%的图块（论文设q=0、p=0.99），网络在像素L2损失下补全其余部分。作者认为这迫使模型推断运动，并把运动信息集中到少数图块中。图块化本身并未丢弃第一帧的任何内容。

The key move is structured masking. The input is a pair of RGB frames close in time. The first frame is fully visible, while only about 1% of second-frame patches are shown (q = 0, p = 0.99), and the network fills in the rest under an L2 pixel loss. The authors argue this forces motion to be inferred and concentrated in a few tokens. Patchifying the frames itself discards no first-frame content.

**关键证据 · Evidence**　原文 9–10 页

图5与算法1给出核心证据。在第一帧某处加一个小扰动，比较Ψ在有无扰动时的输出。光流定义为扰动位置到响应峰值的位移（像素），响应消失则提示遮挡。方程2把这一过程改写为Jacobian的argmax。图5A中马身上的标记随马移动。DAVIS视频没有真值光流，因此证据只是定性的。

Figure 5 and Algorithm 1 carry the core evidence. A small perturbation is added to the first frame and Ψ's outputs with and without it are compared. Flow is the displacement, in pixels, from the perturbed spot to the response peak, and a vanishing response flags occlusion. Equation 2 recasts this as a Jacobian argmax. In Fig. 5A a horse marker moves with the horse. DAVIS lacks ground-truth flow, so evidence is qualitative.

**再看一步 · Second result**　原文 11–12 页

分割随后通过对光流求导得到。算法2平移一个图块来伪造运动，预测下一帧并计算光流，光流非零的像素归入同一个Spelke物体，即一起运动的物质。方程3把亲和度定义为光流对第二帧的导数。图6D与图7B显示，加入一个“停止”图块可分开叠放的物体。因此一个读出可以作为另一个读出的输入。

Segmentation is then obtained by differentiating flow. Algorithm 2 shifts one patch to fake a motion, predicts the next frame and computes flow, and pixels with nonzero flow join one Spelke object, meaning stuff that moves together. Equation 3 defines affinity as the derivative of flow with respect to the second frame. Figs. 6D and 7B show a stopped patch separating stacked objects. So one readout can feed another.

**结论边界 · Limits**　原文 14–16 页

这项方法有几处局限。Ψ只在短时距（<1 s）内有效，在L2损失下，含糊的单图块提示可能产生超出自然图像分布的模糊平均帧。扰动过大或过小同样会造成误导。深度估计假设运动视差近似呈反比关系，并使用RAFT光流。结果可能部分反映了所选提示和光流估计器的作用，文中也未报告真值基准，读出成功不能说明Ψ在内部使用了这些量。

Several limits apply. Ψ works only over short intervals (< 1 s), and under L2 loss an ambiguous single-patch prompt can yield a blurry average frame outside natural images. Overly large or small perturbations also mislead. Depth assumes an approximate inverse parallax relation and uses RAFT flow. Results may partly reflect chosen prompts and the flow estimator, no ground-truth benchmarks are reported, and readout success does not show Ψ uses these quantities internally.

**延伸解读 · Commentary**　本笔记

我们的解读是，这篇论文把四个层次分得较清楚。原始像素图块是输入，Ψ是学到的变换，光流与亲和度是对Ψ求导得到的预测几何，而Spelke物体定义、运动视差关系和“零头动”提示属于任务先验。导数读出表明这些信息可经扰动取得，但既不证明线性可读，也不证明网络内部因果地使用了它们。

In our interpretation, the paper separates four layers fairly cleanly. Raw pixel patches are the input, Ψ is the learned transformation, flow and affinities form a predictive geometry obtained by differentiating Ψ, and the Spelke definition, the parallax relation and the zero-head-motion prompt are task-specified priors. Derivative readouts show the information is reachable through perturbation, yet they establish neither linear readability nor causal internal use.

</details>

对读　[**第 7 小节　不依赖字典的 Lens**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981548fc7dc42d8fc6207)

### 一句话结论

对视频补全模型的输入做局部扰动，追踪输出如何变化，可以构造光流和共同运动区域的读出。

### 这篇在回答什么问题

这篇论文主张，一个只用无标签视频训练的预测网络Ψ，经“反事实提示”即可零样本给出光流、遮挡、物体分割和相对深度。设想在马身上点一个小色块，再让模型预测下一帧，色块会随马移动吗？作者提出，比较模型对真实输入与轻微改动输入的预测，是读取这类视觉量的通用接口。

### 核心想法和方法

关键一步是结构化遮蔽。输入是一对时间相近的RGB帧，第一帧全部可见，第二帧只露出约1%的图块（论文设q=0、p=0.99），网络在像素L2损失下补全其余部分。作者认为这迫使模型推断运动，并把运动信息集中到少数图块中。图块化本身并未丢弃第一帧的任何内容。

### 关键结果

图5与算法1给出核心证据。在第一帧某处加一个小扰动，比较Ψ在有无扰动时的输出。光流定义为扰动位置到响应峰值的位移（像素），响应消失则提示遮挡。方程2把这一过程改写为Jacobian的argmax。图5A中马身上的标记随马移动。DAVIS视频没有真值光流，因此证据只是定性的。

分割随后通过对光流求导得到。算法2平移一个图块来伪造运动，预测下一帧并计算光流，光流非零的像素归入同一个Spelke物体，即一起运动的物质。方程3把亲和度定义为光流对第二帧的导数。图6D与图7B显示，加入一个“停止”图块可分开叠放的物体。因此一个读出可以作为另一个读出的输入。

### 假设和局限

这项方法有几处局限。Ψ只在短时距（<1 s）内有效，在L2损失下，含糊的单图块提示可能产生超出自然图像分布的模糊平均帧。扰动过大或过小同样会造成误导。深度估计假设运动视差近似呈反比关系，并使用RAFT光流。结果可能部分反映了所选提示和光流估计器的作用，文中也未报告真值基准，读出成功不能说明Ψ在内部使用了这些量。

### 和「SMT / 涌现」课题的关系

与第 7 小节最近的一篇。论文改变输入像素，用输出响应的位置推断对应关系。讨论中的 Lens 改变隐藏状态，把不同预测时距上的响应强度汇总起来。求导对象和保留的信息都不同。

### 延伸解读

我们的解读是，这篇论文把四个层次分得较清楚。原始像素图块是输入，Ψ是学到的变换，光流与亲和度是对Ψ求导得到的预测几何，而Spelke物体定义、运动视差关系和“零头动”提示属于任务先验。导数读出表明这些信息可经扰动取得，但既不证明线性可读，也不证明网络内部因果地使用了它们。

### 阅读指引

对照图 5 和式 2，找到扰动位置与响应峰值。再看算法 2 与式 3 的共同运动假设，区分预测器学到的规律和读出过程加入的物体定义。

### 术语表

counterfactual query　主动改变可见条件并比较预测。

optical flow　图像平面上的表观位移场。

Jacobian　输出分量对输入分量的一阶偏导矩阵。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 13 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a98134b008fd7728218401)
