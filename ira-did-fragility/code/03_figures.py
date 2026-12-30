#!/usr/bin/env python3
"""Figure 1 from results/aggregates.csv (spec B65-67 rows); writes fig1-data.csv."""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows=list(csv.DictReader(open(os.path.join(ROOT,"results","aggregates.csv"))))
b={r["spec"]:r for r in rows}
main=b["B65-67 pre21-23 post24-25"]
years=[2021,2022,2023,2024,2025]
treat=[float(main[f"treat_{y}_pct"]) for y in years]
ctrl=[float(main[f"ctrl_{y}_pct"]) for y in years]
tn=[int(float(main[f"treat_{y}_n"])) for y in years]
cn=[int(float(main[f"ctrl_{y}_n"])) for y in years]
with open(os.path.join(ROOT,"results","fig1-data.csv"),"w",newline="") as f:
    wr=csv.writer(f); wr.writerow(["year","treated_pct","treated_n","comparator_pct","comparator_n"])
    for i,y in enumerate(years): wr.writerow([y,treat[i],tn[i],ctrl[i],cn[i]])
specs=["B65-67 pre21-23 post2024","B65-67 pre21-23 post2025","B65-67 pre21-23 post24-25",
       "B65-67 pre21-22 post2025 excl2023","D both65-67 pre21-23 post2025"]
labels=["2024 only","2025 only","2024-25 pooled","2025, excl. 2023 pre","2025, age-matched comparator"]
fig,axes=plt.subplots(1,2,figsize=(11,4.6),gridspec_kw={"width_ratios":[1.15,1]})
ax=axes[0]
ax.plot(years,treat,marker="o",lw=2.5,color="#0072B2",label="Part D, age 65-67 (treated reconstruction B)")
ax.plot(years,ctrl,marker="s",lw=2.5,ls="--",color="#D55E00",label="Private insurance, age 62-67 (comparator)")
for x,y in zip(years,treat): ax.annotate(f"{y:.2f}",(x,y),textcoords="offset points",xytext=(0,8),ha="center",fontsize=9)
for x,y in zip(years,ctrl): ax.annotate(f"{y:.2f}",(x,y),textcoords="offset points",xytext=(0,-16),ha="center",fontsize=9)
ax.set_xlabel("NHIS year"); ax.set_ylabel("Cost-related nonadherence (%)")
ax.set_title("A. Rates by year [core]",loc="left",fontsize=12)
ax.set_xticks(years); ax.set_ylim(0,13); ax.grid(axis="y",alpha=.3); ax.legend(fontsize=8.5,frameon=False,loc="upper left")
ax=axes[1]
for i,(s,lab) in enumerate(zip(specs,labels)):
    r=b[s]; est=float(r["adj_pp"]); lo=float(r["ci_lo"]); hi=float(r["ci_hi"])
    ax.errorbar(est,i,xerr=[[est-lo],[hi-est]],fmt="o",color="#0072B2",ecolor="#0072B2",capsize=4,lw=2)
    ax.annotate(f"{est:+.2f} [{lo:+.2f}, {hi:+.2f}]",(hi,i),textcoords="offset points",xytext=(6,0),va="center",fontsize=9)
ax.axvline(0,color="black",lw=1)
ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels,fontsize=9); ax.invert_yaxis()
ax.set_xlabel("Difference-in-differences (percentage points, 95% CI)")
ax.set_title("B. Estimates by post year / comparator [core]",loc="left",fontsize=12)
ax.set_xlim(-8,16); ax.grid(axis="x",alpha=.3)
fig.tight_layout()
fig.savefig(os.path.join(ROOT,"figures","fig1-ira-did-fragility.png"),dpi=200)
fig.savefig(os.path.join(ROOT,"figures","fig1-ira-did-fragility.pdf"))
print("wrote figure + fig1-data.csv")
