import os, urllib.request, json, math
import pandas as pd, numpy as np
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA=os.path.join(BASE,"data"); RES=os.path.join(BASE,"results")
os.makedirs(DATA,exist_ok=True); os.makedirs(RES,exist_ok=True)
# cycle label, begin year, demo, huq, diq, bmx
CYCLES=[
 ("1999-00",1999,"DEMO","HUQ","DIQ","BMX"),
 ("2001-02",2001,"DEMO_B","HUQ_B","DIQ_B","BMX_B"),
 ("2003-04",2003,"DEMO_C","HUQ_C","DIQ_C","BMX_C"),
 ("2005-06",2005,"DEMO_D","HUQ_D","DIQ_D","BMX_D"),
 ("2007-08",2007,"DEMO_E","HUQ_E","DIQ_E","BMX_E"),
 ("2009-10",2009,"DEMO_F","HUQ_F","DIQ_F","BMX_F"),
 ("2011-12",2011,"DEMO_G","HUQ_G","DIQ_G","BMX_G"),
 ("2013-14",2013,"DEMO_H","HUQ_H","DIQ_H","BMX_H"),
 ("2015-16",2015,"DEMO_I","HUQ_I","DIQ_I","BMX_I"),
 ("2017-18",2017,"DEMO_J","HUQ_J","DIQ_J","BMX_J"),
 ("2017-Mar2020",2017,"P_DEMO","P_HUQ","P_DIQ","P_BMX"),
 ("2021-23",2021,"DEMO_L","HUQ_L","DIQ_L","BMX_L"),
]
def fetch(year,name):
    p=os.path.join(DATA,name+".XPT")
    if not os.path.exists(p) or os.path.getsize(p)<1000:
        url=f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.XPT"
        print("GET",url,flush=True)
        urllib.request.urlretrieve(url,p)
    return pd.read_sas(p,format="xport",encoding="utf-8")

def wmean_se(df, y, w, strata="SDMVSTRA", psu="SDMVPSU"):
    """Taylor linearization ratio mean; df already domain (keep full design rows? caller passes domain subset - approx, note)."""
    d=df.dropna(subset=[y,w]).copy()
    if len(d)==0: return (np.nan,np.nan,0)
    W=d[w].sum(); mu=(d[w]*d[y]).sum()/W
    d["z"]=d[w]*(d[y]-mu)/W
    var=0.0
    for s,g in d.groupby(strata):
        ps=g.groupby(psu)["z"].sum()
        n=len(ps)
        if n>1: var+= n/(n-1)*((ps-ps.mean())**2).sum()
    return (mu, math.sqrt(var), len(d))

def pct(df,mask,w="wtint"):
    d=df.copy(); d["_y"]=mask.astype(float)
    mu,se,n=wmean_se(d,"_y",w)
    return mu*100,se*100,n

