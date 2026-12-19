# PaperArc

<p align="center">
  <img src="https://github.com/6jm233333/PaperArc/raw/0808b9613580118f4260ff6e93be17e208b018bf/assets/paperarc-cover.svg" alt="PaperArc：从科学问题到论文发表" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-20897E?style=flat-square" alt="MIT 许可证"></a>
  <a href="#技能导航"><img src="https://img.shields.io/badge/Agent%20Skills-9-416EAB?style=flat-square" alt="9 个科研技能"></a>
  <a href="https://github.com/6jm233333/PaperArc/actions/workflows/check.yml"><img src="https://github.com/6jm233333/PaperArc/actions/workflows/check.yml/badge.svg" alt="技能验证"></a>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#技能导航">技能导航</a> ·
  <a href="#使用示例">使用示例</a> ·
  <a href="#paperarc-benchmark">Benchmark</a>
</p>

**PaperArc 是一套面向 AI 智能体的开源科研技能库，覆盖从科学问题、理论与实验到论文写作、科研绘图和投稿的完整过程。**

项目包含九个可组合的 Agent Skills。总入口负责组织复杂任务，八个专门技能也可以独立调用。无论是深化一篇论文的科学贡献，还是调整一张图、核对一个定理或修正一份参考文献，都可以找到对应的工作方法。

## 为什么做 PaperArc？

高质量论文既要有值得研究的问题，也要有严谨的论证、可靠的实验和清晰的表达。很多时候，真正耗费科研人员精力的是不断在文献、实验、推导、写作和排版之间切换，并确保它们围绕同一条科学主线展开。

PaperArc 将这些工作整理成四个互相衔接的环节：

- **研究立题：** 找到最相关的研究，明确科学问题、研究空白和创新贡献。
- **科学论证：** 核对理论推导、实验设计、统计分析及结论的证据。
- **论文表达：** 梳理论文故事，完善各章节，绘制清晰的高质量科研图表。
- **投稿准备：** 统一公式、算法、题注、参考文献和补充材料，处理返修并整理终稿。

这些科研任务可以跨学科、跨期刊和会议复用。

## 工作框架

