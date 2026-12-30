#!/usr/bin/env python3
"""Figure from shipped aggregate results only (no microdata)."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(HERE,"..","results")
rows=list(csv.DictReader(open(os.path.join(R,"design_ses_2024_2025.csv"))))
rows.sort(key=lambda r: abs(float(r["trend_artifact"])), reverse=True)
top=rows[:10][::-1]
labels=[r["indicator"].replace("_"," ").capitalize() for r in top]
vals=[float(r["trend_artifact"]) for r in top]
fig,ax=plt.subplots(figsize=(8,4.8))
ax.barh(labels,vals,color="#2563eb")
ax.set_xlim(-3.4,1.05)
ax.axvline(0,color="black",linewidth=0.8)
ax.set_xlabel("Trend artifact, 2024 to 2025 (percentage points)\nnaive pooled trend minus balanced-panel trend")
ax.set_title("Largest missing-state trend artifacts (10 of 25 indicators)")
for i,v in enumerate(vals): ax.text(v+(0.05 if v>=0 else -0.05),i,f"{v:+.2f}",va="center",ha="left" if v>=0 else "right",fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(HERE,"..","figures","trend-artifacts-2024-2025.png"),dpi=200)
print("wrote figures/trend-artifacts-2024-2025.png")
