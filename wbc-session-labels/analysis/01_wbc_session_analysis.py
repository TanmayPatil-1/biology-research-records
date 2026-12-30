#!/usr/bin/env python3
"""WBC exam-session labels, NHANES 2011-2018 (cycles G/H/I/J).
Reads public-use .xpt files from scratch outside this package
(see ../download_data.py).
Survey-weighted linear models, PSU sandwich SEs. Writes ../results/."""
import json, numpy as np, pandas as pd
from scipy import stats
from pathlib import Path
import os, tempfile
BASE = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
W6 = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
          or Path(tempfile.gettempdir()) / "wbc-session-labels-scratch")
(BASE / "results").mkdir(exist_ok=True)
CYCLES = [("G","2011-12"),("H","2013-14"),("I","2015-16"),("J","2017-18")]
frames=[]
for suf,lab in CYCLES:
    demo=pd.read_sas(W6/f"DEMO_{suf}.xpt",format="xport")[["SEQN","RIDAGEYR","RIAGENDR","RIDRETH1","RIDEXPRG","WTMEC2YR","SDMVSTRA","SDMVPSU"]]
    fast=pd.read_sas(W6/f"FASTQX_{suf}.xpt",format="xport")[["SEQN","PHDSESN"]]
    cbc=pd.read_sas(W6/f"CBC_{suf}.xpt",format="xport")[["SEQN","LBXWBCSI"]]
    bmx=pd.read_sas(W6/f"BMX_{suf}.xpt",format="xport")[["SEQN","BMXBMI"]]
    df=demo.merge(fast,on="SEQN",how="left").merge(cbc,on="SEQN",how="left").merge(bmx,on="SEQN",how="left")
    df["cycle"]=lab; frames.append(df)
d=pd.concat(frames,ignore_index=True)
d=d.rename(columns={"RIDAGEYR":"age","RIAGENDR":"sex","RIDRETH1":"race","PHDSESN":"session","BMXBMI":"bmi"})
d["session"]=d.session.round(); d["psu"]=d.SDMVPSU.round()
d["stratum"]=d.cycle+"_"+d.SDMVSTRA.astype(str)
a=d[(d.age>=20)&d.session.isin([0,1,2])&~(d.RIDEXPRG==1)&(d.WTMEC2YR>0)&d.LBXWBCSI.notna()].copy()
a["w"]=a.WTMEC2YR/4
a["female"]=(a.sex==2).astype(float); a["age10"]=a.age/10; a["age10sq"]=a.age10**2; a["bmi10"]=a.bmi/10
a["wbc"]=a.LBXWBCSI
a["leukocytosis"]=(a.wbc>11).astype(float); a["leukopenia"]=(a.wbc<4).astype(float)
a["black"]=(a.race==4)
a["is1314"]=(a.cycle=="2013-14").astype(float)
a["post"]=(a.cycle!="2011-12").astype(float)  # DxH 800 era
print(f"analytic n={len(a)}"); print(a.groupby(["cycle","session"]).size().unstack())
# session mix by cycle (weighted %) — drift check
mix=a.groupby(["cycle","session"])["w"].sum().unstack()
print("weighted session mix %:\n",(100*mix.div(mix.sum(1),axis=0)).round(1))

