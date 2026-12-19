---
name: paperarc
description: Develop scientific questions and refine research manuscripts from literature and theory through experiments, writing, figures, layout, review and publication. Use for whole-paper work, research plans, multi-part revisions, or routing a focused task to the relevant specialist.
---

# PaperArc

Start with the author's material and intended scientific contribution. Produce the requested research or publication artifact, using only the specialists needed for the task.

## Choose a workflow

| Request | First action | Route |
| --- | --- | --- |
| Develop a research idea | Identify the object, unresolved question and closest work | discovery → argument → proof or evidence |
| Evaluate a manuscript | Identify the central claim and decisive supporting result | argument → discovery, proof or evidence as relevant |
| Refine a complete draft | Read the latest main text and supplement together | argument → proof/evidence → narrative → visuals/typeset → submit |
| Respond to reviewers | Extract each reviewer request and locate its affected material | submit → relevant specialists → targeted typeset |
| Improve a single item | Find the specified paragraph, equation, plot, table or reference list | Select the matching specialist only |

The author's requested deliverable controls the scope. A point edit goes straight to the specified item. An assessment returns findings and exact proposed changes; a revision updates the supplied source when available.

## Collect the material

- Question, contribution, target venue and intended deliverable.
- Current manuscript, supplement, figure/table sources, reference database and recorded results, according to the task.
- For new research, the available datasets, computational resources, closest papers and feasible evaluation.
- For a revision, the review letter and relevant current files.
- For a stylistic change, an accepted paper by the author or a comparable published example when available.

Resolve ordinary missing details from the material and official sources. Ask for a decision when alternatives would change the research question, actual measurements, experiment design, or intended deliverable.

## Connect the science to the paper

1. **Define the question.** State the scientific object, unresolved distinction and its consequence. Identify the closest existing result and exact advance.
2. **Choose the decisive support.** For theory, formulate the theorem and proof obligations. For an empirical claim, identify the matched comparison, unit of analysis, observed effect and uncertainty. For a dataset, specify capability, construction, evaluation and documented coverage.
3. **Build from the support.** Write the contribution around the demonstrated result, using its actual conditions. Organize the introduction, methods, results and discussion around that contribution. Use the same symbols, denominators and terminology throughout.
4. **Design the communication.** Give each figure or table a scientific purpose, select a comparable published layout, and render it from the relevant source. Match the venue's formatting requirements.
5. **Finish the requested artifact.** Reconcile changed values and references across affected sections and files. Compile the manuscript, inspect the affected pages and return the usable result.

For a manuscript whose science is already established, start at step 3. For an unclear or unsupported claim, work on step 2 before polishing the prose. If the requested revision uses existing evidence, derive the strongest statement that follows from it and identify any genuinely new study as future work.

## Specialists

| Skill | Load for | Main output |
| --- | --- | --- |
| [paperarc-discovery](../paperarc-discovery/SKILL.md) | Literature, related work, venue selection, citation lists | Closest-paper comparison and verified sources |
| [paperarc-argument](../paperarc-argument/SKILL.md) | Scientific gap, novelty, contributions and story | Research question and claim-to-evidence map |
| [paperarc-proof](../paperarc-proof/SKILL.md) | Definitions, theorems, bounds, algorithms | Proof, counterexample or corrected proposition |
| [paperarc-evidence](../paperarc-evidence/SKILL.md) | Experimental design, baselines, statistics and findings | Comparison design or computed results |
| [paperarc-narrative](../paperarc-narrative/SKILL.md) | Abstract, introduction, methods, results and discussion | Revised section or coherent draft |
| [paperarc-visuals](../paperarc-visuals/SKILL.md) | Scientific diagrams, plots and tables | Editable figure source and publication export |
| [paperarc-typeset](../paperarc-typeset/SKILL.md) | Equations, LaTeX, Word, cross-references and formatting | Compiled and readable manuscript |
| [paperarc-submit](../paperarc-submit/SKILL.md) | Review, point-by-point response, supplement and final package | Revised manuscript and corresponding publication files |

Carry forward the research question, selected source passages, evidence locations, key definitions and requested output when moving between specialists. Reuse existing work and tools; load only the relevant references.

## Work with published examples

- [Award paper library](references/award-cases.md): 37 awarded papers and focused reading routes for research design, evidence and presentation.
- [Research templates](references/templates.md): 20 fillable structures from question to final package.
- [Worked cases](references/examples.md): 20 worked exercises showing both focused and integrated use.

Select an example by contribution type and the problem it solves. Read its primary paper and relevant figure, table, theorem or method; transfer its structural principle to the author's own research.

## Example: manuscript and supplement

**Request:** A retrieval manuscript reports recall rising from 0.72 to 0.77 on a fixed test collection. The abstract claims general-purpose reasoning. The supplement has repeated citations; the target requires independent numeric references.

**Route:** argument → evidence → narrative; discovery → typeset for the supplement.

**Result:** Center the manuscript on retrieval effectiveness in the tested collection; report the five-percentage-point recall gain, then explain the actual retrieval mechanism. Preserve the observed measurements. Renumber the supplement by its citation order and compile it independently, leaving the main bibliography unchanged.
