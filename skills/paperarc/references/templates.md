# Research and manuscript templates

These are working structures for researchers and agents. Replace bracketed fields with project evidence, remove sections that do not serve the scientific question, and follow the actual venue instructions. Use the templates as reusable decision records and draft structures; a completed manuscript should read naturally without bracketed fields.

## A. Formulating a research question

### T01. Research problem

| Field | Fill with |
| --- | --- |
| Scientific object | [What is measured, modeled or decided?] |
| Existing approach | [Closest method and what it already achieves] |
| Unresolved problem | [Specific case, assumption or variable it cannot address] |
| Consequence | [Why the distinction changes knowledge, performance or practice] |
| Research question | [Testable question or precise proposition] |
| Proposed advance | [New mechanism, formal result, measurement, dataset or empirical finding] |
| Decisive observation | [What result would support or weaken that advance?] |

One-sentence draft: [Existing approach] addresses [task] under [condition]. We study [unresolved case] and establish [specific advance] through [evidence].

### T02. Claim-to-evidence mapping

| Claim to make | Closest existing result | Exact difference | Required support | Actual location |
| --- | --- | --- | --- | --- |
| [Claim 1] | [Verified citation] | [Change] | [Proof or matched comparison] | [Theorem, Table or Figure] |
| [Claim 2] | [Citation] | [Change] | [Experiment with alternative explanation] | [Location] |
| [Claim 3] | [Citation] | [Change] | [Scope or independent validation] | [Location] |

A claim is ready when the evidence directly addresses its stated scope.

### T03. Literature comparison

| Reference and link | Task and data | Method / main finding | Evaluation conditions | Limiting assumption | Relevance |
| --- | --- | --- | --- | --- | --- |
| [Published paper] | [Cohort/task] | [Contribution] | [Budget/split/metric] | [Verified from source] | [Direct comparison or background] |

Group by technical approach; retain representative seminal studies and recent results. Store source-page, theorem, or table anchors for claims.

## B. Theory and empirical research

### T04. Theorem, proof and algorithm

- **Definitions:** [objects, domains, variables, parameters, units]
- **Assumptions:** [quantifier, dependence, input access, feasibility]
- **Theorem:** For every [instance] satisfying [assumptions], [claim].
- **Upper bound / sufficiency:** [sequence of inequalities or construction].
- **Lower bound / necessity:** [adversarial instance or counterexample].
- **Attainment:** [feasible construction meeting the stated bound / limit].
- **Complexity:** [input representation, preprocessing, core operation, memory].
- **Verification:** [edge cases, exact enumeration for small cases, implementation mapping].

Distinguish algorithm guarantees from empirical checks. Use the strong or weak form actually established.

### T05. Experimental protocol

| Component | Prespecified information |
| --- | --- |
| Task | [Prediction/decision/output and endpoint] |
| Data unit | [Patient, user, document, work, episode] |
| Splits | [Train, validation, held-out test rules and grouping] |
| Baselines | [Closest existing method, simple baseline, matched variant] |
| Matching | [Information cutoff, training size, compute, tuning budget] |
| Primary outcome | [Metric, direction, aggregation, units] |
| Uncertainty | [Resampling unit, pairing, intervals, seeds] |
| Robustness | [Relevant distributions and failure conditions] |
| External validation | [Independent cohort or setting, if available] |

Freeze the primary endpoint and evaluation setup before selecting on the test set.

### T06. Baseline and ablation table

| Model / condition | Data / information | Budget | Primary metric (direction) | Secondary metric | Resource cost |
| --- | --- | --- | ---: | ---: | ---: |
| [Simple baseline] | [same] | [same] | [estimate and CI] | [value] | [unit] |
| [Prior method] | [same] | [same] | [estimate and CI] | [value] | [unit] |
| [Full method] | [same] | [same] | [estimate and CI] | [value] | [unit] |
| [Remove component X] | [same] | [matched] | [estimate and CI] | [value] | [unit] |

Describe changed factors in each row. A training-data change and an architectural change warrant separate controls when their individual effects are claimed.

### T07. Effect estimate and statistical reporting

- Estimand: [mean or risk difference, paired or unpaired].
- Unit and weights: [unit-level aggregation; equal or prespecified weighting].
- Observed estimates: baseline [x], method [y], paired effect [delta], 95% CI [lower, upper].
- Direction: [higher/lower is preferable].
- Resampling or model: [procedure, repetitions, dependency grouping].
- Missing observations: [handling and counts].
- Interpretation: [observed improvement / uncertain effect / trade-off] for [population and condition].

Compute from recorded observations. Percentage-point changes and relative changes answer different questions.

### T08. Dataset or benchmark design

| Capability | Case construction | Reference answer | Main measure | Failure type |
| --- | --- | --- | --- | --- |
| [Capability A] | [Source, inclusion, transformation] | [Gold labeling method] | [Metric] | [Observable failure] |
| [Capability B] | [Matched variants] | [Adjudication] | [Metric] | [Failure] |

Include dataset partitions and source overlap, annotation agreement, coverage, baseline, licensing and reproducibility. Report each capability separately; an aggregate cannot substitute for a conditional failure analysis.

## C. Scientific writing

