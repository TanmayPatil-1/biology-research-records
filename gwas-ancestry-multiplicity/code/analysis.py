#!/usr/bin/env python3
"""GWAS Catalog ancestry multiplicity fresh update audit. Aggregates only.
Usage: analysis.py ancestry.tsv studies_v1.0.3.1.tsv outdir
Primary denominator: initial stage rows. Summed N double-counts people across
studies/traits by construction -- never interpret as unique participants."""
import sys, os, json, re
import pandas as pd, numpy as np
anc_path, stu_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
df = pd.read_csv(anc_path, sep="\t", low_memory=False, dtype=str)
N="NUMBER OF INDIVDUALS"; CAT="BROAD ANCESTRAL CATEGORY"; REC="COUNTRY OF RECRUITMENT"
df[N]=pd.to_numeric(df[N],errors="coerce")
df["year"]=pd.to_datetime(df["DATE"],errors="coerce").dt.year
df["cat"]=df[CAT].fillna("NR").str.strip()
def labels(s):
    s=s.replace("Greater Middle Eastern (Middle Eastern, North African or Persian)","Greater Middle Eastern")
    return [x.strip() for x in s.split(",") if x.strip()]
df["labels"]=df["cat"].apply(labels); df["nlab"]=df["labels"].apply(len)
df["exact_euro"]=df["cat"]=="European"
df["any_euro"]=df["labels"].apply(lambda L:"European" in L)
df["frac_euro"]=df.apply(lambda r: 1.0/r["nlab"] if "European" in r["labels"] else 0.0,axis=1)
df["rec"]=df[REC].fillna("NR").str.strip()
df["uk_only"]=df["rec"]=="U.K."
df["uk_any"]=df["rec"].str.contains(r"(?:^|,)\s*U\.K\.(?:,|$)",regex=True)
ini=df[df.STAGE=="initial"].copy()
R={"ancestry_rows":len(df),"initial_rows":len(ini),"initial_studies":int(ini["STUDY ACCESSION"].nunique()),
   "date_min":str(df.DATE.min()),"date_max":str(df.DATE.max()),
   "stages":df.STAGE.value_counts().to_dict(),"missing_N_initial":int(ini[N].isna().sum())}
def summed(d,label):
    t=d[N].sum()
    return dict(label=label,rows=len(d),studies=int(d["STUDY ACCESSION"].nunique()),summed_N=float(t),
      exact_euro_pct=float(100*d.loc[d.exact_euro,N].sum()/t),
      any_euro_pct=float(100*d.loc[d.any_euro,N].sum()/t),
      frac_euro_pct=float(100*(d[N]*d.frac_euro).sum()/t),
      uk_any_share_pct=float(100*d.loc[d.uk_any,N].sum()/t),
      uk_only_share_pct=float(100*d.loc[d.uk_only,N].sum()/t))
R["summed"]=[summed(ini,"initial_all"),summed(df,"initial+replication"),
  summed(ini[ini.uk_any],"UK_any_rows"),summed(ini[ini.uk_only],"UK_only_rows"),
  summed(ini[~ini.uk_any],"excl_UK_any"),summed(ini[~ini.uk_only],"excl_UK_only"),
  summed(ini[ini.cat!="NR"],"excl_NR"),summed(ini[ini.nlab==1],"single_label_only")]
# fractional ancestry shares
ex=ini.assign(fracN=ini[N]/ini.nlab).explode("labels")
fr=ex.groupby("labels")["fracN"].sum().sort_values(ascending=False)
R["fractional_shares_pct"]={k:round(100*v/ini[N].sum(),3) for k,v in fr.items()}
pd.DataFrame([{"ancestry":k,"frac_summed_N":v,"share_pct":100*v/ini[N].sum()} for k,v in fr.items()]).to_csv(f"{out}/ancestry_shares.csv",index=False)
# study/pub level
def unit(d,col):
    g=d.groupby(col)
    s=pd.DataFrame({"euro_only":g.exact_euro.all(),"any_euro":g.any_euro.any(),"year":g.year.min(),"summed_N":g[N].sum(),"rows":g.size()})
    return s
