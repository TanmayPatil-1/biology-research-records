#!/usr/bin/env python3
"""Colchicine (Lodoco) label potential pools vs CAD / trial pools, NHANES.

Headline estimand: label pool under a stricter-than-literal >=3-of-5
risk-factor reading of the undefined "multiple risk factors" arm.
>=2 is a labelled maximum sensitivity only; hsCRP is a conditional
appendix sensitivity in the CSV, not plotted as a co-headline.

Aggregates only. Reads NHANES XPT files from a scratch directory (see
download_data.py); writes aggregate CSVs + figure to an output directory.
Survey-weighted totals and ratios with Taylor-linearised SEs over
SDMVSTRA/SDMVPSU. Adults >=20 with real MEC weight (W>1; SAS-missing weights are ~5e-79 and must not pass).
"""
import argparse, json, os
import numpy as np
import pandas as pd

STATINS = ["ATORVASTATIN", "ROSUVASTATIN", "SIMVASTATIN", "PRAVASTATIN",
           "LOVASTATIN", "FLUVASTATIN", "PITAVASTATIN"]

def rd(scratch, f, cols):
    return pd.read_sas(os.path.join(scratch, f), format="xport")[cols]

def load(scratch, cycle):
    if cycle == "2017-Mar2020":
        p, wcol = "P_", "WTMECPRP"
        demo = rd(scratch, "P_DEMO.xpt", ["SEQN", "RIAGENDR", "RIDAGEYR", wcol, "SDMVPSU", "SDMVSTRA"])
        parts = [rd(scratch, "P_MCQ.xpt", ["SEQN", "MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"]),
                 rd(scratch, "P_BPQ.xpt", ["SEQN", "BPQ020", "BPQ080"]),
                 rd(scratch, "P_DIQ.xpt", ["SEQN", "DIQ010"]),
                 rd(scratch, "P_SMQ.xpt", ["SEQN", "SMQ040"]),
                 rd(scratch, "P_BMX.xpt", ["SEQN", "BMXBMI"]),
                 rd(scratch, "P_HSCRP.xpt", ["SEQN", "LBXHSCRP"]),
                 rd(scratch, "P_BIOPRO.xpt", ["SEQN", "LBXSCR"])]
    else:
        wcol = "WTMEC2YR"
        demo = rd(scratch, "DEMO_L.xpt", ["SEQN", "RIAGENDR", "RIDAGEYR", wcol, "SDMVPSU", "SDMVSTRA"])
        parts = [rd(scratch, "MCQ_L.xpt", ["SEQN", "MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"]),
                 rd(scratch, "BPQ_L.xpt", ["SEQN", "BPQ020", "BPQ080"]),
                 rd(scratch, "DIQ_L.xpt", ["SEQN", "DIQ010"]),
                 rd(scratch, "SMQ_L.xpt", ["SEQN", "SMQ040"]),
                 rd(scratch, "BMX_L.xpt", ["SEQN", "BMXBMI"]),
                 rd(scratch, "HSCRP_L.xpt", ["SEQN", "LBXHSCRP"])]
    df = demo.rename(columns={wcol: "W"})
    for x in parts:
        df = df.merge(x, on="SEQN", how="left")
    if cycle == "2017-Mar2020":
        rx = pd.read_sas(os.path.join(scratch, "P_RXQ_RX.xpt"), format="xport")
        rx["drug"] = rx["RXDDRUG"].apply(
            lambda v: v.decode(errors="ignore") if isinstance(v, bytes) else str(v)).str.upper()
        g = rx.groupby("SEQN")["drug"].apply(list)
        df["statin"] = df.SEQN.map(lambda s: any(any(st in d for st in STATINS) for d in g.get(s, [])))
        df["colch"] = df.SEQN.map(lambda s: any("COLCHICINE" in d for d in g.get(s, [])))
        scr, female = df.LBXSCR, df.RIAGENDR == 2
        k = np.where(female, 0.7, 0.9); a = np.where(female, -0.241, -0.302)
        df["egfr"] = (142 * np.minimum(scr / k, 1) ** a * np.maximum(scr / k, 1) ** -1.200
                      * 0.9938 ** df.RIDAGEYR * np.where(female, 1.012, 1))
    df = df[(df.RIDAGEYR >= 20) & (df.W > 1)].copy()
    yes = lambda s: s == 1
    df["CAD"] = yes(df.MCQ160C) | yes(df.MCQ160D) | yes(df.MCQ160E)
    df["ASCVD"] = df.CAD | yes(df.MCQ160F)
    df["htn"] = yes(df.BPQ020); df["chol"] = yes(df.BPQ080); df["diab"] = yes(df.DIQ010)
    df["smoke"] = df.SMQ040.isin([1, 2]); df["obese"] = df.BMXBMI >= 30
    df["rfn"] = df[["htn", "chol", "diab", "smoke", "obese"]].sum(axis=1)
    return df

