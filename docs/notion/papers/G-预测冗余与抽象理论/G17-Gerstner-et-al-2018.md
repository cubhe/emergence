# G17｜Gerstner et al. 2018｜Eligibility Traces and Plasticity on Behavioral Time Scales: Experimental Support of NeoHebbian Three-Factor Learning Rules｜资格迹与行为时间尺度上的三因子学习规则

> Notion 原页：https://www.notion.so/43951f3253a981af800cd1bd03459109

> 🧭 **突触如何记住一次配对，直到奖励到来？**  How can a synapse remember a pairing until reward arrives?

**Eligibility Traces and Plasticity on Behavioral Time Scales: Experimental Support of NeoHebbian Three-Factor Learning Rules**  ·  Front. Neural Circuits 2018

Wulfram Gerstner, Marco Lehmann, Vasiliki Liakoni, Dane Corneil, Johanni Brea

**原文**  [DOI 10.3389/fncir.2018.00053](https://doi.org/10.3389/fncir.2018.00053)　·　[PDF](https://lcnwww.epfl.ch/gerstner/PUBLICATIONS/Gerstner18.pdf)

**形式**　中英双语精读 2 页，另附英文原文 16 页。Opus 5.5 起草，Codex 校订。页码以所附英文 PDF 为准。

> 📎 *pdf: `G17-gerstner-2018-traces.pdf`* — 中英双语精读 · Reading guide （Notion 附件，未随仓库导出）

<details><summary>英文原文 · Original paper</summary>

> 📎 *pdf: `G17-Original.pdf`* — Eligibility Traces and Plasticity on Behavioral Time Scales: Experimental Support of NeoHebbian Three-Factor Learning Rules （Notion 附件，未随仓库导出）

</details>

<details><summary>双语解读 · 突触如何记住一次配对，直到奖励到来？</summary>

**直觉与问题 · Question**　原文 1, 5 页

这篇综述追问，毫秒级的放电如何与数秒后才出现的结果建立联系。作者给出的答案是新赫布三因子规则。设想婴儿第三次伸手才抓到奶瓶。若突触标记持续远短于一秒，成功信号无法回溯到相关突触。若持续远长于一秒，前两次失败的抓取也会被几乎同等强化。

This review by Gerstner and colleagues asks how plasticity can link millisecond spikes to outcomes arriving seconds later. Their proposed answer is the neoHebbian three-factor rule. Picture a baby whose third grasp for a bottle succeeds. If the synaptic flag lasted far less than a second, the success could not reach the responsible synapses. If it lasted much longer, the two failed grasps would be reinforced almost as strongly.

**研究方法 · Method**　原文 2, 4 页

每个突触有两个变量，可测的权重wij和不可见的标记eij，即资格迹。方程1中，只有突触前活动xj与突触后状态yi同时出现，eij才上升，并以时间常数τe衰减。方程2给出dwij/dt = eij·M3rd(t)。第三因子M3rd是一种广播信号，阶段性神经调质是候选者。它为零时权重不变，其正负决定变化方向。

Each synapse carries two variables, a visible weight wij and a hidden flag eij, the eligibility trace. Equation 1 raises eij only when presynaptic activity xj and a postsynaptic state yi coincide, and lets it decay with time constant τe. Equation 2 converts the flag into real change, dwij/dt = eij·M3rd(t). Without the third factor M3rd, a broadcast signal for which phasic neuromodulators are candidates, the weight stays fixed, and its sign sets the direction.

**关键证据 · Evidence**　原文 7–8 页

图2A（Yagishita等，2014）提供了最清晰的例子。在伏隔核棘突上，谷氨酸解笼加三个突触后放电以10 Hz重复十次，光遗传多巴胺在延迟d后给出，d从刺激方案结束时算起。棘突体积在d = −0.4 s时增大最多，d = 1 s时仍增大，d = −2 s或+4 s时无变化，提示LTP资格迹约持续1 s。

Figure 2A (Yagishita et al., 2014) gives the clearest case. In nucleus accumbens spines, glutamate uncaging plus three postsynaptic spikes was repeated ten times at 10 Hz, and optogenetic dopamine came at delay d, timed from the protocol's end. Spine volume grew most at d = −0.4 s, still at d = 1 s, and not at d = −2 s or +4 s, suggesting an LTP trace lasting about 1 s.

**再看一步 · Second result**　原文 9 页

图2B（He等，2015）区分了增强与抑制。在皮层切片第2/3层锥体细胞中，突触前先于突触后的配对，若5 s内出现去甲肾上腺素便产生LTP，延迟10 s则无效。反向配对若2.5 s内出现5-羟色胺便产生LTD，延迟5 s则无效。光遗传实验中，配对前释放调质没有效果。这提示存在两条独立资格迹，其转化取决于调质种类。

Figure 2B (He et al., 2015) separates potentiation from depression. In layer 2/3 pyramidal cells of cortical slices, pre-before-post pairing gave LTP if noradrenaline arrived within 5 s, but not at 10 s. Post-before-pre pairing gave LTD if serotonin arrived within 2.5 s, but not at 5 s. Optogenetic release just before pairing had no effect. This suggests two separate traces whose conversion depends on modulator identity.

**结论边界 · Limits**　原文 10–11 页

图2D（Bittner等，2017）显示了解释上的边界。即使突触前刺激结束1或2 s后才出现平台电位，CA1突触仍被增强。Bittner等的模型让资格迹仅由突触前活动设置。综述作者则认为还需同时的去极化，并预测单个突触或高于静息不足2 mV的去极化不会产生LTP。现有数据与两种观点都相容，检验尚待进行。

Figure 2D (Bittner et al., 2017) shows the interpretive limit. CA1 synapses potentiated when a plateau potential came 1 or 2 s after presynaptic stimulation ended. Bittner and colleagues modeled a trace set by presynaptic activity alone. The reviewers instead propose that coincident depolarization is required, and predict no LTP from a single synapse or depolarization under 2 mV above rest. The same data fit both views, and the test remains open.

**延伸解读 · Commentary**　本笔记

我们认为，综述描述了一种可复用运算，即局部标记乘以广播因子，见于纹状体、皮层和海马，调质和时程各异。全局第三因子不带神经元索引，何处改变取决于哪个表征设下标记。若两项任务共享突触前编码，一项任务的第三因子也会改写另一任务读取的权重，带来迁移或干扰。这些相似并不证明机制相同。

In our interpretation, the review describes one reusable operation, multiplying a local flag by a broadcast factor, applied in striatum, cortex and hippocampus with different modulators and time constants. Because a global third factor has no neuron index, what changes is fixed by which representation set flags. When two tasks share presynaptic codes, a factor earned in one also edits weights the other reads, enabling transfer or interference. Such parallels do not prove identical mechanisms.

</details>

### 一句话结论

这篇综述梳理了局部神经活动如何先留下暂时痕迹，再由延迟到来的第三个信号影响长期突触改变。

### 这篇在回答什么问题

这篇综述追问，毫秒级的放电如何与数秒后才出现的结果建立联系。作者给出的答案是新赫布三因子规则。设想婴儿第三次伸手才抓到奶瓶。若突触标记持续远短于一秒，成功信号无法回溯到相关突触。若持续远长于一秒，前两次失败的抓取也会被几乎同等强化。

### 核心想法和方法

每个突触有两个变量，可测的权重wij和不可见的标记eij，即资格迹。方程1中，只有突触前活动xj与突触后状态yi同时出现，eij才上升，并以时间常数τe衰减。方程2给出dwij/dt = eij·M3rd(t)。第三因子M3rd是一种广播信号，阶段性神经调质是候选者。它为零时权重不变，其正负决定变化方向。

### 关键结果

图2A（Yagishita等，2014）提供了最清晰的例子。在伏隔核棘突上，谷氨酸解笼加三个突触后放电以10 Hz重复十次，光遗传多巴胺在延迟d后给出，d从刺激方案结束时算起。棘突体积在d = −0.4 s时增大最多，d = 1 s时仍增大，d = −2 s或+4 s时无变化，提示LTP资格迹约持续1 s。

图2B（He等，2015）区分了增强与抑制。在皮层切片第2/3层锥体细胞中，突触前先于突触后的配对，若5 s内出现去甲肾上腺素便产生LTP，延迟10 s则无效。反向配对若2.5 s内出现5-羟色胺便产生LTD，延迟5 s则无效。光遗传实验中，配对前释放调质没有效果。这提示存在两条独立资格迹，其转化取决于调质种类。

### 假设和局限

图2D（Bittner等，2017）显示了解释上的边界。即使突触前刺激结束1或2 s后才出现平台电位，CA1突触仍被增强。Bittner等的模型让资格迹仅由突触前活动设置。综述作者则认为还需同时的去极化，并预测单个突触或高于静息不足2 mV的去极化不会产生LTP。现有数据与两种观点都相容，检验尚待进行。

### 和「SMT / 涌现」课题的关系

用它对照第 8.3 节与第 9 节。局部痕迹和全局调制给出了延迟归因的候选机制，和梯度累积的联系目前限于计算层面的类比。

### 延伸解读

我们认为，综述描述了一种可复用运算，即局部标记乘以广播因子，见于纹状体、皮层和海马，调质和时程各异。全局第三因子不带神经元索引，何处改变取决于哪个表征设下标记。若两项任务共享突触前编码，一项任务的第三因子也会改写另一任务读取的权重，带来迁移或干扰。这些相似并不证明机制相同。

### 阅读指引

从资格迹和第三因子的定义开始，再看图 2A、B。先核对每项研究的时间零点，再比较增强与减弱的时窗。

### 术语表

eligibility trace　资格迹，近期活动留下的暂时性突触状态。

third factor　第三因子，调节局部痕迹能否改变突触的信号。

credit assignment　归因，判断哪些先前活动应为当前后果负责。

回到　[💭 讨论 01｜隐式表征如何涌现？从预测信息到可复用的变换](../../discussions/讨论01-隐式表征如何涌现/README.md)　·　[**第 12 节对应段落**](../../discussions/讨论01-隐式表征如何涌现/README.md#43951f3253a981f8815ef9ff3df7e7b3)
