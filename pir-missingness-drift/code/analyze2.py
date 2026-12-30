import os, pickle, math, urllib.request, json
import pandas as pd, numpy as np
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA=os.path.join(BASE,"data"); RES=os.path.join(BASE,"results")
with open(os.path.join(DATA,"all.pkl"),"rb") as f: all_data=pickle.load(f)

def wmean_se(df,y,w):
    d=df.dropna(subset=[y,w]).copy()
    if len(d)==0: return np.nan,np.nan,0
    W=d[w].sum(); mu=(d[w]*d[y]).sum()/W
    d["z"]=d[w]*(d[y]-mu)/W; var=0
    for s,g in d.groupby("SDMVSTRA"):
        ps=g.groupby("SDMVPSU")["z"].sum(); n=len(ps)
        if n>1: var+=n/(n-1)*((ps-ps.mean())**2).sum()
    return mu,math.sqrt(var),len(d)
def pct(df,mask,w="wtint"):
    d=df.copy(); d["_y"]=np.where(mask.isna() if hasattr(mask,"isna") else False,np.nan,mask.astype(float)) if hasattr(mask,"astype") else mask
    # mask may contain NaN for outcome-missing: caller pre-filters
    mu,se,n=wmean_se(d,"_y",w); return mu*100,se*100,n

def design_matrix(d):
    # covariates for response / outcome models, adults
    cols=[]; names=[]
    def add(v,name): cols.append(np.asarray(v,dtype=float)); names.append(name)
    add(np.ones(len(d)),"int")
    for lo,hi in [(40,59),(60,79),(80,200)]: add(((d.RIDAGEYR>=lo)&(d.RIDAGEYR<=hi)).astype(float),f"age{lo}")
    add((d.RIAGENDR==2).astype(float),"female")
    for c in [1,2,4,5]: add((d.RIDRETH1==c).astype(float),f"race{c}")  # ref NHW=3
    if "DMDEDUC2" in d:
        add(d.DMDEDUC2.isin([1,2]).astype(float),"educ<HS"); add(d.DMDEDUC2.isin([3,4]).astype(float),"educHSsome")
        add((d.DMDEDUC2.isna()|d.DMDEDUC2.isin([7,9])).astype(float),"educMiss")
    if "DMDHHSIZ" in d:
        add((d.DMDHHSIZ==1).astype(float),"hh1"); add((d.DMDHHSIZ>=4).astype(float),"hh4+")
    if "GENHLTH" in d:
        add(d.GENHLTH.isin([4,5]).astype(float),"fairpoor"); add(d.GENHLTH.isna().astype(float),"genhlthMiss")
    return np.column_stack(cols),names

def wlogit(X,y,w,ridge=1e-6,iters=100):
    beta=np.zeros(X.shape[1]); wn=w/w.mean()
    for i in range(iters):
        eta=X@beta; p=1/(1+np.exp(-eta))
        g=X.T@(wn*(y-p)); H=X.T@((wn*p*(1-p))[:,None]*X)+ridge*np.eye(len(beta))
        step=np.linalg.solve(H,g); beta+=step
        if np.max(np.abs(step))<1e-8: break
    return beta,1/(1+np.exp(-(X@beta)))

