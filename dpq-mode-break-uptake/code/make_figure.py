"""Figure 1 from results/dpq-mode-break-uptake_results.csv (aggregates only).

Panel A: PHQ>=10 prevalence by cycle, with the CAPI -> ACASI mode break
marked. Panel B: uptake-census coding counts (manual census, 16 items).
Direct labels, large type, colourblind-safe palette; every value is also
in the README tables and the results CSVs.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(ROOT, "results", "dpq-mode-break-uptake_results.csv"))
OUT = os.path.join(ROOT, "figures", "fig1_dpq-mode-break-uptake.png")

CYCLES = ["2015-16", "2017-18", "2017-Mar2020", "2021-23"]
LABELS = ["2015–16", "2017–18", "2017–Mar 2020", "Aug 2021–Aug 2023"]
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "#666666"

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6),
                               gridspec_kw={"width_ratios": [1.55, 1]})
fig.suptitle("NHANES depression screening (PHQ-9) across the 2021 mode change\n"
             "Preliminary — not peer-reviewed", fontsize=13, fontweight="bold")

for estimand, colour, marker in [("PHQ>=10 age18+", BLUE, "o"),
                                 ("PHQ>=10 age20-39", ORANGE, "s")]:
    sub = df[df.estimand == estimand].set_index("cycle").loc[CYCLES]
    ax1.errorbar(range(4), sub.estimate_pct, yerr=sub.se_pct, color=colour,
                 marker=marker, ms=7, lw=2, capsize=4,
                 label="Age 18+" if "18+" in estimand else "Age 20–39")
    for x, y in enumerate(sub.estimate_pct):
        ax1.annotate(f"{y:.1f}%", (x, y), textcoords="offset points",
                     xytext=(0, 12 if colour == ORANGE else -18), ha="center", fontsize=10, color=colour)
ax1.axvspan(2.5, 3.45, color="#F0E442", alpha=0.35, zorder=0)
ax1.axvline(2.5, color=GREY, ls="--", lw=1.2)
ax1.text(1.25, 18.6, "Interviewer asks\n(CAPI)", ha="center", fontsize=10)
ax1.text(3.0, 18.6, "Private computer\n(ACASI)", ha="center", fontsize=10)
ax1.set_xticks(range(4), LABELS, fontsize=9.5)
ax1.set_ylabel("PHQ-9 score ≥ 10 (% of adults, weighted)", fontsize=10.5)
ax1.set_ylim(0, 21)
ax1.set_title("A. Screen-positive share by cycle\n(whiskers = standard errors)", fontsize=11)
ax1.legend(frameon=False, fontsize=10, loc="upper left")
ax1.spines[["top", "right"]].set_visible(False)

cats = ["Trended across break,\nmode never mentioned\n(naive-unstated)",
        "Mentioned mode,\nno adjustment\n(acknowledged-only)",
        "Adjusted / harmonised\nfor mode",
        "Abstract only —\nnot yet classifiable\n(unstated-provisional)"]
counts = [9, 3, 0, 4]
colours = [ORANGE, BLUE, "#009E73", "#999999"]
bars = ax2.barh(cats[::-1], counts[::-1], color=colours[::-1], height=0.62)
for bar, n in zip(bars, counts[::-1]):
    ax2.text(n + 0.25, bar.get_y() + bar.get_height() / 2, f"{n} of 16",
             va="center", fontsize=11, fontweight="bold")
ax2.set_xlim(0, 11.5)
ax2.set_xlabel("Papers / reports in census (16 codable)", fontsize=10.5)
ax2.set_title("B. How 16 items trending across\nthe break handled the mode change", fontsize=11)
ax2.tick_params(axis="y", labelsize=9.5)
ax2.spines[["top", "right"]].set_visible(False)

fig.tight_layout(rect=[0, 0, 1, 0.9])
os.makedirs(os.path.dirname(OUT), exist_ok=True)
fig.savefig(OUT, dpi=200, bbox_inches="tight")
print("wrote", OUT)
