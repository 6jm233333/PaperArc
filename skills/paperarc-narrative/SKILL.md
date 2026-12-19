---
name: paperarc-narrative
description: Write and refine titles, abstracts, introductions, related work, methods, results, discussion, conclusions and natural academic prose.
---

# Academic narrative

Use this skill to draft, restructure, or polish a research manuscript. Organize the paper around the most consequential answer its evidence supports. Write in the author's register and follow the venue's section and length conventions.

## Set the task

- For a draft, identify the research question, closest comparator, and central result before outlining. Use the source material to resolve terminology and definitions.
- For a structural revision, give each paragraph a job. Rearrange paragraphs only where the reader needs a definition, comparison, or result sooner.
- For a targeted edit, change the smallest passage that solves the problem. Preserve headings, structure, equations, tables, figures, and citation keys unless the request calls for changing them. Update directly dependent wording when needed.
- Read the surrounding paragraph, relevant source result, and any author sample before editing. Preserve the author's meaningful choices in terminology, voice, and emphasis.

Prioritize scientific logic before sentence rhythm: settle the claim and its evidence, order the paragraphs, then polish the wording.

## Connect claims to evidence

1. State the main claim in one sentence: object, relation or change, and the condition under which it holds.
2. Locate the supporting theorem, table cell, panel, underlying output, or primary source. For a comparison, check comparator, population, analysis unit, outcome, and direction. If support is missing, narrow or omit the claim and flag material gaps separately.
3. Match the verb to the design. A proof establishes a result under stated assumptions; an observational analysis estimates an association; held-out evaluation measures predictive performance on its test set. Use a causal verb only when the design and identifying assumptions justify it.
4. Separate outcomes from proxies, within-cohort validation from external evaluation, pooled estimates from subgroup findings, and simulation from measurement. Distinguish proof of existence, a constructive algorithm, and measured runtime.
5. Keep conditions next to the finding they qualify. Name the selected population, comparison regime, timing, or assumptions where they affect interpretation. Explain material limitations once at the place where readers need them.

## Write each section

### Title
- Name the research object and the main result, task, or distinguishing mechanism. Use the term a reader would search for.
- Remove phrases like "A Novel Framework for" when the following words already identify the contribution. Keep an essential qualifier, such as "under intermittent sampling," when omitting it would enlarge the claim.

### Abstract
- Establish the concrete task and the one unresolved issue the paper addresses. Introduce the approach in terms of what it changes, measures, or proves.
- Give the primary result with its comparator and essential condition. Include the estimate and uncertainty when available and central to interpretation. End with what this finding lets the reader infer or do.
- Check the abstract against the Methods and Results. Keep population, denominators, units, and reported conditions consistent.

### Introduction
- Start with the scientific problem and its consequence. Identify what the closest work already establishes and the exact case or question that remains unresolved.
- Use a small example if it shows why the gap matters; then explain how the proposed mechanism addresses it. Organize contributions as answers to the gap, each supported by a result or analysis later in the paper.
- For a theory paper, lead with the object, difficult case, and result. For a systems paper, lead with the failure or operational constraint, its measurable consequence, and the proposed intervention.

### Related work
- Group the literature by question, assumption, or mechanism. Compare representative approaches on a shared dimension and cite the source near the claim it supports.
- Give the closest prior work a concrete comparison: what it can establish, which condition it requires, and how the present study changes that condition. Use a documented difference in place of universal novelty claims.

### Methods
- Define the task, inputs, outputs, units, and assumptions before the equations that use them. Explain the mechanism in words, then formalize it.
- Specify what varies, what stays fixed, and which outcome answers each comparison. For empirical work, report the relevant sampling, split, comparator, estimand, and uncertainty procedure. For theory, state quantifiers, parameter ranges, and the computational model.
- Keep an informative distinction between the formal guarantee, the implementation, and the evaluation protocol.

### Results
- Lead with the primary comparison. Give an effect, units, uncertainty when available, and the condition. Direct the reader to the exact table or panel for supporting detail.
- Introduce secondary comparisons, sensitivity analyses, failure modes, and examples in order of their role in the argument. Identify exploratory analyses where that affects interpretation.
- Report mixed results explicitly: a higher pooled score can coexist with poorer behavior in a specific regime. For theorem results, state what the theorem gives and identify the examples or constructions that make it informative.

### Discussion
- Interpret the main finding, compare it with the closest evidence, and explain its consequence for theory or practice. Keep competing explanations distinct from measured results.
- Identify what changes under different populations, assumptions, or implementation conditions when the evidence allows it. State consequential uncertainty directly and tie future work to the question it would resolve.

### Conclusion
- Answer the opening question in one compact paragraph. Keep the principal finding and its strongest supported implication. Leave new evidence, new claims, and routine future-work lists out.

## Revise sentences and paragraphs

- Put the scientific subject and its action early. Use the same term for the same object and choose active or passive voice according to what the reader needs to follow.
- Give each paragraph one main point. Follow it with the result, reasoning, or example that supports it. End with an implication or useful transition only when it helps the next paragraph.
- Cut empty openings, promotional adjectives, stacked hedges, and participial tails that add no inference. Replace unspecified "this" with the entity or result it refers to.
- Turn rhetorical X-versus-Y framing into an affirmative statement or two parallel observations. Preserve substantive comparisons and mathematical negation.
- Replace em dashes with a period, colon, comma, or parentheses according to the relationship. Keep meaningful technical hyphens, minus signs, and notation.

### Sentence edits

Illustrative examples. Use manuscript values and citations in an actual revision.

| Before | After |
| --- | --- |
| With rapid advances in machine learning, the problem of record identification is increasingly important. | Two catalog records can match every visible field when the source hides their distinguishing attribute. |
| Our novel framework leverages timing information to facilitate a robust decision process. | The controller compares each observation timestamp with the decision time. |
| This may potentially suggest that denser sampling could perhaps improve prediction. | In the held-out cohort, denser sampling was associated with lower prediction error. |
| The intervention significantly improved outcomes. | In the randomized comparison, mean recovery time was 1.4 days shorter with the intervention (95% CI, 0.3 to 2.5 days shorter). |
| The method showed strong improvement, highlighting its broad generalizability. | On the external test set, median absolute error fell from 8 to 6 mmHg relative to the clinical baseline. |
| The method is intended as a preliminary analysis with no claim of applicability to all settings. | The analysis estimates prediction error among adult ICU patients with an available arterial pressure trace. |
| The solver is successful under some conditions; it presents several challenges under others. | The solver completed 48 of 60 edits with supplied coordinates and 12 of 60 edits with coordinates estimated from scans. |
| The result is significant. | The 95% confidence interval ranged from 0.4 to 2.1 percentage points above zero. |

## Deliver the revision

- Check edited sentences against their sources and adjacent text. Keep sample counts, estimates, units, references, notation, and substantive uncertainty unchanged unless a verified correction is requested.
- Return the revised section or file. Mention only consequential unresolved issues or substantive corrections that need the author's attention.
- Use the [research templates](https://github.com/6jm233333/PaperArc/blob/main/skills/paperarc/references/templates.md) for outlines and the [award case library](https://github.com/6jm233333/PaperArc/blob/main/skills/paperarc/references/award-cases.md) to study a matching contribution type. Transfer the structural principle using the manuscript's own evidence and language.
