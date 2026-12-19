---
name: paperarc-visuals
description: Create or improve publication-quality motivation figures, method diagrams, quantitative plots, ablations, illustrative cases, and scientific tables.
---

# Scientific visualization

Start with the figure's scientific question, the underlying data or method, the intended column width, and any elements the user wants to preserve. For a targeted edit, retain the other panels, numbering, and visual system.

## Choose the construction path

| Task | Build from | Best starting form |
| --- | --- | --- |
| Motivation or method diagram | A concrete case, equations, pseudocode, or implementation | Vector shapes, text, and connectors in SVG, TikZ, or editable PowerPoint |
| Quantitative comparison | A CSV or a results table with named cohorts, metrics, and denominators | Matplotlib point intervals for estimates, bars for magnitudes, lines for ordered trajectories |
| Ablation, error, or sensitivity analysis | The matched comparisons and the varied factor | Small multiples with common axes, a labeled heatmap, or a compact table |
| Qualitative case or image montage | Original example images and annotations | Source crops with consistent zoom, scale bars, overlays, and provenance |
| Exact lookup or mixed units | Verified values and their metric definitions | Editable LaTeX or Word table |

Use native drawing primitives and source assets by default. Generated artwork is optional for a requested conceptual illustration; render labels, numbers, and geometry from the project source. For an executable pipeline, list each node's input and output, label branch conditions, and trace one real example through the arrows. Label separate training and inference paths when they use different inputs.

## Match a published figure at publication size

1. Pick one published reference with the same information structure. Record its paper link, PDF page, figure number, and relevant panels. The [PaperArc award-paper index](https://github.com/6jm233333/PaperArc/blob/main/skills/paperarc/references/award-cases.md) is an optional starting point. For a mechanism diagnostic, for example, look for matched before-and-after panels with the same axes or color scale.
2. Render the actual published PDF page and crop the figure. Note the target width, panel bounds as fractions of the figure canvas, width ratios, gutters, baselines, label and legend anchors, font hierarchy, and stroke weights. For a multi-panel figure, measure the plotting areas separately from the outer bounding boxes.
3. Rebuild the reusable grid with original labels, data, shapes, and connectors. For an in-place edit, use the existing project's figures as the primary style reference. If an element is reproduced or adapted, check its license and attribute it as required.
4. Render the source figure and draft at the same physical width. Compare them side by side or overlay panel edges. Check the actual PDF in the manuscript: gutters, text size, arrows, labels, clipping, and room around the caption. Adjust the specific spacing or styling mismatch and render again.

## Set the visual system

- Use the same label style `(a), (b), (c)`, tick precision, color roles, marker shapes, and line styles across related panels. Keep typography and units consistent with the manuscript. Share a legend when the series and encodings match.
- Put the metric and unit on the axis, such as `Brier loss improvement (percentage points)`. Match limits and ticks for direct comparisons. Start magnitude bars at zero and clearly label any log or truncated axis. Use a common color scale where colors represent the same quantity.
- State what each interval shows, its level if applicable, and the sampling unit: e.g. 95% confidence interval from a patient-level paired bootstrap. Mark values that are unavailable separately from measured zeros. Keep estimate and interval endpoints at consistent precision.
- Use black labels when requested. Before specifying Times New Roman, verify the actual font can be resolved with `findfont(FontProperties(family="Times New Roman"), fallback_to_default=False)`. If unavailable, name the available substitute or use a supplied licensed font file. Check glyph coverage for math and multilingual labels separately; verify the rendered PDF's fonts with `pdffonts` when available.

## Plot from a shared style

For a compact 85 mm column figure, use these Matplotlib settings as a starting point and adjust against the official template and final page:

```python
import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams.update({
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 9,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
    "axes.linewidth": 0.65, "lines.linewidth": 1.15, "lines.markersize": 4,
    "xtick.major.width": 0.65, "ytick.major.width": 0.65,
    "axes.spines.top": False, "axes.spines.right": False,
    "text.color": "#000000", "axes.labelcolor": "#000000",
    "xtick.color": "#000000", "ytick.color": "#000000",
    "legend.frameon": False, "pdf.fonttype": 42, "svg.fonttype": "none",
})
fig, ax = plt.subplots(figsize=(85 / 25.4, 55 / 25.4), layout="constrained")
# Draw the supplied observations or estimates here.
# fig.savefig("figure.pdf")
# fig.savefig("figure.svg")
```

Save with the specified physical canvas; tight cropping can change the figure width and its apparent text size after insertion. Export PDF for submission when accepted and keep a native source, SVG, or PPTX for editing. SVG text needs the chosen font in the editor; confirm that text and vector objects remain editable after import. For photographic panels, retain native resolution and export the raster format and DPI requested by the venue.

## Make tables useful

Group columns by the comparison the reader should make. Use short metric headers, aligned decimals, consistent justified precision, and an explicit denominator for proportions. Explain interval, missing-value, and highlighting conventions in the caption or notes. Keep exact values intact when shortening headers or moving extended strata into the supplement. Use native cells and the venue's table rules.

## Worked example: paired effects across cohorts

For a proposed method versus baseline, report one point and one interval per cohort with a vertical zero line. Use a single axis in percentage points; put cohort denominators in the row labels. Recover the three numeric columns from the verified analysis output. The included [interval plotting helper](interval_plot.py) reads `label,estimate,lower,upper` and produces PDF and PNG:

```bash
python interval_plot.py results.csv --output figure --xlabel "Paired improvement (percentage points)" --reference 0 --width 3.35
```

Check that each interval aligns with its cohort, page labels are readable, and the caption names the contrast and interval method. The helper uses serif fallbacks; verify the resolved font for a strict Times New Roman request.
