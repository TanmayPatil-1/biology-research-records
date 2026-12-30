#!/usr/bin/env python3
"""ADA Obesity Association 2026 central-adiposity gate: WHtR vs waist circumference.

Downloads fresh public NHANES XPT files from CDC/NCHS (never redistributed here),
pools 2017-March 2020 (pre-pandemic, P_ files) with August 2021-August 2023
(L files), and computes design-based (Taylor-linearized) estimates.

Population: adults >=20, nonpregnant, with BMI, waist circumference, height.
Gate (Rec 3.3a/3.3b): non-Asian obesity if BMI>=30, or BMI>=25 and
(WHtR>=0.5 or WC>=88cm women / >=102cm men); Asian (RIDRETH3==6) thresholds
27.5 / 23 / WC>=80 women / >=90 men. The "deciding band" is BMI in
[25,30) non-Asian, [23,27.5) Asian, where central adiposity decides.

Pooled weights follow NCHS combining guidance proportional to period length:
2017-Mar2020 = 3.2 years, Aug2021-Aug2023 = 2.0 years, total 5.2 years.
Strata/PSU made cycle-unique. Variance: Taylor linearization of ratio
estimates; 95% CIs on the logit scale for proportions, t critical value with
df = #PSUs - #strata.
"""
import json, os, sys, tempfile, urllib.request
import numpy as np, pandas as pd

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.environ.get("NHANES_SCRATCH") or tempfile.mkdtemp(prefix="nhanes-whtr-")
os.makedirs(SCRATCH, exist_ok=True)

CYCLES = {
    "P": dict(label="2017-Mar2020", years=3.2, weight="WTMECPRP",
              url="https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_{f}.xpt"),
    "L": dict(label="Aug2021-Aug2023", years=2.0, weight="WTMEC2YR",
              url="https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/{f}_L.xpt"),
}
FILES = ["DEMO", "BMX", "GHB", "BPXO"]

def fetch(cyc, f):
    path = os.path.join(SCRATCH, f"{cyc}_{f}.xpt")
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        url = CYCLES[cyc]["url"].format(f=f)
        print(f"downloading {url}")
        urllib.request.urlretrieve(url, path)
    return pd.read_sas(path)

def load_cycle(cyc):
    d = fetch(cyc, "DEMO")
    for f in FILES[1:]:
        d = d.merge(fetch(cyc, f), on="SEQN", how="left", suffixes=("", "_y"))
    d["cycle"] = cyc
    d["w_raw"] = d[CYCLES[cyc]["weight"]]
    d["strata"] = cyc + "_" + d["SDMVSTRA"].astype(str)
    d["psu"] = d["strata"] + "_" + d["SDMVPSU"].astype(str)
    return d

def prepare(d):
    d = d[(d.RIDAGEYR >= 20) & (d.RIDEXPRG != 1)].copy()
    d = d.dropna(subset=["BMXBMI", "BMXWAIST", "BMXHT", "w_raw"])
    d = d[d.w_raw > 0]
    d["asian"] = (d.RIDRETH3 == 6).astype(float)
    d["male"] = (d.RIAGENDR == 1).astype(float)
    d["whtr"] = d.BMXWAIST / d.BMXHT
    lo = np.where(d.asian == 1, 23, 25); hi = np.where(d.asian == 1, 27.5, 30)
    wc_thr = np.where(d.asian == 1, np.where(d.RIAGENDR == 2, 80, 90),
                      np.where(d.RIAGENDR == 2, 88, 102))
    d["band"] = ((d.BMXBMI >= lo) & (d.BMXBMI < hi)).astype(float)
    d["bmi_obese"] = (d.BMXBMI >= hi).astype(float)
    d["whtr_pos"] = (d.whtr >= 0.5).astype(float)
    d["wc_pos"] = (d.BMXWAIST >= wc_thr).astype(float)
    d["either_pos"] = np.maximum(d.whtr_pos, d.wc_pos)
    d["both_pos"] = d.whtr_pos * d.wc_pos
    d["whtr_only"] = d.whtr_pos * (1 - d.wc_pos)
    d["wc_only"] = (1 - d.whtr_pos) * d.wc_pos
    d["neither_pos"] = (1 - d.whtr_pos) * (1 - d.wc_pos)
    d["ada_obese"] = np.maximum(d.bmi_obese, d.band * d.either_pos)
    d["reclassified"] = d.band * d.either_pos
    d["diff_whtr_wc"] = d.whtr_pos - d.wc_pos
    sbp = d[["BPXOSY1", "BPXOSY2", "BPXOSY3"]].mean(axis=1)
    dbp = d[["BPXODI1", "BPXODI2", "BPXODI3"]].mean(axis=1)
    d["htn_meas"] = np.where(sbp.notna() & dbp.notna(),
                             ((sbp >= 130) | (dbp >= 80)).astype(float), np.nan)
    d["a1c57"] = np.where(d.LBXGH.notna(), (d.LBXGH >= 5.7).astype(float), np.nan)
    d["age"] = d.RIDAGEYR.astype(float)
    return d

