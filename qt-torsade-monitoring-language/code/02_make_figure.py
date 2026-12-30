#!/usr/bin/env python3
"""Regenerate fig1 from results/summary.json (matplotlib==3.6.3)."""
import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = pathlib.Path(__file__).resolve().parent.parent
c = json.loads((ROOT/"results/summary.json").read_text())["counts"]
rows = [("All", "all_torsade_warning_labels", "no_ecg_language", "neither_ecg_nor_electrolyte"),
        ("Original packager", "original_packager_total", "original_packager_no_ecg", "original_packager_neither"),
        ("Effective 2024+", "recent_2024plus_total", "recent_2024plus_no_ecg", "recent_2024plus_neither"),
        ("Boxed warning (any topic)", "boxed_warning_total", "boxed_warning_no_ecg", "boxed_warning_neither")]
labels = [f"{r[0]}\nn={c[r[1]]:,}" for r in rows]
noecg = [100*c[r[2]]/c[r[1]] for r in rows]
neither = [100*c[r[3]]/c[r[1]] for r in rows]
x = range(len(rows)); w = 0.38
fig, ax = plt.subplots(figsize=(8, 4.6))
b1 = ax.bar([i-w/2 for i in x], noecg, w, label="No ECG string in six sections")
b2 = ax.bar([i+w/2 for i in x], neither, w, label="Neither ECG nor electrolyte string")
for bars, keys in ((b1, [r[2] for r in rows]), (b2, [r[3] for r in rows])):
    for bar, k, r in zip(bars, keys, rows):
        ax.annotate(f"{bar.get_height():.1f}%\n{c[k]:,}/{c[r[1]]:,}", (bar.get_x()+bar.get_width()/2, bar.get_height()),
                    ha="center", va="bottom", fontsize=8)
ax.set_xticks(list(x)); ax.set_xticklabels(labels, fontsize=9)
ax.set_ylabel("% of label documents"); ax.set_ylim(0, max(noecg)*1.25)
ax.set_title("Preliminary: torsade/torsades warning labels with no ECG string\nin six sections (openFDA snapshot 2026-12-29; documents, not drugs)", fontsize=10)
ax.legend(fontsize=8); fig.tight_layout()
fig.savefig(ROOT/"figures/fig1-monitoring-language.png", dpi=200)
print("figure written")
