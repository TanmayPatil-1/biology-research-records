#!/usr/bin/env python3
"""Figure 1: arm-title join ladder. Reads committed aggregates,
writes figures/fig1_join_ladder.png. Needs matplotlib (the
reproduction path itself is standard-library only).
Alt text for this figure is in README.md and lists every value;
the same numbers are in README Table 1."""
import json
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
agg = json.loads((ROOT / "results" / "aggregates_b13.json").read_text())
h = agg["headline_arm_flow"]
n = h["n"]
joined_fuzzy = n - h["unjoined_exact_fuzzy"]
rows = [
    ("Exact, as written", h["exact_raw"]),
    ("Exact, ignoring case/\npunctuation/spacing", h["exact_norm"]),
    ("Exact or fuzzy match", joined_fuzzy),
    ("Still unjoined", h["unjoined_exact_fuzzy"]),
]
labels = [r[0] for r in rows]
shares = [100 * r[1] / n for r in rows]

fig, ax = plt.subplots(figsize=(7.2, 3.6))
bars = ax.barh(labels[::-1], shares[::-1], color="#3b6ea5")
for bar, (_, count), share in zip(bars, rows[::-1], shares[::-1]):
    ax.text(share + 1, bar.get_y() + bar.get_height() / 2,
            f"{share:.1f}% ({count:,})", va="center", fontsize=10)
ax.set_xlim(0, 82)
ax.set_xlabel(f"Share of {n:,} trials with arms + flow groups (%)")
ax.set_title("Preliminary: arm titles joining to flow titles\n"
             "ClinicalTrials.gov snapshot 2026-12-30", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = ROOT / "figures" / "fig1_join_ladder.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
