"""Redraw Figure 1 from committed aggregates. FIGURE_OUT overrides path."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(root, "results/figure_data.csv"))))[::-1]
y = range(len(rows)); h = 0.38
fig, ax = plt.subplots(figsize=(8, 4.6))
b1 = ax.barh([i + h/2 for i in y], [float(r["county_pct"]) for r in rows], height=h,
             color="white", edgecolor="black", hatch="///", label="Counties with a rate (%)")
pop = [(i - h/2, float(r["pop_pct"])) for i, r in enumerate(rows) if r["pop_pct"]]
b2 = ax.barh([p[0] for p in pop], [p[1] for p in pop], height=h,
             color="0.35", edgecolor="black", label="Population in such a county (%)")
for bars in (b1, b2):
    for b in bars: ax.text(b.get_width() + 1, b.get_y() + b.get_height()/2, f"{b.get_width():.1f}", va="center", fontsize=8)
ax.set_yticks(list(y)); ax.set_yticklabels([r["group"] for r in rows])
ax.set_xlabel("Percent (heart disease, 2022-24, 50 states + DC)")
ax.set_title("Atlas county-rate availability vs population coverage (Preliminary)")
ax.set_xlim(0, 115); ax.legend(loc="lower right", fontsize=8); fig.tight_layout()
out = os.environ.get("FIGURE_OUT", os.path.join(root, "figures/fig1_availability_vs_coverage.png"))
os.makedirs(os.path.dirname(out), exist_ok=True); fig.savefig(out, dpi=200)
print("figure:", out)
