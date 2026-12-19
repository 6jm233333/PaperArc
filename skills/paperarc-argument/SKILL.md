---
name: paperarc-argument
description: Develop a precise research question, evaluate novelty, connect contributions with evidence, and review a manuscript's scientific argument.
---

# Scientific argument

Use this skill to frame a project, decide which finding should lead a draft, or review an existing argument. Start from the current manuscript and its strongest evidence. If there is no draft, work from the research idea, proposed comparison, and available evidence. For a targeted review, preserve the rest of the paper.

## 1. Frame the question

1. Name the object, decision or phenomenon. Define the unit of analysis and the conditions under which it is observed.
2. Identify the assumption, unknown, or recurring failure that makes the question worth answering. Give a concrete example and explain its consequence.
3. Write one question that a comparison or theorem could answer. Specify the comparator or reference case, what changes, what stays fixed, the outcome, and the unit. For theory, state the information available, feasible class, quantifier, and desired guarantee.
4. Name the finding that would answer the question. Name a second possible outcome that would change the interpretation. If both outcomes leave the same conclusion, narrow or replace the question.
5. Separate the scientific question from the implementation. A dataset, model name, or solver is useful context once the reader knows what it helps establish.

Empirical form: “For [unit and setting], does changing [factor] relative to [comparator], under [matched conditions], change [outcome]?”

Theory form: “Given [information or budget], which values of [target] are possible over [feasible class], and when are the endpoints attained?”

## 2. Establish the advance over the closest work

Choose one to three direct comparators by task and information available. For each, locate an exact definition, theorem, experiment, or stated assumption in the primary source. If needed, search for the same task under alternate terminology and follow the closest study's citations. The optional `paperarc-discovery` skill can help.

| Compare | Record the concrete difference |
| --- | --- |
| Task and population | Which objects, decisions, or distributions does each study cover? |
| Input and assumptions | What can each method observe, and when? |
| Mechanism and resource | What action changes, at what data, query, parameter, or compute budget? |
| Result and evidence | What does each study establish, with which metric, guarantee, or comparison? |
| Consequence | What can the reader explain, measure, predict, or decide as a result? |

Follow the first branch the evidence supports:

- **Known result carries over.** Give the mapping to its assumptions and state the actual extension. If the advance is an application insight, make that insight the contribution.
- **Same task, changed assumptions.** Show a feasible case where the change affects the prior conclusion. For theory, identify whether prior assumptions are weaker, stronger, or incomparable.
- **Same task, proposed mechanism.** Identify the rival explanation and compare conditions that hold data, architecture, information, budget, tuning, and evaluation fixed as needed. If the comparison changes several factors, frame it as a pipeline comparison.
- **New task or benchmark.** State the capability, define a successful response, and identify how existing tasks or metrics miss it. Explain how the reference labels or judgments are obtained.
- **New empirical finding.** Establish the observation and its comparison before interpreting the cause. Check whether the pattern persists across relevant definitions or subgroups when evidence is available.
- **Direct comparison unavailable.** State the concrete difference supported by the sources and the draft. Leave priority and superiority claims out of the proposed wording until established.

## 3. Map every contribution to its evidence

Use one row per central claim. Put the decisive row first. Cite result locations by theorem, table, figure, or section; give rows or panels when they matter.

| Claim | Closest comparator | Decisive evidence | Supported interpretation |
| --- | --- | --- | --- |
| What changed, for whom, and under what conditions? | What establishes the reference point? | Where is the result, and what exact contrast or proof supports it? | What can the reader conclude from that comparison? |

- When only a theorem supports the result, write the guarantee and its assumptions. Use a worked example to explain the guarantee.
- When only an overall score improves, write a comparison of measured performance. Reserve the mechanism claim for evidence that isolates the responsible component.
- When a subgroup improves while the aggregate is similar, state the subgroup, denominator, and error definition. Show how the subgroup was chosen and distinguish exploratory findings from planned comparisons.
- When an interval includes the null, report the estimate and interval. An equivalence claim requires evidence against an appropriate equivalence margin.
- When a claim has no direct support, narrow it to the result already in hand. If useful, give the one observation or derivation needed to support the original claim.

Review the statistical and formal claims at the level each requires. If installed, `paperarc-evidence` and `paperarc-proof` offer specialized workflows. Carry the same argument through the title, abstract, and introduction; `paperarc-narrative` can help with those edits.

## 4. Sequence the paper or deliver the review

Arrange the argument as problem → established result → specific unresolved question → contribution → decisive evidence → implication. Introduce the key comparison before secondary experiments. Group results by the questions they answer.

For a review, give each substantive issue a location, the affected conclusion, the evidence, and one concrete revision. Distinguish a wording fix from a change to the method or evidence. Lead with the issue that most changes the reader's conclusion.

## Worked example: a mild average can conceal a costly failure

Suppose two methods have the same overall accuracy. In a hypothetical set of 100 prespecified borderline cases, severe errors fall from 18 to 9. The scientific question concerns severe errors on borderline cases. Define the borderline rule and severity threshold, keep the same cases and decision threshold, and report the paired comparison. If the only comparison replaces the full pipeline, attribute the reduction to that replacement. A component-specific claim needs a matched comparison.

## Award-paper reading pointers

Use the primary papers in the [award-case library](https://github.com/6jm233333/PaperArc/blob/main/skills/paperarc/references/award-cases.md). Pick a case with the same kind of claim and bring one reusable research move into the draft:

- **Vision Transformers Need Registers** (ICLR 2024): turn a visible failure pattern into a mechanism question and a targeted comparison.
- **Never Train from Scratch** (ICLR 2024): list the conditions a fair comparison must match and identify which factor the result isolates.
- **Are Emergent Abilities of Large Language Models a Mirage?** (NeurIPS 2023): compare metrics on fixed outputs when the apparent effect may be a property of the measurement.
- **Artificial Hivemind** (NeurIPS 2025): define the capability ordinary aggregate metrics miss and choose a unit of analysis that measures it.

Deliver the central question, the exact advance, a compact claim-to-evidence map, and the requested draft or prioritized revisions.
