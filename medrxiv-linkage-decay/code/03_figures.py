#!/usr/bin/env python3
"""Figure 1 from results/results.json; writes results/fig1-data.csv."""
import csv, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d=json.load(open(os.path.join(ROOT,"results","results.json")))
years=[2021,2022,2023,2024]
raw=[100*d["cohorts"][str(y)]["raw_rate"] for y in years]
corr=[100*d["cohorts"][str(y)]["corrected_sens_adj"] for y in years]
lo=[100*d["cohorts"][str(y)]["corrected_ci95_bootstrap"][0] for y in years]
hi=[100*d["cohorts"][str(y)]["corrected_ci95_bootstrap"][1] for y in years]
ns=[d["cohorts"][str(y)]["n_cohort"] for y in years]
with open(os.path.join(ROOT,"results","fig1-data.csv"),"w",newline="") as f:
    wr=csv.writer(f); wr.writerow(["cohort","n","raw_published_field_pct","corrected_pct","corrected_ci95_lo","corrected_ci95_hi"])
    for i,y in enumerate(years): wr.writerow([y,ns[i],round(raw[i],2),round(corr[i],2),round(lo[i],2),round(hi[i],2)])
fig,ax=plt.subplots(figsize=(9,5))
x=range(len(years)); wdt=0.38
b1=ax.bar([i-wdt/2 for i in x],raw,wdt,color="#D55E00",label="API published field (raw)")
b2=ax.bar([i+wdt/2 for i in x],corr,wdt,color="#0072B2",label="Sensitivity-adjusted estimate")
ax.errorbar([i+wdt/2 for i in x],corr,yerr=[[c-l for c,l in zip(corr,lo)],[h-c for c,h in zip(corr,hi)]],
            fmt="none",ecolor="black",capsize=4,lw=1.5)
for bars in (b1,b2):
    for bar in bars:
        ax.annotate(f"{bar.get_height()+1e-6:.1f}%",(bar.get_x()+bar.get_width()/2,bar.get_height()),
                    textcoords="offset points",xytext=(0,4),ha="center",fontsize=10)
ax.set_xticks(list(x)); ax.set_xticklabels([f"{y}\nn={n:,}" for y,n in zip(years,ns)])
ax.set_ylabel("published-field rate / sensitivity-adjusted estimate (%)")
ax.set_xlabel("medRxiv cohort DOI-year = version-posted year (pull 2026-12-30; unequal follow-up)")
ax.set_title("Raw published field vs sensitivity-adjusted estimate [core]",loc="left",fontsize=13)
ax.set_ylim(0,88); ax.grid(axis="y",alpha=.3); ax.legend(frameon=False,fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(ROOT,"figures","fig1-medrxiv-linkage-decay.png"),dpi=200)
fig.savefig(os.path.join(ROOT,"figures","fig1-medrxiv-linkage-decay.pdf"))
print("wrote figure + fig1-data.csv")
