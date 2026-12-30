"""Bariatric payer-template discordance census (Preliminary).

Primary: NHANES Aug 2021-Aug 2023, adults >=18 with measured BMI, WTMEC2YR,
Taylor-linearized design CIs (SDMVSTRA/SDMVPSU, df = #PSU - #strata).
Sensitivity: pooled 2017-Mar 2020 pre-pandemic + 2021-23 (weights rescaled
3.2/5.2 and 2/5.2; strata made cycle-unique) for small cells only;
OSA proxy exists only in the pre-pandemic cycle (2021-23 SLQ asked sleep
times only); MASLD proxy = FibroScan CAP (LUX) in both cycles.

Rules: ASMBS 2022 recommend = BMI>=35 any, or 30-34.9 + type 2 diabetes;
consider = 30-34.9 + metabolic comorbidity (non-diabetes). Payer template:
Medicare = CMS NCD 100.1 (BMI>=35 + comorbidity; failed medical treatment
unobserved, so template-eligible is an upper bound and discordant a lower
bound for Medicare); Medicaid/CHIP/state, commercial, other gov/military =
NIH 1991 template (BMI>=40, or 35-39.9 + comorbidity) -- a modal template,
not each plan's actual rule. Uninsured and unknown-payer have no template
and are reported separately, never in the insured headline.

Usage: python3 code/analysis.py <scratch_data_dir>
Writes aggregate CSV/JSON only into ../results/ (no participant-level data).
"""
import json, os, sys
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "..", "results")
SCRATCH = sys.argv[1]
PAYERS = ["medicare", "medicaid_chip_state", "commercial",
          "other_gov_military", "uninsured", "unknown"]
INSURED = PAYERS[:4]


def load_cycle(prefix):
    """prefix 'L' (2021-23, files X_L) or 'P' (2017-Mar2020, files P_X)."""
    def fname(base):
        return f"{base}_L.xpt" if prefix == "L" else f"P_{base}.xpt"
    df = pd.read_sas(os.path.join(SCRATCH, fname("DEMO")))
    for base in "BMX DIQ BPQ GHB BPXO TCHOL HDL HIQ SLQ MCQ LUX".split():
        d = pd.read_sas(os.path.join(SCRATCH, fname(base)))
        d = d[[c for c in d.columns if c == "SEQN" or c not in df.columns]]
        df = df.merge(d, on="SEQN", how="left")
    df["cycle"] = prefix
    df["weight"] = df["WTMEC2YR"] if prefix == "L" else df["WTMECPRP"]
    df = df[(df.RIDAGEYR >= 18) & df.BMXBMI.notna()
            & df.weight.notna() & (df.weight > 0)].copy()
    return df


