#!/usr/bin/env python3
"""Figures from the aggregate results in ../results/ (no raw data needed).

Fig 1: label prevalence by attended session, adults 1999-2002.
Fig 2: adjusted evening-minus-morning differences with 95% CIs (same domain).
Colour is never the only encoding: sessions also differ by bar position and
hatch pattern, every bar/point is labelled with its value, and the README
repeats all values in tables for screen readers. Both figure titles carry
the preliminary status so it travels with a shared image.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
res = pd.read_csv(ROOT / "results" / "session_contrasts.csv")
a = res[(res.domain == "A_adults1999_2002") & (res.type == "label_pp")].set_index("outcome")

LABELS = [
    ("tsat20", "TSAT <20%"),
    ("fer30", "Ferritin <30 ng/mL\n(control)"),
    ("id_label", "Iron-deficiency\nlabel*"),
    ("discordant", "Discordant†"),
    ("ida_label", "Iron-deficiency\nanemia label"),
]
SESSIONS = [("morn_pct", "Morning", "#4C72B0", ""),
            ("aft_pct", "Afternoon", "#DD8452", "///"),
            ("eve_pct", "Evening", "#C44E52", "xxx")]

# --- Fig 1: grouped bars, value-labelled ---
fig, ax = plt.subplots(figsize=(9, 4.6))
x = range(len(LABELS))
w = 0.26
for i, (col, name, colour, hatch) in enumerate(SESSIONS):
    vals = [a.loc[k, col] for k, _ in LABELS]
    bars = ax.bar([xi + (i - 1) * w for xi in x], vals, width=w,
                  label=name, color=colour, edgecolor="black", linewidth=0.4,
                  hatch=hatch)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.8, f"{v:.1f}",
                ha="center", va="bottom", fontsize=8)
ax.set_xticks(list(x))
ax.set_xticklabels([lab for _, lab in LABELS], fontsize=9)
ax.set_ylabel("Survey-weighted prevalence (%)")
ax.set_title("Iron labels by attended exam session — NHANES adults ≥20, 1999–2002\n"
             "TSAT-based labels jump in the evening; ferritin and IDA do not "
             "(preliminary — see README banner)",
             fontsize=11)
ax.set_ylim(0, 66)
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(ROOT / "figures" / "fig1_labels_by_session.png", dpi=200)
plt.close(fig)

# --- Fig 2: adjusted evening-morning differences ---
fig, ax = plt.subplots(figsize=(9, 3.8))
ys = range(len(LABELS))[::-1]
for y, (k, lab) in zip(ys, LABELS):
    est, se = a.loc[k, "adj_eve"], a.loc[k, "adj_eve_se"]
    ax.errorbar(est, y, xerr=1.96 * se, fmt="o", color="#C44E52",
                ecolor="black", capsize=4, markersize=6)
    ax.text(est + 1.96 * se + 0.6, y, f"{est:+.2f} pp", va="center", fontsize=9)
ax.axvline(0, color="black", linewidth=0.8)
ax.set_yticks(list(ys))
ax.set_yticklabels([lab.replace("\n", " ") for _, lab in LABELS], fontsize=9)
ax.set_xlabel("Adjusted attended-evening − morning difference (percentage points, 95% CI)\n"
              "Adjusted for age, age², sex, race/ethnicity, cycle, BMI; survey design SEs")
ax.set_title("Adjusted attended-evening excess, adults 1999–2002 (preliminary — see README banner)", fontsize=11)
ax.set_xlim(-6, 32)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(ROOT / "figures" / "fig2_adjusted_evening_excess.png", dpi=200)
plt.close(fig)
print("wrote figures/fig1_labels_by_session.png, figures/fig2_adjusted_evening_excess.png")
