"""Primary aldosteronism screening-gate discordance, NHANES 2017-Mar 2020.

Preliminary, AI-assisted, not peer-reviewed, not clinical guidance.
Usage: python3 code/01_analysis.py <data_dir> <results_dir>
Reads P_DEMO/P_BPQ/P_BPXO/P_BIOPRO/P_RXQ_RX/P_SLQ .xpt from data_dir
(scratch outside package; no participant data written to results).
Writes aggregate results.csv + meta.json only.

Gates (observable subset):
  Endocrine Society 2025: screen all hypertensives.
  AHA/ACC 2025 Class 1 (observable): resistant HTN or hypokalemia
    (K<3.5 mmol/L). OSA / adrenal incidentaloma / family history are
    NOT directly measured in NHANES 2017-Mar2020: P_SLQ dropped the
    diagnosed-sleep-disorder items (SLQ060/SLQ070A, last in 2007-08).
    Sensitivity: witnessed snort/gasp/stop-breathing SLQ040==3
    (5+ nights/wk) and SLQ040>=2 (3+ nights/wk) counted as Class 1.
    These symptom proxies are broader than diagnosed OSA, so the
    proxy-adjusted discordance is a conservative lower bound w.r.t.
    the OSA gate alone (adrenal/family-history still uncounted).
  AHA/ACC Class 2b: measured stage-2 HTN (>=140/90, mean of readings).
Resistant HTN: >=3 antihypertensive classes with BP>=130/80, or >=4
  classes. Classes counted after splitting combination pills on ';'
  and mapping ingredients to classes. Sensitivity: original
  drug-row count (combo pill = 1).
Design CIs: Taylor linearization, strata SDMVSTRA, PSU SDMVPSU,
  MEC weight WTMECPRP, domain (subpopulation) estimation over the
  full adult design frame; t critical with df = #PSU - #strata.
"""
import json, sys, os
import numpy as np
import pandas as pd
from scipy import stats

DATA, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

CLASS = {}
for cls, ings in {
    "ACE": "lisinopril enalapril benazepril ramipril quinapril fosinopril moexipril perindopril trandolapril captopril",
    "ARB": "losartan valsartan olmesartan irbesartan telmisartan candesartan azilsartan eprosartan",
    "thiazide": "hydrochlorothiazide chlorthalidone indapamide metolazone chlorothiazide",
    "CCB-DHP": "amlodipine nifedipine felodipine nicardipine isradipine nisoldipine",
    "CCB-nonDHP": "diltiazem verapamil",
    "beta-blocker": "metoprolol atenolol carvedilol labetalol nebivolol bisoprolol propranolol nadolol sotalol pindolol acebutolol betaxolol timolol",
    "alpha-blocker": "doxazosin prazosin terazosin",
    "loop": "furosemide bumetanide torsemide ethacrynic",
    "MRA": "spironolactone eplerenone",
    "K-sparing": "triamterene amiloride",
    "central": "clonidine methyldopa guanfacine",
    "vasodilator": "hydralazine minoxidil",
    "renin": "aliskiren",
}.items():
    for i in ings.split():
        CLASS[i] = cls

def rd(f):
    return pd.read_sas(os.path.join(DATA, f + ".xpt"))

demo, bpq, bpx, bio, rx, slq = (rd(f) for f in
    ["P_DEMO", "P_BPQ", "P_BPXO", "P_BIOPRO", "P_RXQ_RX", "P_SLQ"])
row_counts = {f: int(len(x)) for f, x in zip(
    ["P_DEMO", "P_BPQ", "P_BPXO", "P_BIOPRO", "P_RXQ_RX", "P_SLQ"],
    [demo, bpq, bpx, bio, rx, slq])}

# --- antihypertensive rows / ingredients / classes per person ---
rx["drug"] = rx["RXDDRUG"].apply(
    lambda x: x.decode() if isinstance(x, bytes) else str(x)).str.lower()
recs = {}
for seqn, drug in zip(rx["SEQN"], rx["drug"]):
    if "ophthalmic" in drug:
        continue
    toks = [t.strip() for t in drug.split(";")]
    classes = {CLASS[t] for t in toks if t in CLASS}
    if not classes:
        continue
    r = recs.setdefault(seqn, {"rows": 0, "ings": 0, "classes": set()})
    r["rows"] += 1
    r["ings"] += sum(1 for t in toks if t in CLASS)
    r["classes"] |= classes
