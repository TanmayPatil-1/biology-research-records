#!/usr/bin/env python3
"""Wounded cognition companion appendix (not a finding): NHANES 2011-14, age 60+.
Downloads public NHANES XPT files from CDC, fits survey-weighted models with
PSU-cluster sandwich SEs, writes aggregate results CSV. No row-level output.
Interview order changed between cycles (end 2011-12, beginning 2013-14) and is
confounded with cycle; see appendix-cognition.md wound paragraph."""
import os, sys, urllib.request
import numpy as np, pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.environ.get("COGNITION_DATA_DIR", os.path.join(ROOT, "data_cognition_scratch"))
OUT = os.environ.get("COGNITION_OUT_CSV", os.path.join(ROOT, "results", "cognition-appendix.csv"))
FILES = [(2011, "G"), (2013, "H")]
STEMS = ["DEMO", "FASTQX", "CFQ", "HUQ", "DIQ"]

def fetch():
    os.makedirs(DATA, exist_ok=True)
    for year, suf in FILES:
        for stem in STEMS:
            name = f"{stem}_{suf}.xpt"
            path = os.path.join(DATA, name)
            if not os.path.exists(path):
                url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}"
                urllib.request.urlretrieve(url, path)

def load():
    frames = []
    for year, suf in FILES:
        merged = None
        for stem in STEMS:
            d = pd.read_sas(os.path.join(DATA, f"{stem}_{suf}.xpt"), format="xport")
            num = d.select_dtypes("number").columns
            d[num] = d[num].mask(d[num].abs() < 1e-30, 0.0)
            d.columns = [c.upper() for c in d.columns]
            merged = d if merged is None else merged.merge(d, on="SEQN", how="outer", suffixes=("", "_dup"))
        merged["CYCLE"] = suf
        frames.append(merged)
    return pd.concat(frames, ignore_index=True)

def wls(df, y, xcols):
    d = df.dropna(subset=[y] + xcols + ["W"]).copy()
    X = np.column_stack([np.ones(len(d))] + [d[c].values.astype(float) for c in xcols])
    yv = d[y].values.astype(float); w = d["W"].values.astype(float)
    XtW = X.T * w; XtWX = XtW @ X
    beta = np.linalg.solve(XtWX, XtW @ yv)
    resid = yv - X @ beta
    bread = np.linalg.inv(XtWX)
    score = X * (w * resid)[:, None]
    codes = pd.factorize(d["PSU"])[0]
    meat = np.zeros_like(XtWX)
    for k in range(codes.max() + 1):
        s = score[codes == k].sum(axis=0); meat += np.outer(s, s)
    G = codes.max() + 1
    cov = bread @ meat @ bread * (G / (G - 1))
    se = np.sqrt(np.diag(cov))
    names = ["const"] + xcols
    return {n: {"beta": float(beta[i]), "se": float(se[i]),
                "p": float(2 * stats.t.sf(abs(beta[i] / se[i]), G - 1)),
                "lo": float(beta[i] - 1.96 * se[i]), "hi": float(beta[i] + 1.96 * se[i])}
            for i, n in enumerate(names)}, len(d)

def wmean(df, y):
    out = {}
    for s, g in df.dropna(subset=[y]).groupby("SESN"):
        out[int(s)] = (int(len(g)), float(np.average(g[y], weights=g["W"])))
    return out

ADJ = ["AGE", "FEM", "PIR", "EDU1", "EDU2", "EDU3", "EDU4", "RACE1", "RACE2", "RACE4", "RACE6", "RACE7"]

