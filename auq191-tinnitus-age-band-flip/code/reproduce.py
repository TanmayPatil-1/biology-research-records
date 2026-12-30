#!/usr/bin/env python3
"""Aggregates-only: AUQ191 age-band flip with Taylor-linearized design SEs
(strata SDMVSTRA, PSU SDMVPSU, WTINT2YR; pooled weights halved, strata cycle-unique).
Downloads public .xpt to a temp dir, prints aggregates, deletes downloads."""
import urllib.request,pathlib,tempfile
import numpy as np,pandas as pd
def ratio_se(df,y,w="w"):
    # Taylor linearization, strata SDMVSTRA, PSU SDMVPSU, with-replacement
    df=df.copy(); W=df[w].sum(); R=(df[w]*df[y]).sum()/W
    df["z"]=df[w]*(df[y]-R)/W
    var=0.0; dfree=0
    for s,g in df.groupby("SDMVSTRA"):
        psu=g.groupby("SDMVPSU")["z"].sum()
        n=len(psu); dfree+=n-1
        if n>1: var+=n/(n-1)*((psu-psu.mean())**2).sum()
    return R,np.sqrt(var),dfree
FILES=[("2011-12",2011,"AUQ_G","DEMO_G"),("2015-16",2015,"AUQ_I","DEMO_I"),("2017-18",2017,"AUQ_J","DEMO_J")]
allrows=[]
with tempfile.TemporaryDirectory() as td:
    for cyc,yr,af,dfn in FILES:
        fr={}
        for name in (af,dfn):
            p=pathlib.Path(td,f"{name}.xpt")
            urllib.request.urlretrieve(f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr}/DataFiles/{name}.xpt",p)
            fr[name]=pd.read_sas(p,format="xport")
        d=fr[af].merge(fr[dfn][["SEQN","RIDAGEYR","WTINT2YR","SDMVSTRA","SDMVPSU"]],on="SEQN")
        d["cycle"]=cyc; allrows.append(d)
        s=d[d.AUQ191.isin([1,2])].copy(); s["y"]=(s.AUQ191==1).astype(float); s["w"]=s.WTINT2YR; s["age"]=s.RIDAGEYR
        for lab,sub in [("all resp",s),("16-19",s[s.RIDAGEYR.between(16,19)]),("20-69",s[s.RIDAGEYR.between(20,69)]),("70+",s[s.RIDAGEYR>=70]),(">=20",s[s.RIDAGEYR>=20])]:
            if len(sub)>30:
                R,se,dfree=ratio_se(sub,"y"); A,ase,_=ratio_se(sub,"age")
                print(cyc,lab,"n",len(sub),"tinnitus%",round(100*R,2),"SEpp",round(100*se,2),"95CI",round(100*(R-1.96*se),2),round(100*(R+1.96*se),2),"meanage",round(A,1),"SE",round(ase,2),"df",dfree)
        # population 70+ share among >=20 (DEMO interviewed, WTINT>0)
        demo=fr[dfn]; ad=demo[(demo.RIDAGEYR>=20)&(demo.WTINT2YR>0)].copy(); ad["w"]=ad.WTINT2YR; ad["y"]=(ad.RIDAGEYR>=70).astype(float)
        R,se,_=ratio_se(ad,"y"); print(cyc,"pop share 70+ among 20+ %",round(100*R,2),"SEpp",round(100*se,2),"n",len(ad))
    # pooled naive 2015-18 >=20, weights /2, strata made cycle-unique
    pool=pd.concat([allrows[1],allrows[2]])
    s=pool[pool.AUQ191.isin([1,2])&(pool.RIDAGEYR>=20)].copy()
    s["y"]=(s.AUQ191==1).astype(float); s["w"]=s.WTINT2YR/2; s["age"]=s.RIDAGEYR
    s["SDMVSTRA"]=s["cycle"].astype(str)+"_"+s["SDMVSTRA"].astype(str)
    R,se,dfree=ratio_se(s,"y"); A,ase,_=ratio_se(s,"age")
    print("POOLED naive 2015-18 >=20 n",len(s),"by cycle",s.groupby('cycle').size().to_dict(),
          "tinnitus%",round(100*R,2),"SEpp",round(100*se,2),"95CI",round(100*(R-1.96*se),2),round(100*(R+1.96*se),2),
          "meanage",round(A,1),"SE",round(ase,2))
    print("pooled age comp unweighted 20-69/70+",int(s.RIDAGEYR.between(20,69).sum()),int((s.RIDAGEYR>=70).sum()),
          "weighted 70+ share%",round(100*np.average(s.RIDAGEYR>=70,weights=s.w),1))
    # composition counterfactual using printed cycle rates approx: done in report from aggregates
print("temp deleted")
