#!/usr/bin/env python3
"""NHANES 2005-08 urine creatinine correction: Taylor-linearized domain estimates.
Correction (CDC ALB_CR_E analytic notes): adjust pre-2007 urine creatinine (mg/dL)
 <75: (1.02*sqrt(X)-0.36)^2 ; 75-<250: (1.05*sqrt(X)-0.74)^2 ; >=250: (1.01*sqrt(X)-0.10)^2
ACR mg/g = 100*URXUMA(ug/mL=mg/L)/URXUCR(mg/dL)
Design: WTMEC2YR, SDMVSTRA, SDMVPSU. Domain ratio estimator, Taylor linearization.
"""
import pandas as pd, numpy as np, os, json
from scipy import stats
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(cycle, suffix):
    alb=pd.read_sas(f"{BASE}/data/ALB_CR_{suffix}.xpt")
    demo=pd.read_sas(f"{BASE}/data/DEMO_{suffix}.xpt")
    diq=pd.read_sas(f"{BASE}/data/DIQ_{suffix}.xpt")[["SEQN","DIQ010"]]
    df=demo.merge(alb,on="SEQN",how="left").merge(diq,on="SEQN",how="left")
    df["cycle"]=cycle
    # clean tiny SAS missing artifacts
    for c in ["RIDAGEYR","URXUMA","URXUCR"]:
        df.loc[df[c]<1e-30,c]=np.nan
    df.loc[df["RIDAGEYR"]>120,"RIDAGEYR"]=np.nan
    return df
d=pd.concat([load("2005-06","D"),load("2007-08","E")],ignore_index=True)
def adj_ucr(x):
    x=np.asarray(x,float); y=np.full_like(x,np.nan)
    m=x<75; y[m]=(1.02*np.sqrt(x[m])-0.36)**2
    m=(x>=75)&(x<250); y[m]=(1.05*np.sqrt(x[m])-0.74)**2
    m=x>=250; y[m]=(1.01*np.sqrt(x[m])-0.10)**2
    return y
d["UCR_raw"]=d["URXUCR"]
d["UCR_adj"]=np.where(d["cycle"]=="2005-06",adj_ucr(d["URXUCR"]),d["URXUCR"])
# also hypothetical adj applied to 07-08 (should NOT) for attack check only
d["ACR_raw"]=100*d["URXUMA"]/d["UCR_raw"]
d["ACR_adj"]=100*d["URXUMA"]/d["UCR_adj"]
d["pregnant"]=(d["RIDEXPRG"]==1)
d["diabetes"]=(d["DIQ010"]==1)
pass  # participant-level extract intentionally not written

# precompute PSU index (strata are distinct across cycles: check printed below)
_psu_key=d["SDMVSTRA"].astype(str)+"_"+d["SDMVPSU"].astype(str)
_psu_codes,_psu_uniques=pd.factorize(_psu_key)
_stra_of_psu=np.array([float(k.split("_")[0]) for k in _psu_uniques])
_stra_codes,_stra_uniques=pd.factorize(_stra_of_psu)
def taylor(df, domain, y):
    mask=domain & np.isfinite(y); yy=y[mask]
    w=df["WTMEC2YR"].values[mask]; W=w.sum(); R=(w*yy).sum()/W
    z=np.zeros(len(df)); z[mask]=w*(yy-R)/W
    psu_tot=np.bincount(_psu_codes,weights=z,minlength=len(_psu_uniques))
    var=0.0
    for s in range(len(_stra_uniques)):
        v=psu_tot[_stra_codes==s]; n=len(v)
        if n>=2: var+=n/(n-1)*((v-v.mean())**2).sum()
    psu_in=np.unique(_psu_codes[mask]); stra_in=np.unique(_stra_codes[psu_in])
    return R, np.sqrt(var), len(psu_in)-len(stra_in), int(mask.sum())

def est_row(label, df, domain, y, scale=1.0):
    R,se,dfree,n=taylor(df,domain,np.asarray(y,float))
    t=stats.t.ppf(0.975,dfree)
    return dict(estimand=label,n=n,est=R*scale,se=se*scale,ci_lo=(R-t*se)*scale,ci_hi=(R+t*se)*scale,df=dfree)

