import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
labels=["Synthroid","ANDA generics","NDA authorized-generic/\nunbranded","Other oral brands\nin frame","Distinct\napplications"]
present=[1,5,0,0,5]; total=[1,7,4,5,13]
pct=[100*p/t for p,t in zip(present,total)]
fig,ax=plt.subplots(figsize=(9,4.8))
bars=ax.barh(labels[::-1],pct[::-1],color="#0072B2")
ax.set_xlim(0,112); ax.set_xlabel("Documents with biotin instruction present (%)")
ax.set_title("Biotin instruction in oral levothyroxine label documents\n(snapshot 2026-12-29; documents ≠ patients)",fontsize=12)
for i,(p,t) in enumerate(zip(present[::-1],total[::-1])):
    ax.text(min(100*p/t,100)+2,i,f"{p}/{t}",va="center",fontsize=11)
plt.tight_layout()
import os
out=os.path.join(os.path.dirname(__file__),"..","figures","fig1.png")
plt.savefig(out,dpi=200)
print(out)
