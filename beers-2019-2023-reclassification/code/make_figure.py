#!/usr/bin/env python3
"""Render figures/decomposition.png from results/results.json (definition ladder)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = json.load(open(os.path.join(BASE, "results/results.json")))["pooled"]
labels = ["Strictest\nunconditional", "Glipizide only\n(upper-bound proxy)",
          "Initiation-aware\nnewly flagged", "Naive prevalent-use\nnewly flagged",
          "Naive + prescribed-\naspirin scenario"]
vals = [0.0, p["excl_glipizide"]["pct"], p["newly_init"]["pct"],
        p["newly"]["pct"], p["newly_plus_asa"]["pct"]]
fig, ax = plt.subplots(figsize=(9, 4.2))
bars = ax.bar(labels, vals, color=["#888888", "#4C78A8", "#54A24B", "#E45756", "#B279A2"])
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.08, f"{v:.2f}pp", ha="center", fontsize=10)
ax.set_ylabel("Percentage points of adults 65+ newly flagged")
ax.set_ylim(0, max(vals) * 1.25)
ax.set_title("Beers 2019→2023 newly flagged: the definition ladder\n"
             "MEPS pooled 2021–2023, civilian non-institutionalized adults 65+")
fig.text(0.01, 0.01, "Preliminary, AI-assisted, not peer reviewed. Naive count is not a "
         "prescribing-quality finding; strictest unconditional delta is 0.00pp (see text).",
         fontsize=8)
fig.tight_layout(rect=[0, 0.06, 1, 1])
os.makedirs(os.path.join(BASE, "figures"), exist_ok=True)
fig.savefig(os.path.join(BASE, "figures/decomposition.png"), dpi=200)
print("Wrote figures/decomposition.png", vals)
