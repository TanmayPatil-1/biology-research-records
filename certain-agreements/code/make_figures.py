import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
root=pathlib.Path(__file__).resolve().parent.parent
d=json.load(open(root/"results/summary.json"))
sponsors=["INDUSTRY","NETWORK","NIH","OTHER","FED"]
vals=[d["by_sponsor_class"][s]["restrictive_pct"] for s in sponsors]
labels=["Industry","Network","NIH","Other class","Federal"]
fig,ax=plt.subplots(figsize=(8,4.5))
ax.bar(labels,vals,color="#3b6ea5")
ax.set_ylabel("% with restrictive agreement")
ax.set_title("Preliminary — PI publication restrictions by sponsor class\n(≥1 non-employee PI, results posted 2018–2024, n=25,880)")
for i,v in enumerate(vals): ax.text(i,v+1,f"{v:.1f}%",ha="center")
ax.set_ylim(0,100); fig.tight_layout()
fig.savefig(root/"figures/fig1_by_sponsor.png",dpi=200)
print("fig done")
