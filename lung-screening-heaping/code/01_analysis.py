#!/usr/bin/env python3
"""Lung-screening eligibility heaping: independent rerun, modern-era primary.

Primary (modern era): NHANES 2013-18 (3 cycles) + BRFSS 2022.
Appendix (stability): NHANES pooled 1999-2018 (10 cycles) + era splits.
ACS leg: excess quit-heap at exactly 15y (NHANES 2013-18); ACS 2023 has no
quit-year criterion, so its eligibility is invariant to that heap. The
generic ACS-vs-USPSTF eligibility count is NOT estimated as a finding here
(scooped: Landy et al. 2024, Liu 2025, Manful 2026); shares only.

Pool (USPSTF recency pool): age 50-80, ever smoked >=100 cigarettes,
current smoker or quit <=15 years ago, constructible pack-years.
NHANES pack-years = intensity/20 x duration; intensity = current past-30-day
average (SMD090 1999-2002, SMD650 2003-18) or at-quit (SMD057);
duration = (age - quit-years) - start age (SMD030).
BRFSS pack-years = LCSNUMCG (average cig/day when smoked regularly)/20 x
(LCSLAST or age - LCSFIRST); quit-years = age - LCSLAST (derived, so quit
heaping is smoothed vs NHANES direct report -- do not pool quit heap).
Design-based Taylor-linearized ratio SEs throughout. Aggregates only out.
"""
import csv, json, os, sys
import numpy as np
import pandas as pd

SCRATCH = os.environ.get("OPENBIOLOGY_SCRATCH") or sys.exit("run via reproduce.sh")
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROWS, META = [], {"row_counts": {}}

def add(block, estimand, est):
    ROWS.append({"block": block, "estimand": estimand, **est})

def _var(strata, psu, e):
    t = pd.DataFrame({"s": strata, "p": psu, "e": e})
    psu_sums = t.groupby(["s", "p"]).e.sum().reset_index()
    var = 0.0
    for _, g in psu_sums.groupby("s"):
        n = len(g)
        if n > 1:
            var += n / (n - 1) * float(((g.e - g.e.mean()) ** 2).sum())
    return var

def ratio(df, num, den):
    """Weighted ratio (percent) with Taylor SE; num/den boolean Series."""
    y, x, wt = num.astype(float).values, den.astype(float).values, df.wt.values
    r = (wt * y).sum() / (wt * x).sum()
    e = wt * (y - r * x) / (wt * x).sum()
    se = np.sqrt(_var(df.strata.values, df.psu.values, e))
    return {"pct": round(100 * r, 2), "ci_lo": round(100 * (r - 1.96 * se), 2),
            "ci_hi": round(100 * (r + 1.96 * se), 2),
            "n_den": int((x > 0).sum()), "n_num": int((y > 0).sum())}

def lincomb_ratio(df, coefs, den):
    """Ratio of a weighted linear combination of indicators to a denominator."""
    y = sum(c * s.astype(float) for c, s in coefs).values
    x, wt = den.astype(float).values, df.wt.values
    r = (wt * y).sum() / (wt * x).sum()
    e = wt * (y - r * x) / (wt * x).sum()
    se = np.sqrt(_var(df.strata.values, df.psu.values, e))
    return {"pct": round(100 * r, 2), "ci_lo": round(100 * (r - 1.96 * se), 2),
            "ci_hi": round(100 * (r + 1.96 * se), 2),
            "n_den": int((x > 0).sum()), "n_num": ""}

