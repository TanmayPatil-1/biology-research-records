#!/usr/bin/env python3
"""Assigned supplement labels NHANES: design-based deepen.
Taylor linearization, strata SDMVSTRA, PSU SDMVPSU, domain estimation.
Weights: WTINT2YR 2011-2018 (household DSQ), WTDRD1 Aug2021-Aug2023 (telephone DSQ),
per NCHS whitepaper Mar 2025. Aggregates only output.
"""
import pandas as pd, numpy as np, json, os, math, sys
try:
    from scipy import stats
    def tcrit(df): return float(stats.t.ppf(0.975, df))
except Exception:
    def tcrit(df): return 1.96

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def find(name):
    for d in [os.path.join(HERE, "data")]:
        p = os.path.join(d, name + ".xpt")
        if os.path.exists(p) and os.path.getsize(p) > 10000:
            return p
    return None
def load(name):
    p = find(name)
    if p is None: raise FileNotFoundError(name)
    return pd.read_sas(p)

def ratio(df, y, x, w="WT"):
    """R=sum(wy)/sum(wx); linearized SE; df=#PSU-#strata in df (full design frame)."""
    y = np.asarray(y, dtype=float); x = np.asarray(x, dtype=float); wv = df[w].values.astype(float)
    ok = np.isfinite(y) & np.isfinite(x) & np.isfinite(wv) & (wv > 0)
    # keep design frame rows for PSU/strata counts; zero-weight rows contribute 0
    den = np.sum(wv[ok] * x[ok]); num = np.sum(wv[ok] * y[ok])
    R = num / den if den else np.nan
    z = np.where(ok, wv * (y - R * x) / den, 0.0)
    tmp = pd.DataFrame({"s": df.SDMVSTRA.values, "p": df.SDMVPSU.values, "z": z})
    psu = tmp.groupby(["s", "p"]).z.sum().reset_index()
    var = 0.0
    for s, g in psu.groupby("s"):
        n = len(g)
        if n > 1: var += n / (n - 1) * np.sum((g.z - g.z.mean()) ** 2)
    se = math.sqrt(var); dfree = len(psu) - psu.s.nunique(); tc = tcrit(dfree)
    return dict(est=float(R), se=float(se), lo=float(R - tc * se), hi=float(R + tc * se),
                df=int(dfree), n=int(ok.sum()), den_w=float(den))
def pct(r): return {k: (round(100 * v, 2) if k in ("est", "se", "lo", "hi") else v) for k, v in r.items()}

CYCLES = [("2011-12", "DSQIDS_G", "DEMO_G", "WTINT2YR"),
          ("2013-14", "DSQIDS_H", "DEMO_H", "WTINT2YR"),
          ("2015-16", "DSQIDS_I", "DEMO_I", "WTINT2YR"),
          ("2017-18", "DSQIDS_J", "DEMO_J", "WTINT2YR"),
          ("2021-23", "DSQIDS_L", "DEMO_L", None)]  # WTDRD1 in DSQIDS_L

out = {"cycles": {}, "notes": []}
frames = {}
EXPECTED_REPORTS = {"2011-12": 8269, "2013-14": 9117, "2015-16": 9559,
                    "2017-18": 9984, "2021-23": 11375}
