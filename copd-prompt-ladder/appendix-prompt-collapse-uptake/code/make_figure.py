"""Regenerate fig1 from packaged aggregates only (no participant data)."""
import csv, collections, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
agg = list(csv.DictReader(open(os.path.join(ROOT,"results/aggregates.csv"))))
cen = list(csv.DictReader(open(os.path.join(ROOT,"results/census.csv"))))
def get(c,d):
    r=[x for x in agg if x["cycle"]==c and x["age"]=="20+" and x["definition"]==d][0]
    return float(r["pct_or_pp"]), float(r["se"])
fig, axes = plt.subplots(1,2, figsize=(11,4.6), gridspec_kw={"width_ratios":[1,1.25]})
counts = collections.Counter(r["code"] for r in cen)
labels = ["Naive\npooled-trend","Acknowledged-\nonly","Harmonised","Unstated\n(not misuse)"]
vals = [counts["naive"],counts["acknowledged-only"],counts["harmonised"],counts["unstated"]]
bars = axes[0].bar(labels, vals, color=["#b2182b","#ef8a62","#2166ac","#969696"], edgecolor="black")
for b,v in zip(bars,vals): axes[0].text(b.get_x()+b.get_width()/2, v+0.25, str(v), ha="center", fontsize=13, fontweight="bold")
axes[0].set_ylim(0,11); axes[0].set_ylabel("Papers", fontsize=12)
axes[0].set_title("Literature census (22 codable)\nnaive = 9/19 classifiable (47.4%)", fontsize=12)
axes[0].tick_params(labelsize=10)
pts = [("2013–14\ntwo prompts",)+get("2013-14","pre_GK"),("2013–14\nthree prompts",)+get("2013-14","plus_GKO"),
       ("2017–18\ntwo prompts",)+get("2017-18","pre_GK"),("2017–18\nthree prompts",)+get("2017-18","plus_GKO"),
       ("2021–23\none combined\nprompt*",)+get("2021-23","comb_P")]
for i,(lab,p,se) in enumerate(pts):
    axes[1].errorbar(i,p,yerr=se,fmt="o",ms=9,color="#2166ac",ecolor="black",capsize=5,lw=2)
    axes[1].text(i,p+se+0.35,f"{p:.2f}%",ha="center",fontsize=11,fontweight="bold")
axes[1].axvline(3.5,color="#b2182b",ls="--",lw=2)
axes[1].set_xticks(range(len(pts))); axes[1].set_xticklabels([p[0] for p in pts],fontsize=10)
axes[1].set_ylim(0,12); axes[1].set_ylabel("% labelled (age 20+, SE whiskers)",fontsize=12)
axes[1].set_title("Label share by question set\n*period-confounded — not a trend",fontsize=12)
fig.tight_layout()
out=os.path.join(ROOT,"figures/fig1_collapse_uptake.png"); fig.savefig(out,dpi=200); print("wrote",out)
