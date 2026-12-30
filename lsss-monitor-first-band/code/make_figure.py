#!/usr/bin/env python3
"""Figure 1: stacked bars by hypertension denominator, from results/aggregates.csv.
Usage: python3 code/make_figure.py [package-root]"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))
agg = pd.read_csv(os.path.join(root, "results", "aggregates.csv"))

panels = [
    ("combined130_creatinine_base", "Combined hypertension\n114.71M (diagnosed/medicated\nor exam BP ≥130/80)"),
    ("diag_med_creatinine_base", "Diagnosed/medicated only\n73.93M"),
    ("exam_only_undiagnosed", "Exam-only, undiagnosed\n40.78M"),
]
def pct(panel, rung):
    return float(agg[(agg.panel == panel) & (agg.rung == rung)].iloc[0]["pct"])

labels = [p[1] for p in panels]
resid = [pct(p, "residual_L3_no_ACEi_ARB") for p, _ in panels]
band = [pct(p, "monitor_band_ACEi_ARB_within_L3") for p, _ in panels]
fail = [round(100 - r - b, 2) for r, b in zip(resid, band)]

fig, ax = plt.subplots(figsize=(8.5, 4.6))
x = range(len(panels))
b1 = ax.bar(x, resid, color="#4C78A8",
            label="Pass narrow exclusions, no ACEi/ARB")
b2 = ax.bar(x, band, bottom=resid, color="#F58518",
            label="Monitor-first band (pass narrow exclusions, on ACEi/ARB)")
b3 = ax.bar(x, fail, bottom=[r + b for r, b in zip(resid, band)],
            color="#BAB0AC", label="Fail narrow exclusions (kidney / K>5.0 /\nK-sparing diuretic / K supplement)")
for bars in (b1, b2, b3):
    for bar in bars:
        h = bar.get_height()
        if h >= 2:
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_y() + h / 2, f"{h:.1f}%",
                    ha="center", va="center", fontsize=10, color="white",
                    fontweight="bold")
ax.set_xticks(list(x)); ax.set_xticklabels(labels, fontsize=9)
ax.set_ylabel("% of denominator (survey-weighted)")
ax.set_ylim(0, 100)
ax.set_title("Salt-substitute monitor-first band by hypertension denominator\n"
             "NHANES 2017–Mar 2020, non-pregnant adults ≥18 with creatinine measured;\n"
             "millions are floors over that measured population. Monitor ≠ exclude.",
             fontsize=10)
ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=1)
fig.tight_layout()
out = os.path.join(root, "figures", "fig1_monitor_band.png")
fig.savefig(out, dpi=200, bbox_inches="tight")
print("wrote", out)
