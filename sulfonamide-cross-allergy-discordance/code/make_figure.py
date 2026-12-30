
#!/usr/bin/env python3
"""Rebuild Figure 1 from ../results/figure-data.csv (A9 aggregates,).
Original-packager stratum."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
rows=[r for r in csv.DictReader(open(os.path.join(ROOT,"results/figure-data.csv"))) if r["in_figure"].startswith("yes")]
labels=[f'{r["generic"]} ({r["class"]})' for r in rows]; pct=[float(r["pct"]) for r in rows]
nums=[f'{r["numerator"]}/{r["denominator"]} ({r["pct"]}%)' for r in rows]
colors=["#B0B0B0" if float(r["pct"])==0 else "#C0504D" for r in rows]
fig,ax=plt.subplots(figsize=(9,5.2))
bars=ax.barh(labels[::-1],pct[::-1],color=colors[::-1])
ax.set_xlim(0,100); ax.set_xlabel("Original-packager documents with sulfonamide-allergy warning/contraindication (%)")
ax.set_title("Non-antibiotic sulfonamide cross-allergy warnings by generic\nUS original-packager label documents, eff. 2024-2026, single-ingredient",fontsize=11)
for b,t in zip(bars,nums[::-1]):
    inside=b.get_width()>82
    ax.text(b.get_width()-1 if inside else b.get_width()+1,b.get_y()+b.get_height()/2,t,va="center",ha="right" if inside else "left",fontsize=9,color="white" if inside else "black")
fig.tight_layout(); out=os.path.join(ROOT,"figures/fig1-sulfonamide-discordance.png")
os.makedirs(os.path.dirname(out),exist_ok=True); fig.savefig(out,dpi=200); print(out)
