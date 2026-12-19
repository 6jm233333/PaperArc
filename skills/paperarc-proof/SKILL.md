---
name: paperarc-proof
description: Develop and refine mathematical definitions, theorems, proofs, sharp bounds, computational complexity, and implementable algorithms.
---

# Mathematical theory

## Definitions and results

State the object, domain, input representation, quantifiers, information assumptions, variable units, weights and constraints. Use one notation per concept across the main paper, supplement and code. Distinguish quantities observed by the algorithm, target quantities and estimates.

Establish how the result advances existing theory: a tighter bound, a new characterization, a new algorithm, an improved complexity guarantee or a useful construction. Explain the practical judgment the result changes.

## Proof

- Restate the hypotheses and conclusion, and justify each inference by a definition, established result or construction.
- Establish necessity and sufficiency independently when claiming equivalence.
- For sharp bounds, prove the universal bound and exhibit a feasible attaining construction or justified limit.
- Verify shared constraints and simultaneous attainability for problems involving multiple targets or coupled decisions.
- Consider relevant edge cases: empty and singleton sets, ties, zero weights, maximal budgets, dependence, discreteness and normalization.

For a numerical corroboration, use a small independent enumeration, optimization or calculation. Present the resulting mathematical proof with its actual assumptions.

## Complexity and algorithm

State input size and computational model. Account for reading, preprocessing, sorting, state counts, recursion and solver calls. Report core computation separately from end-to-end cost and time separately from space.

Write implementable pseudocode containing input, output, initialization, loop, branches, updates, stopping and return. Match the symbols and logic to the derivation and implementation.

## Example

A construction achieves the proposed value of a maximum on one feasible instance. To establish a sharp bound, first prove that every feasible instance satisfies the bound, then present the attaining construction.

## Working template

Definitions → Theorem → Universal validity → Attaining construction → Complexity → Scientific implication

Keep the main results and proof ideas in the main paper, with extended derivations in the supplement where appropriate. Deliver corrected statements, derivations or algorithm details.
