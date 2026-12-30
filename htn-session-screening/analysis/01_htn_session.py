#!/usr/bin/env python3
"""Measured hypertension screening prevalence by NHANES exam session.

Reproduces every number in README.md from the public-use NHANES files
fetched by ../download_data.py into scratch outside the package
(not redistributed here).
Writes aggregate results only: ../results/htn_session_results.csv and
../results/meta.json. No participant-level data are written.

Design (pre-stated gate, 2026-12-29): the headline claim stands only if
(i) the untreated evening excess in measured BP >=130/80 (adjusted
percentage points vs morning, NHANES 2011-18 mercury era) is >=2pp with
95% CI excluding 0, AND (ii) the gradient is present with both devices
(mercury + oscillometric). Both prongs passed; see README.

Device facts (CDC documentation, linked in README):
- 2011-18 BPX_G..J = mercury auscultatory, all four cycles.
- 2017-18 BPXO_J = oscillometric methodology substudy (Omron HEM-907XL),
  same participants, randomized order vs mercury.
- Oscillometric-only era: Aug 2021-Aug 2023 (BPXO_L); session there is
  collapsed (PHDSESNZ 0=morning, 1=afternoon/evening combined).
- Medication: BPQ050A (2011-18) / BPQ150 (2021-23) "now taking prescribed
  medicine for high blood pressure". Untreated = never told (BPQ020=2),
  or told but never advised medication (BPQ040A=2), or advised but not
  now taking (BPQ050A/BPQ150=2). Treated = BPQ050A/BPQ150=1.

Definitions: adults >=20, nonpregnant; BP = mean of readings 2..last
nonzero (fallback reading 1), DBP 0 -> missing; MEC weights (divided by
4 when pooling 2011-18); survey-weighted linear probability / WLS models
adjusting age + age^2, sex, race/ethnicity (RIDRETH1), cycle, BMI;
PSU-cluster sandwich variance, strata nested in cycle.
"""
import json, os, tempfile, numpy as np, pandas as pd
from scipy import stats
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
DATA_NEW = DATA_OLD = Path(os.environ.get("OPENBIOLOGY_SCRATCH")
                           or os.environ.get("RECORD_SCRATCH")
                           or Path(tempfile.gettempdir()) / "htn-session-screening-scratch")
OUT = ROOT / "results"; OUT.mkdir(exist_ok=True)

def clean(df):
    for c in df.columns:
        if c.startswith(("BPX", "PHA")) or c == "PHDSESNZ":
            df.loc[df[c].abs() < 1e-4, c] = np.nan
    return df

def bp_mean(df, sy_cols, di_cols):
    sy = df[sy_cols].replace(0, np.nan); di = df[di_cols].replace(0, np.nan)
    # mean of readings 2..last, fallback reading 1
    s = sy.iloc[:, 1:].mean(axis=1); s = s.fillna(sy.iloc[:, 0])
    d = di.iloc[:, 1:].mean(axis=1); d = d.fillna(di.iloc[:, 0])
    # sensitivities
    s23 = sy.iloc[:, 1:3].mean(axis=1).fillna(sy.iloc[:, 0])
    d23 = di.iloc[:, 1:3].mean(axis=1).fillna(di.iloc[:, 0])
    sall = sy.mean(axis=1); dall = di.mean(axis=1)
    nread = sy.notna().sum(axis=1)
    return s, d, s23, d23, sall, dall, nread

def add_outcomes(a, pre=""):
    for suf in ("", "23", "all"):
        sy, di = a[f"{pre}sbp{suf}"], a[f"{pre}dbp{suf}"]
        for nm, (t1, t2) in {"htn130": (130, 80), "htn140": (140, 90)}.items():
            v = ((sy >= t1) | (di >= t2)).astype(float)
            v[sy.isna() & di.isna()] = np.nan
            a[f"{pre}{nm}{suf}"] = v
    return a

