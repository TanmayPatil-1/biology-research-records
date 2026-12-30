#!/usr/bin/env python3
"""Regenerate aggregates/ aggregates from a fresh Socrata pull of atcp-73re.
Raw rows are held outside this package only (never bundled).
Requires pandas/numpy/requests. Set NWSS_CACHE to a pre-downloaded CSV
to skip the pull. Writes aggregates into this package's aggregates/ folder.
"""
import pandas as pd, numpy as np, json, hashlib, os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import os as _os, requests as _rq
import tempfile as _tf
_cache=_os.environ.get(
    "NWSS_CACHE", os.path.join(_tf.gettempdir(), "nwss_atcp73re_fresh.csv"))
if not _os.path.exists(_cache):
    _cols="state_territory,site,population_served,source,week_end,site_wval,site_wval_category,pathogen_target,date_included_in_wval"
    _frames,_off=[],0
    while True:
        _r=_rq.get("https://data.cdc.gov/resource/atcp-73re.json",params={"$select":_cols,"$limit":50000,"$offset":_off,"$order":"week_end,pathogen_target,site"},timeout=180); _r.raise_for_status(); _j=_r.json()
        if not _j: break
        _frames.append(pd.DataFrame(_j)); _off+=len(_j); print(_off,flush=True)
        if len(_j)<50000: break
    pd.concat(_frames,ignore_index=True).to_csv(_cache,index=False)
df=pd.read_csv(_cache,dtype={"site":str})
df["week_end"]=pd.to_datetime(df.week_end); df["wval"]=pd.to_numeric(df.site_wval); df["pop"]=pd.to_numeric(df.population_served,errors="coerce")
THR={"SARS-CoV-2":[2.6,4.9,7.9,11.6],"Influenza A virus":[2.4,5.5,10.2,15.6],"RSV":[1.7,3.4,5.4,8.1]}
CATS=["Very Low","Low","Moderate","High","Very High"]
def cat(p,v):
 for i,t in enumerate(THR[p]):
  if v<=t: return CATS[i]
 return "Very High"
# distribution + source detail
rows=[]
for p,g in df.groupby("pathogen_target"):
 a=g.wval.values
 rows.append(dict(pathogen=p,n=len(a),n_sites=g.site.nunique(),week_min=str(g.week_end.min().date()),week_max=str(g.week_end.max().date()),min=a.min(),median=np.median(a),p90=np.quantile(a,.9),p99=np.quantile(a,.99),p999=np.quantile(a,.999),max=a.max(),mean=a.mean(),share_eq1_pct=100*(a==1).mean(),share_lt1_pct=100*(a<1).mean(),share_near1_excl_eq1_pct=100*(((a>0.9)&(a<1.1))&(a!=1)).mean(),share_gt_vh_pct=100*(a>THR[p][-1]).mean(),n_gt100=int((a>100).sum()),n_gt1000=int((a>1000).sum()),ln_max=np.log(a.max())))