# ---------- survey WLS with custom design ----------
def build(df, mode):
    """mode: per_cycle | pooled | interact_cycle | interact_1314 | interact_post | black_stratum"""
    cols=[np.ones(len(df)),(df.session==1).astype(float).values,(df.session==2).astype(float).values]
    names=["int","aft","eve"]
    for c in ["age10","age10sq","female","bmi10"]:
        cols.append(df[c].values.astype(float)); names.append(c)
    if mode!="black_stratum":
        for v in sorted(df.race.dropna().unique())[1:]:
            cols.append((df.race==v).astype(float).values); names.append(f"race{int(v)}")
    cycs=sorted(df.cycle.unique())
    if mode in ("pooled","interact_cycle","interact_1314","interact_post","black_stratum") and len(cycs)>1:
        for v in cycs[1:]:
            cols.append((df.cycle==v).astype(float).values); names.append(f"cyc{v}")
    if mode=="interact_cycle":
        for v in cycs[1:]:
            cols.append(((df.session==1)&(df.cycle==v)).astype(float).values); names.append(f"aftX{v}")
            cols.append(((df.session==2)&(df.cycle==v)).astype(float).values); names.append(f"eveX{v}")
    if mode=="interact_1314":
        cols.append(((df.session==1)*df.is1314).values); names.append("aftX1314")
        cols.append(((df.session==2)*df.is1314).values); names.append("eveX1314")
    if mode=="interact_post":
        cols.append(((df.session==1)*df.post).values); names.append("aftXpost")
        cols.append(((df.session==2)*df.post).values); names.append("eveXpost")
    return np.column_stack(cols),names

def fit(df,y,mode):
    X,names=build(df,mode)
    ok=df[y].notna().values & np.isfinite(X).all(axis=1)
    sub=df[ok]; X=X[ok]; yv=sub[y].values.astype(float); w=sub.w.values
    XtW=X.T*w; bread=np.linalg.pinv(XtW@X); beta=bread@(XtW@yv); resid=yv-X@beta
    S=pd.DataFrame(X*(w*resid)[:,None]); S["h"]=sub.stratum.values; S["p"]=sub.psu.values
    tot=S.groupby(["h","p"]).sum(numeric_only=True); meat=np.zeros((X.shape[1],X.shape[1]))
    for h,g in tot.groupby(level=0):
        G=g.values
        if len(G)>1:
            Gc=G-G.mean(0); meat+=len(G)/(len(G)-1)*(Gc.T@Gc)
    return dict(beta=beta,V=bread@meat@bread,names=names,n=int(ok.sum()))

def contrast(f,wd,scale=100):
    c=np.zeros(len(f["beta"]))
    for nm,v in wd.items(): c[f["names"].index(nm)]=v
    b=c@f["beta"]*scale; se=np.sqrt(c@f["V"]@c)*scale
    return dict(est=float(b),se=float(se),p=float(2*stats.norm.sf(abs(b/se))),
                lo=float(b-1.96*se),hi=float(b+1.96*se),n=f["n"])
def wald(f,nms):
    idx=[f["names"].index(n) for n in nms]; b=f["beta"][idx]; V=f["V"][np.ix_(idx,idx)]
    chi2=float(b@np.linalg.pinv(V)@b)
    return dict(chi2=chi2,df=len(idx),p=float(stats.chi2.sf(chi2,len(idx))))

def var_total(z,stratum,psu):
    s=pd.DataFrame({"z":z,"h":stratum,"p":psu}).groupby(["h","p"])["z"].sum().reset_index(); v=0.
    for _,g in s.groupby("h"):
        if len(g)>1: v+=len(g)/(len(g)-1)*float(((g.z-g.z.mean())**2).sum())
    return v
def wmean(df,y,mask):
    ok=np.asarray(mask,bool)&df[y].notna().values; sub=df[ok]; W=sub.w.sum()
    mu=float((sub.w*sub[y]).sum()/W); z=np.zeros(len(df))
    z[np.where(ok)[0]]=(sub.w*(sub[y]-mu)/W).values
    ev=int(sub[y].sum()) if set(sub[y].unique())<={0.,1.} else None
    return dict(n=int(ok.sum()),events=ev,est=mu,se=float(np.sqrt(var_total(z,df.stratum.values,df.psu.values))))

OUTS=[("wbc",1),("leukocytosis",100),("leukopenia",100)]
R={}