for lab, qf, df_, wcol in CYCLES:
    q = load(qf); demo = load(df_)  # fail loud on missing/partial files
    assert len(q) == EXPECTED_REPORTS[lab], \
        f"{lab} {qf}: {len(q)} reports, expected {EXPECTED_REPORTS[lab]} (partial download?)" 
    dcols = ["SEQN", "RIDAGEYR", "RIAGENDR", "SDMVPSU", "SDMVSTRA", "WTINT2YR"]
    d = q.merge(demo[dcols], on="SEQN", how="left")
    d["WT"] = d["WTDRD1"] if wcol is None else d[wcol]
    d["assigned"] = d.DSDMTCH.isin([4, 5, 6]).astype(float)
    d["default"] = (d.DSDMTCH == 5).astype(float)
    frames[lab] = d
    c = {"reports": int(len(d)), "persons": int(d.SEQN.nunique()),
         "wt_le0_reports": int((d.WT <= 0).sum()), "wt_missing": int(d.WT.isna().sum()),
         "match_counts": {str(k): int(v) for k, v in d.DSDMTCH.value_counts(dropna=False).items()},
         "antacid_flag_counts": {str(k): int(v) for k, v in d.DSDANTA.value_counts(dropna=False).items()} if "DSDANTA" in d else {}}
    # report-level shares (domain = all reports; design frame = reports, PSU-aggregated)
    for name, y in [("exact", d.DSDMTCH == 1), ("probable", d.DSDMTCH == 2), ("generic", d.DSDMTCH == 3),
                    ("reasonable", d.DSDMTCH == 4), ("default", d.DSDMTCH == 5), ("nomatch", d.DSDMTCH == 6),
                    ("assigned456", d.assigned == 1), ("assigned45", d.DSDMTCH.isin([4, 5]))]:
        c["report_" + name] = pct(ratio(d, y.astype(float), np.ones(len(d))))
    # user-level: person frame from reports (users of supp/antacid as in DSQIDS)
    g = d.groupby("SEQN").agg(age=("RIDAGEYR", "first"), sex=("RIAGENDR", "first"), WT=("WT", "first"),
        SDMVPSU=("SDMVPSU", "first"), SDMVSTRA=("SDMVSTRA", "first"),
        any_assigned=("assigned", "max"), any_default=("default", "max"), nrep=("assigned", "size")).reset_index()
    frames[lab + "_persons"] = g
    for glab, dom in [("users", np.ones(len(g))), ("users60", (g.age >= 60).astype(float)),
                      ("users20", (g.age >= 20).astype(float))]:
        c[glab + "_any_assigned"] = pct(ratio(g, g.any_assigned * dom, dom))
        c[glab + "_any_default"] = pct(ratio(g, g.any_default * dom, dom))
        c[glab + "_n"] = int(dom.sum())
    out["cycles"][lab] = c
    print(lab, "assigned report", c["report_assigned456"], "user", c["users_any_assigned"])

# ---- 2021-23 deep dive ----
d = frames["2021-23"]; g = frames["2021-23_persons"]
deep = {}
# age/sex strata: user any-assigned + report assigned share
for lab, dom_g, dom_d in [
    ("age0-19", (g.age < 20), (d.RIDAGEYR < 20)), ("age20-39", (g.age >= 20) & (g.age < 40), (d.RIDAGEYR >= 20) & (d.RIDAGEYR < 40)),
    ("age40-59", (g.age >= 40) & (g.age < 60), (d.RIDAGEYR >= 40) & (d.RIDAGEYR < 60)),
    ("age60-79", (g.age >= 60) & (g.age < 80), (d.RIDAGEYR >= 60) & (d.RIDAGEYR < 80)),
    ("age80+", (g.age >= 80), (d.RIDAGEYR >= 80)),
    ("male", g.sex == 1, d.RIAGENDR == 1), ("female", g.sex == 2, d.RIAGENDR == 2),
    ("male60+", (g.sex == 1) & (g.age >= 60), (d.RIAGENDR == 1) & (d.RIDAGEYR >= 60)),
    ("female60+", (g.sex == 2) & (g.age >= 60), (d.RIAGENDR == 2) & (d.RIDAGEYR >= 60))]:
    dg = dom_g.astype(float).values; dd = dom_d.astype(float).values
    deep[lab] = {"user_any_assigned": pct(ratio(g, g.any_assigned.values * dg, dg)), "users_n": int(dg.sum()),
                 "report_assigned": pct(ratio(d, d.assigned.values * dd, dd)), "reports_n": int(dd.sum())}
out["strata_2021_23"] = deep

# nutrient shares: (a) amount on days taken (prior method) (b) mean-daily = amt*days/30
NUTS = {"DSQISELE": "selenium_mcg", "DSQIIRON": "iron_mg", "DSQIFDFE": "folate_DFE_mcg",
        "DSQIIODI": "iodine_mcg", "DSQIZINC": "zinc_mg", "DSQIVC": "vitC_mg", "DSQIMAGN": "magnesium_mg",
        "DSQICALC": "calcium_mg", "DSQIVD": "vitD_mcg", "DSQIVB12": "B12_mcg", "DSQIVB6": "B6_mg", "DSQICOPP": "copper_mg"}