def taylor(d, y, domain=None, wcol="w"):
    """Design-based mean of y within domain (default all rows), Taylor SE."""
    m = np.ones(len(d), bool) if domain is None else np.asarray(domain, bool)
    m &= d[y].notna().values
    sub = d[m]
    if len(sub) == 0:
        return dict(n=0, est=np.nan, se=np.nan, lo=np.nan, hi=np.nan, df=0)
    w = sub[wcol].values; yv = sub[y].values.astype(float)
    W = w.sum(); est = (w * yv).sum() / W
    # linearized values over the FULL design (zeros outside domain)
    z = pd.Series(0.0, index=d.index)
    z.loc[sub.index] = w * (yv - est) / W
    tmp = pd.DataFrame({"strata": d.strata.values, "psu": d.psu.values, "z": z.values})
    psu_tot = tmp.groupby(["strata", "psu"], observed=True)["z"].sum().reset_index()
    var, n_psu, n_strata = 0.0, 0, 0
    for _, g in psu_tot.groupby("strata", observed=True):
        n = len(g); n_psu += n; n_strata += 1
        if n > 1:
            var += n / (n - 1) * ((g.z - g.z.mean()) ** 2).sum()
    se = float(np.sqrt(var)); df = int(n_psu - n_strata)
    z = 1.959963984540054
    # Cornish-Fisher expansion for t_{0.975,df} (accurate to ~1e-4 for df>=10;
    # avoids a scipy dependency). df here is >= 15 by design.
    tcrit = (z + (z**3 + z) / (4 * df) + (5 * z**5 + 16 * z**3 + 3 * z) / (96 * df**2)
             if df > 0 else z)
    if 0 < est < 1:  # logit-scale CI for proportions
        lo_l = np.log(est / (1 - est)) - tcrit * se / (est * (1 - est))
        hi_l = np.log(est / (1 - est)) + tcrit * se / (est * (1 - est))
        lo, hi = 1 / (1 + np.exp(-lo_l)), 1 / (1 + np.exp(-hi_l))
    else:
        lo, hi = est - tcrit * se, est + tcrit * se
    return dict(n=int(len(sub)), est=float(est), se=se, lo=float(lo), hi=float(hi), df=df)

def pct(r):
    return {k: (round(100 * r[k], 2) if k in ("est", "lo", "hi", "se") else r[k])
            for k in ("n", "est", "se", "lo", "hi", "df")}