def block(df, label):
    one = pd.Series(True, index=df.index)
    add(label, "n_pool", {"pct": "", "ci_lo": "", "ci_hi": "", "n_den": len(df), "n_num": ""})
    add(label, "eligible_ge20py", ratio(df, df.py >= 20, one))
    add(label, "fragile_15_25py", ratio(df, df.py.between(15, 25), one))
    add(label, "fragile_17p5_22p5py", ratio(df, df.py.between(17.5, 22.5), one))
    for d in (5, -5, 2, -2):
        py2 = (df.intensity + d).clip(lower=1) / 20 * df.duration
        add(label, f"flip_{d:+d}cig", ratio(df, (py2 >= 20) != (df.py >= 20), one))
    flip = ((((df.intensity + 5) / 20 * df.duration >= 20) != (df.py >= 20)) |
            (((df.intensity - 5).clip(lower=1) / 20 * df.duration >= 20) != (df.py >= 20)))
    add(label, "flip_either_pm5cig", ratio(df, flip, one))
    for v in (5, 9, 10, 11, 15, 19, 20, 21, 25, 30, 40):
        add(label, f"intensity_eq{v}", ratio(df, df.intensity == v, one))
    add(label, "intensity_mult5", ratio(df, df.intensity % 5 == 0, one))
    add(label, "intensity_mult10", ratio(df, df.intensity % 10 == 0, one))
    elig = df[df.py >= 20]
    add(label, "exact15_share_of_eligible",
        ratio(elig, elig.former & (elig.quityrs == 15), pd.Series(True, index=elig.index)))
    add(label, "py_exact20", ratio(df, df.py == 20, one))

def quit_block(df, label):
    one = pd.Series(True, index=df.index)
    add(label, "n_pool", {"pct": "", "ci_lo": "", "ci_hi": "", "n_den": len(df), "n_num": ""})
    for y in (5, 10, 13, 14, 15, 16, 17, 20, 25, 30):
        add(label, f"quit_eq{y}y", ratio(df, df.quityrs == y, one))

# ---------------- NHANES ----------------
CYCLES = [("1999-00", ""), ("2001-02", "_B"), ("2003-04", "_C"), ("2005-06", "_D"),
          ("2007-08", "_E"), ("2009-10", "_F"), ("2011-12", "_G"), ("2013-14", "_H"),
          ("2015-16", "_I"), ("2017-18", "_J")]
frames = []
for lab, suf in CYCLES:
    demo = pd.read_sas(os.path.join(SCRATCH, f"DEMO{suf}.xpt"))
    smq = pd.read_sas(os.path.join(SCRATCH, f"SMQ{suf}.xpt"))
    META["row_counts"][f"DEMO{suf}"] = len(demo)
    META["row_counts"][f"SMQ{suf}"] = len(smq)
    cur = "SMD090" if suf in ("", "_B") else "SMD650"
    d = demo[["SEQN", "RIDAGEYR", "RIAGENDR", "RIDRETH1", "WTINT2YR", "SDMVSTRA", "SDMVPSU"]].merge(
        smq[["SEQN", "SMQ020", "SMD030", "SMQ040", "SMQ050Q", "SMQ050U", "SMD057", cur]]
        .rename(columns={cur: "CURINT"}), on="SEQN", how="inner")
    d["cycle"] = lab
    frames.append(d)
s = pd.concat(frames, ignore_index=True)
s = s[s.SMQ020 == 1].copy()  # ever >=100 cigarettes
def quityears(r):
    if r.SMQ040 in (1, 2):
        return 0.0
    if r.SMQ040 == 3:
        q, u = r.SMQ050Q, r.SMQ050U
        if q == 66666:
            return 50.0
        if pd.isna(q) or q >= 77777 or pd.isna(u):
            return np.nan
        return {1: q / 365.25, 2: q / 52.18, 3: q / 12, 4: float(q)}.get(u, np.nan)
    return np.nan
s["quityrs"] = s.apply(quityears, axis=1)
s["former"] = s.SMQ040 == 3
s["intensity"] = np.where(s.SMQ040.isin([1, 2]), s.CURINT,
                          np.where(s.former, s.SMD057, np.nan))
s.loc[~s.intensity.between(1, 95), "intensity"] = np.nan
s.loc[~s.SMD030.between(5, 60), "SMD030"] = np.nan
s["duration"] = (s.RIDAGEYR - s.quityrs) - s.SMD030
s.loc[s.duration <= 0, "duration"] = np.nan
s["py"] = s.intensity / 20 * s.duration
s["psu"] = s.SDMVPSU
s["strata"] = s.cycle + "_" + s.SDMVSTRA.astype(str)
MODERN = ["2013-14", "2015-16", "2017-18"]

