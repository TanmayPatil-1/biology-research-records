"""Offline aggregate checks, optional sibling-table comparison and synthetic controls."""

import argparse
import csv
from math import fsum, isclose, sqrt
from pathlib import Path

from extract import HERE, numeric, require
from jackknife import (
    AGE,
    FAMILY_T,
    GROUPS,
    T,
    Classification,
    Unit,
    classify,
    jkn,
    thresholds,
)


def near(x, y):
    require(
        isclose(float(x), float(y), rel_tol=0, abs_tol=1e-7), f"{x} differs from {y}"
    )


def controls():
    require(
        numeric(bytes(8)) == 0 and numeric(b"." + bytes(7)) is None, "Zero vs missing"
    )
    require(numeric(bytes.fromhex("c1a0000000000000")) == -10, "Signed IBM value")
    a = {f: 20 if f.startswith("AUXU") else None for f in thresholds}
    a["AUAEXSTS"] = 1
    require(classify(a) == Classification(True, True, True, False), "Inclusive cutoff")
    a["AUXU8KL"] = 666
    require(
        classify(a) == Classification(True, False, True, True), "Unneeded no-response"
    )
    a["AUXU6KR"] = 888
    require(not classify(a).eligible_allow_666, "Unobtainable differs from no-response")
    a["AUXR5CL"] = 15
    require(not classify(a).positive, "Use better ear and 500 Hz crossover")
    a["AUXR5CL"] = 666
    require(classify(a) is None, "Outcome no-response")
    a["AUXR5CL"] = None
    a["AUXU1K2R"] = 30
    require(classify(a) is None, "Exactly 10 dB excluded")
    a["AUXU1K2R"] = 25
    a["AUXR1K1L"] = 20
    a["AUXR1K2L"] = 30
    require(classify(a) is None, "Retest pair exclusion")
    # Three equal-sized clusters. All seven-frequency cases are absent. Exactly
    # one of six four-frequency observations is positive in every age band.
    people = []
    for band in AGE:
        for c in (1, 2, 3):
            for seven in (False, True):
                o = Classification(not seven and c == 1, seven, True, not seven)
                people.append(Unit(1, c, band, 1, o))
    rates, df, reps = jkn({1: {1, 2, 3}}, people)
    require(df == 2 and len(reps) == 3, "Three-unit stratum")
    for mix in GROUPS:
        near(rates[mix][2], 100 / 6)
        v = fsum(f * (e[mix][2] - rates[mix][2]) ** 2 for f, e, _ in reps)
        near(v, (100 / 6) ** 2)
        near(fsum(f * d[mix] ** 2 for f, _, d in reps), v)
    print(
        "Synthetic XPT, threshold, retest and three-cluster variance controls passed."
    )


