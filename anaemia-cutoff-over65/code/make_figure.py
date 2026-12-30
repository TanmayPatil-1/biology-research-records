#!/usr/bin/env python3
"""Figure 1 (replication reframed): age-graded healthy-reference Hb 5th centile,
per-cycle heterogeneity, and exclusion-definition sensitivity.

Reads only the aggregate tables in ../results/ (no raw data).
PRELIMINARY — see ../README.md. Panel A points are duration-pooled with the
2021-23 phlebotomy weight (table 8, primary scheme) with Rao-Wu 90% CIs
(B=2000, full design); Woodruff CIs in table 8 are wider at 66-70 men.
Panels B/C show the
heterogeneity and exclusion sensitivity that downgraded the pooled headline.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t6 = pd.read_csv(os.path.join(REPO, "results", "table6_age_bands_mcv_variant.csv"))
t8 = pd.read_csv(os.path.join(REPO, "results", "table8_age_bands_design_cis.csv"))
t4 = pd.read_csv(os.path.join(REPO, "results", "table4_per_cycle_heterogeneity.csv"))
t7 = pd.read_csv(os.path.join(REPO, "results", "table7_exclusion_sensitivity_66_80.csv"))

COLORS = {"men": "#1f6f8b", "women": "#b55242"}
CUTOFFS = {"men": 130, "women": 120}

fig, axes = plt.subplots(1, 3, figsize=(13, 4.4), sharey=True)

# Panel A: age-graded p5 (reframed headline)
ax = axes[0]
bands = ["66-70", "71-75", "76-80"]
for sex in ["men", "women"]:
    sub = t6[t6["sex"] == sex].set_index("age_band").loc[bands]
    prim = t8[(t8["sex"] == sex) &
              (t8["weight_scheme"] == "duration_pooled_2021_23_phlebotomy_primary")
              ].set_index("age_band").loc[bands]
    x = range(len(bands))
    y = prim["p5_g_L"].to_numpy()
    ax.errorbar(x, y, yerr=[y - prim["rao_wu_ci90_lo_g_L"].to_numpy(),
                            prim["rao_wu_ci90_hi_g_L"].to_numpy() - y],
                fmt="o-", color=COLORS[sex], capsize=4,
                label=f"{sex} (n={int(sub['n_healthy'].sum())})")
    ax.plot(x, sub["p5_raw_pooled_mec_g_L"], "x", color=COLORS[sex], alpha=0.55,
            markersize=7, linestyle="none")
    ax.axhline(CUTOFFS[sex], color=COLORS[sex], linestyle="--", linewidth=1)
    ax.text(2.45, CUTOFFS[sex] + 0.4, f"WHO {CUTOFFS[sex]} ({sex})",
            color=COLORS[sex], fontsize=8, ha="right")
ax.set_xticks(range(len(bands)))
ax.set_xticklabels(["66-70", "71-75", "76-80*"])
ax.set_title("A. Age-graded p5, pooled 2015-2023\nduration-pooled + phlebotomy wt, Rao-Wu 90% CI\n(x = raw-pooled sensitivity)", fontsize=10)
ax.set_ylabel("Healthy-reference Hb 5th centile (g/L)")
ax.legend(fontsize=8, frameon=False)

# Panel B: per-cycle heterogeneity (MCV variant, 66-80)
ax = axes[1]
cycles = ["2015-16", "2017-Mar2020", "2021-23"]
d = t4[t4["variant"] == "pooled_exclusions_mcv_ge_80"]
for sex in ["men", "women"]:
    sub = d[d["sex"] == sex].set_index("cycle").loc[cycles]
    x = [i + (0.12 if sex == "women" else -0.12) for i in range(len(cycles))]
    y = sub["hb_p5_g_L"].to_numpy()
    ax.errorbar(x, y, yerr=[y - sub["ci90_lo_g_L"].to_numpy(),
                            sub["ci90_hi_g_L"].to_numpy() - y],
                fmt="o", color=COLORS[sex], capsize=4, label=sex)
    ax.axhline(CUTOFFS[sex], color=COLORS[sex], linestyle="--", linewidth=1)
ax.set_xticks(range(len(cycles)))
ax.set_xticklabels(["2015-16", "2017-Mar\n2020", "2021-23"])
ax.set_title("B. Per-cycle p5, ages 66-80 (MCV variant)\npoints with bootstrap 90% CI;\npooled gap averages over these", fontsize=10)
ax.legend(fontsize=8, frameon=False)

# Panel C: exclusion-definition sensitivity (pooled 66-80, raw pooled MEC)
ax = axes[2]
sets = [
    ("Braat-like (original: hsCRP/eGFR/cotinine/BMI/cancer/HF/kidney + MCV>=80)", "Braat-like\n(original)"),
    ("Braat-like + diabetes exclusion", "+ diabetes"),
    ("Core chronic (Braat-like + diabetes/CVD/liver/respiratory)", "core\nchronic"),
    ("Braat-closest-expanded (pre-Tukey)", "expanded\n(pre-Tukey)"),
    ("Braat-closest-expanded + Tukey outlier step", "expanded\n+ Tukey"),
]
for sex in ["men", "women"]:
    sub = t7[t7["sex"] == sex].set_index("exclusion_set").loc[[s for s, _ in sets]]
    x = [i + (0.12 if sex == "women" else -0.12) for i in range(len(sets))]
    y = sub["hb_p5_g_L"].to_numpy()
    ax.errorbar(x, y, yerr=[y - sub["ci90_lo_g_L"].to_numpy(),
                            sub["ci90_hi_g_L"].to_numpy() - y],
                fmt="o", color=COLORS[sex], capsize=4, label=sex)
    ax.axhline(CUTOFFS[sex], color=COLORS[sex], linestyle="--", linewidth=1)
ax.set_xticks(range(len(sets)))
ax.set_xticklabels([label for _, label in sets], fontsize=8)
ax.set_title("C. Exclusion sensitivity, pooled 66-80\nraw pooled MEC, bootstrap 90% CI;\nmen's pooled p5 is definition-dependent", fontsize=10)
ax.legend(fontsize=8, frameon=False)

for ax in axes:
    ax.grid(axis="y", alpha=0.3)
    ax.set_ylim(108, 140)
fig.suptitle("PRELIMINARY - age-graded reframe (replication); pooled 66-80 headline downgraded\n"
             "NHANES healthy-reference Hb 5th centile vs extrapolated WHO cutoffs (defined 15-65 only)\n"
             "*76-80 includes everyone top-coded at 80 (80+)",
             fontsize=11)
fig.tight_layout()
out = os.path.join(REPO, "results", "figure1_p5_by_age_sex.png")
fig.savefig(out, dpi=200)
print("wrote", out)
