#!/usr/bin/env python3
"""Fresh CMS pull, No-list individual re-query (per-facility conditioned
queries + Hospital General flag + downloadable CSV if exposed), descriptive rerun.
Aggregates only in summary.json. No publish."""
import json, math, os, hashlib, urllib.request, urllib.parse, collections
import numpy as np, pandas as pd
from scipy import stats

HERE=os.path.dirname(os.path.abspath(__file__))
BASE="https://data.cms.gov/provider-data/api/1/datastore/query/{}/0?limit=1000&offset={}"
def get_json(url):
    req=urllib.request.Request(url)  # custom UA -> 403 (D2 finding)
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)
def pull(ds):
    rows,off=[],[]
    off=0
    while True:
        p=get_json(BASE.format(ds,off)); b=p.get("results",[]); rows+=b
        print(ds,off,len(b),len(rows),"count",p.get("count"))
        if len(b)<1000: break
        off+=1000
    return pd.DataFrame(rows).astype(str)

mat=pull("nrdb-3fcy"); gen=pull("xubh-q36u")
for name,df in [("maternal",mat),("general",gen)]:
    h=hashlib.sha256(pd.util.hash_pandas_object(df,index=True).values.tobytes()).hexdigest()[:16]
    print(name,df.shape,"hash16",h)
mat["score_num"]=pd.to_numeric(mat["score"],errors="coerce")
mat["sample_num"]=pd.to_numeric(mat["sample"],errors="coerce")
sm7=mat[mat.measure_id=="SM_7"].set_index("facility_id")["score"]
counts=sm7.value_counts().to_dict(); print("SM7",counts)
print("periods",mat.groupby(["measure_id","start_date","end_date"]).size().to_dict())
yes_ids=sorted(sm7[sm7=="Yes"].index); no_ids=sorted(sm7[sm7=="No"].index)
print(f"Yes {len(yes_ids)} No {len(no_ids)} pass {100*len(yes_ids)/(len(yes_ids)+len(no_ids)):.2f}%")

d2_no=[]  # D2 identity check omitted in package (local path); D3 verified 53/53
# --- Hand-verify 1: per-facility conditioned query on nrdb-3fcy (SM_7 row) ---
def conditioned(ds, fid):
    q=urllib.parse.urlencode({
        "conditions[0][property]":"facility_id","conditions[0][value]":fid,"conditions[0][operator]":"=",
        "conditions[1][property]":"measure_id","conditions[1][value]":"SM_7","conditions[1][operator]":"=",
        "limit":10})
    url=f"https://data.cms.gov/provider-data/api/1/datastore/query/{ds}/0?{q}"
    return url, get_json(url).get("results",[])

verify=[]
for fid in no_ids:
    url,res=conditioned("nrdb-3fcy",fid)
    scores=[r.get("score") for r in res]
    verify.append({"facility_id":fid,"conditioned_sm7_scores":"|".join(map(str,scores)),
                   "n_rows":len(res),"match_No": scores==["No"]})
    print("verify",fid,scores)
vdf=pd.DataFrame(verify)
print("conditioned match",vdf.match_No.sum(),"/",len(vdf))

# --- Hand-verify 2: Hospital General flag for No ids (expect blank, never Y) ---
gen_i=gen.set_index("facility_id")
flag_col=[c for c in gen.columns if "birthing" in c.lower()]
print("flag cols",flag_col)
flag_vals={}
for fid in no_ids:
    flag_vals[fid]= gen_i.loc[fid,flag_col[0]] if fid in gen_i.index and flag_col else "ABSENT"
print("No-id general flag census",collections.Counter(flag_vals.values()))
yes_flag=collections.Counter(gen_i.reindex(yes_ids)[flag_col[0]].fillna("nan").tolist()) if flag_col else {}
print("Yes-id general flag census",yes_flag)
print("general flag overall",gen[flag_col[0]].value_counts(dropna=False).to_dict() if flag_col else None)

# --- Hand-verify 3: metastore metadata + downloadable distribution ---
meta_url="https://data.cms.gov/provider-data/api/1/metastore/schemas/dataset/items/nrdb-3fcy?show-reference-ids=false"
dist_info={}
try:
    meta=get_json(meta_url)
    dist_info={"title":meta.get("title"),"modified":meta.get("modified"),
               "distributions":[{"title":d.get("title"),"downloadURL":d.get("downloadURL"),"mediaType":d.get("mediaType")} for d in meta.get("distribution",[])]}
    print("metastore",json.dumps(dist_info)[:2000])
