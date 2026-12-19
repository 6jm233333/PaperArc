# PaperArc benchmark

**36 deterministic synthetic tasks, four per skill, with task-specific structured reference answers.** The evaluation checks whether an agent preserves scientific facts, performs straightforward derivations and calculations, selects the relevant workflow, responds to scope, and maintains publication consistency.

This benchmark uses independently authored fictional inputs, intended to test research task behavior without external datasets or copyrighted paper text. The award-paper library is separate: it is a reading resource, not an evaluation dataset.

## Files

- [tasks.jsonl](tasks.jsonl): prompts and expected answer field names; give the agent only this file and the skills during a run.
- [reference_answers.jsonl](reference_answers.jsonl): structured reference answers and reasoning. Reserve for scoring.
- [evaluate.py](evaluate.py): dependency-free evaluator, supporting field- and case-level scores with per-skill breakdown.
- [rubric.md](rubric.md): human evaluation for writing, review, and figure quality that structured checks cannot capture.

## Task categories

| Skill | Tests |
| --- | --- |
| paperarc | scope selection, routing, preserving existing results and source |
| discovery | citation order, duplicate references, source authority, supplement bibliography |
| argument | novelty type, conditional failure, confounded claims, association vs causation |
| proof | sharp probability bounds, asymptotic complexity, logical implication |
| evidence | pairing, effect calculation, matched controls, confidence intervals |
| narrative | faithful results, paragraph organization, scientific interpretation |
| visuals | figure encodings, interval calculation, missing data, schematic vs empirical plot |
| typeset | equation preservation, caption placement, spanning floats, translation fidelity |
| submit | reviewer response, cross-document consistency, anonymity, correct deliverables |

## Run the evaluation

1. Start a fresh agent session for each task or a fixed isolated batch. Supply the tasks' `prompt` and `answer_fields`, but do not provide the reference answers.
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

Run the evaluator fixture check:

```bash
python benchmarks/evaluate.py --self-check
```

The reference-answer fixture should score 36/36 and the empty fixture 0/36. This validates evaluator behavior, not the performance of any language model. No live-model comparison scores are bundled. The human-review rubric assesses the quality of substantive artifacts, including clarity and scientific presentation, separately from structured correctness.
