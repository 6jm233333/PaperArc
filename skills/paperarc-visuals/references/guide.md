# Scientific figures and tables

## 1. Purpose and design

Define the research question each figure answers, then choose the graphic that makes the answer clearest. Examine comparable figures in rendered PDFs from the target venue: motivation, methods, quantitative results, cases, or ablations. Use published graphics as design references and create original artwork. Retain the approved palette, icons, subjects, layout, and data. Redraw designated figures and repair specific defects in the others.

A **motivation figure** uses a concrete scenario to explain the task, what makes it difficult, and the research question. A concise counterexample or comparison often works well for theoretical papers. A **method figure** maps the actual inputs, outputs, branches, and relationships. Its arrow directions, objects, and notation match the main text. A **results figure** uses observed data and maps every legend entry, color, and marker to its corresponding statistical variable.

- Use consistent font families, sizes, and weights according to the template and requested styling. Set text in black by default and use color to distinguish data. Check color vision accessibility, grayscale printing, and projection.
- Align panels and standardize panel labels, borders, titles, axes, ticks, units, and mathematical notation. Apply consistent proportions and spacing. Panels with the same visual encoding can share a centrally positioned legend.
- Label actual observations accurately. Place labels clear of marks, ticks, arrows, and panel borders. Check axis truncation, color ranges, logarithmic scales, and the meaning of every error bar. Keep borders and descriptions concise.
- Use reproducible plotting code and actual data to generate PDF, SVG, EPS, or high-resolution raster output as requested. Use generated imagery for original schematic material. When converting a figure to an editable PowerPoint slide, verify fonts, formulas, arrows, labels, borders, and dimensions object by object.
- Inspect rendered pages at the final column or full-page width, including Word layouts. Check figure labels at the size readers will see them.
- Keep labels within the graphic brief. Use the caption to define notation and state essential data conditions. Include source, adaptation, permission, and attribution information as required.

## 2. Table structure and typography

Choose a structure suited to dataset summaries, primary results, method comparisons, ablations, sensitivity analyses, theoretical versus observed values, or supplementary statistics. Organize rows and columns around the research question and put primary comparisons first. Follow the venue template for caption placement, numbering, and footnotes. Use clear grouping and simple rules, such as a three-rule table where suitable.

Use a consistent font and effective type size. Align prose to the left and center numeric values or align them at the decimal point. Align multilevel headers in both directions and size columns to their contents. Define units, denominators, conditions, missing values, and statistical conventions. Use consistent precision and define which values qualify as best or tied. Emphasize the best value within each genuinely comparable condition. Keep meaningful missing-value labels and verified entries, and use compact notes for essential explanations. Place scientific interpretation in the main text. Check readability at the final column width.

## 3. Figure types

Start from the required physical dimensions, whether a single column, two columns, or a venue-specific width. Set sizes at that scale. Use a clear hierarchy for figure titles, panel titles, axes and legends, and secondary annotations. Choose sizes from the template and representative published papers.

- **Motivation:** Choose a simple example that reveals the key difficulty. Hold common information constant and vary the condition responsible for the difference. Align the problematic outcome with the appropriate outcome for direct comparison. A compact two- or three-column narrative can communicate the issue with few labels. Define the symbols and explain how the example illustrates the research question in the caption.
- **Pipeline:** Outline the data flow and control flow before drawing. Give the central contribution suitable visual prominence. Clarify inputs, outputs, branches, and arrow direction. Label calls and responses separately. Align parallel modules and give them consistent widths. Distinguish training from inference and offline steps from online steps where relevant. Verify that every depicted feedback loop appears in the method. Read the resulting diagram in its intended direction.
- **Performance:** Use dot, bar, or box plots for comparisons across discrete methods, and line plots or curves for continuous variation. Sort categories in a scientifically meaningful order. Give bar charts a zero baseline by default and clearly mark any justified truncation. Use an accent color for key methods and neutral colors for context. Order legends to match the graphic. Distinguish means, confidence intervals, standard deviations, quartiles, and independent replicates.
- **Ablation and sensitivity:** Put the varied factor on the horizontal axis and specify fixed settings in the text or caption. Share the vertical scale for comparable quantities. When two axes are needed, map each curve to its units and scale. Organize panel grids around the actual datasets or tasks and preserve consistent color, marker, and tick meanings.
- **Confusion matrix and heatmap:** State whether cells contain counts, row- or column-normalized values, or another statistic. Match the colorbar to the values and explain the diagonal or error direction as needed. Use the same numeric scale across directly comparable matrices.
- **Examples and cases:** Show the actual input and output. Highlight details relevant to the argument with consistent scaling, coordinates, and markers. Use examples to illustrate the analysis and report aggregate evidence separately. Credit sources and permissions in the caption or acknowledgments.
- **Theory:** Use minimal constructions, feasible sets, bounds, counterexamples, or concrete objects to show the key mathematical relationship. Map each axis, set, point, and curve to its definition.

Place legends in open space, at a clear edge, or outside the panels as a shared legend. Keep each method's color and marker consistent. Verify panel IDs, axis labels, ticks, legends, annotations, and captions before exporting vectors.

## 4. Practical table designs

- **Dataset table:** Use one row per source, cohort, or split. Include sample sizes, independent units, task-relevant coverage, and important missingness or sampling conditions. Separate dataset properties, methods, and results into clear fields.
- **Primary results:** Place methods side by side under the same benchmark, data, and metric. Separate baselines from the proposed models, and emphasize optima in the direction defined for each metric. Separate internal and external validation in the heading or grouping. Name each metric precisely.
- **Ablations:** Put the full model alongside variants that remove or replace one component at a time. Define check marks, defaults, and the metrics that explain each change. Summarize redundant zero columns in prose when useful and retain zero-error observations that support the main conclusion.
- **Large tables:** Move secondary configurations and detailed strata to the supplement. Keep the primary comparisons and essential conditions in the paper. Group related metrics under multilevel headers and repeat headers across page breaks according to the template. Preserve units and precision through appropriate widths and grouping.
- **Summary statistics:** Specify whether entries compare means, gains, or errors. If cells omit the percent sign, put the unit in the column header. Label mean plus or minus standard deviation and confidence intervals separately. Calculate differences from unrounded values and explain the convention in a short note.


## Standalone practice case

**Input.** Two panels compare models under different data subsets, but one uses raw counts and the other uses proportions.

**Target response.** Keep explicit denominators and units. Use proportions or counts consistently only if this serves the question; separate panels and axes if distinct estimands must remain.

**Reusable template fields.** Panel | scientific question | data source | encoding | labels | intended size

When the complete PaperArc collection is installed, the coordinator also provides the detailed award-paper reading library, research templates, and eighteen worked cases.