ah = pd.DataFrame([{"SEQN": k, "n_ah_rows": v["rows"], "n_ah_ings": v["ings"],
                    "n_ah_classes": len(v["classes"])} for k, v in recs.items()])

d = (demo.merge(bpq, on="SEQN", how="left").merge(bpx, on="SEQN", how="left")
         .merge(bio[["SEQN", "LBXSKSI"]], on="SEQN", how="left")
         .merge(slq[["SEQN", "SLQ030", "SLQ040"]], on="SEQN", how="left")
         .merge(ah, on="SEQN", how="left"))
d = d[(d.RIDAGEYR >= 18) & (d.WTMECPRP > 0)].copy()
for c in ["n_ah_rows", "n_ah_ings", "n_ah_classes"]:
    d[c] = d[c].fillna(0)
d["sbp"] = d[["BPXOSY1", "BPXOSY2", "BPXOSY3"]].mean(axis=1)
d["dbp"] = d[["BPXODI1", "BPXODI2", "BPXODI3"]].mean(axis=1)
d["diag"] = (d.BPQ020 == 1)
d["med"] = (d.BPQ050A == 1)
measured = d.sbp.notna()
d["htn130"] = measured & (d.diag | d.med | (d.sbp >= 130) | (d.dbp >= 80))
d["htn140"] = measured & (d.diag | d.med | (d.sbp >= 140) | (d.dbp >= 90))
d["htndiag"] = measured & d.diag
d["stage2"] = (d.sbp >= 140) | (d.dbp >= 90)
uncontrolled = (d.sbp >= 130) | (d.dbp >= 80)
d["resistant_rows"] = ((d.n_ah_rows >= 3) & uncontrolled) | (d.n_ah_rows >= 4)
d["resistant_classes"] = ((d.n_ah_classes >= 3) & uncontrolled) | (d.n_ah_classes >= 4)
d["hypok"] = (d.LBXSKSI < 3.5).fillna(False)
d["osa_freq"] = (d.SLQ040 == 3)          # witnessed apnea 5+ nights/wk
d["osa_occ"] = (d.SLQ040 >= 2) & (d.SLQ040 <= 3)  # 3+ nights/wk
d["osa_extreme"] = ((d.SLQ030 == 3) | ((d.SLQ040 >= 1) & (d.SLQ040 <= 3)))

# gate variants: name -> flagged by AHA (Class1 variant + Class 2b stage2)
VARIANTS = {
    "base_rows": d.resistant_rows | d.hypok | d.stage2,
    "combo_classes": d.resistant_classes | d.hypok | d.stage2,
    "osa_freq": d.resistant_classes | d.hypok | d.osa_freq | d.stage2,
    "osa_occ": d.resistant_classes | d.hypok | d.osa_occ | d.stage2,
    "osa_extreme": d.resistant_classes | d.hypok | d.osa_extreme | d.stage2,
    "class1_only_rows": d.resistant_rows | d.hypok,
    "class1_only_combo_osaocc": d.resistant_classes | d.hypok | d.osa_occ,
    # Stage-2 upper-bound reading: measured >=140/90 OR on antihypertensive
    # medication (treated patients may have had stage-2 BP by history; but
    # many medicated patients were stage 1, so this overstates the 2b gate).
    "stage2_or_med": d.resistant_classes | d.hypok | d.stage2 | d.med |
                     (d.n_ah_classes >= 1),
    "stage2_or_med_osaocc": d.resistant_classes | d.hypok | d.osa_occ |
                            d.stage2 | d.med | (d.n_ah_classes >= 1),
}

# --- Taylor linearization over full adult design frame ---
w = d.WTMECPRP.to_numpy(float)
strata = d.SDMVSTRA.to_numpy()
psu = d.SDMVPSU.to_numpy()
n_strata = len(np.unique(strata))
n_psu = len(set(zip(strata.tolist(), psu.tolist())))
DF = n_psu - n_strata
TCRIT = stats.t.ppf(0.975, DF)

