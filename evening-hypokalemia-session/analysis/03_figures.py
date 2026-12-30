#!/usr/bin/env python3
"""Figures for the evening-hypokalemia record, from aggregate results/ only.

Fig 1: K<3.5 label prevalence by attended session, three eras (2021-23 is
morning vs afternoon/evening combined). Fig 2: adjusted evening-morning
difference per cycle, 10 cycles (2011-18 discovery + 1999-2010 replication).
Run after 01 and 02.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RES, FIG = BASE / "results", BASE / "figures"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

disc = pd.read_csv(RES / "discovery_2011_2018.csv").set_index("outcome").loc["K_lt_3.5"]
repl = json.load(open(RES / "replication_results.json"))

eras = [
    ("1999–2010\n(replication)", [r["wmean"] * 100 for r in repl["1999-2010"]["prev_hypoK"]],
     [1.96 * r["se"] * 100 for r in repl["1999-2010"]["prev_hypoK"]],
     ["Morning", "Afternoon", "Evening"]),
    ("2011–2018\n(discovery)", [disc.morn, disc.aft, disc.eve],
     [1.96 * disc.morn_se, 1.96 * disc.aft_se, 1.96 * disc.eve_se],
     ["Morning", "Afternoon", "Evening"]),
    ("2021–2023\n(afternoon/evening\ncombined)", [r["wmean"] * 100 for r in repl["2021-2023"]["prev_hypoK"]],
     [1.96 * r["se"] * 100 for r in repl["2021-2023"]["prev_hypoK"]],
     ["Morning", "Afternoon/\nevening"]),
]
colors = ["#4C72B0", "#DD8452", "#C44E52"]
fig, axes = plt.subplots(1, 3, figsize=(9, 3.6), sharey=True)
for ax, (title, vals, errs, labels) in zip(axes, eras):
    x = np.arange(len(vals))
    ax.bar(x, vals, yerr=errs, capsize=4, color=colors[:len(vals)], alpha=0.9)
    for xi, v, e in zip(x, vals, errs):
        ax.text(xi, v + e + 0.18, f"{v:.2f}%", ha="center", fontsize=9)
    ax.set_xticks(x, labels, fontsize=9)
    ax.set_title(title, fontsize=10)
    ax.set_ylim(0, 9.4)
axes[0].set_ylabel("K < 3.5 mmol/L label, % (survey-weighted)")
fig.suptitle("Hypokalemia label prevalence by attended exam session, by era", y=1.02)
fig.tight_layout()
fig.savefig(FIG / "fig1_prevalence_by_session_era.png", dpi=200, bbox_inches="tight")
plt.close(fig)

# Fig 2: per-cycle adjusted evening-morning differences (10 cycles)
rep_pc = pd.read_csv(RES / "replication_per_cycle.csv")[["cycle", "eve", "eve_lo", "eve_hi"]]
rep_pc["era"] = "1999–2010 replication"
dis_pc = pd.read_csv(RES / "discovery_per_cycle.csv")
dis_pc = dis_pc[dis_pc.outcome == "K_lt_3.5"][["cycle", "adj_eve", "adj_eve_lo", "adj_eve_hi"]]
dis_pc.columns = ["cycle", "eve", "eve_lo", "eve_hi"]
dis_pc["era"] = "2011–2018 discovery"
pc = pd.concat([rep_pc, dis_pc], ignore_index=True)
fig, ax = plt.subplots(figsize=(8, 4.2))
y = np.arange(len(pc))[::-1]
for yi, (_, r) in zip(y, pc.iterrows()):
    c = "#4C72B0" if "replication" in r.era else "#C44E52"
    ax.errorbar(r.eve, yi, xerr=[[r.eve - r.eve_lo], [r.eve_hi - r.eve]],
                fmt="o", color=c, ecolor=c, capsize=3)
    ax.text(r.eve_hi + 0.15, yi, f"+{r.eve:.2f}", va="center", fontsize=9)
ax.axvline(0, color="black", lw=0.8)
ax.set_yticks(y, [f"{r.cycle} ({r.era})" for _, r in pc.iterrows()], fontsize=9)
ax.set_xlabel("Adjusted attended-evening vs morning difference in K < 3.5 label (pp, 95% CI)")
ax.set_title("Attended-evening excess in every cycle: 10/10 positive")
fig.tight_layout()
fig.savefig(FIG / "fig2_per_cycle_evening_excess.png", dpi=200, bbox_inches="tight")
plt.close(fig)
print(pc.to_string(index=False))
print("wrote", FIG / "fig1_prevalence_by_session_era.png", FIG / "fig2_per_cycle_evening_excess.png")
