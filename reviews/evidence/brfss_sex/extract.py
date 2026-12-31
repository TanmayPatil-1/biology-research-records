"""Aggregate-only BRFSS extraction. Never save survey records."""

import argparse, csv, zipfile, hashlib
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent
RAW = ROOT.parent / "brfss" / "sources.csv"
ABBR = "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
STATES = dict(zip(sorted(set(range(1, 57)) - {3, 7, 14, 43, 52}), ABBR))
EXTRA = {66: "GU", 72: "PR", 78: "VI"}
MISSING = {2023: {"KY", "PA"}, 2024: {"TN"}, 2025: {"CA", "MS", "NV"}}


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def write(path, rows):
    with path.open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


def load(folder, y):
    with RAW.open() as f:
        src = next(r for r in csv.DictReader(f) if r["year"] == str(y))
    path = folder / f"{y}.zip"
    with path.open("rb") as f:
        check(
            hashlib.file_digest(f, "sha256").hexdigest() == src["archive_sha256"],
            "archive hash",
        )
    with zipfile.ZipFile(path) as z:
        (ent,) = z.infolist()
        check(repr(ent.filename) == src["member_repr"], "archive member")
        with z.open(ent) as f:
            check(
                hashlib.file_digest(f, "sha256").hexdigest() == src["xpt_sha256"],
                "XPT hash",
            )
        cols = "_STATE _STSTR _PSU _LLCPWT _BMI5CAT _BMI5 _SEX SEXVAR PREGNANT".split()
        with z.open(ent) as f, pd.read_sas(f, format="xport", chunksize=45000) as rd:
            a = pd.concat([p[cols].copy() for p in rd], ignore_index=True)
    check(a._STATE.isin({**STATES, **EXTRA}).all(), "jurisdiction")
    check(set(a._STATE.map(STATES).dropna()) == set(ABBR) - MISSING[y], "missing state")
    check(
        a.groupby("_STSTR")._STATE.nunique().max() == 1
        and not a[cols[:4]].isna().any().any(),
        "design keys",
    )
    check(
        a._LLCPWT.gt(0).all()
        and a["_SEX"].isin([1, 2]).all()
        and a.SEXVAR.isin([1, 2]).all(),
        "weight and sex support",
    )
    check(a._BMI5CAT.dropna().isin([1, 2, 3, 4]).all(), "BMI class")
    check(
        a._BMI5CAT.isna().equals(a._BMI5.isna())
        and a._BMI5CAT.eq(4).equals(a._BMI5.ge(3000)),
        "BMI definitions",
    )
    return a


def aggregate(y, a):
    geography = {**STATES, **EXTRA}
    for fips, d in a.groupby("_STATE"):
        state = geography[int(fips)]
        frame = d.groupby(["_STSTR", "_PSU"], sort=False)
        g = frame.ngroup().to_numpy()
        h = pd.factorize(frame._STSTR.first().to_numpy())[0]
        counts = np.bincount(h)
        n = counts[h]

        def score(values):
            totals = np.bincount(g, weights=values)
            means = np.bincount(h, weights=totals) / counts
            return (totals - means[h]) * np.sqrt(n / np.maximum(n - 1, 1))

        yes = d._BMI5CAT.eq(4).to_numpy()
        valid = d._BMI5CAT.notna().to_numpy()
        wt = d._LLCPWT.to_numpy()
        for method in ("_SEX", "SEXVAR"):
            for label, id in (("Female", 2), ("Male", 1), ("Total", 0)):
                if id == 0 and method == "SEXVAR":
                    continue
                eligible = (
                    d[method].eq(id).to_numpy() if id else np.ones(len(d), dtype=bool)
                )
                ok = eligible & valid
                w = ok * wt
                top = w * yes
                vw = score(w)
                vx = score(top)
                yield dict(
                    year=y,
                    area=state,
                    scope="state_dc" if fips in STATES else "territory",
                    variable=method,
                    group=label,
                    all_n=int(eligible.sum()),
                    n=int(ok.sum()),
                    cases=int((ok & yes).sum()),
                    den_w=round(float(w.sum()), 7),
                    case_w=round(float(top.sum()), 7),
                    vww=round(float(vw @ vw), 5),
                    vxx=round(float(vx @ vx), 5),
                    vwx=round(float(vw @ vx), 5),
                    strata=len(counts),
                    singletons=int((counts == 1).sum()),
                )


def run(folder, out):
    rows = []
    checks = []
    for year in (2023, 2024, 2025):
        d = load(folder, year)
        print("read", year, len(d), flush=True)
        valid = d._BMI5CAT.notna()
        for scope, b in [
            ("all", d._STATE.notna()),
            ("state_dc", d._STATE.isin(STATES)),
        ]:
            mismatch = d._SEX != d.SEXVAR
            pregnant = d.PREGNANT.eq(1)
            checks.append(
                dict(
                    year=year,
                    scope=scope,
                    records=int(b.sum()),
                    valid_n=int((b & valid).sum()),
                    cases=int((b & d._BMI5CAT.eq(4)).sum()),
                    sex_different_n=int((b & mismatch).sum()),
                    sex_different_valid_n=int((b & valid & mismatch).sum()),
                    pregnant_n=int((b & pregnant).sum()),
                    pregnant_valid_n=int((b & pregnant & valid).sum()),
                    male_calculated_n=int((b & d._SEX.eq(1)).sum()),
                    male_recorded_n=int((b & d.SEXVAR.eq(1)).sum()),
                )
            )
        rows.extend(aggregate(year, d))
    out.mkdir(exist_ok=True, parents=True)
    write(out / "cells.csv", rows)
    write(out / "coverage.csv", checks)
    print(
        "PASS three archive hashes, three XPT hashes, valid BMI definitions, sex and design support."
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    run(args.inputs, args.out)
