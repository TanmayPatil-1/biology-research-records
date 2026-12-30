#!/usr/bin/env python3
"""Total urinary arsenic vs speciated 'toxic' sum at clinical reflex thresholds.
NHANES 2015-16 + 2017-Mar2020 pre-pandemic, adults >=18 with both total
(URXUAS) and speciated arsenic. Toxic sum = AsIII+AsV+MMA+DMA (Mayo Clinic
Laboratories 'toxic/inorganic' reporting definition; DMA included, so this
overstates purely inorganic arsenic because DMA also follows seafood
arsenosugars -- conservative for the reclassification claim).
Below-LOD values are the file values (LLOD/sqrt(2) per NHANES convention).
Design-based SEs: Taylor linearization, masked strata nested in cycle, PSU.
Pooled weight: 2015-16 WTSA2YR*(2/5.2), 2017-Mar2020 WTSAPRP*(3.2/5.2)
(period-proportional; per-cycle results are primary checks).
"""
import json, os, tempfile
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or Path(tempfile.gettempdir()) / "total-arsenic-reflex-scratch")
OUT, FIG = BASE / "results", BASE / "figures"
OUT.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)

def load(cycle, uas, utas, demo, alb, wcol, wscale):
    d = pd.read_sas(DATA / uas).merge(pd.read_sas(DATA / utas), on=["SEQN", wcol], how="inner")
    d = d.merge(pd.read_sas(DATA / demo)[["SEQN","RIDAGEYR","RIAGENDR","RIDRETH3","SDMVSTRA","SDMVPSU"]], on="SEQN", how="left")
    d = d.merge(pd.read_sas(DATA / alb)[["SEQN","URXUCR"]], on="SEQN", how="left")
    d["cycle"] = cycle; d["w"] = d[wcol] * wscale; d["w_cycle"] = d[wcol]
    return d

d = pd.concat([
    load("2015-16", "UAS_I.xpt", "UTAS_I.xpt", "DEMO_I.xpt", "ALB_CR_I.xpt", "WTSA2YR", 2/5.2),
    load("2017-Mar2020", "P_UAS.xpt", "P_UTAS.xpt", "P_DEMO.xpt", "P_ALB_CR.xpt", "WTSAPRP", 3.2/5.2),
], ignore_index=True)
d["toxic"] = d[["URXUAS3","URXUAS5","URXUMMA","URXUDMA"]].sum(axis=1, skipna=False)
d["inorg_mma"] = d[["URXUAS3","URXUAS5","URXUMMA"]].sum(axis=1, skipna=False)
d["stratum"] = d["cycle"] + "_" + d["SDMVSTRA"].astype(str)
d["psu"] = d["SDMVPSU"].round()
a = d[(d.RIDAGEYR >= 18) & d.URXUAS.notna() & d.toxic.notna() & (d.w > 0)].copy()
flow = {"overlap_rows_all_ages": int(len(d)), "analytic_adults": int(len(a)),
        "by_cycle": a.groupby("cycle").size().astype(int).to_dict()}

def var_total(z, stratum, psu):
    s = pd.DataFrame({"z": z, "h": stratum, "p": psu}).groupby(["h","p"])["z"].sum().reset_index()
    v = 0.0
    for _, g in s.groupby("h"):
        if len(g) > 1: v += len(g)/(len(g)-1) * float(((g.z - g.z.mean())**2).sum())
    return v

def wprop(df, y, domain=None, w="w"):
    dom = np.ones(len(df), bool) if domain is None else np.asarray(domain, bool)
    ok = dom & df[y].notna().values & (df[w] > 0).values
    sub = df.loc[ok]; W = sub[w].sum(); mu = float((sub[w]*sub[y]).sum()/W)
    z = np.zeros(len(df)); z[np.where(ok)[0]] = (sub[w]*(sub[y]-mu)/W).values
    se = float(np.sqrt(var_total(z, df.stratum.values, df.psu.values)))
    dfree = int(df.groupby("stratum")["psu"].nunique().sum() - df.stratum.nunique())
    tc = stats.t.ppf(0.975, dfree)
    return dict(n=int(ok.sum()), events=int(sub[y].sum()), pct=100*mu, se_pct=100*se,
                lo_pct=100*max(0.0, mu-tc*se), hi_pct=100*min(1.0, mu+tc*se), df=dfree)

R = {"flow": flow, "thresholds": {}, "by_cycle": {}, "sensitivity": {}, "subgroups_total_ge35": {}}
rows = []
for thr in [10, 20, 35, 50, 100]:
    a[f"ge{thr}"] = (a.URXUAS >= thr).astype(int)
    a["toxic_lt35"] = (a.toxic < 35).astype(int)
    a["toxic_lt20"] = (a.toxic < 20).astype(int)
    a["ab_majority"] = (a.URXUAB > 0.5*a.URXUAS).astype(int)
    dom = a.URXUAS >= thr
    r = dict(population_pct_ge=wprop(a, f"ge{thr}"),
             reclass_toxic_lt35=wprop(a, "toxic_lt35", dom),
             toxic_lt20=wprop(a, "toxic_lt20", dom),
             arsenobetaine_majority=wprop(a, "ab_majority", dom),
             median_total=float(a.loc[dom, "URXUAS"].median()),
             median_toxic=float(a.loc[dom, "toxic"].median()),
             median_ab_share_pct=float(100*(a.loc[dom, "URXUAB"]/a.loc[dom, "URXUAS"]).median()))
    R["thresholds"][str(thr)] = r
    rows.append(dict(total_threshold_ug_L=thr, n=r["reclass_toxic_lt35"]["n"],
        population_pct_ge=round(r["population_pct_ge"]["pct"],2),
        reclass_toxic_lt35_pct=round(r["reclass_toxic_lt35"]["pct"],1),
        ci_lo=round(r["reclass_toxic_lt35"]["lo_pct"],1), ci_hi=round(r["reclass_toxic_lt35"]["hi_pct"],1),
        toxic_lt20_pct=round(r["toxic_lt20"]["pct"],1),
        ab_majority_pct=round(r["arsenobetaine_majority"]["pct"],1),
        median_toxic_ug_L=round(r["median_toxic"],1), median_ab_share_pct=round(r["median_ab_share_pct"],1)))