### T09. Abstract (one logical arc)

1. **Background:** [specific scientific or practical context].
2. **Gap:** [what existing approaches cannot establish].
3. **Method:** [new mechanism, formal result, dataset or evaluation].
4. **Result:** [strongest actually supported quantitative or theoretical finding].
5. **Meaning:** [what the finding enables or changes].

Write one connected paragraph or a structured abstract if required. Use the venue word budget; retain the details needed to interpret the main result.

### T10. Introduction (five natural paragraphs)

1. Research object and why it matters.
2. What the closest work achieves and the specific unresolved case.
3. A small example or conceptual reason explaining the gap.
4. Proposed mechanism and how it resolves the issue.
5. Main evidence and two or three supported contributions.

Template contribution: We [establish, develop, measure] [specific advance] for [question], with [theoretical or empirical support].

### T11. Related-work synthesis

Theme: [technical line]. Earlier methods [common approach and result] ([sources]). Recent work develops [specific innovation] ([sources]). They address [scope], while [specific question] remains [unresolved or under-characterized]. The present work examines [precise distinction].

Use the source for its actual result. Combine closely related studies into a comparison of ideas rather than listing papers one by one.

### T12. Methods

- Task definition and variables: [inputs, outputs, available information, target].
- Overall design: [workflow, branches, key module].
- Mechanism: [what each component does and why].
- Formalization: [loss, rule, equation or algorithm, symbol definitions].
- Training and inference: [data, fit, calibration, deployment behavior].
- Evaluation: [partitioning, metrics and primary comparison].

Each subsection has one operational question. Explain the mechanism before implementation detail.

### T13. Results

For each research question:
1. State the question and the decisive comparison.
2. Point to the actual table or figure.
3. State the effect and interval with matching denominators and units.
4. Describe the observed pattern or failure, including trade-offs.
5. Explain the result's scientific meaning without introducing unsupported mechanisms.

If the confidence interval crosses zero, describe the estimate and uncertainty rather than asserting a reliable difference.

### T14. Discussion and conclusion

Discussion paragraphs:

1. Principal scientific finding and why it matters.
2. Mechanism or explanation supported by a targeted experiment or mathematical result.
3. Alternative explanations, applicability and research opportunities.

Conclusion: [direct answer to the question] + [strongest contribution or evidence] + [scientific implication]. Keep it proportionate to the main paper and avoid repeating every table value.

## D. Figures, tables and publication layout

### T15. Motivation figure or pipeline specification

| Panel | Scientific question | Elements and relations | Source | Encoding |
| --- | --- | --- | --- | --- |
| (a) | [What is the failure?] | [Actual objects, minimal contrast] | [Dataset/illustrative construction] | [Fixed labels and palette] |
| (b) | [How does the method work?] | [Inputs, modules, arrows, outputs] | [Method/algorithm] | [Meaningful structure] |
| (c) | [What is observed?] | [Values/intervals] | [CSV or results] | [Axis, units, legend] |

Reference one or two published figures with a similar information structure. Redraw content using the project's own objects, fonts, colors and verified values. Review at final column width.

### T16. Results table and caption

- Header: [metric name (unit); direction].
- Rows: [dataset, setting, baseline, variant], ordered by comparison logic.
- Cells: [estimate ± variation or interval when relevant].
- Caption: comparison, population, metric and aggregation, and exact meaning of marks.
- Layout: consistent significant digits, aligned decimals, clear grouping, and no duplicate legends.
- Source: [result file and calculation].

Use the actual venue template for table title position, numbering and float placement.

### T17. Equation or algorithm layout

- Keep the displayed equation or algorithm meaning unchanged.
- Align relation signs or use intermediate definitions at long semantic breaks.
- Preserve numbering and symbols shared with the supplement.
- Apply template-appropriate font, indentation, and interline spacing.
- Compile/export and check affected pages for clipping and orphaned captions.

## E. Revision and submission

### T18. Reviewer response

**Reviewer [#], comment [#]:** [Original comment]

**Response:** [Direct answer.] [What was done, including evidence or analysis.] [Specific remaining interpretation if needed.]

**Change in manuscript:** [Section/page/line/figure/table, actual revised text or summary.]

If a requested experiment has not been performed, explain the actual response and avoid reporting invented results.

### T19. Supplement alignment

| Main-paper item | Supplement item | Required consistency | Action |
| --- | --- | --- | --- |
| [Definition or theorem] | [Proof] | Symbols and assumptions | [Precise change] |
| [Table/Figure] | [Additional result] | Split, denominator, units | [Check] |
| [Citation] | [Bibliography] | Venue-specific numbering | [Check] |

Use independent numbering only when the target format calls for it. Retain the references cited in the respective document.

### T20. Final publication package

- Main manuscript: [clean PDF and source if required]
- Supplement: [compiled PDF and source]
- Figures and tables: [supported resolutions, editable source]
- Author information: [verified names, affiliations, corresponding author]
- Funding and declarations: [confirmed by authors]
- Response letter: [when revising]
- Submission requirements: [official template, page limit, anonymity, file types]

Complete the actual deliverables and inspect rendered pages; do not treat file creation alone as successful compilation.

