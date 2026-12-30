#!/usr/bin/env python3
"""Youth ACR confirmation, NHANES 2009-10. Taylor linearization, domain estimation.
Weight WTMEC2YR (MEC exam; urine is MEC component, no urine subsample weight),
strata SDMVSTRA, PSU SDMVPSU. Full design retained for every domain."""
import pandas as pd, numpy as np, json, itertools
from scipy import stats

BASE = "data/"
demo = pd.read_sas(BASE+"DEMO_F.xpt")
alb  = pd.read_sas(BASE+"ALB_CR_F.xpt")
bmx  = pd.read_sas(BASE+"BMX_F.xpt")[["SEQN","BMXBMI"]]
df = demo.merge(alb, on="SEQN", how="left").merge(bmx, on="SEQN", how="left")
df = df[(df.RIDSTATR==2) & (df.WTMEC2YR>0)].copy()  # MEC-examined design frame
df["age"]=df.RIDAGEYR; df["female"]=(df.RIAGENDR==2).astype(float)
df["first_samp"]=df.URDACT.notna(); df["second_samp"]=df.URDACT2.notna()
df["both_samp"]=df["first_samp"] & df["second_samp"]
df["rpos"]=(df.URDACT>=30).astype(float); df["mpos"]=(df.URDACT2>=30).astype(float)
df["bothpos"]=((df.URDACT>=30)&(df.URDACT2>=30)).astype(float)
df["monly"]=((df.URDACT<30)&(df.URDACT2>=30)).astype(float)

# ---------- Taylor domain ratio ----------
def ratio(d, dom, y, x=None, w="WTMEC2YR"):
    """R = sum(w*dom*y)/sum(w*dom*x); x defaults 1. Returns est,se,ci,df,n_dom."""
    dom = np.asarray(dom, bool); y=np.asarray(y,float)
    x = np.ones(len(d)) if x is None else np.asarray(x,float)
    wv = np.nan_to_num(d[w].values.astype(float))
    Y=(wv*dom*y).sum(); X=(wv*dom*x).sum(); R=Y/X
    z = wv*dom*(y-R*x)/X
    tmp=pd.DataFrame({"h":d.SDMVSTRA.values,"j":d.SDMVPSU.values,"z":z})
    psu=tmp.groupby(["h","j"]).z.sum().reset_index()
    var=0.0
    for h,g in psu.groupby("h"):
        n=len(g)
        if n>1: var += n/(n-1)*((g.z-g.z.mean())**2).sum()
    se=np.sqrt(var); dof=len(psu)-psu.h.nunique()
    t=stats.t.ppf(0.975,dof)
    return dict(est=R,se=se,lo=R-t*se,hi=R+t*se,df=int(dof),n=int(dom.sum()),
                n_num=int((dom&(y>0)).sum()) if x is None or True else None)

def diff(d, dom1,y1,x1, dom2,y2,x2, w="WTMEC2YR"):
    """Difference of two domain ratios, joint linearization (covariance kept)."""
    def parts(dom,y,x):
        dom=np.asarray(dom,bool); y=np.asarray(y,float)
        x=np.ones(len(d)) if x is None else np.asarray(x,float)
        wv=np.nan_to_num(d[w].values.astype(float)); Y=(wv*dom*y).sum(); X=(wv*dom*x).sum(); R=Y/X
        return R, wv*dom*(y-R*x)/X
    R1,z1=parts(dom1,y1,x1); R2,z2=parts(dom2,y2,x2); z=z1-z2
    tmp=pd.DataFrame({"h":d.SDMVSTRA.values,"j":d.SDMVPSU.values,"z":z})
    psu=tmp.groupby(["h","j"]).z.sum().reset_index(); var=0.0
    for h,g in psu.groupby("h"):
        n=len(g)
        if n>1: var+=n/(n-1)*((g.z-g.z.mean())**2).sum()
    se=np.sqrt(var); dof=len(psu)-psu.h.nunique(); t=stats.t.ppf(0.975,dof)
    D=R1-R2; p=2*stats.t.sf(abs(D/se),dof) if se>0 else np.nan
    return dict(est=D,se=se,lo=D-t*se,hi=D+t*se,p=p,df=int(dof),r1=R1,r2=R2)

