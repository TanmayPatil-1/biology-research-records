#!/usr/bin/env python3
"""Figure 1 PNG from results tables (matplotlib; not needed for reproduce.sh)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t1 = {r["pathogen"]: r for r in csv.DictReader(open(os.path.join(ROOT, "results/table1_distribution.csv")))}
t2 = {r["pathogen"]: r for r in csv.DictReader(open(os.path.join(ROOT, "results/table2_naive_mean_damage.csv")))}
order = [("Influenza A virus", "Influenza A"), ("RSV", "RSV"), ("SARS-CoV-2", "SARS-CoV-2")]
vals = [float(t1[k]["share_eq1_pct"]) for k, _ in order]
fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=200)
bars = ax.bar([lab for _, lab in order], vals, color="#386cb0", width=0.55)
for b, (k, _) in zip(bars, order):
    ax.text(b.get_x() + b.get_width()/2, b.get_height() + 1.2,
            f"{float(t1[k]['share_eq1_pct']):.1f}% =1.0\nmean/med p90 {float(t2[k]['weekly_mean_med_p90']):.1f}x",
            ha="center", fontsize=10)
ax.set_ylim(0, 72); ax.set_ylabel("Share of site-weeks at exactly WVAL 1.0 (%)")
ax.set_title("NWSS site WVAL: point mass at 1.0 (bars) and naive-mean damage (labels)", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(ROOT, "figures/fig1-point-mass-and-mean.png"))
print("wrote figures/fig1-point-mass-and-mean.png")
