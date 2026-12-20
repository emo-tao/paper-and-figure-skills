# 工程论文写作与科研绘图 · Codex Skills

**“方案 B 在所有载荷下的位移都更小。”这句话能写进摘要吗？**

看下图最右边的两个点。100 N 时，B 的位移为 0.48 mm，比 A **大** 0.05 mm。只看中间三组数据，就会把局部现象写成普遍结论。

<p align="center">
  <img src="examples/demo-zh.png" width="480" alt="示例数据。25、50、75 N 时 B 的位移小于 A，100 N 时 B 的位移大于 A。">
</p>

> **可以这样写**　在 25、50 和 75 N 三个示例载荷下，方案 B 的位移分别比 A 小 0.03、0.04 和 0.04 mm。在 100 N 下，B 的位移比 A 大 0.05 mm。

这是为了演示写作和作图而构造的数据。没有重复测量和统计检验，不能据此声称差异显著。图中的连线仅帮助读图，也不能用来确定两条曲线相交的实际载荷。

[用同一份数据跑完六步](examples/README.md) · [下载示例数据](examples/load-displacement.csv) · [绘图源码](skills/scientific-figure-making/scripts/paper_plot.py) · [原作者与许可](NOTICE.md)

## 按任务选用

这里有 **5 个可独立安装的 Skill** 和 **1 个可选补丁**。只需要审稿或画图时，直接用对应的一项即可。

| 现在要做什么 | 用哪个 | 希望得到什么 |
| --- | --- | --- |
| 确定论文能讲什么 | [tech-paper-template](skills/tech-paper-template/SKILL.md) | 把研究问题、主张、对照条件、证据和缺口排在一起，找出缺少依据的结论 |
| 写摘要、引言或修改结果段 | [paper-writer](skills/paper-writer/SKILL.md) | 依据已给材料起草或修改，保留作者原意，明确结论适用范围 |
| 决定主图怎么画 | [figure-designer](skills/figure-designer/SKILL.md) | 选取图型、安排分图、设计公平对照，写出能独立读懂的图注 |
| 用数据生成论文图 | [scientific-figure-making](skills/scientific-figure-making/SKILL.md) | 按最终栏宽绘制 Matplotlib 图，检查字号、遮挡与截断，导出 PDF、SVG 和 PNG |
| 投稿前检查文稿 | [pre-submission-reviewer](skills/pre-submission-reviewer/SKILL.md) | 按影响排序，指出原句、图表位置、证据冲突和最小修改建议 |
| 已在使用 ARS-Codex | [academic-research-suite 补丁](integrations/academic-research-suite/README.md) | 把上述证据和图表检查加入 v3.24.2 的现有流程，保留原输出格式 |

## 安装

从 [ZIP](https://github.com/emo-tao/paper-and-figure-skills/archive/refs/heads/main.zip) 解压，或克隆仓库。

```sh
git clone https://github.com/emo-tao/paper-and-figure-skills.git
cd paper-and-figure-skills
```

1. 从 [skills](skills/) 中挑选所需目录，连同 `references` 和目录内的脚本一起复制到项目的 `.agents/skills/` 或用户目录下的 `.agents/skills/`。例如，复制后应有 `.agents/skills/paper-writer/SKILL.md`。
2. 已装过同名 Skill 时，先在技能目录之外备份旧版并比较差异，避免重复安装或覆盖自己的改动。若未自动识别，请重启 Codex。参见 [Codex 的 Skill 安装说明](https://developers.openai.com/codex/skills/)。
3. 在对话中输入 `$paper-writer` 并附上材料和任务。需要 ARS 集成时，另按[补丁说明](integrations/academic-research-suite/README.md)预览、备份和应用。没有安装 ARS 也能使用前五项。

**试一句**　把 [CSV](examples/load-displacement.csv) 附在对话中，输入

> $pre-submission-reviewer 请按给定数据核对“方案 B 在所有载荷下的位移都显著减小”。逐一指出反例、缺少的统计证据和可保留的结论。只给修改建议。

## 复现上面的图

绘图脚本可单独运行。使用 Python 3.8 或以上版本和 Matplotlib 3.6 或以上版本，在仓库根目录运行

```sh
python -m pip install "matplotlib>=3.6"
python skills/scientific-figure-making/scripts/paper_plot.py --demo-dir example-output --zh
```

输出为 85 × 64 mm 的 PDF 和 SVG，以及 300 dpi 的 PNG 预览。示例数据内置在 `demo()`，与 [CSV](examples/load-displacement.csv) 一致。中文标签需系统已安装可用字体，如思源黑体或 Noto Sans CJK SC。去掉 `--zh` 可生成英文版。若已有同名文件，请换一个输出目录。

[绘图教程](skills/scientific-figure-making/references/tutorials.md) 另有分组柱状图、含缺失值的双面板折线图和带正负值的热图。运行 `python -m unittest discover -s tests` 可检查数据一致性、缩放、导出和文件保护。脚本只能提示一部分排版问题，投稿前仍需查看排入最终 PDF 的图。

## 来源与使用范围

我在 [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)、[Figures for Papers](https://github.com/ChenLiu-1996/figures4papers) 和 [ARS-Codex](https://github.com/Imbad0202/academic-research-skills-codex) 的基础上整理了工程论文用例，参考了刘壮的[论文写作指南](https://github.com/zlab-princeton-internal/writing-guide/blob/main/README_CN.md)与[图表指南](https://github.com/zlab-princeton-internal/figure-guide/blob/main/README_CN.md)。

本合集按非商业用途分享。每个项目保留各自的署名和许可，详见[版本、改动与许可说明](NOTICE.md)。
