#!/usr/bin/env python3
"""Held-out cycles and falsification (control-trait) checks for the
exam-session hypertension-screening record.

These are ALL-ADULT estimands, unlike the untreated headline in
01_htn_session.py. They reproduce the pre-stated robustness checks from
the original screening analysis (2026-12-29):

- Held-out 2007-2010 (mercury device, cycles never used to find the
  effect): adjusted evening-vs-morning difference in single-visit
  measured BP >=130/80, all adults, pooled and by cycle.
- Held-out Aug 2021-Aug 2023 (oscillometric; session recorded only as
  morning vs afternoon/evening combined): adjusted non-morning-vs-
  morning difference, all adults. Compare the untreated-only version
  of this contrast in 01_htn_session.py (+1.44 pp, NS) -- the
  all-adult number here is a different estimand, not a contradiction.
- Falsification, 2011-2018, all adults: adjusted evening-vs-morning
  differences in ever-diagnosed hypertension (BPQ020), current
  antihypertensive-medication use, and measured height. If evening
  attendees were simply sicker people, diagnosed hypertension should
  be higher in the evening; it is not.

Definitions match 01_htn_session.py: adults >=20, nonpregnant, attended
session, positive MEC weight; BP = mean of readings 2..last nonzero
(fallback reading 1), diastolic 0 -> missing; screening-positive =
systolic >=130 or diastolic >=80 at one visit (a screening label,
never a diagnosis). Survey-weighted linear models adjusting age +
age^2, sex, race/ethnicity (RIDRETH1), cycle (where pooled), and BMI;
MEC weights divided by the number of pooled cycles; PSU-cluster
sandwich variance, strata nested in cycle.

Reads scratch/*.xpt outside the package (fetched by ../download_data.py;
raw data are not
redistributed). Writes aggregate results only:
../results/htn_heldout_falsification.csv
"""
import os, tempfile, numpy as np, pandas as pd
from scipy import stats
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA = Path(os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
            or Path(tempfile.gettempdir()) / "htn-session-screening-scratch")
OUT = ROOT / "results"; OUT.mkdir(exist_ok=True)


