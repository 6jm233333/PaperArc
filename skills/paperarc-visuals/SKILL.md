---
name: paperarc-visuals
description: Create or improve publication-quality motivation figures, method diagrams, quantitative plots, ablations, illustrative cases, and scientific tables.
---

# Scientific visualization

Assign every figure a scientific question. Read genuine, comparable figures in the target venue's published PDFs. Adapt the information layout using original vector elements, the current method and its actual results.

## Select the figure

| Purpose | Design |
| --- | --- |
| Motivation | Minimal concrete contrast that exposes the scientific problem |
| Method | Accurate inputs, processing modules, branches, control/data flows and outputs |
| Results | Observed estimates with corresponding units, comparisons and uncertainty |
| Ablation/sensitivity | The varied factor, fixed conditions and matched axes |
| Error analysis | Relevant errors, cases or normalized confusion matrix |
| Theory | Feasible set, minimal construction or counterexample aligned with definitions |

Use authentic published figures with the same information structure as layout references. Give each panel one purpose, keep module widths aligned and clarify arrow direction. Separate training from inference when relevant. Use the project's notation, source data and approved styling.

## Typography and visual grammar

Use Times New Roman where requested, consistent fonts and sizes, black labels, restrained data colors and clear contrast. Align subpanels, ticks, titles, captions, axes and units. Share legends when the encodings match; choose line styles and markers for legibility in grayscale.

For quantitative plots, use a clean common scale for matched comparisons, clearly label any justified log or truncated axes, specify whether error bars show confidence intervals or variability, and distinguish missing entries from zero. Use dots or bars for discrete comparisons, curves for trajectories and distributions for spread. Preserve the actual data values.

## Scientific tables

Choose informative columns, order rows by comparison logic, use consistent precision and mark the direction of improvement. Include denominator, metric and statistical convention in the caption. Keep primary results in the main paper and extended strata in the supplement. Use concise headers, aligned numeric columns and template-appropriate rules.

## Export

Prefer editable vector source and publication PDF/SVG output. Render at intended column width and inspect label alignment, spacing, legend placement, clipping, overlaps and data correspondence. Use real research figure references with attribution.

## Example

Two panels report raw counts and proportions for distinct subsets. Retain explicit denominators and metric units, and choose separate axes or panels according to the scientific question.

The [interval plotting helper](interval_plot.py) accepts `label,estimate,lower,upper` CSV and produces PDF and PNG:

```bash
python interval_plot.py results.csv --output figure --xlabel "Paired improvement" --reference 0
```

## Working template

Panel | Scientific question | Data or method source | Encodings | Labels | Final size
