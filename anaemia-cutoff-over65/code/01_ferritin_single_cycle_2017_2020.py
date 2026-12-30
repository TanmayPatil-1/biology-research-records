#!/usr/bin/env python3
"""01 — Ferritin-based single-cycle analysis (NHANES 2017-Mar 2020).

PRELIMINARY — see ../README.md caveats. Healthy-reference 5th centile of
haemoglobin by sex/age with Braat-like exclusions including ferritin.
This is the only NHANES cycle in 2015-2023 with ferritin measured in older
adults, so this variant cannot be pooled. Criteria were pre-stated in
../PRESTATED_CRITERIA.md before download (2026-12-29 run).
Data: run download_nhanes.py first (or set NHANES_DATA_DIR). Raw NHANES
files are not redistributed with this package."""
import io, os, tempfile, urllib.request
import numpy as np, pandas as pd

BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/{}.xpt"
FILES = ["P_DEMO","P_CBC","P_FERTIN","P_HSCRP","P_BIOPRO","P_BMX","P_COT",
         "P_MCQ","P_KIQ_U","P_DIQ"]
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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

def load(name):
    path = os.path.join(OUT, name + ".xpt")
    if not os.path.exists(path):
        url = BASE.format(name)
        print("download", url)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(path, "wb").write(data)
        print(" ", len(data), "bytes")
    return pd.read_sas(path, format="xport")

dfs = {f: load(f) for f in FILES}
for f, d in dfs.items():
    print(f, d.shape, list(d.columns)[:8])

df = dfs["P_DEMO"][["SEQN","RIAGENDR","RIDAGEYR","WTMECPRP","SDMVSTRA","SDMVPSU"]].copy()
keep = {
 "P_CBC": ["SEQN","LBXHGB","LBXMCVSI"],
 "P_FERTIN": ["SEQN","LBXFER"],
 "P_HSCRP": ["SEQN","LBXHSCRP"],
 "P_BIOPRO": ["SEQN","LBXSCR","LBXSAL"],
 "P_BMX": ["SEQN","BMXBMI"],
 "P_COT": ["SEQN","LBXCOT"],
 "P_MCQ": ["SEQN","MCQ220","MCQ160B"],
 "P_KIQ_U": ["SEQN","KIQ022"],
 "P_DIQ": ["SEQN","DIQ010"],
}
for f, cols in keep.items():
    cols = [c for c in cols if c in dfs[f].columns]
    df = df.merge(dfs[f][cols], on="SEQN", how="left")

df["hb"] = df["LBXHGB"] * 10.0          # g/dL -> g/L
df["male"] = df["RIAGENDR"] == 1
# 2021 CKD-EPI creatinine (race-free)
scr = df["LBXSCR"]; k = np.where(df["male"], 0.9, 0.7)
a = np.where(df["male"], -0.302, -0.241)
df["egfr"] = (142 * np.minimum(scr/k,1)**a * np.maximum(scr/k,1)**-1.200
              * 0.9938**df["RIDAGEYR"] * np.where(df["male"],1,1.012))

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

def wquantile(x, w, q):
    i = np.argsort(x); x, w = np.asarray(x)[i], np.asarray(w)[i]
    cw = np.cumsum(w) - 0.5*w
    return np.interp(q, cw/np.sum(w), x)

def boot_ci(d, q=0.05, B=500):
    # cluster bootstrap: resample PSUs within strata (vectorized via row weights)
    x = d["hb"].to_numpy(); w = d["WTMECPRP"].to_numpy()
    psu_key = (d["SDMVSTRA"].astype(str) + "_" + d["SDMVPSU"].astype(str)).to_numpy()
    strata = d["SDMVSTRA"].to_numpy()
    uniq_psu = np.unique(psu_key)
    psu_index = {p: np.where(psu_key == p)[0] for p in uniq_psu}
    strata_psus = {s: [p for p in uniq_psu if strata[psu_index[p][0]] == s]
                   for s in np.unique(strata)}
    vals = []
    for _ in range(B):
        mult = np.zeros(len(x))
        for s, psus in strata_psus.items():
            for p in rng.choice(psus, size=len(psus), replace=True):
                mult[psu_index[p]] += 1
        vals.append(wquantile(x, w * mult, q))
    return np.percentile(vals, [5, 95])

rows = []
for label, mask_age in [("18-65", df.RIDAGEYR.between(18,65)),
                        ("66-80", df.RIDAGEYR.between(66,80)),
                        ("66-74", df.RIDAGEYR.between(66,74)),
                        ("75-80", df.RIDAGEYR.between(75,80))]:
    for sex, smask in [("men", df.male), ("women", ~df.male)]:
        cutoff = 130 if sex=="men" else 120
        all_ = df[mask_age & smask & df.hb.notna()]
        h = df[mask_age & smask & healthy(df)]
        if len(h) == 0:
            continue
        p5 = wquantile(h.hb, h.WTMECPRP, 0.05)
        lo, hi = boot_ci(h) if len(h) >= 100 else (np.nan, np.nan)
        rows.append(dict(age=label, sex=sex, n_all=len(all_), n_healthy=len(h),
            pct_all_below_cutoff=100*np.average(all_.hb<cutoff, weights=all_.WTMECPRP),
            pct_healthy_below_cutoff=100*np.average(h.hb<cutoff, weights=h.WTMECPRP),
            healthy_p5=p5, ci90_lo=lo, ci90_hi=hi,
            healthy_median=wquantile(h.hb, h.WTMECPRP, 0.5)))
        print(rows[-1])

res = pd.DataFrame(rows)
res.to_csv(os.path.join(RESULTS, "01_ferritin_single_cycle_results.csv"), index=False)
print("\n", res.to_string(index=False))

# sensitivities for 66-80
print("\nSensitivities 66-80 healthy p5 (weighted):")
for name, kw in [("primary", {}), ("no BMI excl", {"bmi": False}),
                 ("+diabetes excl", {"diabetes": True})]:
    for sex, smask in [("men", df.male), ("women", ~df.male)]:
        h = df[df.RIDAGEYR.between(66,80) & smask & healthy(df, **kw)]
        print(name, sex, "n=", len(h),
              "p5=", round(wquantile(h.hb, h.WTMECPRP, 0.05),1) if len(h) else None)
