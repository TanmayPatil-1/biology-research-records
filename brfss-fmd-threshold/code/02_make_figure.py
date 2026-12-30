#!/usr/bin/env python3
"""Figure 1 from aggregate results only (no microdata).
Panel A: weighted % reporting each day count 11-30, pooled BRFSS 2022-2024.
Panel B: disparity ratios at >=6 / >=14 / =30 days, pooled 2022-2024 (crude).
Reads results/day_distribution_2022_2024.csv and results/disparity_ratios.csv.
Requires matplotlib (see requirements.txt)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

days, pct = [], []
with open(os.path.join(ROOT, "results", "day_distribution_2022_2024.csv")) as f:
    for row in csv.DictReader(f):
        if 11 <= int(row["days"]) <= 30:
            days.append(int(row["days"])); pct.append(float(row["weighted_pct"]))

series = {}
with open(os.path.join(ROOT, "results", "disparity_ratios.csv")) as f:
    for row in csv.DictReader(f):
        if row["kind"] == "crude":
            series[row["group"]] = [float(row["ratio_ge6"]), float(row["ratio_ge14"]),
                                    float(row["ratio_eq30"])]
labels = {
    "income_lt15k_vs_200kplus_INCOMG1_1v7": "Income under 15k USD vs 200k+ USD (swing 2.21x)",
    "education_ltHS_vs_college_EDUCAG_1v4": "Education <HS vs college grad (1.80x)",
    "age_18_24_vs_65plus_AGE_G_1v6": "Age 18-24 vs 65+ (0.61x)",
    "female_vs_male_SEX_2v1": "Female vs male (0.95x)",
}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2),
                               gridspec_kw={"width_ratios": [1.25, 1]})
colors = ["#c0392b" if d == 14 else "#2471a3" if d in (15, 20, 30) else "#aeb6bf"
          for d in days]
ax1.bar(days, pct, color=colors)
for d, p in zip(days, pct):
    if d in (14, 15, 20, 30):
        ax1.annotate(f"{d}d\n{p:.2f}%", (d, p), ha="center", va="bottom", fontsize=8)
ax1.set_xlabel("Mentally unhealthy days in past 30 (MENTHLTH), 11-30 shown")
ax1.set_ylabel("Weighted % of adults")
ax1.set_title("A. The 14-day cutoff sits in a valley;\n83.1% of FMD is on {15, 20, 30}", fontsize=10)
ax1.set_xticks(days); ax1.tick_params(axis="x", labelsize=7)
ax1.set_ylim(0, max(pct) * 1.22)

x = [0, 1, 2]
for g, vals in series.items():
    ax2.plot(x, vals, marker="o", label=labels.get(g, g))
    for xi, v in zip(x, vals):
        ax2.annotate(f"{v:.2f}", (xi, v), textcoords="offset points",
                     xytext=(0, 6), ha="center", fontsize=7, zorder=6)
ax2.set_yscale("log"); ax2.set_xticks(x)
ax2.set_xticklabels(["\u22656 days", "\u226514 days (FMD)", "=30 days"])
ax2.set_yticks([1, 1.5, 2, 3, 4, 5, 6])
ax2.set_yticklabels(["1", "1.5", "2", "3", "4", "5", "6"])
ax2.set_ylabel("Prevalence ratio (log scale)")
ax2.set_title("B. Threshold choice moves disparity ratios\nin opposite directions by grouping", fontsize=10)
ax2.legend(fontsize=7.5, framealpha=0.85, loc="upper left"); ax2.grid(True, which="both", alpha=0.25)

fig.suptitle("Preliminary — BRFSS 2022-2024 pooled (n=1,286,331), design-weighted. "
             "Heaping is prior art; =30 may be real daily distress.", fontsize=9)
fig.tight_layout(rect=[0, 0, 1, 0.93])
out = os.path.join(ROOT, "figures", "fig1-fmd-threshold.png")
fig.savefig(out, dpi=200)
print("wrote", out)
