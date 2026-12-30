#!/usr/bin/env python3
"""Regenerate figures/fig1.png from the values in aggregates.csv."""
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
here = pathlib.Path(__file__).resolve().parent.parent
rows = {r["stratum"]: r for r in csv.DictReader(open(here / "aggregates.csv"))}
SPEC = [('harmonized_2020_boxed_headline', 'All 11 core generics'), ('original_packager_harmonized', 'Original packagers'), ('repackager_harmonized_derived', 'Repackager documents')]
labels, vals, texts = [], [], []
for key, label in SPEC:
    r = rows[key]; n, d = int(r["numerator"]), int(r["denominator"])
    labels.append(label); vals.append(100.0 * n / d); texts.append(f"{n}/{d}")
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.barh(labels[::-1], vals[::-1], color="#3b6ea5")
ax.set_xlabel('Harmonized-2020 boxed warning present (% of label documents)'); ax.set_xlim(0, 100); ax.set_title('Harmonized-2020 boxed text, benzodiazepine label documents (2026-12-30)', fontsize=10)
for bar, t in zip(bars, texts[::-1]):
    w = bar.get_width()
    if w > 88:
        ax.text(w - 1, bar.get_y() + bar.get_height() / 2, t, va="center", ha="right", color="white")
    else:
        ax.text(w + 1, bar.get_y() + bar.get_height() / 2, t, va="center")
fig.tight_layout(); fig.savefig(here / "figures" / "fig1.png", dpi=160)
print("wrote figures/fig1.png")
