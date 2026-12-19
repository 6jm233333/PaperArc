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

PaperArc contains independently developed skill instructions, research resources, its installer, and three small research utilities. The projects above informed its methods and design.

The local installer, citation-key reader, and paired-effect helper use the Python standard library. The interval-plot helper requires [Matplotlib](https://matplotlib.org/). The GitHub CLI provides an optional installation route. The Agent Skills CLI offers an additional way to install the collection.

PaperArc's package license is provided in [LICENSE](LICENSE). Each referenced project retains its own copyright and licensing terms; the upstream license links above identify the terms of those resources.

## Case-library and benchmark design references

| Resource | Role in the expanded PaperArc library |
|---|---|
| [FeijiangHan/Top-Conference-Best-Papers](https://github.com/FeijiangHan/Top-Conference-Best-Papers) | Discovery index for award-winning papers; the PaperArc catalog records independently checked conference announcements and original publications |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Design reference for structured research workflows, applied examples and model evaluation design |
| [Imbad0202/academic-research-skills-codex](https://github.com/Imbad0202/academic-research-skills-codex) | Reference for Codex-native research workflow organization |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | Reference for task-oriented writing and scientific visualization examples |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | Reference for lightweight Markdown workflow design and reproducible research iterations |

The worked cases, templates, benchmark questions, reference answers and scoring code are independently authored. The paper library links to original publications and official award announcements.

## Figure layout references

- [Lu et al., *Towards end-to-end automation of AI research*, Nature 651, 914–919 (2026), Fig. 1a](https://doi.org/10.1038/s41586-026-10265-5): cover workflow layout adapted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); labels, graphic elements, typography and colors redrawn for PaperArc.
- [Yang et al., *SWE-agent*, NeurIPS 2024, Fig. 1](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html): three-part agent/interface/workspace composition.
- [Shinn et al., *Reflexion*, NeurIPS 2023, Fig. 1](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html): example-by-stage matrix and selective highlighting.

All three SVGs use PaperArc-specific content and independently drawn graphical elements.

## Published-paper demonstration

The worked writing and plotting example adapts a short conclusion excerpt and selected Table III summary statistics from Jiaming Liu, Cheng Ding, Jian Wu, Hongxia Xu, and Daoqiang Zhang, [*In-Hospital Stroke Risk-State Classification from PPG-Derived Hemodynamic Features*](https://arxiv.org/html/2602.09328v2), arXiv:2602.09328v2 (2026), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The proposed prose and figure are PaperArc demonstration material; the original publication is unchanged.