except Exception as e:
    dist_info={"error":str(e)}; print("metastore err",e)

csv_check={"attempted":False}
for d in dist_info.get("distributions",[]):
    u=d.get("downloadURL") or ""
    if u.lower().endswith(".csv"):
        csv_check={"attempted":True,"url":u}
        try:
            req=urllib.request.Request(u)
            with urllib.request.urlopen(req,timeout=120) as r:
                raw=r.read()
            csv_check["bytes"]=len(raw); csv_check["sha256"]=hashlib.sha256(raw).hexdigest()
            import io
            cdf=pd.read_csv(io.BytesIO(raw),dtype=str,low_memory=False)
            csv_check["shape"]=list(cdf.shape); csv_check["cols"]=list(cdf.columns)[:20]
            # normalise col names
            cols={c.lower().replace(" ","_"):c for c in cdf.columns}
            print("csv cols",cols)
            fid_c=cols.get("facility_id") or cols.get("facilityid")
            meas_c=cols.get("measure_id") or cols.get("measureid")
            score_c=cols.get("score")
            if fid_c and meas_c and score_c:
                sm=cdf[cdf[meas_c]=="SM_7"]
                csv_no=sorted(sm[sm[score_c]=="No"][fid_c].astype(str).str.zfill(6))
                csv_yes=sorted(sm[sm[score_c]=="Yes"][fid_c].astype(str).str.zfill(6))
                csv_check.update({"csv_yes":len(csv_yes),"csv_no":len(csv_no),
                    "no_overlap_api":len(set(csv_no)&set(no_ids)),
                    "yes_overlap_api":len(set(csv_yes)&set(yes_ids))})
        except Exception as e:
            csv_check["error"]=str(e)
        break
print("csv_check",csv_check)

# --- Descriptive rerun ---
def wilson(k,n):
    if n==0: return [None,None]
    z=1.959964;p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [round(100*(c-h),1),round(100*(c+h),1)]
out={"sm7_counts":{k:int(v) for k,v in counts.items()},
 "pass_rate_pct":round(100*len(yes_ids)/(len(yes_ids)+len(no_ids)),2),
 
 "conditioned_verify_match":int(vdf.match_No.sum()),"conditioned_verify_n":len(vdf),
 "no_general_flag_census":dict(collections.Counter(flag_vals.values())),
 "yes_general_flag_census":{str(k):int(v) for k,v in yes_flag.items()},
 "metastore":dist_info,"csv_check":csv_check,"measures":{}}