out={}
for label in ["2005-06","2013-14","2017-18","2017-Mar2020","2021-23"]:
    d=all_data[label]; a=d[(d.RIDSTATR>=1)&(d.RIDAGEYR>=20)].copy()
    a["pir_obs"]=a.INDFMPIR.notna().astype(float)
    a["fairpoor"]=np.where(a.GENHLTH.isin([4,5]),1.0,np.where(a.GENHLTH.isin([1,2,3]),0.0,np.nan))
    a["diab"]=np.where(a.DIQ010==1,1.0,np.where(a.DIQ010.isin([2,3]),0.0,np.nan))
    a["obese"]=np.where(a.BMXBMI.notna(),(a.BMXBMI>=30).astype(float),np.nan)
    X,names=design_matrix(a)
    beta,phat=wlogit(X,a.pir_obs.values,a.wtint.values)
    a["phat"]=np.clip(phat,0.05,1.0); a["wt_ipw"]=a.wtint/a.phat
    # renormalize ipw to adult population total
    a["wt_ipw"]*=a.wtint.sum()/a.loc[a.pir_obs==1,"wt_ipw"].sum()
    r={"n":len(a),"response_model":{n:round(float(b),3) for n,b in zip(names,beta)},
       "phat_min":float(a.phat.min()),"phat_p5":float(a.phat.quantile(.05))}
    cc=a[a.pir_obs==1]; miss=a[a.pir_obs==0]
    r["miss_pct"]=pct(a,a.pir_obs==0)[0]
    # outcome prevalence: full vs CC vs IPW ; missing-group rate
    for oc in ["fairpoor","diab","obese"]:
        sub=a[a[oc].notna()]; scc=cc[cc[oc].notna()]; sm=miss[miss[oc].notna()]
        r[oc]={}
        for nm,dd,w in [("full",sub,"wtint"),("cc",scc,"wtint"),("ipw",scc,"wt_ipw"),("missing_grp",sm,"wtint")]:
            m,se,n=pct(dd,dd[oc]==1,w); r[oc][nm]=[round(m,2),round(se,2),n]
    # PIR<1 prevalence CC/IPW/Manski
    m_cc,se_cc,_=pct(cc,cc.INDFMPIR<1); m_ipw,se_ipw,_=pct(cc,cc.INDFMPIR<1,"wt_ipw")
    mm=r["miss_pct"]/100
    r["pir_lt1"]={"cc":[round(m_cc,2),round(se_cc,2)],"ipw":[round(m_ipw,2),round(se_ipw,2)],
                  "manski_bounds_pct":[round(m_cc*(1-mm),2),round(m_cc*(1-mm)+mm*100,2)]}
    m_cc5,_,_=pct(cc,cc.INDFMPIR>=5); m_ipw5,_,_=pct(cc,cc.INDFMPIR>=5,"wt_ipw")
    r["pir_ge5_topcode"]={"cc":round(m_cc5,2),"ipw":round(m_ipw5,2)}
    # gradient fairpoor PIR<1 vs PIR>=2, CC/IPW, + outcome-informed bounds assigning all missing to one arm
    for oc in ["fairpoor","diab"]:
        lo=cc[(cc.INDFMPIR<1)&cc[oc].notna()]; hi=cc[(cc.INDFMPIR>=2)&cc[oc].notna()]; md=miss[miss[oc].notna()]
        g={}
        for nm,w in [("cc","wtint"),("ipw","wt_ipw")]:
            ml,sl,_=pct(lo,lo[oc]==1,w); mh,sh,_=pct(hi,hi[oc]==1,w)
            g[nm]={"lo":round(ml,2),"hi":round(mh,2),"diff_pp":round(ml-mh,2),"diff_se_approx":round(math.sqrt(sl**2+sh**2),2)}
        # bounds: all missing -> lo arm ; all missing -> hi arm (weighted means with observed outcomes)
        def wavg(dd): return (dd.wtint*dd[oc]).sum()/dd.wtint.sum()*100
        lo_all=pd.concat([lo,md]); hi_all=pd.concat([hi,md])
        g["naive_allocation_contrast_not_bounds_pp"]=[round(wavg(lo)-wavg(hi_all),2),round(wavg(lo_all)-wavg(hi),2)]
        g["missing_grp_rate"]=round(wavg(md),2) if len(md) else None
        r[f"gradient_{oc}"]=g
    # PIR-adjusted fairpoor: logistic on CC (wtint) and IPW (wt_ipw), standardize over full adult covariate dist
    # outcome model covariates: PIRcat + demographics (no fairpoor itself)
    def outcome_X(dd):
        cols=[np.ones(len(dd)),(dd.INDFMPIR<1).astype(float).values,((dd.INDFMPIR>=1)&(dd.INDFMPIR<2)).astype(float).values]
        # ref PIR>=2 ; demographics from design_matrix minus fairpoor cols (last 2 if present)
        Xd,namesd=design_matrix(dd)
        keep=[i for i,n in enumerate(namesd) if n not in ("int","fairpoor","genhlthMiss")]
        return np.column_stack(cols+[Xd[:,i] for i in keep])
    scc=cc[cc.fairpoor.notna()].copy()
    for nm,wcol in [("cc","wtint"),("ipw","wt_ipw")]:
        Xo=outcome_X(scc); b,_=wlogit(Xo,scc.fairpoor.values,scc[wcol].values)
        # standardized to full adult sample: need PIR for all -> standardize over CC covariate+PIR dist weighted by wtint (target=CC pop) and also report coef
        p=1/(1+np.exp(-(Xo@b)))
        std=(scc.wtint.values*p).sum()/scc.wtint.sum()*100
        r.setdefault("pir_adj_fairpoor",{})[nm]={"logOR_pirlt1_vs_ge2":round(float(b[1]),3),"OR":round(float(np.exp(b[1])),3),
                                                "logOR_pir1_2":round(float(b[2]),3),"std_prev_ccpop_pct":round(float(std),2)}
    out[label]=r
    print(label,json.dumps(r,indent=1))

# monthly income rescue: INQ files
for label,year,fname in [("2017-18",2017,"INQ_J"),("2017-Mar2020",2017,"P_INQ"),("2021-23",2021,"INQ_L")]:
    try:
        p=os.path.join(DATA,fname+".XPT")
        if not os.path.exists(p):
            urllib.request.urlretrieve(f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{fname}.XPT",p)
        q=pd.read_sas(p,format="xport",encoding="utf-8")
        d=all_data[label]; a=d[(d.RIDSTATR>=1)&(d.RIDAGEYR>=20)].merge(q,on="SEQN",how="left",suffixes=("","_inq"))
        cols=[c for c in q.columns if "IND" in c or "INQ" in c]
        info={"cols":cols}
        for v in ["INDFMMPI","INDFMMPC"]:
            if v in a:
                info[v+"_miss_pct"]=round(pct(a,a[v].isna())[0],2)
                miss=a[a.INDFMPIR.isna()]
                info[v+"_present_among_annualPIRmiss_pct"]=round(pct(miss,miss[v].notna())[0],2)
                if v=="INDFMMPC":
                    info["INDFMMPC_dist_among_annualmiss_wtd"]={str(k):round(pct(miss,miss[v]==k)[0],1) for k in sorted(miss[v].dropna().unique())}
        out[label+"_monthly"]=info; print(label+"_monthly",info)
    except Exception as e:
        print("INQ fail",label,e)

with open(os.path.join(RES,"ipw_bounds.json"),"w") as f: json.dump(out,f,indent=1)
