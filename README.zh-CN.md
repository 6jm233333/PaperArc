# PaperArc

**让科学问题、论证、论文表达和出版排版真正连成一条主线。**

[English](README.md)

PaperArc 是一套面向期刊及会议论文的独立科研 Skills 项目，覆盖理论、方法、实证、统计、科学写作、科研绘图、公式排版及投稿前精修。适用于不同学科和出版商，各模块独立运行。

共包含九个可以独立调用的 Skill。总入口根据任务加载专门模块；局部修改只加载相关指南，避免重做整篇论文。每个模块配有详细英文操作指南。

| Skill | 主要能力 |
|---|---|
| [paperarc](skills/paperarc/SKILL.md) | 全稿或多环节修订总入口 |
| [paperarc-discovery](skills/paperarc-discovery/SKILL.md) | 真实文献调研、刊会规则、引文和独立附录书目 |
| [paperarc-argument](skills/paperarc-argument/SKILL.md) | 科学问题、真实研究空白、核心创新与审稿视角 |
| [paperarc-proof](skills/paperarc-proof/SKILL.md) | 数学定义、推导、紧界、复杂度与伪代码 |
| [paperarc-evidence](skills/paperarc-evidence/SKILL.md) | 实验对比、消融、统计口径、数据与结果可信性 |
| [paperarc-narrative](skills/paperarc-narrative/SKILL.md) | 标题、摘要、引言、相关工作、方法、结果、讨论、结论及语言润色 |
| [paperarc-visuals](skills/paperarc-visuals/SKILL.md) | 动机图、Pipeline、科研结果图、案例图与表格 |
| [paperarc-typeset](skills/paperarc-typeset/SKILL.md) | LaTeX、Word、公式、图表、编号、题注与出版版式 |
| [paperarc-submit](skills/paperarc-submit/SKILL.md) | 逐条返修、正文补充材料一致性、编译及终稿 |

## 安装和使用

将仓库放到本地，在仓库目录运行：

```bash
python scripts/install.py --dest ~/.codex/skills
```

Windows PowerShell：

```powershell
python scripts/install.py --dest "$env:USERPROFILE\.codex\skills"
```

如使用其他支持 Agent Skills 的客户端，指定其对应技能目录。也可手工复制 `skills/` 下所需文件夹；总入口需配套安装全部模块。安装后按客户端要求重新发现技能。

```text
$paperarc 对当前论文进行投稿前精修，保持已确认的科学主线、数据与图表，修订存在实质问题的内容并生成最终论文。
```

局部任务可直接调用：

```text
$paperarc-discovery 仅修补充材料参考文献，按照目标刊会要求排序和编号，编译确认与正文其他部分无冲突。
```

更多使用示例：[总入口示例](skills/paperarc/references/examples.md)。

## 科研原则

以真实的理论、实验和文献支撑科学贡献。正文直接陈述研究发现，将必要条件写入相关定义、方法和结果。使用实际数据绘图，以渲染后的 PDF 检查排版。

项目可使用智能体当前具备的检索、计算、绘图与文档工具；没有这些能力时，明确实际能够完成的部分。详细的英文指南按主题读取，不必在每次任务中全部加载。

## 可直接运行的科研工具

- [BibTeX 引文顺序](skills/paperarc-discovery/scripts/bib_order.py)：从编译得到的 .aux 中提取首次引用顺序。
- [成对效应估计](skills/paperarc-evidence/scripts/paired_delta.py)：按独立单位等权的配对差值与 Bootstrap 区间（仅适用对应估计量）。
- [点与区间图](skills/paperarc-visuals/scripts/interval_plot.py)：用真实输入估计值及置信区间绘制矢量 PDF 和高清 PNG（需要 Matplotlib）。

[示例](examples/README.md) 中的数据均明确为模拟示例，不代表科研结论。

支持 GitHub CLI 技能安装命令的用户还可在项目中安装（gh 2.90.0+ 的预览命令，见 [官方说明](https://cli.github.com/manual/gh_skill_install)）：

```bash
gh skill install . --from-local --all --agent codex --scope project
```


## 本地验证

```bash
python scripts/validate.py
python -m unittest discover -s tests
```

验证项目格式、文档链接和安装行为。

许可证：[MIT](LICENSE)。项目设计参考：[ACKNOWLEDGMENTS](ACKNOWLEDGMENTS.md)。