# ---------- load 2011-18 mercury ----------
frames = []
for suf, lab in [("G", "2011-12"), ("H", "2013-14"), ("I", "2015-16"), ("J", "2017-18")]:
    demo = pd.read_sas(DATA_OLD / f"DEMO_{suf}.xpt", format="xport")[
        ["SEQN", "RIDAGEYR", "RIAGENDR", "RIDRETH1", "RIDEXPRG", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]]
    fast = pd.read_sas(DATA_OLD / f"FASTQX_{suf}.xpt", format="xport")[["SEQN", "PHDSESN"]]
    bpx = pd.read_sas(DATA_OLD / f"BPX_{suf}.xpt", format="xport")[
        ["SEQN"] + [f"BPX{p}{i}" for p in ("SY", "DI") for i in (1, 2, 3, 4)]]
    bpq = pd.read_sas(DATA_OLD / f"BPQ_{suf}.xpt", format="xport")[["SEQN", "BPQ020", "BPQ040A", "BPQ050A"]]
    bmx = pd.read_sas(DATA_OLD / f"BMX_{suf}.xpt", format="xport")[["SEQN", "BMXBMI"]]
    df = demo.merge(fast, on="SEQN", how="left").merge(bpx, on="SEQN", how="left") \
             .merge(bpq, on="SEQN", how="left").merge(bmx, on="SEQN", how="left")
    if suf == "J":
        bpxo = pd.read_sas(DATA_NEW / "BPXO_J.xpt", format="xport")
        df = df.merge(bpxo, on="SEQN", how="left")
    df["cycle"] = lab; frames.append(df)
d = clean(pd.concat(frames, ignore_index=True))
d = d.rename(columns={"RIDAGEYR": "age", "RIAGENDR": "sex", "RIDRETH1": "race",
                      "PHDSESN": "session", "BMXBMI": "bmi"})
d["session"] = d["session"].round(); d["psu"] = d["SDMVPSU"].round()
d["stratum"] = d["cycle"] + "_" + d["SDMVSTRA"].astype(str)
d["female"] = (d.sex == 2).astype(int)
a = d[(d.age >= 20) & d.session.isin([0, 1, 2]) & ~(d.RIDEXPRG == 1) & (d.WTMEC2YR > 0)].copy()
a["w"] = a.WTMEC2YR / 4
a["sbp"], a["dbp"], a["sbp23"], a["dbp23"], a["sbpall"], a["dbpall"], a["nread"] = bp_mean(
    a, [f"BPXSY{i}" for i in (1, 2, 3, 4)], [f"BPXDI{i}" for i in (1, 2, 3, 4)])
a = add_outcomes(a)
# oscillometric 2017-18 substudy
osc_cols = [f"BPXO{p}{i}" for p in ("SY", "DI") for i in (1, 2, 3)]
for c in osc_cols:
    if c not in a: a[c] = np.nan
a["osbp"], a["odbp"], a["osbp23"], a["odbp23"], a["osbpall"], a["odbpall"], a["onread"] = bp_mean(
    a, [f"BPXOSY{i}" for i in (1, 2, 3)], [f"BPXODI{i}" for i in (1, 2, 3)])
a = add_outcomes(a, pre="o")
# medication strata
a["treated"] = np.where(a.BPQ050A == 1, 1.0,
                np.where((a.BPQ020 == 2) | (a.BPQ040A == 2) | (a.BPQ050A == 2), 0.0, np.nan))

# ---------- load 2021-23 oscillometric ----------
demo = pd.read_sas(DATA_NEW / "DEMO_L.xpt", format="xport")[
    ["SEQN", "RIDAGEYR", "RIAGENDR", "RIDRETH1", "RIDEXPRG", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]]
fast = pd.read_sas(DATA_NEW / "FASTQX_L.xpt", format="xport")[["SEQN", "PHDSESNZ"]]
fast["in_fast"] = 1
bpxo = pd.read_sas(DATA_NEW / "BPXO_L.xpt", format="xport")
bpq = pd.read_sas(DATA_NEW / "BPQ_L.xpt", format="xport")[["SEQN", "BPQ020", "BPQ150"]]
bmx = pd.read_sas(DATA_NEW / "BMX_L.xpt", format="xport")[["SEQN", "BMXBMI"]]
L = demo.merge(fast, on="SEQN", how="left").merge(bpxo, on="SEQN", how="left") \
        .merge(bpq, on="SEQN", how="left").merge(bmx, on="SEQN", how="left")