def load(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def check(folder):
    sample = {r["start"]: r for r in load(folder / "sample.csv")}
    data = load(folder / "estimates.csv")
    trends = "2017-2005"
    lookup = {(r["period"], r["mix"]): r for r in data}
    require(len(data) == len(lookup) == 20 and len(sample) == 3, "Incomplete summary")
    for row in sample.values():
        require(
            int(row["n4"]) - int(row["n7"])
            == int(row["added"])
            == int(row["recovered_accept_666"]),
            "Recovered count",
        )
        require(
            int(row["psus"]) == 2 * int(row["strata"]) + int(row["three_psu_strata"]),
            "Design counts",
        )
    for r in data:
        est = float(r["four_minus_seven"])
        near(est, float(r["four"]) - float(r["seven"]))
        se = float(r["se_paired"])
        df = int(r["df"])
        near(float(r["low"]), est - T[df] * se)
        near(float(r["high"]), est + T[df] * se)
        require(
            float(r["min_replicate"]) <= est <= float(r["max_replicate"]),
            "Unexpected replicate range",
        )
        require(
            abs(float(r["se_seven"]) - float(r["se_four"]))
            <= se
            <= float(r["se_seven"]) + float(r["se_four"]),
            "Impossible paired variance",
        )
        if r["period"] in sample:
            y = sample[r["period"]]
            near(df, int(y["psus"]) - int(y["strata"]))
            near(r["deletions"], y["psus"])
        else:
            a, b = [lookup[(y, r["mix"])] for y in ("2005", "2017")]
            for key in ("seven", "four", "four_minus_seven"):
                near(r[key], float(b[key]) - float(a[key]))
            for key in ("se_seven", "se_four", "se_paired", "linearized_se_check"):
                near(r[key], sqrt(float(a[key]) ** 2 + float(b[key]) ** 2))
            if r["mix"] in AGE:
                near(r["family_low"], est - FAMILY_T * se)
                near(r["family_high"], est + FAMILY_T * se)
        if r["mix"] == "fixed_2000":
            for key in ("seven", "four", "four_minus_seven"):
                near(
                    r[key],
                    fsum(
                        float(lookup[(r["period"], k)][key]) * n for k, n in AGE.items()
                    )
                    / sum(AGE.values()),
                )
    byage = [lookup[(trends, k)] for k in AGE]
    require(
        all(float(r["seven"]) < float(r["four"]) < 0 for r in byage),
        "Age-band claim changed",
    )
    require(
        any(float(r["family_low"]) < 0 for r in byage),
        "Review simultaneous inference wording",
    )
    print(
        "20 aggregate rows passed. Age-band attenuation spans %.4f to %.4f points."
        % (
            min(float(r["four_minus_seven"]) for r in byage),
            max(float(r["four_minus_seven"]) for r in byage),
        )
    )
    return sample, lookup


def sibling(folder, sample, lookup):
    rules = [r for r in load(folder / "rules.csv") if r["rule"] == "strict"]
    contrasts = [
        r
        for r in load(folder / "contrasts.csv")
        if r["rule"] == "strict" and r["start"] == "2005" and r["end"] == "2017"
    ]
    ages = [r for r in load(folder / "age_cells.csv") if r["rule"] == "strict"]
    require(
        (len(rules), len(contrasts), len(ages)) == (6, 2, 9), "Incomplete comparison"
    )
    for r in rules + contrasts:
        year = r["start"] if "rate7" in r else "2017-2005"
        x = lookup[(year, ("crude", "fixed_2000")[int(r["age_adjusted"])])]
        if "rate7" in r:
            for field in ("n7", "n4", "added", "added_cases"):
                near(r[field], sample[year][field])
            near(r["added_with_8k666"], sample[year]["added_8k666"])
            near(r["added_with_666"], sample[year]["recovered_accept_666"])
            near(r["rate7"], x["seven"])
            near(r["rate4"], x["four"])
        else:
            near(r["change7_pp"], x["seven"])
            near(r["change4_pp"], x["four"])
        near(r["delta_pp"], x["four_minus_seven"])
        near(r["df"], x["df"])
        near(r["se_pp"], x["linearized_se_check"])
        for field, sign in (("low", -1), ("high", 1)):
            near(
                r[field],
                float(x["four_minus_seven"])
                + sign * T[int(x["df"])] * float(x["linearized_se_check"]),
            )
    for r in ages:
        x = lookup[(r["start"], r["age"])]
        near(r["rate7"], x["seven"])
        near(r["rate4"], x["four"])
        near(sqrt(float(r["cov" + r["age"][:2]])) * 100, x["linearized_se_check"])
    print(
        "Compared six cycle rows, two change rows and nine age cells with hearing_quality."
    )
    print(
        "Finite-difference SEs and both endpoints of eight paired intervals match within 1e-7 points."
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--folder", type=Path, default=HERE)
    p.add_argument("--compare", type=Path)
    args = p.parse_args()
    controls()
    sample, lookup = check(args.folder)
    if args.compare:
        sibling(args.compare, sample, lookup)
