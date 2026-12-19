# Revision, supplements, cross-references, and delivery

## 1. Revise the requested material
Work from the specified manuscript, reviewer comments, or sections. Preserve verified results and confirmed author, funding, and figure details. For a local edit, update the equations, tables, figures, values, and citations directly affected.

Work through each reviewer comment. Identify the issue, determine the response, make the change, and record the revised location for the reply. Keep replies factual, courteous, and specific. Point to the relevant page, section, line, equation, figure, or table. Describe completed changes and experimental results. Prepare clean and marked copies, or other requested files, according to venue and author instructions.

## 2. Prepare supplementary material
Make the main paper self-contained for its central question, method, and conclusion. Put full proofs, extended derivations or complexity analysis, detailed algorithms and protocols, additional results, and relevant robustness analyses in the supplement as appropriate. Consolidate repeated material while retaining evidence that affects interpretation. Reconcile variables, assumptions, definitions, conclusions, values, units, method names, data splits, figures, tables, pseudocode, and citations across both documents. Follow the official template for prefixes such as S1 or Appendix A. Use paperarc-discovery for independent and shared bibliographies.

## 3. Verify cross-references and publication details
Check references to every figure, table, equation, section, algorithm, theorem, lemma, and appendix for the intended target, ordering, and subpanel relationship. Follow the venue's choices for Fig. or Figure, Table, and Section, including sentence-initial forms, plurals, consecutive numbers, punctuation, and table numbering. Place citations near the claims they support and retain sources directly relevant to figures and tables in the captions. Match the bibliography database with citations in the main text and supplement, using their intended shared or independent settings.

Verify title, author order, spelling, departments and institutions, equal contributions, correspondence email, funder and grant number, ORCID, data and code availability, ethics, conflicts of interest, and anonymity requirements. Preserve relevant copyright, illustrator credits, and licenses. Use author-supplied facts.

## 4. Six checks before delivery
Cover all applicable areas for a deep revision or final manuscript. For a targeted edit, check the affected areas.
1. **Science:** Align the research question, literature gap, contribution, evidence, and conclusion.
2. **Mathematics and algorithms:** Reconcile derivations, hypotheses, extremal cases, complexity, pseudocode, and implementation. Use an independent small example or enumeration where useful.
3. **Experiments and statistics:** Verify values, denominators, units, intervals, differences, comparators, data, and plots against the underlying records. Identify specific facts that need confirmation.
4. **Language:** Use direct academic prose, consistent terminology, precise scientific qualifications, and required publication statements.
5. **Citations and numbering:** Confirm sources support their claims and check bibliography coverage, ordering, numbering, and cross-references in the main text and supplement. Resolve undefined references, duplicates, and incorrect numbers.
6. **Layout:** Build the main document and available supplement with latexmk or the project's usual command, running BibTeX or Biber as needed. Use an appropriate renderer for Word. Check logs for unresolved citations, missing glyphs, and consequential overfull or underfull boxes. Inspect the rendered pages for equation numbers, mathematical glyphs, figure labels, table alignment, stranded headings, page-end space, columns, figure and caption placement, author information, references, clipping, and overlap. Confirm that the displayed figures match their sources.

After a fix, rebuild and inspect the affected pages. A pagination change calls for inspection of the new layout and the pages it shifts. Use the tools and source materials available to produce the requested revision and describe any specific work that remains. Ask the authors to confirm scientific facts that require their records.

## 5. Deliver the requested files
Prepare the current manuscript PDF, supplement PDF, synchronized LaTeX or Word source, complete Overleaf-ready source bundle where requested, editable figure files, response letter, and concise change summary as appropriate. Include the figures, bibliography, macros, and style files required for compilation. Keep the bundle focused on submission materials and protect private data and credentials. Confirm that the source generates the delivered PDF and that the format and page count meet the verified requirements. Open or compile the final artifacts before delivery.

Deliver the manuscript and requested attachments. If an issue still affects the submission, give its location and cause.

## 6. Example requests
- **Polish a mature manuscript:** Use $paperarc to refine the manuscript for the target venue. Preserve the established argument, methods, theorems, data, authors, and figures. Address substantive errors, prose, references, and layout. Compile and inspect the final pages.
- **Check theory:** Use $paperarc to verify the theoretical contribution, proof, optimality, attainability, and complexity. Compare the result with recent related research and revise supported claims.
- **Edit supplement references:** Use $paperarc to clean up the standalone supplement bibliography. Follow the target style, retain cited works, update their numbering, and check the compiled supplement. Preserve the main paper and unrelated content.


## Standalone practice case

**Input.** A revised methods subsection updates the exclusion criterion. The supplement and response letter still contain the earlier wording.

**Target response.** Reconcile the affected definition across all deliverables using the actual final criterion and corresponding counts; avoid rewriting unrelated sections.

**Reusable template fields.** Reviewer comment | action completed | actual evidence | main/supplement location | response text

When the complete PaperArc collection is installed, the coordinator also provides the detailed award-paper reading library, research templates, and eighteen worked cases.
