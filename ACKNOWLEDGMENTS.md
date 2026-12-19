# Acknowledgments

PaperArc brings together manuscript refinement methods, practical editorial guidance, and a modular Agent Skills layout. The following sources informed its development.

## Editorial and research methodology

These resources directly informed the research and writing guidance used when drafting and refining PaperArc's own instructions.

| Project | Contribution to PaperArc's guidance | Upstream license |
|---|---|---|
| [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) | Scientific framing, research design, literature review, manuscript refinement, and pre-submission review | [CC BY-NC-SA 4.0](https://github.com/HKUSTDial/Supervisor-Skills/blob/main/LICENSE), Copyright (c) 2026 Yuyu Luo (methodology) and contributors |
| [AIScientists-Dev/academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer) | Precise academic prose, alignment of claims with evidence, and removal of repetitive or formulaic language | [MIT](https://github.com/AIScientists-Dev/academic-humanizer/blob/main/LICENSE), Copyright (c) 2026 AIScientists-Dev |
| [Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) | Direct scientific statements, natural integration of research conditions, and concise result interpretation | [MIT](https://github.com/Kiterlin/anti-defensive-writing/blob/main/LICENSE), Copyright (c) 2026 Kiterlin |
| [Adkid-Zephyr/anti-defensive-writing-Skill](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill) | Contribution-led academic narrative and purposeful experiment presentation | [MIT](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill/blob/main/LICENSE), Copyright (c) 2026 Adkid-Zephyr |

## Project structure and technical references

| Resource | Role in PaperArc |
|---|---|
| [Agent Skills specification](https://agentskills.io/specification) | Skill directory structure, discovery metadata, and local resources |
| [anthropics/skills](https://github.com/anthropics/skills) | Examples of modular skill packaging |
| [openai/skills](https://github.com/openai/skills) | Examples of Codex skill organization and documentation |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Reference for structured scientific workflows, statistical analysis, and executable helpers |
| [openags/paper-search-mcp](https://github.com/openags/paper-search-mcp) | Reference for scholarly discovery and literature verification |
| [ChenLiu-1996/figures4papers](https://github.com/ChenLiu-1996/figures4papers) | Reference for scientific figure design, reusable plotting patterns, and export formats; upstream [CC BY-NC 4.0](https://github.com/ChenLiu-1996/figures4papers/blob/main/LICENSE) |
| [ningzimu/image-to-editable-ppt-skill](https://github.com/ningzimu/image-to-editable-ppt-skill) | Reference for workflows involving editable diagrams |

## PaperArc implementation and dependencies

The PaperArc-specific skill instructions, detailed guides, installer, citation-key reader, paired-effect estimator, interval-plot helper, and tests were written for this project. The projects above informed the methods and design. Their skill folders, source-code distributions, and example assets are not bundled or invoked as required dependencies.

The local installer, citation-key reader, and paired-effect helper use the Python standard library. The interval-plot helper requires [Matplotlib](https://matplotlib.org/). The GitHub CLI provides an optional installation route. GitHub Actions runs the repository tests using its checkout and Python setup actions.

PaperArc's package license is provided in [LICENSE](LICENSE). Each referenced project retains its own copyright and licensing terms; the upstream license links above identify the terms of those resources.

## Case-library and benchmark design references

| Resource | Role in the expanded PaperArc library |
|---|---|
| [FeijiangHan/Top-Conference-Best-Papers](https://github.com/FeijiangHan/Top-Conference-Best-Papers) | Discovery index for award-winning papers; the PaperArc catalog records independently checked conference announcements and original publications |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Design reference for structured research workflows, examples, evaluation cases, and an explicit distinction between tooling tests and model evaluation |
| [Imbad0202/academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex) | Reference for Codex-native research workflow organization |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | Reference for task-oriented writing and scientific visualization examples |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | Reference for lightweight Markdown workflow design and reproducible research iterations |

The worked cases, templates, benchmark questions, reference answers and scoring code in this expansion are independently authored. The award case library links to publications and official conference announcements. It does not redistribute paper text, figures, external skill folders, or code. None of the referenced projects is a required runtime dependency.
