#!/usr/bin/env python3
"""Figure from aggregate results only (results/table3_rate_strata.csv)."""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PKG = pathlib.Path(__file__).resolve().parents[1]
t = pd.read_csv(PKG / "results/table3_rate_strata.csv")
x = range(len(t))
fig, ax = plt.subplots(figsize=(7, 4.2))
w = 0.38
ax.bar([i - w / 2 for i in x], t.shipped_prolonged_pct, w,
       label="Shipped QTCorrected (Bazett)")
ax.bar([i + w / 2 for i in x], t.fridericia_prolonged_pct, w,
       label="Fridericia recomputed")
for i, row in t.iterrows():
    ax.text(i - w / 2, row.shipped_prolonged_pct + 0.7,
            f"{row.shipped_prolonged_pct:.1f}%", ha="center", fontsize=8)
    ax.text(i + w / 2, row.fridericia_prolonged_pct + 0.7,
            f"{row.fridericia_prolonged_pct:.1f}%", ha="center", fontsize=8)
ax.set_xticks(list(x))
ax.set_xticklabels([f"{r}\n(n={n:,})" for r, n in
                    zip(t.ventricular_rate_bpm, t.n)])
ax.set_xlabel("Ventricular rate (bpm)")
ax.set_ylabel("Prolonged QTc (%)  [>450 ms men, >470 ms women]")
ax.set_title("Chapman-Shaoxing: prolonged-QTc share by rate stratum\n"
             "shipped (Bazett) vs Fridericia recomputed, n=10,646")
ax.set_ylim(0, 55)
ax.legend(frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(PKG / "figures/fig1_prolonged_by_rate.png", dpi=200)
fig.savefig(PKG / "figures/fig1_prolonged_by_rate.pdf")
print("wrote figures/fig1_prolonged_by_rate.{png,pdf}")
