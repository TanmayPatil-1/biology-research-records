#!/usr/bin/env python3
"""02 — Pooled ferritin check (NHANES 2015-16 + 2017-Mar 2020 + 2021-23).

PRELIMINARY — see ../README.md caveats. Attempts the pre-stated pooling
remedy with the ferritin-based exclusions of script 01. Result: pooling
adds no healthy older adults, because ferritin in 2015-16 and 2021-23 was
measured only in children and women 12-49 (0 values above age 49 in either
cycle) — the healthy >65 set remains the 2017-Mar 2020 set. Kept in the
package as the verification of that constraint.
Weights: MEC weights pooled RAW (each cycle's weights sum to ~US
population, so cycles contribute roughly equally); proper pooled
design weights are in scripts 05/06/13 — disclosed approximation here.
Bootstrap: PSUs resampled within cycle-specific strata, B=1000.
Data: run download_nhanes.py first (or set NHANES_DATA_DIR)."""
import os, tempfile, urllib.request
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH or $NHANES_DATA_DIR) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
OUT = (os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
       or os.environ.get("NHANES_DATA_DIR")
       or os.path.join(tempfile.gettempdir(), "anaemia-cutoff-over65-scratch"))
RESULTS = os.environ.get("RESULTS_DIR", os.path.join(REPO, "results"))
os.makedirs(OUT, exist_ok=True); os.makedirs(RESULTS, exist_ok=True)
rng = np.random.default_rng(20261229)

CYCLES = [
    # (label, url_year, file_prefix, weight_col)
    ("2015-16", "2015", "", "WTMEC2YR"),      # files DEMO_I etc.
    ("2017-20", "2017", "P_", "WTMECPRP"),    # files P_DEMO etc.
    ("2021-23", "2021", "", "WTMEC2YR"),      # files DEMO_L etc.
]
SUFFIX = {"2015-16": "_I", "2017-20": "", "2021-23": "_L"}
COMPONENTS = ["DEMO", "CBC", "FERTIN", "HSCRP", "BIOPRO", "BMX", "COT",
              "MCQ", "KIQ_U", "DIQ"]

def load(cycle_label, url_year, prefix, comp):
    name = prefix + comp + SUFFIX[cycle_label]
    path = os.path.join(OUT, name + ".xpt")
    if not os.path.exists(path):
        url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{url_year}/DataFiles/{name}.xpt"
        print("download", url, flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=90).read()
        open(path, "wb").write(data)
        print(" ", len(data), "bytes")
    return pd.read_sas(path, format="xport")

frames = []
for label, year, prefix, wtcol in CYCLES:
    dfs = {c: load(label, year, prefix, c) for c in COMPONENTS}
    demo = dfs["DEMO"]
    wcol = wtcol if wtcol in demo.columns else [c for c in demo.columns if c.startswith("WTMEC")][0]
    df = demo[["SEQN", "RIAGENDR", "RIDAGEYR", "SDMVSTRA", "SDMVPSU"]].copy()
    df["wt"] = demo[wcol]
    keep = {
        "CBC": ["SEQN", "LBXHGB"],
        "FERTIN": ["SEQN", "LBXFER"],
        "HSCRP": ["SEQN", "LBXHSCRP"],
        "BIOPRO": ["SEQN", "LBXSCR"],
        "BMX": ["SEQN", "BMXBMI"],
        "COT": ["SEQN", "LBXCOT"],
        "MCQ": ["SEQN", "MCQ220", "MCQ160B"],
        "KIQ_U": ["SEQN", "KIQ022"],
        "DIQ": ["SEQN", "DIQ010"],
    }
    for comp, cols in keep.items():
        cols = [c for c in cols if c in dfs[comp].columns]
        missing = set(keep[comp]) - set(cols)
        if missing:
            print(f"WARNING {label} {comp} missing {missing}")
        df = df.merge(dfs[comp][cols], on="SEQN", how="left")
    df["cycle"] = label
    frames.append(df)
    print(label, df.shape, "weight col", wcol)

df = pd.concat(frames, ignore_index=True)
df["hb"] = df["LBXHGB"] * 10.0
df["male"] = df["RIAGENDR"] == 1
scr = df["LBXSCR"]; k = np.where(df["male"], 0.9, 0.7)
a = np.where(df["male"], -0.302, -0.241)
df["egfr"] = (142 * np.minimum(scr/k, 1)**a * np.maximum(scr/k, 1)**-1.200
              * 0.9938**df["RIDAGEYR"] * np.where(df["male"], 1, 1.012))

