# PaperArc

<p align="center">
  <img src="https://github.com/6jm233333/PaperArc/raw/0808b9613580118f4260ff6e93be17e208b018bf/assets/paperarc-cover.svg" alt="PaperArc research task, coordinator, and output" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-20897E?style=flat-square" alt="MIT license"></a>
  <a href="#skill-index"><img src="https://img.shields.io/badge/Agent%20Skills-9-416EAB?style=flat-square" alt="Nine Agent Skills"></a>
  <a href="https://github.com/6jm233333/PaperArc/actions/workflows/check.yml"><img src="https://github.com/6jm233333/PaperArc/actions/workflows/check.yml/badge.svg" alt="Skill validation"></a>
</p>

<p align="center">
  <a href="README.zh-CN.md">中文</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#skill-index">Skill index</a> ·
  <a href="#example-prompts">Examples</a> ·
  <a href="#paperarc-benchmark">Benchmark</a>
</p>

**PaperArc is an open-source research toolkit for AI coding and writing agents, covering the scientific argument, evidence, manuscript, figures, and submission materials.** It connects nine composable Agent Skills into a single workflow. Each specialist can also be called directly for an individual research task, from a mathematical proof to a figure or a bibliography.

## Why PaperArc?

A compelling paper requires more than fluent prose. Its question must matter, its contribution must be clear, its claims must follow from the evidence, and its presentation must let readers see why the result matters.

PaperArc gives research agents a practical workflow for tackling those questions together:

- **Research reasoning:** find the closest literature, formulate a precise gap, and align contributions with the evidence.
- **Scientific support:** check definitions, mathematical proofs, experimental design, statistics, and the interpretation of results.
- **Manuscript craft:** build a coherent story from title to conclusion, with clear scientific language and publication-quality figures.
- **Publication preparation:** bring equations, captions, references, supplementary material, reviewer responses, and final files into alignment.

The toolkit is organized around tasks common to scientific publishing, across disciplines, journals, and conferences.

## How it works

