#!/usr/bin/env python3
"""Figure 1 from committed results/results.json (no raw data needed)."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parent.parent
d = json.load(open(ROOT / "results" / "results.json"))["nutrient_shares_2021_23"]
rows = [("Selenium", "selenium_mcg"), ("Iron", "iron_mg"), ("Zinc", "zinc_mg"),
        ("Folate (DFE)", "folate_DFE_mcg"), ("Iodine", "iodine_mcg"),
        ("Vitamin B6 (wide CI)", "B6_mg")]
labels, est, lo, hi = [], [], [], []
for label, key in reversed(rows):
    v = d[key]["share_assigned_meandaily"]
    labels.append(label); est.append(v["est"]); lo.append(v["est"] - v["lo"]); hi.append(v["hi"] - v["est"])
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.barh(labels, est, color="#4C72B0", height=0.55)
ax.errorbar(est, labels, xerr=[lo, hi], fmt="none", ecolor="black", capsize=3, linewidth=1)
for i, v in enumerate(est):
    ax.text(v + hi[i] + 0.4, i, f"{v:.1f}%", va="center", fontsize=10)
ax.set_xlim(0, max(e + h for e, h in zip(est, hi)) * 1.18)
ax.set_xlabel("Assigned-label share of mean-daily supplement nutrient intake, % (95% CI)")
ax.set_title("Preliminary: assigned labels carry about one-sixth to one-fifth\nof supplement nutrient intake (NHANES 2021–23, survey-weighted)", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = ROOT / "figures" / "assigned-labels.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
