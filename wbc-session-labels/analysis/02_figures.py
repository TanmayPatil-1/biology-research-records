#!/usr/bin/env python3
"""Figures from results/*.csv (written by 01_wbc_session_analysis.py)."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent.parent
FIG = BASE / "figures"; FIG.mkdir(exist_ok=True)
pc = pd.read_csv(BASE / "results" / "per_cycle.csv")
nhb = pd.read_csv(BASE / "results" / "nhblack_by_cycle.csv")
cycles = ["2011-12", "2013-14", "2015-16", "2017-18"]

# Fig 1: adjusted evening-vs-morning label effects per cycle (forest)
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
for ax, outcome, title in zip(axes, ["leukocytosis", "leukopenia"],
                              ["Leukocytosis (WBC > 11)", "Leukopenia (WBC < 4)"]):
    d = pc[pc.outcome == outcome].set_index("cycle").loc[cycles]
    y = range(len(cycles))
    ax.errorbar(d.adj_eve, y, xerr=[d.adj_eve - d.adj_eve_lo, d.adj_eve_hi - d.adj_eve],
                fmt="o", capsize=3)
    ax.axvline(0, color="grey", lw=0.8)
    ax.set_yticks(list(y)); ax.set_yticklabels(cycles); ax.invert_yaxis()
    ax.set_xlabel("Adjusted attended-evening − morning (pp, 95% CI)")
    ax.set_title(title, fontsize=10)
fig.suptitle("Attended evening-vs-morning WBC label effects, by NHANES cycle", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "fig1_per_cycle_forest.png", dpi=200); plt.close(fig)

# Fig 2: survey-weighted label prevalence by session, per cycle (era-aware levels)
# Accessibility: cycles are distinguished by marker shape AND line style in
# addition to color (Okabe-Ito colorblind-safe palette), so the figure is
# readable in grayscale / for color-vision deficiency. Data are unchanged.
CYCLE_STYLE = {
    "2011-12": dict(color="#0072B2", marker="o", linestyle="-"),            # blue, circle, solid
    "2013-14": dict(color="#E69F00", marker="s", linestyle="--"),           # orange, square, dashed
    "2015-16": dict(color="#009E73", marker="^", linestyle="-."),           # green, triangle, dash-dot
    "2017-18": dict(color="#CC79A7", marker="D", linestyle=(0, (2, 1))),   # pink, diamond, dotted
}
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharey=False)
for ax, outcome, title in zip(axes, ["leukocytosis", "leukopenia"],
                              ["Leukocytosis %", "Leukopenia %"]):
    d = pc[pc.outcome == outcome].set_index("cycle").loc[cycles]
    for c in cycles:
        ax.plot(["Morning", "Afternoon", "Evening"], d.loc[c, ["morn", "aft", "eve"]],
                label=c, linewidth=2, markersize=7,
                markeredgecolor="black", markeredgewidth=0.8,
                **CYCLE_STYLE[c])
    ax.set_title(title, fontsize=10); ax.set_ylabel("Survey-weighted %")
    ax.legend(fontsize=8, title="Cycle")
fig.suptitle("WBC label prevalence by attended exam session, within each cycle", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "fig2_prevalence_by_session.png", dpi=200); plt.close(fig)
print("figures written to", FIG)