def pct(r): return {k:(round(v*100,3) if k in("est","se","lo","hi","r1","r2") else v) for k,v in r.items()}

AGE=[("6-19",6,19),("6-11",6,11),("12-15",12,15),("16-19",16,19),("12-18",12,18),
     ("12-19",12,19),("20-49",20,49),(">=50",50,200),(">=20",20,200)]
rows=[]
for lab,lo,hi in AGE:
    dom=df.both_samp & df.age.between(lo,hi)
    for meas,y,x in [("random_pos",df.rpos,None),("morning_pos",df.mpos,None),
                     ("both_pos",df.bothpos,None),("morning_only",df.monly,None),
                     ("confirmation",df.bothpos,df.rpos)]:
        r=ratio(df,dom,y,x); rows.append(dict(group=lab,measure=meas,**pct(r),
            n_domain=int(dom.sum()),n_random_pos=int((dom&(df.rpos==1)).sum()),
            n_both_pos=int((dom&(df.bothpos==1)).sum())))
    # random+ in full first-sample domain (selection check)
    domf=df["first_samp"] & df.age.between(lo,hi)
    r=ratio(df,domf,df.rpos); rows.append(dict(group=lab,measure="random_pos_firstsample",
        **pct(r),n_domain=int(domf.sum()),n_random_pos=int((domf&(df.rpos==1)).sum()),
        n_both_pos=np.nan))
t1=pd.DataFrame(rows); t1.to_csv("results/table1_age.csv",index=False)
print(t1.to_string(index=False))

# sex x age
rows=[]
for lab,lo,hi in [("6-19",6,19),("6-11",6,11),("12-19",12,19),("12-15",12,15),("16-19",16,19),(">=50",50,200)]:
    for sex,sv in [("girls/female",2),("boys/male",1)]:
        dom=df.both_samp & df.age.between(lo,hi) & (df.RIAGENDR==sv)
        for meas,y,x in [("random_pos",df.rpos,None),("morning_pos",df.mpos,None),
                         ("both_pos",df.bothpos,None),("confirmation",df.bothpos,df.rpos)]:
            r=ratio(df,dom,y,x); rows.append(dict(group=lab,sex=sex,measure=meas,**pct(r),
                n_domain=int(dom.sum()),n_random_pos=int((dom&(df.rpos==1)).sum()),
                n_both_pos=int((dom&(df.bothpos==1)).sum())))
t2=pd.DataFrame(rows); t2.to_csv("results/table2_sex_age.csv",index=False)
print("\n",t2.to_string(index=False))

# key contrasts
youth=df.both_samp & df.age.between(6,19); old=df.both_samp & (df.age>=50)
adult=df.both_samp & (df.age>=20)
g1219=df.both_samp & df.age.between(12,19) & (df.RIAGENDR==2)
b1219=df.both_samp & df.age.between(12,19) & (df.RIAGENDR==1)
contrasts={
 "confirm_youth_minus_50plus": diff(df,youth,df.bothpos,df.rpos, old,df.bothpos,df.rpos),
 "confirm_youth_minus_20plus": diff(df,youth,df.bothpos,df.rpos, adult,df.bothpos,df.rpos),
 "randompos_youth_minus_50plus": diff(df,youth,df.rpos,None, old,df.rpos,None),
 "bothpos_youth_minus_50plus": diff(df,youth,df.bothpos,None, old,df.bothpos,None),
 "sexgap12_19_random_girls_minus_boys": diff(df,g1219,df.rpos,None, b1219,df.rpos,None),
 "sexgap12_19_both_girls_minus_boys": diff(df,g1219,df.bothpos,None, b1219,df.bothpos,None),
 "sexgap12_19_morning_girls_minus_boys": diff(df,g1219,df.mpos,None, b1219,df.mpos,None),
 "sexgap12_19_confirm_girls_minus_boys": diff(df,g1219,df.bothpos,df.rpos, b1219,df.bothpos,df.rpos),
}
contrasts={k:pct(v) for k,v in contrasts.items()}
print("\nCONTRASTS (pp)"); [print(k,v) for k,v in contrasts.items()]