def derive(df):
    medicare = (df.HIQ032B == 2) | (df.HIQ032C == 3)
    medicaid = (df.HIQ032D == 4) | (df.HIQ032E == 5) | (df.HIQ032H == 8)
    private = df.HIQ032A == 1
    othergov = pd.Series(False, index=df.index)
    for col, code in [("HIQ032F", 6), ("HIQ032I", 9), ("HIQ032J", 10)]:
        if col in df:
            othergov = othergov | (df[col] == code)
    unins = df.HIQ011 == 2
    p = np.full(len(df), "unknown", dtype=object)
    p[unins.values] = "uninsured"
    p[othergov.values] = "other_gov_military"
    p[private.values] = "commercial"
    p[medicaid.values] = "medicaid_chip_state"
    p[medicare.values] = "medicare"
    df["payer"] = p

    sys_cols = [c for c in ["BPXOSY1", "BPXOSY2", "BPXOSY3"] if c in df]
    dia_cols = [c for c in ["BPXODI1", "BPXODI2", "BPXODI3"] if c in df]
    df["sys"] = df[sys_cols].mean(axis=1)
    df["dia"] = df[dia_cols].mean(axis=1)
    bp_med = (df.BPQ150 == 1) if "BPQ150" in df else (df.BPQ050A == 1)
    df["diab"] = (df.DIQ010 == 1) | (df.LBXGH >= 6.5)
    df["diab_dx"] = df.DIQ010 == 1
    df["htn_told"] = df.BPQ020 == 1
    df["htn_meas"] = (df.sys >= 130) | (df.dia >= 80) | bp_med
    df["prediab"] = (df.LBXGH >= 5.7) & (df.LBXGH < 6.5)
    df["chol_told"] = df.BPQ080 == 1
    df["dyslip"] = ((df.LBXTC >= 240)
                    | ((df.RIAGENDR == 1) & (df.LBDHDD < 40))
                    | ((df.RIAGENDR == 2) & (df.LBDHDD < 50))
                    | df.chol_told)
    # MASLD proxy: FibroScan controlled attenuation parameter (dB/m).
    df["cap"] = df["LUXCAPM"] if "LUXCAPM" in df else np.nan
    df["masld_cap248"] = df.cap >= 248
    df["masld_cap274"] = df.cap >= 274
    df["liver_told"] = (df.MCQ160L == 1) if "MCQ160L" in df else False
    # OSA: told sleep apnea (SLQ050) asked pre-pandemic only; 2021-23 SLQ
    # contains sleep/wake times only, so OSA is unobservable in cycle L.
    df["osa_told"] = (df.SLQ050 == 1) if "SLQ050" in df else False
    df["osa_asked"] = "SLQ050" in df.columns
    df["osa_symptom_freq"] = (df.SLQ040 == 3) if "SLQ040" in df else False

    df["com_narrow"] = df.diab
    df["com_medium"] = df.diab | df.htn_told
    df["com_broad"] = df.diab | df.htn_meas | df.prediab | df.dyslip
    # Diagnosed/documented plan-list style: what a payer can see in a chart.
    df["com_planlist_dx"] = (df.diab_dx | df.htn_told | df.chol_told
                             | df.liver_told | df.osa_told)
    df["com_medium_masld"] = df.com_medium | df.masld_cap248
    df["com_medium_masld274"] = df.com_medium | df.masld_cap274
    df["com_medium_osa_masld"] = df.com_medium | df.osa_told | df.masld_cap248
    df["com_broad_masld_osa"] = df.com_broad | df.osa_told | df.masld_cap248

    bmi = df.BMXBMI
    df["asmbs_recommend"] = (bmi >= 35) | ((bmi >= 30) & (bmi < 35) & df.diab)
    for dname in ["narrow", "medium", "broad", "planlist_dx", "medium_masld",
                  "medium_masld274", "medium_osa_masld", "broad_masld_osa"]:
        com = df["com_" + dname]
        df[f"nih_{dname}"] = (bmi >= 40) | ((bmi >= 35) & (bmi < 40) & com)
        df[f"cms_{dname}"] = (bmi >= 35) & com
        df[f"asmbs_consider_{dname}"] = ((bmi >= 30) & (bmi < 35)
                                         & com & ~df.diab)
        df[f"asmbs_any_{dname}"] = (df.asmbs_recommend
                                    | df[f"asmbs_consider_{dname}"])
        templ = np.zeros(len(df), dtype=bool)
        m = df.payer.values == "medicare"
        templ[m] = df[f"cms_{dname}"].values[m]
        for pay in ["medicaid_chip_state", "commercial", "other_gov_military"]:
            m = df.payer.values == pay
            templ[m] = df[f"nih_{dname}"].values[m]
        df[f"template_{dname}"] = templ
        df[f"discordant_{dname}"] = df[f"asmbs_any_{dname}"] & ~templ
        df[f"discordant_rec_{dname}"] = df.asmbs_recommend & ~templ
        df[f"discordant_consider_{dname}"] = (df[f"asmbs_consider_{dname}"]
                                              & ~templ)
    return df