def nhanes_pool(cycles):
    d = s[s.cycle.isin(cycles) & s.RIDAGEYR.between(50, 80) &
          (s.quityrs <= 15) & s.py.notna()].copy()
    d["wt"] = d.WTINT2YR / len(cycles)
    return d

block(nhanes_pool(MODERN), "nhanes_2013_18_MODERN")
block(nhanes_pool([c for c, _ in CYCLES]), "nhanes_pooled_1999_2018_APPENDIX")
block(nhanes_pool([c for c, _ in CYCLES[:7]]), "nhanes_pre2013")
block(nhanes_pool([c for c, _ in CYCLES[:4]]), "nhanes_1999_2006")
block(nhanes_pool([c for c, _ in CYCLES[4:7]]), "nhanes_2007_2012")
pool_all = nhanes_pool([c for c, _ in CYCLES])
block(pool_all[pool_all.SMQ040.isin([1, 2])], "nhanes_pooled_current_only")
block(pool_all[pool_all.former], "nhanes_pooled_former_only")
block(pool_all[pool_all.RIDAGEYR.between(50, 79)], "nhanes_pooled_age50_79")
block(pool_all[pool_all.RIAGENDR == 2], "nhanes_pooled_female")
block(pool_all[pool_all.RIAGENDR == 1], "nhanes_pooled_male")
block(pool_all[pool_all.RIDRETH1 == 4], "nhanes_pooled_NHBlack")
block(pool_all[pool_all.RIDRETH1 == 3], "nhanes_pooled_NHWhite")
for lab, _ in CYCLES:
    d = pool_all[pool_all.cycle == lab]
    one = pd.Series(True, index=d.index)
    add(f"nhanes_cycle_{lab}", "fragile_15_25py", ratio(d, d.py.between(15, 25), one))
    add(f"nhanes_cycle_{lab}", "intensity_eq20", ratio(d, d.intensity == 20, one))

# quit heap: former, age 50-80, quit 5-30y (direct report)
for cycles, lab in ((MODERN, "nhanes_quit5_30_2013_18"),
                    ([c for c, _ in CYCLES], "nhanes_quit5_30_pooled")):
    f = s[s.cycle.isin(cycles) & s.RIDAGEYR.between(50, 80) & s.former &
          s.quityrs.between(5, 30)].copy()
    f["wt"] = f.WTINT2YR / len(cycles)
    quit_block(f, lab)

# ACS leg (2013-18): excess at exactly-15 vs neighbours, as % of USPSTF-eligible
# (upper bound on false-in; net bias plausibly ~half -- see README) and % of gap.
a = s[s.cycle.isin(MODERN) & s.RIDAGEYR.between(50, 80) & s.py.notna() &
      s.quityrs.notna()].copy()
a["wt"] = a.WTINT2YR / 3
a["uspstf"] = (a.py >= 20) & (a.quityrs <= 15)
a["added"] = (a.py >= 20) & (a.quityrs > 15)
heap15 = [(1, a.former & (a.py >= 20) & (a.quityrs == 15)),
          (-0.5, a.former & (a.py >= 20) & (a.quityrs == 14)),
          (-0.5, a.former & (a.py >= 20) & (a.quityrs == 16))]
add("acs_leg_2013_18", "excess15_pct_of_uspstf_eligible_UPPERBOUND",
    lincomb_ratio(a, heap15, a.uspstf))
add("acs_leg_2013_18", "excess15_pct_of_acs_minus_uspstf_gap_UPPERBOUND",
    lincomb_ratio(a, heap15, a.added))
add("acs_leg_2013_18", "exact15_share_of_uspstf_eligible",
    ratio(a, a.former & (a.py >= 20) & (a.quityrs == 15), a.uspstf))
# no-cliff controls: excess at 10 and 20 (generic 5-year rounding)
for y in (10, 20):
    coefs = [(1, a.former & (a.py >= 20) & (a.quityrs == y)),
             (-0.5, a.former & (a.py >= 20) & (a.quityrs == y - 1)),
             (-0.5, a.former & (a.py >= 20) & (a.quityrs == y + 1))]
    add("acs_leg_2013_18", f"excess{y}_pct_of_uspstf_eligible_control",
        lincomb_ratio(a, coefs, a.uspstf))
