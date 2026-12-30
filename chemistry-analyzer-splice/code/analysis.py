#!/usr/bin/env python3
"""Recompute the chemistry-analyzer splice consequence table from public NHANES files.

Downloads DEMO/BIOPRO for 2013-14 (H), 2015-16 (I), 2017-18 (J) from CDC into a
scratch directory outside the package, then writes aggregate results only.
No participant-level data are written to the package.

Adults aged 20+, MEC weights (WTMEC2YR; halved when pooling 2013-16),
Taylor-linearised SEs over cycle-unique SDMVSTRA strata / SDMVPSU PSUs,
computed on each analyte's non-missing domain subset.

2017-18 values are shown naive (as published) and backward-adjusted to the
pre-2017 Beckman DxC scale with CDC's bridging equations (BIOPRO_J
documentation): DxC = a * Cobas + b, except ALP which is log10-log10.
Equation uncertainty is NOT propagated.
"""
import argparse
import math
import os
import sys
import urllib.request

import numpy as np
import pandas as pd

BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"
CYCLES = [("2013-14", 2013, "H"), ("2015-16", 2015, "I"), ("2017-18", 2017, "J")]

# analyte: (BIOPRO variable, cutoff for "% above", backward equation or None)
ANALYTES = {
    "AST": ("LBXSASSI", 40, lambda x: 1.018 * x + 3.762),
    "ALT": ("LBXSATSI", 40, lambda x: 1.013 * x + 2.688),
    "ALP": ("LBXSAPSI", 120, lambda x: 10 ** (1.001 * np.log10(x) - 0.04294)),
    "GGT": ("LBXSGTSI", 60, lambda x: 0.8042 * x + 2.363),
    "LDH": ("LBXSLDSI", 250, lambda x: 0.8568 * x + 2.062),
}

# Headline values asserted at the end (percent / U/L, reported rounding).
EXPECTED = {
    ("AST", "pct_above_cutoff", "2013-16"): 5.36,
    ("AST", "pct_above_cutoff", "2017-18_naive"): 4.44,
    ("AST", "pct_above_cutoff", "2017-18_backward_adjusted"): 6.51,
    ("AST", "geometric_mean", "2013-16"): 23.88,
    ("AST", "geometric_mean", "2017-18_naive"): 20.34,
    ("AST", "geometric_mean", "2017-18_backward_adjusted"): 24.66,
    ("ALT", "geometric_mean", "2013-16"): 22.36,
    ("ALT", "geometric_mean", "2017-18_naive"): 19.45,
    ("ALT", "geometric_mean", "2017-18_backward_adjusted"): 22.71,
    ("ALT", "pct_above_cutoff", "2013-16"): 9.79,
    ("ALT", "pct_above_cutoff", "2017-18_naive"): 9.64,
    ("ALT", "pct_above_cutoff", "2017-18_backward_adjusted"): 11.87,
    ("ALP", "pct_above_cutoff", "2013-16"): 1.92,
    ("ALP", "pct_above_cutoff", "2017-18_naive"): 5.04,
    ("ALP", "pct_above_cutoff", "2017-18_backward_adjusted"): 2.80,
    ("GGT", "pct_above_cutoff", "2013-16"): 6.20,
    ("GGT", "pct_above_cutoff", "2017-18_naive"): 7.69,
    ("GGT", "pct_above_cutoff", "2017-18_backward_adjusted"): 6.04,
    ("LDH", "pct_above_cutoff", "2013-16"): 0.28,
    ("LDH", "pct_above_cutoff", "2017-18_naive"): 1.16,
    ("LDH", "pct_above_cutoff", "2017-18_backward_adjusted"): 0.31,
}


def download(scratch):
    paths = {}
    for label, year, suffix in CYCLES:
        for stem in ("DEMO", "BIOPRO"):
            name = f"{stem}_{suffix}"
            dest = os.path.join(scratch, name + ".xpt")
            if not os.path.exists(dest):
                url = BASE.format(year=year, name=name)
                print(f"downloading {url}")
                urllib.request.urlretrieve(url, dest)
            paths[(label, stem)] = dest
    return paths


