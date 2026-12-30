#!/usr/bin/env python3
"""Figure 1 from results/aggregates.json (aggregates only).

Panel A: 2023 plain-percentage share of all cells, by diagnosis filter,
with the no-diagnosis-filter table as reference.
Panel B: naive vs no-cycle-corrected mean of parseable cells, 2020-2023,
showing the 2023 encoding change. Requires matplotlib.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "results", "aggregates.json")) as f:
    d = json.load(f)

# Panel A data, sorted ascending for horizontal bars.
per = d["2023"]["per_filter"]
diag = sorted(
    ((k, v["plain_raw_pct"]) for k, v in per.items() if k != "No filter"),
    key=lambda kv: kv[1],
)
labels = [k for k, _ in diag] + ["No diagnosis filter (reference)"]
values = [v for _, v in diag] + [per["No filter"]["plain_raw_pct"]]
colors = ["#0072B2"] * len(diag) + ["#E69F00"]  # colourblind-safe palette

years = [2020, 2021, 2022, 2023]
naive = [d[str(y)]["naive_parseable_mean_pct"] for y in years]
corrected = [d[str(y)]["corrected_mean_pct"] for y in years]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 9))
fig.suptitle("CDC ART success-rate cells: diagnosis sparsity and the 2023\n"
             "encoding change (Preliminary, not peer-reviewed)", fontsize=13)

bars = ax1.barh(labels, values, color=colors)
ax1.bar_label(bars, fmt="%.1f%%", padding=3, fontsize=10)
ax1.set_xlim(0, 92)
ax1.set_xlabel("Cells shown as a plain percentage, 2023 (%)", fontsize=11)
ax1.set_title("A. By diagnosis filter (1,848 cells each)", loc="left", fontsize=12)
ax1.tick_params(labelsize=10)
ax1.spines[["top", "right"]].set_visible(False)

ax2.plot(years, naive, marker="o", color="#D55E00", linewidth=2.5,
         label="Naive mean of parseable cells")
ax2.plot(years, corrected, marker="s", color="#0072B2", linewidth=2.5,
         label="Corrected for 'no cycles' cells")
for x, y in zip(years, naive):
    ax2.annotate(f"{y:.1f}", (x, y), textcoords="offset points",
                 xytext=(0, -16), ha="center", fontsize=10)
for x, y in zip(years, corrected):
    ax2.annotate(f"{y:.1f}", (x, y), textcoords="offset points",
                 xytext=(0, 8), ha="center", fontsize=10)
ax2.set_xticks(years)
ax2.set_ylabel("Mean of parseable cells (%)", fontsize=11)
ax2.set_title("B. Pooling years without handling the encoding change",
              loc="left", fontsize=12)
ax2.tick_params(labelsize=10)
ax2.legend(fontsize=10, frameon=False, loc="center left")
ax2.spines[["top", "right"]].set_visible(False)

fig.tight_layout(rect=(0, 0, 1, 0.96))
out = os.path.join(ROOT, "figures", "fig1_cdc-art-diagnosis-cell-sparsity.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
