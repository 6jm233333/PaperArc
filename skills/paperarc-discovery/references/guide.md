# Venue fit and literature search

## 1. Publication requirements
Identify the venue's official name and submission portal, article type, track or special issue, language, and submission stage. Read the current author guidelines, call for papers, and official templates, including LaTeX and Word requirements. Record the verification date and direct links. Confirm what counts toward the page limit; anonymity; formatting for affiliations, equal contributions, and corresponding authors; abstract length and structure; styles for figures, tables, equations, and references; and requirements for source files and supplements. Camera-ready instructions may differ from initial submission instructions. Treat explicit official requirements as mandatory and use templates and published papers as examples of presentation.

If the venue remains open, follow the field's conventions. Recommend venues based on subject fit and the maturity of the evidence. Verify article charges, SCIE indexing, CCF categories, and current quartiles separately; JCR and Chinese Academy of Sciences classifications use different schemes. Give a reasoned assessment of fit and leave submission to the authors.

## 2. Benchmark against published work
For an in-depth revision, build queries around the task, theory or method, data and experiments, and presentation. Include synonyms and representative groups or methods. Start with work published in the target venue in the past three years. Trace foundational results and other strong, closely related studies where relevant. For substantial benchmarking, aim to examine 8 to 12 representative papers and read 3 to 5 full PDFs when accessible. For a local revision, select the work that addresses the specific issue. In AI and computer science, consider recent award-winning conference papers; in other fields, use authoritative studies and relevant methodological standards. Choose papers for the evidence and questions they address. Distinguish published articles, preprints, accepted papers, revisions, and manuscripts under review.

During close reading, identify the task, central assumptions, contribution, method inputs and outputs, main comparisons, ablations, and reproducible evidence. Look at how the title, abstract, introduction, related work, theorems, algorithms, discussion, equations, figures, tables, references, and author details appear in the PDF. For each useful paper, note its mechanism, the difference from this study, the practice worth adapting, and the source. Reuse verified sources across successive edits.

## 3. Citation accuracy and placement
Discover candidates using available scholarly search tools. Confirm them through publisher pages or proceedings, DOI records and Crossref, DBLP, relevant subject indexes such as PubMed, OpenAlex, and Semantic Scholar. Prefer published versions and label preprints accurately. Verify title, author order, year, venue, volume and issue, pages or article number, and DOI or URL. For important theoretical and empirical claims, read the original definitions, assumptions, and results.

Place each citation beside the sentence it supports. Distinguish direct evidence, background, and analogy where useful. For a synthesis statement, select representative sources that directly support it. Remove duplicate bibliography entries and unused references, and relocate misplaced citations. Assign one reference number per work within the applicable citation system and preserve its relevant citations throughout the text.

## 4. Main and supplementary bibliographies
Use the venue's numbering, author-date, footnote, or other citation style. In a citation-order style, number references by first appearance. For author-date styles, follow the official sorting rules.
- Standalone supplement with a separate bibliography: include the works cited in that file, apply its style, and start at [1] when it uses citation-order numbering. Keep bibliographic metadata consistent across both documents.
- Combined supplement or shared numbering: preserve the shared citation IDs required by the template. Make the source document clear when explicitly referring to an entry in the main bibliography.
- Add a bibliography where citations and publication requirements call for one. Check any publisher, PubMed, or conference-specific formatting rules.

Check citations in paragraphs, captions, table notes, footnotes, and supplementary sections. Compare citation keys in the source or rendered PDF with the bibliography and generated reference list. Use actual citation commands to distinguish references from mathematical expressions. Rebuild with BibTeX, Biber, or Word's citation manager, and check numbering, missing or unresolved references, and metadata. Preserve citations that support the main text and align the independent supplement's bibliography with its own citations.

## 5. Practical searching and selection
Search using at least three lenses: the same task and terms, the same theoretical structure or model mechanism and its synonyms, and the same dataset, application, or experimental setting. Follow important references in representative papers and find newer work that cites them. When a search term has a different meaning in another field, qualify it with the research object and conditions. Select work that matches the central task, assumptions, or mechanism.

For a novelty claim, first seek the closest existing methods that might already cover the contribution. Compare definitions, assumptions, and conclusions. If there is a direct precedent, describe the contribution as the supported extension or new empirical evidence. For a performance claim, look for comparisons with the same task, resolution, data, or available information.

For layout benchmarking, read the actual templates and published PDFs. Examine title wrapping, section length, author footnotes, equation numbering, spanning figures and tables, caption placement, references, and supplementary material. Use official guidance first and published papers to see effective presentation within that guidance.

## 6. Refining references in practice
Read each citation in place in the main text or supplement. Check that background citations support the context, mechanism citations describe the mechanism, methodological borrowings cite their original source, and quoted statistics match the source conditions. Move a mismatched citation to a claim it supports, find an appropriate source, or revise the unsupported claim. Cite the foundational source for a classic concept and use recent work for genuine developments. Mark preprints accurately and fill in formal bibliographic fields as they become available.

For a citation-order bibliography, locate the separate reference section and its citation commands. Deduplicate and order entries by first use while preserving unrelated manuscript text. Recompile and verify that every number still points to the intended author and title, every cited entry appears, and each listed entry belongs in that bibliography. Apply the venue's shared mapping or author-date style where appropriate. Use cross-references for figures, tables, appendices, key definitions, and equations. Apply citation commands and exact key mappings when updating reference numbers.


## Standalone practice case

**Input.** A paper cites “Method X (2025)” for cross-domain validation, but the source evaluates a held-out split of one dataset.

**Target response.** Cite the exact internal evaluation as support for in-domain generalization; search independently for genuine cross-domain evidence before making that broader claim.

**Reusable template fields.** Reference | supported claim | exact source anchor | conditions | source status

When the complete PaperArc collection is installed, the coordinator also provides the detailed award-paper reading library, research templates, and eighteen worked cases.
