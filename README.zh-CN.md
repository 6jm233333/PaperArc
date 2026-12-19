# PaperArc

<p align="center">
  <img src="https://github.com/6jm233333/PaperArc/raw/da514fd91171388a5d2373068f187b24c435d8b7/assets/paperarc-cover.svg" alt="PaperArc 科研流程" width="100%">
</p>
<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-333333?style=flat-square" alt="MIT 许可证"></a>
  <a href="#技能导航"><img src="https://img.shields.io/badge/Agent%20Skills-9-333333?style=flat-square" alt="9 个科研技能"></a>
</p>
<p align="center"><a href="README.md">English</a> · <a href="#快速开始">快速开始</a> · <a href="#科研案例与模板">科研案例与模板</a> · <a href="#benchmark">Benchmark</a></p>

**PaperArc 是一套面向 AI 智能体的开源科研技能库，覆盖从研究问题、文献调研、理论与实验到学术写作、科研绘图和投稿的完整过程。** 既可以独立调用专门技能，也可以通过总入口组织整篇论文的科研与写作任务。

## 实际使用效果

[真实论文案例](skills/paperarc/references/published-demo.md)：基于一篇公开的临床时间序列研究，对照原文完成结论润色，并按已发表的实验数值重绘结果图。提供原句、修改稿、原文依据和可复现绘图代码。

[同模型对照评测](benchmarks/comparison.md)：54 道结构化任务及 6 道实际论文任务，公开完整输出与评分。两组均完成全部结构化任务；实际任务试验中，未调用 PaperArc 得 25/30，调用后得 26/30。

## 技能导航

![PaperArc 科研技能体系](https://github.com/6jm233333/PaperArc/raw/da514fd91171388a5d2373068f187b24c435d8b7/assets/paperarc-architecture.svg)

| Skill | 科研任务 |
| --- | --- |
| [paperarc](skills/paperarc/SKILL.md) | 统筹科研与论文写作 |
| [paperarc-discovery](skills/paperarc-discovery/SKILL.md) | 文献调研、刊会匹配、参考文献 |
| [paperarc-argument](skills/paperarc-argument/SKILL.md) | 科学问题、创新贡献与论文主线 |
| [paperarc-proof](skills/paperarc-proof/SKILL.md) | 数学定义、定理、证明与算法 |
| [paperarc-evidence](skills/paperarc-evidence/SKILL.md) | 实验设计、基线、统计与结果分析 |
| [paperarc-narrative](skills/paperarc-narrative/SKILL.md) | 题目、摘要、章节写作与语言打磨 |
| [paperarc-visuals](skills/paperarc-visuals/SKILL.md) | 科研示意图、结果图与表格 |
| [paperarc-typeset](skills/paperarc-typeset/SKILL.md) | LaTeX、Word、公式及出版排版 |
| [paperarc-submit](skills/paperarc-submit/SKILL.md) | 逐条返修、补充材料与论文终稿 |

每个专门技能均可独立使用，包含针对科研任务的工作方法、判断规则和示范案例。总入口以研究问题和支撑证据串联整个流程，相关实用脚本与对应技能放在一起。

## 快速开始

使用 [Agent Skills CLI](https://github.com/vercel-labs/skills) 安装并选择对应客户端与技能：

```bash
npx skills add 6jm233333/PaperArc
```

或下载项目，通过 Python 安装：

```bash
git clone https://github.com/6jm233333/PaperArc.git
cd PaperArc
python install.py --dest ~/.codex/skills
```

Claude Code 使用 `~/.claude/skills`。Windows PowerShell 下，可将 Codex 目录指定为 `"$env:USERPROFILE\.codex\skills"`。通过 `python install.py --list` 查看可用技能，或使用 `--only paperarc-proof` 安装单个技能。调用总入口需要安装完整九个技能。

PaperArc 遵循 [Agent Skills 规范](https://agentskills.io/specification)，文献检索、计算、文档编辑和渲染由智能体的可用工具完成。

## 使用示例

整篇论文由总入口串联研究问题、最近邻文献、决定性证据和稿件；局部修改直接调用对应技能。下图展示不同科研问题及其实际解决方式。

![三个科研实践案例](https://github.com/6jm233333/PaperArc/raw/da514fd91171388a5d2373068f187b24c435d8b7/assets/paperarc-workflows.svg)

| 目标 | 提示词 |
| --- | --- |
| 科研立题 | 使用 $paperarc-argument 梳理科学问题和核心贡献。 |
| 全稿精修 | 使用 $paperarc 基于现有证据面向目标期刊打磨论文。 |
| 核对定理 | 使用 $paperarc-proof 核对假设、证明和算法复杂度。 |
| 方法对比 | 使用 $paperarc-evidence 设计公平基线并计算主要效应。 |
| 优化论文图 | 使用 $paperarc-visuals 参考真实论文布局重绘图 3，保持原始数值。 |
| 修改参考文献 | 使用 $paperarc-discovery 整理补充材料引用。 |
| 逐条返修 | 使用 $paperarc-submit 修改相关章节和返修信。 |

<sub>绘图参考：<a href="https://doi.org/10.1038/s41586-026-10265-5">Lu 等，Nature 2026，图 1a</a>（流程图构图改绘，<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>）；<a href="https://proceedings.neurips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html">Yang 等，SWE-agent，NeurIPS 2024，图 1</a>（技能体系）；<a href="https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html">Shinn 等，Reflexion，NeurIPS 2023，图 1</a>（科研案例）。图中内容和图形元素均依据 PaperArc 重新绘制。</sub>

## 科研案例与模板

| 资源 | 内容 |
| --- | --- |
| [顶会获奖论文库](skills/paperarc/references/award-cases.md) | 37 篇 2022–2026 年顶会获奖论文、6 条分类阅读路线、7 个原论文深读案例 |
| [科研与写作模板](skills/paperarc/references/templates.md) | 20 套涵盖科研立题、证明、实验、论文各章节、图表与返修的实用模板 |
| [科研实践案例](skills/paperarc/references/examples.md) | 20 个完整案例及示范解法，八个专门技能各有独立示例 |

## Benchmark

[PaperArc Benchmark](benchmarks/README.md) 包含 54 道科研任务、148 个答案字段、参考答案和可执行评分程序，以及成果质量评分标准。让不同智能体处理相同任务，导出 JSONL 答案后运行：

```bash
python benchmarks/evaluate.py --predictions predictions.jsonl --output evaluation.json
```

## 实用工具

- [引文顺序](skills/paperarc-discovery/bib_order.py)：从 BibTeX AUX 文件读取首次引用顺序。
- [配对效应](skills/paperarc-evidence/paired_delta.py)：计算等权单位差值与 Bootstrap 区间。
- [区间图](skills/paperarc-visuals/interval_plot.py)：根据估计值和区间生成 PDF、PNG（需 Matplotlib）。

各脚本支持命令行帮助，可单独运行。

## 项目结构

```text
PaperArc/
├── skills/          # 九个科研技能和论文案例库
├── benchmarks/      # 科研评测题、答案与评分工具
├── assets/          # 矢量图
├── install.py
├── README.md
├── README.zh-CN.md
├── ACKNOWLEDGMENTS.md
└── LICENSE
```

欢迎贡献有代表性的论文案例、科研方法和实用工具。项目采用 [MIT License](LICENSE)，来源见 [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md)。
