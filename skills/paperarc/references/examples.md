# Worked research cases

These original exercises use illustrative measurements and give worked solutions for each skill. The [award-paper study library](award-cases.md) gives real published examples to study, while [research templates](templates.md) provide fillable structures.

Each case gives a problem, a focused agent instruction, and a usable target answer or artifact. Start with the relevant specialist; combine skills only when the task requires it.

## Coordinator

### C01. A promising result with a drifting manuscript story

**Input:** A document-retrieval method improves recall from 0.72 to 0.77 using the same training data. The paper's abstract calls it a general-purpose reasoning system; the experiment tests one retrieval task.

**Prompt:** Use paperarc to refine the paper around the actual scientific contribution. Preserve the method, measurements and approved figures.

**Worked outcome:** Route to argument, evidence, and narrative. Identify the contribution as retrieval improvement in the evaluated setting; remove the unsupported reasoning-system claim. Explain the mechanism and baseline match; write a revised abstract and results paragraph that retain 0.72 and 0.77. Typeset only if the resulting changes affect layout.

### C02. Single-item revision with a large manuscript

**Input:** An author asks to fix the spelling of a label in Fig. 2. The existing manuscript is approved.

**Prompt:** Use paperarc for a targeted Figure 2 correction.

**Worked outcome:** Call visuals only; correct the label, regenerate the figure from its source, preserve values and geometry, and verify the location in the compiled document. Preserve the method and other figures.

## Discovery

### C03. Comparing closest approaches

**Input:** A proposed model uses a local attention window. The author claims no earlier approach has explored locality.

**Prompt:** Use paperarc-discovery to map related work and identify the actual difference.

