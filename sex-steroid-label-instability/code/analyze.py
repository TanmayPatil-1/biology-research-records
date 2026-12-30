#!/usr/bin/env python3
"""
HUNT-C5 Worker 6 — estrogen/sex-hormone distributions + 3 new-angle screens.
No publish. Aggregates only. Survey weights throughout.

PRE-STATED KILL CRITERIA (written before running this script):
HORMONES (E2/T/SHBG by age/sex/cycle, assay eras, cutoff labels):
 PASS (survivor-grade) if ALL: (a) an assay-era boundary shows an adjusted
   geometric-mean ratio >=1.10 or <=0.91 in a stable age/sex stratum, OR a
   cutoff-label shift >=5pp age-standardised, that is NOT explained by the
   documented CDC calibration/LLOD change alone; (b) gray-zone mass (+-10%
   around a used cutoff) >=5% of the labelled population; (c) not already
   quantified in the 2026 T-trend / postmenopausal-T papers found in search.
 KILL if: era shifts <5% after age/BMI adjustment, label shifts <2pp, and
   below-LLOD fill mass <2% in every adult stratum -> distributions are
   stable, nothing to record beyond a reference table.
 WOUNDED if: shifts are real but fully documented/calibrated by CDC or
   already published (trend papers) -> records note at best.
NEW ANGLES (each): PASS if label-vs-distribution discordance >=10pp or a
 cutoff/era shift >=5pp with a falsification/negative-control pattern;
 KILL if <2pp / discordance is textbook-known with no new quantification;
 WOUNDED if real but prior-art-covered.
"""
import os, json, numpy as np, pandas as pd
ROOT = os.path.join(os.path.dirname(__file__), "..")
DATA, RES = os.path.join(ROOT, "data"), os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
CYC = {"2011-12": "_G", "2013-14": "_H", "2015-16": "_I", "2017-18": "_J",
       "2017-Mar2020": "P_", "2021-23": "_L"}
def fn(stem, suf): return f"P_{stem}" if suf == "P_" else f"{stem}{suf}"
def load(stem, cyc):
    p = os.path.join(DATA, fn(stem, CYC[cyc]) + ".xpt")
    return pd.read_sas(p, format="xport") if os.path.exists(p) else None
def wq(x, w, qs):
    x, w = np.asarray(x, float), np.asarray(w, float)
    m = np.isfinite(x) & np.isfinite(w) & (w > 0); x, w = x[m], w[m]
    if len(x) == 0: return [np.nan]*len(qs)
    o = np.argsort(x); x, w = x[o], w[o]; cw = np.cumsum(w) - 0.5*w; cw /= np.sum(w)
    return list(np.interp(qs, cw, x))
def wmean(x, w):
    x, w = np.asarray(x, float), np.asarray(w, float)
    m = np.isfinite(x) & np.isfinite(w) & (w > 0)
    return float(np.sum(x[m]*w[m])/np.sum(w[m])) if m.sum() else np.nan
def wprop(mask, w):  # mask bool array aligned, NaN-safe via caller filtering
    w = np.asarray(w, float); m = np.isfinite(w) & (w > 0)
    return float(np.sum(w[m & np.asarray(mask, bool)])/np.sum(w[m])) if m.sum() else np.nan
def geomean(x, w):
    x = np.asarray(x, float); m = np.isfinite(x) & (x > 0)
    return float(np.exp(wmean(np.log(x[m]), np.asarray(w, float)[m]))) if m.sum() else np.nan
AGEB = [(6,11),(12,19),(20,29),(30,39),(40,49),(50,59),(60,69),(70,120)]
def ageband(a):
    for lo, hi in AGEB:
        if lo <= a <= hi: return f"{lo}-{hi if hi<120 else '+'}"
    return None

def demo(cyc):
    d = load("DEMO", cyc)
    keep = [c for c in ["SEQN","RIAGENDR","RIDAGEYR","RIDRETH3","RIDEXPRG",
            "WTMEC2YR","WTMECPRP","WTINT2YR","WTINTPRP","SDMVSTRA","SDMVPSU"] if c in d]
    d = d[keep].copy(); d["cycle"] = cyc
    d["wt_mec"] = d["WTMECPRP"] if "WTMECPRP" in d and cyc == "2017-Mar2020" else d.get("WTMEC2YR")
    d["wt_int"] = d["WTINTPRP"] if "WTINTPRP" in d and cyc == "2017-Mar2020" else d.get("WTINT2YR")
    return d

