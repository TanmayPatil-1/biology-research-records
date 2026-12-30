import pickle, pandas as pd, numpy as np, json
all_data=pickle.load(open("data/all.pkl","rb")); out={}
for label in ["2005-06","2013-14","2017-18","2017-Mar2020","2021-23"]:
    d=all_data[label]; a=d[(d.RIDSTATR>=1)&(d.RIDAGEYR>=20)].copy()
    a["fp"]=np.where(a.GENHLTH.isin([4,5]),1.,np.where(a.GENHLTH.isin([1,2,3]),0.,np.nan))
    cc=a[a.INDFMPIR.notna()]; miss=a[a.INDFMPIR.isna()]
    lo=cc[(cc.INDFMPIR<1)&cc.fp.notna()]; hi=cc[(cc.INDFMPIR>=2)&cc.fp.notna()]; md=miss[miss.fp.notna()]
    def rate(dd): return (dd.wtint*dd.fp).sum()/dd.wtint.sum()*100
    maxd=rate(pd.concat([lo,md[md.fp==1]]))-rate(pd.concat([hi,md[md.fp==0]]))
    mind=rate(pd.concat([lo,md[md.fp==0]]))-rate(pd.concat([hi,md[md.fp==1]]))
    comp={}
    for nm,mask in [("age80+",lambda x:x.RIDAGEYR>=80),("NHW",lambda x:x.RIDRETH1==3),("NHB",lambda x:x.RIDRETH1==4),("Hisp",lambda x:x.RIDRETH1.isin([1,2])),("<HS",lambda x:x.DMDEDUC2.isin([1,2])),("college+",lambda x:x.DMDEDUC2==5)]:
        comp[nm]=[round(miss[mask(miss)].wtint.sum()/miss.wtint.sum()*100,1),round(cc[mask(cc)].wtint.sum()/cc.wtint.sum()*100,1)]
    codes=None
    for v in ["INDFMINC","INDFMIN2"]:
        if v in a: codes={str(int(k)):round(miss[miss[v]==k].wtint.sum()/miss.wtint.sum()*100,1) for k in sorted(miss[v].dropna().unique())}; codes["nan"]=round(miss[miss[v].isna()].wtint.sum()/miss.wtint.sum()*100,1)
    out[label]={"gradient_cc":round(rate(lo)-rate(hi),2),"proper_bounds":[round(mind,2),round(maxd,2)],"composition_miss_vs_cc":comp,"missing_income_codes":codes}
json.dump(out,open("results/bounds_composition.json","w"),indent=1); print(json.dumps(out,indent=1))
