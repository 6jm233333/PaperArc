---
name: paperarc-typeset
description: Format LaTeX and Word manuscripts, equations, algorithms, figures, tables, references, and supplementary materials for the target publication.
---

# Publication typography

Use the official template for the manuscript type and submission stage. Determine the venue's actual figure/table placement, numbering, citation and supplement conventions. Maintain typeface, margins, headings, line spacing, columns and mathematical style.

## Equations and algorithms

Use editable mathematical environments. Break long formulas at semantic relations or operators, align the equals signs and optionally introduce meaningful intermediate definitions. Keep the intended equation number and mathematical meaning. For a centered Word equation with a right-aligned number, use separate center and right tab stops on the same baseline.

For compatible LaTeX templates:

```latex
\begin{equation}
\begin{aligned}
F(x) &= A(x)+B(x) \\
     &\quad + C(x)
\end{aligned}
\label{eq:example}
\end{equation}
```

Match notation, algorithm titles and numbers, font size, indentation, inputs, outputs and control statements across the main manuscript and supplement. Use paperarc-proof for mathematical derivations and algorithm semantics.

## Figures and tables

Place floats near the first citation according to the publication rules. Use the appropriate `figure`, `figure*`, table or spanning environment. Choose widths using `\columnwidth`, `\linewidth` or `\textwidth`. Use booktabs and aligned decimal columns where compatible, and readable figure/table labels and captions. Preserve data and established numbering.

## Word and translation

Apply styles, native tables, column settings, equation objects and automatic heading/caption numbering. Translate prose, labels, captions and tables, retaining formulas, numerical values and citations. Respect the requested template and pagination. Identify whether the delivered document is editable or fixed layout.

## Compile and inspect

Build the manuscript using its own LaTeX or Word tools. Inspect the rendered pages for missing glyphs, overfull lines, cropped images, excessive whitespace, crowded floats, stranded headings, alignment and page numbers. Check author details, abstracts, biographies and reference layout in the publication format. Refine affected pages and rebuild the output.

## Example

A wide results table has duplicated headings and five-decimal values. Group related metrics, use supported consistent precision, retain meaningful zero entries and choose the appropriate spanning table width.

## Working template

Element | Publication convention | Layout issue | Exact correction | Rendered result