# ---------------- hormones ----------------
rows, frames = [], {}
for cyc in ["2011-12","2013-14","2015-16","2017-Mar2020","2021-23"]:
    t, d = load("TST", cyc), demo(cyc)
    if t is None: print("missing TST", cyc); continue
    print(cyc, "TST cols", list(t.columns))
    b = load("BMX", cyc)
    df = d.merge(t, on="SEQN", how="inner")
    if b is not None: df = df.merge(b[["SEQN","BMXBMI"]], on="SEQN", how="left")
    else: df["BMXBMI"] = np.nan
    # subsample weight if present in TST file
    sub = [c for c in t.columns if c.startswith("WT") and c not in ("WTMEC2YR",)]
    df["wt"] = df[sub[0]] if sub else df["wt_mec"]
    print(cyc, "weight used:", sub[0] if sub else "WTMEC", "n=", len(df))
    frames[cyc] = df
H = pd.concat(frames.values(), ignore_index=True)
# harmonise analyte names (P/L may differ; print above)
for a in ["LBXTST","LBXEST","LBXSHBG"]:
    if a not in H: H[a] = np.nan
H["FAI"] = (H["LBXTST"]*0.0347)/H["LBXSHBG"]*100
H["ageb"] = H["RIDAGEYR"].apply(ageband)

dist = []
Hnp = H[H.RIDEXPRG.fillna(0)!=1] if "RIDEXPRG" in H else H
for (cyc, sex, ab), g in Hnp.groupby(["cycle","RIAGENDR","ageb"]):
    for var, lab in [("LBXEST","estradiol_pg_ml"),("LBXTST","testosterone_ng_dl"),
                     ("LBXSHBG","shbg_nmol_l"),("FAI","fai")]:
        gg = g[np.isfinite(g[var])]
        if len(gg) < 30: continue
        lc = {"LBXEST":"LBDESTLC","LBXTST":"LBDTSTLC","LBXSHBG":"LBDSHGLC"}.get(var)
        # LC flag column name varies by cycle (LBD*/LBA*); find any *LC matching
        below = np.nan
        if lc and lc in gg: below = wprop(gg[lc].fillna(0).values == 1, gg["wt"].values)
        q = wq(gg[var], gg["wt"], [0.05,0.10,0.25,0.50,0.75,0.90,0.95])
        dist.append(dict(cycle=cyc, sex="M" if sex==1 else "F", ageband=ab, analyte=lab,
                         n=len(gg), pct_below_llod=round(100*below,2) if below==below else None,
                         geomean=round(geomean(gg[var], gg["wt"]),2),
                         p5=round(q[0],2),p10=round(q[1],2),p25=round(q[2],2),p50=round(q[3],2),
                         p75=round(q[4],2),p90=round(q[5],2),p95=round(q[6],2)))
pd.DataFrame(dist).to_csv(os.path.join(RES,"hormone_distributions.csv"), index=False)

# cutoff labels, adults, age-standardised within sex to pooled 2013-16 age dist
LABELS = [  # (sex, agerange, var, op, cut, label)
 (1,(20,120),"LBXTST","<",300,"men20+ T<300"), (1,(20,120),"LBXTST","<",264,"men20+ T<264"),
 (1,(20,120),"LBXTST","<",231,"men20+ T<231"), (1,(40,120),"LBXTST","<",300,"men40+ T<300"),
 (1,(20,120),"LBXEST",">",50,"men20+ E2>50"), (1,(20,120),"LBXSHBG",">",80,"men20+ SHBG>80"),
 (1,(20,120),"FAI","<",30,"men20+ FAI<30"),
 (2,(20,44),"LBXTST","<",20,"women20-44 T<20"), (2,(20,44),"LBXTST",">",70,"women20-44 T>70"),
 (2,(20,44),"FAI",">",5,"women20-44 FAI>5"), (2,(20,44),"LBXSHBG",">",140,"women20-44 SHBG>140"),
 (2,(20,44),"LBXSHBG","<",30,"women20-44 SHBG<30"), (2,(20,44),"LBXEST","<",20,"women20-44 E2<20"),
 (2,(55,120),"LBXTST","<",20,"women55+ T<20"), (2,(55,120),"LBXTST","<",30,"women55+ T<30"),
 (2,(55,120),"LBXEST","<",20,"women55+ E2<20"), (2,(55,120),"LBXSHBG",">",140,"women55+ SHBG>140"),
 (2,(55,120),"FAI",">",5,"women55+ FAI>5"),
]
lab_rows = []
for sex, (lo,hi), var, op, cut, lab in LABELS:
    sub = H[(H.RIAGENDR==sex)&(H.RIDAGEYR>=lo)&(H.RIDAGEYR<=hi)&np.isfinite(H[var])]
    if "RIDEXPRG" in sub: sub = sub[sub.RIDEXPRG.fillna(0)!=1]
    # standard population: pooled 2013-16 weighted ageband shares
    ref = sub[sub.cycle.isin(["2013-14","2015-16"])]
    shares = ref.groupby("ageb")["wt"].sum(); shares = (shares/shares.sum()).to_dict()
    for cyc, g in sub.groupby("cycle"):
        m = (g[var] < cut) if op=="<" else (g[var] > cut)
        crude = 100*wprop(m.values, g["wt"].values)
        std, wsum = 0.0, 0.0
        for ab, gg in g.groupby("ageb"):
            if ab not in shares or len(gg) < 20: continue
            mm = (gg[var] < cut) if op=="<" else (gg[var] > cut)
            std += shares[ab]*100*wprop(mm.values, gg["wt"].values); wsum += shares[ab]
        gray = 100*wprop(((g[var]>=0.9*cut)&(g[var]<=1.1*cut)).values, g["wt"].values)
        lab_rows.append(dict(label=lab, cycle=cyc, n=len(g), pct_crude=round(crude,2),
                             pct_age_std=round(std/wsum,2) if wsum>0.8 else None,
                             pct_gray_zone_pm10=round(gray,2)))
