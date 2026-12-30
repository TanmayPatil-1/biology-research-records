#!/usr/bin/env python3
"""Figures for README.md, drawn only from results/htn_session_results.csv
(aggregate outputs of 01_htn_session.py). Run after 01_htn_session.py.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
res = pd.read_csv(ROOT / "results" / "htn_session_results.csv")
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False})


def row(block, outcome):
    return res[(res.block == block) & (res.outcome == outcome)].iloc[0]


# Figure 1: screening prevalence by session, untreated (headline) vs all adults
sessions = ["Morning", "Afternoon", "Evening"]
fig, ax = plt.subplots(figsize=(8.0, 4.8))
for i, (block, label, color) in enumerate([
        ("mercury1118_untreated", "Not taking BP medication (headline)", "#1b6ca8"),
        ("mercury1118_all", "All adults", "#8a8d93")]):
    r = row(block, "htn130")
    est = [r[f"sess{s}_est"] for s in range(3)]
    err = [1.96 * r[f"sess{s}_se"] for s in range(3)]
    x = [j + (i - 0.5) * 0.36 for j in range(3)]
    ax.bar(x, est, width=0.34, color=color, label=label)
    ax.errorbar(x, est, yerr=err, fmt="none", ecolor="black", capsize=3, lw=1)
    for xi, e in zip(x, est):
        ax.text(xi, e + max(err) + 0.7, f"{e:.1f}%", ha="center", fontsize=10)
ax.set_xticks(range(3), sessions)
ax.set_ylabel("Measured BP ≥130/80 at one visit (%)")
ax.set_title("Attended evening exams screen positive more often (NHANES 2011–2018,\n"
             "mercury device; survey-weighted, whiskers = 95% CI)")
ax.set_ylim(0, 46)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1)
fig.tight_layout()
fig.savefig(FIG / "fig1_prevalence_by_session.png", dpi=200)
plt.close(fig)

# Figure 2: adjusted evening-vs-morning excess (pp), untreated, by cycle/device
items = [
    ("Pooled 2011–18, mercury (headline)", row("mercury1118_untreated", "htn130"), "sess2"),
    ("2011–12", row("mercury_2011-12_untreated", "htn130"), "sess2"),
    ("2013–14", row("mercury_2013-14_untreated", "htn130"), "sess2"),
    ("2015–16", row("mercury_2015-16_untreated", "htn130"), "sess2"),
    ("2017–18, mercury", row("mercury_2017-18_untreated", "htn130"), "sess2"),
    ("2017–18, oscillometric (same people)", row("paired1718_untreated", "ohtn130"), "sess2"),
    ("2021–23, oscillometric\n(afternoon+evening pooled vs morning)",
     row("osc2123_untreated", "htn130"), "sess1"),
]
fig, ax = plt.subplots(figsize=(8.0, 4.8))
for i, (label, r, key) in enumerate(items):
    y = len(items) - 1 - i
    ax.errorbar(r[key], y, xerr=[[r[key] - r[key + "_lo"]],
                                 [r[key + "_hi"] - r[key]]],
                fmt="o", color="#1b6ca8", ecolor="black", capsize=3)
    ax.text(r[key + "_hi"] + 0.4, y, f"+{r[key]:.2f} pp", va="center", fontsize=10)
ax.axvline(0, color="black", lw=1)
ax.set_yticks(range(len(items)), [it[0] for it in reversed(items)])
ax.set_xlabel("Adjusted attended-evening excess vs morning (pp, 95% CI)\nNot taking BP medication; adjusted model (see README)", fontsize=10)
ax.set_title("Attended-evening excess: positive in every mercury\ncycle and with the oscillometric device")
ax.set_xlim(-4, 19)
fig.tight_layout()
fig.savefig(FIG / "fig2_evening_excess_forest.png", dpi=200)
plt.close(fig)
print("wrote", FIG / "fig1_prevalence_by_session.png")
print("wrote", FIG / "fig2_evening_excess_forest.png")
