# PaperArc

**From a scientific question to a publication-ready manuscript.**

[Chinese README](README.zh-CN.md) · [Skill index](#skill-index) · [Get started](#get-started)

PaperArc is an open-source collection of nine composable Agent Skills for scholarly papers. It combines critical research reasoning, evidence-driven writing, precise scientific graphics, and publication typography without binding researchers to one journal, conference, or discipline.

PaperArc loads the relevant part of the scholarly workflow for each request. The coordinator routes whole-paper tasks to the appropriate skills; each specialist also works independently.

## Skill index

| Skill | Use it for |
|---|---|
| [paperarc](skills/paperarc/SKILL.md) | Coordinate a complete or multi-stage manuscript revision |
| [paperarc-discovery](skills/paperarc-discovery/SKILL.md) | Literature, venue fit, citations and bibliographies |
| [paperarc-argument](skills/paperarc-argument/SKILL.md) | Research gaps, novelty, contribution and critical review |
| [paperarc-proof](skills/paperarc-proof/SKILL.md) | Mathematical definitions, proofs, bounds and algorithms |
| [paperarc-evidence](skills/paperarc-evidence/SKILL.md) | Experimental design, statistics, baselines and evidence |
| [paperarc-narrative](skills/paperarc-narrative/SKILL.md) | Section-by-section writing and natural academic language |
| [paperarc-visuals](skills/paperarc-visuals/SKILL.md) | Motivation figures, pipelines, results plots and tables |
| [paperarc-typeset](skills/paperarc-typeset/SKILL.md) | LaTeX / Word layout, equations, captions and rendered pages |
| [paperarc-submit](skills/paperarc-submit/SKILL.md) | Reviewer responses, supplementary materials and final files |

## Get started

Download or clone this project to your computer, then run the optional standard-library Python installer from the repository root:

```bash
# Install the whole collection into a Codex user's skill directory
python scripts/install.py --dest ~/.codex/skills

# Or install into a Claude Code user's skill directory
python scripts/install.py --dest ~/.claude/skills

# Select one specialist only
python scripts/install.py --dest ~/.codex/skills --only paperarc-proof

# List what is available
python scripts/install.py --list
```

On Windows, use a destination appropriate for your agent, e.g. `$env:USERPROFILE\.codex\skills` in PowerShell. You can also copy the directories under `skills/` manually to your agent's supported skills directory. To use the coordinator, install the whole collection. Restart or refresh skill discovery if your client requires it.

For GitHub CLI versions with the skill installer (documented as preview in gh 2.90.0+), run this command from the repository root to install the skills into the current project:
```bash
gh skill install . --from-local --all --agent codex --scope project
```

See the [GitHub CLI skill installer](https://cli.github.com/manual/gh_skill_install) for installation options.

PaperArc follows the Agent Skills folder convention: each skill contains a named `SKILL.md` and, when useful, a detailed English guide under `references/`. It is designed for agents that support that format. The actual search, plotting, computation, document editing, and rendering capabilities come from your agent and its environment.

Installation copies the self-contained skills to your selected directory. External literature lookup and file creation naturally require suitable capabilities.

## Example prompts

**Full paper**
```text
Use $paperarc to refine this manuscript for the target journal.
Preserve supported results and approved graphics; compile and inspect the final paper.
```

**Theory**
```text
Use $paperarc-proof to check the theorem, attainability, and complexity.
Give concrete fixes for genuine errors; do not invent results.
```

**Targeted**
```text
Use $paperarc-discovery to fix only the supplementary bibliography.
Follow the intended citation style, retain cited items, and rebuild numbering.
```

**Visual**
```text
Use $paperarc-visuals to improve Figure 3.
Keep its underlying data and agreed color semantics; fix legibility and alignment.
```

Agents may support different explicit skill invocation syntax; pointing them to a skill's `SKILL.md` also works.

## Design principles

- Scientific evidence: Ground findings in verified sources and observed results.
- Scope-sensitive editing: a targeted fix does not trigger an unnecessary full-paper overhaul.
- Progressive loading: concise entry points and detailed guides are separated to avoid unnecessary context.
- Publication-specific decisions: official instructions outrank generic formatting habits.
- Real artifacts: when the agent can edit and render, inspect the rendered document.

## Repository structure

```text
PaperArc/
├── skills/             # Nine individually loadable Agent Skills
├── scripts/            # Local installer and structural validator
├── tests/              # Installer and package smoke tests
├── docs/               # Skill design and usage notes
├── examples/           # Small synthetic examples
├── .github/workflows/  # Automated structural checks
├── README.md
├── README.zh-CN.md
├── ACKNOWLEDGMENTS.md
└── LICENSE
```

## Runnable helpers

- [Ordered BibTeX citation keys](skills/paperarc-discovery/scripts/bib_order.py): derives first-occurrence keys from a compiled .aux file.
- [Paired effect](skills/paperarc-evidence/scripts/paired_delta.py): equal-unit paired differences with a percentile bootstrap interval, for this specific estimand.
- [Point and interval plot](skills/paperarc-visuals/scripts/interval_plot.py): vector PDF and PNG from supplied estimates and intervals (requires Matplotlib).

[Example input files](examples/README.md) are explicitly synthetic. These helpers are optional and never generate purported empirical data.

Local checks:

```bash
python scripts/validate.py
python -m unittest discover -s tests
```

These tests validate discovery metadata, relative references and installation behavior. 

## License

MIT. See [LICENSE](LICENSE). See [Acknowledgments](ACKNOWLEDGMENTS.md) for design inspiration and the skill format.