pd.DataFrame(lab_rows).to_csv(os.path.join(RES,"hormone_labels.csv"), index=False)

# 2011-12 T calibration sensitivity: CDC forward eq (ng/mL): Y=1.021X+0.182
cal = []
g11 = H[H.cycle=="2011-12"]
for sex, lab, cuts in [(1,"men20+",[264,300]),(2,"women20-44",[20,30,70]),(2,"women55+",[20,30])]:
    lo,hi = (20,120) if sex==1 else ((20,44) if "20-44" in lab else (55,120))
    g = g11[(g11.RIAGENDR==sex)&(g11.RIDAGEYR>=lo)&(g11.RIDAGEYR<=hi)&np.isfinite(g11.LBXTST)&(g11.RIDEXPRG.fillna(0)!=1)]
    raw, conv = g.LBXTST, 1.021*g.LBXTST + 18.2
    for cut in cuts:
        cal.append(dict(group=lab, cut=cut, n=len(g),
            pct_below_raw=round(100*wprop((raw<cut).values,g.wt.values),2),
            pct_below_calibrated=round(100*wprop((conv<cut).values,g.wt.values),2),
            median_raw=round(wq(raw,g.wt,[.5])[0],1), median_cal=round(wq(conv,g.wt,[.5])[0],1)))
pd.DataFrame(cal).to_csv(os.path.join(RES,"t_calibration_2011.csv"), index=False)

# adjusted era contrasts: WLS log(analyte) ~ cycle + ageband + race + BMI, cluster PSU
def wls_cluster(df, y, xcols):
    d = df.dropna(subset=[y]+xcols+["wt"]).copy()
    X = pd.get_dummies(d[xcols], drop_first=True, dtype=float)
    X.insert(0,"const",1.0); yv = np.log(d[y].values); w = d["wt"].values
    Xw = X.values*np.sqrt(w)[:,None]; yw = yv*np.sqrt(w)
    beta, *_ = np.linalg.lstsq(Xw, yw, rcond=None)
    resid = yv - X.values@beta
    cl = (d["cycle"].astype(str)+"_"+d["SDMVSTRA"].astype(str)+"_"+d["SDMVPSU"].astype(str)).values
    XtWX_inv = np.linalg.pinv(X.values.T@(X.values*w[:,None]))
    meat = np.zeros((X.shape[1],X.shape[1]))
    for c in np.unique(cl):
        m = cl==c; s = X.values[m].T@(w[m]*resid[m]); meat += np.outer(s,s)
    cov = XtWX_inv@meat@XtWX_inv; se = np.sqrt(np.diag(cov))
    return {n:(float(np.exp(b)), float(np.exp(b-1.96*s)), float(np.exp(b+1.96*s)))
            for n,b,s in zip(X.columns,beta,se)}, len(d)