L = clean(L)
L = L.rename(columns={"RIDAGEYR": "age", "RIAGENDR": "sex", "RIDRETH1": "race",
                      "PHDSESNZ": "session", "BMXBMI": "bmi"})
L["session"] = L["session"].fillna(0).round()  # SAS-zero artifact cleaned to NaN = morning(0)
L["psu"] = L["SDMVPSU"].round(); L["cycle"] = "2021-23"
L["stratum"] = "2021-23_" + L["SDMVSTRA"].astype(str)
L["female"] = (L.sex == 2).astype(int)
L = L[(L.age >= 20) & (L.in_fast == 1) & ~(L.RIDEXPRG == 1) & (L.WTMEC2YR > 0)].copy()
L["w"] = L.WTMEC2YR
L["sbp"], L["dbp"], L["sbp23"], L["dbp23"], L["sbpall"], L["dbpall"], L["nread"] = bp_mean(
    L, [f"BPXOSY{i}" for i in (1, 2, 3)], [f"BPXODI{i}" for i in (1, 2, 3)])
L = add_outcomes(L)
L["treated"] = np.where(L.BPQ150 == 1, 1.0,
                np.where((L.BPQ020 == 2) | (L.BPQ150 == 2), 0.0, np.nan))

# ---------- estimators (generalized) ----------
def var_total(z, stratum, psu):
    s = pd.DataFrame({"z": z, "h": stratum, "p": psu}).groupby(["h", "p"])["z"].sum().reset_index()
    v = 0.0
    for _, g in s.groupby("h"):
        if len(g) > 1: v += len(g) / (len(g) - 1) * float(((g.z - g.z.mean()) ** 2).sum())
    return v

def wmean(df, y, dom):
    ok = np.asarray(dom, bool) & df[y].notna().values
    sub = df[ok]; W = sub.w.sum(); mu = float((sub.w * sub[y]).sum() / W)
    z = np.zeros(len(df)); z[np.where(ok)[0]] = (sub.w * (sub[y] - mu) / W).values
    return dict(n=int(ok.sum()), est=mu, se=float(np.sqrt(var_total(z, df.stratum.values, df.psu.values))))

def adj(df, y, scale=1.0, session_levels=(1, 2), extra=None):
    """WLS/LPM y ~ session dummies + age+age2+female+race+cycle+bmi; PSU sandwich."""
    cols = ["age", "female", "race", "cycle", "bmi"]
    sub = df[df[y].notna() & df[cols].notna().all(axis=1)].copy()
    X = [np.ones(len(sub))]
    names = ["int"]
    for s in session_levels:
        X.append((sub.session == s).astype(float).values); names.append(f"sess{s}")
    X += [sub.age.values / 10, (sub.age.values / 10) ** 2, sub.female.values.astype(float), sub.bmi.values / 10]
    names += ["age10", "age10sq", "female", "bmi10"]
    for v in sorted(sub.race.unique())[1:]:
        X.append((sub.race == v).astype(float).values); names.append(f"race{v}")
    for v in sorted(sub.cycle.unique())[1:]:
        X.append((sub.cycle == v).astype(float).values); names.append(f"cyc{v}")
    if extra:
        for nm, vals in extra(sub):
            X.append(np.asarray(vals, float)); names.append(nm)
    X = np.column_stack(X); yv = sub[y].values.astype(float); w = sub.w.values
    XtW = X.T * w; bread = np.linalg.inv(XtW @ X); beta = bread @ (XtW @ yv)
    resid = yv - X @ beta; score = X * (w * resid)[:, None]
    S = pd.DataFrame(score); S["h"] = sub.stratum.values; S["p"] = sub.psu.values
    tot = S.groupby(["h", "p"]).sum(numeric_only=True)
    meat = np.zeros((X.shape[1], X.shape[1]))
    for h, g in tot.groupby(level=0):
        G = g.values; n = len(G)
        if n > 1:
            Gc = G - G.mean(0); meat += n / (n - 1) * (Gc.T @ Gc)
    V = bread @ meat @ bread; se = np.sqrt(np.diag(V))
    out = {"n": int(len(sub))}
    for i, nm in enumerate(names):
        if nm.startswith("sess") or nm.startswith("int_"):
            out[nm] = float(beta[i] * scale); out[nm + "_se"] = float(se[i] * scale)
            out[nm + "_lo"] = float((beta[i] - 1.96 * se[i]) * scale)
            out[nm + "_hi"] = float((beta[i] + 1.96 * se[i]) * scale)
            out[nm + "_p"] = float(2 * stats.norm.sf(abs(beta[i] / se[i])))
    if len(session_levels) == 2:  # eve-aft
        c = np.zeros(len(beta)); c[2] = 1; c[1] = -1
        out["eve_aft"] = float(c @ beta * scale)
        out["eve_aft_se"] = float(np.sqrt(c @ V @ c) * scale)
        out["eve_aft_p"] = float(2 * stats.norm.sf(abs((c @ beta) / np.sqrt(c @ V @ c))))
    return out

