# B09｜Kim et al. 2019｜Generation of stable heading representations in diverse visual scenes｜不同视觉场景中的稳定朝向表征如何形成

> Notion 原页：https://www.notion.so/43951f3253a981c49730e9819b6dc05c

> 🧭 **果蝇如何用新场景校准内部方向？**  How do flies calibrate their compass in a new scene?

**Generation of stable heading representations in diverse visual scenes**  ·  Nature 2019

Sung Soo Kim, Ann M. Hermundstad, Sandro Romani, L. F. Abbott, Vivek Jayaraman

**原文**  [DOI 10.1038/s41586-019-1767-1](https://doi.org/10.1038/s41586-019-1767-1)　·　[PDF](https://www.columbia.edu/cu/neurotheory/Larry/KimNature19.pdf)

**形式**　中英双语精读 2 页，另附英文原文 21 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `B09-kim-2019-heading.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `B09-Original.pdf`* — Generation of stable heading representations in diverse visual scenes （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 果蝇如何用新场景校准内部方向？</summary>

**直觉与问题 · Question**　原文 1–2 页

设想同一只果蝇先在虚拟森林中飞行，再换到虚拟开阔地。罗盘神经元的活动峰在两种场景中都稳定跟随朝向。活动峰与场景之间的夹角称为钉定偏移，它在不同场景和不同果蝇之间差别很大（图1j）。作者认为，这种任意却稳定的偏移源自突触可塑性，它把当前视觉场景映射到同一个航向表征上。

Imagine one fly flying in a virtual forest and then in a virtual open field. Its compass-neuron activity bump tracks each scene stably. The angle between bump and scene, called the pinning offset, differs across scenes and across flies (Fig. 1j). The authors argue this arbitrary but stable offset arises from synaptic plasticity that maps whatever visual scene is present onto a shared heading representation.

**研究方法 · Method**　原文 2–3 页

模型有三部分（图2e–h）。抑制性环神经元把视觉特征送给所有罗盘神经元。环形吸引子是一种全局竞争，保证只有一个活动峰。按赫布式规则，环神经元与罗盘神经元同时活跃时突触减弱，仅罗盘神经元活跃时突触增强。转向时图像平移，P–EN角速度信号推动活动峰，学习便在活动峰所在处形成低抑制区。

The model has three parts (Fig. 2e–h). Inhibitory ring neurons carry visual features to every compass neuron. Ring-attractor dynamics, an all-to-all competition, keep exactly one activity bump. A Hebbian rule weakens a ring-to-compass synapse when both cells are active and strengthens it when only the compass neuron fires. As the fly turns, the image shifts and P–EN angular-velocity input moves the bump, so learning carves a low-inhibition spot where the bump sits.

**关键证据 · Evidence**　原文 2, 12 页

配对实验检验因果（图2a–d，扩展数据图1h–k）。光遗传在5分钟内把活动峰移过八个位置，自然场景随之保持固定夹角。闭环探测中，实测偏移变化（度）与施加值一致（10只果蝇19次试验，P<0.0001），缺CsChrimson或缺条纹的单条纹对照则无效（P=0.0934，0.6064）。配对经验因此重置了映射，但未指明改变的突触。

Pairing tests causation (Fig. 2a–d, Extended Data Fig. 1h–k). For 5 min, optogenetics moved the bump through eight positions while a natural scene kept a fixed angle to it. In closed-loop probes, measured offset shifts in degrees matched imposed shifts (19 trials, 10 flies, circular linearity P < 0.0001). Single-stripe controls lacking CsChrimson or the stripe failed (P = 0.0934, 0.6064). Paired experience resets the mapping, without revealing which synapses changed.

**再看一步 · Second result**　原文 4, 16 页

新环境中果蝇很少整圈转动，因此局部经验很关键（图4，扩展数据图4）。仅在180°活动峰位置范围内施加新偏移，10只单条纹果蝇中有6只形成匹配的稳定偏移，60°范围则使20只中7只完全重映射。活动峰和条纹从已映射区域内出发时更易成功。作者认为自身运动信号把新偏移带到未训练的扇区。

Full turns are rare in a new place, so partial experience matters (Fig. 4, Extended Data Fig. 4). Imposing a new offset over only 180° of bump positions produced a matching stable offset in 6 of 10 stripe-tested flies, and a 60° span fully remapped 7 of 20. Success was likelier when bump and stripe began inside the mapped region. The authors suggest self-motion input carries the new offset into untrained sectors.

**结论边界 · Limits**　原文 4–5 页

稳定性依赖场景结构（图5c）。四个相同物体位于不同高度时，偏移的圆方差（1−R，越低越稳定）均值为0.1212，位于同一高度时为0.7521（各10只果蝇40次试验）。反向映射只在8只中的4只出现（图3d）。可塑性位于环神经元到罗盘神经元突触属于推断，本文未直接测量，上游视觉通路的变化仍是备选解释。

Stability depends on scene structure (Fig. 5c). Four identical objects at different elevations gave a low offset circular variance (1−R, lower is steadier), mean 0.1212, whereas the same objects at one elevation gave 0.7521 (40 trials, 10 flies each). Inverted maps appeared in only 4 of 8 flies (Fig. 3d). The ring-to-compass synapse as the plastic site is inferred and not measured here, so changes upstream in the visual pathway remain an alternative.

**延伸解读 · Commentary**　本笔记

以下为我们的解读。环形吸引子像一个共享坐标系，可塑性改写的是哪些视觉输入指向它。定义在活动峰上的运算，例如比较航向与目标，在新场景重新映射后便可能直接复用，无需重学运算本身。突触前门控模型可同时存储多张图（扩展数据图6），提示多种情境如何共存。活动峰可被读出，仍不证明下游回路使用了它。

Our interpretation. The ring attractor acts as a shared coordinate frame, and plasticity rewires which visual inputs index it. Any operation defined on the bump, such as comparing heading with a goal, could then transfer to a new scene once the mapping is relearned, without relearning the operation. The pre-synaptically gated model storing multiple maps (Extended Data Fig. 6) hints how contexts coexist. A readable bump still does not show downstream circuits use it.

</details>

### 一句话结论

果蝇能根据经验重新校准视觉场景与内部朝向活动峰之间的对应关系，已有的方向回路为学习提供了基础。

### 这篇在回答什么问题

设想同一只果蝇先在虚拟森林中飞行，再换到虚拟开阔地。罗盘神经元的活动峰在两种场景中都稳定跟随朝向。活动峰与场景之间的夹角称为钉定偏移，它在不同场景和不同果蝇之间差别很大（图1j）。作者认为，这种任意却稳定的偏移源自突触可塑性，它把当前视觉场景映射到同一个航向表征上。

### 核心想法和方法

模型有三部分（图2e–h）。抑制性环神经元把视觉特征送给所有罗盘神经元。环形吸引子是一种全局竞争，保证只有一个活动峰。按赫布式规则，环神经元与罗盘神经元同时活跃时突触减弱，仅罗盘神经元活跃时突触增强。转向时图像平移，P–EN角速度信号推动活动峰，学习便在活动峰所在处形成低抑制区。

### 关键结果

配对实验检验因果（图2a–d，扩展数据图1h–k）。光遗传在5分钟内把活动峰移过八个位置，自然场景随之保持固定夹角。闭环探测中，实测偏移变化（度）与施加值一致（10只果蝇19次试验，P<0.0001），缺CsChrimson或缺条纹的单条纹对照则无效（P=0.0934，0.6064）。配对经验因此重置了映射，但未指明改变的突触。

新环境中果蝇很少整圈转动，因此局部经验很关键（图4，扩展数据图4）。仅在180°活动峰位置范围内施加新偏移，10只单条纹果蝇中有6只形成匹配的稳定偏移，60°范围则使20只中7只完全重映射。活动峰和条纹从已映射区域内出发时更易成功。作者认为自身运动信号把新偏移带到未训练的扇区。

### 假设和局限

稳定性依赖场景结构（图5c）。四个相同物体位于不同高度时，偏移的圆方差（1−R，越低越稳定）均值为0.1212，位于同一高度时为0.7521（各10只果蝇40次试验）。反向映射只在8只中的4只出现（图3d）。可塑性位于环神经元到罗盘神经元突触属于推断，本文未直接测量，上游视觉通路的变化仍是备选解释。

### 和「SMT / 涌现」课题的关系

可把新场景的相位偏移与第五节的 C 类比。原文也讨论了反向映射，提醒我们相位和方向是两件事。果蝇的先天环路限制了这项证据能支持的涌现解释。

### 延伸解读

以下为我们的解读。环形吸引子像一个共享坐标系，可塑性改写的是哪些视觉输入指向它。定义在活动峰上的运算，例如比较航向与目标，在新场景重新映射后便可能直接复用，无需重学运算本身。突触前门控模型可同时存储多张图（扩展数据图6），提示多种情境如何共存。活动峰可被读出，仍不证明下游回路使用了它。

### 阅读指引

从图 2 的配对和黑暗对照开始，接着看图 3 的反向映射和图 4 的局部重映射。将模型提出的突触机制与动物记录分开。

### 术语表

heading　朝向，身体相对环境的方向。

activity bump　活动峰，一群神经元局部集中的激活。

offset　相位偏移，场景角度和活动峰位置之间的差。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981779750ef1a52751c89)
