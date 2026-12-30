#!/usr/bin/env python3
"""Figure 1 from results/results.json (aggregates only)."""
import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root / "results/results.json").read_text())
years = [r["yearstart"] for r in data["by_year"]]
qs = [int(r["questions"]) for r in data["by_year"]]
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.bar(years, qs, color="#38618c")
for x, y in zip(years, qs):
    ax.text(x, y + 1.5, str(y), ha="center", fontsize=9)
ax.set_xlabel("YearStart")
ax.set_ylabel("Distinct questions in that year")
ax.set_title("CDC Chronic Disease Indicators: questions per year (snapshot 2026-12-30)")
ax.set_ylim(0, max(qs) * 1.15)
fig.tight_layout()
fig.savefig(root / "figures/fig1_questions_by_year.png", dpi=200)
print("wrote figures/fig1_questions_by_year.png")
