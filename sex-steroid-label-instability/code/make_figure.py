import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
os.makedirs(f"{root}/figures",exist_ok=True)
cal=pd.read_csv(f"{root}/results/t_calibration_2011.csv")
lab=pd.read_csv(f"{root}/results/hormone_labels.csv")
fig,axes=plt.subplots(1,2,figsize=(9,3.6))
w=cal[cal.group=="women20-44"]
x=range(len(w)); width=.38
axes[0].bar([i-width/2 for i in x],w.pct_below_raw,width,label="Raw 2011-12")
axes[0].bar([i+width/2 for i in x],w.pct_below_calibrated,width,label="After bridging equation")
axes[0].set_xticks(list(x)); axes[0].set_xticklabels([f"<{int(c)}" for c in w.cut])
axes[0].set_xlabel("Testosterone cutoff (ng/dL)"); axes[0].set_ylabel("% of women 20-44 below cutoff")
axes[0].set_title("A. Bridging equation at female levels\n(Preliminary, 2011-12, n=1,020 non-pregnant)",fontsize=10)
axes[0].legend(fontsize=8,frameon=False); axes[0].set_ylim(0,105)
for label,marker in [("women20-44 SHBG>140","o"),("women20-44 FAI>5","s")]:
    s=lab[lab.label==label]
    axes[1].plot(s.cycle,s.pct_age_std,marker=marker,label=label.replace("women20-44 ",""))
axes[1].set_ylabel("% (age-standardised)"); axes[1].set_title("B. SHBG / FAI labels by cycle\n(Preliminary; no testosterone in 2017-Mar 2020)",fontsize=10)
axes[1].tick_params(axis="x",rotation=30,labelsize=8); axes[1].legend(fontsize=8,frameon=False)
for a in axes: a.spines[["top","right"]].set_visible(False); a.grid(axis="y",alpha=.25)
fig.tight_layout(); fig.savefig(f"{root}/figures/label-instability.png",dpi=200)
print("fig done")