rows=[]; strata_rows=[]; all_data={}
for label,year,demo,huq,diq,bmx in CYCLES:
    d=fetch(year,demo)
    print(label, d.shape, [c for c in d.columns if "IND" in c or "WT" in c])
    # weights
    d["wtint"]=d["WTINTPRP"] if "WTINTPRP" in d else d.get("WTINT2YR")
    d["wtmec"]=d["WTMECPRP"] if "WTMECPRP" in d else d.get("WTMEC2YR")
    # health
    try:
        h=fetch(year,huq); col=[c for c in h.columns if c in ("HUQ010","HSD010")]
        if col: d=d.merge(h[["SEQN",col[0]]].rename(columns={col[0]:"GENHLTH"}),on="SEQN",how="left")
    except Exception as e: print("huq fail",label,e)
    try:
        q=fetch(year,diq)
        if "DIQ010" in q: d=d.merge(q[["SEQN","DIQ010"]],on="SEQN",how="left")
    except Exception as e: print("diq fail",label,e)
    try:
        b=fetch(year,bmx)
        if "BMXBMI" in b: d=d.merge(b[["SEQN","BMXBMI"]],on="SEQN",how="left")
    except Exception as e: print("bmx fail",label,e)
    d["cycle"]=label
    all_data[label]=d
    interviewed=d[d["RIDSTATR"]>=1] if "RIDSTATR" in d else d
    adult=interviewed[interviewed["RIDAGEYR"]>=20]
    mec=adult[adult["RIDSTATR"]==2] if "RIDSTATR" in adult else adult
    r={"cycle":label,"n_interviewed":len(interviewed),"n_adult20":len(adult)}
    for name,sub,w in [("adult_int",adult,"wtint"),("all_int",interviewed,"wtint"),("adult_mec",mec,"wtmec")]:
        m,se,n=pct(sub,sub["INDFMPIR"].isna(),w); r[f"miss_{name}_pct"]=m; r[f"miss_{name}_se"]=se
        r[f"miss_{name}_unw_pct"]=sub["INDFMPIR"].isna().mean()*100
    # topcode among nonmissing adult, and among all adult
    nm=adult[adult["INDFMPIR"].notna()]
    m,se,n=pct(nm,nm["INDFMPIR"]>=5,"wtint"); r["topcode5_pct_nonmiss"]=m; r["topcode5_se"]=se
    d2=nm.copy(); d2["_y"]=d2["INDFMPIR"]; mu,se2,_=wmean_se(d2,"_y","wtint"); r["pir_mean_capped"]=mu; r["pir_mean_se"]=se2
    # PIR<1 share complete case
    m,se,n=pct(nm,nm["INDFMPIR"]<1,"wtint"); r["pir_lt1_cc_pct"]=m; r["pir_lt1_cc_se"]=se
    # income category vars: codes 77/99 refused/DK, 12=<20k only?,13=>=20k only? (INDFMIN2), check distributions saved
    for v in ["INDFMINC","INDHHINC","INDFMIN2","INDHHIN2"]:
        if v in adult:
            vc=adult[v].value_counts(dropna=False).sort_index()
            r[f"{v}_present"]=1
            for code in [12,13,77,99]:
                sub=adult; m,se,n=pct(sub,sub[v]==code,"wtint"); r[f"{v}_code{code}_pct"]=m
            m,se,n=pct(adult,adult[v].isna(),"wtint"); r[f"{v}_missing_pct"]=m
            # cross: PIR missing by income cat present?
            r[f"{v}_dist_unw"]=json.dumps({str(k):int(vv) for k,vv in vc.items()})
    # monthly PIR in INQ_L handled separately
    rows.append(r)
    # strata adult
    def add_stratum(var, groups):
        for gname,mask in groups:
            sub=adult[mask]
            if len(sub)>30:
                m,se,n=pct(sub,sub["INDFMPIR"].isna(),"wtint")
                strata_rows.append(dict(cycle=label,var=var,group=gname,n=len(sub),miss_pct=m,se=se,unw=sub["INDFMPIR"].isna().mean()*100))
    add_stratum("age",[(g,(adult.RIDAGEYR>=lo)&(adult.RIDAGEYR<=hi)) for g,lo,hi in [("20-39",20,39),("40-59",40,59),("60-79",60,79),("80+",80,200)]])
    add_stratum("sex",[("male",adult.RIAGENDR==1),("female",adult.RIAGENDR==2)])
    # race harmonized RIDRETH1 (1 MexAm,2 OtherHisp,3 NHW,4 NHB,5 Other/multi incl Asian post2011)
    if "RIDRETH1" in adult:
        add_stratum("race1",[(g,adult.RIDRETH1==c) for g,c in [("MexAm",1),("OtherHisp",2),("NHW",3),("NHB",4),("Other",5)]])
    if "DMDEDUC2" in adult:
        add_stratum("educ",[("<HS",adult.DMDEDUC2.isin([1,2])),("HS/some",adult.DMDEDUC2.isin([3,4])),("college+",adult.DMDEDUC2==5),("educ_miss/ref",adult.DMDEDUC2.isin([7,9])|adult.DMDEDUC2.isna())])
    if "GENHLTH" in adult:
        add_stratum("genhlth",[("excellent-vgood",adult.GENHLTH.isin([1,2])),("good",adult.GENHLTH==3),("fair-poor",adult.GENHLTH.isin([4,5]))])
    if "DIQ010" in adult:
        add_stratum("diabetes",[("diab_yes",adult.DIQ010==1),("diab_no",adult.DIQ010==2)])
    if "BMXBMI" in adult:
        add_stratum("bmi",[("bmi<30",adult.BMXBMI<30),("bmi>=30",adult.BMXBMI>=30),("bmi_missing",adult.BMXBMI.isna())])
    if "DMDHHSIZ" in adult:
        add_stratum("hhsize",[("hh1",adult.DMDHHSIZ==1),("hh2-3",adult.DMDHHSIZ.isin([2,3])),("hh4+",adult.DMDHHSIZ>=4)])

pd.DataFrame(rows).to_csv(os.path.join(RES,"by_cycle.csv"),index=False)
pd.DataFrame(strata_rows).to_csv(os.path.join(RES,"strata.csv"),index=False)
print(pd.DataFrame(rows)[["cycle","n_adult20","miss_adult_int_pct","miss_adult_int_se","miss_adult_int_unw_pct","miss_all_int_pct","miss_adult_mec_pct","topcode5_pct_nonmiss","pir_mean_capped","pir_lt1_cc_pct"]].to_string(index=False))
# save pooled recent + trough for stage2 via pickle (scratch only, deleted later)
import pickle
with open(os.path.join(DATA,"all.pkl"),"wb") as f: pickle.dump(all_data,f)
