#!/usr/bin/env python3
"""Appendix Figure 2 from results/state-tail.csv + results/popweighted-floor.csv.
Needs matplotlib. Offline; aggregates only."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
with open(os.path.join(ROOT, "results", "state-tail.csv")) as f:
    tail = list(csv.DictReader(f))
total = sum(int(r["gt1000"]) for r in tail)
assert total == 387, total
va = int(tail[0]["gt1000"]); ok = int(tail[1]["gt1000"])
assert (tail[0]["state"], va) == ("Virginia", 167)
assert (tail[1]["state"], ok) == ("Oklahoma", 112)
rest = total - va - ok
with open(os.path.join(ROOT, "results", "popweighted-floor.csv")) as f:
    floor = list(csv.DictReader(f))
labels = [r["pathogen"].replace(" virus", "") for r in floor]
unw = [float(r["eq1_pct_unweighted"]) for r in floor]
popw = [float(r["eq1_pct_population_weighted"]) for r in floor]

fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.2))
ax = axes[0]
vals = [va, ok, rest]; names = ["Virginia\n167 (43.2%)", "Oklahoma\n112 (28.9%)", f"All other\njurisdictions\n{rest} (27.9%)"]
bars = ax.bar(names, vals, color=["#1f4e79", "#7a1f1f", "#666666"])
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 4, str(v), ha="center", fontsize=10)
ax.set_ylim(0, 195); ax.set_ylabel("Site-weeks with WVAL > 1,000", fontsize=10)
ax.set_title("A. Tail concentration (387 total)", fontsize=11); ax.grid(axis="y", alpha=0.3)
ax = axes[1]
x = range(len(labels)); w = 0.38
b1 = ax.bar([i - w / 2 for i in x], unw, w, label="Unweighted", color="#1f4e79")
b2 = ax.bar([i + w / 2 for i in x], popw, w, label="Population-weighted", color="#b58900")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, f"{b.get_height():.1f}%", ha="center", fontsize=9)
ax.set_xticks(list(x)); ax.set_xticklabels(labels, fontsize=9.5)
ax.set_ylim(0, 70); ax.set_ylabel("Share at exactly WVAL 1.0 (%)", fontsize=10)
ax.set_title("B. Floor share by weighting", fontsize=11); ax.legend(fontsize=9); ax.grid(axis="y", alpha=0.3)
fig.suptitle("Preliminary appendix, not peer-reviewed", fontsize=11)
fig.tight_layout()
out = os.path.join(ROOT, "figures", "fig2-appendix-tail-and-floor.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200)
print("wrote", out)
