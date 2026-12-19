---
name: paperarc-proof
description: "Verify mathematical definitions, proofs, bounds, complexity, algorithms and pseudocode in research manuscripts and supplementary materials."
---

# Proof: Theory and algorithms

1. State the mathematical object, input size, domain, quantifiers and hypotheses. Standardize notation across paper, supplement, algorithm and implementation.
2. Check each inference against a definition, an already established result or a justified construction. Distinguish necessary, sufficient and equivalent conditions; a sharp bound needs both universal validity and a feasible attaining construction or an explicitly justified limit.
3. Test problem-relevant extremal and degenerate cases, ties, zero weights, empty/singleton sets, dependence and integrality. Differentiate a local optimum from a shared global optimum and a pointwise claim from a universal result.
4. Verify complexity including reading/preprocessing, sorted operations, state counts, solver calls and recursion; label core computation separately from end-to-end cost. Where authorized, independently enumerate small cases or construct optimization witnesses, while keeping numerical checks distinct from rigorous proof.
5. Make pseudocode implementable: input, output, initialization, branches, loops, updates, stopping and return. Match variables, conditions and complexity to definitions and actual code. Preserve equation meaning during layout changes.
6. Keep the main theorem and assumptions understandable in the main text. Put extended proof details in a supplement only if applicable, with stable references.

For full proof-specific procedures, edge cases, constructive attainability, complexity and algorithm checks, read [the detailed guide](references/guide.md). Use paperarc-typeset for equation formatting.

## Proof tactics with concrete consequences
For a claimed optimum or bound, write separately the universal inequality and the attaining example. For a supremum, give the limiting construction; for an achieved optimum, give an attaining example. For equivalence, prove both directions; for a proposed characterization, test a small counterexample in which the conditions each hold separately but not jointly. For a probability result, distinguish conditioning, marginal and joint events before multiplying probabilities. For complexity, trace loops and solver calls from input through output: include the cost of sorting in end-to-end complexity. For pseudocode, trace a minimal input and a tie/empty case to the return value; verify that it matches the equation and that indices, termination, and outputs agree with implementation. Preserve core proofs even if you shorten their presentation.
