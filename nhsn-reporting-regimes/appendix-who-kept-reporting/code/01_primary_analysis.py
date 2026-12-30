#!/usr/bin/env python3
"""Appendix to nhsn-reporting-regimes: who kept reporting in 2024 voluntary period.
Selection/heterogeneity/falsification only; no per-100k or rescale re-claim.
Stdlib only. Pulls CDC Socrata ua7e-t2fy aggregates fresh; writes aggregates
only to results/ and an SVG figure. Raw rows held in memory / scratch only.
"""
import json, urllib.request, urllib.parse, statistics as st, csv, os, hashlib, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = ["weekendingdate","jurisdiction","numinptbeds","numinptbedsped","numicubeds",
 "numinptbedsocc","pctinptbedsocc","numinptbedshosprep","numinptbedsocchosprep",
 "totalconfc19newadm","totalconfflunewadm","totalconfrsvnewadm",
 "totalconfc19newadmhosprep","totalconfflunewadmhosprep","totalconfrsvnewadmhosprep",
 "totalconfc19newadmper100k","totalconfflunewadmper100k","totalconfrsvnewadmper100k"]
def pull():
    q = {"$select": ",".join(COLS),
         "$where": "weekendingdate between '2023-01-01T00:00:00' and '2025-12-31T00:00:00'",
         "$limit": "50000", "$order": "jurisdiction,weekendingdate"}
    url = "https://data.cdc.gov/resource/ua7e-t2fy.json?" + urllib.parse.urlencode(q)
    raw = urllib.request.urlopen(url, timeout=120).read()
    return json.loads(raw), hashlib.sha256(raw).hexdigest(), url

def f(r,k):
    v=r.get(k); return float(v) if v not in (None,"") else None
def med(xs): xs=[x for x in xs if x is not None]; return st.median(xs) if xs else None
def q(xs,p):
    xs=sorted(x for x in xs if x is not None)
    return xs[min(len(xs)-1,int(p*len(xs)))] if xs else None
def era(d):  # week-ending date
    if d <= "2024-04-27": return "mandated_pre"
    if d <= "2024-10-26": return "voluntary"
    return "mandated_post"
# clean era windows excluding straddle weeks for headline medians
def clean_era(d):
    if "2024-01-06" <= d <= "2024-04-27": return "mandated_pre"
    if "2024-05-11" <= d <= "2024-10-26": return "voluntary"
    if "2024-11-09" <= d <= "2025-02-22": return "mandated_post"
    return None

