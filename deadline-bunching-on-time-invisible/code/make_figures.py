#!/usr/bin/env python3
"""Figure from results/summary.json day counts only (no trial-level data)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = json.load(open(os.path.join(ROOT, "results", "summary.json")))
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
for ax, key, title in [(axes[0], "discovery", "Discovery: PCD 2018-2023 (n=13,287)"),
                       (axes[1], "heldout_primary", "Held-out: PCD 2024 (n=2,049)")]:
    v = res[key]
    for cls, color in [("INDUSTRY", "#b03a2e"), ("OTHER", "#2e6da4")]:
        counts = v[cls]["submit_lag_day_counts_270_400"]
        n = v["n_industry"] if cls == "INDUSTRY" else v["n_other"]
        days = list(range(300, 401))
        # 7-day rolling mean, % of class trials per day
        vals = [100 * counts[str(d)] / n for d in range(270, 401)]
        roll = [sum(vals[i - 3:i + 4]) / 7 for i in range(30, 131)]
        ax.plot(days, roll, label=cls.title(), color=color, lw=1.8)
    ax.axvline(365, color="gray", ls="--", lw=1)
    ax.axvspan(331, 365, color="gray", alpha=0.08)
    ax.set_title(title, fontsize=10); ax.set_xlabel("Days from primary completion to first results submission")
    ax.set_xlim(300, 400)
axes[0].set_ylabel("% of trials submitting per day\n(7-day rolling mean)")
axes[0].legend(frameon=False)
fig.tight_layout()
fig.savefig(os.path.join(ROOT, "figures", "fig1_submit_lag_bunching.png"), dpi=200)
print("wrote figures/fig1_submit_lag_bunching.png")