rows = []
def record(block, df, y, scale, levels=(1, 2)):
    r = {"block": block, "outcome": y}
    for s in sorted(df.session.unique()):
        m = wmean(df, y, df.session == s)
        r[f"sess{int(s)}_est"] = m["est"] * scale; r[f"sess{int(s)}_se"] = m["se"] * scale; r[f"sess{int(s)}_n"] = m["n"]
    r.update(adj(df, y, scale, levels))
    rows.append(r); return r

# A. mercury 2011-18: all / untreated / treated, pooled
for stratum, sub in [("all", a), ("untreated", a[a.treated == 0]), ("treated", a[a.treated == 1])]:
    for y, sc in [("htn130", 100), ("htn140", 100), ("sbp", 1), ("dbp", 1)]:
        record(f"mercury1118_{stratum}", sub, y, sc)
# A2. per-cycle untreated (+all for reference)
for cyc in ["2011-12", "2013-14", "2015-16", "2017-18"]:
    record(f"mercury_{cyc}_untreated", a[(a.cycle == cyc) & (a.treated == 0)], "htn130", 100)
    record(f"mercury_{cyc}_untreated", a[(a.cycle == cyc) & (a.treated == 0)], "sbp", 1)
    record(f"mercury_{cyc}_all", a[a.cycle == cyc], "htn130", 100)
# A3. harmonization sensitivities, untreated pooled
for y in ["htn13023", "htn130all"]:
    record("mercury1118_untreated_sens", a[a.treated == 0], y, 100)
# A4. non-morning pooled contrast (comparable to 2021-23 coding), untreated mercury
a_nm = a.copy(); a_nm["session"] = (a_nm.session > 0).astype(int)
record("mercury1118_untreated_nonmorning", a_nm[a_nm.treated == 0], "htn130", 100, levels=(1,))
record("mercury1118_untreated_nonmorning", a_nm[a_nm.treated == 0], "sbp", 1, levels=(1,))

# B. 2017-18 paired device substudy
j = a[a.cycle == "2017-18"].copy()
for stratum, sub in [("all", j), ("untreated", j[j.treated == 0]), ("treated", j[j.treated == 1])]:
    for y, sc in [("htn130", 100), ("ohtn130", 100), ("htn140", 100), ("ohtn140", 100),
                  ("sbp", 1), ("osbp", 1), ("dbp", 1), ("odbp", 1)]:
        record(f"paired1718_{stratum}", sub, y, sc)
