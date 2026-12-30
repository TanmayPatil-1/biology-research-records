#!/usr/bin/env python3
"""Figure from results/summary.json only. Run: python3 code/make_figures.py"""
import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = pathlib.Path(__file__).resolve().parent.parent
s = json.loads((ROOT / "results" / "summary.json").read_text())
A = s["A_census_randomized_single_group"]
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
# Left: census composition by era
eras = list(A["by_era"].keys())
multi = [A["by_era"][e]["multi_arm"]["pct"] for e in eras]
comp = [A["by_era"][e]["multi_with_comparator"]["pct"] for e in eras]
x = range(len(eras))
axes[0].bar([i - 0.2 for i in x], multi, 0.4, label="≥2 arms listed")
axes[0].bar([i + 0.2 for i in x], comp, 0.4, label="≥2 arms incl. comparator")
for i, (m, c) in enumerate(zip(multi, comp)):
    axes[0].text(i - 0.2, m + 1.5, f"{m:.1f}%", ha="center", fontsize=8)
    # stagger the comparator label when the two bars are near-equal (2028+ n=1)
    axes[0].text(i + 0.2, c + (6 if abs(m - c) < 3 else 1.5), f"{c:.1f}%", ha="center", fontsize=8)
axes[0].set_xticks(list(x))
axes[0].set_xticklabels([f"{e}\n(n={A['by_era'][e]['n']:,})" for e in eras], fontsize=8)
axes[0].set_ylim(0, 112); axes[0].set_ylabel("% of Randomized+SingleGroup records")
axes[0].set_title("Census (n=8,281), by start-date era", fontsize=10)
axes[0].legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2)
# Right: filter contamination samples
labels = ["C: SingleGroup\nfilter (multi-arm)", "B: Randomized+Double\nfilter (1-arm)", "D: Allocation NA\ncontrol (multi-arm)"]
vals = [s["C_sample_single_group_all_alloc"]["multi_arm"]["pct"],
        s["B_sample_randomized_double"]["one_arm"]["pct"],
        s["D_sample_allocation_na"]["multi_arm"]["pct"]]
axes[1].bar(labels, vals, color=["#c0392b", "#7f8c8d", "#2471a3"])
for i, v in enumerate(vals):
    axes[1].text(i, v + 0.3, f"{v:.1f}%", ha="center", fontsize=9)
axes[1].set_ylim(0, 12); axes[1].set_ylabel("% of sample (n=1,000 each)")
axes[1].set_title("Filter samples (first 250/era, not random)", fontsize=10)
axes[1].tick_params(axis="x", labelsize=8)
fig.suptitle("ClinicalTrials.gov design fields vs the record's own arm list (2026-12-29)", fontsize=11)
fig.tight_layout()
(ROOT / "figures").mkdir(exist_ok=True)
fig.savefig(ROOT / "figures" / "fig1_design_field_census.png", dpi=200, bbox_inches="tight")
print("wrote figures/fig1_design_field_census.png")
