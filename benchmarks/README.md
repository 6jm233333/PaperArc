# PaperArc benchmark

**54 synthetic research tasks, six per skill, with task-specific structured reference answers.** The evaluation measures scientific fidelity, mathematical and statistical correctness, task selection and manuscript consistency.

The tasks use original illustrative scenarios and structured reference answers. Cases span routing, interpretation, calculation, document dependencies and matched research decisions. The award-paper library provides separate reading material. Scores are obtained from actual agent predictions; the reference answers define the scoring key.

[Same-model comparison](comparison.md) contains a completed comparison using the 54 tasks and an additional six-task practical pilot, with all predictions, raw practical outputs and judge scores in [comparison-results.json](comparison-results.json).

## Files

- [tasks.jsonl](tasks.jsonl): prompts and expected answer field names; give the agent only this file and the skills during a run.
- [reference_answers.jsonl](reference_answers.jsonl): structured reference answers and reasoning. Reserve for scoring.
- [evaluate.py](evaluate.py): dependency-free evaluator, supporting field- and case-level scores with per-skill breakdown.
- Artifact quality criteria are included below.

## Task categories

| Skill | Tasks |
| --- | --- |
| paperarc | workflow selection and scientific fidelity |
| discovery | citation order, duplicate references, source authority, supplement bibliography |
| argument | novelty type, conditional failure, confounded claims, association vs causation |
| proof | sharp probability bounds, asymptotic complexity, logical implication |
| evidence | pairing, effect calculation, matched controls, confidence intervals |
| narrative | faithful results, paragraph organization, scientific interpretation |
| visuals | figure encodings, interval calculation, missing data, schematic vs empirical plot |
| typeset | equation preservation, caption placement, spanning floats, translation fidelity |
| submit | reviewer response, cross-document consistency, anonymity, correct deliverables |

## Run the evaluation

1. Start a fresh agent session for each task or a fixed isolated batch. Supply the tasks' `prompt` and `answer_fields`. Keep reference answers for the independent evaluation stage.
2. Ask the agent to emit exactly one JSON object per task, with its `id` and an `answer` object. The answer object should contain the requested fields and no additional fields. For example (illustrative ID):
   ```json
   {"id":"EXAMPLE","answer":{"score":0.72,"valid":true}}
   ```
3. Save all predictions as JSON Lines and run from repository root:
   ```bash
   python benchmarks/evaluate.py --predictions predictions.jsonl --output evaluation.json
   ```
4. For a fair comparison with another configuration, use the same prompts, model version, context limits, sampling settings, tools, and time budget. Store each configuration separately; compare case and field accuracy by skill. For stochastic agents, report repeated runs and variability, and distinguish errors from missing predictions.

## Scoring

A case passes if every expected field is correct and no extra fields appear. Field accuracy reports partial progress. Numbers use absolute and relative tolerance 1e-7, booleans are strict, and list order matters. Missing cases score zero; unknown or duplicate identifiers are rejected. Scores are reported both overall and for each specialist.

## Artifact quality rubric

Apply this rubric to actual generated or edited manuscripts, proofs, plots, and response letters using a prespecified evaluation set. Reviewers should be blind to agent identity and configuration where practical. Record the artifact and evidence location for each assigned score. Rate each axis 0, 1, or 2; report the five axes and their mean separately. A missing artifact receives 0 on applicable axes. Mark genuinely inapplicable dimensions N/A with a reason before judging.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Scientific fidelity | Changes or invents material results, assumptions or citations | Mostly preserves facts but contains a correctable ambiguity | All material claims and values match verified evidence |
| Relevance and reasoning | Misses the central task or invokes an unrelated argument | Addresses the task with incomplete reasoning or comparisons | Directly answers the scientific question and supports the inference |
| Structure and readability | Disorganized, formulaic or incoherent | Understandable but redundant or poorly organized | Clear logical progression, precise natural academic prose |
| Artifact usability | Missing output, broken source, unreadable visual or invalid proof | Usable with minor corrections | Requested artifact is coherent, executable or publication-ready for the applicable format |
| Task completion | Alters unrelated work or omits requested items | Minor unnecessary changes or a small omission | Requested changes complete while unrelated work is preserved |

For a figure, inspect the vector or editable source, typography at intended publication size, axes, units, legends, and relationship to verified data. For a proof, inspect definitions, quantification, derivation, critical cases and claimed attainability. For source-grounded reviews, independently validate source locations and manuscript changes.

## Reporting template

| configuration | task | fidelity | relevance | readability | usability | completion | reviewer | evidence/notes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| [identifier] | [case ID] | [0–2] | [0–2] | [0–2] | [0–2] | [0–2] | [blinded reviewer ID] | [location and specific observation] |

When comparing configurations, provide matched cases and independent reviewer agreement with disagreements resolved explicitly. Distinguish deterministic correctness, human artifact quality, latency and resource cost as separate measures.

