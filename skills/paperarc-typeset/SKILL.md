---
name: paperarc-typeset
description: "Format academic LaTeX or Word manuscripts, equations, algorithms, captions, figures, tables and supplements using the target publication template and rendered page inspection."
---

# Typeset: Publication layout

1. Use the actual official venue template and instructions. Verify figure/table placement and captions, column sizes, section numbering, bibliography, author and anonymity requirements.
2. Make long equations fit by introducing meaningful intermediate definitions or wrapping at semantic relation/operators; align relations, preserve numbering and meaning, retain the template’s margins and readable equation type. Keep pseudocode indentation, inputs, outputs and numbering consistent.
3. Choose single-column or spanning figures and tables according to content and template. Place them close to their scientific discussion when allowed; use natural float placement according to the template. Match captions, labels, references and final readable size. For LaTeX use automatic cross-references; for Word use styles, captions and proper equation/table structures.
4. Inspect actual rendered pages: clipping, overlap, orphan headings, overfull equations, missing glyphs, tiny text, unexplained white space, column imbalance, caption alignment, source attribution, author information and reference completeness. Resolve the actual layout issue with semantic line breaks, natural float placement and appropriate table widths.
5. Preserve document formatting in scoped edits. For a translation, translate captions and labels while preserving formulas, values, numbering and the requested layout; disclose the difference between fixed-layout and editable output.
6. Compile/export and inspect the final affected pages. Use the rendered document as the final layout reference.

Read [the detailed guide](references/guide.md) for layout details, long-equation and float examples, table alignment, and Word formatting.

## Practical corrections
- With long LaTeX expressions, introduce a named intermediate quantity when it simplifies the definition; otherwise split at a relation/operator using a compatible alignment environment. Keep a single equation number with a multiline equation when it is one mathematical statement, and multiple numbers when separate statements require references.
- With unreadable tables, shorten headers, organize columns into logical groups, align numbers, and move genuinely secondary details into supplementary material if allowed. Maintain readable type at the intended column width.
- For figure placement, inspect actual source first-callout and final PDF. Choose the nearest natural float placement allowed by the template. Keep captions with their objects and retain the official page margins.
- When Word requires a centered equation and right-aligned number, use suitable tabs/equation structures so the number does not shift the central expression. Use editable math objects when editable equations are requested. For a fixed-layout translation, label the actual editability of the output.
- Build using the existing project's supported toolchain, re-run reference processing, and judge the actual output. A compilation warning is important if it affects meaning, missing references, clipping or normal readability; prioritize warnings that affect the rendered output.
