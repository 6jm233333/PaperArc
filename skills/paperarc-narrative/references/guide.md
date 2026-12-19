# Manuscript sections and academic style

## 1. Title
Write a short, precise, searchable title that identifies the object of study, task and substantive contribution. Use terminology and formatting familiar to the field. Reserve priority and breakthrough claims for cases where the evidence establishes them. Revisit an established title when it no longer matches the paper or the author requests a change.

## 2. Abstract
Make the abstract self-contained. Introduce the task, identify the specific limitation of existing methods or evaluations, state the scientific question, and explain the mechanism that addresses it. Follow with the most informative result and its scientific significance. Use required headings for structured abstracts. Tie each headline number to a contribution. Include the comparator, denominator, unit of analysis, conditions or interval where these affect interpretation. End by telling readers what they now know or can do.

## 3. Introduction
Identify the research object and task early. A useful progression is the setting and task, relevant work and its specific limitation, an intuitive example, the underlying technical difficulty, the proposed mechanism, and the contributions. Let the argument determine the paragraph count. Each contribution should state the problem addressed, the approach taken, and the substantive result obtained. Preview the main findings here and develop the evidence in the experiments.

## 4. Related work
Group representative studies by research question or theoretical approach. Explain what each line of work addresses, how the methods have developed, and how it relates to the current study. State the remaining question where it advances the argument. For theoretical papers, include foundational results and relevant recent theory. For empirical papers, cover task baselines and evaluation designs. Support synthesis with verified references and cite each source where it contributes to the argument.

## 5. Methods and results
Define the task, data, inputs and outputs. Explain why the mechanism works before giving the formal implementation or protocol. Define terminology at first use and keep it stable. Use figures and equations to clarify the mechanism and present key material in the main text.

Organize results by question or contribution. Identify the decisive comparison, give the key estimate and its evidence, and explain what conclusion follows. Let tables carry the full set of values and reserve interpretation of untested mechanisms for the discussion.

## 6. Discussion
Explain what the findings reveal, why the pattern might occur, which expectations merit revision, and what the results mean for engineering, clinical practice or theory. Connect interpretations to the evidence. Separate observed phenomena, hypotheses and designs that require follow-up testing. Use plain headings and organize paragraphs by their role in the argument.

## 7. Conclusion
Return to the research question, core method or theory, strongest finding, and its specific significance. Include a future direction when it follows from the findings. Synthesize completed work and its implications in a compact closing paragraph.

## 8. Paragraph-level editing
- Use natural, precise academic prose. Give each sentence a clear subject and action. Define abbreviations at first use. Choose active or passive voice according to what readers need to follow, vary sentence length, and preserve technical terms and their necessary hyphens.
- Remove empty openings, stock transitions, forced three-part lists, repetitive sentences, vague closing summaries and inflated novelty claims. Prefer familiar words that carry the exact meaning. Use commas, colons, parentheses or separate sentences to organize the prose.
- Keep the material that readers need to reproduce or interpret the study: data sources, permanent code archive identifiers, statistical qualifications, and required safety, ethics or journal disclosures. Remove unrelated operational instructions, temporary paths, file names and labels.
- Put scientific conditions in the definition, protocol or interpretation where they apply.
- Compare the revised paragraph with the original for scientific meaning, quantities, scales and conditions. Resolve gaps in reasoning before polishing the wording. Keep edits within the requested scope.

## 9. Developing the title
Extract the research object, the main action and the distinctive contribution. The object may be an entity, dataset or phenomenon; the action may be identifying, estimating, proving, validating or designing; the contribution may be a condition, mechanism or finding. Use published titles in the target venue to choose a form. You can state the task directly, pair the mechanism with the object, use a recognizable method name with a concise task description, or name a theoretical question and its result. Remove generic modifiers such as “novel,” “comprehensive,” “intelligent” and “efficient” unless they convey a specific, supported distinction. Align the title keywords with the abstract opening, contributions and conclusion.

## 10. Building the abstract sentence by sentence
- **Task:** Identify who faces the problem, the available input and the desired output.
- **Prior work:** State the closest existing assumption or procedure, the situation where it fails, and the observable consequence.
- **Research question:** Turn that consequence into a question the paper can measure, answer or prove.
- **Method:** Name the distinctive mechanism and explain how it transforms information into a result.
- **Result:** Give the theoretical property or main comparison that directly supports the mechanism. Include relevant statistical conditions and observed data. Choose one representative estimate when several support the same claim. Include sample size when it helps readers judge the evidence, and name the comparator for reported gains.
- **Significance:** State the concrete capability or insight the study establishes.

For theoretical work, prioritize the mathematical object, difficulty, main theorem and computational property; use applications to illustrate significance. For systems work, state the property sought and how it is evaluated. For clinical work, give the population, design, comparator, outcome and calibration or uncertainty where appropriate. State the predictive findings at the level supported by the studied outcomes. For methods papers, pair the mechanism with a fair comparison. For reviews, explain the search and synthesis and identify the knowledge gap. Follow the venue's length and structure requirements.

