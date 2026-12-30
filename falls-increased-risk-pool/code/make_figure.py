#!/usr/bin/env python3
"""Figure 1 from results/summary.json (2023 complete-case pools)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
summary = json.load(open(os.path.join(HERE, "..", "results", "summary.json")))
pools = summary["years"]["2023"]["pools"]
rows = [
    ("injurious", "Injurious fall ≥1\n(severity stratum)", "#9aa5b1"),
    ("recurrent", "Recurrent falls ≥2\n(severity stratum)", "#9aa5b1"),
    ("high_recurrent_or_injurious", "Recurrent or injurious\n(partial World-high proxy)", "#9aa5b1"),
    ("any_fall", "Any fall ≥1\n(history-only)", "#2b6cb0"),
    ("union_fall_or_diffwalk", "Any fall or serious difficulty\nwalking/climbing (history-or-mobility)", "#2b6cb0"),
]
fig, ax = plt.subplots(figsize=(9, 4.8))
for i, (key, label, color) in enumerate(rows):
    d = pools[key]; pct, lo, hi, people = d["pct"], d["ci95_lo"], d["ci95_hi"], d["weighted_people_m"]
    ax.barh(i, pct, color=color, height=0.58)
    ax.errorbar(pct, i, xerr=[[pct - lo], [hi - pct]], color="black",
                capsize=3, linewidth=1)
    ax.text(hi + 0.7, i, f"{pct:.2f}%  ({people:.2f}M)", va="center", fontsize=9)
ax.set_yticks(range(len(rows)), [r[1] for r in rows], fontsize=9)
ax.set_xlabel("% of complete-case respondents aged ≥65 (95% CI whiskers)")
ax.set_title("Falls “increased risk” pools, BRFSS 2023 (Preliminary)\n"
             "48 states + DC + territories; Kentucky/Pennsylvania absent", fontsize=11)
ax.set_xlim(0, 52)
ax.invert_yaxis()
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = os.path.join(HERE, "..", "figures", "fig1_falls_increased_risk_pool.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