class Design:
    def __init__(self, df, weight_col="weight"):
        self.W = df[weight_col].values.astype(float)
        self.strata = df["strata_id"].values
        self.psu = df["SDMVPSU"].values
        pairs = pd.DataFrame({"st": self.strata, "psu": self.psu}).drop_duplicates()
        self.df = int(len(pairs) - len(np.unique(self.strata)))
        self.tcrit = float(stats.t.ppf(0.975, self.df))

    def _var_total(self, z):
        s = pd.DataFrame({"st": self.strata, "psu": self.psu, "z": z})
        tot = s.groupby(["st", "psu"]).z.sum().reset_index()
        v = 0.0
        for _, g in tot.groupby("st"):
            n = len(g)
            if n > 1:
                v += n / (n - 1) * float(((g.z - g.z.mean()) ** 2).sum())
        return v

    def total(self, mask):
        mask = np.asarray(mask, dtype=bool)
        z = self.W * mask
        est, se = z.sum(), np.sqrt(self._var_total(z))
        return {"M": round(est / 1e6, 2), "se_M": round(se / 1e6, 2),
                "ci_lo_M": round((est - self.tcrit * se) / 1e6, 2),
                "ci_hi_M": round((est + self.tcrit * se) / 1e6, 2),
                "n": int(mask.sum())}

    def ratio(self, num, den):
        num = np.asarray(num, dtype=float)
        den = np.asarray(den, dtype=float)
        D = (self.W * den).sum()
        r = (self.W * num).sum() / D if D > 0 else np.nan
        z = self.W * (num - r * den) / D
        se = np.sqrt(self._var_total(z))
        return {"pct": round(100 * r, 1),
                "ci_lo_pct": round(100 * (r - self.tcrit * se), 1),
                "ci_hi_pct": round(100 * (r + self.tcrit * se), 1),
                "n_num": int(num.sum()), "n_den": int(den.sum())}


def group_mask(df, group):
    if group == "insured_known_payer":
        return df.payer.isin(INSURED).values
    if group == "ALL":
        return np.ones(len(df), dtype=bool)
    return (df.payer == group).values


def payer_rows(df, des, dname, groups):
    rows = []
    for g in groups:
        m = group_mask(df, g)
        col = lambda c: df[c].values & m
        row = {"comorbidity_def": dname, "group": g}
        for label, c in [("pop", None), ("asmbs_recommend", "asmbs_recommend"),
                         ("asmbs_consider", f"asmbs_consider_{dname}"),
                         ("asmbs_any", f"asmbs_any_{dname}"),
                         ("template_eligible", f"template_{dname}"),
                         ("discordant_total", f"discordant_{dname}"),
                         ("discordant_recommend_tier", f"discordant_rec_{dname}"),
                         ("discordant_consider_tier", f"discordant_consider_{dname}")]:
            t = des.total(m if c is None else col(c))
            row[label + "_M"] = t["M"]
            row[label + "_ci_lo_M"] = t["ci_lo_M"]
            row[label + "_ci_hi_M"] = t["ci_hi_M"]
            row[label + "_n"] = t["n"]
        r = des.ratio(col(f"discordant_{dname}"), col(f"asmbs_any_{dname}"))
        row["discordant_share_of_asmbs_any_pct"] = r["pct"]
        row["discordant_share_ci_lo_pct"] = r["ci_lo_pct"]
        row["discordant_share_ci_hi_pct"] = r["ci_hi_pct"]
        rows.append(row)
    return rows


