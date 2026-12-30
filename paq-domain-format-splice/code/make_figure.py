"""Figure 1 from results/results.csv (aggregate values only)."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(ROOT, "results", "results.csv"))

def meet(cycle, construct):
    row = df[(df.cycle == cycle) & (df.construct == construct)
             & (df.weights == "WTINT2YR") & (df.age_min == 18)]
    return float(row.meet_ge150_pct.iloc[0])

labels = ["2017-18\nall domains\n(work+transport\n+leisure)",
          "2017-18\nleisure only",
          "2021-23\nleisure only\n(new format)"]
values = [meet("2017-18", "all-domain GPAQ"),
          meet("2017-18", "leisure-only GPAQ"),
          meet("2021-23", "leisure-only new format")]
colors = ["#D55E00", "#0072B2", "#009E73"]  # Okabe-Ito, colourblind-safe
hatches = ["///", "", "..."]

fig, ax = plt.subplots(figsize=(9, 5.2))
bars = ax.bar(labels, values, color=colors, edgecolor="black")
for bar, hatch, v in zip(bars, hatches, values):
    bar.set_hatch(hatch)
    ax.text(bar.get_x() + bar.get_width() / 2, v + 1.5, f"{v:.2f}%",
            ha="center", fontsize=12, fontweight="bold")
ax.set_ylim(0, 80)
ax.set_ylabel("Adults meeting >=150 moderate-equivalent min/week (%)", fontsize=11)
ax.set_title("Same survey, different question: the trend sign depends on the construct\n"
             "NHANES adults >=18, interview-weighted", fontsize=12)
ax.tick_params(labelsize=11)
ax.annotate("naive splice:\n-12.64 pp", xy=(2, values[2]), xytext=(1.35, 72),
            fontsize=11, arrowprops=dict(arrowstyle="->"))
ax.annotate("leisure-only both eras\n(format changed too): +16.64 pp",
            xy=(2, values[2]), xytext=(0.62, 44), fontsize=11, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.9),
            arrowprops=dict(arrowstyle="->"))
fig.tight_layout()
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
fig.savefig(os.path.join(ROOT, "figures", "figure1_paq_splice.png"), dpi=200)
fig.savefig(os.path.join(ROOT, "figures", "figure1_paq_splice.pdf"))
print("figure written:", values)
