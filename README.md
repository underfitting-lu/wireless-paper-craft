# Wireless Paper Craft

**无线通信与感知论文写作 · Codex Skill**

一套从反复组稿中提炼的个人写作与绘图方法，适用于通信优化、阵列信号处理、定位跟踪、雷达感知、ISAC 和无线网络系统。把一篇论文的结构归结为三个判断。

- **问题**　去掉方法名，同行仍能说清楚在什么信息和约束下，需要求出什么。
- **机制**　每个设计都针对一个具体障碍，能说清楚它改变了哪个量。
- **证据**　理论、仿真和实测围绕同一个主张。报告成立条件、最有威胁的对照与不利情形。

[Skill 入口](skills/wireless-paper-craft/SKILL.md) · [改稿细节索引](skills/wireless-paper-craft/references/decisions.md) · [新论文设计单](skills/wireless-paper-craft/assets/paper-plan.md) · [一页排版样例 PDF](examples/paper-elements.pdf)

## 画图风格

**单栏系统图**把实体、资源分配和物理几何放在同一视野。左边回答谁与谁通信，右边解释相邻阵元的路径差。用符号表达一般规模，把实验配置留在参数表里。

<img src="examples/scene.png" width="490" alt="阵列发射、功率分配与阵元路径差">

**跨栏机制图**用深蓝强调关键条件，按整体执行、局部判断和输出关系展开。图里的变量与算法保持一致。

![计算、可行性判断与速率](examples/method.png)

**多面板实验图**沿用顶部共享图例、Times New Roman、空心标记、区分线型和浅灰网格。这里的曲线全部来自高斯模型的解析计算。四个虚警工作点说明检测约束怎样影响剩余通信功率与速率。

![三联图](examples/panels.png)

[可编辑线稿](skills/wireless-paper-craft/assets/diagrams.tex) · [矢量图 PDF](examples/diagrams.pdf) · [三联图 PDF](examples/panels.pdf) · [示例 CSV](examples/sensing.csv) · [编译与重绘](skills/wireless-paper-craft/references/transfer.md)

## 安装

把 `skills/wireless-paper-craft` 整个目录复制到个人 Codex 的 skills 目录。已安装同名版本时先核对差异。私有仓库需要使用已获访问权的 GitHub 账号。

```sh
gh repo clone underfitting-lu/wireless-paper-craft
cd wireless-paper-craft
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
test ! -e "$dest/wireless-paper-craft" && cp -R skills/wireless-paper-craft "$dest/"
```

新会话中输入 `$wireless-paper-craft` 并附上当前任务。写作与审阅部分无需安装绘图依赖。重画示例可在 Python 3.10+ 的环境下运行 `python -m pip install -r requirements.txt`，再执行 `python -B tests/check.py`。示例需要 LaTeX 时使用带 IEEEtran、standalone 和 TikZ 的发行版。Times New Roman 字体由使用者自行提供。

## 直接使用

**新稿定位**

> $wireless-paper-craft 这是新的 ISAC 项目。先讲给非本方向的人听，再从主编角度确定最值得写的一条主线。按结构列出每一节、每个贡献、最强替代方案，以及能真正区分它们的一张图。

**重写引言**

> $wireless-paper-craft 改写我的英文引言。先抽取每段向下一段传递的限制，再写成技术方向逐层收束的连续正文。不要在引言放仿真参数、问句和实验结果。

**按原来的风格重画**

> $wireless-paper-craft 沿用系统与几何单栏图、深蓝算法框架、共享图例实验图。先检查新旧版的信息覆盖、符号、曲线重合、数据突变和对照公平性，再重画可编辑矢量图并编译核对。

**换投稿方向**

> $wireless-paper-craft 用同一批材料分别判断通信优化长文、感知信号处理短文与网络系统论文的主张能支持到哪里。按证据选择一条路径，不能补造实验。

## 按需查阅

| 材料 | 什么时候用 |
|---|---|
| [主线与刊会取舍](skills/wireless-paper-craft/references/story.md) | 定位、结构、篇幅与续篇边界 |
| [写作与改稿](skills/wireless-paper-craft/references/prose.md) | 英文标题、摘要、引言、贡献与趋势分析 |
| [模型与算法](skills/wireless-paper-craft/references/model.md) | 物理定义、公式、目标、证明与可用信息 |
| [图表设计](skills/wireless-paper-craft/references/figures.md) | 选择图形、构造权衡、统一字体与标记、检查异常 |
| [证据与复核](skills/wireless-paper-craft/references/evidence.md) | 基线、公平性、消融、分母和独立复测 |
| [换题算例](skills/wireless-paper-craft/references/transfer.md) | 通感功率分配、弱目标跟踪与网络系统 |
| [偏好与例外](skills/wireless-paper-craft/references/decisions.md) | 192 条作者消息归并后的选择依据与历史例外 |

本仓库保留经过归纳的判断与教学模板。教学数字不用于新论文，历史项目的硬件和授权不向新项目延伸。
