
#!/usr/bin/env python3
"""Rebuild Figure 1 from ../results/figure-data.csv (A9 aggregates,)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
rows=list(csv.DictReader(open(os.path.join(ROOT,"results/figure-data.csv"))))
labels=[r["stratum"] for r in rows]; pct=[float(r["pct"]) for r in rows]
nums=[f'{r["numerator"]}/{r["denominator"]} ({r["pct"]}%)' for r in rows]
fig,ax=plt.subplots(figsize=(9,4.2))
bars=ax.barh(labels[::-1],pct[::-1],color=["#4C78A8"]*len(rows))
ax.set_xlim(0,100); ax.set_xlabel("Documents with no discard/single-use instruction (%)")
ax.set_title("Single-dose vial discard statement absence\nRx original-packager label documents, eff. 2024-2026",fontsize=11)
for b,t in zip(bars,nums[::-1]):
    inside=b.get_width()>82
    ax.text(b.get_width()-1 if inside else b.get_width()+1,b.get_y()+b.get_height()/2,t,va="center",ha="right" if inside else "left",fontsize=9,color="white" if inside else "black")
fig.tight_layout(); out=os.path.join(ROOT,"figures/fig1-sdv-discard-absence.png")
os.makedirs(os.path.dirname(out),exist_ok=True); fig.savefig(out,dpi=200); print(out)
