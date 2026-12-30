#!/usr/bin/env python3
"""Figure 1 from results/ aggregates only (no participant data)."""
import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--results", required=True)
ap.add_argument("--out", required=True)
args = ap.parse_args()

df = pd.read_csv(os.path.join(
    args.results, "sexual-identity-spanish-break_results.csv"))


def get(measure, group, period):
    row = df[(df.measure == measure) & (df.group == group)
             & (df.period == period)]
    assert len(row) == 1, (measure, group, period)
    r = row.iloc[0]
    return r.est_pct, r.se_pct, int(r.n)


fig, axes = plt.subplots(1, 2, figsize=(10, 4.2),
                         gridspec_kw={"width_ratios": [1.35, 1]})

# Panel A: nonspecific share by ACASI language, pooled 2009-14 vs 2015-16.
ax = axes[0]
groups = [("english_acasi", "English ACASI"), ("spanish_acasi", "Spanish ACASI")]
x = range(len(groups))
width = 0.36
for i, (period, label, color) in enumerate([
        ("pooled_2009_14", "Pooled 2009-14 (old wording)", "#4C78A8"),
        ("2015-16", "2015-16 (harmonised wording)", "#E45756")]):
    vals = [get("share_nonspec", g, period) for g, _ in groups]
    bars = ax.bar([xi + (i - 0.5) * width for xi in x],
                  [v[0] for v in vals], width=width, label=label, color=color,
                  yerr=[v[1] for v in vals], capsize=4,
                  error_kw={"elinewidth": 1.2})
    for bar, (v, se, n) in zip(bars, vals):
        ax.annotate(f"{v:.2f}%\n(n={n:,})",
                    (bar.get_x() + bar.get_width() / 2, v + se),
                    ha="center", va="bottom", fontsize=8)
ax.set_xticks(list(x))
ax.set_xticklabels([lab for _, lab in groups])
ax.set_ylabel("Nonspecific identity answers\n(% of identity respondents 18-59)")
ax.set_ylim(0, 38)
ax.set_title("A. Nonspecific share by interview language", fontsize=10, loc="left")
ax.legend(fontsize=8, frameon=False)
ax.spines[["top", "right"]].set_visible(False)

# Panel B: ever same-sex partner among nonspecific vs straight, 2015-16.
ax = axes[1]
cats = [("english_acasi_nonspec_respondents", "English,\nnonspecific"),
        ("english_acasi_straight_respondents", "English,\nstraight"),
        ("spanish_acasi_nonspec_respondents", "Spanish,\nnonspecific"),
        ("spanish_acasi_straight_respondents", "Spanish,\nstraight")]
vals = [get("ever_same_sex_partner", g, "2015-16") for g, _ in cats]
colors = ["#4C78A8", "#9ECAE9", "#E45756", "#F4A6A6"]
bars = ax.bar(range(len(cats)), [v[0] for v in vals], color=colors,
              yerr=[v[1] for v in vals], capsize=4,
              error_kw={"elinewidth": 1.2})
for bar, (v, se, n) in zip(bars, vals):
    ax.annotate(f"{v:.2f}%\n(n={n:,})",
                (bar.get_x() + bar.get_width() / 2, v + se),
                ha="center", va="bottom", fontsize=8)
ax.set_xticks(range(len(cats)))
ax.set_xticklabels([lab for _, lab in cats], fontsize=8)
ax.set_ylabel("Ever had a same-sex partner (%)\n2015-16, within identity group")
ax.set_ylim(0, 32)
ax.set_title("B. Behaviour check, 2015-16", fontsize=10, loc="left")
ax.spines[["top", "right"]].set_visible(False)

fig.suptitle("Preliminary: NHANES sexual-identity nonspecific answers, age 18-59\n"
             "Spanish-ACASI 6.19% (pooled 2009-14) to 30.39% (2015-16); "
             "English-ACASI 1.62% to 2.14%. Whiskers: SE.",
             fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.90])
os.makedirs(args.out, exist_ok=True)
path = os.path.join(args.out, "fig1_sexual-identity-spanish-break.png")
fig.savefig(path, dpi=200)
print(f"wrote {path}")
