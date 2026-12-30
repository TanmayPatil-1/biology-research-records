#!/usr/bin/env python3
"""Definition-ladder figure from results/results.json (no NHANES data)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
res = json.load(open(os.path.join(PKG, "results", "results.json")))
lad = res["nhanes_2017_mar2020"]["ladder_pure"]
rows = [
    ("CANVAS trial entry\n(anchor, not a guideline reading)",
     lad["canvas_trial_entry_age50_2of"]),
    ("ADA/EASD high risk\nage \u226555 + \u22652 risk factors",
     lad["ada_easd_age55_2rf"]),
    ("PREVENT-ASCVD \u22657.5%\n(age 30\u201379 subset)",
     res["nhanes_2017_mar2020"]["prevent_pure_age30_79"]["ascvd_ge7.5"]),
    ("\u201cMultiple risk factors\u201d, any age\n(factor-list range, see README)",
     lad["multiple_rf_package_list"]),
    ("Broad \u22651 risk factor\n(ESC 2019, superseded)",
     lad["broad_esc2019_ge1rf_or_dur10"]),
]
labels = [r[0] for r in rows][::-1]
pct = [r[1]["pct"] for r in rows][::-1]
lo = [r[1]["pct"] - r[1]["lo"] for r in rows][::-1]
hi = [r[1]["hi"] - r[1]["pct"] for r in rows][::-1]
fig, ax = plt.subplots(figsize=(8.2, 4.6))
ax.barh(labels, pct, color="#4C72B0", edgecolor="black", linewidth=0.6)
ax.errorbar(pct, range(len(pct)), xerr=[lo, hi], fmt="none",
            ecolor="black", capsize=3, linewidth=1.0)
for i, v in enumerate(pct):
    ax.text(v + hi[i] + 1.5 if v < 90 else v - 1.5, i, f"{v:.1f}%", va="center",
            ha="left" if v < 90 else "right", fontsize=10,
            color="black" if v < 90 else "white")
ax.set_xlim(0, 108)
ax.set_xlabel("Share captured (%) \u2014 NHANES 2017\u2013Mar 2020, n=512, 10.67M")
ax.set_title("ADA 2027 \u201cat risk for ASCVD\u201d: share captured by reading\n"
             "(whiskers: 95% CI; Preliminary, not peer reviewed)",
             fontsize=11)
ax.tick_params(labelsize=9)
fig.tight_layout()
out = os.path.join(PKG, "figures", "ladder.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print("WROTE", out)
