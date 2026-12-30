#!/usr/bin/env python3
"""Figure 1 from results/results.json (aggregates only). Writes PNG+PDF and
results/figure_data.csv (the plotted values)."""
import csv, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.join(os.path.dirname(__file__), "..")
R = json.load(open(os.path.join(ROOT, "results", "results.json")))
nh, br = R["nhis2023"], R["brfss2023_48states_DC"]
nh22, br22 = R["nhis2022"], R["brfss2022_48plusDC_ever"]
# (panel, label, est, se)
rows = [
 ("A_2023_current", "NHIS chain\nvalid denom", nh["current_pct"]["est"], nh["current_pct"]["se"]),
 ("A_2023_current", "BRFSS direct\nvalid denom", br["current_pct"]["est"], br["current_pct"]["se"]),
 ("A_2023_current", "NHIS chain\nall-adult denom", nh["current_alldenom_pct"]["est"], nh["current_alldenom_pct"]["se"]),
 ("A_2023_current", "BRFSS direct\nall-adult denom", br["current_alldenom_pct"]["est"], br["current_alldenom_pct"]["se"]),
 ("B_format", "2022 ever\nNHIS", nh22["everlc_pct"]["est"], nh22["everlc_pct"]["se"]),
 ("B_format", "2022 ever\nBRFSS", br22["everlc_pct"]["est"], br22["everlc_pct"]["se"]),
 ("B_format", "2023 ever\nNHIS", nh["everlc_pct"]["est"], nh["everlc_pct"]["se"]),
 ("B_format", "2023 current\nNHIS chain", nh["current_pct"]["est"], nh["current_pct"]["se"]),
 ("B_format", "2023 current\nBRFSS direct", br["current_pct"]["est"], br["current_pct"]["se"]),
]
with open(os.path.join(ROOT, "results", "figure_data.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["panel","label","est_pct","se_pp","ci95_lo","ci95_hi"])
    for p, lab, e, s in rows:
        w.writerow([p, lab.replace("\n"," "), e, s, round(e-1.96*s,3), round(e+1.96*s,3)])
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, panel, title in [(axes[0],"A_2023_current","A. 2023 current long COVID (core)"),
                         (axes[1],"B_format","B. Question-format contrast (core)")]:
    sel = [r for r in rows if r[0]==panel]
    x = range(len(sel))
    ax.bar(x, [r[2] for r in sel], yerr=[1.96*r[3] for r in sel], capsize=3,
           color=["#4C72B0" if "NHIS" in r[1] else "#DD8452" for r in sel])
    for i, r in enumerate(sel):
        ax.text(i, r[2]+1.96*r[3]+0.25, f"{r[2]:.2f}%", ha="center", fontsize=8)
    ax.set_xticks(list(x)); ax.set_xticklabels([r[1] for r in sel], fontsize=7.5)
    ax.set_ylabel("% of adults (weighted, design-based 95% CI)"); ax.set_title(title, fontsize=10)
    ax.set_ylim(0, 10); ax.spines[["top","right"]].set_visible(False)
fig.tight_layout()
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
for ext in ["png","pdf"]:
    fig.savefig(os.path.join(ROOT, "figures", f"fig1_harmonization.{ext}"), dpi=300)
print("wrote figures/fig1_harmonization.png/.pdf and results/figure_data.csv")
