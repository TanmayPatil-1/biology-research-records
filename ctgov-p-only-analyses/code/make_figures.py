#!/usr/bin/env python3
"""Figure 1 from frozen results/summary.json. Requires matplotlib.

Alt text for the figure is in README.md next to the image; keep the two
in sync if values change. The permitted-route qualifier is printed on
the figure itself so it travels with screenshots.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
summary = json.load(open(os.path.join(ROOT, "results", "summary.json")))
h = summary["headline"]
sp = summary["sponsor_clean_broad_descriptive_only_not_a_quality_ranking"]

fig, axes = plt.subplots(1, 2, figsize=(10, 4.6))
fig.suptitle("P-value reported with no estimate and no CI in the row\n"
             "(permitted route for ACT required analyses, 42 CFR 11.48;\nnot evidence of non-compliance)",
             fontsize=11)

labels = ["All p-bearing\nrows", "Clean-broad", "Clean-strict",
          "Primary\noutcomes"]
keys = ["p_only_all_p_bearing", "p_only_clean_broad",
        "p_only_clean_strict", "p_only_primary"]
vals = [h[k]["percent"] for k in keys]
errs = [[h[k]["percent"] - h[k]["wilson95"][0] for k in keys],
        [h[k]["wilson95"][1] - h[k]["percent"] for k in keys]]
ax = axes[0]
bars = ax.bar(labels, vals, color="#2c6fbb", edgecolor="black", linewidth=0.6)
ax.errorbar(range(len(vals)), vals, yerr=errs, fmt="none",
            ecolor="black", capsize=4, linewidth=1)
for bar, v in zip(bars, vals):
    ax.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v:.2f}%",
            ha="center", fontsize=10)
ax.set_ylabel("Share of p-bearing rows (%)")
ax.set_ylim(0, 52)
ax.set_title("Overall and clean subsets", fontsize=11)
ax.tick_params(labelsize=9)

ax = axes[1]
cats = ["OTHER\nraw", "OTHER\nstandardized",
        "INDUSTRY\nraw", "INDUSTRY\nstandardized"]
svals = [sp["OTHER"]["percent"],
         sp["standardized_phase_status_size_percent"]["OTHER"],
         sp["INDUSTRY"]["percent"],
         sp["standardized_phase_status_size_percent"]["INDUSTRY"]]
colors = ["#c0504d", "#e2a19e", "#2c6fbb", "#8fb8dd"]
bars = ax.bar(cats, svals, color=colors, edgecolor="black", linewidth=0.6)
for bar, v in zip(bars, svals):
    ax.text(bar.get_x() + bar.get_width() / 2, v + 1.2, f"{v:.2f}%",
            ha="center", fontsize=10)
ax.set_ylabel("Clean-broad p-only share (%)")
ax.set_ylim(0, 66)
ax.set_title("By sponsor class (descriptive only,\nnot a quality ranking)",
             fontsize=11)
ax.tick_params(labelsize=9)

fig.tight_layout(rect=[0, 0, 1, 0.90])
out = os.path.join(ROOT, "figures", "fig1-p-only-rates.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
