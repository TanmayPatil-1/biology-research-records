"""Rebuild figure1.png from frozen results/tables.csv. Values are read, not typed."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {r["estimand"]: r for r in csv.DictReader(open(os.path.join(here, "results", "tables.csv")))}
tiers = [("Primary", "primary_outcomes_not_posted"), ("Post-hoc", "post_hoc_outcomes_not_posted"),
         ("Secondary", "secondary_outcomes_not_posted"),
         ("Other pre-specified\n(optional reporting)", "other_pre_specified_outcomes_not_posted")]
labels = [t[0] for t in tiers]
vals = [float(rows[k]["pct"]) for _, k in tiers]
counts = [(int(rows[k]["numerator"]), int(rows[k]["denominator"])) for _, k in tiers]
fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.barh(labels, vals, color=["#4C72B0", "#DD8452", "#55A868", "#C44E52"])
ax.set_xlabel("NOT_POSTED shells, % of outcomes in tier")
ax.set_title("Empty outcome shells by tier\n76,903 interventional trials with posted results, 2026-12-30", fontsize=11)
for bar, v, (n, d) in zip(bars, vals, counts):
    ax.text(v + 0.4, bar.get_y() + bar.get_height() / 2, f"{v:.2f}%  ({n:,}/{d:,})", va="center", fontsize=9)
ax.set_xlim(0, max(vals) * 1.32)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(here, "figures", "figure1.png"), dpi=200)
print("wrote figures/figure1.png", list(zip(labels, vals)))
