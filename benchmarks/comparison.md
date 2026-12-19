# PaperArc: same-model comparison

**19 December 2026.** We compare the same research-assistance model with and without the PaperArc instructions on two kinds of task. All answers and scores are available in [comparison-results.json](comparison-results.json).

## Results

| Evaluation | Task prompt only | With PaperArc |
| --- | ---: | ---: |
| Structured benchmark, run A | 54/54 | 54/54 |
| Structured benchmark, run B | 54/54 | 54/54 |
| Structured fields, both runs | 296/296 | 296/296 |
| Practical manuscript tasks, judge 1 | 25/30 (83.3%) | 26/30 (86.7%) |
| Practical manuscript tasks, judge 2 | 25/30 (83.3%) | 26/30 (86.7%) |
| Executable figure task | PDF generated | PDF generated |

Both configurations reached the ceiling of the 54 structured tasks. The practical pilot gained one rubric point out of 30 (+3.3 percentage points); both judges gave the same scores. The difference concerns explicit definition of the earlier reference windows in an abstract revision.

### Practical tasks

| Task | Task prompt only | With PaperArc |
| --- | ---: | ---: |
| P01. Abstract revision | 2/5 | 3/5 |
| P02. Sharp joint-information bound | 5/5 | 5/5 |
| P03. Paired evidence with missing outputs | 5/5 | 5/5 |
| P04. Executable figure correction | 5/5 | 5/5 |
| P05. Point-by-point review | 4/5 | 4/5 |
| P06. Supplement references and typography | 4/5 | 4/5 |
| Total | 25/30 | 26/30 |

Both configurations computed the sharp bounds, handled missing data correctly and generated valid plots. Both could improve how they connect selected thresholds with F1, specify prospective validation, and verify that the main bibliography is unchanged. This six-task pilot measures completion of predefined requirements; larger independent artifact evaluations are needed to estimate a general improvement.

## Method

- Structured: 54 existing public illustrative tasks, 148 answer fields, two fresh-context runs for each condition, scored using the repository's deterministic evaluator.
- Practical: six independently written fictional manuscript tasks in an additional pilot; one fresh-context answer per condition; five binary criteria per case fixed before either run. Two independent judges received both outputs under anonymous candidate IDs and the same rubric. The two plotting scripts were run successfully and the generated PDFs inspected.
- Both conditions inherited the same ChatGPT agent model and reasoning effort. The execution interface did not expose an exact model snapshot, temperature or token budget. The baseline received task prompts, and the PaperArc condition additionally received applicable `SKILL.md` instructions. No web search or external research was required. The answer key was reserved for scoring.
- The JSON includes the raw predictions and per-case machine scores for every structured run, all six practical prompts and the frozen rubric, both practical outputs, the mapping of anonymous cases to conditions, individual judge ratings and plot execution results.

To reproduce the structured evaluation from the saved predictions:

```bash
python - <<'PY'
import json
from pathlib import Path
record = json.loads(Path("benchmarks/comparison-results.json").read_text())
for name, run in record["structured_runs"].items():
    Path(name + ".jsonl").write_text("".join(
        json.dumps(row) + "\n" for row in run["predictions"]))
PY
python benchmarks/evaluate.py --predictions baseline_a.jsonl
python benchmarks/evaluate.py --predictions skill_a.jsonl
python benchmarks/evaluate.py --predictions baseline_b.jsonl
python benchmarks/evaluate.py --predictions skill_b.jsonl
```

Use the provided practical prompts and rubric to repeat the comparison with fresh contexts and new independent judges. See the [published-paper demonstration](../skills/paperarc/references/published-demo.md) for a separate example using actual reported research values.
