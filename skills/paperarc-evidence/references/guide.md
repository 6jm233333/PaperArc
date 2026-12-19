# Experiments, Statistics, and Interpretation

## 1. Organize the experiments around the contribution

For each main research question, identify the claim, primary comparison or metric, baseline, sample, independent unit of analysis, controlled variables, available evidence, remaining gaps, and conclusion supported by that evidence. A useful order is data and protocol, direct tests of the theory or method, representative comparisons, ablations, robustness and generalization, then examples and practical implications. Adapt this order to the paper's argument.

Start with the observed results, experiment logs, and analysis scripts. Present the decisive evidence in the main text and move supporting tables to the supplement. Let the research question and the field's evaluation standards determine the extent of testing. Plan supplementary experiments with the authors and according to the study design. When revising the paper's argument, use the findings already established by the research.

## 2. Check the data and make comparisons fair

Verify data provenance and coverage, units, eligibility criteria, sampling, sample size, labels, temporal relationships, training and validation splits, the test set, and external validation. Examine leakage through pretraining data, duplicate samples, and records shared across domains. Use validation data for tuning and finalize the primary analysis before examining the test results.

Choose baselines that represent current methods for the task. Match the information available to each method, tuning budget, prediction time, inputs, resources, calibration, outcome definition, and scoring rules. Present results from different tasks or label definitions separately. Document the hyperparameters, random seeds, relevant software and hardware, and settings needed for replication.

- **Machine learning and systems:** Include a strong simple baseline and representative recent methods. Compare under matched budgets, isolate mechanisms through ablation, and characterize errors. Report latency, throughput, resource use, and accuracy by execution path and workload as appropriate. Apply comparable reproduction procedures to all methods. Distinguish field deployment, offline replay, and simulation.
- **Clinical and life sciences:** Choose guidance appropriate to the study design, such as TRIPOD, TRIPOD-AI, STROBE, CONSORT, or a relevant extension. Split data at the patient or site level as appropriate. Specify time windows and outcomes in advance. Describe missingness, quality control, confounding, calibration, and external validation. Report predictive performance and observed patient outcomes as distinct endpoints, in keeping with the design.
- **Laboratory experiments and engineering:** Verify instruments, units, calibration, replicates, measurement error, operating conditions, interventions, controls, and reproducible procedures. Describe the conditions represented by laboratory tests, simulations, and field measurements.
- **Theory and simulation:** State the theoretical assumptions, target quantity, data-generating process, distributions, and limiting conditions. Compare algorithmic performance with the attainable bound and identify which data are simulated.
- **Qualitative research, surveys, and reviews:** Describe sampling, search and screening, coding or scoring, independent reviewers, potential bias, and uncertainty. Use reporting guidance appropriate to the study type.

## 3. Recalculate the statistics from source results

Trace every key number to the original result tables, logs, scripts, or experiment data. Use consistent denominators, primary metrics, units of analysis, aggregation rules, and precision across the paper. Independently recalculate differences, confidence intervals, and test statistics from unrounded observations, then apply consistent rounding.

Distinguish proportions, percentages, relative percentage changes, and percentage-point differences. Separate total and incremental gains, and theoretical upper bounds and observed algorithm performance. State the conditions of each estimator. Identify which observations are patients, windows, requests, samples, seeds, or independent replicates. Distinguish association, prediction, causation, and actual benefit, and interpret statistical significance alongside practical effect size.

Choose intervals or tests that reflect pairing, clustering, and temporal dependence. Explain multiple comparisons, preregistration, or exploratory analyses when relevant. Use the manuscript's reported figures to check arithmetic, and return to the original results if a number or interval disagrees. Preserve evidence that affects interpretation.

## 4. Explain what the results establish

Start each result group with its research question. Identify the key verifiable finding, a plausible mechanism where appropriate, and its implications for the claim. Distinguish a qualitative explanation from evidence that tests it. Let the tables carry full details and use the prose to explain the decisive findings. Report tradeoffs such as improved performance accompanied by more errors of another type. Describe the magnitude and uncertainty of improvement using the point estimate, effect size, and interval. Frame unresolved mechanisms as questions for further study.

## 5. Design primary experiments, supplementary analyses, and ablations

Choose the comparison that most directly tests the paper's main question. Fix the evaluation cohort, labels or targets, information cutoff, outcome metric, and permitted resources before defining the baseline and proposed mechanism. To compare improvements under two conditions, consider paired differences or an interaction term and estimate the difference between the gains directly. If data volume, input information, and algorithm change together, control these factors separately before attributing the observed gain.

Change one major factor per ablation, such as an information source, module, loss function, or proposed mechanism. Keep the other settings as similar as possible. Include strong baselines that represent the task. For robustness testing, vary conditions with practical meaning, such as measurement noise, missing data, domain, time, access permissions, or cost. Identify observed conditions and synthetic perturbations. In failure analysis, identify the type of error, the independent case, and the conditions that triggered it. Give a minimal counterexample and explain its practical effect on the task.

Select baselines for the task: a simple interpretable benchmark, strong established methods, representative recent methods with comparable inputs and outputs, and controls for the proposed mechanism. Use recent large models where their inputs and task match the study. Support claims about efficiency, generalization, or scalability with resource measurements, external data, or experiments across scales. Present replicate runs, intervals, or errors as appropriate to the design, including variation beyond the best run.

## 6. Resolve common reporting problems

| Situation | What to report |
|---|---|
| An increase from 70% to 75% | The absolute gain is 5 percentage points and the relative gain is about 7.14%. Choose the quantity that answers the research question and label it. |
| Unit-level means and pooled windows are used interchangeably | Define the estimand. Calculate macro- and micro-averages separately and explain the difference in the text or table note. |
| Multiple windows come from the same patient, workpiece, or document | Split and estimate uncertainty at the independent-unit level. Resample matched observations for the same unit together in paired comparisons. |
| Results come from different data sets | For a controlled method comparison, evaluate on the same target test set under the same protocol. Describe separate cross-domain differences as transfer effects. |
| A confidence interval includes zero | Report the observed point estimate and interval. Interpret the effect at the strength the evidence supports. |
| One table is derived from rounded results in another | Use the original unrounded values and round after calculation. If the table values are the only source, identify derived results as approximate. |
| Macro-averaging masks consequential errors | Report the error categories that affect the study's objective and explain how their changes relate to the aggregate metric. |
| A theoretical upper bound is compared with observed accuracy | Define and present the upper bound, identifiability, theoretical optimum, and implemented algorithm's results separately. |

The numerical example illustrates reporting conventions with hypothetical values.


## Standalone practice case

**Input.** A paired comparison reports both pooled-window and equal-patient results. Patients have unequal numbers of windows.

**Target response.** Specify each estimand and its weights; do not interpret the difference as an arithmetic contradiction. Choose the primary metric by prespecified scientific question and bootstrap patient pairs.

**Reusable template fields.** Comparison | unit | weights | metric | matched variables | effect | interval

When the complete PaperArc collection is installed, the coordinator also provides the detailed award-paper reading library, research templates, and eighteen worked cases.