era = []
for sex, (lo,hi), glab in [(1,(20,120),"men20+"),(2,(20,44),"women20-44"),(2,(55,120),"women55+")]:
    for var in ["LBXEST","LBXTST","LBXSHBG"]:
        d = H[(H.RIAGENDR==sex)&(H.RIDAGEYR>=lo)&(H.RIDAGEYR<=hi)&(H[var]>0)].copy()
        if "RIDEXPRG" in d: d = d[d.RIDEXPRG.fillna(0)!=1]
        d["bmi_c"] = pd.cut(d.BMXBMI,[0,25,30,120],labels=["<25","25-30","30+"]).astype(object)
        for adj, cols in [("age+race",["cycle","ageb","RIDRETH3"]),
                          ("age+race+bmi",["cycle","ageb","RIDRETH3","bmi_c"])]:
            dd = d[d.cycle!="2011-12"] if adj.endswith("bmi") else d  # BMX_G not pulled
            try:
                res, n = wls_cluster(dd, var, cols)
            except Exception as e:
                print("WLS fail",glab,var,adj,e); continue
            refcyc = sorted(dd.cycle.unique())[0]
            for k,v in res.items():
                if k.startswith("cycle_"):
                    era.append(dict(group=glab, analyte=var, adj=adj, contrast=k.replace("cycle_","")+" vs "+refcyc,
                                    n=n, ratio=round(v[0],3), lo=round(v[1],3), hi=round(v[2],3)))
pd.DataFrame(era).to_csv(os.path.join(RES,"hormone_era_contrasts.csv"), index=False)

# ---------------- new angle 1: urinary iodine ----------------
rows=[]
for cyc in ["2011-12","2013-14","2015-16","2017-18","2017-Mar2020"]:
    u, d = load("UIO",cyc), demo(cyc)
    if u is None: continue
    print(cyc,"UIO cols",list(u.columns))
    var = [c for c in u.columns if "UIO" in c and not c.endswith("LC")][0]
    subw = [c for c in u.columns if c.startswith("WT")]
    df = d.merge(u, on="SEQN"); df["wt"] = df[subw[0]] if subw else df["wt_mec"]
    df["ageb"] = df.RIDAGEYR.apply(lambda a: "6-11" if 6<=a<=11 else "12-19" if a<=19 else
                                    "20-39" if a<=39 else "40-59" if a<=59 else "60+" if a>=60 else None)
    groups = [("all6+", df[df.RIDAGEYR>=6])]
    for ab in ["6-11","12-19","20-39","40-59","60+"]:
        groups.append((ab, df[df.ageb==ab]))
    for sex,sl in [(1,"M20+"),(2,"F20+")]:
        groups.append((sl, df[(df.RIAGENDR==sex)&(df.RIDAGEYR>=20)]))
    groups.append(("pregnant20-44", df[(df.RIDEXPRG==1)&(df.RIDAGEYR>=20)&(df.RIDAGEYR<=44)]))
    groups.append(("nonpregF20-44", df[(df.RIAGENDR==2)&(df.RIDEXPRG.fillna(0)!=1)&(df.RIDAGEYR>=20)&(df.RIDAGEYR<=44)]))
    for glab,g in groups:
        gg = g[np.isfinite(g[var])]
        if len(gg)<30: continue
        rows.append(dict(cycle=cyc, group=glab, n=len(gg), var=var,
            median=round(wq(gg[var],gg.wt,[.5])[0],1),
            p25=round(wq(gg[var],gg.wt,[.25])[0],1), p75=round(wq(gg[var],gg.wt,[.75])[0],1),
            pct_lt50=round(100*wprop((gg[var]<50).values,gg.wt.values),1),
            pct_lt100=round(100*wprop((gg[var]<100).values,gg.wt.values),1),
            pct_lt150=round(100*wprop((gg[var]<150).values,gg.wt.values),1),
            pct_ge300=round(100*wprop((gg[var]>=300).values,gg.wt.values),1)))
pd.DataFrame(rows).to_csv(os.path.join(RES,"angle_iodine.csv"), index=False)