# ---------- 1. per-cycle ----------
rows=[]
for cyc in [c for _,c in CYCLES]:
    sub=a[a.cycle==cyc]
    for y,sc in OUTS:
        f=fit(sub,y,"per_cycle"); r={"cycle":cyc,"outcome":y,"n_adj":f["n"]}
        for s,nm in [(0,"morn"),(1,"aft"),(2,"eve")]:
            m=wmean(a,y,(a.cycle==cyc)&(a.session==s))
            r[nm]=m["est"]*sc; r[nm+"_se"]=m["se"]*sc; r[nm+"_n"]=m["n"]; r[nm+"_events"]=m["events"]
        for nm,wd in [("adj_aft",{"aft":1}),("adj_eve",{"eve":1}),("adj_eve_aft",{"eve":1,"aft":-1})]:
            c=contrast(f,wd,sc); r[nm]=c["est"]; r[nm+"_se"]=c["se"]; r[nm+"_p"]=c["p"]; r[nm+"_lo"]=c["lo"]; r[nm+"_hi"]=c["hi"]
        rows.append(r)
        print(f"{cyc} {y}: {r['morn']:.2f}/{r['aft']:.2f}/{r['eve']:.2f} adjA {r['adj_aft']:+.2f}(p={r['adj_aft_p']:.3g}) "
              f"adjE {r['adj_eve']:+.2f} [{r['adj_eve_lo']:+.2f},{r['adj_eve_hi']:+.2f}] p={r['adj_eve_p']:.3g} E-A {r['adj_eve_aft']:+.2f} n={r['morn_n']}/{r['aft_n']}/{r['eve_n']}")
pd.DataFrame(rows).to_csv(BASE/"results"/"per_cycle.csv",index=False)
R["per_cycle"]=rows

# ---------- 2. pooled, excl-1314, only-1314, era splits ----------
rows=[]
subsets=[("pooled_all",a),("excl_2013-14",a[a.cycle!="2013-14"]),("only_2013-14",a[a.cycle=="2013-14"]),
         ("pre_2011-12_only",a[a.cycle=="2011-12"]),("post_2013-18",a[a.cycle!="2011-12"]),
         ("excl_2011-12",a[a.cycle!="2011-12"])]
for nm,sub in subsets:
    for y,sc in OUTS:
        f=fit(sub,y,"pooled"); r={"subset":nm,"outcome":y,"n":f["n"]}
        for k,wd in [("aft",{"aft":1}),("eve",{"eve":1}),("eve_aft",{"eve":1,"aft":-1})]:
            c=contrast(f,wd,sc); r[k]=c["est"]; r[k+"_se"]=c["se"]; r[k+"_p"]=c["p"]; r[k+"_lo"]=c["lo"]; r[k+"_hi"]=c["hi"]
        rows.append(r); print(f"{nm} {y}: adjA {r['aft']:+.3f} adjE {r['eve']:+.3f} [{r['eve_lo']:+.3f},{r['eve_hi']:+.3f}] p={r['eve_p']:.3g} n={r['n']}")
pd.DataFrame(rows).to_csv(BASE/"results"/"pooled_sensitivities.csv",index=False)
R["pooled"]=rows