def main():
    frames = {}
    for cyc in CYCLES:
        d = prepare(load_cycle(cyc))
        d["w"] = d.w_raw  # single-cycle weight
        frames[cyc] = d
        print(cyc, CYCLES[cyc]["label"], "analytic n =", len(d))
    pooled = pd.concat(frames.values(), ignore_index=True)
    total_years = sum(c["years"] for c in CYCLES.values())
    pooled["w"] = [r.w_raw * CYCLES[r.cycle]["years"] / total_years
                   for r in pooled.itertuples()]
    print("pooled analytic n =", len(pooled))

    out = {"cohort": {c: int(len(frames[c])) for c in frames},
           "cohort_pooled": int(len(pooled))}

    # Table 1: prevalence by cycle and pooled
    rows = []
    for name, d in [("2017-Mar2020", frames["P"]), ("Aug2021-Aug2023", frames["L"]),
                    ("Pooled", pooled)]:
        r = {"period": name, "n": len(d)}
        for var in ["bmi_obese", "ada_obese", "reclassified", "band"]:
            e = pct(taylor(d, var)); r[var] = e
        rows.append(r)
    out["table1_prevalence"] = rows

    # Table 2: deciding-band discordance, pooled, overall/by sex/by Asian status
    band = pooled.band.values == 1
    rows = []
    for name, dom in [("All in band", band),
                      ("Men", band & (pooled.male.values == 1)),
                      ("Women", band & (pooled.male.values == 0)),
                      ("Non-Asian", band & (pooled.asian.values == 0)),
                      ("Asian", band & (pooled.asian.values == 1))]:
        r = {"group": name, "n_band": int(dom.sum())}
        for var in ["whtr_pos", "wc_pos", "either_pos", "both_pos",
                    "whtr_only", "wc_only", "neither_pos", "diff_whtr_wc"]:
            r[var] = pct(taylor(pooled, var, dom))
        rows.append(r)
    out["table2_band_discordance_pooled"] = rows

    # Table 2b: same, single cycle Aug2021-Aug2023 (continuity with screening run)
    d = frames["L"]; bandL = d.band.values == 1
    rows = []
    for name, dom in [("All in band", bandL),
                      ("Men", bandL & (d.male.values == 1)),
                      ("Women", bandL & (d.male.values == 0))]:
        r = {"group": name, "n_band": int(dom.sum())}
        for var in ["whtr_pos", "wc_pos", "whtr_only", "wc_only"]:
            r[var] = pct(taylor(d, var, dom))
        rows.append(r)
    out["table2b_band_discordance_2021_2023"] = rows

    # Table 3: metabolic burden by band subgroup + BMI-obese comparator (pooled)
    groups = {
        "Band, neither positive": band & (pooled.neither_pos.values == 1),
        "Band, WHtR-only": band & (pooled.whtr_only.values == 1),
        "Band, waist-only": band & (pooled.wc_only.values == 1),
        "Band, both positive": band & (pooled.both_pos.values == 1),
        "BMI-obese (above band)": pooled.bmi_obese.values == 1,
    }
    rows = []
    for name, dom in groups.items():
        r = {"group": name, "n": int(dom.sum())}
        age = taylor(pooled, "age", dom)
        r["mean_age"] = {k: (round(age[k], 2) if k in ("est", "lo", "hi", "se") else age[k])
                         for k in ("n", "est", "se", "lo", "hi", "df")}
        r["htn_meas_130_80"] = pct(taylor(pooled, "htn_meas", dom))
        r["a1c_ge_5_7"] = pct(taylor(pooled, "a1c57", dom))
        rows.append(r)
    out["table3_metabolic_pooled"] = rows

    # Table 4: age-stratified metabolic burden within band (pooled)
    rows = []
    for alo, ahi, lab in [(20, 39, "20-39"), (40, 59, "40-59"), (60, 200, "60+")]:
        aged = band & (pooled.age.values >= alo) & (pooled.age.values <= ahi)
        for gname, gvar in [("neither", "neither_pos"), ("WHtR-only", "whtr_only"),
                            ("both", "both_pos")]:
            dom = aged & (pooled[gvar].values == 1)
            r = {"age_group": lab, "group": gname, "n": int(dom.sum()),
                 "share_of_band_age_group": pct(taylor(pooled, gvar, aged)),
                 "htn_meas_130_80": pct(taylor(pooled, "htn_meas", dom)),
                 "a1c_ge_5_7": pct(taylor(pooled, "a1c57", dom))}
            rows.append(r)
    out["table4_age_stratified_pooled"] = rows

    os.makedirs(os.path.join(PKG, "results"), exist_ok=True)
    with open(os.path.join(PKG, "results", "results.json"), "w") as fh:
        json.dump(out, fh, indent=2)

    # Flat CSVs (aggregate only)
    def flat(rows, fname, idcols):
        recs = []
        for r in rows:
            base = {k: r[k] for k in idcols}
            for k, v in r.items():
                if isinstance(v, dict):
                    recs.append({**base, "measure": k, **v})
        pd.DataFrame(recs).to_csv(os.path.join(PKG, "results", fname), index=False)
    flat(out["table1_prevalence"], "table1_prevalence.csv", ["period", "n"])
    flat(out["table2_band_discordance_pooled"], "table2_band_discordance_pooled.csv",
         ["group", "n_band"])
    flat(out["table2b_band_discordance_2021_2023"],
         "table2b_band_discordance_2021_2023.csv", ["group", "n_band"])
    flat(out["table3_metabolic_pooled"], "table3_metabolic_pooled.csv", ["group", "n"])
    flat(out["table4_age_stratified_pooled"], "table4_age_stratified_pooled.csv",
         ["age_group", "group", "n"])
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