nut_out = {}
d = d[d.DSDANTA != 2].copy()  # supplement-only primary denominator
d["days"] = d.DSD103.where(d.DSD103.between(0, 30)); d["freq"] = d["days"] / 30.0
out["days_missing_codes"] = {str(k): int(v) for k, v in d.DSD103.value_counts(dropna=False).items() if k>30 or k!=k}
for col, lab in NUTS.items():
    amt = d[col].fillna(0).values; asg = d.assigned.values; dft = d.default.values
    md = amt * d["freq"].values  # NaN if days missing/refused/dont-know -> excluded from ratio
    nut_out[lab] = {
        "reports_with_amt_gt0": int((amt > 0).sum()), "missing_days_among_gt0": int(((amt > 0) & d.days.isna()).sum()),
        "share_assigned_perdaytaken": pct(ratio(d, amt * asg, amt)),
        "share_default_perdaytaken": pct(ratio(d, amt * dft, amt)),
        "share_assigned_meandaily": pct(ratio(d, md * asg, md)),
        "share_default_meandaily": pct(ratio(d, md * dft, md)),
        "share_generic_meandaily": pct(ratio(d, md * (d.DSDMTCH == 3).values, md)),
        "share_exact_meandaily": pct(ratio(d, md * (d.DSDMTCH == 1).values, md)),
    }
    print(lab, nut_out[lab]["share_assigned_meandaily"], "perday", nut_out[lab]["share_assigned_perdaytaken"]["est"])
out["nutrient_shares_2021_23"] = nut_out

# person-level mean-daily supplement intake, adults 20+ users & all adults; drop-assigned sensitivity
# frame: DEMO_L persons with WTDRD1 from DSQTOT_L (users+nonusers), DSD010 supplement use
tot = load("DSQTOT_L"); demo = load("DEMO_L")
pf = demo[["SEQN", "RIDAGEYR", "RIAGENDR", "SDMVPSU", "SDMVSTRA"]].merge(
    tot[["SEQN", "WTDRD1", "DSD010", "DSDCOUNT"]], on="SEQN", how="left")
pf["WT"] = pf.WTDRD1
# per-person sums by assigned status
agg = {}
for col, lab in NUTS.items():
    md = (d[col].fillna(0) * d["freq"])  # NaN if days unknown
    tmp = pd.DataFrame({"SEQN": d.SEQN, "all": md, "asg": md * d.assigned, "drop": md * (1 - d.assigned),
                        "perday_all": d[col].fillna(0), "perday_drop": d[col].fillna(0) * (1 - d.assigned)})
    incomp = d[(d[col].fillna(0)>0) & d.days.isna()].SEQN.unique()
    a = tmp.groupby("SEQN").sum(min_count=1)
    a.loc[a.index.isin(incomp), ["all","asg","drop"]] = np.nan
    agg[lab] = a.add_prefix(lab + "_")
for lab in agg: pf = pf.merge(agg[lab], on="SEQN", how="left")
for c in pf.columns:
    if any(c.startswith(l + "_") for l in NUTS.values()): pf[c] = pf[c].fillna(0)
# persons with amount>0 but unknown days are incomplete, not zero intake:
for col, lab in NUTS.items():
    incomp = d[(d[col].fillna(0) > 0) & d.days.isna()].SEQN.unique()
    pf.loc[pf.SEQN.isin(incomp), [lab + "_all", lab + "_asg", lab + "_drop"]] = np.nan
out["person_frame"] = {"n_demo": int(len(pf)), "n_wt_gt0": int((pf.WT > 0).sum()),
    "DSD010_counts_wtgt0": {str(k): int(v) for k, v in pf[pf.WT > 0].DSD010.value_counts(dropna=False).items()}}