for col,name in [("STUDY ACCESSION","study"),("PUBMEDID","publication")]:
    s=unit(ini,col)
    R[name]=dict(n=len(s),euro_only_pct=float(100*s.euro_only.mean()),any_euro_pct=float(100*s.any_euro.mean()),
                 median_summed_N=float(s.summed_N.median()))
st=unit(ini,"STUDY ACCESSION")
# year bands
bands=[(2005,2010),(2011,2016),(2017,2019),(2020,2022),(2023,2026)]
rows=[]
for lo,hi in bands:
    d=ini[ini.year.between(lo,hi)]; s=st[st.year.between(lo,hi)]; r=summed(d,f"{lo}-{hi}")
    r.update(study_euro_only_pct=float(100*s.euro_only.mean()),study_any_euro_pct=float(100*s.any_euro.mean()),
             non_euro_studies=int((~s.euro_only).sum()))
    rows.append(r)
R["year_bands"]=rows; pd.DataFrame(rows).to_csv(f"{out}/year_bands.csv",index=False)
yrows=[]
for y,d in ini.groupby("year"):
    if y<2005 or y>2026: continue
    s=st[st.year==y]; r=summed(d,str(int(y)))
    r.update(year=int(y),study_euro_only_pct=float(100*s.euro_only.mean()))
    yrows.append(r)
pd.DataFrame(yrows).to_csv(f"{out}/yearly.csv",index=False); R["yearly"]=yrows
# concentration
pub=ini.groupby("PUBMEDID")[N].sum().sort_values(ascending=False); tot=ini[N].sum()
R["concentration"]={f"top{k}_pub_share_pct":float(100*pub.head(k).sum()/tot) for k in [1,10,100]}
R["large_rows"]={}
for thr in [100000,400000]:
    d=ini[ini[N]>thr]; R["large_rows"][f"N>{thr}"]=dict(rows=len(d),share_summed_pct=float(100*d[N].sum()/tot),
        exact_euro_pct=float(100*d.loc[d.exact_euro,N].sum()/d[N].sum()))
    d2=ini[ini[N]<=thr]; R["large_rows"][f"N<={thr}"]=dict(rows=len(d2),share_summed_pct=float(100*d2[N].sum()/tot),
        exact_euro_pct=float(100*d2.loc[d2.exact_euro,N].sum()/d2[N].sum()))
# cohort split via studies file
stu=pd.read_csv(stu_path,sep="\t",usecols=["STUDY ACCESSION","COHORT"],low_memory=False,dtype=str)
stu=stu.drop_duplicates("STUDY ACCESSION")
per=ini.groupby("STUDY ACCESSION").agg(summed_N=(N,"sum"),euro_N=(N,lambda x:0)).reset_index()
euro=ini[ini.exact_euro].groupby("STUDY ACCESSION")[N].sum().rename("euro_N2")
per=per.drop(columns="euro_N").merge(euro,on="STUDY ACCESSION",how="left"); per["euro_N2"]=per.euro_N2.fillna(0)
per=per.merge(stu,on="STUDY ACCESSION",how="left")
R["cohort_join"]=dict(studies_in_ancestry=len(per),matched=int(per.COHORT.notna().sum()),
  matched_summed_N_share_pct=float(100*per.loc[per.COHORT.notna(),"summed_N"].sum()/tot),
  cohort_missing_studies=int(per.COHORT.isna().sum()))
def has_cohort(s,toks):
    if pd.isna(s): return False
    parts=set(re.split(r"[|,;]",s)); parts={p.strip() for p in parts}
    return bool(parts & toks)
