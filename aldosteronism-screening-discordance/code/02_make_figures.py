"""Figure from results/results.csv only. Preliminary record."""
import os, sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = pd.read_csv(os.path.join(PKG, "results", "results.csv"))
sub = res[(res.estimand == "endocrine_only_discordant_share") &
          (res.variant.isin(["combo_classes", "osa_freq", "osa_occ"]))]
labels = {"htn130": "HTN ≥130/80\nor diagnosed/medicated",
          "htn140": "HTN ≥140/90\nor diagnosed/medicated",
          "htndiag": "Diagnosed\nonly"}
variants = [("combo_classes", "Observable Class 1 + 2b\n(combo pills split)"),
            ("osa_freq", "+ witnessed apnea\n5+ nights/wk as Class 1"),
            ("osa_occ", "+ witnessed apnea\n3+ nights/wk as Class 1")]
fig, ax = plt.subplots(figsize=(9, 5.2))
x = range(3)
for i, (v, lab) in enumerate(variants):
    s = sub[sub.variant == v].set_index("htn_def").loc[list(labels)]
    pos = [j + (i - 1) * 0.26 for j in x]
    ax.bar(pos, 100 * s.estimate, width=0.24, label=lab)
    ax.errorbar(pos, 100 * s.estimate,
                yerr=[100 * (s.estimate - s.ci_lo), 100 * (s.ci_hi - s.estimate)],
                fmt="none", ecolor="black", capsize=3, linewidth=1)
    for p, e in zip(pos, 100 * s.estimate):
        ax.text(p, e + 1.2, f"{e:.1f}%", ha="center", fontsize=9)
ax.axhline(35, color="red", linestyle="--", linewidth=1)
ax.text(2.45, 36, "pre-stated kill line 35%", color="red", fontsize=9, ha="right")
ax.set_xticks(list(x)); ax.set_xticklabels(list(labels.values()))
ax.set_ylabel("Endocrine-only discordant share of hypertensive adults (%)")
ax.set_ylim(0, 80)
ax.set_title("Primary aldosteronism screening-gate discordance (Preliminary):\n"
             "Endocrine Society 2025 screen-all vs AHA/ACC 2025 targeted gates,\n"
             "NHANES 2017–Mar 2020; OSA not directly measured (symptom proxy shown)",
             fontsize=11)
ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3)
fig.tight_layout()
out = os.path.join(PKG, "figures", "fig1_discordance.png")
fig.savefig(out, dpi=200)
print("wrote", out)