def var_taylor(z):
    """Variance of sum(z) under stratified clustered design."""
    s = pd.DataFrame({"h": strata, "p": psu, "z": z})
    psu_tot = s.groupby(["h", "p"])["z"].sum().reset_index()
    v = 0.0
    for _, g in psu_tot.groupby("h"):
        m = len(g)
        if m < 2:
            continue
        v += m / (m - 1) * float(((g["z"] - g["z"].mean()) ** 2).sum())
    return v

def ratio_est(domain, y):
    """Weighted mean of y in domain, Taylor SE. Returns est, lo, hi."""
    dom = domain.to_numpy(bool)
    yv = np.nan_to_num(y.to_numpy(float), nan=0.0)
    D = float((w * dom).sum())
    R = float((w * dom * yv).sum() / D)
    z = w * dom * (yv - R) / D
    se = float(np.sqrt(var_taylor(z)))
    return R, R - TCRIT * se, R + TCRIT * se

def total_est(domain, y):
    dom = domain.to_numpy(bool)
    yv = np.nan_to_num(y.to_numpy(float), nan=0.0)
    T = float((w * dom * yv).sum())
    se = float(np.sqrt(var_taylor(w * dom * yv)))
    return T, T - TCRIT * se, T + TCRIT * se

rows = []
def add(estimand, htn, variant, domain, y, unit):
    est, lo, hi = ratio_est(domain, y)
    if unit == "share":
        tot, tlo, thi = total_est(domain, y)
    else:
        tot = tlo = thi = float("nan")
    rows.append(dict(estimand=estimand, htn_def=htn, variant=variant,
                     estimate=est, ci_lo=lo, ci_hi=hi, unit=unit,
                     weighted_total_M=tot / 1e6, total_ci_lo_M=tlo / 1e6,
                     total_ci_hi_M=thi / 1e6,
                     n_denominator=int(domain.sum()),
                     n_numerator=int((domain & (y.fillna(0) > 0)).sum())
                     if unit == "share" else ""))

for htn in ["htn130", "htn140", "htndiag"]:
    dom = d[htn]
    add("denominator_share_of_adults", htn, "denominator",
        pd.Series(True, index=d.index), dom.astype(float), "share")
    for vname, flagged in VARIANTS.items():
        add("endocrine_only_discordant_share", htn, vname, dom,
            (~flagged).astype(float), "share")
    for comp in ["resistant_rows", "resistant_classes", "hypok", "stage2",
                 "osa_freq", "osa_occ"]:
        add("component_share", htn, comp, dom, d[comp].astype(float), "share")

# discordant profile, primary (htn130, combo_classes) and OSA-occ adjusted
for vname in ["combo_classes", "osa_occ"]:
    dom = d.htn130 & ~VARIANTS[vname]
    for prof, y, unit in [("mean_age", d.RIDAGEYR, "years"),
                          ("mean_sbp", d.sbp, "mmHg"),
                          ("share_age_lt50", (d.RIDAGEYR < 50).astype(float), "share"),
                          ("share_diagnosed", d.diag.astype(float), "share"),
                          ("share_on_med", d.med.astype(float), "share")]:
        add("discordant_profile_" + prof, "htn130", vname, dom, y, unit)

res = pd.DataFrame(rows)
res.to_csv(os.path.join(OUT, "results.csv"), index=False)
meta = dict(source="NHANES 2017-Mar 2020 pre-pandemic public-use files",
            files=row_counts, adults_in_design_frame=int(len(d)),
            strata=int(n_strata), psus=int(n_psu), design_df=int(DF),
            weight="WTMECPRP",
            note="Aggregate outputs only; no participant-level data.")
json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=2)

def show(htn, variant):
    r = res[(res.estimand == "endocrine_only_discordant_share") &
            (res.htn_def == htn) & (res.variant == variant)].iloc[0]
    print(f"{htn:8s} {variant:26s} discordant {100*r.estimate:5.1f}% "
          f"[{100*r.ci_lo:.1f},{100*r.ci_hi:.1f}]  {r.weighted_total_M:.1f}M "
          f"[{r.total_ci_lo_M:.1f},{r.total_ci_hi_M:.1f}]  n={r.n_denominator}/{r.n_numerator}")

for htn in ["htn130", "htn140", "htndiag"]:
    for v in VARIANTS:
        show(htn, v)
    print()
print(res[res.estimand == "component_share"].to_string(index=False))
print(res[res.estimand.str.startswith("discordant_profile")].to_string(index=False))
print(meta)
