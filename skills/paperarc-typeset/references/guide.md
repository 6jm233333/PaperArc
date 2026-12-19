# Equations, algorithms, and publication layout

## 1. Equation and algorithm typography

Preserve the scientific meaning and apply the venue's mathematical style. Use references such as the IEEE Mathematics Style Guide for publications that follow them.

- Introduce intermediate quantities, variables, sets, states, or transitions to keep expressions readable. Include simple conditions in prose and display principal results.
- Break long expressions at equalities, inequalities, or appropriate operators. Use template-compatible LaTeX environments such as `aligned`, `split`, or `align`, and align related terms. Place equation numbers according to the official style, typically at the right, with sufficient room for the expression and its number within the column. Use readable type, essential parentheses, and explanatory text around displays.
- Check upright and italic variables, subscripts, sets, statistical units, and operators. Use native equation environments or editable Word math objects. For a MathType request, use available editable equation tooling and identify the actual object type. Match algorithm numbers, line numbers, font sizes, indentation, control statements, inputs, and outputs across the main text and supplement. See paperarc-proof for algorithm semantics.
- Inspect the compiled or rendered output for missing glyphs, overlaps, line breaks, and numbering. Preserve mathematical equivalence during edits.

## 2. Page layout

Start from the official template for the target publication, article type, and stage. Place figures and tables near their first citation and the relevant analysis where the venue permits. Check current requirements for inline placement, end matter, or separate uploads.

- **First page:** Check line breaks in the title, author names and order, affiliations, shared contribution, correspondence markers, funding, and abstract. Apply anonymization to author details, acknowledgments, self-citations, attachments, links, and file metadata where required.
- **Main text:** Use consistent fonts, sizes, line spacing, heading numbers, and columns. Inspect excessive whitespace, stranded headings, short final lines, crowded floats, cropped objects, missing symbols, caption spacing, repeated headers on multipage tables, and page balance. Keep figures together when successive placement serves the argument. Adjust only those layout settings permitted by the template.
- **Back matter:** Include all references. Supply biographies and portraits according to the venue's requirements, with consistent portrait size and alignment. Preserve verified personal details and portraits. Check the exact page-limit rules.
- **Two-column layout:** Use suitable floats, grouping, and semantic line breaks. Keep page margins, fonts, and line spacing consistent. Improve short final lines with light copyediting that preserves meaning.
- **Word translation:** Preserve the requested template, font colors, tables, figures, and pagination. Translate labels and captions and retain equations, data, and citations. Identify the output as fixed-layout or editable based on its actual construction.

Inspect the final PDF against source figures, tables, and equations. Verify label size, numbering, units, cropping, overlaps, and glyph rendering.

## 3. LaTeX and Word techniques

Use `\toprule`, `\midrule`, and `\bottomrule` from booktabs when the template supports them. Use compatible `\multicolumn` or `\multirow` for nested headers. Align decimal points with the `S` column from siunitx while preserving signs and significant digits. Set long text columns with `p{}` or tabularx at suitable widths. Choose `figure` or `figure*` according to the intended span and template. Use `\columnwidth`, `\textwidth`, or `\linewidth` according to the surrounding environment. Place floats in a natural position consistent with first citation, reading order, and venue rules.

Numbered equation example for compatible templates:

```latex
\begin{equation}
\begin{aligned}
F(x) &= A(x)+B(x) \\
     &\quad + C(x)
\end{aligned}
\label{eq:example}
\end{equation}
```

Keep the equation number intact. Align line breaks at equalities or operators and preserve all symbols and mathematically equivalent intermediate definitions. Manage cross-references with `\label` and `\ref` or `\eqref`, or with template-specific commands. Place figure, table, and algorithm labels where LaTeX assigns their intended numbers.

In Word, use the document's styles, native tables, column settings, and equation objects. Repeat table headers and use **Keep with next** for headings or captions as appropriate. Preserve page margins and numbering. Use a uniform caption style and automatic numbering. Align centered equations and right-aligned numbers with separate tab stops or equivalent layout controls so the center and right edge remain independent. Keep both on the same baseline. Use editable equation objects for MathType requests and identify the delivered object type. For translation or side-by-side reading, match values, labels, and symbols to the source.


## Standalone practice case

**Input.** A wide results table contains six metrics with precision up to five decimals, many zero columns and duplicated headers.

**Target response.** Group comparable metrics, reduce supported presentation precision consistently, and remove duplicated headers. Retain meaningful zero values and source precision, choose spanning width if needed, then render.

**Reusable template fields.** Element | target-format rule | actual issue | exact edit | rendered check

When the complete PaperArc collection is installed, the coordinator also provides the detailed award-paper reading library, research templates, and eighteen worked cases.
