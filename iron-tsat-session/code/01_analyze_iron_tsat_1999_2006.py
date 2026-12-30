#!/usr/bin/env python3
"""Evening serum iron -> TSAT label test, NHANES 1999-2006.

Prior analysis (2011-18): iron<60 adj eve +15.93pp, ferritin flat, no TIBC/TSAT.
Question: does the evening iron collapse move the clinical TSAT<20% iron-deficiency label?

ELIGIBILITY REALITY (checked in data): 1999-2002 iron/TIBC/ferritin in all adults;
2003-2006 only females (to age 59) + young children -- NO adult men, no women 60+.
Design therefore:
  A (primary, full adult population): adults >=20 nonpregnant, 1999-2002 pooled.
  B (confirmatory, 4 cycles): women 20-49 nonpregnant, 1999-2006 pooled
     (women 20-59 as sensitivity).
Outcomes: TSAT<20 (primary), TSAT<16, TSAT<25; iron<60 replication; ferritin<15/<30
control; log TSAT/iron/TIBC/ferritin; ID label = ferritin<30 OR TSAT<20;
discordant = TSAT<20 & ferritin>=30; IDA-label = ID label & anemia (Hb<12F/<13M).
Adjusted LPM/WLS, PSU sandwich (strata nested in cycle), MEC weights/cycles pooled:
age+age2, sex, race(RIDRETH1), cycle, BMI. Sensitivities: +fasting hrs (+sq),
per-cycle, sex/age strata, eve-vs-aft contrast (near-equal fasting).

PRE-STATED KILL CRITERIA (task + this docstring, before running):
- KILL if adj eve-morning TSAT<20 shift <2.0pp in BOTH A and B.
- KILL if ferritin control moves similarly: adj eve ferritin<30 shift >= half the
  TSAT<20 shift (selection/true-deficiency, not transport-iron timing).
- KILL if cycles inconsistent: sign flip between 1999-2000 and 2001-02 in A,
  or >=2 of 4 cycles <=0 in B.
- CAVEAT (not a kill) if effect is morning-vs-rest only (aft~=eve) and fasting
  adjustment removes it -> meal/fasting bundle, not evening-specific.
"""
import json, numpy as np, pandas as pd
from scipy import stats
from pathlib import Path
import os, tempfile
BASE = Path(__file__).parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "iron-tsat-session-scratch")
OUT = BASE/"results"; OUT.mkdir(exist_ok=True)

CYC = [  # label, demo, phleb, iron, ferritin, cbc, bmx, crp, tibc var, pct var, fer var
 ("1999-2000","DEMO","PH","LAB06","LAB06","LAB25","BMX","LAB11","LBXTIB","LBXPCT","LBXFER"),
 ("2001-2002","DEMO_B","PH_B","L40FE_B","L06_B","L25_B","BMX_B","L11_B","LBDTIB","LBDPCT","LBXFER"),
 ("2003-2004","DEMO_C","PH_C","L40FE_C","L06TFR_C","L25_C","BMX_C","L11_C","LBXTIB","LBDPCT","LBDFER"),
 ("2005-2006","DEMO_D","FASTQX_D","FETIB_D","FERTIN_D","CBC_D","BMX_D","CRP_D","LBXTIB","LBDPCT","LBXFER"),
]
frames = []
for lab, demo, ph, fe, fer, cbc, bmx, crpf, tib, pct, ferv in CYC:
    d = pd.read_sas(DATA/f"{demo}.xpt", format="xport")[
        ["SEQN","RIDAGEYR","RIAGENDR","RIDRETH1","RIDEXPRG","WTMEC2YR","SDMVSTRA","SDMVPSU","DMDEDUC2","INDFMPIR"]]
    p = pd.read_sas(DATA/f"{ph}.xpt", format="xport")[["SEQN","PHAFSTHR","PHAFSTMN","PHDSESN","PHASUPHR"]]
    d = d.merge(p, on="SEQN", how="left")
    f = pd.read_sas(DATA/f"{fe}.xpt", format="xport")[["SEQN","LBXIRN",tib,pct]].rename(
        columns={tib:"tibc", pct:"tsat", "LBXIRN":"iron"})
    d = d.merge(f, on="SEQN", how="left")
    if fer != fe:
        fr = pd.read_sas(DATA/f"{fer}.xpt", format="xport")[["SEQN",ferv]].rename(columns={ferv:"ferritin"})
        d = d.merge(fr, on="SEQN", how="left")
    else:
        fr = pd.read_sas(DATA/f"{fer}.xpt", format="xport")[["SEQN",ferv]].rename(columns={ferv:"ferritin"})
        d = d.merge(fr, on="SEQN", how="left")
    h = pd.read_sas(DATA/f"{cbc}.xpt", format="xport")[["SEQN","LBXHGB"]]
    b = pd.read_sas(DATA/f"{bmx}.xpt", format="xport")[["SEQN","BMXBMI"]]
    cr = pd.read_sas(DATA/f"{crpf}.xpt", format="xport")[["SEQN","LBXCRP"]]
    d = d.merge(h, on="SEQN", how="left").merge(b, on="SEQN", how="left").merge(cr, on="SEQN", how="left")
    d["cycle"] = lab; frames.append(d)
