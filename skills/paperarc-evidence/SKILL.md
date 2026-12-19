---
name: paperarc-evidence
description: Design fair experiments, select baselines and ablations, calculate statistical effects, and interpret empirical findings.
---

# Experimental evidence

Start with the scientific question and the observation that would answer it. Identify the primary outcome, comparator, independent unit, cohort or dataset, evaluation protocol and available evidence. Organize results by question: direct comparison, mechanism analysis, robustness, and external evaluation when applicable.

## Experimental design

Match information cutoff, label definition, training sample, tuning and calibration procedure, compute and scoring across comparisons. Use validation data for model selection and a held-out test set for the intended estimate. Group related observations by patient, document, subject, site or source as appropriate. Examine pretraining-data overlap, duplicates and shared records.

Select representative recent methods and a strong simple baseline. Ablate one factor at a time; where architecture and data volume change together, add controls to isolate each factor. Record settings, resources and random seeds sufficient for reproduction.

| Study type | Focus |
| --- | --- |
| ML or systems | Matched inputs, compute, baseline strength, error categories, latency and throughput |
| Clinical | Population, endpoint, sample selection, calibration, patient/site grouping and applicable TRIPOD/STROBE/CONSORT guidance |
| Engineering or laboratory | Instruments, calibration, units, operating conditions, repeats and measurement error |
| Theory and simulated studies | Data-generating process, parameter ranges, assumptions and comparison to attainable bounds |
| Qualitative/review studies | Search/sampling scheme, coding criteria, reviewer agreement and interpretation |

## Statistics

Calculate effects from unrounded source results. Specify metric direction, unit, weighting, denominators and uncertainty. Distinguish percentage points from relative change, macro from micro averages, prediction from causal effect, and theoretical bounds from observed performance.

For repeated observations, aggregate at the independent unit; resample matching observations together. Choose intervals and tests appropriate for pairing, clustering and temporal dependence. Report the primary estimate and confidence interval. Explain uncertainty and relevant comparisons when interpreting results.

Evaluate error categories alongside aggregate metrics when different errors have different implications. Use measured resource costs for efficiency claims and appropriate independent data for generalization.

## Example

A study reports pooled-window and equal-patient performance with different results. The first weights every window equally; the second weights patients equally. Specify both estimands, choose the one that answers the scientific question and resample patient pairs.

The [paired effect helper](paired_delta.py) accepts CSV columns `unit,baseline,proposed`. Example:

```bash
python paired_delta.py observations.csv --direction baseline-minus-proposed
```

The resulting difference and percentile bootstrap interval use equal weights over units.

## Working template

Question | Cohort | Independent unit | Baseline | Matched conditions | Primary metric | Effect | Interval | Interpretation