def design_var(df, z):
    """Taylor variance of sum(z) under stratified PSU design."""
    t = pd.DataFrame({"h": df.SDMVSTRA.values, "psu": df.SDMVPSU.values, "z": z})
    psu = t.groupby(["h", "psu"])["z"].sum().reset_index()
    var = 0.0
    for _, grp in psu.groupby("h"):
        n = len(grp)
        if n > 1:
            var += n / (n - 1) * float(((grp.z - grp.z.mean()) ** 2).sum())
    return var

def total(df, mask):
    m = mask.fillna(False).astype(float).values
    est = float((df.W.values * m).sum())
    se = float(np.sqrt(design_var(df, df.W.values * m)))
    return int(m.sum()), est / 1e6, se / 1e6

def ratio(df, num, den):
    a = num.fillna(False).astype(float).values
    b = den.fillna(False).astype(float).values
    A = float((df.W.values * a).sum()); B = float((df.W.values * b).sum())
    R = A / B
    z = df.W.values * (a - R * b) / B
    se = float(np.sqrt(design_var(df, z)))
    return int(a.sum()), R, se

def pools(df, cycle):
    rows = []
    def add(name, mask, denom=None):
        n, m, se = total(df, mask)
        row = dict(cycle=cycle, definition=name, n=n, millions=round(m, 4),
                   se_millions=round(se, 4), pct_of_denom="", se_pp="", denom="")
        if denom is not None:
            _, r, rse = ratio(df, mask, denom)
            row.update(pct_of_denom=round(100 * r, 3), se_pp=round(100 * rse, 3))
        rows.append(row)
        return mask
    cad, asc = df.CAD, df.ASCVD
    lab2 = asc | (df.rfn >= 2); lab3 = asc | (df.rfn >= 3); lab4 = asc | (df.rfn >= 4)
    add("CAD pool, guideline-eligible upper bound (self-report CHD/angina/MI, age>=20)", cad)
    add("ASCVD pool (CAD or stroke)", asc)
    add("Label pool ASCVD or >=2 of 5 RF", lab2)
    add("Label pool ASCVD or >=3 of 5 RF", lab3)
    add("Label pool ASCVD or >=4 of 5 RF", lab4)
    add("Label alt RF set ASCVD or >=2 of 3 (HTN/diabetes/told high chol)",
        asc | (df[["htn", "diab", "chol"]].sum(axis=1) >= 2))
    add("Label age>=50 and (ASCVD or >=2 RF)", (df.RIDAGEYR >= 50) & lab2)
    add("Primary-prevention label-only (no ASCVD, >=2 RF)", (~asc) & (df.rfn >= 2), lab2)
    add("Primary-prevention label-only (no ASCVD, >=3 RF)", (~asc) & (df.rfn >= 3), lab3)
    for nm, lab in [("label>=2 / CAD", lab2), ("label>=3 / CAD", lab3), ("label>=4 / CAD", lab4)]:
        _, r, rse = ratio(df, lab, cad)
        rows.append(dict(cycle=cycle, definition=f"Ratio {nm}", n=int(lab.sum()),
                         millions=round(r, 4), se_millions=round(rse, 4),
                         pct_of_denom="", se_pp="", denom="ratio (millions column = ratio)"))
    cad_h = cad & df.LBXHSCRP.notna()
    add("CAD with hsCRP measured (denominator)", cad_h)
    add("CAD hsCRP>=2 mg/L", cad & (df.LBXHSCRP >= 2), cad_h)
    add("CAD hsCRP<2 mg/L", cad & (df.LBXHSCRP < 2), cad_h)
    add("CAD hsCRP 2-10 mg/L (excl. acute-phase >10)", cad & df.LBXHSCRP.between(2, 10), cad_h)
    if cycle == "2017-Mar2020":
        add("CAD on statin", cad & df.statin)
        lod = cad & df.RIDAGEYR.between(35, 82) & df.statin & (df.MCQ160B != 1) & (df.egfr >= 50)
        add("LoDoCo2-like approx (CAD 35-82, statin, no HF, eGFR>=50)", lod)
        lod_h = lod & df.LBXHSCRP.notna()
        add("LoDoCo2-like with hsCRP measured (denominator)", lod_h)
        add("LoDoCo2-like + hsCRP>=2", lod & (df.LBXHSCRP >= 2), lod_h)
        add("LoDoCo2-like + hsCRP<2", lod & (df.LBXHSCRP < 2), lod_h)
        add("CAD reporting colchicine Rx (any indication)", cad & df.colch, cad)
        for nm, lab in [("label>=2 / LoDoCo2-like", lab2), ("label>=3 / LoDoCo2-like", lab3)]:
            _, r, rse = ratio(df, lab, lod)
            rows.append(dict(cycle=cycle, definition=f"Ratio {nm}", n=int(lab.sum()),
                             millions=round(r, 4), se_millions=round(rse, 4),
                             pct_of_denom="", se_pp="", denom="ratio (millions column = ratio)"))
    return rows

