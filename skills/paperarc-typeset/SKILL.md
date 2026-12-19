---
name: paperarc-typeset
description: Format LaTeX and Word manuscripts, equations, algorithms, figures, tables, references, and supplementary materials for the target publication.
---

# Publication typography

Read the current author guide and official template for the exact journal, conference track, article type, and submission stage. Confirm column mode, anonymity, length, float placement, reference style, and how the supplement is submitted. An accepted paper can illustrate the final layout; the submission template determines the editable source.

| Destination | Verify before editing |
| --- | --- |
| [IEEE](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/authoring-tools-and-templates/tools-for-ieee-authors/ieee-article-templates/) | Publication-specific IEEEtran or Word template and class options; figure labels, table headings, appendix style, and review/camera-ready rules |
| [Elsevier](https://www.elsevier.com/en-gb/researcher/author/policies-and-guidelines/latex-instructions) | The journal's Guide for Authors, selected article template (e.g. `elsarticle` where specified), bibliography style, and whether artwork must be uploaded separately |
| [ACM](https://authors.acm.org/binaries/content/assets/publications/taps/latex-best_practices-06-may-2020.pdf) | The venue's `acmart` options for review and production, package compatibility with TAPS, figure descriptions, and publication metadata |
| [Springer Nature](https://www.springernature.com/gp/authors/campaigns/latex-author-support) | The relevant journal or proceedings template, such as the journal's authoring class or LNCS where required; source file and reference requirements |
| Word | The venue's actual `.docx` template, page and section rules, heading styles, native editable equations and tables, and required fonts |

## Make the smallest working change

Build or open the existing document first. Locate the affected source and rendered pages. Preserve the template, class options, established styles, scientific values, and unrelated material. Expand the edit only to update exact dependencies such as a repeated figure label or a changed reference. Keep enough context around each updated item for the reader to understand it.

## Equations and algorithms

Use the template's equation environments. Break long expressions at logical relations or operators; align relation symbols and retain stable labels and existing mathematical meaning. For centered Word equations with right-aligned numbers, set a center tab at the midpoint of the current text or column area and a right tab at its edge. Use Word equation objects, or MathType objects when required; keep the displayed equation and number on the same baseline.

```latex
\begin{equation}
\begin{aligned}
F(x) &= A(x)+B(x) \\
     &\quad + C(x).
\end{aligned}
\label{eq:example}
\end{equation}
```

Match main and supplementary algorithm formatting: caption, reference, input and output names, indentation, line numbering, and keyword style. Keep semantics and symbol definitions aligned across both documents.

## Floats, charts, and tables

- Cite each float near the passage it supports, in numerical order when required. Use `figure` or `table` for one column and `figure*` or `table*` for two columns where the class supports spanning floats. Try the template's allowed top placement for a wide float, then inspect the actual page. Preserve figure captions below and table titles above where the class specifies them.
- Size assets by the available area: `\columnwidth` for a column, `\linewidth` inside a float or subpanel, and `\textwidth` for an approved full-width float. Keep panel letters, legends, and ticks legible at final width. If figure text is too small, edit the source artwork and re-export at the required size.
- Use editable cells, short headers, and decimal alignment where the template supports it. For an oversized table, group related columns, shorten repeated headings, then consider a spanning table. Use compatible rules and stable precision before reducing type size.
- In Word, use native tables and captions with field-based cross-references. Match float anchoring to the supplied template; use inline placement when it gives reliable pagination. For a black-only manuscript, set text and caption styles to explicit black and check the actual installed fonts. In a translation, also update figure labels and legends, retain data and equations, and identify any image-only pages.

## Appendix and supplementary references

- **Appendix built with the main paper:** keep the main citation system and labels unless the journal requires a separate list. Check appendices, artwork, and equations in the same compiled document.
- **Separate supplement:** follow the venue's directions for numbering and citations. If it requires a self-contained list, include only sources actually cited in the supplement (including captions, tables, and notes), remove unused local entries, and number by first appearance when the specified style does so. The same citation key may have different printed numbers across two builds; leave the main bibliography and numbering unchanged for a supplement-only task.
- Use native cross-references for items in the same build. For a separate PDF, use explicit links such as “Fig. 3 of the main paper” and “Table S2 in the supplement.” Where the project explicitly supports external labels, build both documents in the required order and check the links. Keep descriptive text usable even when opened without the companion PDF.

## Build and inspect

Use the project's documented build, such as `latexmk -pdf -interaction=nonstopmode main.tex` for a compatible pdfLaTeX project; retain its actual engine and bibliography backend. Build the supplement separately if required. In Word, refresh fields in the document and relevant sections, then export PDF using the intended fonts. Inspect the affected pages and neighboring floats at normal reading size. Resolve missing glyphs and references, overfull lines, cropped charts, awkward page breaks, and excessive blanks. Compare the final PDFs against the baseline; verify that intended values and labels survived the edit. Deliver the editable source and rendered output as requested.

## Worked example: fix references in a standalone supplement

A supplement cites two works already in the main paper plus a third in a table note. If the venue requires a local numerical list, update the supplement's citation keys and bibliography commands so exactly those three works appear in citation order. Rebuild both documents and check the note, all three references, the main paper's original reference numbering, and the main-to-supplement table pointer.