# ---------- Cycle 2a: second-void nonresponse ----------
rows=[]
base=df["first_samp"] & (df.age>=6)
for lab,dom in [("6-19",base&df.age.between(6,19)),("6-11",base&df.age.between(6,11)),
                ("12-19",base&df.age.between(12,19)),("20-49",base&df.age.between(20,49)),
                (">=50",base&(df.age>=50)),
                ("6-19 random+",base&df.age.between(6,19)&(df.rpos==1)),
                ("6-19 random-",base&df.age.between(6,19)&(df.rpos==0)),
                (">=50 random+",base&(df.age>=50)&(df.rpos==1)),
                (">=50 random-",base&(df.age>=50)&(df.rpos==0)),
                ("12-19 girls random+",base&df.age.between(12,19)&(df.RIAGENDR==2)&(df.rpos==1)),
                ("12-19 boys random+",base&df.age.between(12,19)&(df.RIAGENDR==1)&(df.rpos==1))]:
    r=ratio(df,dom,df["second_samp"].astype(float)); rows.append(dict(group=lab,measure="second_response",**pct(r),n_domain=int(dom.sum())))
t3=pd.DataFrame(rows); t3.to_csv("results/table3_response.csv",index=False)
print("\nRESPONSE\n",t3.to_string(index=False))

# IPW: logistic response among first-sample age>=6 (IRLS, unweighted fit,
# predictors incl. first-ACR band so positivity-driven selection is modelled)
d=df[base].copy()
def design(d):
    acr=pd.cut(d.URDACT,[-1,10,30,100,300,1e9],labels=False)
    X=pd.DataFrame({"const":1.0,"age":d.age/10,"age2":(d.age/10)**2,"female":d.female,
        "pir":d.INDFMPIR.fillna(d.INDFMPIR.median()),"pir_miss":d.INDFMPIR.isna().astype(float),
        "bmi":d.BMXBMI.fillna(d.BMXBMI.median()),"bmi_miss":d.BMXBMI.isna().astype(float)})
    for k in range(1,5): X[f"acrband{k}"]=(acr==k).astype(float)
    for k in [2,3,4,5]: X[f"race{k}"]=(d.RIDRETH1==k).astype(float)
    return X.values, list(X.columns)
X,names=design(d); yv=d["second_samp"].values.astype(float)
beta=np.zeros(X.shape[1]); sw=d.WTMEC2YR.values/d.WTMEC2YR.values.mean()
for _ in range(50):
    p=1/(1+np.exp(-X@beta)); W=sw*p*(1-p)
    step=np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(len(beta)), X.T@(sw*(yv-p)))
    beta+=step
    if np.max(np.abs(step))<1e-10: break
d["phat"]=1/(1+np.exp(-X@beta))
print("\nIPW model coefs:",dict(zip(names,np.round(beta,3))))
print("phat range",d.phat.min(),d.phat.max(),"mean resp",yv.mean(),"mean phat",d.phat.mean())
df["WIPW"]=np.nan; df.loc[d.index,"WIPW"]=d.WTMEC2YR/d.phat
ipw={}
for lab,lo,hi in [("6-19",6,19),("12-19",12,19),(">=50",50,200)]:
    dom=df.both_samp & df.age.between(lo,hi)
    for meas,y,x in [("random_pos",df.rpos,None),("both_pos",df.bothpos,None),
                     ("confirmation",df.bothpos,df.rpos)]:
        ipw[f"{lab} {meas}"]=pct(ratio(df,dom,y,x,w="WIPW"))
