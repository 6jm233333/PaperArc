#!/usr/bin/env python3
"""Create a horizontal point/interval plot from supplied CSV data.

CSV: label, estimate, lower, upper. Point and interval are supplied by the
researcher, not inferred. Matplotlib is required. Produces PDF and PNG.
"""
import argparse
import csv
import math
from pathlib import Path

def parse(rows):
    out=[]
    for r in rows:
        name=r["label"].strip()
        est,lo,hi=map(float,(r["estimate"],r["lower"],r["upper"]))
        if not name or not all(math.isfinite(x) for x in (est,lo,hi)) or not lo<=est<=hi:
            raise ValueError("Each row requires a label and a finite interval containing the point.")
        if any(x[0]==name for x in out):
            raise ValueError("Labels must be unique.")
        out.append((name,est,lo,hi))
    if not out:
        raise ValueError("No rows.")
    return out

def draw(rows, output, xlabel, reference=None, width=3.35, color="#000000"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({
        "font.size": 8, "font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"], "text.color":"black", "axes.labelcolor":"black",
        "xtick.color":"black","ytick.color":"black",
        "axes.spines.top":False,"axes.spines.right":False,
        "axes.linewidth":.65,"pdf.fonttype":42,"ps.fonttype":42,
    })
    names,est,lo,hi=zip(*rows)
    y=list(range(len(rows)))
    fig,ax=plt.subplots(figsize=(width,max(1.6,.32*len(rows)+.9)),layout="constrained")
    ax.errorbar(est,y,xerr=[[e-l for e,l in zip(est,lo)],[h-e for h,e in zip(hi,est)]],
                fmt="o",markersize=3.8,color=color,ecolor=color,elinewidth=1,capsize=2)
    if reference is not None:
        ax.axvline(reference,linestyle="--",linewidth=.65,color="#757575",zorder=0)
    ax.set(yticks=y,yticklabels=names,xlabel=xlabel)
    ax.invert_yaxis()
    out=Path(output)
    fig.savefig(out.with_suffix(".pdf"))
    fig.savefig(out.with_suffix(".png"),dpi=300)
    plt.close(fig)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv");p.add_argument("--output",required=True)
    p.add_argument("--xlabel",required=True);p.add_argument("--reference",type=float)
    p.add_argument("--width",type=float,default=3.35)
    p.add_argument("--color",default="#000000",help="Point and interval color")
    a=p.parse_args()
    if a.width<=0: p.error("Width must be positive.")
    with open(a.csv,encoding="utf-8-sig",newline="") as f:
        draw(parse(csv.DictReader(f)),a.output,a.xlabel,a.reference,a.width,a.color)