d = pd.concat(frames, ignore_index=True)
for c in ["iron","tibc","tsat","ferritin","LBXHGB","PHAFSTHR","PHAFSTMN","LBXCRP"]:
    d.loc[d[c].abs() < 1e-4, c] = np.nan  # SAS-zero XPORT artifact
d = d.rename(columns={"RIDAGEYR":"age","RIAGENDR":"sex","RIDRETH1":"race",
                      "PHDSESN":"session","BMXBMI":"bmi","LBXHGB":"hb"})
d["session"] = d["session"].round(); d["psu"] = d["SDMVPSU"].round()
d["stratum"] = d["cycle"] + "_" + d["SDMVSTRA"].astype(str)
d["fast_hrs"] = d["PHAFSTHR"] + d["PHAFSTMN"].fillna(0)/60
d["female"] = (d.sex == 2).astype(int)
# verify TSAT = iron/TIBC*100
chk = d.dropna(subset=["iron","tibc","tsat"])
tsat_check = float((chk.tsat - 100*chk.iron/chk.tibc).abs().median())

def lab(df, col, cond):
    s = cond.astype(float); s[df[col].isna()] = np.nan; return s
def add_outcomes(a):
    a = a.copy()
    a["tsat20"] = lab(a,"tsat",a.tsat<20); a["tsat16"] = lab(a,"tsat",a.tsat<16)
    a["tsat25"] = lab(a,"tsat",a.tsat<25); a["tsat45"] = lab(a,"tsat",a.tsat>=45)
    a["iron60"] = lab(a,"iron",a.iron<60)
    a["fer15"] = lab(a,"ferritin",a.ferritin<15); a["fer30"] = lab(a,"ferritin",a.ferritin<30)
    both = a.tsat.notna() & a.ferritin.notna()
    a["id_label"] = np.where(both, ((a.ferritin<30)|(a.tsat<20)).astype(float), np.nan)
    a["discordant"] = np.where(both, ((a.tsat<20)&(a.ferritin>=30)).astype(float), np.nan)
    a["anemia"] = lab(a,"hb",np.where(a.female==1, a.hb<12, a.hb<13))
    a["ida_label"] = np.where(both & a.hb.notna(),
        (((a.ferritin<30)|(a.tsat<20)) & (a.anemia==1)).astype(float), np.nan)
    for c in ["tsat","iron","tibc","ferritin"]:
        a["log_"+c] = np.log(a[c].where(a[c] > 0))
    return a

def var_total(z, stratum, psu):
    s = pd.DataFrame({"z":z,"h":stratum,"p":psu}).groupby(["h","p"])["z"].sum().reset_index(); v = 0.0
    for _, g in s.groupby("h"):
        if len(g) > 1: v += len(g)/(len(g)-1)*float(((g.z-g.z.mean())**2).sum())
    return v