![PaperArc 由一个总入口和八个专门技能组成](https://github.com/6jm233333/PaperArc/raw/0808b9613580118f4260ff6e93be17e208b018bf/assets/paperarc-architecture.svg)

总入口 `paperarc` 根据任务选择所需模块。每个技能包含简洁的 `SKILL.md` 入口及深入的操作指南。全稿精修、学术评审、语言打磨和局部修改均可采用对应流程。

| 工作模式 | 典型任务 | 交付成果 |
| --- | --- | --- |
| 全稿精修 | 面向目标刊会打磨完整论文 | 修订稿和相关补充材料 |
| 学术评审 | 分析创新、理论与实验的质量 | 具体问题和修订优先级 |
| 局部调整 | 修改一张图、一个公式或一段正文 | 修订后的指定内容 |
| 审稿返修 | 逐条回应审稿意见 | 修改稿和返修信 |

![全稿精修与补充材料参考文献修订的两个示例](https://github.com/6jm233333/PaperArc/raw/0808b9613580118f4260ff6e93be17e208b018bf/assets/paperarc-workflows.svg)

<sub>绘图布局参考：Huang 等，[MLAgentBench，ICML 2024](https://proceedings.mlr.press/v235/huang24y.html)，图 1、图 2；Wei 等，[Chain-of-Thought Prompting，NeurIPS 2022](https://proceedings.neurips.cc/paper/2022/hash/9d5609613524ecf4f15af0f7b31abca4-Abstract-Conference.html)，图 1。以上各图均根据 PaperArc 内容重新绘制。</sub>

## 技能导航

| Skill | 核心任务 | 典型成果 |
| --- | --- | --- |
| [**paperarc**](skills/paperarc/SKILL.md) | 全稿与多环节总入口 | 跨模块论文修订方案及稿件 |
| [paperarc-discovery](skills/paperarc-discovery/SKILL.md) | 文献调研、刊会匹配、参考文献 | 相关工作脉络、核实的文献、投稿要求 |
| [paperarc-argument](skills/paperarc-argument/SKILL.md) | 科学问题、研究空白、创新评审 | 贡献与证据对应关系、论文主线、评审意见 |
| [paperarc-proof](skills/paperarc-proof/SKILL.md) | 数学定义、证明、紧界、复杂度 | 核对后的推导、定理与算法 |
| [paperarc-evidence](skills/paperarc-evidence/SKILL.md) | 实验设计、基线、消融、统计 | 实验方案、效应估计、结果分析 |
| [paperarc-narrative](skills/paperarc-narrative/SKILL.md) | 学术写作、章节与语言打磨 | 标题、摘要、引言、方法、结果、讨论等 |
| [paperarc-visuals](skills/paperarc-visuals/SKILL.md) | 动机图、流程图、实验图、表格 | 科研示意图、结果图与统一表格 |
| [paperarc-typeset](skills/paperarc-typeset/SKILL.md) | LaTeX、Word、公式与出版格式 | 编译并检查后的论文稿件 |
| [paperarc-submit](skills/paperarc-submit/SKILL.md) | 逐条返修、补充材料、终稿 | 返修信、修订稿与源文件 |

## 快速开始

PaperArc 遵循 [Agent Skills 规范](https://agentskills.io/)，可用于 Codex、Claude Code 及其他兼容客户端。

### 1. 下载项目

```bash
git clone https://github.com/6jm233333/PaperArc.git
cd PaperArc
```

### 2. 安装技能

**Codex**

```bash
python scripts/install.py --dest ~/.codex/skills
```

**Claude Code**

```bash
python scripts/install.py --dest ~/.claude/skills
```

**Windows PowerShell（Codex）**

```powershell
python scripts/install.py --dest "$env:USERPROFILE\.codex\skills"
```

使用 `--only paperarc-proof` 可单独安装一个专门技能，使用 `--list` 列出技能。总入口需要配套安装完整集合。安装脚本仅使用 Python 标准库，保留已有技能目录。也可以手工复制 `skills/` 中的文件夹至客户端对应的技能目录。

支持 Skill 安装器预览功能的 GitHub CLI 版本还可在仓库根目录运行：

```bash
gh skill install . --from-local --all --agent codex --scope project
```

详见 [GitHub CLI 文档](https://cli.github.com/manual/gh_skill_install)。按客户端要求刷新技能列表。实际文献检索、计算、源文件编辑及文档渲染由智能体可用的工具完成。

### 3. 调用技能

复杂任务调用总入口，局部任务直接指定相应技能。不同客户端的调用方式可能不同，也可以直接向智能体指定对应的 `SKILL.md` 文件。

## 使用示例

| 目标 | 提示词 |
| --- | --- |
| 全稿精修 | 使用 `$paperarc` 面向目标期刊精修本文，保持有依据的结论和已确认图表，编译并检查终稿。 |
| 评估创新 | 使用 `$paperarc-argument` 分析最接近的已有工作、研究空白及本文最有证据支撑的贡献。 |
| 核对定理 | 使用 `$paperarc-proof` 核对定理 1、取界构造及计算复杂度，指出具体需要修正的位置。 |
| 改进实验 | 使用 `$paperarc-evidence` 检查基线、数据划分、置信区间和主要对比的解释。 |
| 打磨引言 | 使用 `$paperarc-narrative` 理顺科学问题、现有局限与方法贡献，保持原有科学含义。 |
| 绘制科研图 | 使用 `$paperarc-visuals` 优化图 3，保持数值和配色含义，优化双栏排版下的可读性。 |
| 修改附录 | 使用 `$paperarc-discovery` 仅修订补充材料参考文献，遵循目标刊会实际引用格式。 |
| 整理返修 | 使用 `$paperarc-submit` 逐条处理审稿意见，同步核对修改稿、补充材料和返修信。 |

## 科研案例与模板库

| 资源 | 内容 |
| --- | --- |
| [顶会获奖论文案例库](skills/paperarc/references/award-cases.md) | 37 篇 2022–2026 年 ICLR、NeurIPS、ICML、ACL、EMNLP、NAACL、AAAI 获奖论文，逐篇给出获奖类别、出处、研究方法及可迁移的科研经验。 |
| [科研与论文写作模板](skills/paperarc/references/templates.md) | 20 个可直接填写的模板，覆盖科研立题、理论证明、实验设计、论文各章节、科研图表、返修和投稿。 |
| [科研实践案例](skills/paperarc/references/examples.md) | 18 个原创模拟案例，每个技能对应两个具体问题、调用提示词与示范解法；专门技能的指南另含 8 个独立练习案例。 |

## PaperArc Benchmark

[科研任务评测集](benchmarks/README.md) 提供 36 个结构化任务，每项技能 4 道题，共 91 个可核对的答案字段。配套离线评分脚本、参考答案、分技能统计，以及独立的人工成果质量评价标准。

```bash
python benchmarks/evaluate.py --self-check
python benchmarks/evaluate.py --predictions predictions.jsonl --output evaluation.json
```

评分工具的参考答案样例通过全部 36 道题，空答案通过 0 道。这验证了评测程序的功能，目前未公布实际模型比较成绩。评估不同模型或配置时，先独立生成答案，再使用评分脚本，保持模型、任务信息、工具和预算等条件匹配。

## 实用脚本

| 工具 | 功能 |
| --- | --- |
| [`bib_order.py`](skills/paperarc-discovery/scripts/bib_order.py) | 从编译后的 LaTeX AUX 文件读取引文首次出现顺序。 |
| [`paired_delta.py`](skills/paperarc-evidence/scripts/paired_delta.py) | 计算等权配对差值及百分位 Bootstrap 区间。 |
| [`interval_plot.py`](skills/paperarc-visuals/scripts/interval_plot.py) | 根据真实提供的估计量和区间生成矢量 PDF 和 PNG。 |

各脚本提供 `--help` 说明。绘图工具需要 Matplotlib。[示例输入](examples/README.md) 均为模拟演示数据。

## 项目结构

```text
PaperArc/
├── skills/              # 总入口与八个专门技能
├── assets/              # 原创矢量图
├── scripts/             # 安装和结构验证
├── tests/               # 安装及脚本测试
├── docs/                # 设计与使用说明
├── examples/            # 模拟示例输入
├── benchmarks/          # 科研评测集与评分脚本
├── .github/workflows/   # 自动化测试
├── README.md
├── README.zh-CN.md
├── ACKNOWLEDGMENTS.md
└── LICENSE
```

本地检查：

```bash
python scripts/validate.py
python -m unittest discover -s tests
```

更多设计细节见 [docs/design.md](docs/design.md)。

## 参与贡献

欢迎贡献更有代表性的科研案例、方法与统计指南、学术写作流程、图表绘制经验和实用脚本。可通过 Issue 或 Pull Request 提出具体改进。

## 许可与致谢

PaperArc 采用 [MIT License](LICENSE) 开源。感谢为本项目研究方法和结构设计提供启发的科研工作者与开源项目，具体来源见 [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md)。
