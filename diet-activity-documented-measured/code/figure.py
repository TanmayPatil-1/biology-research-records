"""Figure 1: documented vs measured risk-factor pool, NHANES 2021-23
complete-case adults. Reads results/aggregates.csv; writes a PNG.
Usage: python3 code/figure.py <aggregates_csv> <out_png>"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

agg = pd.read_csv(sys.argv[1]).set_index("quantity")
groups = [("All complete-case\nadults", "known", "measured"),
          ("Age 18-39", "known_18_39", "measured_18_39"),
          ("Age 40-64", "known_40_64", "measured_40_64"),
          ("Age 65+", "known_65_120", "measured_65_120")]
labels = [g[0] for g in groups]
known = [agg.loc[g[1], "pct"] for g in groups]
known_se = [agg.loc[g[1], "se_pp"] for g in groups]
band = [agg.loc[g[2], "pct"] - agg.loc[g[1], "pct"] for g in groups]

fig, ax = plt.subplots(figsize=(8, 4.6))
x = range(len(groups))
ax.bar(x, known, 0.58, label="Documented (told/medicated HTN or cholesterol)",
       color="#3b6ea5")
ax.bar(x, band, 0.58, bottom=known,
       label="Measured at exam but not documented (the band)", color="#e08a3c")
for i, g in enumerate(groups):
    ax.errorbar(i, agg.loc[g[2], "pct"], yerr=1.96 * agg.loc[g[2], "se_pp"],
                color="black", capsize=3, lw=1)
    ax.text(i, known[i] / 2, f"{known[i]:.1f}%", ha="center", va="center",
            color="white", fontsize=9)
    ax.text(i, known[i] + band[i] / 2, f"+{band[i]:.1f}pp", ha="center",
            va="center", fontsize=9)
    ax.text(i, agg.loc[g[2], "pct"] + 3.2, f"{agg.loc[g[2], 'pct']:.1f}%",
            ha="center", fontsize=9, fontweight="bold")
ax.set_xticks(list(x), labels)
ax.set_ylabel("% of complete-case adults in group")
ax.set_ylim(0, 112)
ax.set_title("USPSTF diet/activity risk-factor pool: documented vs measured\n"
             "NHANES 2021-23 complete-case adults (221.27M, n=5,496); "
             "whiskers = 95% CI on measured share", fontsize=10)
ax.legend(fontsize=8, loc="upper left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(sys.argv[2], dpi=200)
print("wrote", sys.argv[2])
