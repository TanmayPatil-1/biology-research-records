#!/usr/bin/env python3
"""03 — Pooled no-ferritin + MCV-proxy variant (headline preliminary result).

PRELIMINARY — see ../README.md. Heterogeneity/weights/design-variance
replication is in scripts 04-13; this script is the original raw-weight run.
Ferritin in NHANES 2015-16 & 2021-23 was measured only in children + women
12-49, so Braat-style ferritin pooling across cycles is impossible
(verified by script 02: healthy n unchanged). Fallback declared before
running: pool 3 cycles WITHOUT ferritin exclusion (all other healthy
exclusions retained), plus an MCV>=80 variant as an iron-deficiency proxy
(a proxy, not a substitute for ferritin), and quantify ferritin-exclusion
bias within 2017-20 (with vs without). Also prints per-cycle 66-80 p5
values — note the unexplained heterogeneity / 2021-23 reversal.
Weights: MEC weights pooled RAW (original scheme); CDC duration-pooled
weights + full-design variance are in scripts 05, 06 and 13.
Bootstrap: PSUs resampled within cycle-specific strata, B=1000.
Data: run download_nhanes.py first (or set NHANES_DATA_DIR)."""
import os, tempfile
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
rng = np.random.default_rng(20261229)
CYCLES = [("2015-16", "_I", "WTMEC2YR"), ("2017-20", "P_", "WTMECPRP"),
          ("2021-23", "_L", "WTMEC2YR")]

def load(prefix, comp):
    name = prefix + comp if prefix == "P_" else comp + prefix
    return pd.read_sas(os.path.join(OUT, name + ".xpt"), format="xport")

frames = []
for label, affix, wtcol in CYCLES:
    demo = load(affix, "DEMO")
    df = demo[["SEQN", "RIAGENDR", "RIDAGEYR", "SDMVSTRA", "SDMVPSU"]].copy()
    df["wt"] = demo[wtcol]
    keep = {"CBC": ["SEQN", "LBXHGB", "LBXMCVSI"], "FERTIN": ["SEQN", "LBXFER"],
            "HSCRP": ["SEQN", "LBXHSCRP"], "BIOPRO": ["SEQN", "LBXSCR"],
            "BMX": ["SEQN", "BMXBMI"], "COT": ["SEQN", "LBXCOT"],
            "MCQ": ["SEQN", "MCQ220", "MCQ160B"], "KIQ_U": ["SEQN", "KIQ022"],
            "DIQ": ["SEQN", "DIQ010"]}
    for comp, cols in keep.items():
        d = load(affix, comp)
        df = df.merge(d[[c for c in cols if c in d.columns]], on="SEQN", how="left")
    df["cycle"] = label
    frames.append(df)
df = pd.concat(frames, ignore_index=True)
df["hb"] = df["LBXHGB"] * 10.0
df["male"] = df["RIAGENDR"] == 1
scr = df["LBXSCR"]; k = np.where(df["male"], 0.9, 0.7)
a = np.where(df["male"], -0.302, -0.241)
df["egfr"] = (142 * np.minimum(scr/k, 1)**a * np.maximum(scr/k, 1)**-1.200
              * 0.9938**df["RIDAGEYR"] * np.where(df["male"], 1, 1.012))

def healthy(d, ferritin=False, mcv=False):
    m = (d["hb"].notna() & d["LBXHSCRP"].notna() & (d["LBXHSCRP"] <= 5)
         & (d["egfr"] >= 60) & (d["LBXCOT"].fillna(0) < 3)
         & (d["MCQ220"] != 1) & (d["MCQ160B"] != 1) & (d["KIQ022"] != 1)
         & d["BMXBMI"].between(18.5, 29.999))
    if ferritin:
        m &= (d["LBXFER"].notna() & (d["LBXFER"] >= 15)
              & np.where(d["male"], d["LBXFER"] <= 200, d["LBXFER"] <= 150))
    if mcv:
        m &= (d["LBXMCVSI"] >= 80)
    return m

def wq(x, w, q=0.05):
    x = np.asarray(x, float); w = np.asarray(w, float)
    i = np.argsort(x); x, w = x[i], w[i]
    return float(np.interp(q, (np.cumsum(w) - 0.5*w)/np.sum(w), x))

def boot(d, B=1000):
    x = d["hb"].to_numpy(); w = d["wt"].to_numpy()
    strata = (d["cycle"] + "_" + d["SDMVSTRA"].astype(str)).to_numpy()
    psu = (strata + "_" + d["SDMVPSU"].astype(str)).to_numpy()
    pidx = {p: np.where(psu == p)[0] for p in np.unique(psu)}
    sp = {}
    for p, idx in pidx.items():
        sp.setdefault(strata[idx[0]], []).append(p)
    vals = np.empty(B)
    for b in range(B):
        mult = np.zeros(len(x))
        for psus in sp.values():
            for p in rng.choice(psus, size=len(psus), replace=True):
                mult[pidx[p]] += 1
        vals[b] = wq(x, w*mult)
    return vals

def report(tag, d, **kw):
    print(f"\n== {tag} ==")
    boots = {}
    for age, am in [("18-65", d.RIDAGEYR.between(18, 65)),
                    ("66-80", d.RIDAGEYR.between(66, 80))]:
        for sex, sm in [("men", d.male), ("women", ~d.male)]:
            h = d[am & sm & healthy(d, **kw)]
            bv = boot(h); boots[(age, sex)] = bv
            lo, hi = np.percentile(bv, [5, 95])
            print(f"{age} {sex}: n_healthy={len(h)} p5={wq(h.hb,h.wt):.1f} "
                  f"90%CI[{lo:.1f},{hi:.1f}] median={wq(h.hb,h.wt,0.5):.1f} "
                  f"pct_healthy_below_cutoff={100*np.average(h.hb<(130 if sex=='men' else 120),weights=h.wt):.1f}%")
    for age in ["18-65", "66-80"]:
        g = boots[(age, "men")] - boots[(age, "women")]
        print(f"sex gap {age}: 90%CI [{np.percentile(g,5):.1f},{np.percentile(g,95):.1f}]")

report("POOLED 3 cycles, NO ferritin exclusion", df)
report("POOLED 3 cycles, no ferritin + MCV>=80", df, mcv=True)
report("2017-20 only, NO ferritin (bias check vs first version with-ferritin)", df[df.cycle == "2017-20"])
print("\nPer-cycle no-ferritin p5 66-80:")
for cyc in ["2015-16", "2017-20", "2021-23"]:
    for sex, sm in [("men", df.male), ("women", ~df.male)]:
        h = df[(df.cycle == cyc) & df.RIDAGEYR.between(66, 80) & sm & healthy(df)]
        print(cyc, sex, "n=", len(h), "p5=", round(wq(h.hb, h.wt), 1))
