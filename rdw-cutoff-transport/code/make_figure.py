#!/usr/bin/env python3
"""Figure 1 from aggregate results tables only. PRELIMINARY - see README."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t1 = pd.read_csv(os.path.join(PKG, "results", "table1_rdw_cutoff.csv"))
t5 = pd.read_csv(os.path.join(PKG, "results",
                              "table5_rdw_distribution_by_cycle.csv"))

fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
cyc = t5[t5.cycle != "modern pooled"]
axes[0].bar(cyc.cycle, 100 * cyc.w_frac_gt_12p7, color="#4C72B0")
axes[0].axhline(12.7, color="none")
for x, (med, frac) in enumerate(zip(cyc.rdw_median, cyc.w_frac_gt_12p7)):
    axes[0].text(x, 100 * frac + 2, f"median {med:.1f}%",
                 ha="center", fontsize=8)
axes[0].set_ylim(0, 100)
axes[0].set_ylabel("Adults with RDW > 12.7% (weighted %)")
axes[0].set_title("A. The 12.7% flag rate by NHANES cycle", fontsize=10)

labels = ["Claimed\n(Chu et al.\n2025)", "Origin cycle\n2003-04\n(case vs control)",
          "Modern pooled\n2015-23\n(screening)"]
aucs = [0.86,
        float(t1[t1.label.str.startswith("A paper case-vs-control, origin 2003")].AUC.iloc[0]),
        float(t1[t1.label == "B screening, modern pooled 2015-23"].AUC.iloc[0])]
los = [0.86,
       float(t1[t1.label.str.startswith("A paper case-vs-control, origin 2003")].AUC_lo.iloc[0]),
       float(t1[t1.label == "B screening, modern pooled 2015-23"].AUC_lo.iloc[0])]
his = [0.86,
       float(t1[t1.label.str.startswith("A paper case-vs-control, origin 2003")].AUC_hi.iloc[0]),
       float(t1[t1.label == "B screening, modern pooled 2015-23"].AUC_hi.iloc[0])]
axes[1].bar(labels, aucs, color=["#C44E52", "#4C72B0", "#4C72B0"])
axes[1].errorbar(range(1, 3), aucs[1:],
                 yerr=[[a - l for a, l in zip(aucs[1:], los[1:])],
                       [h - a for a, h in zip(aucs[1:], his[1:])]],
                 fmt="none", ecolor="black", capsize=4)
axes[1].axhline(0.5, color="gray", linestyle="--", linewidth=1)
axes[1].set_ylim(0.4, 0.95)
axes[1].set_ylabel("AUC for early kidney injury")
axes[1].set_title("B. Claimed vs recomputed discrimination", fontsize=10)
for ax in axes:
    ax.tick_params(labelsize=8)
fig.tight_layout()
out = os.path.join(PKG, "results", "figure1_rdw_transport.png")
fig.savefig(out, dpi=200)
print("wrote", out)