UL = {"iron_mg": 45, "zinc_mg": 40, "selenium_mcg": 400, "iodine_mcg": 1100, "vitD_mcg": 100, "calcium_mg": None}  # calcium UL is age-specific, handled below
sens = {}
adult_user = ((pf.RIDAGEYR >= 20) & (pf.DSD010 == 1)).astype(float).values
adult_all = ((pf.RIDAGEYR >= 20) & pf.DSD010.isin([1, 2])).astype(float).values
for lab in ["iron_mg", "zinc_mg", "selenium_mcg", "folate_DFE_mcg", "iodine_mcg", "vitD_mcg", "calcium_mg"]:
    s = {}
    for domlab, dom in [("adult_users", adult_user), ("all_adults", adult_all)]:
        s[domlab] = {
            "mean_meandaily_all": ratio(pf, pf[lab + "_all"].values * dom, dom),
            "mean_meandaily_drop_assigned": ratio(pf, pf[lab + "_drop"].values * dom, dom),
            "mean_assigned_contrib": ratio(pf, pf[lab + "_asg"].values * dom, dom)}
        for k in s[domlab]:
            s[domlab][k] = {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in s[domlab][k].items()}
    if lab in UL:
        ul = UL[lab]
        if lab == "calcium_mg":  # UL 2,500 mg ages 19-50, 2,000 mg ages 51+
            ul = np.where(pf.RIDAGEYR.values >= 51, 2000.0, 2500.0)
        for kind, colall, coldrop in [("meandaily", lab + "_all", lab + "_drop"), ("perdaytaken", lab + "_perday_all", lab + "_perday_drop")]:
            s[f"supp_alone_gtUL_{kind}_adult_users"] = {
                "all": pct(ratio(pf, (pf[colall] > ul).astype(float).values * adult_user, adult_user)),
                "drop_assigned": pct(ratio(pf, (pf[coldrop] > ul).astype(float).values * adult_user, adult_user)),
                "reclassified_pp": pct(ratio(pf, ((pf[colall] > ul) & ~(pf[coldrop] > ul)).astype(float).values * adult_user, adult_user)),
                "n_gtUL_all": int(((pf[colall] > ul) & (adult_user == 1)).sum())}
    sens[lab] = s; print(lab, s["adult_users"]["mean_meandaily_all"]["est"], "->drop", s["adult_users"]["mean_meandaily_drop_assigned"]["est"])
out["sensitivity_drop_assigned"] = sens

# food+supplement single-day sensitivity (DR1TOT_L): total = day1 food + mean-daily supp
if find("DR1TOT_L"):
    dr = load("DR1TOT_L")
    print("DR1TOT cols iron/zinc/sele", [c for c in dr.columns if any(k in c for k in ["IRON", "ZINC", "SELE", "FDFE"])])
    pf2 = pf.merge(dr[["SEQN"] + [c for c in ["DR1TIRON", "DR1TZINC", "DR1TSELE"] if c in dr.columns]], on="SEQN", how="left")
    def ear_iron(row): return 6.0 if row.RIAGENDR == 1 or row.RIDAGEYR >= 51 else 8.1
    def ear_zinc(row): return 9.4 if row.RIAGENDR == 1 else 6.8
    food = {}
    for lab, fcol, ul, earfn in [("iron_mg", "DR1TIRON", 45, ear_iron), ("zinc_mg", "DR1TZINC", 40, ear_zinc),
                                 ("selenium_mcg", "DR1TSELE", 400, lambda r: 45.0)]:
        if fcol not in pf2: continue
        sub = pf2[pf2[fcol].notna()].copy()
        dom = ((sub.RIDAGEYR >= 20)).astype(float).values  # all adults with day1 recall
        ear = sub.apply(earfn, axis=1).values
        tot_all = sub[fcol].values + sub[lab + "_all"].values
        tot_drop = sub[fcol].values + sub[lab + "_drop"].values
        food[lab] = {"n_adults_day1": int(dom.sum()),
            "gtUL_all": pct(ratio(sub, (tot_all > ul).astype(float) * dom, dom)),
            "gtUL_drop": pct(ratio(sub, (tot_drop > ul).astype(float) * dom, dom)),
            "ltEAR_all": pct(ratio(sub, (tot_all < ear).astype(float) * dom, dom)),
            "ltEAR_drop": pct(ratio(sub, (tot_drop < ear).astype(float) * dom, dom)),
            "mean_total_all": ratio(sub, tot_all * dom, dom), "mean_total_drop": ratio(sub, tot_drop * dom, dom)}
        print("food+", lab, food[lab]["gtUL_all"], food[lab]["ltEAR_all"])
    out["food_plus_supp_day1_sensitivity_NOT_usual_intake"] = food

# bias probe: weighted mean amount per nutrient-containing report by match code; default concentration
bias = {}
for col, lab in [("DSQIIRON", "iron_mg"), ("DSQIZINC", "zinc_mg"), ("DSQISELE", "selenium_mcg"), ("DSQIFDFE", "folate_DFE_mcg")]:
    bias[lab] = {}
    for code, clab in [(1, "exact"), (3, "generic"), (4, "reasonable"), (5, "default")]:
        dom = ((d.DSDMTCH == code) & (d[col] > 0)).astype(float).values
        bias[lab][clab] = {"mean_amt_per_report": ratio(d, d[col].fillna(0).values * dom, dom),
                           "median_unweighted": float(d.loc[dom == 1, col].median()) if dom.sum() else None, "n": int(dom.sum())}