def main():
    os.makedirs(RESULTS, exist_ok=True)
    dfL = derive(load_cycle("L"))
    dfL["strata_id"] = "L_" + dfL.SDMVSTRA.astype(str)
    desL = Design(dfL)
    groups = ["insured_known_payer"] + PAYERS + ["ALL"]

    # 1) Headline: medium definition, tier-specific, insured-only.
    headline = pd.DataFrame(payer_rows(dfL, desL, "medium", groups))
    headline.to_csv(os.path.join(RESULTS, "headline_medium_tiered.csv"), index=False)

    # 2) Crossed definitions incl. OSA/MASLD/plan-list bounds.
    rows = []
    for dname in ["narrow", "medium", "broad", "planlist_dx", "medium_masld",
                  "medium_masld274", "medium_osa_masld", "broad_masld_osa"]:
        rows += payer_rows(dfL, desL, dname, groups)
    crossed = pd.DataFrame(rows)
    crossed.to_csv(os.path.join(RESULTS, "payer_x_definition.csv"), index=False)

    # 3) Plan-mix weighting sensitivity (scenario arithmetic on medium def).
    # Commercial: share s in ASMBS-adopted plans (discordant -> 0 for them),
    # share b with no bariatric benefit at all (discordant -> all ASMBS-any).
    # Medicaid/state: share a in ASMBS-like-threshold states (discordant -> 0).
    med = headline.set_index("group")
    com_disc = med.loc["commercial", "discordant_total_M"]
    com_rec = med.loc["commercial", "discordant_recommend_tier_M"]
    com_any = med.loc["commercial", "asmbs_any_M"]
    com_rec_any = med.loc["commercial", "asmbs_recommend_M"]
    mcaid_disc = med.loc["medicaid_chip_state", "discordant_total_M"]
    mcaid_rec = med.loc["medicaid_chip_state", "discordant_recommend_tier_M"]
    ins_disc = med.loc["insured_known_payer", "discordant_total_M"]
    ins_rec = med.loc["insured_known_payer", "discordant_recommend_tier_M"]
    pm = []
    for s in [0.0, 0.10, 0.25, 0.50, 1.00]:
        for b in [0.0, 0.10, 0.25]:
            if s + b > 1:
                continue
            eff_disc = (1 - s - b) * com_disc + b * com_any
            eff_rec = (1 - s - b) * com_rec + b * com_rec_any
            pm.append({"scenario": "commercial_plan_mix",
                       "asmbs_adopted_share": s, "no_benefit_share": b,
                       "commercial_discordant_M": round(eff_disc, 2),
                       "insured_discordant_M": round(ins_disc - com_disc + eff_disc, 2),
                       "insured_recommend_tier_discordant_M":
                           round(ins_rec - com_rec + eff_rec, 2)})
    for a in [0.0, 0.10, 0.25, 0.50, 1.00]:
        pm.append({"scenario": "medicaid_asmbs_like_states",
                   "asmbs_adopted_share": a, "no_benefit_share": 0.0,
                   "commercial_discordant_M": round(com_disc, 2),
                   "insured_discordant_M": round(ins_disc - a * mcaid_disc, 2),
                   "insured_recommend_tier_discordant_M":
                       round(ins_rec - a * mcaid_rec, 2)})
    # Extreme bound: commercial + Medicaid discordant both zeroed entirely.
    pm.append({"scenario": "extreme_commercial_and_medicaid_zeroed",
               "asmbs_adopted_share": 1.0, "no_benefit_share": 0.0,
               "commercial_discordant_M": 0.0,
               "insured_discordant_M": round(ins_disc - com_disc - mcaid_disc, 2),
               "insured_recommend_tier_discordant_M":
                   round(ins_rec - com_rec - mcaid_rec, 2)})
    pd.DataFrame(pm).to_csv(os.path.join(RESULTS, "planmix_sensitivity.csv"),
                            index=False)

    # 4) Pooled cycles for small cells + OSA-inclusive bound (pre-pandemic
    #    cycle asked SLQ050; pooled era-mixed, sensitivity only).
    dfP = derive(load_cycle("P"))
    dfP["strata_id"] = "P_" + dfP.SDMVSTRA.astype(str)
    dfL2, dfP2 = dfL.copy(), dfP.copy()
    dfL2["pool_weight"] = dfL2.weight * (2.0 / 5.2)
    dfP2["pool_weight"] = dfP2.weight * (3.2 / 5.2)
    common = [c for c in dfL2.columns if c in dfP2.columns]
    pool = pd.concat([dfL2[common], dfP2[common]], ignore_index=True)
    desPool = Design(pool, "pool_weight")
    desP = Design(dfP.assign(strata_id="P_" + dfP.SDMVSTRA.astype(str)))

    cells = []
    def cell(label, df_, des, mask):
        m = np.asarray(mask, dtype=bool)
        cells.append({"cell": label,
                      **{f"pop_{k}": v for k, v in des.total(m).items()},
                      **{f"asmbs_any_medium_{k}": v for k, v in
                         des.total(df_.asmbs_any_medium.values & m).items()},
                      **{f"discordant_medium_{k}": v for k, v in
                         des.total(df_.discordant_medium.values & m).items()},
                      **{f"discordant_share_{k}": v for k, v in
                         des.ratio(df_.discordant_medium.values & m,
                                   df_.asmbs_any_medium.values & m).items()}})
    cell("pooled_insured_known_payer", pool, desPool,
         pool.payer.isin(INSURED).values)
    cell("pooled_medicare", pool, desPool, (pool.payer == "medicare").values)
    cell("pooled_nonmedicare_age65plus", pool, desPool,
         ((pool.payer != "medicare") & (pool.RIDAGEYR >= 65)).values)
    cell("pooled_medicare_under65", pool, desPool,
         ((pool.payer == "medicare") & (pool.RIDAGEYR < 65)).values)
    cell("pooled_other_gov_military", pool, desPool,
         (pool.payer == "other_gov_military").values)
    asian = (pool.RIDRETH3 == 6).values
    bmi = pool.BMXBMI.values
    for pay in PAYERS:
        m = asian & (pool.payer == pay).values
        t = desPool.total(m & (bmi >= 27.5) & (bmi < 35))
        cells.append({"cell": f"pooled_asian_bmi27.5_34.9_{pay}",
                      **{f"pop_{k}": v for k, v in desPool.total(m).items()},
                      **{f"discordant_medium_{k}": v for k, v in t.items()}})
    pd.DataFrame(cells).to_csv(os.path.join(RESULTS, "pooled_small_cells.csv"),
                               index=False)

    # OSA/MASLD bound in the cycle that asked OSA (2017-Mar 2020).
    osa_rows = []
    for dname in ["medium", "medium_masld", "medium_osa_masld",
                  "planlist_dx", "broad_masld_osa"]:
        osa_rows += payer_rows(dfP, desP, dname,
                               ["insured_known_payer", "medicare",
                                "medicaid_chip_state", "commercial"])
    pd.DataFrame(osa_rows).to_csv(
        os.path.join(RESULTS, "osa_masld_bound_2017_2020.csv"), index=False)

    meta = {
        "primary_cycle": "NHANES Aug 2021-Aug 2023",
        "n_adults_measured_bmi": int(len(dfL)),
        "pop_M": round(float(dfL.weight.sum()) / 1e6, 1),
        "design_df": desL.df, "tcrit": round(desL.tcrit, 3),
        "osa_asked_2021_2023": bool(dfL.osa_asked.iloc[0]),
        "cap_nonmissing_n": int(dfL.cap.notna().sum()),
        "cap_nonmissing_share_of_adults_pct":
            round(100 * float(dfL.weight[dfL.cap.notna()].sum()
                              / dfL.weight.sum()), 1),
        "pooled_cycles": "2017-Mar 2020 pre-pandemic (WTMECPRP x3.2/5.2) + "
                         "2021-23 (WTMEC2YR x2/5.2), strata cycle-unique",
        "pooled_n": int(len(pool)), "pooled_design_df": desPool.df,
        "prepandemic_n": int(len(dfP)), "prepandemic_design_df": desP.df,
        "headline_medium_insured_discordant_M":
            float(med.loc["insured_known_payer", "discordant_total_M"]),
        "headline_medium_insured_recommend_tier_M":
            float(med.loc["insured_known_payer", "discordant_recommend_tier_M"]),
        "headline_medium_insured_consider_tier_M":
            float(med.loc["insured_known_payer", "discordant_consider_tier_M"]),
        "medicare_discordant_M": float(med.loc["medicare", "discordant_total_M"]),
        "medicare_template_eligible_M":
            float(med.loc["medicare", "template_eligible_M"]),
        "uninsured_discordant_M": float(med.loc["uninsured", "discordant_total_M"]),
        "unknown_payer_discordant_M": float(med.loc["unknown", "discordant_total_M"]),
        "python_packages": {"pandas": pd.__version__, "numpy": np.__version__},
    }
    with open(os.path.join(RESULTS, "meta.json"), "w") as fh:
        json.dump(meta, fh, indent=1)
    print(json.dumps(meta, indent=1))
    print(headline[["group", "pop_M", "asmbs_any_M", "template_eligible_M",
                    "discordant_total_M", "discordant_recommend_tier_M",
                    "discordant_consider_tier_M",
                    "discordant_share_of_asmbs_any_pct"]].to_string(index=False))


if __name__ == "__main__":
    main()
