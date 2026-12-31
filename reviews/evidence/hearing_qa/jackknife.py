"""Stratified delete-one PSU replication for the stringent four-versus-seven contrast."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from math import fsum, sqrt
from pathlib import Path
from typing import NamedTuple

from extract import records, require

YEARS = {2005: "D", 2009: "F", 2017: "J"}
AGE = {"70-74": 8725574, "75-79": 7414559, "80+": 4900234 + 4259173}
GROUPS = ("crude", "fixed_2000", *AGE)
# Student t quantiles at .975, df = units - strata. Also use 1 - .05 / (2*3) for age-specific trends.
T = {15: 2.131449545559776, 16: 2.1199052992212546, 30: 2.0422724563012378}
FAMILY_T = 2.535741605435288
FREQ = ("500", "1K1", "2K", "4K", "3K", "6K", "8K", "1K2")
thresholds = {"AUAEXSTS"}
for side in "LR":
    for f in FREQ:
        thresholds.update(
            ("AUXU" + f + side, "AUXR" + ("5C" if f == "500" else f) + side)
        )
demo = {"RIDAGEYR", "RIDSTATR", "WTMEC2YR", "SDMVPSU", "SDMVSTRA"}


def valid(x):
    return x is not None and -10 <= x <= 120


class Classification(NamedTuple):
    positive: bool
    seven: bool
    eligible_allow_666: bool
    at_8k: bool


def classify(a):
    """Return None for an unresolved four-frequency outcome or an excluded exam."""
    if a["AUAEXSTS"] != 1:
        return None
    sums = []
    extra = []
    eighth = []
    for ear in "LR":

        def original(f):
            return a["AUXU" + f + ear]

        def retest(f):
            return a["AUXR" + ("5C" if f == "500" else f) + ear]

        def chosen(f):
            return original(f) if retest(f) is None else retest(f)

        u, v = original("1K1"), original("1K2")
        if not valid(u) or not valid(v) or abs(u - v) >= 10:
            return None
        u, v = retest("1K1"), retest("1K2")
        if valid(u) and valid(v) and abs(u - v) >= 10:
            return None
        four = [chosen(f) for f in ("500", "1K1", "2K", "4K")]
        if not all(map(valid, four)):
            return None
        sums.append(sum(four))
        extra.extend(chosen(f) for f in ("3K", "6K", "8K"))
        eighth.append(chosen("8K"))
    seven = all(map(valid, extra))
    return Classification(
        min(sums) >= 80, seven, all(valid(x) or x == 666 for x in extra), 666 in eighth
    )


class Unit(NamedTuple):
    stratum: int
    cluster: int
    band: str
    weight: float
    outcome: Classification


def sample(folder, year):
    tag = YEARS[year]
    demos = records(folder, "DEMO_" + tag + ".xpt", demo)
    exams = records(folder, "AUX_" + tag + ".xpt", thresholds)
    design = defaultdict(set)
    sample = []
    examined = 0
    for key, row in demos.items():
        if row["RIDSTATR"] != 2:
            continue
        h, j = int(row["SDMVSTRA"]), int(row["SDMVPSU"])
        design[h].add(j)
        age = row["RIDAGEYR"]
        if age < 70:
            continue
        examined += 1
        require(
            key in exams and row["WTMEC2YR"] > 0,
            "Missing exam record or nonpositive weight",
        )
        outcome = classify(exams[key])
        if outcome is not None:
            band = "70-74" if age < 75 else ("75-79" if age < 80 else "80+")
            sample.append(Unit(h, j, band, row["WTMEC2YR"], outcome))
    return design, sample, examined


def estimates(sample, adjustment=lambda u: 1):
    """Recalculate both prevalence estimates, including every domain denominator."""
    rows = {k: [[], []] for k in ("crude", *AGE)}
    for person in sample:
        w = person.weight * adjustment(person)
        for k in ("crude", person.band):
            # Slots [0,1] are seven and four, respectively.
            for index in ((0, 1) if person.outcome.seven else (1,)):
                rows[k][index].append((w, person.outcome.positive))
    rates = {}
    for k, domains in rows.items():
        rates[k] = [
            100 * fsum(w for w, y in pairs if y) / fsum(w for w, _ in pairs)
            for pairs in domains
        ]
    rates["fixed_2000"] = [
        fsum(AGE[k] * rates[k][i] for k in AGE) / sum(AGE.values()) for i in range(2)
    ]
    return {k: (a, b, b - a) for k, (a, b) in rates.items()}


def jkn(design, sample):
    base = estimates(sample)
    df = sum(len(parts) - 1 for parts in design.values())
    require(
        all(len(parts) >= 2 for parts in design.values()), "Singleton design stratum"
    )
    reps = []
    for h, parts in design.items():
        factor = (len(parts) - 1) / len(parts)
        for drop in sorted(parts):

            def adjust(p):
                if p.stratum != h:
                    return 1
                return 0 if p.cluster == drop else 1 / factor

            eps = 1e-4

            def perturb(step):
                return estimates(sample, lambda person: 1 + step * (adjust(person) - 1))

            plus, minus = perturb(eps), perturb(-eps)
            slope = {k: (plus[k][2] - minus[k][2]) / (2 * eps) for k in GROUPS}
            reps.append((factor, estimates(sample, adjust), slope))
    return base, df, reps


def summarize(name, left, right=None):
    """If two cycles are present, perturb one at a time and form later minus earlier."""
    center, df, reps = left
    sign = -1 if right is not None else 1
    if right is not None:
        df += right[1]
    for k in GROUPS:
        point = [sign * v for v in center[k]]
        shifts = [
            (f, [sign * (b - a) for a, b in zip(center[k], z[k])]) for f, z, _ in reps
        ]
        derivative_var = fsum(f * slopes[k] ** 2 for f, _, slopes in reps)
        if right is not None:
            late, _, more = right
            point = [a + b for a, b in zip(point, late[k])]
            shifts.extend(
                (f, [b - a for a, b in zip(late[k], z[k])]) for f, z, _ in more
            )
            derivative_var += fsum(f * slopes[k] ** 2 for f, _, slopes in more)
        se = [sqrt(fsum(f * z[i] ** 2 for f, z in shifts)) for i in range(3)]
        lower, upper = (point[2] + s * T[df] * se[2] for s in (-1, 1))
        replicate = [point[2] + z[2] for _, z in shifts]
        vals = dict(
            period=name,
            mix=k,
            df=df,
            deletions=len(shifts),
            seven=point[0],
            four=point[1],
            four_minus_seven=point[2],
            se_seven=se[0],
            se_four=se[1],
            se_paired=se[2],
            low=lower,
            high=upper,
            linearized_se_check=sqrt(derivative_var),
            min_replicate=min(replicate),
            max_replicate=max(replicate),
            family_low="",
            family_high="",
        )
        if right is not None and k in AGE:
            vals.update(
                family_low=point[2] - FAMILY_T * se[2],
                family_high=point[2] + FAMILY_T * se[2],
            )
        yield vals


def write(path, rows):
    with path.open("w", newline="") as out:
        writer = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {k: f"{v:.9f}" if isinstance(v, float) else v for k, v in row.items()}
            )


def run(folder, out):
    estimates_by_cycle = {}
    counts = []
    summaries = []
    for year in YEARS:
        design, people, n = sample(folder, year)
        added = [p for p in people if not p.outcome.seven]
        counts.append(
            dict(
                start=year,
                examined=n,
                strata=len(design),
                psus=sum(map(len, design.values())),
                three_psu_strata=sum(len(v) == 3 for v in design.values()),
                n7=len(people) - len(added),
                n4=len(people),
                added=len(added),
                added_cases=sum(p.outcome.positive for p in added),
                recovered_accept_666=sum(p.outcome.eligible_allow_666 for p in added),
                added_8k666=sum(p.outcome.at_8k for p in added),
            )
        )
        estimates_by_cycle[year] = jkn(design, people)
        summaries.extend(summarize(year, estimates_by_cycle[year]))
    summaries.extend(
        summarize("2017-2005", estimates_by_cycle[2005], estimates_by_cycle[2017])
    )
    out.mkdir(exist_ok=True, parents=True)
    write(out / "sample.csv", counts)
    write(out / "estimates.csv", summaries)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", required=True, type=Path)
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    run(args.inputs, args.out)
