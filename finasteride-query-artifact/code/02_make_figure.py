#!/usr/bin/env python3
"""Regenerate figures/yearly_decomposition.png from results/yearly.csv."""
import csv, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
base = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(base / "results/yearly.csv")))
years = [r["year_received"] + ("\n(Jan-Sep)" if r["year_received"] == "2026" else "") for r in rows]
cont = [int(r["contaminant"]) for r in rows]
non = [int(r["nonsuspect061"]) for r in rows]
sus = [int(r["suspect061"]) for r in rows]
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(years, cont, color="#9aa0a6", label="Contaminant (no topical finasteride entry)")
ax.bar(years, non, bottom=cont, color="#8ab4f8", label="Non-suspect topical entry")
ax.bar(years, sus, bottom=[c + n for c, n in zip(cont, non)], color="#1a56db",
       label="Suspect+topical same entry")
for i, r in enumerate(rows):
    ax.text(i, int(r["naive061_n"]) + 12, r["naive061_n"], ha="center", fontsize=9)
ax.set_ylabel("Naive-query reports")
ax.set_xlabel("Year received (2026 partial: Jan-Sep receipts)")
ax.set_title("Naive openFDA finasteride+topical-route query, decomposed at record level")
ax.legend(fontsize=8); ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(base / "figures/yearly_decomposition.png", dpi=200)
print("wrote figures/yearly_decomposition.png")
