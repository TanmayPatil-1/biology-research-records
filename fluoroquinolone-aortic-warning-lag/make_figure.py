#!/usr/bin/env python3
"""Draw figures/fig1_warning_presence.png from aggregates.json."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "aggregates.json")) as f:
    agg = json.load(f)

rows = [
    ("Applications with at least one\ndocument carrying the warning",
     agg["applications_systemic"]["any_present"],
     agg["applications_systemic"]["total"]),
    ("Not flagged original-packager\ndocuments effective 2026",
     agg["non_original_eff2026"]["present"], agg["non_original_eff2026"]["total"]),
    ("Original-packager-flag\ndocuments effective 2026",
     agg["original_packager_flag_eff2026"]["present"],
     agg["original_packager_flag_eff2026"]["total"]),
    ("Systemic documents\neffective 2026",
     agg["eff_2026"]["present"], agg["eff_2026"]["total"]),
    ("Systemic oral/IV documents\n(all effective dates)",
     agg["systemic_oral_iv"]["present"], agg["systemic_oral_iv"]["total"]),
]

fig, ax = plt.subplots(figsize=(9, 5.2))
labels = [r[0] for r in rows]
shares = [100 * r[1] / r[2] for r in rows]
ax.barh(labels, shares, color="#0072B2", height=0.58)
ax.barh(labels, [100 - s for s in shares], left=shares, color="#E5E5E5", height=0.58)
for i, (_, p, t) in enumerate(rows):
    ax.text(min(shares[i] + 1.2, 97), i, f"{p}/{t}  ({shares[i]:.1f}%)",
            va="center", ha="left" if shares[i] < 96 else "right",
            fontsize=10, color="#1a1a1a")
ax.set_xlim(0, 112)
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xlabel("Share carrying the aortic-aneurysm warning (%)")
ax.set_title("Fluoroquinolone aortic warning in systemic SPL documents\n"
             "openFDA census 2026-12-30 (vintage 2026-12-29), Preliminary",
             fontsize=12, loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.01,
         "Documents are not cartons or patients. Listed is not shipped. "
         "Absence is not proven noncompliance.",
         fontsize=8.5, color="#444444")
fig.tight_layout(rect=(0, 0.05, 1, 1))
out = os.path.join(HERE, "figures", "fig1_warning_presence.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