rows=[]
def add_pop(pop_label, pop_mask):
    for cyc in ["2005-06","2007-08","2005-08 pooled"]:
        if cyc=="2005-08 pooled":
            df=d.copy(); df["WTMEC2YR"]=df["WTMEC2YR"]/2
            # strata already distinct across cycles? verify in report; keep as is
            cm=np.ones(len(d),bool)
        else:
            df=d; cm=(d["cycle"]==cyc).values
        dom=pop_mask & cm & d["ACR_raw"].notna().values
        for ver in ["raw","adj"]:
            acr=d[f"ACR_{ver}"].values
            rows.append({**est_row(f"{pop_label}|{cyc}|{ver}|albuminuria>=30",df,dom,(acr>=30).astype(float),100)})
            rows.append({**est_row(f"{pop_label}|{cyc}|{ver}|micro30-299",df,dom,((acr>=30)&(acr<300)).astype(float),100)})
            rows.append({**est_row(f"{pop_label}|{cyc}|{ver}|macro>=300",df,dom,(acr>=300).astype(float),100)})
            rows.append({**est_row(f"{pop_label}|{cyc}|{ver}|ACR>=10",df,dom,(acr>=10).astype(float),100)})
            rows.append({**est_row(f"{pop_label}|{cyc}|{ver}|geomeanACR",df,dom,np.log(acr),1)})  # log scale, exponentiate later
            rows.append({**est_row(f"{pop_label}|{cyc}|{ver}|meanUCR",df,dom,d[f"UCR_{ver}"].values,1)})
        # paired diff adj-raw albuminuria (same persons) via linearized diff of indicators
        diff=((d["ACR_adj"].values>=30).astype(float)-(d["ACR_raw"].values>=30).astype(float))
        rows.append({**est_row(f"{pop_label}|{cyc}|paired_diff_pp|albuminuria>=30",df,dom,diff,100)})
        diff10=((d["ACR_adj"].values>=10).astype(float)-(d["ACR_raw"].values>=10).astype(float))
        rows.append({**est_row(f"{pop_label}|{cyc}|paired_diff_pp|ACR>=10",df,dom,diff10,100)})
        # reclassification up / down
        up=((d["ACR_raw"].values<30)&(d["ACR_adj"].values>=30)).astype(float)
        down=((d["ACR_raw"].values>=30)&(d["ACR_adj"].values<30)).astype(float)
        rows.append({**est_row(f"{pop_label}|{cyc}|reclass_up_pp|albuminuria",df,dom,up,100)})
        rows.append({**est_row(f"{pop_label}|{cyc}|reclass_down_pp|albuminuria",df,dom,down,100)})
        # log ACR paired diff = -log(UCR_adj/UCR_raw)
        rows.append({**est_row(f"{pop_label}|{cyc}|paired_diff_logACR",df,dom,np.log(d["ACR_adj"].values)-np.log(d["ACR_raw"].values),1)})

age=d["RIDAGEYR"].values
add_pop("age>=20 nonpreg", (age>=20)&(~d["pregnant"].values))
add_pop("age>=20 inclpreg", (age>=20))
add_pop("age>=18 nonpreg", (age>=18)&(~d["pregnant"].values))
add_pop("age>=6", (age>=6))
# subgroups age>=20 nonpreg
base=(age>=20)&(~d["pregnant"].values)
for lab,m in [("male",d["RIAGENDR"].values==1),("female",d["RIAGENDR"].values==2),
              ("age20-39",(age>=20)&(age<40)),("age40-59",(age>=40)&(age<60)),("age60+",age>=60),
              ("NHWhite",d["RIDRETH1"].values==3),("NHBlack",d["RIDRETH1"].values==4),
              ("MexAm",d["RIDRETH1"].values==1),("diabetes",d["diabetes"].values),
              ("nondiabetes",d["DIQ010"].values==2)]:
    add_pop(f"age>=20 nonpreg {lab}", base & m)

out=pd.DataFrame(rows)
# exponentiate geomean rows
gm=out["estimand"].str.contains("geomeanACR")
for c in ["est","ci_lo","ci_hi"]:
    out.loc[gm,c]=np.exp(out.loc[gm,c])
out.loc[gm,"se"]=np.nan  # CI on log scale exponentiated; se not symmetric
out.to_csv(f"{BASE}/results/nhanes_estimates.csv",index=False)
pd.set_option("display.width",200)
print(out[out.estimand.str.startswith("age>=20 nonpreg|")].to_string(index=False))
print("\n--- pop variants albuminuria ---")
print(out[out.estimand.str.contains("albuminuria>=30") & ~out.estimand.str.contains("paired")].to_string(index=False))
print("\nstrata by cycle"); print(d.groupby("cycle")["SDMVSTRA"].agg(["min","max","nunique"]))
print("\nn with ACR by cycle/age>=20 nonpreg")
print(d[base].groupby("cycle")["ACR_raw"].agg(["count",lambda s:s.notna().sum()]))
print("\nUCR adj/raw ratio quantiles 2005-06 age>=20")
s=d[(d.cycle=="2005-06")&base]; print((s.UCR_adj/s.UCR_raw).describe(percentiles=[.05,.25,.5,.75,.95]))
print("\nACR adj/raw ratio quantiles"); print((s.ACR_adj/s.ACR_raw).describe(percentiles=[.05,.25,.5,.75,.95]))
# trend contrast
def get(est):
    r=out[out.estimand==est].iloc[0]; return r.est,r.se
for ver in ["raw","adj"]:
    e1,s1=get(f"age>=20 nonpreg|2005-06|{ver}|albuminuria>=30")
    e2,s2=get(f"age>=20 nonpreg|2007-08|{ver}|albuminuria>=30")
    diff=e2-e1; se=np.sqrt(s1**2+s2**2)
    print(f"TREND 07-08 minus 05-06 {ver}: {diff:.3f} pp SE {se:.3f} z {diff/se:.2f} 95%CI {diff-1.96*se:.2f} to {diff+1.96*se:.2f}")
