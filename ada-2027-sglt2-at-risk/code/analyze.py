#!/usr/bin/env python3
"""ADA Standards of Care 2027 Recommendation 11.5: how many people does
"at risk for ASCVD" capture under different readings?

NHANES 2017-March 2020 (pre-pandemic) headline + August 2021-August 2023
replication. Denominator: adults >=20, nonpregnant, diagnosed type 2
diabetes (likely type 1 excluded), no CKD on single-measure labs
(eGFR >=60 and UACR <30 mg/g), no self-reported established ASCVD.
Survey-weighted domain ratios, Taylor-linearised SEs, t-based 95% CIs.

Downloads public NHANES XPT files from CDC/NCHS into $NHANES_SCRATCH
(required, must be outside this package). Writes JSON to $RESULTS_OUT.
No participant-level data are written to the package.
"""
import os, sys, json, math, urllib.request
import numpy as np, pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.environ.get("NHANES_SCRATCH")
if not DATA:
    sys.exit("Set NHANES_SCRATCH to a scratch directory outside the package.")
if os.path.abspath(DATA).startswith(PKG):
    sys.exit("NHANES_SCRATCH must be outside the package tree.")
os.makedirs(DATA, exist_ok=True)
sys.path.insert(0, HERE)
from prevent import prevent  # AHA PREVENT 10-y base model, Khan et al. 2024 S12

CYCLES = {
    "P": dict(year=2017, prefix="P_", suffix="", wt="WTMECPRP",
              label="NHANES 2017-March 2020 pre-pandemic, WTMECPRP"),
    "L": dict(year=2021, prefix="", suffix="_L", wt="WTMEC2YR",
              label="NHANES August 2021-August 2023, WTMEC2YR"),
}
STEMS = ["DEMO", "DIQ", "MCQ", "BPQ", "BPXO", "BMX", "SMQ",
         "BIOPRO", "ALB_CR", "GHB", "TCHOL", "HDL"]

def fetch(cyc, name):
    p = os.path.join(DATA, name + ".xpt")
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        url = (f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{cyc['year']}"
               f"/DataFiles/{name}.xpt")
        print("GET", url)
        urllib.request.urlretrieve(url, p)
    return p

def read(cyc, stem):
    name = cyc["prefix"] + stem + cyc["suffix"]
    d = pd.read_sas(fetch(cyc, name), format="xport")
    d.columns = [c.upper() for c in d.columns]
    return d

