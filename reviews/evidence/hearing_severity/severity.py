"""Rebuild survey-weighted severity contrasts from the existing local source pins."""

import argparse
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hearing_quality"))
from quality import (
    CYCLES,
    Survey,
    access,
    check,
    definitions,
    frame,
    measurements,
    numeric,
    standard,
)

PAPER = HERE.parent / "hearing" / "data" / "paper.csv"
RULES = ("reconstruct", "strict", "strict_outside_666_ok")


def cases(readings, mask):
    check(numeric(readings[mask, :4]).all(), "nonnumeric outcome")
    # Ignore non-eligible people before taking a mean.
    m = np.full((len(mask), 2), np.nan)
    m[mask] = readings[mask, :4].mean(axis=1)
    better = m.min(axis=1)
    worse = m.max(axis=1)
    return dict(
        all=better >= 20,
        ge35=better >= 35,
        ge50=better >= 50,
        mild=(better >= 20) & (better < 35),
        moderate=(better >= 35) & (better < 50),
        unilateral=(better < 20) & (worse >= 35),
    )


def paired(a, b, s7, s4, df):
    # Theory and scale apply equally to levels and first-to-last changes.
    x, y = s7 * 100, s4 * 100
    z = y - x
    var7 = x @ x
    var4 = y @ y
    cov = x @ y
    se = np.sqrt(z @ z)
    critical = t.ppf(0.975, df)
    wide = t.ppf(1 - 0.05 / (2 * 64), df)
    diff = 100 * (b - a)
    return dict(
        df=df,
        value7=100 * a,
        value4=100 * b,
        var7=var7,
        var4=var4,
        cov74=cov,
        low7=100 * a - critical * np.sqrt(var7),
        high7=100 * a + critical * np.sqrt(var7),
        low4=100 * b - critical * np.sqrt(var4),
        high4=100 * b + critical * np.sqrt(var4),
        delta_pp=diff,
        se_pp=se,
        low=diff - critical * se,
        high=diff + critical * se,
        critical=critical,
        critical64=wide,
        low64=diff - wide * se,
        high64=diff + wide * se,
    )


def analyze(raw):
    with PAPER.open() as f:
        study = {(r["start"], r["group"]): r for r in csv.DictReader(f)}
    grades = []
    changes = []
    paper = []
    complete = []
    summary = {}
    ref = standard(raw("std19.htm"))
    for tag, year in CYCLES.items():
        d = frame(tag, raw)
        survey = Survey(d, ref)
        u, r = measurements(d, "U"), measurements(d, "R")
        recorded = np.where(np.isnan(r), u, r)
        for rule, seven, four, overall, *_ in definitions(d, u, r):
            if rule not in RULES:
                continue
            if rule == "strict_outside_666_ok":
                check(np.array_equal(seven, four), "control membership")
            outcomes = cases(u if rule == "reconstruct" else recorded, four)
            check(np.array_equal(overall & four, outcomes["all"]), "overall outcome")
            for grade, event in outcomes.items():
                control = rule == "strict_outside_666_ok"
                counts = dict(
                    n7=int(seven.sum()),
                    n4=int(four.sum()),
                    cases7=int((event & seven).sum()),
                    cases4=int((event & four).sum()),
                    added=int((four & ~seven).sum()),
                    added_cases=int((event & four & ~seven).sum()),
                )
                for adjusted in (0, 1):
                    p, s = survey.estimate(seven, event, adjusted)
                    q, v = survey.estimate(four, event, adjusted)
                    key = (rule, grade, adjusted)
                    stats = paired(p, q, s, v, survey.df)
                    if control or grade in ("all", "unilateral"):
                        for name in ("critical64", "low64", "high64"):
                            stats[name] = ""
                    meta = dict(rule=rule, grade=grade, age_adjusted=adjusted)
                    grades.append(dict(start=year, **meta, **counts, **stats))
                    if rule == "strict" and grade in ("all", "ge35", "ge50"):
                        # Additional post hoc check of the estimand among *all*
                        # component-complete people. Unresolved outcomes are free.
                        full = d.AUAEXSTS.to_numpy() == 1
                        check(not np.any(four & ~full), "strict study domain")
                        lower = survey.estimate(full, four & event, adjusted)[0]
                        upper = survey.estimate(full, event | ~four, adjusted)[0]
                        complete.append(
                            dict(
                                start=year,
                                **meta,
                                full_n=int(full.sum()),
                                unknown_n=int((full & ~four).sum()),
                                lower_pct=100 * lower,
                                upper_pct=100 * upper
                            )
                        )

                    summary[key, year] = (p, q, s, v, survey.df)
                    if rule == "reconstruct" and not adjusted and grade != "ge35":
                        row = study[str(year), grade]
                        check(int(row["n"]) == counts["n7"], "published denominator")
                        check(int(row["cases"]) == counts["cases7"], "published count")
                        paper.append(
                            dict(
                                start=year,
                                grade=grade,
                                reported_n=int(row["n"]),
                                rebuilt_n=counts["n7"],
                                reported_cases=int(row["cases"]),
                                rebuilt_cases=counts["cases7"],
                                reported_pct=row["percent"],
                                rebuilt_pct=100 * p,
                                matches_precision=int(
                                    abs(100 * p - float(row["percent"])) <= 0.05000001
                                ),
                            )
                        )
                    if year == 2017:
                        a, b, x, y, df = summary[key, 2005]
                        # Disjoint cycles, with the eligibility rules paired within each.
                        change = paired(
                            p - a, q - b, np.r_[-x, s], np.r_[-y, v], df + survey.df
                        )
                        if control or grade in ("all", "unilateral"):
                            for name in ("critical64", "low64", "high64"):
                                change[name] = ""
                        changes.append(dict(start=2005, end=2017, **meta, **change))
    # The unilateral grade is checked against the article only.
    return dict(
        grades=[r for r in grades if r["grade"] != "unilateral"],
        changes=[r for r in changes if r["grade"] != "unilateral"],
        paper=paper,
        complete=complete,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    data = analyze(access(args.inputs))
    args.out.mkdir(exist_ok=True, parents=True)
    for name, rows in data.items():
        with (args.out / (name + ".csv")).open("w", newline="") as handle:
            writer = csv.DictWriter(
                handle, fieldnames=list(rows[0]), lineterminator="\n"
            )
            writer.writeheader()
            for row in rows:
                writer.writerow(
                    {
                        k: (
                            format(x, ".11f")
                            if isinstance(x, (float, np.floating))
                            else x
                        )
                        for k, x in row.items()
                    }
                )
    print(
        "PASS source pins, denominators, outcome reconstruction, nested membership and control."
    )


if __name__ == "__main__":
    main()