![PaperArc architecture: one coordinator and eight specialist skills across research, evidence, communication, and finalization.](https://github.com/6jm233333/PaperArc/raw/0808b9613580118f4260ff6e93be17e208b018bf/assets/paperarc-architecture.svg)

The coordinator, `paperarc`, selects an appropriate scope and loads the relevant specialists. Each skill contains a concise `SKILL.md` entry point and a companion guide for in-depth procedures and examples. The same collection supports a full manuscript refinement, a scientific review, a language polish, or a precise correction.

| Mode | Typical request | Deliverable |
| --- | --- | --- |
| Full manuscript | Refine a paper for a specific venue | Revised manuscript and affected supplements |
| Scientific review | Evaluate novelty, proof, or empirical evidence | Specific findings and concrete revision priorities |
| Targeted edit | Fix one figure, equation, paragraph, or bibliography | The requested artifact and directly affected content |
| Reviewer revision | Resolve revision comments using the existing evidence | Point-by-point response and updated manuscript |

![Two example workflows: coordinated manuscript refinement and targeted supplemental bibliography revision.](https://github.com/6jm233333/PaperArc/raw/0808b9613580118f4260ff6e93be17e208b018bf/assets/paperarc-workflows.svg)

<sub>Figure layout references: Huang et al., [MLAgentBench, ICML 2024](https://proceedings.mlr.press/v235/huang24y.html), Figs. 1–2; Wei et al., [Chain-of-Thought Prompting, NeurIPS 2022](https://proceedings.neurips.cc/paper/2022/hash/9d5609613524ecf4f15af0f7b31abca4-Abstract-Conference.html), Fig. 1. All diagrams were redrawn for PaperArc.</sub>

## Skill index

| Skill | What it does | Typical outputs |
| --- | --- | --- |
| [**paperarc**](skills/paperarc/SKILL.md) | Coordinate research and manuscript work | A complete or multi-stage revision |
| [paperarc-discovery](skills/paperarc-discovery/SKILL.md) | Literature discovery, venue fit, citations | Related-work map, verified bibliography, venue requirements |
| [paperarc-argument](skills/paperarc-argument/SKILL.md) | Research gaps, novelty, contribution, critical review | Claim-to-evidence map, scientific story, review findings |
| [paperarc-proof](skills/paperarc-proof/SKILL.md) | Definitions, proofs, bounds, complexity, pseudocode | Checked derivations, corrected theorem or algorithm |
| [paperarc-evidence](skills/paperarc-evidence/SKILL.md) | Experimental design, baselines, ablations, statistics | Evaluation plan, effect estimates, result interpretation |
| [paperarc-narrative](skills/paperarc-narrative/SKILL.md) | Academic writing and section-level refinement | Title, abstract, introduction, methods, results, discussion |
| [paperarc-visuals](skills/paperarc-visuals/SKILL.md) | Motivation figures, pipelines, quantitative plots, tables | Original schematics, readable figures, consistent tables |
| [paperarc-typeset](skills/paperarc-typeset/SKILL.md) | LaTeX and Word formatting, equations, captions, floats | Compiled and visually inspected manuscript |
| [paperarc-submit](skills/paperarc-submit/SKILL.md) | Revision, supplementary materials, final submission package | Response letter, reconciled manuscript and source files |

## Quick start

PaperArc follows the [Agent Skills specification](https://agentskills.io/). Use it with Codex, Claude Code, or another compatible agent.

### 1. Get the repository

```bash
git clone https://github.com/6jm233333/PaperArc.git
cd PaperArc
```

### 2. Install the skills

**Codex**

```bash
python scripts/install.py --dest ~/.codex/skills
```

**Claude Code**

```bash
python scripts/install.py --dest ~/.claude/skills
```

**Windows PowerShell (Codex)**

```powershell
python scripts/install.py --dest "$env:USERPROFILE\.codex\skills"
```

Install one specialist with `--only paperarc-proof`; list available skills with `--list`. The coordinator uses the complete collection. The installer uses the Python standard library and preserves existing skill directories. You can also copy the skill folders manually to your agent's configured directory.

For GitHub CLI versions supporting the preview skill installer, from this repository root:

```bash
gh skill install . --from-local --all --agent codex --scope project
```

See the [CLI documentation](https://cli.github.com/manual/gh_skill_install). Refresh skill discovery when your client requires it. Search, computation, source editing, and document rendering use the capabilities available to the agent.

### 3. Call a skill

Start with the coordinator for a multi-stage task, or name a specialist for a focused request. The invocation syntax varies by client; pointing the agent to the relevant `SKILL.md` also works.

## Example prompts

| Goal | Prompt |
| --- | --- |
| Refine a paper | Use `$paperarc` to refine the manuscript for the target journal. Preserve the supported results and approved graphics, then compile and inspect the final paper. |
| Assess novelty | Use `$paperarc-argument` to identify the closest prior work, the exact research gap, and the strongest supported contribution. |
| Verify a proof | Use `$paperarc-proof` to check Theorem 1, its attaining construction, and computational complexity. Identify concrete corrections. |
| Improve an experiment | Use `$paperarc-evidence` to check the baselines, data splits, uncertainty estimates, and the interpretation of the primary comparison. |
| Polish the introduction | Use `$paperarc-narrative` to make the research question and methodological contribution clear while preserving the scientific meaning. |
| Redesign a figure | Use `$paperarc-visuals` to refine Figure 3 for a two-column paper. Preserve its values and color semantics. |
| Fix the supplement | Use `$paperarc-discovery` to update only the supplement's bibliography according to the venue's actual reference convention. |
| Prepare a revision | Use `$paperarc-submit` to address the reviewer comments and reconcile the revised manuscript, supplement, and response letter. |

## Learning from published work

The expanded reference collection moves beyond general prompts:

| Resource | Contents |
| --- | --- |
| [Award-paper study library](skills/paperarc/references/award-cases.md) | 37 conference-awarded papers from 2022–2026 across ICLR, NeurIPS, ICML, ACL, EMNLP, NAACL, and AAAI; each entry includes its recognition, source, methodological focus, and a transfer question. |
| [Research templates](skills/paperarc/references/templates.md) | 20 fillable templates covering research framing, proof, experimental design, manuscript sections, figures, reviewer responses and final files. |
| [Worked research cases](skills/paperarc/references/examples.md) | 18 concrete, independently authored synthetic cases with prompts and worked outcomes, two per skill, plus eight specialist practice cases in the individual guides. |

## PaperArc benchmark

The [benchmark suite](benchmarks/README.md) contains 36 structured research tasks (four per skill) with 91 independently checkable answer fields. It includes an offline evaluator, answer keys, per-skill breakdown, and a separate human artifact-quality rubric.

```bash
python benchmarks/evaluate.py --self-check
python benchmarks/evaluate.py --predictions predictions.jsonl --output evaluation.json
```

The evaluator reference fixture passes all 36 tasks and an empty fixture passes none. These are tooling checks, not live-model performance scores. To evaluate a model or compare skill configurations, provide the tasks without the reference answers, use matched settings, and run the scorer on the resulting predictions.

## Runnable helpers

Three small Python utilities support recurring research tasks. They can be used independently of the agent.

| Tool | Purpose |
| --- | --- |
| [`bib_order.py`](skills/paperarc-discovery/scripts/bib_order.py) | Extract first-occurrence citation keys from a compiled LaTeX AUX file. |
| [`paired_delta.py`](skills/paperarc-evidence/scripts/paired_delta.py) | Estimate an equal-unit paired difference and percentile bootstrap interval. |
| [`interval_plot.py`](skills/paperarc-visuals/scripts/interval_plot.py) | Generate a point-and-interval plot in vector PDF and PNG from supplied estimates. |

Each script provides `--help`. The plotting utility requires Matplotlib. [Example inputs](examples/README.md) are synthetic demonstrations.

## Repository

```text
PaperArc/
├── skills/              # Coordinator and eight specialists
├── assets/              # Original vector illustrations
├── scripts/             # Skill installer and structural validator
├── tests/               # Installer and helper tests
├── docs/                # Design and workflow notes
├── examples/            # Synthetic helper inputs
├── benchmarks/          # Research tasks, reference answers and scorer
├── .github/workflows/   # Continuous integration
├── README.md
├── README.zh-CN.md
├── ACKNOWLEDGMENTS.md
└── LICENSE
```

Validate the collection locally:

```bash
python scripts/validate.py
python -m unittest discover -s tests
```

For design details, see [docs/design.md](docs/design.md).

## Contributing

Contributions are welcome: stronger methodological examples, useful writing and visualization workflows, clearer installation instructions, and reproducible helper improvements. Open an issue or pull request with the specific skill or workflow you want to improve.

## License and acknowledgments

PaperArc is released under the [MIT License](LICENSE). We thank the researchers and open-source projects that inspired its design and research methodology; see [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) for attribution and source details.
