#!/usr/bin/env python3
"""Figure 1 from results/figure_data.csv (aggregate counts only)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(PKG, "results", "figure_data.csv"))))
fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)
for ax, bench in zip(axes, ["JAMA", "NEJM"]):
    r = [x for x in rows if x["benchmark"] == bench]
    pct = [float(x["pct"]) for x in r]
    err = [[p - float(x["wilson95_lo_pct"]) for p, x in zip(pct, r)],
           [float(x["wilson95_hi_pct"]) - p for p, x in zip(pct, r)]]
    ax.bar([x["letter"] for x in r], pct, yerr=err, capsize=3,
           color=["#b0b0b0"] * len(r))
    ax.axhline(float(r[0]["uniform_pct"]), color="black", ls="--", lw=1)
    for x, p in zip(r, pct):
        ax.text(x["letter"], p + 1.2, f"{p:.1f}%", ha="center", fontsize=8)
    ax.set_title(f"{bench} (n={r[0]['n']})", fontsize=10)
    ax.set_xlabel("Correct-answer letter")
axes[0].set_ylabel("% of items (Wilson 95% CI)")
axes[0].set_ylim(0, 48)
fig.suptitle("Correct-answer position: JAMA skewed to C, NEJM balanced\n"
             "(dashed = uniform; Preliminary)", fontsize=10)
fig.tight_layout()
os.makedirs(os.path.join(PKG, "figures"), exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(PKG, "figures",
                             f"fig1_answer_position_300dpi.{ext}"), dpi=300)
print("figure written")
