---
name: paperarc-evidence
description: "Design and assess experiments, statistical comparisons, data splits, ablations, robustness, and evidence-based results in empirical, theoretical, engineering or clinical papers."
---

# Evidence: Experimental design and statistics

- Define the main claim, outcome, comparator, independent unit and evaluation conditions. Hold training/evaluation objects, available information, resources, tuning and calibration constant across matched comparisons. Choose strong, relevant baselines under matched evaluation conditions.
- Put the direct experiment first, followed by mechanism-isolating ablations, robustness and external validation if warranted. Use the existing experiment results and perform additional experiments within the requested research plan.
- Verify data provenance, eligibility, split independence, temporal cutoff, leakage, labels and evaluation units. Distinguish patients, records, windows, requests, repeated seeds and independent cases.
- Compute differences from unrounded outcomes where available. Separate percent, percentage-point and relative improvements; macro/micro weighting; empirical performance versus theoretical bounds. Match uncertainty calculations to pairing, clustering and time dependence. Interpret the effect estimate together with its uncertainty.
- Present aggregate performance together with the error categories and tradeoffs relevant to the research question. Distinguish association, predictive utility, causal effect and demonstrated patient or real-world benefit. Label simulations, offline replay, and real deployment separately.
- Use applicable disciplinary reporting standards where relevant. Derive comparisons and statistics from the available observed results.

Read [the detailed guide](references/guide.md) for experiment matrices by study type, comparator design, statistical pitfalls and concrete examples.

## Choose the estimand, then the statistic
Write down the measured quantity and unit before doing arithmetic. A mean across independent people and a mean across their measurement windows estimate different things. Pair observations before calculating differences when the same units are evaluated under both conditions. Use a cluster, repeated-measures or other appropriate method when individual records are dependent. If the stated estimand is an equally weighted mean of paired independent-unit differences, use [scripts/paired_delta.py](scripts/paired_delta.py) on a CSV with unit, baseline, proposed columns, averaging matched rows within unit and bootstrapping units. Positive deltas mean proposed minus baseline. For other estimands and dependent clusters, choose the corresponding statistical estimator and resampling unit. Distinguish confidence intervals from variation across random seeds and label the uncertainty convention.
