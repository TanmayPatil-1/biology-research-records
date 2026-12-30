# Post-hoc (labeled) anti-TPO decomposition; see README. Run after download_data.py.
# Post-hoc (labeled): is the TPO evening deficit robust to age spec / subsample / survey cycle?
import os, numpy as np, pandas as pd
from scipy import stats
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"01_falsification_battery.py")).read().split("# outcome:")[0])
# B loaded; check TPO availability by survey cycle x session
print(B.groupby(["cycle","PHDSESN"]).LBXTPO.agg(["count","size"]))
print("age by TPO measured", B.groupby(B.LBXTPO.notna()).RIDAGEYR.mean())
def wlsX(d,ycol,Xcols):
    d=d.dropna(subset=[ycol,"wt","cluster"]+Xcols[1])
    X=np.column_stack(Xcols[0](d)); y=d[ycol].values.astype(float); w=d.wt.values
    XtW=X.T*w; inv=np.linalg.pinv(XtW@X); beta=inv@(XtW@y); r=y-X@beta
    sc=X*(w*r)[:,None]; meat=np.zeros((X.shape[1],X.shape[1]))
    for _,idx in pd.Series(np.arange(len(d))).groupby(d.cluster.values):
        s=sc[idx.values].sum(axis=0); meat+=np.outer(s,s)
    cov=inv@meat@inv; se=np.sqrt(np.diag(cov))
    return len(d), [(beta[i]*100,se[i]*100,2*stats.norm.sf(abs(beta[i]/se[i]))) for i in (1,2)], ((beta[2]-beta[1])*100, np.sqrt(cov[2,2]+cov[1,1]-2*cov[1,2])*100)
def base(d,age_mode="quad",bmi=True,pir=False,sexage=False):
    cols=[np.ones(len(d)),(d.PHDSESN==1).astype(float),(d.PHDSESN==2).astype(float)]
    need=[]
    if age_mode=="quad": cols+=[d.RIDAGEYR/10,(d.RIDAGEYR/10)**2]
    elif age_mode=="cubic": cols+=[d.RIDAGEYR/10,(d.RIDAGEYR/10)**2,(d.RIDAGEYR/10)**3]
    elif age_mode=="bands":
        for lo in [30,40,50,60,70]: cols.append(((d.RIDAGEYR>=lo)&(d.RIDAGEYR<lo+10 if lo<70 else True)).astype(float))
    cols.append((d.RIAGENDR==2).astype(float))
    if sexage: cols.append((d.RIAGENDR==2)*d.RIDAGEYR/10)
    for r in [2,3,4,5]: cols.append((d.RIDRETH1==r).astype(float))
    for c in [1,2]: cols.append((d.cycle==c).astype(float))
    if bmi: cols.append(d.BMXBMI); need+=["BMXBMI"]
    if pir: cols.append(d.INDFMPIR); need+=["INDFMPIR"]
    return cols, ["RIDAGEYR","RIAGENDR","RIDRETH1","cycle"]+need
for label,kw in [("primary quad+bmi",{}),("cubic",{"age_mode":"cubic"}),("age bands",{"age_mode":"bands"}),
                 ("no BMI",{"bmi":False}),("+PIR",{"pir":True}),("sex x age",{"sexage":True})]:
    n,res,ea=wlsX(B,"L_tpo",(lambda d,kw=kw: base(d,**kw)[0], base(B,**kw)[1]))
    print(label,"n",n,"aft %.2f (se %.2f p %.3f) eve %.2f (se %.2f p %.3f) eve-aft %.2f (se %.2f)"%(res[0]+res[1]+ea))
for c in range(3):
    sub=B[B.cycle==c]
    n,res,ea=wlsX(sub,"L_tpo",(lambda d: [np.ones(len(d)),(d.PHDSESN==1).astype(float),(d.PHDSESN==2).astype(float),d.RIDAGEYR/10,(d.RIDAGEYR/10)**2,(d.RIAGENDR==2).astype(float)]+[(d.RIDRETH1==r).astype(float) for r in [2,3,4,5]]+[d.BMXBMI],
                               ["RIDAGEYR","RIAGENDR","RIDRETH1","BMXBMI"]))
    print(f"survey cycle {c} n={n} aft {res[0][0]:.2f} eve {res[1][0]:.2f} (p {res[1][2]:.3f})")
