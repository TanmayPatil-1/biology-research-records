#!/usr/bin/env python3
"""
Long COVID harmonization audit: BRFSS vs NHIS, 2022-2023.
Design-based (Taylor linearization) domain ratio estimates.
BRFSS: strata=_STSTR, PSU=_PSU (respondent), weight=_LLCPWT.
NHIS:  strata=PSTRAT, PSU=PPSU, weight=WTFA_A.
Outputs results/results.json + results/tables.csv
"""
import json, os, zipfile, io, math
import numpy as np
import pandas as pd

ROOT = os.path.join(os.path.dirname(__file__), "..")
SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH")
assert SCRATCH, "OPENBIOLOGY_SCRATCH must be set (scratch outside package; see reproduce.sh)"
DATA = os.path.join(SCRATCH, "data"); RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
rng = np.random.default_rng(20261230)

# ---------- design-based ratio estimator ----------
def ratio_est(df, y, d, w="w", strata="strata", psu="psu"):
    """Weighted mean of y over domain d (arrays 0/1 or float; NaN y excluded via d=0).
    Taylor linearization for ratio R = sum(w d y)/sum(w d)."""
    y = np.asarray(y, float); d = np.asarray(d, float)
    wv = df[w].to_numpy(float)
    ok = np.isfinite(y) & np.isfinite(d) & np.isfinite(wv) & (wv > 0)
    y, d, wv = y[ok], d[ok], wv[ok]
    if "_stc" in df and "_psc" in df:
        st_code_all = df["_stc"].to_numpy()[ok]; ps_key_all = df["_psc"].to_numpy()[ok]
    else:
        st_code_all = None
    den = np.sum(wv * d); num = np.sum(wv * d * y)
    if den <= 0: return dict(est=np.nan, se=np.nan, n=int(d.sum()), n_num=int((d*y).sum()))
    R = num / den
    lin = wv * d * (y - R) / den          # linearized values
    # aggregate to PSU totals within strata (numpy; BRFSS PSU=respondent)
    if st_code_all is not None:
        st_code, ps_key = st_code_all, ps_key_all
    else:
        st_code, _ = pd.factorize(df[strata].to_numpy()[ok])
        ps_key = pd.factorize(list(zip(df[strata].tolist(), df[psu].tolist())))[0][ok]
    psu_tot = np.bincount(ps_key, weights=lin)
    psu_st = np.zeros(len(psu_tot), dtype=int)
    psu_st[ps_key] = st_code
    n_st = np.bincount(psu_st).astype(float)
    sum_st = np.bincount(psu_st, weights=psu_tot)
    ss_st = np.bincount(psu_st, weights=psu_tot ** 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        var = np.nansum(np.where(n_st > 1, n_st / (n_st - 1) * (ss_st - sum_st ** 2 / np.maximum(n_st, 1)), 0.0))
    se = math.sqrt(max(var, 0.0))
    return dict(est=float(R), se=float(se), lo=float(R - 1.96*se), hi=float(R + 1.96*se),
                n=int(d.sum()), n_num=int(np.nansum(d * (y > 0))), wden=float(den))

def pct(e): return {k: (round(v*100, 3) if k in ("est","se","lo","hi") and v is not None and np.isfinite(v) else v) for k, v in e.items()}

# ---------- load NHIS ----------
def load_nhis(year):
    z = zipfile.ZipFile(os.path.join(DATA, f"adult{str(year)[2:]}csv.zip"))
    name = [n for n in z.namelist() if n.endswith(".csv")][0]
    df = pd.read_csv(io.BytesIO(z.read(name)), low_memory=False)
    out = pd.DataFrame()
    out["w"] = df["WTFA_A"]; out["strata"] = df["PSTRAT"]; out["psu"] = df["PPSU"]
    out["age"] = df["AGEP_A"]; out["sex"] = df["SEX_A"]          # 1 M 2 F
    out["hisp"] = df["HISP_A"]; out["race"] = df["RACEALLP_A"]
    out["educ"] = df["EDUCP_A"]; out["region"] = df["REGION"]; out["urbrrl"] = df["URBRRL"]
    out["month"] = df.get("INTV_MON"); out["proxy"] = df.get("PROXY_A")
    # race/eth harmonized: 1 NH White, 2 NH Black, 3 Hispanic, 4 NH other/multi
    out["race4"] = np.where(out.hisp == 1, 3, np.where(out.race == 1, 1, np.where(out.race == 2, 2, 4)))
    # educ4: 1 <HS, 2 HS/GED, 3 some college/assoc, 4 bachelor+
    out["educ4"] = np.select([out.educ <= 2, out.educ.isin([3,4]), out.educ.isin([5,6,7]), out.educ >= 8],
                             [1, 2, 3, 4], default=np.nan)
    if year == 2023:
        gate, ever, now, act = df["EVERCOVD_A"], df["LONGCOVD1_A"], df["SYMPNOW1_A"], df["LCVDACT_A"]
    else:
        # 2022 names verified at runtime; fall back across known variants
        def pick(cands):
            for c in cands:
                if c in df: return df[c]
            raise KeyError(cands)
        gate = pick(["EVERCOVD_A", "CVDDIAG_A"])
        ever = pick(["LONGCVD_A", "LONGCOVD1_A", "LONGCOVD_A"])
        now = pick(["SYMPNOW_A", "SYMPNOW1_A"])
        act = df["LCVDACT_A"] if "LCVDACT_A" in df else pd.Series(np.nan, index=df.index)
    if year == 2023:
        out["gate"] = np.where(gate == 1, 1, np.where(gate == 2, 0, np.nan))
        out["everlc"] = np.where(ever == 1, 1, np.where((gate == 1) & (ever == 2), 0,
                            np.where(gate == 2, 0, np.nan)))
        out["current"] = np.where(now == 1, 1, np.where((ever == 1) & (now == 2), 0,
                            np.where((gate == 2) | ((gate == 1) & (ever == 2)), 0, np.nan)))
    else:
        # 2022: LONGCVD_A universe = ever-COVID by broader screen (doctor-told OR test+),
        # SYMPNOW_A asked of whole universe. Current = LONGCVD=1 AND SYMPNOW=1.
        # Not-in-universe (LONGCVD missing) treated as 0; DK chain -> NaN.
        out["gate"] = np.where(ever.notna(), 1, 0)
        out["everlc"] = np.where(ever == 1, 1, np.where(ever == 2, 0,
                            np.where(ever.isna(), 0, np.nan)))
        out["current"] = np.where((ever == 1) & (now == 1), 1,
                            np.where((ever == 2) | ever.isna() | ((ever == 1) & (now == 2)), 0, np.nan))
    # act: 1 not at all, 2 a little, 3 a lot (NHIS coding)
    out["act"] = act.where(act.isin([1, 2, 3]))
    # placebo conditions
    def yn(s): return np.where(s == 1, 1, np.where(s == 2, 0, np.nan))
    out["diabetes"] = yn(df["DIBEV_A"]) if "DIBEV_A" in df else np.nan
    out["asthma_ever"] = yn(df["ASEV_A"]) if "ASEV_A" in df else np.nan
    out["depress_ever"] = yn(df["DEPEV_A"]) if "DEPEV_A" in df else np.nan
    out["copd_ever"] = yn(df["COPDEV_A"]) if "COPDEV_A" in df else np.nan
    out["arth_ever"] = yn(df["ARTHEV_A"]) if "ARTHEV_A" in df else np.nan
    out["fairpoor"] = np.where(df["PHSTAT_A"].isin([4, 5]), 1, np.where(df["PHSTAT_A"].isin([1, 2, 3]), 0, np.nan)) if "PHSTAT_A" in df else np.nan
    out["obese"] = np.where(df["BMICAT_A"] == 4, 1, np.where(df["BMICAT_A"].isin([1, 2, 3]), 0, np.nan)) if "BMICAT_A" in df else np.nan
    out["survey"] = "NHIS"; out["year"] = year
    out["_stc"] = pd.factorize(out["strata"])[0]
    out["_psc"] = pd.factorize(list(zip(out["strata"].tolist(), out["psu"].tolist())))[0]
    return out

# ---------- load BRFSS ----------
STATE_REGION = {}
for s in [9,23,25,33,44,50,34,36,42]: STATE_REGION[s] = 1      # Northeast
for s in [17,18,26,39,55,19,20,27,29,31,38,46]: STATE_REGION[s] = 2  # Midwest
for s in [10,11,12,13,24,37,45,51,54,1,21,28,47,5,22,40,48]: STATE_REGION[s] = 3  # South
for s in [4,8,16,30,32,35,49,56,2,6,15,41,53]: STATE_REGION[s] = 4  # West

def load_brfss(year):
    df = pd.read_csv(os.path.join(DATA, f"brfss{year}_sel.csv.gz"), low_memory=False)
    out = pd.DataFrame()
    out["w"] = df["_LLCPWT"]; out["strata"] = df["_STSTR"]; out["psu"] = df["_PSU"]
    out["state"] = df["_STATE"]; out["month"] = df["IMONTH"]
    out["age"] = df["_AGE80"]; out["sex"] = df["_SEX"] if "_SEX" in df else df["SEXVAR"]
    out["region"] = out["state"].map(STATE_REGION)
    # _RACE: 1 W NH,2 B NH,3 AIAN,4 Asian,5 NHPI,6 other,7 multi,8 Hispanic,9 DK
    if "_RACE" in df:
        out["race4"] = np.select([df["_RACE"] == 8, df["_RACE"] == 1, df["_RACE"] == 2,
                                  df["_RACE"].isin([3,4,5,6,7])], [3, 1, 2, 4], default=np.nan)
    else:
        out["race4"] = np.nan  # 2022 extract lacks _RACE (named _RACEG21 in source)
    out["educ4"] = df["_EDUCAG"].where(df["_EDUCAG"].isin([1,2,3,4]))  # 1 <HS 2 HS 3 some 4 grad
    out["metro"] = np.where(df["_METSTAT"] == 1, 1, np.where(df["_METSTAT"] == 2, 0, np.nan))
    out["cell"] = np.where(df["CELLFON5"] == 1, 1, np.where(df["CELLFON5"] == 2, 0, np.nan)) if "CELLFON5" in df else np.nan
    if year == 2023:
        gate, sym, act = df["COVIDPO1"], df["COVIDSM1"], df["COVIDACT"]
        out["gate"] = np.where(gate == 1, 1, np.where(gate == 2, 0, np.nan))
        # current LC: gate yes + currently symptoms; gate no -> 0; DK either -> NaN
        out["current"] = np.where((gate == 1) & (sym == 1), 1,
                            np.where((gate == 2) | ((gate == 1) & (sym == 2)), 0, np.nan))
        out["everlc"] = np.nan
        # COVIDACT: 1 a lot, 2 a little, 3 not at all -> recode to NHIS 1 not,2 little,3 lot
        out["act"] = act.map({1: 3, 2: 2, 3: 1})
    else:
        gate, sym = df["COVIDPOS"], df["COVIDSMP"]
        out["gate"] = np.where(gate == 1, 1, np.where(gate == 2, 0, np.nan))
        out["everlc"] = np.where((gate == 1) & (sym == 1), 1,
                            np.where((gate == 2) | ((gate == 1) & (sym == 2)), 0, np.nan))
        out["current"] = np.nan; out["act"] = np.nan
    def yn(s, yes=(1,), no=(2,)): return np.where(s.isin(yes), 1, np.where(s.isin(no), 0, np.nan))
    out["diabetes"] = yn(df["DIABETE4"], (1,), (2, 3, 4)) if "DIABETE4" in df else np.nan
    out["asthma_ever"] = yn(df["ASTHMA3"]) if "ASTHMA3" in df else np.nan
    out["depress_ever"] = yn(df["ADDEPEV3"]) if "ADDEPEV3" in df else np.nan
    out["copd_ever"] = yn(df["CHCCOPD3"]) if "CHCCOPD3" in df else np.nan
    out["arth_ever"] = yn(df["HAVARTH4"]) if "HAVARTH4" in df else np.nan
    out["fairpoor"] = np.where(df["GENHLTH"].isin([4, 5]), 1, np.where(df["GENHLTH"].isin([1, 2, 3]), 0, np.nan))
    out["obese"] = np.where(df["_BMI5CAT"] == 4, 1, np.where(df["_BMI5CAT"].isin([1, 2, 3]), 0, np.nan)) if "_BMI5CAT" in df else np.nan
    out["survey"] = "BRFSS"; out["year"] = year
    out["_stc"] = pd.factorize(out["strata"])[0]
    out["_psc"] = pd.factorize(list(zip(out["strata"].tolist(), out["psu"].tolist())))[0]
    return out

def agegrp(a):
    return np.select([a < 30, a < 40, a < 50, a < 60, a < 70], [1, 2, 3, 4, 5], default=6)

def headline(df, label):
    r = {}
    one = np.ones(len(df))
    valid = df["current"].notna().to_numpy(float) if df["current"].notna().any() else df["everlc"].notna().to_numpy(float)
    r["n_total"] = int(len(df))
    r["gate_pct"] = pct(ratio_est(df, df["gate"].fillna(0), df["gate"].notna().to_numpy(float)))
    if df["everlc"].notna().any():
        r["everlc_pct"] = pct(ratio_est(df, df["everlc"].fillna(0), df["everlc"].notna().to_numpy(float)))
        r["everlc_given_gate_pct"] = pct(ratio_est(df, df["everlc"].fillna(0),
            ((df["gate"] == 1) & df["everlc"].notna()).to_numpy(float)))
    if df["current"].notna().any():
        r["current_pct"] = pct(ratio_est(df, df["current"].fillna(0), df["current"].notna().to_numpy(float)))
        r["current_given_gate_pct"] = pct(ratio_est(df, df["current"].fillna(0),
            ((df["gate"] == 1) & df["current"].notna()).to_numpy(float)))
        if df["everlc"].notna().any():
            r["current_given_everlc_pct"] = pct(ratio_est(df, df["current"].fillna(0),
                ((df["everlc"] == 1) & df["current"].notna()).to_numpy(float)))
        cur = (df["current"] == 1)
        for code, nm in [(3, "act_alot"), (2, "act_alittle"), (1, "act_notatall")]:
            r[nm + "_given_current_pct"] = pct(ratio_est(df, (df["act"] == code).astype(float),
                (cur & df["act"].notna()).to_numpy(float)))
            r[nm + "_uncond_pct"] = pct(ratio_est(df, ((df["current"] == 1) & (df["act"] == code)).astype(float),
                df["current"].notna().to_numpy(float)))
        r["anylimit_given_current_pct"] = pct(ratio_est(df, df["act"].isin([2, 3]).astype(float),
            (cur & df["act"].notna()).to_numpy(float)))
    # all-adult denominator (missing/DK = non-case; MMWR-style denominator)
    r["gate_alldenom_pct"] = pct(ratio_est(df, df["gate"].fillna(0), one))
    if df["everlc"].notna().any():
        r["everlc_alldenom_pct"] = pct(ratio_est(df, df["everlc"].fillna(0), one))
    if df["current"].notna().any():
        r["current_alldenom_pct"] = pct(ratio_est(df, df["current"].fillna(0), one))
    # missingness
    r["gate_missing_n"] = int(df["gate"].isna().sum())
    r["outcome_missing_n"] = int((df["current"].isna() if df["current"].notna().any() else df["everlc"].isna()).sum())
    print(label, json.dumps(r)[:400], flush=True)
    return r

def subgroup(df, var, outcome="current"):
    out = {}
    for v in sorted(df[var].dropna().unique()):
        d = ((df[var] == v) & df[outcome].notna()).to_numpy(float)
        if d.sum() < 50: continue
        out[str(v)] = pct(ratio_est(df, df[outcome].fillna(0), d))
    return out

def standardize(df, std_weights, outcome="current"):
    """Direct standardization over agegrp6 x sex x race4 cells; std_weights dict cell->share.
    SE via linearization of sum_c s_c * R_c (cells treated with fixed standard)."""
    d = df[df[outcome].notna() & df["sex"].isin([1, 2]) & df["race4"].notna()].copy()
    d["cell"] = list(zip(agegrp(d["age"].to_numpy()), d["sex"].astype(int), d["race4"].astype(int)))
    est, lin_total = 0.0, np.zeros(len(df))
    idx = d.index.to_numpy(); pos = {ix: i for i, ix in enumerate(df.index)}
    for cell, s in std_weights.items():
        sub = d[d["cell"] == cell]
        if len(sub) == 0 or s == 0: continue
        wv = sub["w"].to_numpy(); y = sub[outcome].to_numpy(float)
        R = np.sum(wv * y) / np.sum(wv); est += s * R
        lin = s * wv * (y - R) / np.sum(wv)
        for ix, lv in zip(sub.index, lin): lin_total[pos[ix]] += lv
    st_code = df["_stc"].to_numpy() if "_stc" in df else pd.factorize(df["strata"].to_numpy())[0]
    ps_key = df["_psc"].to_numpy() if "_psc" in df else pd.factorize(list(zip(df["strata"].tolist(), df["psu"].tolist())))[0]
    psu_tot = np.bincount(ps_key, weights=lin_total)
    psu_st = np.zeros(len(psu_tot), dtype=int); psu_st[ps_key] = st_code
    n_st = np.bincount(psu_st).astype(float)
    sum_st = np.bincount(psu_st, weights=psu_tot)
    ss_st = np.bincount(psu_st, weights=psu_tot ** 2)
    var = np.nansum(np.where(n_st > 1, n_st / (n_st - 1) * (ss_st - sum_st ** 2 / np.maximum(n_st, 1)), 0.0))
    se = math.sqrt(max(var, 0.0))
    return dict(est=round(est*100, 3), se=round(se*100, 3),
                lo=round((est-1.96*se)*100, 3), hi=round((est+1.96*se)*100, 3))

def cell_shares(df):
    d = df[df["sex"].isin([1, 2]) & df["race4"].notna()].copy()
    d["cell"] = list(zip(agegrp(d["age"].to_numpy()), d["sex"].astype(int), d["race4"].astype(int)))
    g = d.groupby("cell")["w"].sum(); g = g / g.sum()
    return {k: float(v) for k, v in g.items()}

def main():
    R = {}
    nh23, br23 = load_nhis(2023), load_brfss(2023)
    # BRFSS headline as published includes territories; also 48+DC only (excl 66,72,78; KY/PA absent)
    br23_us = br23[br23["state"] <= 56].copy()
    R["nhis2023"] = headline(nh23, "NHIS23")
    R["brfss2023_all_jurisdictions"] = headline(br23, "BRFSS23-all")
    R["brfss2023_48states_DC"] = headline(br23_us, "BRFSS23-US")
    R["brfss2023_states_present"] = sorted(int(s) for s in br23["state"].dropna().unique())
    # subgroups (current, 2023)
    for nm, df in [("nhis", nh23), ("brfss", br23_us)]:
        df2 = df.copy(); df2["agegrp"] = agegrp(df2["age"].to_numpy())
        R[f"subgroups_{nm}2023"] = {v: subgroup(df2, v) for v in ["agegrp", "sex", "race4", "educ4", "region"]}
        R[f"month_{nm}2023"] = subgroup(df2, "month")
    R["brfss2023_cell_vs_landline"] = subgroup(br23_us, "cell")
    R["nhis2023_proxy"] = subgroup(nh23, "proxy")
    # standardization both ways + pooled standard
    s_nh, s_br = cell_shares(nh23), cell_shares(br23_us)
    cells = set(s_nh) | set(s_br)
    s_pool = {c: (s_nh.get(c, 0) + s_br.get(c, 0)) / 2 for c in cells}
    R["standardized_current2023"] = {
        "nhis_to_nhis_pop": standardize(nh23, s_nh), "brfss_to_nhis_pop": standardize(br23_us, s_nh),
        "nhis_to_brfss_pop": standardize(nh23, s_br), "brfss_to_brfss_pop": standardize(br23_us, s_br),
        "nhis_to_pooled": standardize(nh23, s_pool), "brfss_to_pooled": standardize(br23_us, s_pool)}
    for d in (nh23, br23_us): d["current_all"] = d["current"].fillna(0)
    R["standardized_current2023_alldenom"] = {
        "nhis_to_nhis_pop": standardize(nh23, s_nh, outcome="current_all"),
        "brfss_to_nhis_pop": standardize(br23_us, s_nh, outcome="current_all"),
        "nhis_to_pooled": standardize(nh23, s_pool, outcome="current_all"),
        "brfss_to_pooled": standardize(br23_us, s_pool, outcome="current_all")}
    # age-sex only standardization (MMWR-style cells 18-44/45-64/65+ x sex), to NHIS pop
    def agesex_shares(df):
        d = df[df["sex"].isin([1, 2])].copy()
        d["ag3"] = np.select([d.age < 45, d.age < 65], [1, 2], default=3)
        d["cell"] = list(zip(d["ag3"], d["sex"].astype(int), [1]*len(d)))
        g = d.groupby("cell")["w"].sum(); return {k: float(v) for k, v in (g/g.sum()).items()}
    # reuse standardize by forcing race4=1 copies
    nh_c, br_c = nh23.copy(), br23_us.copy()
    for d in (nh_c, br_c):
        d["race4"] = 1; d["age"] = np.where(d.age < 45, 25, np.where(d.age < 65, 55, 75))
    s_as = agesex_shares(nh23)
    # map ag3 cells to agegrp codes used in standardize: 25->1,55->4,75->6
    s_as2 = {({1:1,2:4,3:6}[k[0]], k[1], 1): v for k, v in s_as.items()}
    R["standardized_agesex_to_nhis"] = {"nhis": standardize(nh_c, s_as2), "brfss": standardize(br_c, s_as2)}
    # placebo conditions 2023
    R["placebo2023"] = {}
    for cond in ["diabetes", "asthma_ever", "depress_ever", "copd_ever", "arth_ever", "fairpoor", "obese"]:
        e_n = ratio_est(nh23, nh23[cond].fillna(0), nh23[cond].notna().to_numpy(float))
        e_b = ratio_est(br23_us, br23_us[cond].fillna(0), br23_us[cond].notna().to_numpy(float))
        R["placebo2023"][cond] = {"nhis": pct(e_n), "brfss": pct(e_b),
                                  "ratio_brfss_nhis": round(e_b["est"]/e_n["est"], 3) if e_n["est"] else None}
    # DK/missing bounds for current 2023: all missing = yes / all = no (weighted, crude)
    R["missing_bounds"] = {}
    for nm, df in [("nhis", nh23), ("brfss_us", br23_us)]:
        w = df["w"].to_numpy(); cur = df["current"].to_numpy(float)
        R["missing_bounds"][nm] = {
            "all_missing_no_pct": round(100*np.nansum(w*np.nan_to_num(cur))/np.sum(w), 3),
            "all_missing_yes_pct": round(100*(np.nansum(w*np.nan_to_num(cur)) + np.sum(w[np.isnan(cur)]))/np.sum(w), 3),
            "missing_wshare_pct": round(100*np.sum(w[np.isnan(cur)])/np.sum(w), 3)}
    # 2022 ever comparison
    try:
        nh22, br22 = load_nhis(2022), load_brfss(2022)
        br22_us = br22[br22["state"] <= 56].copy()
        R["nhis2022"] = headline(nh22, "NHIS22")
        R["brfss2022_48plusDC_ever"] = headline(br22_us, "BRFSS22-US")
        R["brfss2022_all_ever"] = headline(br22, "BRFSS22-all")
        # age-sex standardization only (2022 BRFSS extract lacks race)
        nh22c, br22c = nh22.copy(), br22_us.copy()
        for d in (nh22c, br22c):
            d["race4"] = 1; d["age"] = np.where(d.age < 45, 25, np.where(d.age < 65, 55, 75))
            d["everlc_all"] = d["everlc"].fillna(0)
        s22 = agesex_shares(nh22)
        s22 = {({1:1,2:4,3:6}[k[0]], k[1], 1): v for k, v in s22.items()}
        R["standardized_ever2022_agesex_to_nhis22pop"] = {
            "nhis_valid": standardize(nh22c, s22, outcome="everlc"),
            "brfss_valid": standardize(br22c, s22, outcome="everlc"),
            "nhis_alldenom": standardize(nh22c, s22, outcome="everlc_all"),
            "brfss_alldenom": standardize(br22c, s22, outcome="everlc_all")}
        R["placebo2022_gate"] = {"nhis_gate": R["nhis2022"]["gate_pct"], "brfss_gate": R["brfss2022_48plusDC_ever"]["gate_pct"]}
    except Exception as e:
        R["y2022_error"] = repr(e)
    with open(os.path.join(RES, "results.json"), "w") as f: json.dump(R, f, indent=1, default=str)
    print(json.dumps(R, indent=1, default=str)[:6000])

if __name__ == "__main__":
    main()
