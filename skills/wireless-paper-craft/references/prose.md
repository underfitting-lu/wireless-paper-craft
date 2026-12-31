# 中英文写作与编辑

## 从口述到英文

先用三五句中文讲清对象、已知信息、输出、真正的瓶颈和改变瓶颈的动作。让相邻领域的同行听懂之后再翻成英文。作者只要英文成稿时在内部完成此步。保留通信领域已经形成共识的术语。方法名短、好读、能覆盖主要贡献，同一对象从图例到公式只用一套名字。用 “full-buffer traffic”“channel-norm bound”“joint-subspace bound” 这类信息完整的词，避免用 Power、Geometry、Ours 代替方法定义。缩写第一次使用写全，图例中的缩写可由图注解释。

## 标题与摘要

- 标题选研究对象和关键动作。若去掉新造的缩写就不知道研究什么，重写标题。标题可以高一层，研究对象、服务范围和证据层级仍要对得上。真实系统时限只有部分满足时，把 real-time 界定为设计场景，避免保证性措辞。
- 摘要顺序通常为任务与目标、已有困难、关键结构和方法、能证明什么、最有区分度的量化证据、适用条件。明确比较谁、在什么预算和数据上、统计口径是什么。缺实测时写清推导或仿真范围。
- 结论回答最初的主张，给出一项关键证据和主要失效边界。避免把未来可行性写成在本文已完成部署。

## 引言以段落承接为首要目标

作者默认偏好是连续英文陈述，相关工作自然织入，不设 A/B 小标题，不用问句、玩具数值场景、实验洞察、设备配置或长系统定义。主要数字留给摘要和结果。若用户或目标刊会明确要求引言预告结果，简短满足。篇幅由论证的完整性决定。

可从下列功能中选用和合并。每段末尾留下下一段必须解释的条件，下一段先接住该条件。不要每段都以 “With the rapid development of” 或 “However” 重新开题。

| 段落任务 | 写到什么程度就停 | 传给下一段的内容 |
|---|---|---|
| 现实动因 | 只写与该任务直接相关且能引用的业务变化 | 频谱、能量、孔径、时延或观测机会的具体约束 |
| 专业机制 | 说明什么物理手段可以缓解约束 | 该手段引出的决策或推断难点 |
| 现有路径 | 按能利用的信息、结构或付出的代价分组 | 共同遗漏的条件或未解决的权衡 |
| 研究缺口 | 给出脱离本文解法仍成立的一句需求 | 什么性质若可利用便能改变局面 |
| 本文思路 | 用相互衔接的动作解释机制 | 每个动作需要证明或实现的性质 |
| 贡献 | 用平行、可核验的动词收束 | 后文各节给出的具体答案 |

不用 AI、机器人、6G、ISAC 充当固定开头。删掉某个流行词后结论完全不变时，通常应删除或补上它与资源需求的联系。文献引用靠近所支撑的断言，核对原始问题、假设和证据。自引遵守同样标准。缺引用就在工作稿标明待核对，不能用相近标题凑数量或据有限搜索断言首次。

**英文承接示范**　以下为假设的研究设计片段，正式稿对可核实的外部事实另加一手来源。

> A transmitter that serves a data link and illuminates a target must divide a common power budget between the two functions. The power left for communication therefore depends on the sensing requirement.
>
> A requirement on detection probability becomes meaningful only at a specified false-alarm probability. At that operating point, a weaker echo requires more sensing power to sustain the same probability of detection. This dependence limits the communication rate even when the data channel remains unchanged.
>
> We characterize the largest communication rate attainable under a prescribed detection requirement. The analysis identifies the minimum sensing power and the echo strength below which the requirement is infeasible.

承接链为共享预算 → 感知要求 → 固定虚警的检测门槛 → 通信速率上限。正式长文在提出本文前插入按上述冲突组织的相关工作与证据缺口。先用相同的信息预算评价已有方案，再解释自己的主张。

## 贡献写成可检验的动作

推荐自然引出 “The main contributions of this work are summarized below.” 用 We derive / establish / design / implement / evaluate 开头，每项给出作用对象、关键条件、结果及其用途。把最关键的物理洞察写出来，不按系统、算法、实验机械凑三项。

- 弱句 “We propose a novel and efficient algorithm with outstanding performance.”
- 改写 “We bound the gain of every extension of a partial user set by projecting each channel onto the span of the selected users. The bound allows the scheduler to discard a family of candidates before enumerating its members.”
- 如另有独立机制，用与前项平行的短句收束，例如 “Channel geometry reduces the amount of work. Speculative execution reduces the depth of verification.” 这是双机制论文的示范。下篇只有一个机制时无需硬拆成两个。

## 结果段落的最短闭环

先写观察到的趋势或交叉点。再给足以支持比较的数字和分母。引用具体公式、复杂度项或消融解释其原因。最后交代这个结果改变什么判断、在何处不能外推。能由消融隔离机制时写因果，只有同向变化时用 is consistent with、coincides with 或 may reflect。不要把图中所有点翻译成句子。

**英文例子**　下例来自附带的解析教学算例。

> Tightening the false-alarm constraint shifts the minimum feasible sensing SNR from 11.15 to 14.88 dB. As the echo strengthens, the power needed to meet either detection requirement decreases in inverse proportion to the linear sensing SNR. The rate difference between the two operating points therefore narrows.

若质量与时延来自不同协议，分别写清共同输入的复算与各自在线调用，再作对照。正文不能暗示两者逐样本配对。

## 定稿复读

只读每段首尾句，检查概念是否突然跳跃。只读术语、图注和算法输入输出，检查同物异名。把 prove、guarantee、optimal、real-time、robust、first 各圈一次，逐一查条件和来源。润色时保留所有限定词、单位、约束方向和引用对应关系。