**Worked outcome:** Search for local attention, expressive capacity, and hybrid attention using task-specific terms. Read the verified closest papers, including [Characterizing the Expressivity of Local Attention in Transformers](https://aclanthology.org/2026.acl-long.1739/). Build a table comparing assumptions, objectives, and evidence. Rewrite the contribution around the verified difference.

### C04. Standalone supplement bibliography

**Input:** Main references are [A, B, C, D]. The supplement cites B, D, B, then A. Its publisher requires independent numeric numbering.

**Prompt:** Use paperarc-discovery to repair only the supplement bibliography.

**Worked outcome:** Preserve first-occurrence order B, D, A and map to [1], [2], [1], [3]. Remove unreferenced C from this separate list. Preserve the main bibliography and use independent numbering for the supplement.

## Argument

### C05. Contribution versus implementation

**Input:** A classifier includes a pretrained encoder, a standard linear head and new evaluation scenarios. The paper claims three architectural innovations.

**Prompt:** Use paperarc-argument to identify the strongest legitimate contribution.

**Worked outcome:** Separate established model components from the new evaluation design. Describe the contribution as a benchmark or empirical finding if the scenarios reveal previously unmeasured errors. State the exact existing evaluation limitation and map the novel cases to a measurable answer.

### C06. A high average hides failure on changed decisions

**Input:** In 100 matched context pairs, 90 preserve the reference decision and 10 require it to change. The system is correct on all 90 unchanged pairs and zero of 10 changed pairs.

**Prompt:** Use paperarc-argument to review the results story.

**Worked outcome:** Overall matched-pair accuracy is 90%, but decision-changing sensitivity is 0/10. Present the conditional finding as the principal result and discuss the few changing contexts without claiming universal failure.

## Proof

### C07. Sharp bound needs both feasibility and attainment

**Input:** Claim: For binary x and y with marginal probability 0.5 each, P(x=y=1) is uniquely 0.25.

**Prompt:** Use paperarc-proof to inspect the claim under arbitrary dependence.

**Worked outcome:** Without independence the feasible interval is [0, 0.5]. For the lower bound put probability 0.5 on each of (1,0) and (0,1). For the upper bound put probability 0.5 on (0,0) and (1,1). The product 0.25 corresponds to an independence assumption, which must be explicitly added to obtain uniqueness.

### C08. Complexity accounting

**Input:** An algorithm reads n observations, sorts them once, and scans the sorted array. The draft states total O(n).

**Prompt:** Use paperarc-proof to check complexity and pseudocode.

**Worked outcome:** Core scan O(n); preprocessing sort O(n log n); end-to-end O(n log n) for a comparison sort. If inputs are already sorted, O(n) is valid after explicitly stating that condition. Show sorting outside the loop in pseudocode.

## Evidence

### C09. Paired clinical or engineering predictions

**Input:** For three units, baseline losses [0.30, 0.20, 0.40] and augmented losses [0.25, 0.18, 0.35].

**Prompt:** Use paperarc-evidence to compute the equal-unit paired loss improvement and specify uncertainty.

**Worked outcome:** Differences are [0.05, 0.02, 0.05]; mean improvement 0.04. Bootstrap paired units together (not individual predictions) when observations within units are dependent. The three units illustrate the estimator.

### C10. A confounded ablation

**Input:** Baseline trained on 1000 examples achieves 0.70. Proposed architecture trained on 2000 examples achieves 0.79. No other variants exist.

**Prompt:** Use paperarc-evidence to evaluate the architecture claim.

**Worked outcome:** Difference 0.09 is joint architecture/data change. To isolate architecture, match the training data and tuning budget for both. To separate data volume, compare the existing architecture at 1000 and 2000 examples. Until observed, report only the combined difference.

## Narrative

### C11. Abstract rewrite from evidence

**Input:** Task: extract events from records. Existing method lacks chronology; proposed method uses event time. Held-out exact-match score is 0.68 versus 0.61, with no external evaluation.

**Prompt:** Use paperarc-narrative to write a concise abstract result and contribution.

**Worked outcome:** “Event extraction from records requires identifying both the event and its temporal position. We introduce a time-aware extraction method and evaluate it against a chronology-agnostic baseline. On the held-out records, exact match increases from 0.61 to 0.68.” Extend with the actual method and dataset details when supplied; describe the evaluated cohort.

### C12. Explain a mixed outcome

**Input:** Model reduces hard-block errors from 12 to 3 but increases uncertain cases wrongly released from 4 to 9.

**Prompt:** Use paperarc-narrative to convey the security and utility trade-off clearly.

**Worked outcome:** “The updated model reduces direct release of prohibited cases, but increases incorrect release of cases that require review. The direction of the errors matters in addition to aggregate classification performance.” Report both types with their denominators if available.

## Visuals

### C13. A figure that answers a scientific question

**Input:** One dense scatter plot contains predictions, confidence intervals, and several model groups; labels overlap.

**Prompt:** Use paperarc-visuals to redesign it as a publication figure using a genuine published layout reference.

**Worked outcome:** Assign the primary estimate to a point-and-interval panel. Move group comparison to a second panel only if it answers a distinct question. Keep named groups, units, input values and intervals identical; use black labels and consistent markers, then verify final column size. A figure caption states the actual estimand and confidence level.

### C14. Constructing a motivation diagram

**Input:** Two recipient contexts share the same candidate answer but require different release decisions. No empirical frequencies are available.

**Prompt:** Use paperarc-visuals to produce a conceptual Figure 1.

**Worked outcome:** Show the same input on both rows, change only the recipient scope, then show different policy decisions. Label it as an illustrative example and use a shared color meaning; no numerical bars or invented counts.

## Typeset

### C15. Equation that exceeds a column

**Input:** A displayed equation is a long equality with a series of terms, labeled Equation (4).

**Prompt:** Use paperarc-typeset to fit it into one column and preserve the equation number.

**Worked outcome:** Break at a semantic relation using an aligned environment; align equals signs and keep a single equation number. If introducing an abbreviation, define it and preserve equivalent semantics. Compile and check for overfull boxes and the correct reference.

### C16. Main and supplement figure alignment

**Input:** The manuscript and supplement use the same figure palette, but the supplemental legend duplicates the same labels three times. The venue uses a caption below each figure.

**Prompt:** Use paperarc-typeset to fix only the supplemental figure layout.

**Worked outcome:** Use one shared legend if markers and semantics are truly identical, place it within the figure without crowding, retain the figure and caption numbering, and inspect the compiled page.

## Submit

### C17. Reviewer asks for evidence that is not currently available

**Input:** Reviewer requests a new external cohort, but the author has no external data and wants to use the existing analysis.

**Prompt:** Use paperarc-submit to draft a response and make the smallest truthful revision.

**Worked outcome:** Explain the existing split and held-out results, clarify which generalization claim they support, and revise overbroad wording. State that the external experiment has not been conducted. Report only the available analysis.

### C18. Revision consistency across artifacts

**Input:** Table 2 changes from 75/100 to 79/100 after correction of an evaluation bug. The abstract still says 75%; the response letter reports 80%.

**Prompt:** Use paperarc-submit to reconcile the affected paper, supplement, and reviewer response using the corrected result.

**Worked outcome:** 79/100 equals 79%. Update the affected claims, table references, abstract, and response letter consistently. Preserve unrelated measurements and report the specific bug correction using the actual analysis.

## Integrated research workflows

### C19. An architecture claim with a confounded comparison

**Input:** A baseline trained on 1,000 examples scores 0.70. A modified network trained on 2,000 scores 0.79. Both use the same evaluation set. The draft claims the new network contributes nine points.

**Request:** Diagnose the strongest supported scientific contribution and plan a decisive follow-up.

**Route:** discovery → argument → evidence → narrative.

**Worked outcome:** Open the closest architectural paper and extract its training conditions. Cross the two architectures with 1,000 and 2,000 training examples, preserving the test set and tuning budget. Use the two observed results as a joint model-and-data comparison; the two missing cells are proposed experiments. Rewrite the present finding as “With the modified network and twice the training examples, the score increased from 0.70 to 0.79.” For the new study, estimate architecture differences within each training size and the interaction between architecture and data size. Report variability across paired seeds or other appropriate independent units.

### C20. A theorem, figure and manuscript claim

**Input:** With marginal probabilities 0.3 and 0.6, the author reports intersection probability 0.18 as unique. Dependence is unspecified. An intended figure depicts the feasible interval.

**Request:** Repair the theorem and its presentation using the current mathematical information.

**Route:** proof → argument → visuals → narrative → typeset.

**Worked outcome:** Let z be the intersection probability. The four joint masses are z, 0.3−z, 0.6−z, and 0.1+z. Nonnegativity gives 0 ≤ z ≤ 0.3; both endpoint allocations are feasible, so the interval is sharp. Independence yields 0.18. Draw a number line from 0 to 0.3 with a hollow or contrasting marker at 0.18 labeled “independence.” Introduce the two marginal constraints before the theorem and use the joint table to explain attainment. Caption the figure as a theoretical feasible interval; use the existing equation and figure numbering.

## Apply these cases to a new manuscript

For a similar real paper, open the closest source in the award-paper library, extract a design principle and locate its evidence. Use it to improve the current work on its own facts. The templates include a claim-evidence map, matched evaluation protocol, theorem structure, result reporting, figure specification, and reviewer response.