# B2. interaction = session gradient of (osc - mercury) within person
j["d_htn130"] = j.ohtn130 - j.htn130; j["d_htn140"] = j.ohtn140 - j.htn140
j["d_sbp"] = j.osbp - j.sbp; j["d_dbp"] = j.odbp - j.dbp
for stratum, sub in [("all", j), ("untreated", j[j.treated == 0])]:
    for y, sc in [("d_htn130", 100), ("d_htn140", 100), ("d_sbp", 1), ("d_dbp", 1)]:
        record(f"interaction1718_{stratum}", sub, y, sc)
# B3. order effect check: BPAOMNTS>0 mercury first
if "BPAOMNTS" in j:
    ju = j[j.treated == 0].copy(); ju["merc_first"] = (ju.BPAOMNTS > 0).astype(float)
    record("paired1718_untreated_order", ju, "d_sbp", 1)  # baseline; order split below
    for nm, sub in [("merc_first", ju[ju.merc_first == 1]), ("osc_first", ju[ju.merc_first == 0])]:
        record(f"interaction1718_untreated_{nm}", sub, "d_htn130", 100)
        record(f"paired1718_untreated_{nm}", sub, "ohtn130", 100)

# C. 2021-23 oscillometric era (non-morning vs morning)
for stratum, sub in [("all", L), ("untreated", L[L.treated == 0]), ("treated", L[L.treated == 1])]:
    for y, sc in [("htn130", 100), ("htn140", 100), ("sbp", 1), ("dbp", 1)]:
        record(f"osc2123_{stratum}", sub, y, sc, levels=(1,))

res = pd.DataFrame(rows); res.to_csv(OUT / "htn_session_results.csv", index=False)

meta = {
  "mercury1118_n": int(len(a)),
  "by_session": a.session.value_counts().sort_index().to_dict(),
  "treated_counts": a.treated.value_counts(dropna=False).to_dict(),
  "untreated_by_session": a[a.treated == 0].session.value_counts().sort_index().to_dict(),
  "treated_by_session": a[a.treated == 1].session.value_counts().sort_index().to_dict(),
  "paired1718_osc_n": int(j.ohtn130.notna().sum()),
  "paired1718_untreated_osc_n": int(j[j.treated == 0].ohtn130.notna().sum()),
  "osc2123_n": int(len(L)),
  "osc2123_by_session": L.session.value_counts().sort_index().to_dict(),
  "osc2123_untreated_by_session": L[L.treated == 0].session.value_counts().sort_index().to_dict(),
  "nread_mercury_by_cycle_session": a.groupby(["cycle", "session"]).nread.mean().round(3).to_dict(),
  "nread_osc1718_by_session": j.groupby("session").onread.mean().round(3).to_dict(),
  "nread_osc2123_by_session": L.groupby("session").nread.mean().round(3).to_dict(),
  "frac_4th_reading_mercury": a.assign(f4=(a.nread == 4).astype(float)).groupby(["cycle", "session"]).f4.mean().round(4).to_dict(),
}
meta={k:({str(kk):vv for kk,vv in v.items()} if isinstance(v,dict) else v) for k,v in meta.items()}
json.dump(meta, open(OUT / "meta.json", "w"), indent=1, default=str)
print(json.dumps(meta, indent=1, default=str))
pd.set_option("display.width", 260)
for _, r in res.iterrows():
    parts = [f"{r.block:42s} {r.outcome:10s} n={int(r.n):6d}"]
    for s in (0, 1, 2):
        if pd.notna(r.get(f"sess{s}_est")): parts.append(f"s{s}={r[f'sess{s}_est']:.2f}")
    for nm, lab in [("sess1", "aft/nonmorn"), ("sess2", "eve")]:
        if pd.notna(r.get(nm)):
            parts.append(f"adj {lab} {r[nm]:+.2f} [{r[nm+'_lo']:+.2f},{r[nm+'_hi']:+.2f}] p={r[nm+'_p']:.3g}")
    if pd.notna(r.get("eve_aft")): parts.append(f"E-A {r.eve_aft:+.2f} p={r.eve_aft_p:.3g}")
    print(" | ".join(parts))
