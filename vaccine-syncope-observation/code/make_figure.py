#!/usr/bin/env python3
"""Regenerate figures/fig1_named_vs_timed.png from results/summary.json.

Preliminary record - see README.md. Needs matplotlib. Reads only the
committed aggregate counts; no label text.
"""
import json
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
s = json.load(open(ROOT / "results" / "summary.json"))
m, a = s["marketed_sensitivity"], s["adolescent_platform"]

fig, ax = plt.subplots(figsize=(7.2, 4.2))
groups = [
    (f"Marketed-sensitivity\nlabels (n={m['denominator']})", m),
    (f"Adolescent platform\nsubset (n={a['denominator']})", a),
]
x = range(len(groups))
named = [g[1]["syncope_named"] for g in groups]
timed = [g[1]["timed_15min_instruction"] for g in groups]
denoms = [g[1]["denominator"] for g in groups]
w = 0.36
b1 = ax.bar([i - w / 2 for i in x], named, w, label="Syncope named", color="#3b6ea5")
b2 = ax.bar([i + w / 2 for i in x], timed, w,
            label="Timed 15-min observation instruction", color="#c0392b")
for bars, vals in ((b1, named), (b2, timed)):
    for bar, val, den in zip(bars, vals, denoms):
        ax.annotate(f"{val}/{den}", (bar.get_x() + bar.get_width() / 2, val),
                    ha="center", va="bottom", fontsize=10)
ax.set_xticks(list(x))
ax.set_xticklabels([g[0] for g in groups])
ax.set_ylabel("Labels")
ax.set_ylim(0, max(denoms) * 1.18)
ax.set_title("Syncope named vs timed 15-minute observation instruction\n"
             "US vaccine labels, 2026-12-30 snapshot (Preliminary)")
ax.legend(frameon=False, fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = ROOT / "figures" / "fig1_named_vs_timed.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, dpi=200)
print(f"Wrote {out}")