def wmean(df, y, dom):
    ok = np.asarray(dom, bool) & df[y].notna().values
    sub = df[ok]; W = sub.w.sum(); mu = float((sub.w*sub[y]).sum()/W)
    z = np.zeros(len(df)); z[np.where(ok)[0]] = (sub.w*(sub[y]-mu)/W).values
    return dict(n=int(ok.sum()), est=mu, se=float(np.sqrt(var_total(z, df.stratum.values, df.psu.values))))
def adj(df, y, scale=1.0, extra=()):
    """WLS/LPM y ~ aft+eve+age+age2+female+race+cycle+bmi[+extra]; PSU sandwich."""
    cols = ["age","female","race","cycle","bmi"] + list(extra)
    sub = df[df[y].notna() & df[cols].notna().all(axis=1)].copy()
    X = [np.ones(len(sub)), (sub.session==1).astype(float).values, (sub.session==2).astype(float).values,
         sub.age.values/10, (sub.age.values/10)**2, sub.bmi.values/10]
    names = ["int","aft","eve","age10","age10sq","bmi10"]
    if sub.female.nunique() > 1:
        X.append(sub.female.values.astype(float)); names.append("female")
    for v in sorted(sub.race.unique())[1:]:
        X.append((sub.race==v).astype(float).values); names.append(f"race{v}")
    for v in sorted(sub.cycle.unique())[1:]:
        X.append((sub.cycle==v).astype(float).values); names.append(f"cyc{v}")
    for e in extra:
        X.append(sub[e].values.astype(float)); names.append(e)
    X = np.column_stack(X); yv = sub[y].values.astype(float); w = sub.w.values
    XtW = X.T*w; bread = np.linalg.inv(XtW@X); beta = bread@(XtW@yv)
    resid = yv - X@beta; score = X*(w*resid)[:,None]
    S = pd.DataFrame(score); S["h"] = sub.stratum.values; S["p"] = sub.psu.values
    tot = S.groupby(["h","p"]).sum(numeric_only=True)
    meat = np.zeros((X.shape[1], X.shape[1]))
    for h, g in tot.groupby(level=0):
        G = g.values; n = len(G)
        if n > 1:
            Gc = G - G.mean(0); meat += n/(n-1)*(Gc.T@Gc)
    V = bread@meat@bread; se = np.sqrt(np.diag(V))
    out = {"n": int(len(sub))}
    for i, nm in [(1,"aft"),(2,"eve")]:
        out[nm] = float(beta[i]*scale); out[nm+"_se"] = float(se[i]*scale)
        out[nm+"_p"] = float(2*stats.norm.sf(abs(beta[i]/se[i])))
    c = np.zeros(len(beta)); c[2] = 1; c[1] = -1
    out["eve_aft"] = float(c@beta*scale); out["eve_aft_se"] = float(np.sqrt(c@V@c)*scale)
    out["eve_aft_p"] = float(2*stats.norm.sf(abs((c@beta)/np.sqrt(c@V@c))))
    return out

LABELS = ["tsat20","tsat16","tsat25","tsat45","iron60","fer15","fer30",
          "id_label","discordant","anemia","ida_label"]
CONT = ["tsat","log_tsat","iron","log_iron","tibc","log_tibc","ferritin","log_ferritin","hb","fast_hrs"]