for label,sub in [("women",B[B.RIAGENDR==2]),("men",B[B.RIAGENDR==1]),("age>=40",B[B.RIDAGEYR>=40]),("age20-39",B[B.RIDAGEYR<40])]:
    n,res,ea=wlsX(sub,"L_tpo",(lambda d: base(d)[0], base(sub)[1]))
    print(label,"n",n,"aft %.2f eve %.2f (p %.3f) eve-aft %.2f"%(res[0][0],res[1][0],res[1][2],ea[0]))
# TPO>4? alt cutoff check distribution
for cut in [4,9,20]:
    B["tmp"]=np.where(B.LBXTPO.isna(),np.nan,(B.LBXTPO>cut).astype(float))
    n,res,ea=wlsX(B,"tmp",(lambda d: base(d)[0], base(B)[1]))
    print(f"cut>{cut} prev~{B.tmp.mean()*100:.1f}% aft {res[0][0]:.2f} eve {res[1][0]:.2f} (p {res[1][2]:.3f})")
print("\nTPO>9 weighted % / events / n by survey cycle x session")
for (c,s),g in B.dropna(subset=["L_tpo"]).groupby(["cycle","PHDSESN"]):
    print(c,int(s),round(np.average(g.L_tpo,weights=g.wt)*100,2),int(g.L_tpo.sum()),len(g),
          "age",round(np.average(g.RIDAGEYR,weights=g.wt),1),"fem%",round(np.average(g.RIAGENDR==2,weights=g.wt)*100,1))

# --- Write results/tpo_decomposition.csv (the table Figure 1B reads) ---
# n_measured = n in the adjusted model for that cycle (complete cases).
_cycle_labels = ["2007-08", "2009-10", "2011-12"]
_cycle_notes = ["inside bound",
                "drives pooled fail; small evening cell",
                "null; only cycle overlapping 2011-18 evening claims"]
_rows = []
for c in range(3):
    sub = B[B.cycle == c]
    n, res, _ea = wlsX(sub, "L_tpo", (lambda d: [np.ones(len(d)), (d.PHDSESN == 1).astype(float), (d.PHDSESN == 2).astype(float), d.RIDAGEYR / 10, (d.RIDAGEYR / 10) ** 2, (d.RIAGENDR == 2).astype(float)] + [(d.RIDRETH1 == r).astype(float) for r in [2, 3, 4, 5]] + [d.BMXBMI],
                                       ["RIDAGEYR", "RIAGENDR", "RIDRETH1", "BMXBMI"]))
    meas = sub.dropna(subset=["L_tpo"])
    raw = {int(s): np.average(g.L_tpo, weights=g.wt) * 100 for s, g in meas.groupby("PHDSESN")}
    eve = meas[meas.PHDSESN == 2]
    _rows.append({"cycle": _cycle_labels[c], "n_measured": n,
                  "adj_eve_morn_pp": round(res[1][0], 2), "adj_aft_morn_pp": round(res[0][0], 2),
                  "raw_morn_pct": round(raw[0], 2), "raw_aft_pct": round(raw[1], 2),
                  "raw_eve_pct": round(raw[2], 2),
                  "eve_events": int(eve.L_tpo.sum()), "eve_n": len(eve),
                  "note": _cycle_notes[c]})
_n, _res, _ea = wlsX(B, "L_tpo", (lambda d: base(d)[0], base(B)[1]))
_meas = B.dropna(subset=["L_tpo"])
_raw = {int(s): np.average(g.L_tpo, weights=g.wt) * 100 for s, g in _meas.groupby("PHDSESN")}
_eve = _meas[_meas.PHDSESN == 2]
_rows.append({"cycle": "pooled_2007-12", "n_measured": _n,
              "adj_eve_morn_pp": round(_res[1][0], 2), "adj_aft_morn_pp": round(_res[0][0], 2),
              "raw_morn_pct": round(_raw[0], 2), "raw_aft_pct": round(_raw[1], 2),
              "raw_eve_pct": round(_raw[2], 2),
              "eve_events": int(_eve.L_tpo.sum()), "eve_n": len(_eve),
              "note": "adj eve p=.040 exceeds ±2.0pp bound (strict material failure)"})
_out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "results", "tpo_decomposition.csv")
pd.DataFrame(_rows).to_csv(_out, index=False, float_format="%.2f")
print("wrote", _out)
