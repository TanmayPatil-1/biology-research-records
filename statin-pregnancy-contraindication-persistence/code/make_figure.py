#!/usr/bin/env python3
"""Figure from results/tables.csv: residue share by substance, documents vs
listed products. Preliminary, AI-assisted, not peer reviewed."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "results", "tables.csv")))
        if r["substance"] != "ALL"]
rows.sort(key=lambda r: float(r["residue_pct_docs"]))
names = [r["substance"] for r in rows]
doc = [float(r["residue_pct_docs"]) for r in rows]
prod = [float(r["residue_pct_products"]) for r in rows]
y = range(len(rows))
fig, ax = plt.subplots(figsize=(8.5, 4.6))
ax.barh([i + 0.2 for i in y], doc, height=0.38, label="Label documents")
ax.barh([i - 0.2 for i in y], prod, height=0.38, label="Listed products")
for i, r in enumerate(rows):
    ax.text(doc[i] + 1.5, i + 0.2, f'{r["pregnancy_contraindication_docs"]}/{r["label_documents"]}',
            va="center", fontsize=8)
    ax.text(prod[i] + 1.5, i - 0.2, f'{r["residue_products"]}/{r["listed_products"]}',
            va="center", fontsize=8)
ax.set_yticks(list(y), names)
ax.set_xlabel("Share still listing pregnancy as a contraindication (%)")
ax.set_xlim(0, 118)
ax.set_title("Statin pregnancy contraindication persistence, 2026-12-30 snapshot\n"
             "Preliminary, AI-assisted, not peer reviewed; not noncompliance "
             "(FDA set no deadline)", fontsize=10)
ax.legend(loc="lower right", fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
os.makedirs(os.path.join(ROOT, "figures"), exist_ok=True)
fig.savefig(os.path.join(ROOT, "figures", "decomposition.png"), dpi=200)
print("wrote figures/decomposition.png")