for mid in ["PC_07b","PC_07a","PC_02"]:
    d=mat[mat.measure_id==mid].copy(); d["sm7"]=d.facility_id.map(sm7)
    sc=d[d.score_num.notna()]
    m={"rows":len(d),"scored":len(sc),"groups":{}}
    for g in ["Yes","No","Not Available"]:
        ga=d[d.sm7==g]; gs=sc[sc.sm7==g]
        bot=int((gs.category=="Bottom Performer").sum()); top=int((gs.category=="Top Performer").sum())
        m["groups"][g]={"rows":len(ga),"scored":len(gs),
          "coverage_pct":round(100*len(gs)/len(ga),1) if len(ga) else None,
          "bottom":bot,"bottom_pct":round(100*bot/len(gs),1) if len(gs) else None,
          "bottom_wilson95":wilson(bot,len(gs)),
          "top":top,"top_pct":round(100*top/len(gs),1) if len(gs) else None,
          "median":float(gs.score_num.median()) if len(gs) else None,
          "p10":float(gs.score_num.quantile(.1)) if len(gs) else None,
          "p25":float(gs.score_num.quantile(.25)) if len(gs) else None,
          "p75":float(gs.score_num.quantile(.75)) if len(gs) else None,
          "p90":float(gs.score_num.quantile(.9)) if len(gs) else None,
          "median_volume":float(gs.sample_num.median()) if len(gs) else None}
    yes,no=sc[sc.sm7=="Yes"],sc[sc.sm7=="No"]
    if mid.startswith("PC_07"):
        tab=[[int((yes.category=="Bottom Performer").sum()),int((yes.category!="Bottom Performer").sum())],
             [int((no.category=="Bottom Performer").sum()),int((no.category!="Bottom Performer").sum())]]
        orr,p=stats.fisher_exact(tab)
        u,pu=stats.mannwhitneyu(yes.score_num,no.score_num)
        allbot=int((sc.category=="Bottom Performer").sum())
        m.update({"fisher_table_yes_no_bottom_not":tab,"fisher_OR":round(float(orr),2),"fisher_p":round(float(p),3),
          "mwu_p":round(float(pu),3),"P_yes_score_lower":round(float(1-u/(len(yes)*len(no))),3),
          "all_scored_bottom":allbot,"all_scored_bottom_pct":round(100*allbot/len(sc),1),
          "bottom_and_yes":tab[0][0],"pct_of_bottom_labelled":round(100*tab[0][0]/allbot,1),
          "yes_share_scored_pct":round(100*len(yes)/len(sc),1)})
        # volume bins all/yes/no bottom%
        bins=[0,249,499,999,1999,np.inf]; labels=["<250","250-499","500-999","1000-1999",">=2000"]
        sc2=sc.copy(); sc2["vb"]=pd.cut(sc2.sample_num,bins=bins,labels=labels)
        m["volume_bins"]={}
        for b in labels:
            m["volume_bins"][b]={}
            for gname,sub in [("all",sc2[sc2.vb==b]),("Yes",sc2[(sc2.vb==b)&(sc2.sm7=="Yes")]),("No",sc2[(sc2.vb==b)&(sc2.sm7=="No")])]:
                bb=int((sub.category=="Bottom Performer").sum())
                m["volume_bins"][b][gname]={"n":len(sub),"bottom":bb,
                    "bottom_pct":round(100*bb/len(sub),1) if len(sub) else None}
    else:
        u,pu=stats.mannwhitneyu(yes.score_num,no.score_num)
        m.update({"mwu_p":round(float(pu),3),"P_yes_lower":round(float(1-u/(len(yes)*len(no))),3),
          "yes_ge30_pct":round(100*(yes.score_num>=30).mean(),1),"no_ge30_pct":round(100*(no.score_num>=30).mean(),1)})
    out["measures"][mid]=m
    print(mid,json.dumps(m)[:1500])

# No-group composition aggregates (states/ownership/type) - no names
no_gen=gen_i.reindex(no_ids)
out["no_composition"]={
 "states":mat[mat.facility_id.isin(no_ids)].drop_duplicates("facility_id").state.value_counts().to_dict(),
 "ownership":no_gen.hospital_ownership.value_counts(dropna=False).astype(int).to_dict() if "hospital_ownership" in no_gen else {},
 "type":no_gen.hospital_type.value_counts(dropna=False).astype(int).to_dict() if "hospital_type" in no_gen else {},
 "in_general":int(no_gen.hospital_ownership.notna().sum()) if "hospital_ownership" in no_gen else 0}
# aggregates only: facility-id verification list intentionally not written
with open(os.path.join(HERE,"..","results","summary.json"),"w") as f: json.dump(out,f,indent=1,default=str)
print(json.dumps(out,indent=1,default=str)[:6000])
print("DONE")

# --- Headline asserts (CY2025 vintage frozen 2026-12-30; CMS refresh may legitimately change these) ---
pc=out["measures"]["PC_07b"]
assert out["sm7_counts"].get("Yes")==2242 and out["sm7_counts"].get("No")==53, out["sm7_counts"]
assert out["pass_rate_pct"]==97.69
assert out["conditioned_verify_match"]==53 and out["conditioned_verify_n"]==53
assert pc["groups"]["Yes"]["bottom"]==571 and pc["groups"]["Yes"]["scored"]==2174
assert pc["all_scored_bottom"]==596 and pc["all_scored_bottom_pct"]==25.3
assert pc["pct_of_bottom_labelled"]==95.8
print("HEADLINE_ASSERTS=PASS")
# aggregates.csv regenerated from summary structure
import csv as _csv
with open(os.path.join(HERE,"..","results","aggregates.csv"),"w",newline="") as f:
    w=_csv.writer(f); w.writerow(["measure","sm7_group","rows","scored","coverage_pct","bottom_n","bottom_pct","top_n","top_pct","median","p10","p90","median_volume"])
    for mid,m in out["measures"].items():
        for g,gv in m["groups"].items():
            w.writerow([mid,g,gv["rows"],gv["scored"],gv["coverage_pct"],gv["bottom"],gv["bottom_pct"],gv["top"],gv["top_pct"],gv["median"],gv["p10"],gv["p90"],gv["median_volume"]])
print("AGGREGATES_WRITTEN")
