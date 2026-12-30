#!/usr/bin/env python3
"""Figure from shipped aggregate counts only (no patient rows, no audio)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
cats=["Neonate","Infant","Child","Adolescent","Young Adult","Missing"]
v101=[6,191,598,66,7,74]; v102=[6,126,664,72,0,74]
x=range(len(cats)); w=0.38
fig,ax=plt.subplots(figsize=(8,4.6))
ax.bar([i-w/2 for i in x],v101,width=w,label="v1.0.1",color="#64748b")
ax.bar([i+w/2 for i in x],v102,width=w,label="v1.0.2",color="#2563eb")
ax.set_xticks(list(x)); ax.set_xticklabels(cats)
ax.set_ylabel("Patients (of 942)")
ax.set_title("CirCor training-set age groups: v1.0.1 vs v1.0.2")
ax.legend()
for i,(a,b) in enumerate(zip(v101,v102)):
    ax.text(i-w/2,a+12,str(a),ha="center",fontsize=8); ax.text(i+w/2,b+12,str(b),ha="center",fontsize=8)
fig.tight_layout()
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","figures","age-groups-v101-v102.png")
fig.savefig(out,dpi=200); print("wrote figures/age-groups-v101-v102.png")
