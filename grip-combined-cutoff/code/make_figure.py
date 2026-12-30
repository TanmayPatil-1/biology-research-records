#!/usr/bin/env python3
"""Figure 1 for grip-combined-cutoff record. Reads a COPY of results/grip_cutoff.csv
placed beside this script (grip_cutoff.csv); writes figure1_grip_cutoff.png/.pdf.
Design: grouped bars, Okabe-Ito colours + hatching (not colour-only), direct value
labels on every bar, >=11pt text at final size, white background."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
rows = list(csv.DictReader(open(os.path.join(root, "results", "grip_cutoff.csv"))))
allrows = [r for r in rows if r["group"] == "all"]
ages = [f"Age ≥{r['age_min']}\n(n={int(r['n']):,})" for r in allrows]
series = [
    ("combined_pct", "Wrong pairing: single-hand cutoff\non combined two-hand sum (MGDCGSZ)", "#D55E00", "///"),
    ("max_single_pct", "Correct pairing: single-hand cutoff\non best single-hand trial", "#0072B2", ""),
    ("first_trial_max_pct", "First trial only (best of first\ntrial, each hand)", "#009E73", "..."),
]
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
w = 0.26
for i, (col, label, color, hatch) in enumerate(series):
    vals = [float(r[col]) for r in allrows]
    x = [j + (i - 1) * w for j in range(len(allrows))]
    bars = ax.bar(x, vals, width=w, label=label, color=color, hatch=hatch,
                  edgecolor="black", linewidth=0.6)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.35, f"{v:.2f}%",
                ha="center", va="bottom", fontsize=10)
ax.set_xticks(range(len(ages))); ax.set_xticklabels(ages, fontsize=11)
ax.set_ylabel("Share labelled low grip strength (%)\nsurvey-weighted, NHANES 2011–2014", fontsize=11)
ax.set_title("Applying a one-hand cutoff to a two-hand sum makes\nlow grip strength almost disappear (~40× lower)",
             fontsize=13, fontweight="bold")
ax.set_ylim(0, 19)
ax.tick_params(labelsize=11)
ax.spines[["top", "right"]].set_visible(False)
ax.yaxis.grid(True, linewidth=0.4, alpha=0.5); ax.set_axisbelow(True)
ax.legend(fontsize=9.5, frameon=False, loc="upper left")
fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(root, "figures", f"figure1_grip_cutoff.{ext}"), bbox_inches="tight")
print("wrote figure1_grip_cutoff.png/.pdf")
