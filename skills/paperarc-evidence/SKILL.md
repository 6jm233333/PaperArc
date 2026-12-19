---
name: paperarc-evidence
description: Design and interpret experiments, build matched comparisons, choose estimands and uncertainty methods, and report ML, benchmark, and applied results.
---

# Experimental evidence

Use this skill to design an evaluation, analyze available results, or revise experiment sections. In design mode, return a minimal experiment matrix. In analysis mode, derive estimates from the supplied records. In revision mode, align prose and tables with completed analyses and identify claims that need further evidence.

## 1. Decide what each experiment answers

Write the main question as: "For [target population or workload], how much does [change] affect [outcome] compared with [alternative] under [conditions]?" Define the smallest difference that would matter if a justified threshold exists. Assign one question to each row below; omit rows that do not bear on a manuscript claim.

| Experiment | Question | Minimum useful comparison |
| --- | --- | --- |
| Main comparison | Does the proposed change improve the target outcome? | Proposed method versus the strongest credible matched baseline on the same evaluation units |
| Component ablation | Which component contributes within the full method? | Full method versus removal or substitution of one component with the remaining setup fixed |
| Mechanism probe | Does the method respond to the factor it claims to use? | Matched cases that vary that factor, with expected behavior specified for both changes and invariances |
| Robustness | How quickly does performance degrade under a plausible change? | Same methods across prespecified shift levels, with the base condition and error types visible |
| External evaluation | Does the result transfer to a new population, site, source, or time period? | Frozen pipeline on the new data; show local recalibration separately if performed |
| Resource comparison | What improvement is attainable at a fixed cost or workload? | Match budget or operating point and report measured cost alongside performance |

Use direct comparisons first, then evidence that explains or qualifies the result. Give each proposed run a stated decision: what would an improvement, negligible difference, or reversal change in the manuscript?

## 2. Build the matched comparison

1. Include a strong simple baseline and a credible current method when available. For a published competitor, check that its input requirements, training data and output definition fit the task. Separate reproduced comparisons from numbers copied from another protocol.
2. Fix eligible cases, input availability and cutoff, reference outcomes, split, preprocessing, tuning budget, calibration, and scoring across arms. Vary only the proposed intervention, or label the result as a comparison of entire pipelines.
3. If the method changes two factors together, estimate the relevant two-factor contrasts. For architecture and data volume, cross old/new architecture with old/new training volume where feasible. Keep the starting configuration and all resulting cells visible.
4. Split at the unit that could carry information between sets: patient, work, source family, site, or time block. Check shared records and pretraining overlap when these could alter the comparison. Use development data to choose a model or threshold, then freeze both before evaluation.
5. If abstentions, failures, or exclusions differ by arm, show outcomes on a shared eligible set with prespecified failure handling. Report coverage and conditional quality separately. For an abstaining system, also compare quality at matched coverage.

## 3. Specify the estimate and uncertainty

- Write down the endpoint, denominator, target population, unit and weight, contrast direction, and interval method before scoring. State whether the claim targets a typical patient, a typical window, a typical source, or a fixed benchmark. Mark analyses chosen after seeing the test set as exploratory.
- For a decomposable loss, let the unit effect be its mean baseline loss minus its mean proposed loss on matched observations. Average these effects for an equal-unit estimand. For a higher-is-better score, reverse the subtraction. For a difference in improvements across two settings, compute the contrast within each unit and average those contrasts.
- Resample the independent units jointly across methods and settings; keep all matched observations attached. Use source-level or site-level resampling when the claim targets new sources or sites and the design supports it. Keep temporal blocks intact when adjacent observations are dependent. Report the number of independent units.
- For AUROC, F1, or another nonlinear pooled metric, recompute the complete metric and paired contrast in each resample. State how replicates with an undefined metric are handled. A mean of unit-level scores answers a different question.
- Distinguish test-unit sampling uncertainty from variation across training seeds. Report which sources of variation the interval includes. For few clusters, show unit effects and use a design-appropriate small-sample method where possible; avoid confident generalizations from a narrow-looking interval.
- Calculate from unrounded values. Label absolute changes in proportions as percentage points; give the baseline for relative changes. Identify primary and secondary contrasts and address multiplicity when making joint confirmatory claims.

## 4. Interpret the pattern

- **Main result improves, mechanism probe fails:** Report the measured gain and leave the proposed mechanism unconfirmed. Inspect the cases where changing the factor should change the outcome.
- **Aggregate improves, consequential errors increase:** Report both with denominators. Compare the methods at the same operating point or workload if the trade-off depends on thresholds.
- **Interval spans meaningful benefit and harm:** Report an inconclusive estimate. Use an equivalence claim only when a justified margin and appropriate analysis support it.
- **External gain shrinks:** Separate changes in case mix, outcome prevalence, and measurement protocol where supported. Keep results from a frozen model distinct from results after site adaptation.
- **Only filtered or simulated results are available:** Report the eligible fraction or the data-generating assumptions next to the estimate, and specify which broader claim the result cannot establish.
- **Ablation changes training or input availability:** Say which factors the comparison combines. If isolating the contribution matters, add a matched control or narrow the claim.

## 5. Report the result in the right form

| Study | In the main table or figure | In Methods or caption |
| --- | --- | --- |
| ML or systems | Both arm values, paired effect and interval, consequential error rates, and cost or coverage when relevant | Split and selection unit, seeds, input budget, threshold selection, runtime hardware, and failure handling |
| Benchmark | Per-condition results, denominators, coverage, and the prespecified aggregate | Version, task and label construction, source grouping, scoring, and hidden-test procedure |
| Clinical or field | Participant or site counts, calibration and decision-point performance, exclusions and missingness | Eligibility and timing, reference outcome, clustering, and whether the evaluation is retrospective or prospective |
| Laboratory or engineering | Per-condition effect with repeatability or measurement uncertainty | Instrument and calibration, units, operating ranges, replicate design, and measurement resolution |
| Simulation or numerical study | Results across parameter regimes with Monte Carlo uncertainty where relevant | Data-generating process, parameter ranges, replicates, and a reference solution when available |

Add a short result sentence that states the effect, its uncertainty, and the comparison to which it applies. Explain any design feature that changes this interpretation, such as shared pretraining data, incomplete exposure coverage, or the absence of a prospective intervention.

## Worked example: why weighting matters

In a synthetic loss comparison, patient A contributes 10 matched windows, with a mean loss of 0.20 for baseline and 0.16 for the proposed method. Patient B contributes 2 matched windows, with means of 0.10 and 0.12. Their improvements are +0.04 and -0.02. The equal-patient improvement is **+0.01**; the equal-window improvement is **+0.03**, because A contributes five times as many windows. Choose the weight that fits the question. With only two patients, these numbers demonstrate the calculation and provide little evidence of generalization.

The [paired effect helper](paired_delta.py) accepts `unit,baseline,proposed` CSV columns, with a matched observation per row. For a loss improvement:

```bash
python paired_delta.py observations.csv --direction baseline-minus-proposed
```

It averages within each unit and reports the equal-unit effect and a percentile bootstrap interval. For a paired contrast across settings, supply the two aligned setting-level effects per unit and choose the subtraction direction. Use a custom analysis for nonlinear metrics, clustered units beyond the supplied ID, or unequal target weights.

## Working template

Question | Evaluation set | Unit and weights | Baseline | Matched conditions | Metric and contrast | Effect and interval | Decision or claim
