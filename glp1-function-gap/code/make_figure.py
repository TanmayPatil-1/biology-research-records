"""Figure 1 from committed results only (no network, no raw data).
Reads results/headline_and_sensitivities.csv, PRIMARY rebuilt n=56 rows."""
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = pathlib.Path(__file__).resolve().parent.parent
rows = {}
with open(root / "results" / "headline_and_sensitivities.csv", newline="") as f:
    for r in csv.DictReader(f):
        if r["denominator"].startswith("PRIMARY"):
            rows[r["measure"]] = r

items = [
    ("grip", "Named grip strength"),
    ("chair", "Named chair-stand"),
    ("strength", "Named strength"),
    ("objective_any", "Any objective performance\ntest"),
    ("lean", "Lean / muscle-specific\nbody composition"),
    ("bc_any", "Any body composition"),
    ("pro_pf", "Patient-reported\nphysical function"),
]
labels, pct, lo, hi, counts = [], [], [], [], []
for key, label in items:
    r = rows[key]
    labels.append(label); pct.append(float(r["pct"]))
    lo.append(float(r["pct"]) - float(r["wilson_lo"]))
    hi.append(float(r["wilson_hi"]) - float(r["pct"]))
    counts.append(f'{r["k"]}/{r["n"]}')

fig, ax = plt.subplots(figsize=(9, 4.6))
y = range(len(labels))
ax.barh(list(y), pct, color="#3b6ea5", height=0.58)
ax.errorbar(pct, list(y), xerr=[lo, hi], fmt="none", ecolor="black", capsize=3, lw=1)
for yi, p, c, h in zip(y, pct, counts, hi):
    ax.text(p + h + 1.2, yi, f"{c} ({p:.1f}%)", va="center", fontsize=9)
ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=9)
ax.invert_yaxis(); ax.set_xlim(0, 72)
ax.set_xlabel("Trials prespecifying the outcome (% of 56; whiskers = Wilson 95% interval)")
ax.set_title("Preliminary — prespecified in registry: 56 flagship incretin obesity trials", fontsize=11)
ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
out = root / "figures" / "fig1_prespecified_outcomes.png"
out.parent.mkdir(exist_ok=True); fig.savefig(out, dpi=200)
print("wrote", out)
