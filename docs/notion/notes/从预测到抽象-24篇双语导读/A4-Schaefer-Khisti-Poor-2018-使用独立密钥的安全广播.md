# A4｜Schaefer, Khisti & Poor 2018｜使用独立密钥的安全广播

> Notion 原页：https://www.notion.so/43951f3253a98192ba64d103cd9c17ef

**Secure Broadcasting Using Independent Secret Keys**

[论文页面 · Source](https://arxiv.org/abs/1706.05861)　[英文原文 · PDF](https://arxiv.org/pdf/1706.05861)

> 📖 **两把独立密钥该怎样保护同一条广播？**
> How should two private keys protect one shared broadcast?
>

**问题与直觉 · Question**　原文 PDF · Paper 1–2

设想发送者要把同一条消息同时送给两位朋友，旁边还有一位窃听者。每位朋友与发送者各共享一把不同的密钥。用朋友1的密钥加密能保护消息，但对朋友2来说，这份加密副本只是无用的干扰。作者研究这类独立密钥该如何使用，并证明最佳用法取决于窃听者信道是最强、最弱还是居中。

Imagine a sender who must deliver one message to two friends while a stranger listens. Each friend shares a different secret key with the sender. Locking the message with friend 1's key protects it, yet to friend 2 that locked copy is useless clutter. The authors study how such independent keys should be used and prove that the best use depends on whether the eavesdropper's channel is the strongest, the weakest, or in between.

**方法 · Method**　原文 PDF · Paper 6, 8

每把密钥可扮演两种角色。作为一次一密，密钥按模加法与消息相加，得到M1 = M ⊕ K1，M2同理，于是问题变成广播两条相互独立的消息。作为虚拟消息，密钥充当窃听信道编码中的随机填充，用来淹没窃听者，而每位接收者本就知道自己的密钥。信道退化指一个输出是另一个输出更嘈杂的版本。

Each secret key can play one of two roles. As a one-time pad it is added to the message modulo the key alphabet size, giving M1 = M ⊕ K1 and likewise M2, so the task becomes broadcasting two independent messages. As a fictitious message it serves as random padding in a wiretap code that floods the eavesdropper, while each receiver already knows its own key. Channel degradedness means one output is a noisier copy of another.

**关键证据 · Evidence**　原文 PDF · Paper 7, 13

定理6是最清晰的结果。当窃听者信道相对两条合法信道都退化时，保密容量（单位为每次信道使用的比特数）等于对输入分布取最大值的min{I(X;Y1), I(X;Y2), ½[I(X;Y1)+I(X;Y2)−I(X;Z)]}，其中I为互信息。把密钥当作虚拟消息即可达到该值，而一个类似和速率的上界（逆定理）表明任何方案都无法超越。该结论只在这种排序下成立。

Theorem 6 is the cleanest result. When the eavesdropper's channel is degraded relative to both legitimate channels, secrecy capacity in bits per channel use equals the maximum over input distributions of the minimum of I(X;Y1), I(X;Y2) and half of I(X;Y1) + I(X;Y2) − I(X;Z), where I is mutual information. Keys used as fictitious messages attain it, and a sum-rate style upper bound (the converse) shows no scheme can exceed it. It holds only under this ordering.

**再看一步 · A second result**　原文 PDF · Paper 9

图5计算了高斯情形，功率P = 2，合法接收者噪声方差σ1² = 3与σ2² = 5，窃听者噪声方差σZ²变化。σZ²低于3时容量保持不变，因为一次一密与窃听者信道无关。介于3与5之间时定理8的混合方案最优，达到5及以上时密钥充当虚拟消息，直到较弱链路的容量成为上限。同一批密钥的最佳角色随信道排序而改变。

Figure 5 evaluates the Gaussian case with power P = 2, legitimate noise variances σ1² = 3 and σ2² = 5, and a varying eavesdropper noise variance σZ². While σZ² stays below 3, capacity is flat because the one-time pad does not depend on the eavesdropper's channel. Between 3 and 5 the mixed scheme of Theorem 8 is optimal, and from 5 upward keys act as fictitious messages until the weaker link caps capacity. The best role of the same keys thus changes with channel order.

**结论边界 · Limits**　原文 PDF · Paper 5, 16

所有容量结果都假定信道存在排序（如退化或较少噪声），并假定密钥速率可任意高，注释7对此有明确说明。因此图5中的平坦区间既反映信道物理，也反映密钥充足。若密钥速率被限制在所需水平之下（作者列为未来工作），这些容量公式未必成立。对一般无序信道，作者只给出一个可达速率和一个单独的上界。

Every capacity result assumes an ordering of channels, such as degraded or less noisy, plus arbitrarily high key rates, which Remark 7 states explicitly. The flat region in Figure 5 therefore reflects abundant keys as much as channel physics. If key rates are capped below what is needed, a case the authors leave for future work, these capacity formulas may no longer hold. For general unordered channels they give only an achievable rate and a separate upper bound.

**实验设想 · Proposed test**

我们沿用图5的高斯设置，P = 2，σ1² = 3，σ2² = 5，扫描σZ²，并把密钥速率限制在若干水平。对照为相同信道下密钥无限与没有密钥两种情形。指标是一次一密、虚拟消息与混合方案中最佳的保密速率（每次信道使用的比特数），以及最佳方案切换时的σZ²。若切换点仍在3与5，说明仅信道排序决定密钥角色，若切换点移动，则说明密钥预算也起作用。

We keep Figure 5's setting, P = 2, σ1² = 3, σ2² = 5, sweep σZ², and cap key rates at several levels. Controls use identical channels with unlimited keys and with none. The metric is the best secrecy rate, in bits per channel use, among pad, fictitious-message and mixed schemes, and the σZ² where the best scheme switches. Switches staying at 3 and 5 imply channel order alone assigns key roles, while shifting switches imply key budget also matters.

页码依所链接英文原文的 PDF 文件页序。末节是延伸实验，未在原文报告。Opus 5.5 起草，Codex 整理。 / The final test is a proposal. 

<details><summary>阅读原文 · Full paper</summary>

[1706.05861](https://arxiv.org/pdf/1706.05861)

</details>
