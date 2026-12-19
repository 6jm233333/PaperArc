---
name: paperarc-proof
description: Develop and refine mathematical definitions, theorems, proofs, sharp bounds, computational complexity, and implementable algorithms.
---

# Mathematical theory

Use this skill to turn an intuition into a theorem, verify an existing proof, or make a derivation implementable. Start from the exact proposed statement, definitions, closest formal result, and algorithm or code when available. Preserve scientific assumptions across the manuscript, supplement, and implementation.

## 1. Fix the problem before proving it

1. Define the objects, domain, input representation, target, units, weights, and feasible set. State whether the feasible set is assumed nonempty.
2. Write the order of quantifiers. Identify what is fixed, what the algorithm observes, what varies across instances, and where randomness enters.
3. Resolve ambiguous regimes early: finite or asymptotic, discrete or continuous, deterministic or randomized, absolute or relative error, independent or coupled. State tie conventions and define any empty-case outputs.
4. State the intended advance in one sentence: tighter bound, characterization, impossibility, algorithm, or complexity guarantee. Map the nearest prior theorem's assumptions and conclusion onto the new statement.
5. Create a proof outline. For each step, name the lemma or construction, its hypotheses, and the conclusion it enables. If the closest result implies the proposed theorem, state the reduction and isolate the extension.

## 2. Take the proof branch that matches the claim

| Claim | Obligations |
| --- | --- |
| Equivalence | Prove both directions separately. Check that neither direction assumes the conclusion or changes the domain. |
| Uniform inequality | Prove the inequality for every feasible instance. Name the step where each essential assumption enters. |
| Sharp bound | Prove validity, then give an attaining feasible construction for each endpoint. If the endpoint is approached only in a limit, state infimum or supremum and exhibit the feasible sequence. |
| Impossibility or lower bound | Respect the information and resource model. Provide an adversarial family, indistinguishable instances, or an explicit reduction; account for randomness if allowed. |
| Algorithmic guarantee | Establish the loop invariant or recurrence; prove termination and correctness, and derive the stated approximation or error bound if applicable. |
| Probabilistic guarantee | State the probability space, conditioning, and failure probability. Distinguish a typical-instance statement from a uniform guarantee and justify any dependence assumptions. |

Check whether several objectives share variables or constraints. A proof can optimize them separately for a relaxation; a sharp result for the original problem requires a jointly feasible witness or a valid argument that joint feasibility follows.

## 3. Try small instances before committing to a proof

Test the cases most likely to distinguish the intended statement from a nearby false one: empty and singleton input, zero weights, ties, extreme budgets, integrality, degenerate distributions, and perfectly dependent cases. Use small enumeration, symbolic calculation, or a tiny optimization model when it can independently check the conjecture. Explain what the instance tests. A failed case changes the statement; a passed case guides the proof.

### Counterexample: changing the order of the quantifiers

Let an input be a hidden bit `b`. An estimator sees no input and returns a constant bit. For every `b`, there exists a constant estimator that returns `b`. A single deterministic estimator that works for every `b` would have to output both values on identical input, which is impossible. The pair `b=0,1` pinpoints the difference between a per-instance witness and a uniform algorithm.

### Sharpness: verify both endpoints

For events `A,B` with `P(A)=p` and `P(B)=q`, the feasible intersection probability `r` satisfies `max(0,p+q-1) ≤ r ≤ min(p,q)`. To show sharpness, write the joint cell masses as `(r, p-r, q-r, 1-p-q+r)`. At either endpoint they are nonnegative, sum to one, and reproduce the marginals. This gives valid endpoint witnesses for the same specified inputs.

### Coupling: check simultaneous attainment

Let `x ∈ [0,1]` and `f₁(x)=x, f₂(x)=1-x`. Each term can be zero, at different choices of `x`. Their sum is always one. When a proof adds individual extrema, check whether all witnesses are feasible under a single shared input.

## 4. Derive the algorithm and count its work

1. Define input size, parameters, computational model, and arithmetic cost. Identify which quantities are supplied and which must be computed.
2. Give implementable pseudocode with inputs, initialization, iteration, branches, updates, stopping rule, and return. Match the manuscript's notation and tie behavior.
3. Count operations by stage: reading, preprocessing, sorting, state count times transition cost, solver calls, and output. State runtime and auxiliary space separately. Distinguish worst-case, expected, amortized, and output-sensitive claims as applicable.
4. Tie the proof's invariant to exact pseudocode lines. If code exists, check indexing, initialization, tie handling, and numerical tolerances against the mathematical statement.
5. When reporting lower and upper bounds, compare them under the same computational model and input representation.

Example: a scan of `n` presorted keys takes `O(n)` time and `O(1)` auxiliary space with a constant-size running state. Unsorted keys add the cost and working memory of the chosen sort; comparison sorting gives an `O(n log n)` end-to-end upper bound. State explicitly which version the theorem addresses.

## 5. Present the result

Put the definitions, principal theorem, proof idea, and implication in the main paper. Move long constructions into the supplement with an exact pointer. Keep assumptions with the result; describe only the regimes the proof covers. If an inference remains unresolved, return the strongest proved statement and identify the missing lemma or counterexample. For novelty and claim wording, use `paperarc-argument` if installed.

## Award-paper reading pointers

Find primary papers and award records in the [award-case library](https://github.com/6jm233333/PaperArc/blob/main/skills/paperarc/references/award-cases.md). Transfer the proof structure to the new problem:

- **Is Out-of-distribution Detection Learnable?** (NeurIPS 2022): locate the quantifiers and compare witnesses for learnable and impossible regimes.
- **Transformers are Inherently Succinct** (ICLR 2026): align the model classes, representation-size measures, and separation claims before comparing bounds.
- **High-Accuracy Sampling for Diffusion Models and Log-Concave Distributions** (ICML 2026): track error, regularity assumptions, and computational cost together across regimes.
- **Infini-gram mini** (EMNLP 2025): separate index construction from query-time cost when explaining correctness and scalability.

Deliver the corrected statement, derivation, and algorithm or named open step, as requested. Include the smallest useful witness or counterexample when it clarifies the result.
