# Theory, Mathematics, and Algorithms

## 1. Strengthen Theory Papers

Use this guide for mathematics, algorithms, complexity, probability, statistics, data theory, and other work centered on formal results.

- **Originality:** Determine whether an established general theory already implies the result. Identify whether the new structure yields a tighter bound, an identifiability criterion, a different complexity guarantee, or a practical decision rule. Compare the specialized algorithm with a general optimizer. Check whether locally optimal choices can jointly satisfy the global constraints. State which conditions are necessary, sufficient, or both.
- **Definitions and notation:** Use a notation table to align the main text, appendix, algorithms, and code. Define domains, random variable distributions, dependence assumptions, indices, budgets, weights, and probabilities at first use. Use consistent typography for scalars, vectors, and matrices, assign each symbol a clear meaning, and distinguish observed quantities from estimands and estimates.
- **Derivations:** Check each quantifier and assumption, the justification for each step, and whether a proof relies on its own conclusion. Establish attainability of optima and extrema, and verify each constraint in the construction. Check endpoint cases, ties, zeros, degeneracies, counterexamples, discrete and continuous cases, probability normalization, integrality, and independence when relevant.
- **Complexity:** Specify the input size and computational model. Separate data preparation from the core computation, time from space, and worst-case from average-case and amortized costs. Investigate matching lower bounds where useful. Report the costs of simplified subproblems and the end-to-end procedure separately.
- **Verification:** When appropriate and authorized, test attainability, equality cases, and counterexamples against the theorem's assumptions using a small independent implementation, exhaustive search, linear programming, or numerical computation. Pair independent numerical checks with a rigorous proof.
- **Theoretical significance:** Use an intuitive example or counterexample to explain which practical judgment the theorem changes, such as identifying a parameter, allocating resources, making a decision, or assessing reliability. Design experiments around the mathematical quantity or property the theorem addresses.

Keep core definitions, assumptions, main theorems, the supporting argument, and the proof idea in the main text. Move lengthy proofs, auxiliary propositions, and technical corollaries to the appendix as appropriate, with clear cross-references. Present each new finding according to its status as a proved theorem, a conjecture, or empirical evidence.

## 2. Algorithms and Pseudocode

Specify inputs, outputs, preconditions, state, loops, iterations, dimensions, branches, stopping criteria, exceptional cases, and return values. Check each operation against the equations, theorems, and implementation. Include all essential initialization steps and data dependencies so readers can implement the pseudocode independently. Use consistent names and symbols. Match the numbering, titles, line numbers, indentation, assignments, conditions, and function calls across the main text and appendix, following the venue template. When detailed code or scripts accompany the paper, distinguish the algorithm from implementation choices and verify mathematical statements against the derivation.

## 3. Check Proofs Step by Step

Restate the proposition with its hypotheses and conclusion clearly separated. Justify each step using a definition, a standard lemma, an established proposition, or a new construction. Check transitions from existence to attainability, from a single objective to a global result, and from an average to a worst-case quantity. Prove necessity by deriving the condition from the hypotheses. Prove sufficiency by constructing a solution that meets the condition. To establish a sharp bound, show that every feasible solution satisfies it and provide an attaining construction or valid limiting argument.

Choose extremal cases relevant to the problem. Examples include zero probabilities or weights, empty sets and singletons, two objects and larger sets, identical values, tied optima, full matches and no matches, minimum and maximum budgets, and extreme dependence. For constructions that rely on sorting, normalization, independence, integrality, or available capacity, verify these requirements in every case covered by the result.

Compute the total cost of each operation from its cost per call and its call count. Pay particular attention to sorting, preprocessing, implicit enumeration, input reads, solver calls, and the number of recursive states. Identify the input parameter governing each complexity claim. If the core algorithm consumes precomputed sufficient quantities, report preprocessing and core solution costs separately.


## Standalone practice case

**Input.** A theorem states every feasible solution reaches a bound, but its proof constructs only one feasible solution that reaches it.

**Target response.** Separate universal validity from attainability. A single witness establishes attainability only after a proof that no feasible solution falls outside the bound.

**Reusable template fields.** Object | assumptions | universal bound | attaining example | input and cost

When the complete PaperArc collection is installed, the coordinator also provides the detailed award-paper reading library, research templates, and eighteen worked cases.