out["amount_by_match_code"] = bias
asg_reports = d[d.assigned == 1]
top = asg_reports.groupby(["DSDPID", "DSDSUPP"]).apply(lambda x: pd.Series(
    {"n": len(x), "w": x.WT[x.WT > 0].sum()})).sort_values("w", ascending=False)
out["assigned_concentration"] = {"n_assigned_reports": int(len(asg_reports)),
    "n_distinct_assigned_products": int(asg_reports.DSDPID.nunique()),
    "top10_share_weighted_pct": round(100 * top.w.head(10).sum() / top.w.sum(), 1),
    "top_products": [{"name": str(i[1])[:70], "n": int(r.n)} for i, r in top.head(10).iterrows()]}
# container seen by match (2021-23 DSD070; note telephone mode)
out["container_seen_2021_23"] = {str(k): {str(kk): int(vv) for kk, vv in v.items()}
    for k, v in d.groupby("DSDMTCH").DSD070.value_counts(dropna=False).groupby(level=0)}
if "2017-18" in frames:
    d17 = frames["2017-18"]
    out["container_seen_2017_18"] = {str(k): {str(kk): int(vv) for kk, vv in v.items()}
        for k, v in d17.groupby("DSDMTCH").DSD070.value_counts(dropna=False).groupby(level=0)}


# sensitivity: exclude antacid-section reports (DSDANTA==2), 2021-23
dall = frames["2021-23"]
supp_dom = (dall.DSDANTA != 2).astype(float).values
d = dall
out["sensitivity_excl_antacid_section"] = {
  "report_assigned": pct(ratio(d, d.assigned.values * supp_dom, supp_dom)),
  "reports_excluded": int((d.DSDANTA == 2).sum())}
gs = d[d.DSDANTA != 2].groupby("SEQN").agg(age=("RIDAGEYR","first"), WT=("WT","first"),
    SDMVPSU=("SDMVPSU","first"), SDMVSTRA=("SDMVSTRA","first"), any_assigned=("assigned","max")).reset_index()
out["sensitivity_excl_antacid_section"]["user_any_assigned"] = pct(ratio(gs, gs.any_assigned, np.ones(len(gs))))
dom60 = (gs.age >= 60).astype(float).values
out["sensitivity_excl_antacid_section"]["user60_any_assigned"] = pct(ratio(gs, gs.any_assigned.values*dom60, dom60))
out["sensitivity_excl_antacid_section"]["users_n"] = int(len(gs))
# definition split, supplement-only: nutrient-carrying 4-5 vs no-match 6; adult rate
gs2 = d[d.DSDANTA != 2].copy()
gs2["a45"] = gs2.DSDMTCH.isin([4, 5]).astype(float); gs2["a6"] = (gs2.DSDMTCH == 6).astype(float)
gp = gs2.groupby("SEQN").agg(age=("RIDAGEYR", "first"), WT=("WT", "first"),
    SDMVPSU=("SDMVPSU", "first"), SDMVSTRA=("SDMVSTRA", "first"),
    any45=("a45", "max"), any6=("a6", "max"), any456=("assigned", "max")).reset_index()
split = {}
for nm, col in [("user_any45", "any45"), ("user_any6", "any6")]:
    split[nm] = pct(ratio(gp, gp[col], np.ones(len(gp))))
    d60 = (gp.age >= 60).astype(float).values
    split[nm + "_60"] = pct(ratio(gp, gp[col].values * d60, d60))
for nm, mask in [("report_45", gs2.DSDMTCH.isin([4, 5])), ("report_6", gs2.DSDMTCH == 6)]:
    split[nm] = pct(ratio(gs2, mask.astype(float), np.ones(len(gs2))))
d20 = (gp.age >= 20).astype(float).values
split["user20_any456"] = pct(ratio(gp, gp.any456.values * d20, d20))
out["definition_split_supp_only"] = split

os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
json.dump(out, open(os.path.join(HERE, "results", "results.json"), "w"), indent=1, default=str)
print("WROTE results/results.json")
