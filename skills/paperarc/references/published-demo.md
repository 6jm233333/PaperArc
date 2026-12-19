# PaperArc demonstration: conclusion rewrite

Source: J. Liu, C. Ding, J. Wu, H. Xu, and D. Zhang, [*In-Hospital Stroke Risk-State Classification from PPG-Derived Hemodynamic Features*](https://arxiv.org/html/2602.09328v2), arXiv:2602.09328v2 (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), §VII and Table III. This worked example proposes a revision of the final sentence and a visualization of published values. The linked manuscript is unchanged.

**Skills used:** paperarc-argument, paperarc-evidence, paperarc-narrative, and paperarc-visuals.

## Writing: before and after

**Before** (exact excerpt from the public paper):

> The findings motivate prospective, calibrated PPG surveillance research; they do not establish biological onset, a validated 4–6 h clinical lead time, or deployment readiness.

**After** (PaperArc-assisted revision, terminology refined against the source):

> Among patients with documented in-hospital stroke, PPG-derived hemodynamic features distinguished designated pre-anchor warning windows from earlier reference windows in retrospective evaluations (AUC 0.6124 to 0.6525 in MIMIC-III and 0.6195 to 0.7079 in frozen external evaluation on MC-MED). Prospective surveillance studies should assess calibration and alert burden with real-time PPG and measure how early alerts precede clinical recognition.

## Three edit decisions

1. Lead with the observed within-case distinction. Name the population, window comparator, and retrospective design in the same sentence.
2. Report the full range of horizon-specific AUC fold means in each cohort. AUC describes ranking discrimination without implying a clinical operating point; the higher F1 values depend on threshold and class prevalence.
3. Replace a general call for surveillance research with specific prospective measurements. Frame lead time relative to clinical recognition, preserving the distinction between the documented event anchor and biological onset.

## Claim-to-evidence map

| Claim or proposed measurement | Evidence and scope |
| --- | --- |
| PPG-derived features distinguished the two window types in documented stroke cases. | §§III, V and VI; Table III. MIMIC-III: 176 eligible patients, patient-level five-fold evaluation, AUC fold means 0.6525, 0.6124, 0.6492 at 240, 300, and 360 min. MC-MED: 154 eligible patients, frozen external evaluation, corresponding means 0.6195, 0.6847, 0.7079. These estimates concern window discrimination within stroke cases. |
| Prospective work should measure calibration, alert burden, and lead time with real-time PPG. | §§V and VI. High-risk non-stroke false-positive rates were 0.1371 to 0.2938 at the window level and 0.0183 to 0.1739 after persistence aggregation. These retrospective rates do not measure bedside alert burden. The nominal 4 to 6 h horizons are label definitions; biological onset, clinical lead time, and deployment readiness remain unestablished. |


## Figures: from a results table to a scientific comparison

**Source values:** selected ResNet-1D entries from Table III, reported fold mean ± SD. The original Table III contains additional methods and metrics; the following subset is reproduced to illustrate the contrast.

| Label horizon | Cohort | F1, mean ± SD | ROC AUC, mean ± SD |
| ---: | --- | ---: | ---: |
| 4 h | MIMIC-III | 0.7956 ± 0.0027 | 0.6525 ± 0.0530 |
| 5 h | MIMIC-III | 0.8759 ± 0.0105 | 0.6124 ± 0.0668 |
| 6 h | MIMIC-III | 0.9406 ± 0.0015 | 0.6492 ± 0.1147 |
| 4 h | MC-MED | 0.9256 ± 0.0211 | 0.6195 ± 0.0807 |
| 5 h | MC-MED | 0.9595 ± 0.0151 | 0.6847 ± 0.1560 |
| 6 h | MC-MED | 0.9888 ± 0.0025 | 0.7079 ± 0.0748 |

**After:** align the two metrics on a shared vertical scale, keep a single cohort legend, and plot the actual reported standard deviations. The figure shows how operating-point F1 varies across the nominal label horizons while ROC AUC remains more modest.

![Two-panel plot of published F1 and AUC values](../../../assets/paperarc-published-case.svg)

*Figure.* ResNet-1D F1 and ROC AUC for three nominal warning-window labeling horizons. Points are means across folds; error bars are SD. MC-MED uses frozen MIMIC-III models. The figure is redrawn from source Table III using Matplotlib.

**Reproduce the plot**

```python
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, findfont
try:
    family = FontProperties(fname=findfont(
        FontProperties(family="Times New Roman"),
        fallback_to_default=False)).get_name()
except ValueError:
    family = "Liberation Serif"
mpl.rcParams.update({"font.family": family, "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.linewidth": 0.65, "text.color": "black",
                     "axes.labelcolor": "black", "xtick.color": "black",
                     "ytick.color": "black", "legend.frameon": False,
                     "pdf.fonttype": 42, "svg.fonttype": "none"})
h = [4, 5, 6]
data = {
    "MIMIC-III": {"F1": ([.7956,.8759,.9406],[.0027,.0105,.0015]),
                  "AUC": ([.6525,.6124,.6492],[.0530,.0668,.1147])},
    "MC-MED": {"F1": ([.9256,.9595,.9888],[.0211,.0151,.0025]),
                "AUC": ([.6195,.6847,.7079],[.0807,.1560,.0748])}
}
fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.5), sharey=True)
for j, (ax, metric, title) in enumerate(zip(
        axes, ["F1", "AUC"], ["F1 at selected thresholds", "ROC AUC"])):
    for (cohort, values), color, marker in zip(
            data.items(), ["#3C6887", "#A0703F"], ["o", "s"]):
        mean, sd = values[metric]
        ax.errorbar(h, mean, yerr=sd, fmt=marker+"-", color=color,
                    capsize=2.6, capthick=.8, elinewidth=.9,
                    markerfacecolor="white", markersize=4,
                    linewidth=1.15, label=cohort, zorder=3)
    ax.set(xlim=(3.83,6.17), ylim=(.48,1.035), xticks=h,
           yticks=[.5,.6,.7,.8,.9,1.0], xlabel="Label horizon (h)")
    ax.set_title(f"({chr(97+j)}) {title}", loc="left", fontweight="bold")
    ax.grid(axis="y", color="#dddddd", lw=.48)
    ax.set_axisbelow(True)
axes[0].set_ylabel("Score")
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(.5,1.015),
           ncol=2, handlelength=1.6)
fig.subplots_adjust(left=.095, right=.985, bottom=.22, top=.77, wspace=.19)
fig.savefig("paperarc-published-case.svg")
fig.savefig("paperarc-published-case.pdf")
```