def build(tag):
    cyc = CYCLES[tag]
    df = read(cyc, "DEMO")
    for s in STEMS[1:]:
        d = read(cyc, s)
        d = d[[c for c in d.columns if c == "SEQN" or c not in df.columns]]
        df = df.merge(d, on="SEQN", how="left")
    df["wt"] = df[cyc["wt"]]
    df["bptx_raw"] = df["BPQ050A"] if tag == "P" else df["BPQ150"]
    df["cholmed"] = df["BPQ100D"] if tag == "P" else df["BPQ101D"]
    if tag == "P":
        rx = pd.read_sas(fetch(cyc, "P_RXQ_RX"), format="xport")
        rx.columns = [c.upper() for c in rx.columns]
        g = rx["RXDDRUG"].astype(str).str.upper()
        statins = ["ATORVASTATIN", "ROSUVASTATIN", "SIMVASTATIN",
                   "PRAVASTATIN", "LOVASTATIN", "FLUVASTATIN", "PITAVASTATIN"]
        df["statin"] = df["SEQN"].isin(
            set(rx.loc[g.apply(lambda x: any(s in x for s in statins)),
                       "SEQN"])).astype(float)
        sg = g.str.contains("GLIFLOZIN", regex=False)
        df["sglt2_use"] = df["SEQN"].isin(set(rx.loc[sg, "SEQN"])).astype(float)
    else:
        # 2021-23 public files carry no drug names: statin proxy only.
        df["statin"] = (df["cholmed"] == 1).astype(float)
        df["sglt2_use"] = np.nan
    df = df[(df["RIDAGEYR"] >= 20) & (df["RIDEXPRG"] != 1)
            & (df["wt"] > 0)].copy()
    sy = [c for c in df.columns if c.startswith("BPXOSY")]
    di = [c for c in df.columns if c.startswith("BPXODI")]
    df["sbp"] = df[sy].replace(0, np.nan).mean(axis=1)
    df["dbp"] = df[di].replace(0, np.nan).mean(axis=1)
    df["bmi"] = df["BMXBMI"]; df["tc"] = df["LBXTC"]; df["hdl"] = df["LBDHDD"]
    fem = df["RIAGENDR"] == 2
    k = np.where(fem, 0.7, 0.9); a = np.where(fem, -0.241, -0.302)
    scr = df["LBXSCR"]
    df["egfr"] = (142 * np.minimum(scr / k, 1) ** a
                  * np.maximum(scr / k, 1) ** -1.200
                  * 0.9938 ** df["RIDAGEYR"] * np.where(fem, 1.012, 1.0))
    # UACR mg/g: albumin ug/mL divided by creatinine mg/dL, x100.
    df["uacr"] = df["URXUMA"] / df["URXUCR"] * 100
    did = df["DID040"].where(df["DID040"] < 777)
    ins_dur = df["DID060"].where(df["DID060"] < 777)
    ins = np.where(df["DIQ060U"] == 1, ins_dur / 12.0, ins_dur)
    dur = df["RIDAGEYR"] - did
    t1 = ((did < 30) & (df["DIQ050"] == 1) & (ins >= dur - 1)).fillna(False)
    df["dur"] = dur
    df["t2d_dx"] = (df["DIQ010"] == 1) & ~t1
    df["t2d_lab"] = ((df["DIQ010"] == 1) | (df["LBXGH"] >= 6.5)) & ~t1
    asc = ["MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"]  # CHD/angina/MI/stroke
    df["ascvd"] = df[asc].eq(1).any(axis=1)
    df["ascvd_known"] = ~df[asc].isna().all(axis=1)
    df["hf"] = (df["MCQ160B"] == 1).astype(float)
    both = df["egfr"].notna() & df["uacr"].notna()
    either = df["egfr"].notna() | df["uacr"].notna()
    df["ckd_base"] = np.where(both, (df["egfr"] < 60) | (df["uacr"] >= 30),
                              np.nan)
    df["ckd_either"] = np.where(
        either, (df["egfr"] < 60).fillna(False)
        | (df["uacr"] >= 30).fillna(False), np.nan)
    df["ckd_egfr"] = np.where(df["egfr"].notna(), df["egfr"] < 60, np.nan)
    df["ckd_uacr"] = np.where(df["uacr"].notna(), df["uacr"] >= 30, np.nan)
    df["ckd_severe"] = np.where(both, (df["egfr"] < 45)
                                | (df["uacr"] >= 300), np.nan)
    # Risk factors. Missing inputs compare False, i.e. coded absent
    # (disclosed in README; nonstructural-complete sensitivity in audit).
    df["HTN"] = ((df["BPQ020"] == 1) | (df["bptx_raw"] == 1)
                 | (df["sbp"] >= 130) | (df["dbp"] >= 80)).astype(float)
    df["HTN_strict"] = ((df["BPQ020"] == 1)
                        | (df["bptx_raw"] == 1)).astype(float)
    df["DYSLIP"] = ((df["tc"] >= 200) | (df["BPQ080"] == 1)
                    | ((df["RIAGENDR"] == 1) & (df["hdl"] < 40))
                    | ((df["RIAGENDR"] == 2) & (df["hdl"] < 50))).astype(float)
    df["DYSLIP_strict"] = ((df["tc"] >= 240)
                           | (df["cholmed"] == 1)).astype(float)
    df["SMOKE"] = df["SMQ040"].isin([1, 2]).astype(float)
    df["OBESE"] = (df["bmi"] >= 30).astype(float)
    df["NRF"] = df[["HTN", "DYSLIP", "SMOKE", "OBESE"]].sum(axis=1)
    df["NRF_strict"] = df[["HTN_strict", "DYSLIP_strict",
                           "SMOKE", "OBESE"]].sum(axis=1)
    df["DUR10"] = (dur >= 10).fillna(False).astype(float)
    df["dm"] = 1.0; df["smk"] = df["SMOKE"]
    df["bptx"] = (df["bptx_raw"] == 1).astype(float)
    return df

def design_var(df, u):
    d = pd.DataFrame({"s": df["SDMVSTRA"].values, "p": df["SDMVPSU"].values,
                      "u": np.asarray(u, float)})
    psu = d.groupby(["s", "p"], as_index=False)["u"].sum()
    var = 0.0; npsu = nstra = 0
    for _, g in psu.groupby("s"):
        n = len(g); npsu += n; nstra += 1
        if n > 1:
            var += n / (n - 1) * float(((g["u"] - g["u"].mean()) ** 2).sum())
    return var, npsu - nstra

