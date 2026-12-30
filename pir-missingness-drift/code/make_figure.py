"""Figure 1 from committed aggregates only (results/by_cycle.csv)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(BASE, "results", "by_cycle.csv"))))
trend = [r for r in rows if r["cycle"] != "2017-Mar2020"]
over = [r for r in rows if r["cycle"] == "2017-Mar2020"][0]
x = list(range(len(trend)))
y = [float(r["miss_adult_int_pct"]) for r in trend]
se = [float(r["miss_adult_int_se"]) for r in trend]
fig, ax = plt.subplots(figsize=(8.5, 4.6))
ax.errorbar(x, y, yerr=se, marker="o", linestyle="-", color="#1f4e79",
            ecolor="#1f4e79", capsize=3, linewidth=2, markersize=6,
            label="2-year cycles (2017-18 then 2021-23)")
ax.errorbar([x[-2] + 0.45], [float(over["miss_adult_int_pct"])],
            yerr=[float(over["miss_adult_int_se"])], marker="D",
            markerfacecolor="white", linestyle="none", color="#7a3b00",
            ecolor="#7a3b00", capsize=3, markersize=7,
            label="2017-Mar 2020 prepandemic (overlaps; reference only)")
for i, r in enumerate(trend):
    if r["cycle"] in ("1999-00", "2005-06", "2021-23"):
        ax.annotate(f"{y[i]:.2f}%", (x[i], y[i]), textcoords="offset points",
                    xytext=(0, 10), ha="center", fontsize=10, fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels([r["cycle"] for r in trend], rotation=35, ha="right", fontsize=9)
ax.set_ylabel("Adults 20+ with missing PIR (%)", fontsize=11)
ax.set_xlabel("NHANES cycle", fontsize=11)
ax.set_title("Preliminary: missing PIR, NHANES adults 20+ (interview-weighted, SE bars)\n"
             "3.93% in 2005-06 trough to 17.87% in 2021-23", fontsize=12)
ax.set_ylim(0, 21); ax.grid(axis="y", alpha=0.3); ax.legend(fontsize=9, loc="upper left")
fig.tight_layout()
out = os.path.join(BASE, "figures", "fig1_pir-missingness.png")
fig.savefig(out, dpi=200); print("wrote", out)