def figure(rows, path):
    """Single-panel headline figure.

    The >=3-of-5 stress-test pool is the headline (solid, labelled
    HEADLINE). >=2 (maximum reading) and >=4 (strict reading) are
    grey hatched sensitivities, labelled as such in text so the
    distinction does not depend on colour. hsCRP is deliberately
    not plotted: it is a conditional sensitivity, not a gate.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    r = {(x["cycle"], x["definition"]): x for x in rows}
    c = "2017-Mar2020"
    # (label, csv key, colour, hatch, edge width)
    spec = [
        ("SENSITIVITY, maximum reading:\nlabel pool, >=2 of 5 RF",
         "Label pool ASCVD or >=2 of 5 RF", "#BDBDBD", "///", 0.8),
        ("of which, HEADLINE pool:\nprimary-prevention label-only\n(no ASCVD, >=3 of 5 RF)",
         "Primary-prevention label-only (no ASCVD, >=3 RF)", "#DD8452", "..", 1.2),
        ("HEADLINE stress test:\nlabel pool, >=3 of 5 RF",
         "Label pool ASCVD or >=3 of 5 RF", "#C44E52", "", 2.2),
        ("SENSITIVITY, strict reading:\nlabel pool, >=4 of 5 RF",
         "Label pool ASCVD or >=4 of 5 RF", "#BDBDBD", "///", 0.8),
        ("ASCVD pool (CAD or stroke)",
         "ASCVD pool (CAD or stroke)", "#7FA8C9", "", 0.8),
        ("CAD pool (guideline-eligible\nupper bound)",
         "CAD pool, guideline-eligible upper bound (self-report CHD/angina/MI, age>=20)",
         "#4C72B0", "", 0.8),
        ("LoDoCo2-like approximate pool",
         "LoDoCo2-like approx (CAD 35-82, statin, no HF, eGFR>=50)",
         "#4C72B0", "..", 0.8),
    ]
    labels = [x[0] for x in spec]
    vals = [r[(c, x[1])]["millions"] for x in spec]
    errs = [1.96 * r[(c, x[1])]["se_millions"] for x in spec]
    fig, ax = plt.subplots(figsize=(11, 5.2))
    for i, ((_, _, col, hatch, lw), v, e) in enumerate(zip(spec, vals, errs)):
        ax.barh(i, v, xerr=e, color=col, hatch=hatch, height=0.62,
                edgecolor="black", linewidth=lw, error_kw={"capsize": 3})
        ax.text(v + e + 1.5, i, f"{v:.1f}M", va="center", fontsize=10,
                fontweight="bold" if "HEADLINE" in labels[i] else "normal")
    ax.set_yticks(range(len(labels)), labels, fontsize=9)
    ax.set_xlim(0, 125)
    ax.set_xlabel("Survey-weighted potential pool, millions of US adults aged 20+ "
                  "(NHANES 2017-Mar2020; bars = estimate, whiskers = 95% CI)")
    ax.set_title("Potential pools only - not eligible, prescribed, covered, or "
                 "expected to benefit\nHeadline: >=3-of-5 stress test; "
                 ">=2 maximum and >=4 strict readings are sensitivities",
                 fontsize=11, fontweight="bold")
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    plt.close(fig)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    os.makedirs(os.path.join(args.out, "results"), exist_ok=True)
    os.makedirs(os.path.join(args.out, "figures"), exist_ok=True)
    rows = []
    for cycle in ["2017-Mar2020", "2021-23"]:
        rows += pools(load(args.scratch, cycle), cycle)
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(args.out, "results", "colchicine_pools.csv"), index=False)
    figure(rows, os.path.join(args.out, "figures", "fig1_colchicine_pools.png"))
    print(out.to_string(index=False))

if __name__ == "__main__":
    main()
