#!/usr/bin/env python3
"""Arthritis-type code-swap reconciliation (NHANES MCQ190/191 -> MCQ195).

ONE weighted recompute producing BOTH estimands that C18 reported separately:
  (A) adult-population shares   (denominator: age>=20, MCQ160A in {1,2})  [W3]
  (B) conditional shares        (denominator: age>=20, MCQ160A == 1,
                                 incl. DK/refused; plus named-only and
                                 RA/OA-only variants)                      [W4]
plus unweighted codebook-count replication, naive single-code-map shares
under both era maps, Taylor-linearised SEs (SDMVSTRA/SDMVPSU, interview
weights), direct age standardisation (3-band and 5-band, standard =
2017-Mar2020 pre-pandemic weighted band shares), adjacent-cycle contrasts,
and DK-absorption accounting / allocation bounds.

Aggregates only: prints/writes aggregate rows; no microdata is printed or
retained. Downloads go to a temp dir and are deleted on exit. If
--cache-dir is given (repeatable), pre-existing local .xpt files are read
in place instead of downloading (used 2026-12-30 because CDC-domain shell
egress hung/trickled; cache counts verified against CDC codebooks).

Usage:
  python3 reproduce.py --out aggregates.csv \
      [--cache-dir DIR ...] [--timeout 120]
Requires pandas, numpy.
"""
import argparse, os, sys, tempfile, urllib.request, warnings
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd

# cycle: (years, start_year_for_url, mcq_file, demo_file, type_var, weight_var)
CYCLES = {
    "E": ("2007-08", 2007, "MCQ_E", "DEMO_E", "MCQ190", "WTINT2YR"),
    "F": ("2009-10", 2009, "MCQ_F", "DEMO_F", "MCQ191", "WTINT2YR"),
    "G": ("2011-12", 2011, "MCQ_G", "DEMO_G", "MCQ195", "WTINT2YR"),
    "H": ("2013-14", 2013, "MCQ_H", "DEMO_H", "MCQ195", "WTINT2YR"),
    "I": ("2015-16", 2015, "MCQ_I", "DEMO_I", "MCQ195", "WTINT2YR"),
    "J": ("2017-18", 2017, "MCQ_J", "DEMO_J", "MCQ195", "WTINT2YR"),
    "P": ("2017-Mar2020", 2017, "P_MCQ", "P_DEMO", "MCQ195", "WTINTPRP"),
    "L": ("2021-23", 2021, "MCQ_L", "DEMO_L", "MCQ195", "WTINT2YR"),
}
ORDER = list(CYCLES)
# harmonised label -> code, per era. E has no psoriatic category (code 3=Other).
def code_map(cyc):
    if cyc == "E":
        return {"RA": 1, "OA": 2, "PsA": None, "Other": 3, "Refused": 7, "DK": 9}
    if cyc == "F":
        return {"RA": 1, "OA": 2, "PsA": 3, "Other": 4, "Refused": 7, "DK": 9}
    return {"OA": 1, "RA": 2, "PsA": 3, "Other": 4, "Refused": 7, "DK": 9}

BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yr}/DataFiles/{f}.xpt"