def healthy(d, bmi=True, diabetes=False):
    m = (d["hb"].notna() & d["LBXFER"].notna() & d["LBXHSCRP"].notna()
         & (d["LBXFER"] >= 15)
         & np.where(d["male"], d["LBXFER"] <= 200, d["LBXFER"] <= 150)
         & (d["LBXHSCRP"] <= 5) & (d["egfr"] >= 60)
         & (d["LBXCOT"].fillna(0) < 3)
         & (d["MCQ220"] != 1) & (d["MCQ160B"] != 1) & (d["KIQ022"] != 1))
    if bmi:
        m &= d["BMXBMI"].between(18.5, 29.999)
    if diabetes:
        m &= (d["DIQ010"] != 1)
    return m

def wquantile(x, w, q=0.05):
    x = np.asarray(x, dtype=float); w = np.asarray(w, dtype=float)
    i = np.argsort(x); x, w = x[i], w[i]
    cw = np.cumsum(w) - 0.5 * w
    return float(np.interp(q, cw / np.sum(w), x))

def boot_p5(d, B=1000):
    """PSU-within-strata bootstrap; strata made cycle-specific."""
    x = d["hb"].to_numpy(); w = d["wt"].to_numpy()
    strata = (d["cycle"] + "_" + d["SDMVSTRA"].astype(str)).to_numpy()
    psu = (strata + "_" + d["SDMVPSU"].astype(str)).to_numpy()
    psu_index = {p: np.where(psu == p)[0] for p in np.unique(psu)}
    strata_psus = {}
    for p, idx in psu_index.items():
        strata_psus.setdefault(strata[idx[0]], []).append(p)
    vals = np.empty(B)
    for b in range(B):
        mult = np.zeros(len(x))
        for psus in strata_psus.values():
            for p in rng.choice(psus, size=len(psus), replace=True):
                mult[psu_index[p]] += 1
        vals[b] = wquantile(x, w * mult)
    return vals

rows, boots = [], {}
for label, age_mask in [("18-65", df.RIDAGEYR.between(18, 65)),
                        ("66-80", df.RIDAGEYR.between(66, 80)),
                        ("66-74", df.RIDAGEYR.between(66, 74)),
                        ("75-80", df.RIDAGEYR.between(75, 80))]:
    for sex, smask in [("men", df.male), ("women", ~df.male)]:
        cutoff = 130 if sex == "men" else 120
        all_ = df[age_mask & smask & df.hb.notna()]
        h = df[age_mask & smask & healthy(df)]
        p5 = wquantile(h.hb, h.wt)
        bv = boot_p5(h)
        boots[(label, sex)] = bv
        lo, hi = np.percentile(bv, [5, 95])
        rows.append(dict(age=label, sex=sex, n_all=len(all_), n_healthy=len(h),
                         pct_all_below=100*np.average(all_.hb < cutoff, weights=all_.wt),
                         pct_healthy_below=100*np.average(h.hb < cutoff, weights=h.wt),
                         healthy_p5=p5, ci90_lo=lo, ci90_hi=hi,
                         healthy_median=wquantile(h.hb, h.wt, 0.5)))
        print(rows[-1], flush=True)

res = pd.DataFrame(rows)
res.to_csv(os.path.join(RESULTS, "02_pooled_ferritin_check_results.csv"), index=False)
print("\nPOOLED 3 cycles:\n", res.to_string(index=False))

for age in ["18-65", "66-80"]:
    gap_boot = boots[(age, "men")] - boots[(age, "women")]
    gm = res[(res.age == age) & (res.sex == "men")].healthy_p5.iloc[0]
    gw = res[(res.age == age) & (res.sex == "women")].healthy_p5.iloc[0]
    print(f"Sex gap {age}: {gm-gw:.1f} g/L, bootstrap 90% CI "
          f"[{np.percentile(gap_boot,5):.1f}, {np.percentile(gap_boot,95):.1f}]")

print("\nPer-cycle healthy p5, 66-80 (heterogeneity / assay-drift check):")
for cyc in ["2015-16", "2017-20", "2021-23"]:
    for sex, smask in [("men", df.male), ("women", ~df.male)]:
        h = df[(df.cycle == cyc) & df.RIDAGEYR.between(66, 80) & smask & healthy(df)]
        print(cyc, sex, "n_healthy=", len(h),
              "p5=", round(wquantile(h.hb, h.wt), 1) if len(h) else None,
              "pct_healthy_below_cutoff=",
              round(100*np.average(h.hb < (130 if sex=='men' else 120), weights=h.wt), 1) if len(h) else None)

print("\nSensitivities pooled 66-80:")
for name, kw in [("primary", {}), ("no BMI excl", {"bmi": False}),
                 ("+diabetes excl", {"diabetes": True})]:
    for sex, smask in [("men", df.male), ("women", ~df.male)]:
        h = df[df.RIDAGEYR.between(66, 80) & smask & healthy(df, **kw)]
        print(name, sex, "n=", len(h), "p5=", round(wquantile(h.hb, h.wt), 1))