def load_cycles(paths):
    frames = {}
    for label, _year, _suffix in CYCLES:
        demo = pd.read_sas(paths[(label, "DEMO")], format="xport")
        bio = pd.read_sas(paths[(label, "BIOPRO")], format="xport")
        keep_demo = ["SEQN", "RIDAGEYR", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]
        df = demo[keep_demo].merge(bio, on="SEQN", how="inner")
        df = df[df["RIDAGEYR"] >= 20].copy()
        df["cycle"] = label
        df["stratum"] = label + "_" + df["SDMVSTRA"].astype(str)
        frames[label] = df
    pooled = pd.concat([frames["2013-14"], frames["2015-16"]], ignore_index=True)
    pooled["weight"] = pooled["WTMEC2YR"] / 2.0  # 4-year weight
    post = frames["2017-18"].copy()
    post["weight"] = post["WTMEC2YR"]
    return pooled, post, frames


def weighted_mean_se(df, y):
    """Survey-weighted mean of y with Taylor-linearised SE (domain subset)."""
    d = df[np.isfinite(y)].copy()
    yv = np.asarray(y[np.isfinite(y)], dtype=float)
    w = d["weight"].to_numpy(dtype=float)
    theta = float(np.sum(w * yv) / np.sum(w))
    z = w * (yv - theta) / np.sum(w)  # linearised variable
    d = d.assign(z=z)
    var = 0.0
    for _stratum, grp in d.groupby("stratum"):
        psu_totals = grp.groupby("SDMVPSU")["z"].sum().to_numpy()
        n = len(psu_totals)
        if n > 1:
            var += n / (n - 1) * float(np.sum((psu_totals - psu_totals.mean()) ** 2))
    return theta, math.sqrt(var), len(d)


def estimate(df, values, cutoff):
    v = values.to_numpy(dtype=float)
    indicator = np.where(np.isfinite(v), (v > cutoff).astype(float), np.nan)
    pct, pct_se, n = weighted_mean_se(df, indicator)
    log_mean, log_se, _ = weighted_mean_se(df, np.log(values.to_numpy(dtype=float)))
    gm = math.exp(log_mean)
    return {
        "n": n,
        "pct_above_cutoff": 100 * pct,
        "pct_se": 100 * pct_se,
        "geometric_mean": gm,
        "geometric_mean_se_approx": gm * log_se,  # delta method on log scale
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", required=True, help="dir for downloaded XPT (outside package)")
    ap.add_argument("--out", required=True, help="output results CSV (aggregates only)")
    args = ap.parse_args()
    os.makedirs(args.scratch, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    pooled, post, frames = load_cycles(download(args.scratch))
    rows = []
    for analyte, (var, cutoff, backward) in ANALYTES.items():
        periods = {
            "2013-16": (pooled, pooled[var]),
            "2017-18_naive": (post, post[var]),
            "2017-18_backward_adjusted": (post, backward(post[var].astype(float))),
        }
        for period, (df, values) in periods.items():
            est = estimate(df, values.astype(float), cutoff)
            rows.append({"analyte": analyte, "variable": var, "cutoff_U_L": cutoff,
                         "period": period, **{k: round(v, 4) if isinstance(v, float) else v
                                               for k, v in est.items()}})
        # per-cycle AST-style check rows for every analyte (pre-period variation)
        for label in ("2013-14", "2015-16"):
            df = frames[label].copy()
            df["weight"] = df["WTMEC2YR"]
            est = estimate(df, df[var].astype(float), cutoff)
            rows.append({"analyte": analyte, "variable": var, "cutoff_U_L": cutoff,
                         "period": label, **{k: round(v, 4) if isinstance(v, float) else v
                                              for k, v in est.items()}})

    out = pd.DataFrame(rows)
    out.to_csv(args.out, index=False)
    print(out.to_string(index=False))

    failures = []
    for (analyte, metric, period), expected in EXPECTED.items():
        got = out[(out.analyte == analyte) & (out.period == period)][metric].iloc[0]
        status = "MATCH" if abs(got - expected) < 0.006 else "MISMATCH"  # reported rounding
        print(f"{status} {analyte} {metric} {period}: got {got:.4f}, expected {expected}")
        if status == "MISMATCH":
            failures.append((analyte, metric, period, got, expected))
    if failures:
        print("REPRODUCE_STATUS=FAIL", file=sys.stderr)
        return 1
    print("REPRODUCE_STATUS=FULL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