pd.DataFrame(rows).to_csv(f"{P}/aggregates/distribution.csv",index=False)
bys=df.groupby(["pathogen_target","source"]).agg(n=("wval","size"),share_eq1_pct=("wval",lambda s:100*(s==1).mean()),share_lt1_pct=("wval",lambda s:100*(s<1).mean()),min=("wval","min"),max=("wval","max")).reset_index()
bys.to_csv(f"{P}/aggregates/by_source.csv",index=False)
byy=df.assign(year=df.week_end.dt.year).groupby(["pathogen_target","year"]).agg(n=("wval","size"),share_eq1_pct=("wval",lambda s:100*(s==1).mean()),share_lt1_pct=("wval",lambda s:100*(s<1).mean()),max=("wval","max")).reset_index()
byy.to_csv(f"{P}/aggregates/by_year.csv",index=False)
# category falsification
norm={c.lower():c for c in CATS}
df["cat_norm"]=df.site_wval_category.str.strip().str.lower().map(norm)
df["rule_cat"]=[cat(p,v) for p,v in zip(df.pathogen_target,df.wval)]
mismatch=int((df.cat_norm!=df.rule_cat).sum())
# weekly national
def weekly(g):
 a=g.wval.values; med=np.median(a); mean=a.mean(); k=max(1,int(.01*len(a))); srt=np.sort(a)
 pop=g["pop"].values; ok=~pd.isna(pop)&(pop>0); pw=np.average(a[ok],weights=pop[ok])
 cap=np.quantile(a,.99)
 pos=a[a>0]; geo=np.exp(np.log(pos).mean()) if len(pos) else np.nan
 return pd.Series(dict(n=len(a),median=med,mean=mean,popw_mean=pw,geomean_pos=geo,mean_med=mean/med,popw_med=pw/med,share_eq1_pct=100*(a==1).mean(),share_vh_pct=100*(a>THR[g.name[0]][-1]).mean(),top1pct_share_pct=100*srt[-k:].sum()/a.sum(),top1site_share_pct=100*srt[-1]/a.sum(),wins99_mean=np.minimum(a,cap).mean(),mean_drop_top1=srt[:-1].mean(),max=a.max(),p99=cap))
wk=df.groupby(["pathogen_target","week_end"]).apply(weekly).reset_index()
for c in ["median","mean","popw_mean","wins99_mean","geomean_pos"]:
 wk[c+"_cat"]=[cat(p,v) for p,v in zip(wk.pathogen_target,wk[c])]
wk.to_csv(f"{P}/aggregates/weekly_national.csv",index=False)
# state-week 2024+ aggregates, state-weeks with >=5 sites only
def swf(g):
 a=g.wval.values; med=np.median(a); mean=a.mean(); pop=g["pop"].values; ok=~pd.isna(pop)&(pop>0)
 return pd.Series(dict(n=len(a),median=med,mean=mean,popw_mean=np.average(a[ok],weights=pop[ok]),share_eq1_pct=100*(a==1).mean(),share_vh_pct=100*(a>THR[g.name[0]][-1]).mean(),max=a.max()))
sw=df[df.week_end>="2024-01-01"].groupby(["pathogen_target","state_territory","week_end"]).apply(swf).reset_index()
sw=sw[sw.n>=5].copy()
for c in ["median","mean","popw_mean"]: sw[c+"_cat"]=[cat(p,v) for p,v in zip(sw.pathogen_target,sw[c])]
for _tag,_pathogen in [("flu","Influenza A virus"),("rsv","RSV"),("sars2","SARS-CoV-2")]:
    sw[sw.pathogen_target==_pathogen].to_csv(f"{P}/aggregates/state_week_2024plus_n5_{_tag}.csv",index=False)
# transitions
trans={}
for p,g in df.sort_values("week_end").groupby("pathogen_target"):
 g=g.copy(); g["prev"]=g.groupby("site").wval.shift(); g["prev_week"]=g.groupby("site").week_end.shift()
 adj=g[(g.week_end-g.prev_week)==pd.Timedelta(days=7)]
 trans[p]=dict(p_eq1_next_given_eq1_pct=float(100*(adj[adj.prev==1].wval==1).mean()),n_adjacent=int(len(adj)))
# top tail hashed
df["site_hash"]=df.site.map(lambda s:hashlib.sha256(s.encode()).hexdigest()[:10])
df.nlargest(30,"wval")[["pathogen_target","week_end","state_territory","site_hash","wval","site_wval_category","pop","source"]].to_csv(f"{P}/aggregates/top30_tail.csv",index=False)
summary=dict(rows=int(len(df)),mismatch=mismatch,transitions=trans,counts=df.pathogen_target.value_counts().to_dict())
json.dump(summary,open(f"{P}/aggregates/pull_summary.json","w"),indent=1)
print(summary); print(pd.DataFrame(rows).to_string()); print(bys.round(3).to_string())
