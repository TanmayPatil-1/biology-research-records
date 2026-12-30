import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
labels=["2020","2021","2022","2023"]; vals=[65.85,69.70,76.79,78.26]
fig,ax=plt.subplots(figsize=(7,4.2)); ax.bar(labels,vals,color="#3366aa"); ax.set_ylim(0,100)
ax.set_ylabel("ACT-like submissions first posted with major QC comments (%)")
ax.set_xlabel("First results submission year")
ax.set_title("Major-comment posting share by submission year (ACT-like, QC-concluded)")
for i,v in enumerate(vals): ax.text(i,v+1,f"{v:.2f}%",ha="center")
fig.tight_layout(); os.makedirs(os.path.join(root,"figures"),exist_ok=True)
fig.savefig(os.path.join(root,"figures/fig1_era.png"),dpi=200)
print("fig1_era.png",vals)
