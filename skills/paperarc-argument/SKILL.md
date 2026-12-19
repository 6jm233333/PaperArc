---
name: paperarc-argument
description: "Assess research novelty, formulate scientific questions, align contributions with evidence, and review manuscripts from a critical scholarly perspective."
---

# Argument: Scientific contribution

- Identify the precise task, object, motivation, closest existing approach, its limiting assumption, the unresolved question and the proposed advance. Identify the scientific finding or methodological advance contributed by the application.
- For each claimed contribution, identify the specific gap, new mechanism or result, strongest supporting evidence and where it appears. Compare against the logically closest prior work; look for earlier results that could subsume the claim.
- Classify contributions by type: method, theory, data or benchmark, empirical finding, and implementation. Present the key discovery in the main paper.
- Organize the story as task → existing knowledge → exact limitation → question → advance → evidence → scientific meaning. Prune tangential sections and restructure only when asked or when the argument requires it.
- Identify the most consequential reviewer objection: missing assumptions, confounded comparisons, untested mechanism, unsupported generalization or a known result presented as novel. Explain the page/section and impact; propose the smallest scientifically meaningful repair. In review-only mode, don't edit the source.
- For proof-driven claims, use paperarc-proof; for empirical claims, use paperarc-evidence. For prose, use paperarc-narrative.

Read [the detailed guide](references/guide.md) for claim/evidence mapping, concrete novelty tests and reviewer reasoning.

## How to choose the paper's strongest story
Compare the closest one to three works using five concrete dimensions: task, available information, assumption, mechanism, and established result. Then determine the smallest genuine difference. If a known theorem subsumes the result, identify the extra condition that creates a new result, or describe it accurately as a specialization. If a model combines familiar components, identify the failure that the combination corrects and the controlled comparison showing why. If the novelty is a dataset or evaluation, identify what previously could not be measured and the new observation made possible.
Select the strongest result that directly answers the main question. Organize remaining evidence around that result. Present the strongest supported finding alongside material evidence that changes its interpretation. Keep the abstract centered on the research contribution. Example: if two methods have similar average accuracy but differ in how they respond to a changed condition, the scientific question may concern sensitivity to that condition.
