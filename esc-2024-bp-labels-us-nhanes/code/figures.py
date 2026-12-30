"""Redraw Figure 1 from committed aggregates. FIGURE_OUT overrides path."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(root, "results/figure_data.csv"))))
labels = [r["quantity"] for r in rows][::-1]; vals = [float(r["pp"]) for r in rows][::-1]
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.barh(labels, vals, color="white", edgecolor="black")
bars[-1].set_hatch("///"); bars[0].set_hatch("xxx")
for b, v in zip(bars, vals): ax.text(v + 0.7, b.get_y() + b.get_height()/2, f"{v:.2f}", va="center")
ax.set_xlabel("Percentage points of all adults 20+ (NHANES 2021-2023, single-visit BP)")
ax.set_title("ESC 2024 'elevated' label vs drug-consideration bounds (Preliminary)")
ax.set_xlim(0, 66); fig.tight_layout()
out = os.environ.get("FIGURE_OUT", os.path.join(root, "figures/fig1_esc_scenarios.png"))
os.makedirs(os.path.dirname(out), exist_ok=True); fig.savefig(out, dpi=200)
print("figure:", out)
