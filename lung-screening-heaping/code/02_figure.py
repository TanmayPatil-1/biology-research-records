#!/usr/bin/env python3
"""Figure 1 from results/lung_heaping_results.csv (aggregate only)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {(r["block"], r["estimand"]): r for r in
        csv.DictReader(open(os.path.join(PKG, "results", "lung_heaping_results.csv")))}
def pct(block, est):
    return float(rows[(block, est)]["pct"])

fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
# Panel A: intensity heap (modern NHANES + BRFSS)
vals = [5, 9, 10, 11, 15, 19, 20, 21, 25, 30, 40]
x = range(len(vals))
axes[0].bar([i - 0.2 for i in x], [pct("nhanes_2013_18_MODERN", f"intensity_eq{v}") for v in vals],
            width=0.4, label="NHANES 2013-18")
axes[0].bar([i + 0.2 for i in x], [pct("brfss_2022_MODERN", f"intensity_eq{v}") for v in vals],
            width=0.4, label="BRFSS 2022")
axes[0].set_xticks(list(x)); axes[0].set_xticklabels(vals)
axes[0].set_xlabel("Reported cigarettes per day (exact value)")
axes[0].set_ylabel("% of age 50-80 recency pool")
axes[0].set_title("A. Intensity heaps on 20/day\n(= 1 pack, the pack-year unit)", fontsize=10)
axes[0].legend(fontsize=8)
# Panel B: quit-year heap (NHANES pooled direct report; 15 = last eligible year)
years = [5, 10, 13, 14, 15, 16, 17, 20, 25, 30]
cols = ["#c0392b" if y == 15 else "#7f8c8d" for y in years]
axes[1].bar([str(y) for y in years],
            [pct("nhanes_quit5_30_pooled", f"quit_eq{y}y") for y in years], color=cols)
axes[1].set_xlabel("Reported years since quitting (exact value)")
axes[1].set_ylabel("% of former smokers, quit 5-30y")
axes[1].set_title("B. Quit-years heap on 15\n(last USPSTF-eligible year; NHANES pooled)", fontsize=10)
fig.tight_layout()
out = os.path.join(PKG, "figures", "fig1_heap_on_cliff.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
