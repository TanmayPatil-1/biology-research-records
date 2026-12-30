#!/usr/bin/env python3
"""Rebuild Figure 1 from results/figure-data.csv (matplotlib)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "..", "results", "figure-data.csv"))))
colors = {
    "identical-R1 aminocephalosporin": "#7a7a7a",
    "dissimilar/unique R1": "#b03a2e",
    "other carrier (cefotetan; R1 not classified here)": "#e67e22",
    "caution without number in window": "#2e6da4",
}
rows = rows[::-1]  # amino stratum on top
fig, ax = plt.subplots(figsize=(10, 7.2))
for i, r in enumerate(rows):
    pct = float(r["pct"])
    ax.barh(i, pct, color=colors[r["r1_stratum"]], height=0.68)
    ax.text(min(pct + 1.5, 101), i, f"{r['n_with_up_to_10pct']}/{r['N_documents']}",
            va="center", fontsize=9)
ax.set_yticks(range(len(rows)), [r["ingredient"] for r in rows], fontsize=10)
ax.set_xlim(0, 112)
ax.set_xlabel("Label documents carrying 'up to 10%' (%), SPLs effective 2024-01-01 to 2026-12-30")
ax.set_title("Cephalosporin label documents carrying the 'up to 10%' figure, by ingredient\n"
             "grey = identical-R1 aminocephalosporin; red = dissimilar/unique R1;\n"
             "orange = cefotetan; blue = caution without number. Documents, not drugs.",
             fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = os.path.join(HERE, "..", "figures", "fig1-10pct-persistence.png")
fig.savefig(out, dpi=160)
print("wrote", out)