def run_domain(name, a, ncyc):
    a = add_outcomes(a); a["w"] = a.WTMEC2YR/ncyc
    rows = []
    for y in LABELS:
        r = {"domain":name,"outcome":y,"type":"label_pp"}
        for s, nm in [(0,"morn"),(1,"aft"),(2,"eve")]:
            m = wmean(a, y, a.session==s); r[nm+"_pct"] = 100*m["est"]; r[nm+"_se"] = 100*m["se"]; r[nm+"_n"] = m["n"]
        r.update({("adj_"+k if k!="n" else "adj_n"): v for k, v in adj(a, y, 100).items()})
        r.update({("fastadj_"+k): v for k, v in adj(a, y, 100, extra=("fast_hrs","fast_sq")).items() if k!="n"})
        rows.append(r)
    for y in CONT:
        r = {"domain":name,"outcome":y,"type":"continuous"}
        for s, nm in [(0,"morn"),(1,"aft"),(2,"eve")]:
            m = wmean(a, y, a.session==s); r[nm] = m["est"]; r[nm+"_se"] = m["se"]; r[nm+"_n"] = m["n"]
        r.update({("adj_"+k if k!="n" else "adj_n"): v for k, v in adj(a, y, 1).items()})
        r.update({("fastadj_"+k): v for k, v in adj(a, y, 1, extra=("fast_hrs","fast_sq")).items() if k!="n"})
        rows.append(r)
    # per-cycle eve/aft adj for key labels
    cyc_rows = []
    for cyc, sub in a.groupby("cycle"):
        for y in ["tsat20","tsat16","iron60","fer30","id_label"]:
            try:
                r = adj(sub, y, 100); cyc_rows.append({"domain":name,"cycle":cyc,"outcome":y,**r})
            except Exception as e:
                cyc_rows.append({"domain":name,"cycle":cyc,"outcome":y,"error":str(e)})
    # strata
    strata = []
    def strat(label, sub):
        if sub.tsat.notna().sum() < 200: return
        for y in ["tsat20","tsat16","iron60","fer30","id_label","discordant"]:
            r = adj(sub, y, 100)
            crude = {nm: 100*wmean(sub, y, sub.session==s)["est"] for s, nm in [(0,"morn_pct"),(1,"aft_pct"),(2,"eve_pct")]}
            strata.append({"domain":name,"stratum":label,"outcome":y,**crude,**r})
    if name == "A_adults1999_2002":
        strat("men", a[a.female==0]); strat("women", a[a.female==1])
        strat("age20_49", a[a.age<=49]); strat("age50plus", a[a.age>=50])
        strat("women20_49", a[(a.female==1)&(a.age<=49)])
        strat("men20_49", a[(a.female==0)&(a.age<=49)])
    else:
        strat("age20_34", a[a.age<=34]); strat("age35_49", a[a.age>=35])
    # sensitivities: SES adj, CRP<=1.0 mg/dL subset, ferritin>=30 subset, nonanemic subset
    sens = []
    for y in ["tsat20","id_label","fer30"]:
        sens.append({"domain":name,"analysis":"ses_adj","outcome":y,**adj(a,y,100,extra=("educ","pir"))})
    for label, sub in [("crp_le1", a[a.LBXCRP<=1.0]), ("ferritin_ge30", a[a.ferritin>=30]),
                       ("nonanemic", a[a.anemia==0]), ("crp_le1_fer30", a[(a.LBXCRP<=1.0)&(a.ferritin>=30)])]:
        for y in ["tsat20","tsat16"]:
            sens.append({"domain":name,"analysis":label,"outcome":y,**adj(sub,y,100)})
    # weighted TSAT quantiles by session + fasting-bin TSAT<20
    quant = []
    for sess in [0,1,2]:
        sub = a[(a.session==sess) & a.tsat.notna()].sort_values("tsat")
        cw = np.cumsum(sub.w)/sub.w.sum()
        q = {f"q{int(p*100)}": float(sub.tsat.values[np.searchsorted(cw,p)]) for p in [.1,.25,.5,.75,.9]}
        quant.append({"domain":name,"session":sess,"n":len(sub),**q})
    fbin = []
    for sess in [0,1,2]:
        for lo,hi,fl in [(0,6,"<6h"),(6,9,"6-9h"),(9,12,"9-12h"),(12,99,">=12h")]:
            dom = (a.session==sess)&(a.fast_hrs>=lo)&(a.fast_hrs<hi)
            if dom.sum() >= 100 and a.loc[dom,"tsat20"].notna().sum() >= 100:
                fbin.append({"domain":name,"session":sess,"fast_bin":fl,"n":int(dom.sum()),
                             "tsat20_pct":100*wmean(a,"tsat20",dom)["est"],
                             "fer30_pct":100*wmean(a,"fer30",dom)["est"]})
    pd.DataFrame(sens).to_csv(OUT/f"sens_{name}.csv", index=False)
    pd.DataFrame(quant).to_csv(OUT/f"quantiles_{name}.csv", index=False)
    pd.DataFrame(fbin).to_csv(OUT/f"fastbins_{name}.csv", index=False)
    print("\nSENS", name); print(pd.DataFrame(sens)[["analysis","outcome","n","aft","eve","eve_se","eve_p"]].round(3).to_string(index=False))
    print("QUANT", name); print(pd.DataFrame(quant).round(2).to_string(index=False))
    print("FASTBIN", name); print(pd.DataFrame(fbin).round(2).to_string(index=False))
    meta = {"domain":name, "n_adults":int(len(a)),
            "by_session":{str(k):int(v) for k,v in a.session.value_counts().sort_index().items()},
            "by_cycle":{k:int(v) for k,v in a.cycle.value_counts().items()},
            "tsat_nonmiss":int(a.tsat.notna().sum()),
            "weighted_pop_M":float(a.loc[a.tsat.notna(),"w"].sum()/1e6),
            "eve_share_wtd":float(a.loc[(a.session==2)&a.tsat.notna(),"w"].sum()/a.loc[a.tsat.notna(),"w"].sum()),
            "fast_hrs_by_session":{str(k):float(v) for k,v in a.groupby("session").fast_hrs.mean().items()},
            "age_by_session":{str(k):float(v) for k,v in a.groupby("session").age.mean().items()}}
    return pd.DataFrame(rows), pd.DataFrame(cyc_rows), pd.DataFrame(strata), meta