for name,toks in [("UKB_or_UKBB",{"UKB","UKBB"}),("UKB_only",{"UKB"}),("FinnGen_FG",{"FG","FinnGen"}),
                  ("BBJ",{"BBJ"}),("MVP",{"MVP"})]:
    m=per.COHORT.apply(lambda s:has_cohort(s,toks)); d=per[m]; rest=per[~m]
    R.setdefault("cohorts",{})[name]=dict(studies=int(m.sum()),summed_N=float(d.summed_N.sum()),
      share_summed_pct=float(100*d.summed_N.sum()/tot),
      exact_euro_pct=float(100*d.euro_N2.sum()/d.summed_N.sum()) if d.summed_N.sum() else None,
      excl_exact_euro_pct=float(100*rest.euro_N2.sum()/rest.summed_N.sum()))
# top cohort tokens by summed N (study counted in each token; shares overlap, labelled as such)
from collections import defaultdict
tokN=defaultdict(float); tokS=defaultdict(int); tokE=defaultdict(float)
for _,r in per.iterrows():
    if pd.isna(r.COHORT): continue
    for p in {x.strip() for x in re.split(r"[|,;]",r.COHORT) if x.strip()}:
        tokN[p]+=r.summed_N; tokS[p]+=1; tokE[p]+=r.euro_N2
top=sorted(tokN.items(),key=lambda x:-x[1])[:20]
pd.DataFrame([{"cohort_token":k,"studies":tokS[k],"summed_N":v,"share_summed_pct_overlapping":100*v/tot,
  "exact_euro_pct":100*tokE[k]/v} for k,v in top]).to_csv(f"{out}/cohort_tokens_top20.csv",index=False)
R["cohort_top"]=[{"token":k,"studies":tokS[k],"share_pct":100*v/tot,"euro_pct":100*tokE[k]/v} for k,v in top[:10]]
# cohort x year band for UKB
ini2=ini.merge(stu,on="STUDY ACCESSION",how="left")
ini2["ukb"]=ini2.COHORT.apply(lambda s:has_cohort(s,{"UKB","UKBB"}))
rows=[]
for lo,hi in bands:
    d=ini2[ini2.year.between(lo,hi)]
    rows.append(dict(band=f"{lo}-{hi}",summed_N=float(d[N].sum()),
      ukb_share_pct=float(100*d.loc[d.ukb,N].sum()/d[N].sum()),
      uk_any_share_pct=float(100*d.loc[d.uk_any,N].sum()/d[N].sum()),
      exact_euro_pct=float(100*d.loc[d.exact_euro,N].sum()/d[N].sum()),
      excl_ukb_euro_pct=float(100*d.loc[(~d.ukb)&d.exact_euro,N].sum()/d.loc[~d.ukb,N].sum())))
R["ukb_by_band"]=rows; pd.DataFrame(rows).to_csv(f"{out}/ukb_by_band.csv",index=False)
# dedup-style heuristics
heur={}
for label,key in [("identical_rec_label_N_once",["rec","cat",N]),
                  ("maxN_per_rec_label",None),("capped_50k",None)]:
    if key:
        d=ini.drop_duplicates(key); heur[label]=dict(summed_N=float(d[N].sum()),euro_pct=float(100*d.loc[d.exact_euro,N].sum()/d[N].sum()))
    elif label=="maxN_per_rec_label":
        d=ini.sort_values(N).drop_duplicates(["rec","cat"],keep="last"); heur[label]=dict(summed_N=float(d[N].sum()),euro_pct=float(100*d.loc[d.exact_euro,N].sum()/d[N].sum()))
    else:
        cap=ini[N].clip(upper=50000); heur[label]=dict(summed_N=float(cap.sum()),euro_pct=float(100*cap[ini.exact_euro].sum()/cap.sum()))
R["dedup_heuristics"]=heur
with open(f"{out}/summary.json","w") as f: json.dump(R,f,indent=1,default=str)
print(json.dumps(R,indent=1,default=str)[:9000])