# ---------- 3. formal interactions ----------
rows=[]
for y,sc in OUTS:
    f=fit(a,y,"interact_cycle")
    j6=wald(f,[n for n in f["names"] if "X20" in n])
    jeve=wald(f,[n for n in f["names"] if n.startswith("eveX")])
    r={"outcome":y,"test":"cycle_x_session_joint6df","chi2":j6["chi2"],"df":j6["df"],"p":j6["p"]}
    rows.append(r); print(y,"cycleXsession 6df",j6," eve-only 3df",jeve)
    rows.append({"outcome":y,"test":"cycle_x_eve_joint3df","chi2":jeve["chi2"],"df":jeve["df"],"p":jeve["p"]})
    # per-cycle eve gradient implied by interaction model (2011-12 = base)
    for cyc in [c for _,c in CYCLES]:
        wd={"eve":1} if cyc=="2011-12" else {"eve":1,f"eveX{cyc}":1}
        c=contrast(f,wd,sc); print(f"  interact-model eve {cyc}: {c['est']:+.3f} [{c['lo']:+.3f},{c['hi']:+.3f}] p={c['p']:.3g}")
    # 2013-14 vs others
    f2=fit(a,y,"interact_1314")
    j2=wald(f2,["aftX1314","eveX1314"])
    rows.append({"outcome":y,"test":"is1314_x_session_joint2df","chi2":j2["chi2"],"df":2,"p":j2["p"]})
    for nm,wd in [("eve_gradient_others",{"eve":1}),("eve_gradient_1314",{"eve":1,"eveX1314":1}),
                  ("eve_interaction_diff_1314_minus_others",{"eveX1314":1}),
                  ("aft_gradient_others",{"aft":1}),("aft_gradient_1314",{"aft":1,"aftX1314":1}),
                  ("aft_interaction_diff",{"aftX1314":1}),
                  # level: morning 2013-14 vs 2011-12 = cyc2013-14 FE; vs avg of other cycles:
                  ("level_morning_1314_vs_2011-12",{"cyc2013-14":1}),
                  ("level_morning_1314_vs_avg_others",{"cyc2013-14":1,"cyc2015-16":-1/3,"cyc2017-18":-1/3}),
                  ("level_morning_2015-16_vs_2011-12",{"cyc2015-16":1}),
                  ("level_morning_2017-18_vs_2011-12",{"cyc2017-18":1})]:
        c=contrast(f2,wd,sc)
        rows.append({"outcome":y,"test":nm,"est":c["est"],"se":c["se"],"lo":c["lo"],"hi":c["hi"],"p":c["p"],"n":c["n"]})
        print(f"  1314-model {y} {nm}: {c['est']:+.3f} [{c['lo']:+.3f},{c['hi']:+.3f}] p={c['p']:.3g}")
    print(f"  1314 joint2df {j2}")
    # pre/post analyzer era
    f3=fit(a,y,"interact_post")
    j3=wald(f3,["aftXpost","eveXpost"])
    rows.append({"outcome":y,"test":"post2013_x_session_joint2df","chi2":j3["chi2"],"df":2,"p":j3["p"]})
    for nm,wd in [("eve_gradient_pre2011-12",{"eve":1}),("eve_gradient_post2013-18",{"eve":1,"eveXpost":1}),
                  ("eve_interaction_diff_post_minus_pre",{"eveXpost":1})]:
        c=contrast(f3,wd,sc)
        rows.append({"outcome":y,"test":nm,"est":c["est"],"se":c["se"],"lo":c["lo"],"hi":c["hi"],"p":c["p"],"n":c["n"]})
        print(f"  era-model {y} {nm}: {c['est']:+.3f} [{c['lo']:+.3f},{c['hi']:+.3f}] p={c['p']:.3g}")
    print(f"  era joint2df {j3}")
pd.DataFrame(rows).to_csv(BASE/"results"/"interactions.csv",index=False)
R["interactions"]=rows

# heterogeneity Q of per-cycle eve (inverse-variance, descriptive)
for y,sc in OUTS:
    ests,ses=[],[]
    for cyc in [c for _,c in CYCLES]:
        c=contrast(fit(a[a.cycle==cyc],y,"per_cycle"),{"eve":1},sc); ests.append(c["est"]); ses.append(c["se"])
    ests,ses=np.array(ests),np.array(ses); wgt=1/ses**2; mu=(wgt*ests).sum()/wgt.sum()
    Q=float((wgt*(ests-mu)**2).sum())
    print(y,"per-cycle eve",ests.round(3),"Q",round(Q,2),"p",round(float(stats.chi2.sf(Q,3)),3),
          "I2%",round(max(0,(Q-3)/Q)*100,1) if Q>0 else 0)
    R[f"heterogeneity_{y}"]=dict(ests=ests.tolist(),ses=ses.tolist(),Q=Q,p=float(stats.chi2.sf(Q,3)))