def main():
    fetch()
    cog = load()
    cog = cog.rename(columns={"PHDSESN": "SESN", "WTMEC2YR": "W0", "SDMVPSU": "PSU0", "SDMVSTRA": "STRA"})
    cog["W"] = cog["W0"] / 2
    cog["PSU"] = cog["CYCLE"].astype(str) + "_" + cog["STRA"].astype(str) + "_" + cog["PSU0"].astype(str)
    cog["AFT"] = (cog["SESN"] == 1).astype(float); cog["EVE"] = (cog["SESN"] == 2).astype(float)
    cog["NONMORN"] = (cog["SESN"] > 0).astype(float)
    cog["AGE"] = cog["RIDAGEYR"]; cog["FEM"] = (cog["RIAGENDR"] == 2).astype(float)
    cog["PIR"] = cog["INDFMPIR"]
    for v in [1, 2, 3, 4]: cog[f"EDU{v}"] = (cog["DMDEDUC2"] == v).astype(float)
    for v in [1, 2, 4, 6, 7]: cog[f"RACE{v}"] = (cog["RIDRETH3"] == v).astype(float)
    cog.loc[cog["DMDEDUC2"].isin([7, 9]), ["EDU1", "EDU2", "EDU3", "EDU4"]] = np.nan
    cog = cog[(cog["AGE"] >= 60) & cog["SESN"].isin([0, 1, 2])].copy()
    for c in ["CFDCST1", "CFDCST2", "CFDCST3", "CFDCSR", "CFDAST", "CFDDS"]:
        cog.loc[cog[c] > 200, c] = np.nan
    cog["CERAD_TOT"] = cog[["CFDCST1", "CFDCST2", "CFDCST3"]].sum(axis=1, min_count=3)
    cog["CYC_H"] = (cog["CYCLE"] == "H").astype(float)
    cog["NONMORN_X_H"] = cog["NONMORN"] * cog["CYC_H"]
    cog["AGE2"] = ((cog["AGE"] - 70) / 10) ** 2
    cog["FASTHRS"] = cog["PHAFSTHR"] + cog["PHAFSTMN"] / 60
    cog["SPANISH"] = (cog["CFALANG"] == 2).astype(float)
    tests = {"CERAD_TOT": "CERAD immediate total /30", "CFDCSR": "CERAD delayed /10",
             "CFDAST": "Animal fluency", "CFDDS": "DSST /133"}
    zs = []
    for y in tests:
        cog["z_" + y] = (cog[y] - cog[y].mean()) / cog[y].std(); zs.append("z_" + y)
    cog["ZCOMP"] = cog[zs].mean(axis=1)
    d = cog.dropna(subset=["ZCOMP"]).sort_values("ZCOMP")
    cw = np.cumsum(d["W"]) / d["W"].sum()
    q25 = float(d["ZCOMP"].iloc[np.searchsorted(cw, 0.25)])
    cog["LOWCOG"] = (cog["ZCOMP"] <= q25).astype(float)
    cog.loc[cog["ZCOMP"].isna(), "LOWCOG"] = np.nan
    rows = []
    def add(outcome, contrast, est, n, note="wounded companion; interview order confounded with cycle"):
        rows.append({"outcome": outcome, "contrast": contrast, "estimate": round(est["beta"], 6),
                     "ci_lo": round(est["lo"], 6), "ci_hi": round(est["hi"], 6),
                     "p": round(est["p"], 6), "analytic_n": n, "note": note})
    print("cohort", len(cog), cog.groupby("SESN").size().to_dict())
    for y, label in tests.items():
        sd = float(cog[y].std()); crude = wmean(cog, y)
        print(y, "observed", int(cog[y].notna().sum()), "crude", crude, "sd", round(sd, 4))
        b2, n2 = wls(cog, y, ["AFT", "EVE", "CYC_H"] + ADJ)
        b3, _ = wls(cog, y, ["NONMORN", "CYC_H"] + ADJ)
        add(label, "adjusted afternoon vs morning", b2["AFT"], n2)
        add(label, "adjusted evening vs morning", b2["EVE"], n2)
        add(label, "adjusted non-morning vs morning", b3["NONMORN"], n2)
        add(label, "adjusted non-morning vs morning (SD units, unweighted sample SD denominator)",
            {"beta": b3["NONMORN"]["beta"] / sd, "lo": b3["NONMORN"]["lo"] / sd,
             "hi": b3["NONMORN"]["hi"] / sd, "p": b3["NONMORN"]["p"]}, n2)
        for cyc, lab in [("G", "2011-12 cognition at end of interview"), ("H", "2013-14 cognition at beginning of interview")]:
            bb, nn = wls(cog[cog["CYCLE"] == cyc], y, ["NONMORN"] + ADJ)
            add(label, f"adjusted non-morning vs morning, {lab} (stratified model)", bb["NONMORN"], nn)
        bi, ni = wls(cog, y, ["NONMORN", "CYC_H", "NONMORN_X_H"] + ADJ)
        add(label, "cycle interaction non-morning x 2013-14 (pooled interaction model)", bi["NONMORN_X_H"], ni)
        bf, nf = wls(cog, y, ["AFT", "EVE", "CYC_H", "AGE2", "FASTHRS", "SPANISH"] + ADJ)
        add(label, "adjusted afternoon vs morning plus age-squared fasting language", bf["AFT"], nf)
    for y, label, scale in [("LOWCOG", "Bottom-quartile composite (sample-defined, not a clinical cutoff), percentage points", 100),
                            ("ZCOMP", "Composite z", 1)]:
        b2, n2 = wls(cog, y, ["AFT", "EVE", "CYC_H"] + ADJ)
        b3, _ = wls(cog, y, ["NONMORN", "CYC_H"] + ADJ)
        for contrast, est in [("adjusted afternoon vs morning", b2["AFT"]),
                              ("adjusted evening vs morning", b2["EVE"]),
                              ("adjusted non-morning vs morning", b3["NONMORN"])]:
            add(label, contrast, {k: (v * scale if k in ("beta", "lo", "hi") else v) for k, v in est.items()}, n2)
        print(y, "observed", int(cog[y].notna().sum()), "analytic", n2, "crude", wmean(cog, y))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT, index=False)
    print("wrote", OUT, len(rows), "rows")

if __name__ == "__main__":
    main()