def ratio(df, num, den):
    """Survey-weighted domain ratio with Taylor SE and t 95% CI."""
    y = num.astype(float).values; x = den.astype(float).values
    w = df["wt"].fillna(0).values
    Y, X = float((w * y).sum()), float((w * x).sum())
    if X == 0:
        return dict(pct=None, lo=None, hi=None, se_pp=None, M=None,
                    den_M=None, n_num=int(num.sum()), n_den=int(den.sum()))
    R = Y / X
    var, dof = design_var(df, w * (y - R * x) / X)
    se = math.sqrt(var); tc = stats.t.ppf(0.975, dof)
    return dict(pct=round(100 * R, 1), lo=round(100 * (R - tc * se), 1),
                hi=round(100 * (R + tc * se), 1), se_pp=round(100 * se, 1),
                M=round(Y / 1e6, 2), den_M=round(X / 1e6, 2),
                n_num=int(num.sum()), n_den=int(den.sum()))

def arms(df):
    """Readings of 'at risk', applied inside the denominator."""
    canvas_bp = ((df["sbp"] > 140) & (df["bptx_raw"] == 1)).astype(float)
    return {
        # Trial-enrichment anchor, NOT a guideline reading. CANVAS entry:
        # age >=50 + >=2 of duration >=10y, SBP >140 while on >=1
        # antihypertensive, current smoking, albuminuria, HDL <38.7.
        # Albuminuria marker is zero by construction here (UACR <30 in
        # the denominator); HbA1c trial gate not applied.
        "canvas_trial_entry_age50_2of": (df["RIDAGEYR"] >= 50) & (
            (df["DUR10"] + canvas_bp + df["SMOKE"]
             + (df["hdl"] < 38.7).astype(float)) >= 2),
        "declare_like_M55_F60_1of": (
            (((df["RIAGENDR"] == 1) & (df["RIDAGEYR"] >= 55))
             | ((df["RIAGENDR"] == 2) & (df["RIDAGEYR"] >= 60)))
            & (df[["HTN", "DYSLIP", "SMOKE"]].sum(axis=1) >= 1)),
        # ADA/EASD high-risk definition (age >=55 + >=2 risk factors),
        # reaffirmed in the 2026 ADA/EASD consensus; Tang et al. 2023.
        "ada_easd_age55_2rf": (df["RIDAGEYR"] >= 55) & (df["NRF"] >= 2),
        "ada_easd_age55_2rf_strict": (df["RIDAGEYR"] >= 55)
                                     & (df["NRF_strict"] >= 2),
        # Rec. 10.42 / Fig. 10.6 gloss: "multiple risk factors", any age.
        # The Standards give no count and no closed factor list, so the
        # arm is reported as a range across factor lists.
        "multiple_rf_strict_list": df["NRF_strict"] >= 2,
        "multiple_rf_no_obesity": df[["HTN", "DYSLIP", "SMOKE"]].sum(axis=1) >= 2,
        "multiple_rf_package_list": df["NRF"] >= 2,
        "multiple_rf_incl_older_age": (
            df["NRF"] + (df["RIDAGEYR"] >= 55).astype(float)) >= 2,
        # ESC 2019-style broad reading, superseded by SCORE2-Diabetes
        # (2023). Kept only to show saturation; not a current reading.
        "broad_esc2019_ge1rf_or_dur10": (df["NRF"] >= 1) | (df["DUR10"] == 1),
        "zero_rf": df["NRF"] == 0,
    }

def ladder(df, den):
    return {k: ratio(df, den & m, den) for k, m in arms(df).items()}

def prevent_arms(df, pure):
    t = df.copy()
    for c, lo, hi in [("sbp", 90, 200), ("bmi", 18.5, 39.99),
                      ("tc", 130, 320), ("hdl", 20, 100), ("egfr", 15, 150)]:
        t[c] = t[c].clip(lo, hi)
    complete = df[["sbp", "bmi", "tc", "hdl", "egfr"]].notna().all(axis=1)
    den = pure & df["RIDAGEYR"].between(30, 79) & complete
    out = {"coverage_of_pure": ratio(df, den, pure)}
    for outcome in ["ascvd", "cvd"]:
        r = pd.Series(prevent(t, outcome), index=df.index)
        out[outcome + "_risk_wtd_mean_pct"] = round(
            float(np.average(r[den], weights=df.loc[den, "wt"])), 1)
        for th in [5, 7.5, 10]:
            out[f"{outcome}_ge{th}"] = ratio(df, den & (r >= th), den)
    return out

