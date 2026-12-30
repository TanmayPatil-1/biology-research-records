#!/usr/bin/env python3
"""Draw figures/figure-receipt.png from values in aggregates.csv.

Optional: requires matplotlib. The one-command check is
`python3 reproduce.py` (standard library only). Run from package root:
python3 code/make_figure.py
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

groups = [
    ("9 US OTPs — flexibility take-home share\nof person-days, new intakes first 6 mo (2020)",
     [("Before Mar 2020", 3.5), ("After Mar 2020", 13.8)]),
    ("VOICES survey, 428 people receiving\nmethadone, 4 states (2023–2024)",
     [("Any take-home", 65.0), ("≥3 days' supply\n(of all 428)", 12.6)]),
    ("SAMHSA baseline, Feb 2025\n(respondents only; OTPs 241 of ~600 surveyed)",
     [("State authorities adopted\nfirst-week take-homes (37/46)", 80.0),
      ("OTPs implemented\nfirst-week take-homes (of 241)", 61.0)]),
]
colors = ["#0072B2", "#E69F00"]
fig, axes = plt.subplots(3, 1, figsize=(7.5, 6.5), sharex=True)
for ax, (title, bars) in zip(axes, groups):
    labels = [b[0] for b in bars]
    values = [b[1] for b in bars]
    ax.barh(labels[::-1], values[::-1], color=colors[::-1], height=0.55)
    for i, v in enumerate(values[::-1]):
        ax.text(v + 2, i, f"{v:g}%", va="center", fontsize=10)
    ax.set_title(title, fontsize=11, loc="left")
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 50, 100])
    ax.tick_params(labelsize=9)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
axes[-1].set_xlabel(
    "Percent — denominators differ by panel; compare within a panel, not across",
    fontsize=10)
fig.suptitle("Methadone take-home receipt: how much actually occurred\n"
             "Preliminary, not peer reviewed", fontsize=12)
fig.tight_layout()
out = pathlib.Path(__file__).parent.parent / "figures" / "figure-receipt.png"
fig.savefig(out, dpi=200)
print(f"Wrote {out.name}")