pd.DataFrame(rows).to_csv(OUT / "by_threshold.csv", index=False)

for cyc, sub in a.groupby("cycle"):
    R["by_cycle"][cyc] = {str(t): wprop(sub, "toxic_lt35", sub.URXUAS >= t, w="w_cycle") for t in [10, 35, 50]}

# joint population burden + reflex yield + falsification
a["joint_ge35_lt35"] = ((a.URXUAS >= 35) & (a.toxic < 35)).astype(int)
a["joint_ge35_ge35"] = ((a.URXUAS >= 35) & (a.toxic >= 35)).astype(int)
R["joint_population_pct"] = {"total_ge35_toxic_lt35": wprop(a, "joint_ge35_lt35"),
                             "total_ge35_toxic_ge35": wprop(a, "joint_ge35_ge35")}
low = a[a.URXUAS < 10]
R["falsification_total_lt10"] = dict(n=int(len(low)), toxic_ge20_n=int((low.toxic >= 20).sum()),
                                     toxic_ge35_n=int((low.toxic >= 35).sum()), max_toxic=float(low.toxic.max()))
# sensitivity: exclude DMA; creatinine-corrected thresholds (ug/g)
a["inorg_mma_lt35"] = (a.inorg_mma < 35).astype(int)
R["sensitivity"]["exclude_DMA_total_ge35"] = wprop(a, "inorg_mma_lt35", a.URXUAS >= 35)
ac = a[a.URXUCR > 0].copy()
ac["total_c"] = ac.URXUAS/(ac.URXUCR*0.01); ac["toxic_c"] = ac.toxic/(ac.URXUCR*0.01)
ac["toxic_c_lt35"] = (ac.toxic_c < 35).astype(int)
for t in [35, 50]:
    R["sensitivity"][f"creatinine_corrected_ge{t}_ug_g"] = wprop(ac, "toxic_c_lt35", ac.total_c >= t)
# subgroups at total>=35
a["female"] = (a.RIAGENDR == 2).astype(int)
for lab, dom in [("female", a.female == 1), ("male", a.female == 0),
                 ("age18_39", a.RIDAGEYR < 40), ("age40_59", a.RIDAGEYR.between(40,59)),
                 ("age60plus", a.RIDAGEYR >= 60),
                 ("NHWhite", a.RIDRETH3 == 3), ("NHBlack", a.RIDRETH3 == 4),
                 ("Hispanic", a.RIDRETH3.isin([1,2])), ("NHAsian", a.RIDRETH3 == 6)]:
    R["subgroups_total_ge35"][lab] = wprop(a, "toxic_lt35", (a.URXUAS >= 35) & dom)
R["spearman_total_toxic"] = float(a.URXUAS.corr(a.toxic, method="spearman"))
(OUT / "results_primary.json").write_text(json.dumps(R, indent=2))
sub_rows = [dict(subgroup=k, n=v["n"], reclass_pct=round(v["pct"],1),
                 ci_lo=round(v["lo_pct"],1), ci_hi=round(v["hi_pct"],1))
            for k, v in R["subgroups_total_ge35"].items()]
pd.DataFrame(sub_rows).to_csv(OUT / "subgroups_total_ge35.csv", index=False)

# figure: reclassification % by threshold with CI + population %
fig, ax = plt.subplots(figsize=(7, 4.2))
x = [r["total_threshold_ug_L"] for r in rows]; y = [r["reclass_toxic_lt35_pct"] for r in rows]
lo = [r["reclass_toxic_lt35_pct"]-r["ci_lo"] for r in rows]; hi = [r["ci_hi"]-r["reclass_toxic_lt35_pct"] for r in rows]
ax.errorbar(x, y, yerr=[lo, hi], marker="o", capsize=4, color="#1f4e79")
for xi, yi, r in zip(x, y, rows):
    ax.annotate(f"{yi:.1f}% (n={r['n']})", (xi, yi), textcoords="offset points", xytext=(0,8), ha="center", fontsize=8)
ax.set_xscale("log"); ax.set_xticks(x); ax.set_xticklabels([str(v) for v in x])
ax.set_xlabel("Total urinary arsenic at/above threshold (µg/L)")
ax.set_ylabel("Speciated toxic sum <35 µg/L (%)")
ax.set_ylim(60, 103); ax.grid(alpha=.3)
ax.set_xlim(8,130)
ax.set_title("Preliminary: toxic sum <35 µg/L after speciation, by total threshold\ntoxic sum = AsIII+AsV+MMA+DMA; NHANES 2015–Mar 2020 adults, survey-weighted, 95% CI", fontsize=10)
fig.tight_layout(); fig.savefig(FIG / "fig1_reclassification_by_threshold.png", dpi=200)
print(json.dumps({"flow": flow, "headline_ge35": R["thresholds"]["35"]["reclass_toxic_lt35"],
                  "joint": R["joint_population_pct"], "falsification": R["falsification_total_lt10"]}, indent=2))