add("acs_leg_2013_18", "acs_added_fragile_20_25py",
    ratio(a[a.added], a[a.added].py.between(20, 25), pd.Series(True, index=a[a.added].index)))
add("acs_leg_2013_18", "acs_added_py_exact20",
    ratio(a[a.added], a[a.added].py == 20, pd.Series(True, index=a[a.added].index)))

# construction audit
for lab, _ in CYCLES:
    d = s[(s.cycle == lab) & s.RIDAGEYR.between(50, 80) & (s.quityrs <= 15)]
    META.setdefault("construction_nhanes", {})[lab] = {
        "age_recency_n": len(d), "py_constructible": int(d.py.notna().sum()),
        "py_missing_pct": round(100 * float(d.py.isna().mean()), 1) if len(d) else None}

# ---------------- BRFSS 2022 ----------------
COLS = ["_AGE80", "SEXVAR", "SMOKE100", "SMOKDAY2", "LCSFIRST", "LCSLAST",
        "LCSNUMCG", "_LLCPWT", "_STSTR", "_PSU"]
chunks, total = [], 0
for ch in pd.read_sas(os.path.join(SCRATCH, "LLCP2022.XPT"), chunksize=20000):
    total += len(ch)
    chunks.append(ch[COLS])
META["row_counts"]["LLCP2022"] = total
b = pd.concat(chunks, ignore_index=True).rename(
    columns={"_AGE80": "age", "_LLCPWT": "wt", "_STSTR": "strata", "_PSU": "psu"})
b = b[b.SMOKE100 == 1].copy()
for c in ("LCSFIRST", "LCSLAST", "LCSNUMCG"):
    b.loc[b[c] >= 777, c] = np.nan
b["current"] = b.SMOKDAY2.isin([1, 2])
b["former"] = b.SMOKDAY2 == 3
b["quityrs"] = np.where(b.current, 0, b.age - b.LCSLAST)
b["duration"] = np.where(b.current, b.age - b.LCSFIRST, b.LCSLAST - b.LCSFIRST)
b.loc[b.duration <= 0, "duration"] = np.nan
b["intensity"] = b.LCSNUMCG
b.loc[~b.intensity.between(1, 95), "intensity"] = np.nan
b["py"] = b.intensity / 20 * b.duration
bpool = b[b.age.between(50, 80) & (b.quityrs <= 15) & b.py.notna() &
          (b.current | b.former)].copy()
block(bpool, "brfss_2022_MODERN")
block(bpool[bpool.SEXVAR == 2], "brfss_2022_female")
block(bpool[bpool.SEXVAR == 1], "brfss_2022_male")
bf = b[b.age.between(50, 80) & b.former & b.quityrs.between(5, 30)].copy()
quit_block(bf, "brfss_quit5_30_derived")
d = b[b.age.between(50, 80) & (b.quityrs <= 15) & (b.current | b.former)]
META["construction_brfss2022"] = {"age_recency_n": len(d),
    "py_constructible": int(d.py.notna().sum()),
    "py_missing_pct": round(100 * float(d.py.isna().mean()), 2)}

os.makedirs(os.path.join(PKG, "results"), exist_ok=True)
with open(os.path.join(PKG, "results", "lung_heaping_results.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["block", "estimand", "pct", "ci_lo", "ci_hi", "n_den", "n_num"])
    w.writeheader(); w.writerows(ROWS)
META["python"] = sys.version.split()[0]
META["pandas"] = pd.__version__; META["numpy"] = np.__version__
with open(os.path.join(PKG, "results", "meta.json"), "w") as f:
    json.dump(META, f, indent=1)
for r in ROWS:
    if r["block"].endswith("MODERN") or "APPENDIX" in r["block"] or r["block"] == "acs_leg_2013_18":
        print(r)
print(f"wrote {len(ROWS)} aggregate rows")
