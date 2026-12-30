#!/usr/bin/env python3
"""Make fig1 from canonical aggregates.json (no live data). Requires matplotlib."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agg = json.load(open(os.path.join(ROOT, "aggregates.json")))
labels = ["Diabetes/circulation\nlanguage in warnings",
          "Language somewhere\nin whole label",
          "No such language\nanywhere (residue)"]
vals = [agg["diab_union_warn"], agg["diab_union_whole"], agg["residue"]]
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.bar(labels, vals, color=["#0072B2", "#009E73", "#D55E00"])
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 4, f"{v}/217 ({v/217:.1%})", ha="center", fontsize=11)
ax.set_ylim(0, 215)
ax.set_ylabel("Label documents")
ax.set_title("OTC salicylic-acid wart-remover labels (N=217 documents)\n"
             "Preliminary; monograph eligibility not yet frozen per document", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
fig.savefig(os.path.join(ROOT, "figures", "fig1_wart_diabetes_warning.png"), dpi=200)
fig.savefig(os.path.join(ROOT, "figures", "fig1_wart_diabetes_warning.svg"))
print("figures written")
