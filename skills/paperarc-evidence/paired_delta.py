#!/usr/bin/env python3
"""Calculate paired, equally weighted unit-level effects and percentile bootstrap intervals.

CSV columns: unit, baseline, proposed. Each row is a matched observation;
multiple observations within each independent unit are averaged before inference.
Default delta = proposed - baseline. Choose baseline-minus-proposed for loss
improvement. The estimand is an equally weighted mean of paired unit effects.
"""
import argparse
import csv
import math
import random
from collections import defaultdict
from statistics import mean

def effects(rows):
    g = defaultdict(list)
    for row in rows:
        unit = row["unit"].strip()
        a, b = float(row["baseline"]), float(row["proposed"])
        if not unit or not math.isfinite(a) or not math.isfinite(b):
            raise ValueError("Each row needs a unit and two finite matched values.")
        g[unit].append(b-a)
    if len(g) < 2:
        raise ValueError("At least two independent units are required.")
    return [mean(v) for v in g.values()]

def quantile(sorted_x, q):
    i = (len(sorted_x)-1)*q
    lo, hi = math.floor(i), math.ceil(i)
    return sorted_x[lo]+(i-lo)*(sorted_x[hi]-sorted_x[lo])

def estimate(values, n_boot=10000, confidence=.95, seed=42):
    if len(values)<2 or n_boot<2 or not 0<confidence<1:
        raise ValueError("Invalid sample size, replicate count or confidence.")
    rng = random.Random(seed)
    n = len(values)
    draws = sorted(mean(rng.choices(values, k=n)) for _ in range(n_boot))
    alpha = (1-confidence)/2
    return n, mean(values), quantile(draws,alpha), quantile(draws,1-alpha)

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--replicates",type=int,default=10000)
    p.add_argument("--confidence",type=float,default=.95)
    p.add_argument("--seed",type=int,default=42)
    p.add_argument("--direction", choices=["proposed-minus-baseline", "baseline-minus-proposed"], default="proposed-minus-baseline")
    a=p.parse_args()
    with open(a.csv,encoding="utf-8-sig",newline="") as f:
        values=effects(csv.DictReader(f))
        if a.direction=="baseline-minus-proposed": values=[-v for v in values]
        result=estimate(values,a.replicates,a.confidence,a.seed)
    n,delta,lo,hi=result
    print("units,delta,lower,upper")
    print(f"{n},{delta:.12g},{lo:.12g},{hi:.12g}")
