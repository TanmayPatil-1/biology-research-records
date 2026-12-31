"""Survey linearization and a delete-one-group check of interview contrasts."""

import argparse
import io
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

from prepare import check, dump, inputs, load


def design(read, tag):
    demo = pd.read_sas(io.BytesIO(read("DEMO_" + tag + ".xpt")), format="xport")
    full = demo.query("RIDSTATR==2 and WTMEC2YR>0")
    counts = full.groupby(["SDMVSTRA", "SDMVPSU"]).size()
    check(int(counts.sum()) == len(full), "survey design missing")
    m = counts.groupby(level=0).size()
    check((m > 1).all(), "singleton in full frame")
    return counts.index, m


def estimate(a, frame, within, year, contrast, unresolved, measured):
    check(not (unresolved & measured).any(), "overlapping outcome groups")
    check(min(unresolved.sum(), measured.sum()) >= 30, "small cross-section")
    check((~a.known[unresolved]).all() and a.known[measured].all(), "domain labels")
    w = a.WTMEC2YR
    y = (a.rating == "trouble_or_deaf").astype(float)

    def clusters(x):
        return x.groupby([a.SDMVSTRA, a.SDMVPSU]).sum().reindex(frame, fill_value=0.0)

    def inputs_for(mask):
        weighted = w.where(mask, 0.0)
        num = clusters(weighted * y)
        den = clusters(weighted)
        risk = num.sum() / den.sum()
        score = 100 * (num - risk * den) / den.sum()
        check(abs(score.sum()) < 1e-10, "nonzero ratio residual")
        # Differentiate after computing individual influence values too.
        direct = clusters(100 * weighted * (y - risk) / weighted.sum())
        check(np.allclose(score, direct, rtol=1e-11, atol=1e-11), "ratio scores")
        return num, den, risk, score

    u, v, p, a1 = inputs_for(unresolved)
    c, b, q, a0 = inputs_for(measured)

    def cross(x, y):
        xc = x - x.groupby(level=0).transform("mean")
        yc = y - y.groupby(level=0).transform("mean")
        return ((xc * yc).groupby(level=0).sum() * within / (within - 1)).sum()

    v1 = cross(a1, a1)
    v0 = cross(a0, a0)
    cov = cross(a1, a0)
    var = v1 + v0 - 2 * cov
    check(abs(cross(a1 - a0, a1 - a0) - var) < 1e-9, "covariance")
    # Check the variance by within-stratum pair differences and by
    # recalculating both ratios after deleting each masked PSU in turn.
    pair_var = 0.0
    jk = 0.0
    for h, m in within.items():
        scores = (a1 - a0).loc[h].to_numpy()
        pair_var += sum(
            (scores[i] - scores[j]) ** 2 / (m - 1) for i in range(m) for j in range(i)
        )
        deleted = []
        for j in range(m):

            def reweight(x):
                return x.sum() + (x.loc[h].sum() - m * x.loc[h].iloc[j]) / (m - 1)

            deleted.append(
                100 * (reweight(u) / reweight(v) - reweight(c) / reweight(b))
            )
        jk += (m - 1) / m * sum((r - np.mean(deleted)) ** 2 for r in deleted)
    check(abs(pair_var - var) < 1e-9, "paired difference identity")
    df = len(frame) - len(within)
    critical = t.ppf(0.975, df)
    diff = 100 * (p - q)
    se = var**0.5
    fmt = lambda x: format(x, ".9f")
    return dict(
        start=year,
        contrast=contrast,
        unresolved_n=int(unresolved.sum()),
        classified_n=int(measured.sum()),
        trouble_unresolved_n=int(y[unresolved].sum()),
        trouble_classified_n=int(y[measured].sum()),
        unresolved_pct=fmt(100 * p),
        classified_pct=fmt(100 * q),
        difference_pp=fmt(diff),
        strata=len(within),
        psus=len(frame),
        df=df,
        psus_without_unresolved=int((v == 0).sum()),
        psus_without_classified=int((b == 0).sum()),
        psus_without_either=int(((v + b) == 0).sum()),
        var_unresolved=fmt(v1),
        var_classified=fmt(v0),
        covariance=fmt(cov),
        se_pp=fmt(se),
        critical_975=fmt(critical),
        lower_pp=fmt(diff - critical * se),
        upper_pp=fmt(diff + critical * se),
        delete_one_se_pp=fmt(jk**0.5),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    read = inputs(args.inputs)
    results = []
    for year, tag in [(2005, "D"), (2009, "F"), (2017, "J")]:
        frame, m = design(read, tag)
        a = load(read, tag)
        known = a.known
        for label, domain in [
            ("70+", a.RIDAGEYR >= 70),
            ("70-79", a.RIDAGEYR < 80),
            ("80+", a.RIDAGEYR >= 80),
            ("complete", a.AUAEXSTS == 1),
            ("partial", a.AUAEXSTS == 2),
        ]:
            results.append(
                estimate(a, frame, m, year, label, domain & ~known, domain & known)
            )
        results.append(
            estimate(
                a, frame, m, year, "not_done_vs_all_classified", a.AUAEXSTS == 3, known
            )
        )
    dump(args.out / "interview_design.csv", results)
    print(
        "PASS full examination design, ratio scores, paired covariance and PSU-pair variance identities."
    )


if __name__ == "__main__":
    main()