def analyze(tag):
    df = build(tag)
    pure = df["t2d_dx"] & (df["ckd_base"] == 0) & ~df["ascvd"] \
        & df["ascvd_known"]
    R = {"label": CYCLES[tag]["label"]}
    R["flow"] = {
        "t2d_dx": ratio(df, df["t2d_dx"], df["t2d_dx"]),
        "pure_denominator": ratio(df, pure, pure),
        "pure_share_of_t2d": ratio(df, pure, df["t2d_dx"]),
        "ckd_labs_missing_share_of_t2d": ratio(
            df, df["t2d_dx"] & df["ckd_base"].isna(), df["t2d_dx"]),
        "ckd_labs_missing_n": int((df["t2d_dx"]
                                   & df["ckd_base"].isna()).sum()),
        "hf_share_of_pure": ratio(df, pure & (df["hf"] == 1), pure),
    }
    R["ladder_pure"] = ladder(df, pure)
    A = arms(df)
    R["broad_beyond_multiple"] = ratio(
        df, pure & A["broad_esc2019_ge1rf_or_dur10"]
        & ~A["multiple_rf_package_list"], pure)
    R["rf_prevalence_pure"] = {
        r: ratio(df, pure & (df[r] == 1), pure)
        for r in ["HTN", "DYSLIP", "SMOKE", "OBESE"]}
    R["prevent_pure_age30_79"] = prevent_arms(df, pure)
    if tag == "P":
        R["sglt2_use_pure"] = ratio(df, pure & (df["sglt2_use"] == 1), pure)
        R["sglt2_use_all_t2d"] = ratio(
            df, df["t2d_dx"] & (df["sglt2_use"] == 1), df["t2d_dx"])
    sens = {}
    variants = {
        "lab_inclusive_t2d": df["t2d_lab"] & (df["ckd_base"] == 0)
                             & ~df["ascvd"] & df["ascvd_known"],
        "ckd_either_lab_available": df["t2d_dx"] & (df["ckd_either"] == 0)
                                    & ~df["ascvd"] & df["ascvd_known"],
        "ckd_egfr_only": df["t2d_dx"] & (df["ckd_egfr"] == 0)
                         & ~df["ascvd"] & df["ascvd_known"],
        "ckd_uacr_only": df["t2d_dx"] & (df["ckd_uacr"] == 0)
                         & ~df["ascvd"] & df["ascvd_known"],
        "ckd_severe_only_excluded": df["t2d_dx"] & (df["ckd_severe"] == 0)
                                    & ~df["ascvd"] & df["ascvd_known"],
    }
    for k, den in variants.items():
        L = ladder(df, den)
        sens[k] = {"den_M": L["multiple_rf_package_list"]["den_M"],
                   "n_den": L["multiple_rf_package_list"]["n_den"],
                   "ada_easd_age55_2rf": L["ada_easd_age55_2rf"],
                   "multiple_rf_package_list": L["multiple_rf_package_list"],
                   "broad_esc2019_ge1rf_or_dur10":
                       L["broad_esc2019_ge1rf_or_dur10"]}
    R["sensitivity"] = sens
    return R

if __name__ == "__main__":
    demo = pd.DataFrame([dict(RIDAGEYR=50, RIAGENDR=2, tc=240, hdl=55,
                              sbp=160, bmi=35, egfr=90, dm=0, smk=0,
                              bptx=1, statin=0)])
    print("PREVENT worked example CVD/ASCVD/HF (expect 5.4/3.6/2.5):",
          [round(float(prevent(demo, o)[0]), 2)
           for o in ["cvd", "ascvd", "hf"]])
    res = {"nhanes_2017_mar2020": analyze("P"),
           "nhanes_2021_2023": analyze("L")}
    out = os.environ.get("RESULTS_OUT",
                         os.path.join(PKG, "results", "results.json"))
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    for k, r in res.items():
        print("\n==", k, "pure", r["flow"]["pure_denominator"],
              "t2d", r["flow"]["t2d_dx"])
        for a, v in r["ladder_pure"].items():
            print(" ", a, v["pct"], "%", v["M"], "M CI", v["lo"], v["hi"])
        print("  broad beyond multiple", r["broad_beyond_multiple"])
        print("  PREVENT", r["prevent_pure_age30_79"]["coverage_of_pure"],
              {t: r["prevent_pure_age30_79"][f"ascvd_ge{t}"]["pct"]
               for t in [5, 7.5, 10]})
    print("WROTE", out)
