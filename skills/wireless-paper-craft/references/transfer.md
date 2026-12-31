# 换题试用

## A　通信与感知共享功率的解析例子

这个教学例子用于检查写作、公式和绘图，独立于原研究。它不代表投稿创新、实测或新基准。单页只演示技术正文。另附的两幅系统和机制图用于展示不同图形选择，简单的闭式解通常无需把所有图都放进正文。

- **主线**　发射功率固定时，为满足感知可靠性还剩多少通信能力。固定虚警概率 \(\alpha\)，约束检出概率 \(P_D\ge\beta\)，最大化数据链路速率。唯一决策量为感知功率占比 \(\eta\)。
- **物理假设**　正交信号共享总功率，各自带宽固定，已知正回波，实匹配滤波统计量在两种假设下为单位方差正态，均值分别为 0 和 \(\sqrt{\eta\gamma_s}\)。\(\gamma_s\) 取全部功率用于感知时的平方均值偏移，\(\gamma_c\) 是全部功率用于数据时的 SNR，推导用线性值。
- **约束到解法**　取标准正态右尾函数 \(Q\)。当 \(0<\alpha<\beta<1\) 且两种 SNR 为正，检测约束等价于 \(\eta\gamma_s\ge c=[Q^{-1}(\alpha)-Q^{-1}(\beta)]^2\)。若 \(\gamma_s<c\) 则不可行，若等于 \(c\) 则零速率可行。更高 SNR 时，\(R=\log_2(1+(1-\eta)\gamma_c)\) 随 \(\eta\) 递减，最小可行占比就是解。
- **图的分工**　固定占比观察检测性能 → 固定检出率求预算 → 将剩余功率转成速率。四条曲线对应四个虚警工作点，属于条件扫描。脚本未做 Monte Carlo 仿真。无解处使用空值，不能画成速率为零。
- **解释机制**　阈值由固定的虚警与检出要求决定。线性感知 SNR 翻倍后，最小感知占比减半。高 SNR 下曲线趋近相同的数据链路速率上限。实际杂波、未知幅度或共享非正交波形需另行建模。

### 从 skill 目录复建

在新的工作目录下生成文件。Python 3.10 以上，Matplotlib 3.7 以上。LaTeX 用 Tectonic 或可提供 IEEEtran、standalone 和 TikZ 的 TeX 环境。字体需自行合法安装。缺少 Times New Roman 时图形脚本会提示替代字体，定稿可加 `--strict-font`。

```sh
mkdir -p example
python scripts/sensing_example.py example/sensing.csv
python scripts/plot_curves.py example/sensing.csv --x-label "Full-power sensing SNR (dB)" --y-label "Rate (bit/s/Hz)" --output example/analytical.pdf
python scripts/plot_panels.py --demo --output example/panels.pdf
cp assets/paper-elements.tex assets/diagrams.tex example/
(cd example && tectonic paper-elements.tex && tectonic diagrams.tex)
```

[系统与算法图](../assets/diagrams.tex)的第一页另画一维均匀阵列。令阵元数为 \(M\)，相邻阵元 \(m\) 和 \(m+1\) 间距为 \(d\)，波长为 \(\lambda\)，目标角 \(\theta\) 从阵列法向起算。远场单程路径差为 \(d\sin\theta\)，图示正角对应相位差幅度 \(2\pi d\sin\theta/\lambda\)。采用该面板就将此定义写入正文并说明如何影响阵列响应；不研究空间几何时采用单页中的简图。第二页只用黑与深蓝，三段从计算流程放大可行性判据，再展示功率如何决定速率。

## B　换到弱目标跟踪短文

假设自有方法检出了 80 条真值轨迹，基线检出了 98 条，总数均为 100。成功轨迹上的 RMSE 各为 0.25 和 0.31 m。两边各自调了门限。现有记录支持报告各自条件误差，不能由此声称整体定位更准确。

- **标题**　Detection and Localization in Weak-Target Tracking。补齐证据前不把误差改善写成标题。
- **引言承接**　“A stricter threshold can exclude weak targets that are difficult to localize. The reported error on detected tracks can therefore decrease even as the tracker misses more targets.” 之后接同一虚警预算与连续跟踪要求。
- **主图**　横轴为单轨 RMSE 容限，纵轴为全部真值轨迹中满足持续跟踪条件且误差达标的比例。未检出和失锁计失败，图注交代有效轨迹定义。在同帧共同成功子集上的配对误差可用于诊断。
- **最小补测**　规定虚假航迹数每小时上限，在独立校准集调门限并锁定，同一盲测集评估实际虚警、检出、失锁与误差。统一目标可见性、关联和失锁规则。只有两个总体均值时无法画出主图，必须取得逐轨记录。

## C　换到网络系统论文

把“在相同通信目标下少做多少工作”推进为“在受限算力和到达负载下有多少有效决策能按时交付”。先定义外部到达、调度预算、超时回退与有效交付，再确认现有日志是否覆盖这些事件。固定并发微基准只能说明该负载下的计算成本。没有排队和交付证据时把承载能力留给下一项研究。