## 11. Revising the introduction paragraph by paragraph
1. Open with the research object and task. Example: “Users may hold different permissions for the same tool request. Before sending a result, the system checks whether the requesting user may receive it.” This identifies the object, action and practical question.
2. Group representative approaches by what they address and how they work. End with the unresolved question most relevant to the study.
3. Use one example to expose the limitation. Hold other conditions fixed, change the one condition of interest, and show what the existing method returns and what the task requires. Align the example with the later definitions and experiments.
4. Explain the source of difficulty, such as dependence, limited information, complexity, noise or distribution shift. For a proof of impossibility or optimality, explain why ordinary approaches lack the required guarantee.
5. Describe the mechanism through its actions: what the study observes, the property it uses, how the property addresses the problem, and how theory or experiments evaluate it. Introduce model abbreviations and equations at the point of use.
6. Match each contribution to a question introduced earlier. Set the number of contributions by their substance. An implementation, dataset or scientific finding can qualify when the text identifies what it adds to the field.

Possible contribution structures:
1. Formulate [specific problem] under [important condition] and characterize [what can be determined].
2. Introduce [mechanism or algorithm] that [addresses the difficulty] and establish [property].
3. Evaluate [central claim] using [evidence], showing [verified finding and implication].

## 12. Synthesis and citation placement
Give each line of work a substantive paragraph. Explain the shared task, distinguish representative mechanisms, state their conditions and findings, and relate them to the current question. State the basis of the grouping before naming individual methods. For example: “These methods use [signal] to [goal]. [A] estimates [quantity] from [input]. [B] introduces [mechanism] for [condition].” Then explain what the approaches share and where they differ.

For a review, trace foundational definitions, representative contributions and recent findings by research question. For a theoretical paper, cite the closest known theorem as well as applicable background work. Place citations next to the specific statements they support. Split sentences when separate claims need separate sources. End with the specific unresolved problem.

## 13. Writing a method readers can understand and reproduce
Define the inputs, outputs, goal and evaluation object. Explain what information is available at each stage and identify which quantities come from training or evaluation. For each component, state its purpose, inputs, operation, output and connection to the next component. Explain the mechanism before defining equations. After a key equation, describe the role of each term and the conditions under which the expression holds.

Distinguish training supervision from the inputs available at inference. Specify algorithm execution, stopping criteria and handling of missing input or infeasible cases. Place complexity, resource trade-offs, hyperparameters and calibration where readers can locate them. Describe the mechanism in Methods and document its observed performance in Results.

## 14. Structuring results and discussion paragraphs
Open each results paragraph with the scientific question, cite the central comparison and statistical unit, explain the test conditions and uncertainty, then state what the evidence contributes to the argument. Focus on the numbers that answer the question.

Use the discussion to interpret the main phenomenon, connect it to established knowledge, consider plausible mechanisms and alternative explanations, and derive a concrete implication or next test. For an untested mechanism, state how the observations relate to the proposed explanation and identify the strength of evidence. Group related interpretations under useful headings.

Close the paper by summarizing the completed work. A possible structure is “This study establishes [result] under [condition]. The experiments show [finding]. This gives [specific implication].” Tie any decision principle, capability or scientific conclusion to observed or proven results.

## 15. Rewriting low-information prose
| Common wording | Revision |
|---|---|
| “With the rapid development of artificial intelligence, X has attracted increasing attention.” | Define the actual task, available input and consequence of failure. |
| “Existing methods are insufficient and face many challenges.” | Identify the prior assumption and explain exactly where it prevents the intended outcome. |
| “We propose a novel and effective framework comprising three components.” | Explain how the core component uses available information, then state each supporting component's job. |
| “The results demonstrate the superiority and robustness of our method.” | Give the observed difference, comparator, test conditions and uncertainty. Quantify any material trade-off. |
| Repeated qualifications about the scope of a finding | Include the population, input or observation setting directly in the claim. |
| Repeated transitions and closing summaries | Start with the finding and give the supporting evidence. |

Use one term for each core concept. Keep abbreviations, notation, tense, grammar and units consistent. Aim for fluent prose with exact scientific meaning.

## 16. Direct scientific narrative
Organize theory, experiments and discussion around a supported central finding. Give each paragraph one main job. State the point at the start, then supply the evidence and explanation. Attach the studied population, data, information setting or mathematical assumptions to the claims they govern. Place open scientific questions where they inform the discussion.

- **Study object:** Identify the centers, sample, observation period and key measurements.
- **Method:** Explain how the model encodes the visible input and predicts the defined target.
- **Experiment:** Compare methods on the same test units and state the metric, observed difference and statistical convention.
- **Trade-off:** Give the measured accuracy and efficiency changes and explain their practical meaning.
- **Theory:** State the theorem's assumptions, property and attaining construction where relevant.
- **Significance:** Connect established findings to a scientific insight or design decision.

These examples illustrate sentence structure. Draw manuscript facts from the study materials. Give the specific scientific reason for uncertainty where it matters. Preserve meaningful distinctions, important trade-offs and required disclosures.

## 17. Sentence structure and punctuation
State the research object, action and finding directly. When a sentence has several concessions or contrasts, express the central point in a complete sentence and give the supporting evidence in the next. Organize clauses with commas, full stops, colons and parentheses. Keep technical hyphens, mathematical minus signs and notation. Replace exaggerated adjectives and repeated summaries with mechanisms, experimental conditions, statistics or findings. Use verbs consistent with the evidence and preserve the paper's terminology and citations.


## Standalone practice case

**Input.** A long abstract spends its first half explaining broad AI trends and leaves the main estimate until the last sentence.

**Target response.** Open on the specific research object, then the closest limitation. Introduce the new mechanism and place the strongest supported result near the conclusion of the abstract.

**Reusable template fields.** Context | gap | method | main finding | scientific meaning

When the complete PaperArc collection is installed, the coordinator also provides the detailed award-paper reading library, research templates, and eighteen worked cases.