# ---------------- new angle 2: blood lead ----------------
rows=[]
for cyc in ["2011-12","2013-14","2015-16","2017-18","2017-Mar2020","2021-23"]:
    p, d = load("PBCD",cyc), demo(cyc)
    if p is None: print("missing PBCD",cyc); continue
    print(cyc,"PBCD cols",list(p.columns))
    var = [c for c in p.columns if c in ("LBXBPB","LBDBPBSI")][0]
    df = d.merge(p, on="SEQN"); sw=[c for c in p.columns if c.startswith("WT")]; df["wt"]=df[sw[0]] if sw else df["wt_mec"]
    for glab,g in [("1-5",df[(df.RIDAGEYR>=1)&(df.RIDAGEYR<=5)]),
                   ("6-11",df[(df.RIDAGEYR>=6)&(df.RIDAGEYR<=11)]),
                   ("12-19",df[(df.RIDAGEYR>=12)&(df.RIDAGEYR<=19)]),
                   ("20+",df[df.RIDAGEYR>=20]),
                   ("M20+",df[(df.RIDAGEYR>=20)&(df.RIAGENDR==1)]),
                   ("F20+",df[(df.RIDAGEYR>=20)&(df.RIAGENDR==2)])]:
        gg=g[np.isfinite(g[var])]
        if len(gg)<30: continue
        lc=[c for c in gg.columns if c.endswith("LC") and "BPB" in c]
        rows.append(dict(cycle=cyc,group=glab,n=len(gg),
            geomean=round(geomean(gg[var],gg.wt),3),
            p50=round(wq(gg[var],gg.wt,[.5])[0],2), p95=round(wq(gg[var],gg.wt,[.95])[0],2),
            p975=round(wq(gg[var],gg.wt,[.975])[0],2),
            pct_ge3p5=round(100*wprop((gg[var]>=3.5).values,gg.wt.values),2),
            pct_ge5=round(100*wprop((gg[var]>=5).values,gg.wt.values),2),
            pct_ge10=round(100*wprop((gg[var]>=10).values,gg.wt.values),2),
            pct_below_llod=round(100*wprop((gg[lc[0]]==1).values,gg.wt.values),1) if lc else None,
            min_val=float(gg[var].min())))
pd.DataFrame(rows).to_csv(os.path.join(RES,"angle_lead.csv"), index=False)

# ---------------- new angle 3: PHQ-9 ----------------
rows=[]
for cyc in ["2013-14","2015-16","2017-18","2017-Mar2020","2021-23"]:
    q, d = load("DPQ",cyc), demo(cyc)
    if q is None: print("missing DPQ",cyc); continue
    items=[f"DPQ{ i:03d}" for i in range(10,100,10)]
    print(cyc,"DPQ cols",list(q.columns))
    df=d.merge(q,on="SEQN"); df["wt"]=df["wt_mec"]  # PHQ-9 administered in MEC
    for c in items:
        df[c]=df[c].where(df[c]>=1e-30,0.0)  # XPT zero encoding
        df[c]=df[c].where(df[c].isin([0,1,2,3]))
    df["nmiss"]=df[items].isna().sum(axis=1)
    df["phq"]=df[items].sum(axis=1,min_count=9)
    df["phq_prorate"]=np.where(df.nmiss<=2, df[items].sum(axis=1,min_count=1)*9/(9-df.nmiss), np.nan)
    base=df[df.RIDAGEYR>=18]
    for glab,g in [("18+",base),("M18+",base[base.RIAGENDR==1]),("F18+",base[base.RIAGENDR==2]),
                   ("18-29",base[base.RIDAGEYR<=29]),("30-49",base[(base.RIDAGEYR>=30)&(base.RIDAGEYR<=49)]),
                   ("50-69",base[(base.RIDAGEYR>=50)&(base.RIDAGEYR<=69)]),("70+",base[base.RIDAGEYR>=70])]:
        gg=g[np.isfinite(g.phq)]
        if len(gg)<50: continue
        rows.append(dict(cycle=cyc,group=glab,n=len(gg),
            pct_any_item_missing=round(100*wprop((g.nmiss>0).values,g.wt.values),2),
            mean=round(wmean(gg.phq,gg.wt),2), median=wq(gg.phq,gg.wt,[.5])[0],
            pct_ge5=round(100*wprop((gg.phq>=5).values,gg.wt.values),1),
            pct_ge10=round(100*wprop((gg.phq>=10).values,gg.wt.values),1),
            pct_ge15=round(100*wprop((gg.phq>=15).values,gg.wt.values),1),
            pct_score9or10=round(100*wprop((gg.phq.isin([9,10])).values,gg.wt.values),1),
            pct_item9_gt0=round(100*wprop((gg.DPQ090>0).values,gg.wt.values),2),
            pct_ge10_prorated=round(100*wprop((g.phq_prorate>=10).values,g.wt.values),1)))
pd.DataFrame(rows).to_csv(os.path.join(RES,"angle_phq9.csv"), index=False)
print("DONE")
