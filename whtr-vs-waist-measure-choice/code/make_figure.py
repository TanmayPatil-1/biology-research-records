#!/usr/bin/env python3
"""Figure 1 from results/results.json (aggregate only)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
r = json.load(open(os.path.join(PKG, "results", "results.json")))
band = {x["group"]: x for x in r["table2_band_discordance_pooled"]}
met = {x["group"]: x for x in r["table3_metabolic_pooled"]}

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
# Panel A: WHtR+ vs waist+ in deciding band, by sex
ax = axes[0]
groups = ["Men", "Women", "All in band"]
x = np.arange(len(groups)); w = 0.36
for i, (var, lab, col) in enumerate([("whtr_pos", "Waist-to-height ≥ 0.5", "#1f6f8b"),
                                     ("wc_pos", "Waist circumference cutoff", "#c96a2c")]):
    est = [band[g][var]["est"] for g in groups]
    lo = [band[g][var]["est"] - band[g][var]["lo"] for g in groups]
    hi = [band[g][var]["hi"] - band[g][var]["est"] for g in groups]
    ax.bar(x + (i - 0.5) * w, est, w, label=lab, color=col,
           yerr=[lo, hi], capsize=3, error_kw=dict(lw=1))
    for xi, e in zip(x + (i - 0.5) * w, est):
        ax.text(xi, e + 2.5, f"{e:.1f}%", ha="center", fontsize=8)
ax.set_xticks(x, ["Men\nin band", "Women\nin band", "All\nin band"])
ax.set_ylabel("% positive in deciding BMI band")
ax.set_ylim(0, 112); ax.set_title("A. The two sanctioned measures disagree,\nespecially in men", fontsize=10)
ax.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.16)); ax.spines[["top", "right"]].set_visible(False)

# Panel B: metabolic burden by subgroup
ax = axes[1]
order = ["Band, neither positive", "Band, WHtR-only", "Band, both positive",
         "BMI-obese (above band)"]
labels = ["Band:\nneither", "Band:\nWHtR-only", "Band:\nboth", "BMI-obese"]
x = np.arange(len(order)); w = 0.36
for i, (var, lab, col) in enumerate([("htn_meas_130_80", "Measured BP ≥130/80", "#4a7c59"),
                                     ("a1c_ge_5_7", "HbA1c ≥5.7%", "#7c4a6e")]):
    est = [met[g][var]["est"] for g in order]
    lo = [met[g][var]["est"] - met[g][var]["lo"] for g in order]
    hi = [met[g][var]["hi"] - met[g][var]["est"] for g in order]
    ax.bar(x + (i - 0.5) * w, est, w, label=lab, color=col,
           yerr=[lo, hi], capsize=3, error_kw=dict(lw=1))
ax.set_xticks(x, labels, fontsize=8)
ax.set_ylabel("% with marker (pooled, unadjusted for age)")
ax.set_ylim(0, 62); ax.set_title("B. WHtR-only group carries real\nmetabolic burden", fontsize=10)
ax.legend(fontsize=8, frameon=False); ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
os.makedirs(os.path.join(PKG, "figures"), exist_ok=True)
fig.savefig(os.path.join(PKG, "figures", "fig1_whtr_vs_waist.png"), dpi=200)
print("wrote figures/fig1_whtr_vs_waist.png")