def load_cycle(suf, lab, bpx="BPX", session_col="PHDSESN"):
    demo = pd.read_sas(DATA / f"DEMO_{suf}.xpt", format="xport")[
        ["SEQN", "RIDAGEYR", "RIAGENDR", "RIDRETH1", "RIDEXPRG",
         "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]]
    fast = pd.read_sas(DATA / f"FASTQX_{suf}.xpt", format="xport")[
        ["SEQN", session_col]]
    fast["in_fast"] = 1
    bp = pd.read_sas(DATA / f"{bpx}_{suf}.xpt", format="xport")
    if bpx == "BPXO":
        bp = bp.rename(columns={f"BPXO{p}{i}": f"BPX{p}{i}"
                                for p in ("SY", "DI") for i in (1, 2, 3)})
    bp_cols = ["SEQN"] + [f"BPX{p}{i}" for p in ("SY", "DI")
                          for i in (1, 2, 3, 4) if f"BPX{p}{i}" in bp]
    bpq = pd.read_sas(DATA / f"BPQ_{suf}.xpt", format="xport")
    if "BPQ050A" not in bpq and "BPQ150" in bpq:  # 2021-23 med item
        bpq = bpq.rename(columns={"BPQ150": "BPQ050A"})
    bpq = bpq[[c for c in ["SEQN", "BPQ020", "BPQ040A", "BPQ050A"]
               if c in bpq]]
    bmx = pd.read_sas(DATA / f"BMX_{suf}.xpt", format="xport")[
        ["SEQN", "BMXBMI", "BMXHT"]]
    df = (demo.merge(fast, on="SEQN", how="left")
              .merge(bp[bp_cols], on="SEQN", how="left")
              .merge(bpq, on="SEQN", how="left")
              .merge(bmx, on="SEQN", how="left"))
    df["cycle"] = lab
    return df


def prep(df, n_cycles, binary_session=False):
    d = df.copy()
    for c in d.columns:  # SAS xport tiny-value artifact -> missing
        if d[c].dtype.kind == "f":
            d.loc[d[c].abs() < 1e-4, c] = np.nan
    ses = "PHDSESNZ" if binary_session else "PHDSESN"
    d = d.rename(columns={"RIDAGEYR": "age", "RIAGENDR": "sex",
                          "RIDRETH1": "race", "BMXBMI": "bmi",
                          "BMXHT": "height_cm", ses: "session"})
    # Morning is coded 0 in PHDSESN/PHDSESNZ and reads back from the
    # SAS xport files as a tiny-value artifact, cleaned to NaN above.
    # Examined adults present in FASTQX with no later-session code
    # (afternoon=1, evening=2; 2021-23 afternoon/evening=1) are the
    # morning group. The in_fast filter below keeps people absent
    # from FASTQX out of that group.
    d["session"] = d["session"].fillna(0)
    d["session"] = d["session"].round()
    d["psu"] = d["SDMVPSU"].round()
    d["stratum"] = d["cycle"] + "_" + d["SDMVSTRA"].astype(str)
    d["female"] = (d.sex == 2).astype(float)
    for p in ("SY", "DI"):
        cols = [f"BPX{p}{i}" for i in (2, 3, 4) if f"BPX{p}{i}" in d]
        sub = d[cols].replace(0, np.nan)
        d["bp_" + p.lower()] = sub.mean(axis=1)
        miss = d["bp_" + p.lower()].isna()
        d.loc[miss, "bp_" + p.lower()] = d.loc[miss, f"BPX{p}1"].replace(0, np.nan)
    d["htn130"] = np.where(
        d.bp_sy.notna(),
        ((d.bp_sy >= 130) | (d.bp_di >= 80)).astype(float), np.nan)
    d["diagnosed"] = np.where(d.BPQ020.isin([1, 2]),
                              (d.BPQ020 == 1).astype(float), np.nan)
    d["med"] = np.where(d.BPQ020.isin([1, 2]),
                        (d.BPQ050A == 1).astype(float), np.nan)
    a = d[(d.age >= 20) & (d.in_fast == 1) & d.session.isin([0, 1, 2])
          & ~(d.RIDEXPRG == 1) & (d.WTMEC2YR > 0)].copy()
    a["w"] = a.WTMEC2YR / n_cycles
    return a


def adj(df, y, covs=("age", "female", "race", "cycle", "bmi"), scale=100):
    """Survey-weighted linear model; session dummies vs morning (0).
    Returns n and afternoon (sess1) / evening (sess2) contrasts.
    In the 2021-23 binary coding sess1 is afternoon/evening combined."""
    sub = df[df[y].notna()].copy()
    for c in covs:
        sub = sub[sub[c].notna()]
    X = [np.ones(len(sub))]; names = ["int"]
    for s, nm in [(1, "sess1"), (2, "sess2")]:
        if (sub.session == s).any():
            X.append((sub.session == s).astype(float).values); names.append(nm)
    for c in covs:
        if c == "age":
            X += [sub.age.values / 10, (sub.age.values / 10) ** 2]
            names += ["age10", "age10sq"]
        elif c in ("race", "cycle"):
            for v in sorted(sub[c].dropna().unique())[1:]:
                X.append((sub[c] == v).astype(float).values)
                names.append(f"{c}{v}")
        else:
            X.append(sub[c].values.astype(float)); names.append(c)
    X = np.column_stack(X); yv = sub[y].values.astype(float); w = sub.w.values
    XtW = X.T * w; bread = np.linalg.pinv(XtW @ X); beta = bread @ (XtW @ yv)
    resid = yv - X @ beta; score = X * (w * resid)[:, None]
    S = pd.DataFrame(score); S["h"] = sub.stratum.values; S["p"] = sub.psu.values
    tot = S.groupby(["h", "p"]).sum(numeric_only=True)
    meat = np.zeros((X.shape[1], X.shape[1]))
    for _, g in tot.groupby(level=0):
        G = g.values
        if len(G) > 1:
            Gc = G - G.mean(0); meat += len(G) / (len(G) - 1) * (Gc.T @ Gc)
    V = bread @ meat @ bread; se = np.sqrt(np.maximum(np.diag(V), 0))
    out = {"n_model": int(len(sub))}
    for nm in ("sess1", "sess2"):
        if nm in names:
            i = names.index(nm)
            out[nm + "_adj"] = beta[i] * scale
            out[nm + "_se"] = se[i] * scale
            out[nm + "_lo"] = (beta[i] - 1.96 * se[i]) * scale
            out[nm + "_hi"] = (beta[i] + 1.96 * se[i]) * scale
            out[nm + "_p"] = float(2 * stats.norm.sf(abs(beta[i] / se[i])))
    return out


def crude_pct(df, y):
    out = {}
    for s in sorted(df.session.unique()):
        sub = df[(df.session == s) & df[y].notna()]
        out[f"sess{int(s)}_crude_pct"] = 100 * float(
            (sub.w * sub[y]).sum() / sub.w.sum())
        out[f"sess{int(s)}_n"] = int(len(sub))
    return out


rows = []

def add(block, outcome, units, df, scale=100, covs=("age", "female", "race", "cycle", "bmi")):
    r = {"block": block, "outcome": outcome, "units": units,
         "n_attended": int(len(df))}
    if scale == 100:
        r.update(crude_pct(df, outcome))
    r.update(adj(df, outcome, covs=covs, scale=scale))
    rows.append(r)

# Held-out 2007-2010, mercury, all adults
held_pre = prep(pd.concat(
    [load_cycle("E", "2007-08"), load_cycle("F", "2009-10")],
    ignore_index=True), n_cycles=2)
add("heldout_2007_10_all", "htn130", "pp", held_pre)
add("heldout_2007_10_all", "bp_sy", "mmHg", held_pre, scale=1)
for cyc in ("2007-08", "2009-10"):
    add(f"heldout_{cyc}_all", "htn130", "pp", held_pre[held_pre.cycle == cyc],
        covs=("age", "female", "race", "bmi"))

# Held-out Aug 2021-Aug 2023, oscillometric, binary session, all adults
held_post = prep(load_cycle("L", "2021-23", bpx="BPXO",
                            session_col="PHDSESNZ"),
                 n_cycles=1, binary_session=True)
add("heldout_2021_23_all", "htn130", "pp", held_post,
    covs=("age", "female", "race", "bmi"))
add("heldout_2021_23_all", "bp_sy", "mmHg", held_post, scale=1,
    covs=("age", "female", "race", "bmi"))

# Falsification / control traits, 2011-2018, all adults
main = prep(pd.concat(
    [load_cycle(s, lab) for s, lab in
     [("G", "2011-12"), ("H", "2013-14"), ("I", "2015-16"), ("J", "2017-18")]],
    ignore_index=True), n_cycles=4)
add("falsification_2011_18_all", "diagnosed", "pp", main)
add("falsification_2011_18_all", "med", "pp", main)
add("falsification_2011_18_all", "height_cm", "cm", main, scale=1)

res = pd.DataFrame(rows)
res.to_csv(OUT / "htn_heldout_falsification.csv", index=False)
pd.set_option("display.width", 200)
print(res.round(3).to_string(index=False))
print(f"\nWrote {OUT / 'htn_heldout_falsification.csv'} ({len(res)} rows)")