base = d[(d.age>=20) & (d.session.isin([0,1,2])) & ~(d.RIDEXPRG==1) & (d.WTMEC2YR>0)].copy()
base["fast_sq"] = (base.fast_hrs**2)/10
base["educ"] = base.DMDEDUC2.where(base.DMDEDUC2.isin([1,2,3,4,5]))
base["pir"] = base.INDFMPIR.clip(upper=5)
A = base[base.cycle.isin(["1999-2000","2001-2002"])].copy()
B = base[(base.female==1) & (base.age<=49)].copy()
B59 = base[(base.female==1) & (base.age<=59)].copy()

all_res, all_cyc, all_str, metas = [], [], [], []
for name, dom, nc in [("A_adults1999_2002",A,2), ("B_women20_49_1999_2006",B,4),
                      ("B59_women20_59_1999_2006",B59,4)]:
    r, c, s, m = run_domain(name, dom, nc)
    all_res.append(r); all_cyc.append(c); all_str.append(s); metas.append(m)
res = pd.concat(all_res); res.to_csv(OUT/"session_contrasts.csv", index=False)
pd.concat(all_cyc).to_csv(OUT/"per_cycle.csv", index=False)
pd.concat(all_str).to_csv(OUT/"strata.csv", index=False)
json.dump({"tsat_formula_median_absdiff":tsat_check,"domains":metas},
          open(OUT/"meta.json","w"), indent=1)

pd.set_option("display.width", 250)
for name in res.domain.unique():
    print("\n===", name, [m for m in metas if m["domain"]==name][0])
    sub = res[(res.domain==name)&(res.type=="label_pp")]
    print(sub[["outcome","morn_pct","aft_pct","eve_pct","adj_aft","adj_aft_se","adj_eve","adj_eve_se",
               "adj_eve_p","adj_eve_aft","fastadj_eve","adj_n"]].round(3).to_string(index=False))
    sub = res[(res.domain==name)&(res.type=="continuous")]
    print(sub[["outcome","morn","aft","eve","adj_aft","adj_eve","adj_eve_se","adj_eve_p","fastadj_eve"]].round(4).to_string(index=False))
print("\n--- per cycle tsat20/fer30 ---")
pc = pd.concat(all_cyc)
print(pc[pc.outcome.isin(["tsat20","fer30","iron60"])][["domain","cycle","outcome","n","aft","eve","eve_se","eve_p"]].round(3).to_string(index=False))
print("\n--- strata tsat20 ---")
st = pd.concat(all_str)
print(st[st.outcome=="tsat20"][["domain","stratum","n","morn_pct","aft_pct","eve_pct","aft","eve","eve_se","eve_p"]].round(3).to_string(index=False))
print("\ntsat formula median |diff| =", tsat_check)
