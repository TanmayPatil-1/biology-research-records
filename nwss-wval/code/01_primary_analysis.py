#!/usr/bin/env python3
"""Stdlib-only: recompute headline tables from bundled aggregates; assert."""
import csv, json, statistics, os, math
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rows(p):
    with open(os.path.join(ROOT,p),newline="") as f: return list(csv.DictReader(f))
def q(vals,p):
    s=sorted(vals); i=(len(s)-1)*p; lo,hi=math.floor(i),math.ceil(i)
    return s[lo] if lo==hi else s[lo]*(hi-i)+s[hi]*(i-lo)
dist={r["pathogen"]:r for r in rows("aggregates/distribution.csv")}
wk=[r for r in rows("aggregates/weekly_national.csv") if r["week_end"]>="2024-01-01"]
sw=sum((rows(f"aggregates/state_week_2024plus_n5_{t}.csv") for t in ("flu","rsv","sars2")),[])  # split by pathogen for file-size limits; same rows
out={}
for p in dist:
    w=[r for r in wk if r["pathogen_target"]==p]; s=[r for r in sw if r["pathogen_target"]==p]
    mm=[float(r["mean_med"]) for r in w]; pw=[float(r["popw_med"]) for r in w]
    pin=[r for r in w if float(r["median"])==1.0]
    out[p]=dict(
      n=int(dist[p]["n"]), share_eq1_pct=float(dist[p]["share_eq1_pct"]),
      share_lt1_pct=float(dist[p]["share_lt1_pct"]), max=float(dist[p]["max"]),
      weeks_2024plus=len(w), mean_med_median=statistics.median(mm),
      mean_med_p90=q(mm,.9), popw_med_p90=q(pw,.9),
      top1pct_share_median_pct=statistics.median([float(r["top1pct_share_pct"]) for r in w]),
      top1pct_share_p90_pct=q([float(r["top1pct_share_pct"]) for r in w],.9),
      pinned_weeks=len(pin), pinned_pct=100*len(pin)/len(w),
      pinned_vh_share_median_pct=statistics.median([float(r["share_vh_pct"]) for r in pin]) if pin else None,
      pinned_vh_share_max_pct=max([float(r["share_vh_pct"]) for r in pin],default=None),
      weekly_mean_cat_ne_median_pct=100*sum(r["mean_cat"]!=r["median_cat"] for r in w)/len(w),
      weekly_mean_vh_median_not_pct=100*sum(r["mean_cat"]=="Very High" and r["median_cat"]!="Very High" for r in w)/len(w),
      state_weeks=len(s),
      state_mean_cat_ne_median_pct=100*sum(r["mean_cat"]!=r["median_cat"] for r in s)/len(s),
      state_mean_vh_median_vl_low_pct=100*sum(r["mean_cat"]=="Very High" and r["median_cat"] in("Very Low","Low") for r in s)/len(s),
      state_mean_cat_ge2_above_median_pct=100*sum({"Very Low":0,"Low":1,"Moderate":2,"High":3,"Very High":4}[r["mean_cat"]]-{"Very Low":0,"Low":1,"Moderate":2,"High":3,"Very High":4}[r["median_cat"]]>=2 for r in s)/len(s),
      state_mean_med_max=max(float(r["mean"])/float(r["median"]) for r in s),
    )
# recent week example
recent=[r for r in wk if r["week_end"]=="2026-12-19"]
out["_recent_2026_12_19"]={r["pathogen_target"]:dict(n=int(float(r["n"])),median=float(r["median"]),mean=float(r["mean"]),popw_mean=float(r["popw_mean"]),share_eq1_pct=float(r["share_eq1_pct"]),share_vh_pct=float(r["share_vh_pct"]),max=float(r["max"]),mean_drop_top1=float(r["mean_drop_top1"]),wins99_mean=float(r["wins99_mean"])) for r in recent}
pull=json.load(open(os.path.join(ROOT,"aggregates/pull_summary.json"))); out["_pull"]=pull
os.makedirs(os.path.join(ROOT,"results"),exist_ok=True)
json.dump(out,open(os.path.join(ROOT,"results/summary.json"),"w"),indent=1)
with open(os.path.join(ROOT,"results/table1_distribution.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["pathogen","n","share_eq1_pct","share_lt1_pct","max","pinned_weeks_2024plus","weeks_2024plus"])
    for p,v in out.items():
        if not p.startswith("_"): w.writerow([p,v["n"],round(v["share_eq1_pct"],2),round(v["share_lt1_pct"],2),v["max"],v["pinned_weeks"],v["weeks_2024plus"]])
with open(os.path.join(ROOT,"results/table2_naive_mean_damage.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["pathogen","weekly_mean_med_p90","popw_med_p90","weekly_mean_cat_ne_median_pct","state_weeks","state_mean_cat_ne_median_pct","state_mean_cat_ge2_above_median_pct","state_mean_vh_median_vl_low_pct"])
    for p,v in out.items():
        if not p.startswith("_"): w.writerow([p,round(v["mean_med_p90"],1),round(v["popw_med_p90"],1),round(v["weekly_mean_cat_ne_median_pct"],1),v["state_weeks"],round(v["state_mean_cat_ne_median_pct"],1),round(v["state_mean_cat_ge2_above_median_pct"],1),round(v["state_mean_vh_median_vl_low_pct"],2)])
# Figure 1 (PNG) is generated separately by code/03_make_figure.py (matplotlib).
flu,rsv,cov=out["Influenza A virus"],out["RSV"],out["SARS-CoV-2"]
# asserts (headline values, tolerance for rounding)
assert abs(flu["share_eq1_pct"]-57.23)<0.05 and abs(rsv["share_eq1_pct"]-59.14)<0.05
assert abs(rsv["max"]/2.6635e21-1)<0.01
assert abs(flu["mean_med_p90"]-61.1)<1.0 and abs(rsv["mean_med_p90"]-32.4)<1.0
assert pull["rows"]==603133 and pull["mismatch"]==0
assert 18 < flu["state_mean_cat_ne_median_pct"] < 20
assert 31 < rsv["state_mean_cat_ne_median_pct"] < 34
assert 33 < cov["state_mean_cat_ne_median_pct"] < 36
print(json.dumps(out,indent=1)); print("HEADLINE_ASSERTS=PASS"); print("REPRODUCE_STATUS=AGGREGATES_ONLY")
