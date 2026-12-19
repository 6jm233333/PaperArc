---
name: paperarc-visuals
description: "Design or improve scientific motivation figures, pipelines, quantitative plots, ablations, illustrative cases and data tables with consistent, publication-ready visuals."
---

# Visuals: Research figures and tables

- Assign every figure or table a scientific question. Motivation figures show a minimal decisive contrast; pipelines represent actual inputs, outputs, branches and direction; quantitative plots come from real data and reproducible drawing code; theory diagrams map directly to definitions.
- Draw at intended final column width. Use a consistent typography system, text and labels in black by default, and color mainly for information. Align panels and axes. Share legends only when meaning and encoding match; avoid redundant text, grid decoration and overlapping labels. Prefer accessible colors.
- Choose chart type from the evidence: bars/dots for categories, lines for trajectories, distribution plots for variation, matrices for error categories. Label units, axes, conditions and uncertainty. Use interpretable axis ranges and consistent color scales. Use common scales and statistical definitions for comparable panels.
- Tables should make the relevant comparisons easy. Group by task, dataset or method; align numeric columns, use meaningful headers and consistent precision. Distinguish unavailable cells from observed zero values. Mark best results by the direction and comparable conditions, with ties handled consistently.
- Prefer editable vector sources and submission-quality exports. Generated art is appropriate for original schematic elements only, not for empirical results; if converted into editable shapes, verify all text, arrows, positions and equations. Preserve accepted graphics unless asked to change them.
- View the figure within the rendered paper; verify legibility at final size, caption placement, accurate data and required source/permission credits.

Read [the detailed guide](references/guide.md) for detailed figure archetypes, axis/legend decisions, table types, and scientific pipeline design.

## Generate, inspect, refine
Specify final physical width, typography, palette, data source, chart type, and panel grid. Draw each label and legend where it remains readable at actual publication size. For an effect/interval comparison, the original [scripts/interval_plot.py](scripts/interval_plot.py) turns a supplied CSV (label, estimate, lower, upper) into vector PDF and 300 dpi PNG; the numeric estimates and intervals must already be calculated. It accepts width, x-axis label and optional reference line. The plot displays the supplied estimates and intervals. Select a reproducible plotting method suited to each comparison.
A pipeline should read in the direction of computation: place inputs once, use consistent card widths, distinguish data flows and decision branches, label only non-obvious edges, and show outputs at the end. After rendering, compare the diagram with the described method; confirm each input and arrow represents an actual operation. Preserve the original vector structure in a scoped graphical edit. In the final manuscript, a graphic must be legible without zooming beyond its intended printed dimensions.
