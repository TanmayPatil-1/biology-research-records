"""Regenerate README figures from the committed results tables.

Reads results/table2_discrimination.csv, results/table3_band_yield.csv and
results/table7_ada_prioritized.csv; writes figures/*.png. No raw data needed.
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.join(os.path.dirname(__file__), "..")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)


def rows(name):
    with open(os.path.join(ROOT, "results", name), newline="") as f:
        return list(csv.DictReader(f))


# Figure 1: observed LSM >= 8 prevalence by FIB-4 band, prediabetes vs T2D.
band = {(r["arm"], r["band"]): float(r["obs_lsm8_w"]) * 100
        for r in rows("table3_band_yield.csv")}
bands = ["<1.30", "1.30-2.67", ">2.67"]
labels = ["<1.30\n(rule-out)", "1.30–2.67\n(intermediate)", ">2.67\n(rule-in)"]
x = range(len(bands))
fig, ax = plt.subplots(figsize=(7, 4.2))
for i, (arm, color) in enumerate([("Prediabetes", "#b03a2e"), ("T2D", "#2471a3")]):
    vals = [band[(arm, b)] for b in bands]
    bars = ax.bar([j + (i - 0.5) * 0.38 for j in x], vals, width=0.38,
                  label=arm, color=color)
    for bar, v in zip(bars, vals):
        ax.annotate(f"{v:.1f}%", (bar.get_x() + bar.get_width() / 2, v),
                    ha="center", va="bottom", fontsize=9)
ax.set_xticks(list(x), labels)
ax.set_ylabel("Observed LSM ≥ 8 kPa prevalence (%)")
ax.set_xlabel("FIB-4 band")
ax.set_title("FIB-4 bands vs LSM (surrogate, not biopsy; NHANES 2017–Mar 2020)")
ax.set_ylim(0, 58)
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig1_band_yield.png"), dpi=200)
plt.close(fig)

# Figure 2: discrimination (AUC) in prediabetes, LSM >= 8 kPa.
disc = {(r["arm"], r["outcome"], r["score"]): r
        for r in rows("table2_discrimination.csv")}
ada = {r["group"]: r for r in rows("table7_ada_prioritized.csv")}["ada_prioritized"]
entries = [
    ("FIB-4, all prediabetes", disc[("Prediabetes", "LSM>=8", "FIB4")]),
    ("FIB-4, ADA-prioritized subgroup",
     {"auc_w": ada["FIB4_auc_w"], "auc_ci_lo": ada["auc_ci_lo"],
      "auc_ci_hi": ada["auc_ci_hi"]}),
    ("NFS, all prediabetes", disc[("Prediabetes", "LSM>=8", "NFS")]),
    ("SAFE (BMI capped at 40), all prediabetes",
     disc[("Prediabetes", "LSM>=8", "SAFE")]),
]
fig, ax = plt.subplots(figsize=(7, 3.6))
for i, (label, r) in enumerate(entries):
    auc, lo, hi = float(r["auc_w"]), float(r["auc_ci_lo"]), float(r["auc_ci_hi"])
    ax.errorbar(auc, i, xerr=[[auc - lo], [hi - auc]], fmt="o",
                color="#b03a2e" if "FIB-4" in label else "#2471a3",
                capsize=4)
    ax.annotate(f"{auc:.3f}", (hi + 0.012, i), va="center", fontsize=9)
ax.axvline(0.5, color="grey", linestyle="--", linewidth=1)
ax.set_yticks(range(len(entries)), [e[0] for e in entries])
ax.set_xlabel("AUC for LSM ≥ 8 kPa (95% CI)")
ax.set_title("Prediabetes AUC (LSM surrogate, not biopsy)")
ax.set_xlim(0.42, 0.80)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig2_auc.png"), dpi=200)
plt.close(fig)

print("wrote figures/fig1_band_yield.png and figures/fig2_auc.png")
