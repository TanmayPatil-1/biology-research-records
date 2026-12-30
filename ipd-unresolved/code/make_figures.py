#!/usr/bin/env python3
"""Figure from results/summary.json. ABSENT and UNDECIDED are separate bars,
never pooled/stacked. Usage: make_figures.py [summary_json] [out_png]"""
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
summary_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    ROOT / "results" / "summary.json")
out_path = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else (
    ROOT / "figures" / "fig1_ipd_unresolved_split.png")
s = json.loads(summary_path.read_text())

# Panel A: ABSENT vs UNDECIDED (separate) overall, start>=2019, by start era.
groups = []
overall = s["overall_ipd"]
groups.append((f"All\n(n={s['retrieved']:,})",
               100 * overall["ABSENT"] / s["retrieved"],
               100 * overall["UNDECIDED"] / s["retrieved"]))
sub = s["subset_start_ge_2019"]
groups.append((f"Start ≥2019\n(n={sub['denominator']:,})",
               100 * sub["counts"]["ABSENT"] / sub["denominator"],
               100 * sub["counts"]["UNDECIDED"] / sub["denominator"]))
for era_label in ["2016-2018", "2019-2021", "2022+"]:
    d = s["by_start_era"][era_label]
    groups.append((f"Start {era_label}\n(n={d['_denominator']:,})",
                   100 * d.get("ABSENT", 0) / d["_denominator"],
                   100 * d.get("UNDECIDED", 0) / d["_denominator"]))

# Panel B: YES field presence.
yc = s["yes_completeness_overall"]
_yn = yc["denominator_yes"]
fields = [("Description", 100 * yc["desc"]["n"] / _yn),
          ("Time frame", 100 * yc["timeframe"]["n"] / _yn),
          ("Access criteria", 100 * yc["access"]["n"] / _yn),
          ("Info types", 100 * yc["infotypes"]["n"] / _yn),
          ("URL", 100 * yc["url"]["n"] / _yn),
          ("All 3 core fields", 100 * yc["all3"]["n"] / _yn)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2),
                               gridspec_kw={"width_ratios": [1.35, 1]})
x = range(len(groups))
w = 0.38
b1 = ax1.bar([i - w / 2 for i in x], [g[1] for g in groups], w,
             label="ABSENT (no IPD module)", color="#b03a2e")
b2 = ax1.bar([i + w / 2 for i in x], [g[2] for g in groups], w,
             label="UNDECIDED", color="#e67e22")
for bars in (b1, b2):
    for bar in bars:
        ax1.annotate(f"{bar.get_height():.1f}%",
                     (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                     ha="center", va="bottom", fontsize=8)
ax1.set_xticks(list(x))
ax1.set_xticklabels([g[0] for g in groups], fontsize=8)
ax1.set_ylabel("% of denominator")
ax1.set_ylim(0, max(g[1] for g in groups) * 1.25)
ax1.set_title("A. No resolved statement on record after completion + results\n"
              "(ABSENT and UNDECIDED shown separately, never pooled)",
              fontsize=10)
ax1.legend(fontsize=8, frameon=False)

bars = ax2.barh([f[0] for f in fields][::-1],
                [f[1] for f in fields][::-1], color="#2e6da4")
for bar in bars:
    ax2.annotate(f"{bar.get_width():.1f}%",
                 (bar.get_width(), bar.get_y() + bar.get_height() / 2),
                 ha="left", va="center", fontsize=8)
ax2.set_xlim(0, 112)
ax2.set_xlabel(f"% of YES records (n={yc['denominator_yes']:,})")
ax2.set_title("B. YES field presence (not adequacy)", fontsize=10)

fig.suptitle("Preliminary — IPD-sharing statement after completion + "
             "posted results, snapshot 2026-12-30", fontsize=11)
fig.tight_layout()
out_path.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(out_path, dpi=200)
print(f"wrote {out_path}")
print("panel A (label, ABSENT %, UNDECIDED %):", groups)
print("panel B (field, % of YES):", fields)