print("IPW (Taylor treats IPW as fixed weight; p-estimation var ignored):")
[print(k,v) for k,v in ipw.items()]
ipw_diff=pct(diff(df,youth,df.bothpos,df.rpos, old,df.bothpos,df.rpos,w="WIPW"))
print("IPW confirm youth-50plus",ipw_diff)

# worst-case bounds on confirmation among first-sample random-positives
bounds={}
for lab,lo,hi in [("6-19",6,19),(">=50",50,200)]:
    dom=df["first_samp"] & df.age.between(lo,hi) & (df.rpos==1)
    w=df.WTMEC2YR
    tot=w[dom].sum(); conf=w[dom&(df.bothpos==1)].sum(); nonresp=w[dom&~df["second_samp"]].sum()
    bounds[lab]=dict(n=int(dom.sum()),n_nonresp=int((dom&~df["second_samp"]).sum()),
        lower_pct=round(100*conf/tot,3),upper_pct=round(100*(conf+nonresp)/tot,3))
print("BOUNDS confirmation (none/all nonrespondents confirm):",bounds)

# ---------- Cycle 2b: fragility / mechanism ----------
sens={}
# exclude random ACR>=300 from domain
for lab,lo,hi in [("6-19",6,19),(">=50",50,200)]:
    dom=df.both_samp & df.age.between(lo,hi) & (df.URDACT<300)
    sens[f"exclACR300 {lab} confirmation"]=pct(ratio(df,dom,df.bothpos,df.rpos))
    sens[f"exclACR300 {lab} random_pos"]=pct(ratio(df,dom,df.rpos))
# exclude pregnant (RIDEXPRG==1)
dom=df.both_samp & df.age.between(6,19) & (df.RIDEXPRG!=1)
sens["excl pregnant 6-19 confirmation"]=pct(ratio(df,dom,df.bothpos,df.rpos))
sens["n pregnant youth both-sample"]=int((df.both_samp&df.age.between(6,19)&(df.RIDEXPRG==1)).sum())
# confirmation by random-ACR band, youth vs >=50
for lab,lo,hi in [("6-19",6,19),(">=50",50,200)]:
    for blo,bhi in [(30,100),(100,300),(300,1e9)]:
        dom=df.both_samp & df.age.between(lo,hi) & df.URDACT.between(blo,bhi,inclusive="left")
        if dom.sum()>0:
            r=ratio(df,dom,df.mpos); sens[f"confirm {lab} ACR{blo}-{bhi}"]=dict(**pct(r),n_band=int(dom.sum()))
# urine creatinine denominator: weighted median approx via weighted quantile
def wquant(vals,w,q=0.5):
    o=np.argsort(vals); v=np.asarray(vals)[o]; ww=np.asarray(w)[o]
    return float(v[np.searchsorted(np.cumsum(ww),q*ww.sum())])
for lab,dom in [("girls12-19",df.both_samp&df.age.between(12,19)&(df.RIAGENDR==2)),
                ("boys12-19",df.both_samp&df.age.between(12,19)&(df.RIAGENDR==1)),
                ("6-11",df.both_samp&df.age.between(6,11)),
                (">=50",df.both_samp&(df.age>=50))]:
    sens[f"median urine creatinine mg/dL {lab}"]=round(wquant(df.URXUCR[dom],df.WTMEC2YR[dom]),1)
    sens[f"median urine albumin ug/mL {lab}"]=round(wquant(df.URXUMA[dom],df.WTMEC2YR[dom]),2)
    sens[f"median random ACR {lab}"]=round(wquant(df.URDACT[dom],df.WTMEC2YR[dom]),2)
    sens[f"median morning ACR {lab}"]=round(wquant(df.URDACT2[dom],df.WTMEC2YR[dom]),2)