# ---------- 4. NH Black leukopenia by cycle ----------
rows=[]
blk=a[a.black]
for cyc in [c for _,c in CYCLES]+["pooled","excl_2013-14"]:
    sub=blk if cyc=="pooled" else blk[blk.cycle!="2013-14"] if cyc=="excl_2013-14" else blk[blk.cycle==cyc]
    for y,sc in [("leukopenia",100),("wbc",1),("leukocytosis",100)]:
        mode="black_stratum" if cyc in ("pooled","excl_2013-14") else "per_cycle"
        # per_cycle mode includes race dummies; black stratum race const -> use black_stratum always
        f=fit(sub,y,"black_stratum"); r={"cycle":cyc,"outcome":y,"n_adj":f["n"]}
        for s,nm in [(0,"morn"),(1,"aft"),(2,"eve")]:
            m=wmean(a,y,(a.black)&(a.session==s)&((a.cycle==cyc) if cyc not in ("pooled","excl_2013-14")
                        else (a.cycle!="2013-14") if cyc=="excl_2013-14" else True))
            r[nm]=m["est"]*sc; r[nm+"_se"]=m["se"]*sc; r[nm+"_n"]=m["n"]; r[nm+"_events"]=m["events"]
        for nm,wd in [("adj_aft",{"aft":1}),("adj_eve",{"eve":1})]:
            c=contrast(f,wd,sc); r[nm]=c["est"]; r[nm+"_se"]=c["se"]; r[nm+"_p"]=c["p"]; r[nm+"_lo"]=c["lo"]; r[nm+"_hi"]=c["hi"]
        r["powered_eve"] = bool(r["morn_events"] is not None and r["eve_events"] is not None
                                and r["morn_events"]>=10 and r["eve_events"]>=10) if y=="leukopenia" else None
        rows.append(r)
        print(f"NHBlack {cyc} {y}: {r['morn']:.2f}/{r['aft']:.2f}/{r['eve']:.2f} adjE {r['adj_eve']:+.2f} [{r['adj_eve_lo']:+.2f},{r['adj_eve_hi']:+.2f}] "
              f"p={r['adj_eve_p']:.3g} n={r['morn_n']}/{r['aft_n']}/{r['eve_n']} ev={r['morn_events']}/{r['aft_events']}/{r['eve_events']}")
pd.DataFrame(rows).to_csv(BASE/"results"/"nhblack_by_cycle.csv",index=False)
R["nhblack"]=rows
# NH Black leukopenia cycle x session interaction (pooled black stratum, custom: reuse interact via black subset)
# build manually: temporarily fit on blk with interact_cycle but race dummies constant -> drop by mode hack
# (race all 4, sorted unique [4], [1:] empty, so interact_cycle is safe)
for y,sc in [("leukopenia",100),("wbc",1)]:
    f=fit(blk,y,"interact_cycle")
    j=wald(f,[n for n in f["names"] if "X20" in n]); je=wald(f,[n for n in f["names"] if n.startswith("eveX")])
    print(f"NHBlack {y} cycleXsession 6df {j} eve3df {je}")
    R[f"nhblack_interaction_{y}"]=dict(joint6=j,eve3=je)
    f2=fit(blk,y,"interact_1314")
    c=contrast(f2,{"eveX1314":1},sc); co=contrast(f2,{"eve":1},sc)
    print(f"NHBlack {y} eve others {co['est']:+.3f} p={co['p']:.3g}; 1314 diff {c['est']:+.3f} p={c['p']:.3g}")
    R[f"nhblack_1314_{y}"]=dict(eve_others=co,diff=c)

json.dump(R,open(BASE/"results"/"results.json","w"),indent=1,default=str)
print("DONE")