def fetch(fname, yr, cache_dirs, tmp, timeout):
    for d in cache_dirs:
        p = os.path.join(d, fname + ".xpt")
        if os.path.exists(p):
            return p, "cache:" + d
    p = os.path.join(tmp, fname + ".xpt")
    req = urllib.request.Request(BASE.format(yr=yr, f=fname),
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r, open(p, "wb") as fh:
        fh.write(r.read())
    return p, "downloaded"

def load_cycle(cyc, cache_dirs, tmp, timeout):
    years, yr, mf, df_, tvar, wt = CYCLES[cyc]
    mp, msrc = fetch(mf, yr, cache_dirs, tmp, timeout)
    dp, dsrc = fetch(df_, yr, cache_dirs, tmp, timeout)
    m = pd.read_sas(mp, format="xport")
    d = pd.read_sas(dp, format="xport")
    keep = ["SEQN", "RIDAGEYR", "SDMVSTRA", "SDMVPSU", wt]
    df = d[keep].merge(m[["SEQN", "MCQ160A", tvar]], on="SEQN", how="left")
    df = df.rename(columns={wt: "w", tvar: "type"})
    df["cycle"] = cyc
    print(f"# {cyc} {years}: MCQ {msrc} DEMO {dsrc} rows={len(df)}",
          file=sys.stderr)
    return df

# ---- Taylor linearisation for domain ratios -------------------------------
def psu_var(z, strata, psu):
    """Variance of total of linearised values z under stratified PSU design."""
    s = pd.DataFrame({"z": z, "h": strata, "j": psu})
    tot = s.groupby(["h", "j"])["z"].sum().reset_index()
    var = 0.0
    for _, g in tot.groupby("h"):
        n = len(g)
        if n > 1:
            var += n / (n - 1) * ((g["z"] - g["z"].mean()) ** 2).sum()
        # singleton stratum: contributes 0 (none expected in NHANES public design)
    return var

def ratio_est(df, domain, y):
    """Weighted domain ratio + Taylor SE. domain, y: boolean arrays."""
    w = df["w"].fillna(0).to_numpy(float)
    d = domain.astype(float); yv = y.astype(float)
    W = (w * d).sum()
    if W <= 0:
        return np.nan, np.nan
    R = (w * d * yv).sum() / W
    z = w * d * (yv - R) / W
    se = np.sqrt(psu_var(z, df["SDMVSTRA"].to_numpy(), df["SDMVPSU"].to_numpy()))
    return R, se

def ageadj_est(df, domain, y, bands, std):
    """Direct standardisation: sum_b std_b * R_b, Taylor SE (std fixed)."""
    w = df["w"].fillna(0).to_numpy(float)
    age = df["RIDAGEYR"].to_numpy(float)
    z = np.zeros(len(df)); R = 0.0
    for (lo, hi), s in zip(bands, std):
        d = (domain & (age >= lo) & (age < hi)).astype(float)
        yv = y.astype(float)
        W = (w * d).sum()
        if W <= 0:
            return np.nan, np.nan
        Rb = (w * d * yv).sum() / W
        R += s * Rb
        z += s * w * d * (yv - Rb) / W
    se = np.sqrt(psu_var(z, df["SDMVSTRA"].to_numpy(), df["SDMVPSU"].to_numpy()))
    return R, se

BANDS3 = [(20, 40), (40, 60), (60, 1000)]
BANDS5 = [(20, 40), (40, 50), (50, 60), (60, 70), (70, 1000)]
BAND_LBL = ["20-39", "40-59", "60+", "40-49", "50-59", "60-69", "70+"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="aggregates.csv")
    ap.add_argument("--cache-dir", action="append", default=[])
    ap.add_argument("--timeout", type=int, default=120)
    a = ap.parse_args()

    rows = []
    def add(section, cyc, denom, measure, est, se, n_den, n_num, note=""):
        rows.append(dict(section=section, cycle=cyc,
                         years=CYCLES[cyc][0] if cyc in CYCLES else cyc,
                         denominator=denom, measure=measure,
                         estimate_pct=round(100 * est, 4) if est == est else "",
                         se_pp=round(100 * se, 4) if se == se else "",
                         n_denominator=n_den, n_numerator=n_num, note=note))

    with tempfile.TemporaryDirectory() as tmp:  # downloads deleted on exit
        data = {c: load_cycle(c, a.cache_dir, tmp, a.timeout) for c in ORDER}

    # standard population: P-cycle weighted age-band shares, pop denominator
    p = data["P"]
    pop_p = (p["RIDAGEYR"] >= 20) & p["MCQ160A"].isin([1, 2])
    std = {}
    for name, bands in [("3", BANDS3), ("5", BANDS5)]:
        tot = p.loc[pop_p, "w"].sum()
        std[name] = [p.loc[pop_p & (p["RIDAGEYR"] >= lo) & (p["RIDAGEYR"] < hi),
                           "w"].sum() / tot for lo, hi in bands]
        print(f"# std{name} (P 2017-Mar2020): "
              + "/".join(f"{s:.4f}" for s in std[name]), file=sys.stderr)

    store = {}  # (section, cycle, measure) -> (est, se) for contrasts
    for cyc in ORDER:
        df = data[cyc]; cm = code_map(cyc)
        adult = (df["RIDAGEYR"] >= 20).to_numpy()
        arth_yes = (df["MCQ160A"] == 1).to_numpy()
        pop = adult & df["MCQ160A"].isin([1, 2]).to_numpy()
        cond = adult & arth_yes                       # incl DK/refused
        named = cond & df["type"].isin([1, 2, 3, 4]).to_numpy()
        raoa = cond & df["type"].isin([1, 2]).to_numpy()
        denoms = {"pop_adults20_MCQ160A_1or2": pop,
                  "cond_arthritis_inclDKref": cond,
                  "cond_named_exclDKref": named,
                  "cond_RAOA_only": raoa}
        # measure -> numerator indicator (within any denominator)
        meas = {}
        for lab, code in cm.items():
            meas[f"harmonised_{lab}"] = (df["type"] == code).to_numpy() \
                if code is not None else None
        meas["naive_RA_earlymap_code1"] = (df["type"] == 1).to_numpy()
        meas["naive_OA_earlymap_code2"] = (df["type"] == 2).to_numpy()
        meas["naive_OA_latemap_code1"] = (df["type"] == 1).to_numpy()
        meas["naive_RA_latemap_code2"] = (df["type"] == 2).to_numpy()
        meas["arthritis_any"] = arth_yes

        for dname, d in denoms.items():
            section = {"pop_adults20_MCQ160A_1or2": "pop_crude",
                       "cond_arthritis_inclDKref": "cond_inclDK",
                       "cond_named_exclDKref": "cond_named",
                       "cond_RAOA_only": "cond_RAOAonly"}[dname]
            for mname, y in meas.items():
                if dname != "pop_adults20_MCQ160A_1or2" and mname == "arthritis_any":
                    continue
                if y is None:
                    add(section, cyc, dname, mname, np.nan, np.nan,
                        int(d.sum()), "", "no such response category this cycle")
                    continue
                est, se = ratio_est(df, d, y)
                add(section, cyc, dname, mname, est, se,
                    int(d.sum()), int((d & y).sum()))
                store[(section, cyc, mname)] = (est, se)
        # age-adjusted population shares (3- and 5-band)
        for nm, bands in [("3", BANDS3), ("5", BANDS5)]:
            for mname, y in meas.items():
                if y is None:
                    continue
                est, se = ageadj_est(df, pop, y, bands, std[nm])
                add(f"pop_ageadj{nm}", cyc, "pop_adults20_MCQ160A_1or2",
                    mname, est, se, int(pop.sum()), int((pop & y).sum()),
                    f"direct std P-cycle {nm}-band")
                store[(f"pop_ageadj{nm}", cyc, mname)] = (est, se)
        # age-band-specific population shares (DK-flow falsification)
        age = df["RIDAGEYR"].to_numpy(float)
        for (lo, hi), lbl in zip(BANDS3, BAND_LBL[:3]):
            d = pop & (age >= lo) & (age < hi)
            for mname in ["harmonised_OA", "harmonised_RA", "harmonised_DK",
                          "harmonised_Other", "arthritis_any"]:
                y = meas[mname]
                est, se = ratio_est(df, d, y)
                add("pop_ageband", cyc, f"pop_age{lbl}", mname, est, se,
                    int(d.sum()), int((d & y).sum()))
                store[("pop_ageband_" + lbl, cyc, mname)] = (est, se)
        # unweighted codebook replication (W4): shares of arthritis respondents
        for mname, y in meas.items():
            if y is None or mname == "arthritis_any":
                continue
            est = (cond & y).sum() / cond.sum()
            add("unweighted_cond_inclDK", cyc, "cond_arthritis_inclDKref_unwtd",
                mname, est, np.nan, int(cond.sum()), int((cond & y).sum()),
                "unweighted; codebook-count replication")
            store[("unweighted_cond_inclDK", cyc, mname)] = (est, np.nan)
        # DK-allocation bounds for OA (and RA pro-rata), crude + ageadj3 pop
        named_share_oa = store[("cond_named", cyc, "harmonised_OA")][0]
        for alpha_lbl, alpha in [("0", 0.0), ("0.25", 0.25), ("0.5", 0.5),
                                 ("prorata_named", named_share_oa), ("1", 1.0)]:
            for sec in ["pop_crude", "pop_ageadj3"]:
                oa = store[(sec, cyc, "harmonised_OA")][0]
                dk = store[(sec, cyc, "harmonised_DK")][0]
                add("dk_allocation_OA", cyc, sec, f"OA_plus_{alpha_lbl}_of_DK",
                    oa + alpha * dk, np.nan, int(pop.sum()), "",
                    "allocation bound/scenario, not an estimate")
                store[("dk_allocation_OA_" + sec, cyc,
                       f"OA_plus_{alpha_lbl}_of_DK")] = (oa + alpha * dk, np.nan)

    # adjacent-cycle contrasts (independent cycles: SE = sqrt(se1^2+se2^2);
    # P overlaps J by construction, so J->P and P->L are flagged, not tests)
    pairs = [("E", "F"), ("F", "G"), ("G", "H"), ("H", "I"), ("I", "J"),
             ("J", "L"), ("F", "L"), ("E", "L")]
    for c1, c2 in pairs:
        for sec in ["pop_crude", "pop_ageadj3", "pop_ageadj5", "cond_inclDK",
                    "cond_named", "cond_RAOAonly", "unweighted_cond_inclDK"]:
            for mname in ["harmonised_RA", "harmonised_OA", "harmonised_PsA",
                          "harmonised_Other", "harmonised_DK",
                          "harmonised_Refused", "naive_RA_earlymap_code1",
                          "naive_OA_latemap_code1", "arthritis_any"]:
                if sec in ("cond_named", "cond_RAOAonly") and \
                        mname in ("harmonised_DK", "harmonised_Refused"):
                    continue
                if sec == "cond_RAOAonly" and mname in \
                        ("harmonised_PsA", "harmonised_Other"):
                    continue
                k1, k2 = (sec, c1, mname), (sec, c2, mname)
                if k1 not in store or k2 not in store:
                    continue
                e1, s1 = store[k1]; e2, s2 = store[k2]
                se = np.sqrt(s1 ** 2 + s2 ** 2) if s1 == s1 and s2 == s2 else np.nan
                add(f"contrast_{sec}", f"{c1}->{c2}", sec, mname,
                    e2 - e1, se, "", "", "pp difference; independent cycles")
        # DK accounting identity on ageadj3 + crude pop shares
        for sec in ["pop_ageadj3", "pop_crude"]:
            parts = {}
            for mname in ["harmonised_RA", "harmonised_OA", "harmonised_PsA",
                          "harmonised_Other", "harmonised_DK",
                          "harmonised_Refused", "arthritis_any"]:
                k1, k2 = (sec, c1, mname), (sec, c2, mname)
                parts[mname] = (store[k2][0] - store[k1][0]) \
                    if k1 in store and k2 in store else np.nan
            cat_sum = np.nansum([v for k, v in parts.items()
                                 if k != "arthritis_any"])
            add("dk_accounting", f"{c1}->{c2}", sec, "sum_category_deltas",
                cat_sum, np.nan, "", "",
                "equals delta arthritis_any except E->* (PsA category absent in E, delta skipped)")
            add("dk_accounting", f"{c1}->{c2}", sec, "delta_arthritis_any",
                parts["arthritis_any"], np.nan, "", "", "")
            dk_oth = -(np.nan_to_num(parts["harmonised_DK"]) +
                       np.nan_to_num(parts["harmonised_Other"]))
            add("dk_accounting", f"{c1}->{c2}", sec,
                "DKplusOther_decline_pp", dk_oth, np.nan, "", "",
                "pp of pop share released by DK+Other (negative = grew)")
            if parts["harmonised_OA"] == parts["harmonised_OA"] and \
                    abs(parts["harmonised_OA"]) > 1e-9:
                add("dk_accounting", f"{c1}->{c2}", sec,
                    "DKplusOther_decline_over_OA_rise", dk_oth /
                    parts["harmonised_OA"], np.nan, "", "",
                    "percent: 100*(DK+Other decline)/(OA delta)")

    out = pd.DataFrame(rows)
    out.to_csv(a.out, index=False)
    print(f"# wrote {len(out)} aggregate rows to {a.out}", file=sys.stderr)
    # headline print (aggregates only)
    for cyc in ["F", "G"]:
        for sec, m in [("pop_crude", "naive_RA_earlymap_code1"),
                       ("pop_crude", "harmonised_RA"),
                       ("pop_ageadj3", "harmonised_OA"),
                       ("pop_ageadj3", "harmonised_DK"),
                       ("cond_inclDK", "naive_OA_latemap_code1"),
                       ("cond_inclDK", "harmonised_RA"),
                       ("unweighted_cond_inclDK", "naive_OA_latemap_code1")]:
            e, s = store[(sec, cyc, m)]
            print(f"{cyc} {sec} {m}: {100*e:.2f}% (SE {100*s:.2f})"
                  if s == s else f"{cyc} {sec} {m}: {100*e:.2f}% (unweighted)")

if __name__ == "__main__":
    main()