# PSU jackknife youth confirmation
jk=[]
for (h,j),idx in df.groupby(["SDMVSTRA","SDMVPSU"]).groups.items():
    dd=df.drop(index=idx); dom=dd.both_samp & dd.age.between(6,19)
    if (dom&(dd.rpos==1)).sum()>0:
        jk.append(100*(dd.WTMEC2YR[dom&(dd.bothpos==1)].sum()/dd.WTMEC2YR[dom&(dd.rpos==1)].sum()))
sens["PSU jackknife youth confirmation min/max %"]=[round(min(jk),2),round(max(jk),2)]
print("\nSENSITIVITIES"); [print(k,v) for k,v in sens.items()]

json.dump(dict(contrasts=contrasts,ipw=ipw,ipw_diff=ipw_diff,bounds=bounds,
               sensitivities={k:(v if not isinstance(v,dict) else v) for k,v in sens.items()},
               ipw_coefs=dict(zip(names,np.round(beta,4).tolist()))),
          open("results/summary.json","w"),indent=1,default=str)
# flow counts
flow=dict(mec_examined=int(len(df)),
  age6plus_first=int((df["first_samp"]&(df.age>=6)).sum()),
  age6plus_both=int((df.both_samp&(df.age>=6)).sum()),
  youth_first=int((df["first_samp"]&df.age.between(6,19)).sum()),
  youth_both=int((df.both_samp&df.age.between(6,19)).sum()),
  youth_random_pos_both=int((youth&(df.rpos==1)).sum()),
  youth_both_pos=int((youth&(df.bothpos==1)).sum()),
  strata=int(df.SDMVSTRA.nunique()),psu=int(df.groupby(['SDMVSTRA','SDMVPSU']).ngroups))
print("\nFLOW",flow); json.dump(flow,open("results/flow.json","w"),indent=1)

# --- validation extras ---
chk=df[df.both_samp]
print("URDACT recompute max abs diff", float((chk.URDACT-100*chk.URXUMA/chk.URXUCR).abs().max()),
      "URDACT2", float((chk.URDACT2-100*chk.URXUMA2/chk.URXUCR2).abs().max()))
for lab,dom in [("6-19",youth),(">=50",old),(">=20",adult)]:
    sub=df[dom]; w=sub.WTMEC2YR/sub.WTMEC2YR.sum()
    po=float((w*((sub.rpos==1)==(sub.mpos==1))).sum())
    pr=float((w*(sub.rpos==1)).sum()); pm=float((w*(sub.mpos==1)).sum())
    pe=pr*pm+(1-pr)*(1-pm); print(f"kappa {lab} agreement={po*100:.2f}% kappa={(po-pe)/(1-pe):.3f} inflation random/both={pr/float((w*(sub.bothpos==1)).sum()):.2f}x")

# response-cell IPW sensitivity: cells age-band x sex x random-positive (weighted response rate)
df["ageband"]=pd.cut(df.age,[5,11,15,19,49,200],labels=False)
cell=df[df["first_samp"]&(df.age>=6)].groupby(["ageband","RIAGENDR","rpos"]).apply(
    lambda g: pd.Series({"resp":(g.WTMEC2YR*g["second_samp"]).sum()/g.WTMEC2YR.sum()}))
df=df.merge(cell.reset_index(),on=["ageband","RIAGENDR","rpos"],how="left"); df["WCELL"]=df.WTMEC2YR/df.resp
for lab,lo,hi in [("6-19",6,19),(">=50",50,200)]:
    dom=df.both_samp & df.age.between(lo,hi)
    print("CELL-IPW",lab,"random",pct(ratio(df,dom,df.rpos,w="WCELL")),
          "both",pct(ratio(df,dom,df.bothpos,w="WCELL")),
          "confirm",pct(ratio(df,dom,df.bothpos,df.rpos,w="WCELL")))
