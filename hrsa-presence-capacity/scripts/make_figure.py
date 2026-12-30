#!/usr/bin/env python3
"""Figure 1 from committed results + UDS totals stated in README (no raw data)."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parent.parent
tiers = {(r["definition"], int(r["min_hrs"])): 100 * float(r["share"])
         for r in csv.DictReader(open(ROOT / "results" / "tier_sensitivity.csv"))}
rows = [("School-based patients\n(% of 33.85M UDS 2024 patients)", 3.58),
        ("School co-located sites\n(% of 18,491 listed sites)", 26.2),
        ("Permanent, ≥30 h/week\n(no freestanding condition)", tiers[("permanent only", 30)]),
        ("Permanent + freestanding + ≥40 h/week\n(full-tier)", tiers[("perm+freestanding", 40)])]
labels = [r[0] for r in rows]; vals = [r[1] for r in rows]
fig, ax = plt.subplots(figsize=(8, 4.4))
ax.barh(labels, vals, color=["#DD8452", "#DD8452", "#4C72B0", "#4C72B0"], height=0.55)
for i, v in enumerate(vals):
    ax.text(v + 1, i, f"{v:.1f}%" if v >= 10 else f"{v:.2f}%", va="center", fontsize=10)
ax.set_xlim(0, 82)
ax.set_xlabel("Percent (sites: HRSA register Dec 29, 2026; patients: UDS 2024)")
ax.set_title("Preliminary: presence is not capacity\n(HRSA listed sites vs delivered volume)", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = ROOT / "figures" / "tier-volume.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
