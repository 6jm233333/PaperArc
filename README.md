# PaperArc

<p align="center">
  <img src="https://github.com/6jm233333/PaperArc/raw/da514fd91171388a5d2373068f187b24c435d8b7/assets/paperarc-cover.svg" alt="PaperArc research workflow" width="100%">
</p>
<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-333333?style=flat-square" alt="MIT license"></a>
  <a href="#skills"><img src="https://img.shields.io/badge/Agent%20Skills-9-333333?style=flat-square" alt="Nine skills"></a>
</p>
<p align="center"><a href="README.zh-CN.md">中文</a> · <a href="#quick-start">Quick start</a> · <a href="#research-library">Research library</a> · <a href="#benchmark">Benchmark</a></p>

**An open-source collection of Agent Skills for scientific research and academic writing.** PaperArc connects literature discovery, scientific contribution, mathematical theory, experiments, writing, figures, typesetting and publication preparation. Use a specialist for one task or the coordinator for an entire manuscript.

## See PaperArc in action

[Published-paper example](skills/paperarc/references/published-demo.md): a conclusion revision and a figure redrawn from reported values of a clinical time-series paper. The example includes the original passage, revised prose, source-linked evidence and editable plotting code.

[Same-model evaluation](benchmarks/comparison.md): 54 structured tasks and six practical manuscript tasks, with complete outputs and scoring details. Both configurations solved all structured cases; the practical pilot scored 25/30 without and 26/30 with PaperArc.

## Skills

![PaperArc skill architecture](https://github.com/6jm233333/PaperArc/raw/da514fd91171388a5d2373068f187b24c435d8b7/assets/paperarc-architecture.svg)

| Skill | Research task |
| --- | --- |
| [paperarc](skills/paperarc/SKILL.md) | Coordinate the research and manuscript workflow |
| [paperarc-discovery](skills/paperarc-discovery/SKILL.md) | Literature, venue fit and bibliography |
| [paperarc-argument](skills/paperarc-argument/SKILL.md) | Research questions, novelty and scientific contribution |
| [paperarc-proof](skills/paperarc-proof/SKILL.md) | Definitions, theorems, proofs and algorithms |
| [paperarc-evidence](skills/paperarc-evidence/SKILL.md) | Experiments, baselines, statistics and interpretation |
| [paperarc-narrative](skills/paperarc-narrative/SKILL.md) | Title, abstract, sections and academic prose |
| [paperarc-visuals](skills/paperarc-visuals/SKILL.md) | Scientific diagrams, plots and tables |
| [paperarc-typeset](skills/paperarc-typeset/SKILL.md) | LaTeX, Word, equations and typography |
| [paperarc-submit](skills/paperarc-submit/SKILL.md) | Reviewer responses, supplements and final manuscript files |

Each specialist is independently usable and contains a task-specific method, decision rules and a worked example. The coordinator connects these methods through the research question and supporting evidence. The optional Python tools live with their respective specialists.

## Quick start

Install with the [Agent Skills CLI](https://github.com/vercel-labs/skills) and choose the required skills and agent:

```bash
npx skills add 6jm233333/PaperArc
```

To install the complete collection locally using Python:

```bash
git clone https://github.com/6jm233333/PaperArc.git
cd PaperArc
python install.py --dest ~/.codex/skills
```

For Claude Code, choose `~/.claude/skills`. On Windows PowerShell, use `"$env:USERPROFILE\.codex\skills"`. Use `python install.py --list` to see available skills or `--only paperarc-proof` to copy one specialist. Install all nine skills to use the coordinator.

PaperArc follows the [Agent Skills specification](https://agentskills.io/specification). Compatible agents provide the search, calculation, document editing and rendering capabilities used by the skills.

## Example requests

For whole-paper work, the coordinator links the research question, closest literature, decisive evidence and manuscript. For a local edit, invoke the relevant specialist directly. The examples below show how different research problems lead to concrete outputs.

![Three worked research examples](https://github.com/6jm233333/PaperArc/raw/da514fd91171388a5d2373068f187b24c435d8b7/assets/paperarc-workflows.svg)

| Task | Prompt |
| --- | --- |
| Develop an idea | Use $paperarc-argument to formulate the main scientific question and contribution. |
| Refine the whole paper | Use $paperarc to refine my manuscript for the target venue using the current evidence. |
| Check a theorem | Use $paperarc-proof to verify the hypotheses, proof and computational complexity. |
| Compare methods | Use $paperarc-evidence to design matched baselines and report the primary effect. |
| Improve a figure | Use $paperarc-visuals to redraw Figure 3 using a comparable published layout, preserving its values. |
| Correct a bibliography | Use $paperarc-discovery to organize references in the supplementary material. |
| Respond to reviewers | Use $paperarc-submit to revise the relevant sections and prepare the response letter. |

<sub>Figure layout references: <a href="https://doi.org/10.1038/s41586-026-10265-5">Lu et al., Nature 2026, Fig. 1a</a> (cover; adapted layout, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>); <a href="https://proceedings.neurips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html">Yang et al., SWE-agent, NeurIPS 2024, Fig. 1</a> (skill architecture); <a href="https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html">Shinn et al., Reflexion, NeurIPS 2023, Fig. 1</a> (worked examples). All content and graphical elements were redrawn for PaperArc.</sub>

## Research library

| Resource | Contents |
| --- | --- |
| [Award-winning papers](skills/paperarc/references/award-cases.md) | 37 awarded papers (2022–2026), six reading routes and seven close-reading notes |
| [Research templates](skills/paperarc/references/templates.md) | 20 reusable structures for research, theory, experiment, writing, figures and revision |
| [Worked cases](skills/paperarc/references/examples.md) | 20 full exercises and solutions, with eight additional examples included in the specialist skills |

## Benchmark

[PaperArc Benchmark](benchmarks/README.md) provides 54 research tasks, 148 answer fields, a reference-answer set, an offline evaluator and artifact-quality criteria. Run agents on the same tasks, then score their exported JSONL answers:

```bash
python benchmarks/evaluate.py --predictions predictions.jsonl --output evaluation.json
```

## Utilities

- [Citation key order](skills/paperarc-discovery/bib_order.py): first-appearance keys from a BibTeX AUX file.
- [Paired effects](skills/paperarc-evidence/paired_delta.py): equal-unit differences and percentile bootstrap intervals.
- [Interval plot](skills/paperarc-visuals/interval_plot.py): PDF and PNG plots from supplied estimates and intervals; requires Matplotlib.

The tools provide command-line help and can run independently.

## Repository

```text
PaperArc/
├── skills/          # Nine Agent Skills and research library
├── benchmarks/      # Research task data, answers and evaluator
├── assets/          # Vector figures
├── install.py
├── README.md
├── README.zh-CN.md
├── ACKNOWLEDGMENTS.md
└── LICENSE
```

Contributions of relevant published cases, practical research methods and reproducible utilities are welcome. See [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) for source attribution and [LICENSE](LICENSE) for the MIT license.
