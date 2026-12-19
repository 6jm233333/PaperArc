# Award paper study library (2022–2026)

This curated reading bank connects research-writing decisions to actual conference-awarded papers. It is a study library, not a claim that reproducing an award paper's structure will secure acceptance. Award names follow the official conference announcements. The transferable questions are PaperArc's own commentary. Open the original paper before adopting a method, claim, figure organization, or specific evaluation design.

For wider discovery, see [Top-Conference-Best-Papers](https://github.com/FeijiangHan/Top-Conference-Best-Papers), a community index. Verify the award and proceedings entry independently. Use the primary paper's page, figure, table, theorem, or supplement as the source anchor. Citation and award status differ from methodological relevance.

## ICLR

| Year / recognition | Published paper | What to study | Apply it to your manuscript |
| --- | --- | --- | --- |
| 2024 Outstanding Paper | [Vision Transformers Need Registers](https://proceedings.iclr.cc/paper_files/paper/2024/hash/0b408293619f725fd30162af057e531a-Abstract-Conference.html) | Mechanism diagnosis through visual evidence | Identify the failure, show a representative comparison at matched scales, and isolate the mechanism with an ablation. |
| 2024 Outstanding Paper | [Never Train from Scratch: Fair Comparison of Long-Sequence Models Requires Data-Driven Priors](https://proceedings.iclr.cc/paper_files/paper/2024/hash/07cf32cf61224da628157b7ed0ce994a-Abstract-Conference.html) | Fairness of experimental conditions | Build a control matrix for data, initialization, architecture, compute, tuning, and evaluation. Explain which variable your comparison isolates. |
| 2025 Outstanding Paper | [Safety Alignment Should be Made More Than Just a Few Tokens Deep](https://proceedings.iclr.cc/paper_files/paper/2025/hash/88be023075a5a3ff3dc3b5d26623fa22-Abstract-Conference.html) | Turning a broad reliability issue into a specific mechanism | Lead with a measurable failure mode, map proposed explanations to tests, and distinguish mechanism evidence from overall performance. |
| 2025 Outstanding Paper | [Learning Dynamics of LLM Finetuning](https://proceedings.iclr.cc/paper_files/paper/2025/hash/afe1aa79e5aeea7955f553c61a307273e-Abstract-Conference.html) | Unifying observations through an analytical decomposition | Define the components, derive their predictions, then choose experiments that distinguish competing explanations. |
| 2025 Outstanding Paper | [AlphaEdit: Null-Space Constrained Knowledge Editing for Language Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/29c8c615b3187ee995029284702d3f43-Abstract-Conference.html) | Deriving a mechanism from an explicit constraint | Express the target objective and protected property separately, and test both edit success and unintended effects. |
| 2026 Outstanding Paper | [Transformers are Inherently Succinct](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5f7804e8855efe5554025217abc49315-Abstract-Conference.html) | Comparing representations by size and expressive properties | Introduce the model class and complexity measure early; distinguish separation, upper bound, lower bound, assumptions, and implications. |
| 2026 Outstanding Paper | [LLMs Get Lost In Multi-Turn Conversation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/59f6421e64707225fdf5b28840679a07-Abstract-Conference.html) | Evaluation that reflects real interaction | Create matched single-turn and multi-turn conditions, define reliability separately from average quality, and report failure patterns. |

Official awards: [2024 press release](https://media.iclr.cc/Conferences/ICLR2024/ICLR2024_Press_Release.pdf), [2025](https://blog.iclr.cc/2025/04/22/announcing-the-outstanding-paper-awards-at-iclr-2025/), [2026](https://blog.iclr.cc/2026/04/23/announcing-the-iclr-2026-outstanding-papers/).

## NeurIPS

| Year / recognition | Published paper | What to study | Apply it to your manuscript |
| --- | --- | --- | --- |
| 2022 Outstanding Paper | [Is Out-of-distribution Detection Learnable?](https://proceedings.neurips.cc/paper_files/paper/2022/hash/f0e91b1314fa5eabf1d7ef6d1561ecec-Abstract-Conference.html) | Characterization and impossibility results | State the learnability question with its quantifiers; present the positive and negative regimes with different witnesses. |
| 2022 Outstanding Paper | [Elucidating the Design Space of Diffusion-Based Generative Models](https://blog.neurips.cc/2022/11/21/announcing-the-neurips-2022-awards/) | A unified design space | Draw a component-by-component comparison under a common notation, then vary one factor at a time. |
| 2023 Outstanding Main Track Paper | [Privacy Auditing with One (1) Training Run](https://blog.neurips.cc/2023/12/11/announcing-the-neurips-2023-paper-awards/) | Turning an expensive evaluation into a tractable estimator | Specify the observation model, estimator, assumptions, and resource cost; compare on the same target quantity. |
| 2023 Outstanding Main Track Paper | [Are Emergent Abilities of Large Language Models a Mirage?](https://blog.neurips.cc/2023/12/11/announcing-the-neurips-2023-paper-awards/) | Metric dependence and alternative explanations | Reanalyze fixed outputs under alternative metrics before attributing a trend to a new model capability. |
| 2023 Outstanding Main Track Runner-Up | [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://blog.neurips.cc/2023/12/11/announcing-the-neurips-2023-paper-awards/) | Simplifying a workflow through an analytical reformulation | Define the original objective and transformation; explicitly separate derived equivalence from practical approximation. |
| 2023 Outstanding Datasets and Benchmark Track Paper | [DecodingTrust: A Comprehensive Assessment of Trustworthiness in GPT Models](https://blog.neurips.cc/2023/12/11/announcing-the-neurips-2023-paper-awards/) | Multidimensional benchmark construction | Define each evaluated ability, construct comparable scenarios, and report per-dimension results alongside aggregates. |
| 2025 Best Paper (Datasets and Benchmarks Track) | [Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/754d5a526a5ee5a47220664a0eb92751-Abstract-Datasets_and_Benchmarks_Track.html) | Measuring a property that conventional metrics can obscure | Define diversity as a distinct evaluation target, specify the comparison unit, and show representative examples and distributions. |
| 2026 Best Paper (Main Track) | [Geometry-Aware Similarity Metrics for Neural Representations on Riemannian and Statistical Manifolds](https://openreview.net/forum?id=evbVz4WWXN) | Metric design matched to the object being measured | Identify where standard similarity can fail; illustrate a controlled case and explain the geometry of the proposed measure. |
| 2026 Best Paper Runner-Up (Main Track) | [Prediction Under Imperfect Compression: A Theory of Approximate MDL](https://openreview.net/forum?id=id5F8lsOvb) | Contrasting qualitatively different approximation regimes | Specify additive and multiplicative errors separately. Use examples or counterexamples to make their different consequences visible. |

Official awards: [2022](https://blog.neurips.cc/2022/11/21/announcing-the-neurips-2022-awards/), [2023](https://blog.neurips.cc/2023/12/11/announcing-the-neurips-2023-paper-awards/), [2025](https://blog.neurips.cc/2025/11/26/announcing-the-neurips-2025-best-paper-awards/), [2026](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/). Rows linking to an award announcement use the paper links provided on that official page.

## ICML

| Year / recognition | Published paper | What to study | Apply it to your manuscript |
| --- | --- | --- | --- |
| 2023 Outstanding Paper | [Learning-Rate-Free Learning by D-Adaptation](https://openreview.net/forum?id=GXZ6cT5cvY) | Method with a practical constraint and analytical guarantee | Identify the unavailable tuning parameter, define the desired guarantee, and compare against properly matched tuned baselines. |
| 2023 Outstanding Paper | [A Watermark for Large Language Models](https://openreview.net/forum?id=aX8ig9X2a7) | Statistical test plus implementable method | Specify null, alternative, detection statistic, test errors, and which information is available at deployment. |
| 2023 Outstanding Paper | [Generalization on the Unseen, Logic Reasoning and Degree Curriculum](https://openreview.net/forum?id=3dqwXb1te4) | Controlled OOD design | Define the withheld cases before model fitting and report behavior on the intended shift rather than random test splits alone. |
| 2026 Outstanding Paper | [The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models](https://proceedings.mlr.press/v306/ni26e.html) | Testing an appealing but unverified assumption | Formulate the assumed benefit, compare controlled alternatives, then distinguish mechanism, efficiency, and downstream outcomes. |
| 2026 Outstanding Paper | [High-Accuracy Sampling for Diffusion Models and Log-Concave Distributions](https://proceedings.mlr.press/v306/chen26p.html) | Tight theoretical guarantees for algorithms | State error measure, regularity assumptions and computational cost together; separate the most general result from stronger special-case results. |

Official awards: [2023](https://icml.cc/Conferences/2023/Awards), [2026](https://blog.icml.cc/2026/07/05/announcing-the-icml-2026-awards/).

## ACL

| Year / recognition | Published paper | What to study | Apply it to your manuscript |
| --- | --- | --- | --- |
| 2023 Best Paper | [Do Androids Laugh at Electric Sheep? Humor “Understanding” Benchmarks from The New Yorker Caption Contest](https://aclanthology.org/2023.acl-long.41/) | Operationalizing an abstract capability | Define what a successful prediction means, use multiple complementary tasks, and avoid conflating proxy scores with the broad ability. |
| 2023 Best Paper | [What the DAAM: Interpreting Stable Diffusion Using Cross Attention](https://aclanthology.org/2023.acl-long.310/) | Method interpretation and visual explanation | Match qualitative panels to a quantitative validation question, with examples that reveal behavior as well as limitations. |
| 2023 Best Paper | [From Pretraining Data to Language Models to Downstream Tasks: Tracking the Trails of Political Biases Leading to Unfair NLP Models](https://aclanthology.org/2023.acl-long.656/) | Multi-stage empirical analysis | Track a measurable property through data, model, and task stages, preserving units and separating association from causation. |
| 2026 Best Paper | [Characterizing the Expressivity of Local Attention in Transformers](https://aclanthology.org/2026.acl-long.1739/) | Complementarity between two mechanisms | Establish which cases each method covers, exhibit non-subsumption, then evaluate the combined system under a shared setup. |
| 2026 Best Paper | [Memory Efficiency and Resource-Rational Encoding in Sentence Processing](https://aclanthology.org/2026.acl-long.1550/) | Formalizing competing resource and processing objectives | Define the efficiency criterion, its units, competing objectives and empirical grounding before interpreting a trade-off. |

Official awards: [2023](https://2023.aclweb.org/program/best_papers/), [2026](https://2026.aclweb.org/program/best_papers/).

## EMNLP

| Year / recognition | Published paper | What to study | Apply it to your manuscript |
| --- | --- | --- | --- |
| 2024 Best Paper | [Backward Lens: Projecting Language Model Gradients into the Vocabulary Space](https://aclanthology.org/2024.emnlp-main.142/) | Mapping an internal quantity to interpretable representations | Define the projection and units; test whether the interface reveals the mechanism rather than selecting appealing examples. |
| 2024 Best Paper | [Pretraining Data Detection for Large Language Models: A Divergence-based Calibration Method](https://aclanthology.org/2024.emnlp-main.300/) | Calibration of an imperfect diagnostic signal | Compare calibrated and uncalibrated decisions on fixed data; report the operating point and failure cases. |
| 2024 Best Paper | [An image speaks a thousand words, but can everyone listen? On image transcreation for cultural relevance](https://aclanthology.org/2024.emnlp-main.573/) | Human-grounded visual evaluation | Define the target property and criteria for success; use representative qualitative panels and explicit judgment rules. |
| 2025 Best Paper | [Infini-gram mini: Exact n-gram Search at the Internet Scale with FM-Index](https://aclanthology.org/2025.emnlp-main.1268/) | Exactness and practical scalability | Separate indexing cost from query cost, and show runtime, memory, and correctness under comparable workloads. |
| 2025 Best Resource Paper | [Autoformalization in the Wild: Assessing LLMs on Real-World Mathematical Definitions](https://aclanthology.org/2025.emnlp-main.90/) | Realistic task construction for formalization | Distinguish syntactic validity from semantic correctness; document sources, expert checks, and error taxonomy. |

Official awards: [2024](https://2024.emnlp.org/program/best_papers/), [2025](https://2025.emnlp.org/program/awards/).

## NAACL

| Year / recognition | Published paper | What to study | Apply it to your manuscript |
| --- | --- | --- | --- |
| 2025 Best Paper | [The BiGGen Bench: A Principled Benchmark for Fine-grained Evaluation of Language Models with Language Models](https://aclanthology.org/2025.naacl-long.303/) | Capability-aligned rubric design | Define each criterion, give evaluators clear task-specific scoring anchors, and compare machine and human judgments where available. |
| 2025 Best Paper Runner-Up | [REL-A.I.: An Interaction-Centered Approach To Measuring Human-LM Reliance](https://aclanthology.org/2025.naacl-long.556/) | Interaction-aware measurement | Define the behavioral outcome and comparison condition; separate appropriate and inappropriate reliance. |
| 2025 Outstanding Paper | [PeerQA: A Scientific Question Answering Dataset from Peer Reviews](https://aclanthology.org/2025.naacl-long.22/) | Literature-grounded question answering | Use genuine scientific questions and locate supporting evidence; distinguish retrieval, answer correctness and unsupported assertions. |

Official awards: [2025](https://2025.naacl.org/blog/best-papers/).

## AAAI

| Year / recognition | Published paper or official award entry | What to study | Apply it to your manuscript |
| --- | --- | --- | --- |
| 2025 Outstanding Paper | [Every Bit Helps: Achieving the Optimal Distortion with a Few Queries](https://aaai.org/about-aaai/aaai-awards/aaai-25-paper-awards/) | Trade-off between query budget and approximation | Define permitted queries, response model, distortion, and behavior at small budgets; distinguish upper and lower bounds. |
| 2025 Outstanding Paper | [Efficient Rectification of Neuro-Symbolic Reasoning Inconsistencies by Abductive Reflection](https://aaai.org/about-aaai/aaai-awards/aaai-25-paper-awards/) | Defining and correcting an inconsistency | Describe the detectable error, proposed correction, and how to measure fidelity and efficiency separately. |
| 2025 Outstanding Paper (AI for Social Alignment Track) | [DivShift: Exploring Domain-Specific Distribution Shifts in Large-Scale, Volunteer-Collected Biodiversity Datasets](https://ojs.aaai.org/index.php/AAAI/article/download/35060/37215) | Domain-specific distribution shifts | Specify the sampling mechanism and shift types; report performance by domain and describe how cohort construction affects conclusions. |

Official awards: [2025](https://aaai.org/about-aaai/aaai-awards/aaai-25-paper-awards/).

## A reading protocol for a new project

1. Select three to five examples with the same contribution type: theory, mechanism, system, applied empirical study, or benchmark.
2. Read the abstract and introduction for question, prior assumption, gap, contribution, and evidence. Map each part to a specific passage.
3. Read the methods and main results. Record the closest baseline, matched conditions, primary outcome, uncertainty, and negative evidence.
4. Inspect the actual figures at publication size. Identify the information each panel encodes and its source data, not just its visual style.
5. Extract a reusable structural principle and instantiate it with the new project's own claims, methods, and evidence. Never copy original prose, experimental numbers, or a diagram without appropriate permission and attribution.

Use [research templates](templates.md) for application, and [worked examples](examples.md) for practice. The [community index](https://github.com/FeijiangHan/Top-Conference-Best-Papers) includes many additional venues and award years, including CVPR and ECCV.