def main():
    rows, sha, url = pull()
    for r in rows: r["d"]=r["weekendingdate"][:10]
    usa=[r for r in rows if r["jurisdiction"]=="USA"]
    out={"pull_date":datetime.date.today().isoformat(),"source":"CDC Socrata ua7e-t2fy",
         "sha256_of_pull":sha,"n_rows":len(rows),
         "jurisdictions":sorted(set(r["jurisdiction"] for r in rows))}
    # --- national era medians: counts by pathogen + capacity series ---
    series={"beds_reporting":"numinptbedshosprep","covid_adm_reporting":"totalconfc19newadmhosprep",
            "flu_adm_reporting":"totalconfflunewadmhosprep","rsv_adm_reporting":"totalconfrsvnewadmhosprep",
            "beds_occ_reporting":"numinptbedsocchosprep"}
    eras={}
    for e in ["mandated_pre","voluntary","mandated_post"]:
        sub=[r for r in usa if clean_era(r["d"])==e]
        eras[e]={"weeks":len(sub)}
        for name,col in series.items(): eras[e][name]=med([f(r,col) for r in sub])
        eras[e]["inpt_beds_per_reporting_hosp"]=med([f(r,"numinptbeds")/f(r,"numinptbedshosprep") for r in sub if f(r,"numinptbeds") and f(r,"numinptbedshosprep")])
        eras[e]["icu_beds_per_reporting_hosp"]=med([f(r,"numicubeds")/f(r,"numinptbedshosprep") for r in sub if f(r,"numicubeds") and f(r,"numinptbedshosprep")])
        eras[e]["ped_bed_share"]=med([f(r,"numinptbedsped")/f(r,"numinptbeds") for r in sub if f(r,"numinptbedsped") and f(r,"numinptbeds")])
        eras[e]["pct_beds_occupied"]=med([f(r,"pctinptbedsocc") for r in sub])
        eras[e]["total_inpt_beds_reported"]=med([f(r,"numinptbeds") for r in sub])
        for p,col,hcol in [("covid","totalconfc19newadm","totalconfc19newadmhosprep"),
                           ("flu","totalconfflunewadm","totalconfflunewadmhosprep"),
                           ("rsv","totalconfrsvnewadm","totalconfrsvnewadmhosprep")]:
            eras[e][p+"_adm_per_reporting_hosp"]=med([f(r,col)/f(r,hcol) for r in sub if f(r,col) is not None and f(r,hcol)])
            eras[e][p+"_per100k"]=med([f(r,col.replace("newadm","newadmper100k")) for r in sub])
    out["usa_era_medians"]=eras
    def pct(a,b): return 100*(b/a-1) if a and b else None
    out["cliff_rebound_pct"]={k:{"cliff_pre_to_vol":pct(eras["mandated_pre"][k],eras["voluntary"][k]),
        "rebound_vol_to_post":pct(eras["voluntary"][k],eras["mandated_post"][k])} for k in series}
    out["selection_pct_vol_vs_pre"]={k:pct(eras["mandated_pre"][k],eras["voluntary"][k]) for k in
        ["inpt_beds_per_reporting_hosp","icu_beds_per_reporting_hosp","ped_bed_share","pct_beds_occupied","total_inpt_beds_reported"]}
    out["selection_pct_post_vs_vol"]={k:pct(eras["voluntary"][k],eras["mandated_post"][k]) for k in
        ["inpt_beds_per_reporting_hosp","icu_beds_per_reporting_hosp","ped_bed_share","pct_beds_occupied"]}
    # bed-coverage vs hospital-count coverage: share of mandated-era beds still reported
    out["bed_retention_vol"] = eras["voluntary"]["total_inpt_beds_reported"]/eras["mandated_pre"]["total_inpt_beds_reported"]
    out["hosp_retention_vol"] = eras["voluntary"]["beds_reporting"]/eras["mandated_pre"]["beds_reporting"]
    # --- state heterogeneity: retention = voluntary median / pre median (beds reporting), rebound ---
    states=[]
    for j in sorted(set(r["jurisdiction"] for r in rows)-{"USA"}):
        if j.startswith("Region"): continue
        sub=[r for r in rows if r["jurisdiction"]==j]
        pre=med([f(r,"numinptbedshosprep") for r in sub if clean_era(r["d"])=="mandated_pre"])
        vol=med([f(r,"numinptbedshosprep") for r in sub if clean_era(r["d"])=="voluntary"])
        post=med([f(r,"numinptbedshosprep") for r in sub if clean_era(r["d"])=="mandated_post"])
        if pre and pre>=5 and vol is not None:
            states.append({"jurisdiction":j,"pre":pre,"vol":vol,"post":post,
                           "retention":vol/pre,"rebound":(post/vol if vol else None)})
    ret=[s["retention"] for s in states]
    out["state_retention"]={"n_jurisdictions_pre_ge5":len(states),"median":med(ret),
        "q1":q(ret,.25),"q3":q(ret,.75),"min":min(ret),"max":max(ret),
        "n_lt_25pct":sum(1 for x in ret if x<0.25),"n_gt_75pct":sum(1 for x in ret if x>0.75),
        "lowest":sorted(states,key=lambda s:s["retention"])[:8],
        "highest":sorted(states,key=lambda s:-s["retention"])[:8],
        "rebound_median":med([s["rebound"] for s in states])}
    # state size-selection: beds/hosp vol vs pre, jurisdictions with both
    sel=[]
    for j in sorted(set(r["jurisdiction"] for r in rows)-{"USA"}):
        if j.startswith("Region"): continue
        sub=[r for r in rows if r["jurisdiction"]==j]
        def bph(e): return med([f(r,"numinptbeds")/f(r,"numinptbedshosprep") for r in sub
                                if clean_era(r["d"])==e and f(r,"numinptbeds") and f(r,"numinptbedshosprep")])
        a,b=bph("mandated_pre"),bph("voluntary")
        pre_n=med([f(r,"numinptbedshosprep") for r in sub if clean_era(r["d"])=="mandated_pre"])
        vol_n=med([f(r,"numinptbedshosprep") for r in sub if clean_era(r["d"])=="voluntary"])
        if a and b and pre_n and pre_n>=5 and vol_n: sel.append(b/a)
    out["state_beds_per_hosp_vol_over_pre"]={"n":len(sel),"median":med(sel),"q1":q(sel,.25),"q3":q(sel,.75),
        "share_gt_1":sum(1 for x in sel if x>1)/len(sel) if sel else None}
    # --- falsification: placebo steps, same calendar windows 2023 & 2025 (mandated) ---
    def step(year, m1,m2):  # median reporting 4 wks before vs after a date
        import datetime as dt
        c=dt.date.fromisoformat(f"{year}-{m1}")
        before=[f(r,"numinptbedshosprep") for r in usa if c-dt.timedelta(28)<=dt.date.fromisoformat(r["d"])<c]
        after=[f(r,"numinptbedshosprep") for r in usa if c+dt.timedelta(7)<=dt.date.fromisoformat(r["d"])<c+dt.timedelta(35)]
        return {"before":med(before),"after":med(after),"pct":pct(med(before),med(after))}
    out["placebo_steps"]={
      "2023_may_mandated":step(2023,"05-01",""), "2023_nov_mandated":step(2023,"11-01",""),
      "2025_may_mandated":step(2025,"05-01",""), "2025_nov_mandated":step(2025,"11-01",""),
      "2024_may_real":step(2024,"05-01",""), "2024_nov_real":step(2024,"11-01","")}
    # weekly USA series aggregate for figure (dates + 3 series)
    fig=[{"week":r["d"],"beds_reporting":f(r,"numinptbedshosprep"),
          "beds_per_hosp":(f(r,"numinptbeds")/f(r,"numinptbedshosprep") if f(r,"numinptbeds") and f(r,"numinptbedshosprep") else None),
          "rsv_reporting":f(r,"totalconfrsvnewadmhosprep"),
          "covid_reporting":f(r,"totalconfc19newadmhosprep")}
         for r in sorted(usa,key=lambda r:r["d"]) if "2024-01-01"<=r["d"]<="2025-03-31"]
    os.makedirs(f"{ROOT}/results",exist_ok=True); os.makedirs(f"{ROOT}/figures",exist_ok=True)
    with open(f"{ROOT}/results/summary.json","w") as fh: json.dump(out,fh,indent=1)
    with open(f"{ROOT}/results/state_retention.csv","w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=["jurisdiction","pre_median_reporting","vol_median_reporting","post_median_reporting","retention","rebound"])
        w.writeheader()
        for s in sorted(states,key=lambda s:s["retention"]):
            w.writerow({"jurisdiction":s["jurisdiction"],"pre_median_reporting":s["pre"],
              "vol_median_reporting":s["vol"],"post_median_reporting":s["post"],
              "retention":round(s["retention"],3),"rebound":round(s["rebound"],2) if s["rebound"] else ""})
    with open(f"{ROOT}/results/fig1-data.csv","w",newline="") as fh:
        w=csv.DictWriter(fh,fieldnames=list(fig[0].keys())); w.writeheader(); w.writerows(fig)
    with open(f"{ROOT}/results/key_table.csv","w",newline="") as fh:
        w=csv.writer(fh); w.writerow(["series","mandated_pre_median","voluntary_median","mandated_post_median","cliff_pct","rebound_pct"])
        for k in list(series)+["inpt_beds_per_reporting_hosp","pct_beds_occupied"]:
            w.writerow([k,eras["mandated_pre"][k],eras["voluntary"][k],eras["mandated_post"][k],
                        round(pct(eras["mandated_pre"][k],eras["voluntary"][k]),1),
                        round(pct(eras["voluntary"][k],eras["mandated_post"][k]),1)])
    with open(f"{ROOT}/results/placebo_steps.csv","w",newline="") as fh:
        w=csv.writer(fh); w.writerow(["window","before_median_reporting","after_median_reporting","step_pct"])
        for k,v in out["placebo_steps"].items(): w.writerow([k,v["before"],v["after"],round(v["pct"],2)])
    with open(f"{ROOT}/results/selection_summary.csv","w",newline="") as fh:
        w=csv.writer(fh); w.writerow(["measure","value"])
        w.writerow(["beds_per_reporting_hosp_pre",round(eras["mandated_pre"]["inpt_beds_per_reporting_hosp"],1)])
        w.writerow(["beds_per_reporting_hosp_voluntary",round(eras["voluntary"]["inpt_beds_per_reporting_hosp"],1)])
        w.writerow(["beds_per_hosp_change_pct",round(out["selection_pct_vol_vs_pre"]["inpt_beds_per_reporting_hosp"],1)])
        w.writerow(["bed_retention",round(out["bed_retention_vol"],3)])
        w.writerow(["hospital_retention",round(out["hosp_retention_vol"],3)])
        w.writerow(["state_beds_per_hosp_ratio_median",round(out["state_beds_per_hosp_vol_over_pre"]["median"],3)])
        w.writerow(["state_beds_per_hosp_ratio_q1",round(out["state_beds_per_hosp_vol_over_pre"]["q1"],3)])
        w.writerow(["state_beds_per_hosp_ratio_q3",round(out["state_beds_per_hosp_vol_over_pre"]["q3"],3)])
        w.writerow(["state_beds_per_hosp_ratio_n",out["state_beds_per_hosp_vol_over_pre"]["n"]])
        w.writerow(["state_beds_per_hosp_share_gt_1",round(out["state_beds_per_hosp_vol_over_pre"]["share_gt_1"],3)])
        w.writerow(["pct_beds_occupied_pre",eras["mandated_pre"]["pct_beds_occupied"]])
        w.writerow(["pct_beds_occupied_voluntary",eras["voluntary"]["pct_beds_occupied"]])
        w.writerow(["pct_beds_occupied_post",eras["mandated_post"]["pct_beds_occupied"]])
    # headline asserts (tolerances allow CDC backfill)
    sr=out["state_retention"]; assert abs(sr["median"]-0.36)<0.03 and sr["n_jurisdictions_pre_ge5"]>=50, sr
    assert sr["min"]<0.05 and sr["max"]>0.90 and sr["n_lt_25pct"]>=10 and sr["n_gt_75pct"]>=3, sr
    assert abs(out["selection_pct_vol_vs_pre"]["inpt_beds_per_reporting_hosp"])<10
    assert all(abs(out["placebo_steps"][k]["pct"])<2 for k in out["placebo_steps"] if "mandated" in k)
    assert out["placebo_steps"]["2024_may_real"]["pct"]<-40 and out["placebo_steps"]["2024_nov_real"]["pct"]>100
    print("HEADLINE_ASSERTS=PASS")
    make_fig(fig, eras)
    print(json.dumps({k:out[k] for k in ["cliff_rebound_pct","selection_pct_vol_vs_pre",
        "bed_retention_vol","hosp_retention_vol","state_retention","state_beds_per_hosp_vol_over_pre",
        "placebo_steps"]},indent=1,default=str))
    print("USA_ERA",json.dumps(eras,indent=1))

def make_fig(fig, eras):
    W,H=900,520
    def panel(y0,h,vals,color,label,ymax):
        pts=[]
        for i,v in enumerate(vals):
            if v is None: continue
            x=70+i*(W-100)/max(1,len(vals)-1); y=y0+h-(v/ymax)*h; pts.append(f"{x:.1f},{y:.1f}")
        return (f'<text x="70" y="{y0-8}" font-size="14" fill="currentColor">{label}</text>'
                f'<polyline fill="none" stroke="{color}" stroke-width="2" points="{" ".join(pts)}"/>')
    # voluntary shading x-range approx by index
    idx=[i for i,r in enumerate(fig) if "2024-05-11"<=r["week"]<="2024-10-26"]
    x1=70+idx[0]*(W-100)/(len(fig)-1); x2=70+idx[-1]*(W-100)/(len(fig)-1)
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img">
<rect width="100%" height="100%" fill="white"/>
<rect x="{x1:.0f}" y="30" width="{x2-x1:.0f}" height="440" fill="#f2d7d5" opacity="0.6"/>
<text x="{x1+4:.0f}" y="48" font-size="12">voluntary 1 May–31 Oct 2024</text>
{panel(60,180,[r["beds_reporting"] for r in fig],"#1f6f8b","Hospitals reporting inpatient beds (USA, weekly)",6000)}
{panel(300,180,[r["beds_per_hosp"] for r in fig],"#b3541e","Inpatient beds per reporting hospital (size of reporters)",260)}
<text x="70" y="505" font-size="12">Weeks ending Jan 2024–Mar 2025. Source: CDC NHSN ua7e-t2fy. Aggregates only.</text></svg>'''
    open(f"{ROOT}/figures/fig1-cliff-selection.svg","w").write(svg)

if __name__=="__main__": main()
