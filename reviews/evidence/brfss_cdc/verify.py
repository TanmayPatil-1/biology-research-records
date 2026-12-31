"""Offline comparison of two official aggregate products and a separate raw-survey replay."""

import argparse
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import median
from tempfile import TemporaryDirectory
from pathlib import Path
from collect import HERE, YEARS, TERRITORIES, check, read, write

STATES = set(
    "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC".split()
)
PAIRS = {
    2018: "2018-2019",
    2019: "2018-2019",
    2020: "2019-2020",
    2024: "2024-2025",
    2025: "2024-2025",
}


def round1(n):
    return D(n).quantize(D(".1"), rounding=ROUND_HALF_UP)


def show(v):
    return D(v).quantize(D(".000001"), rounding=ROUND_HALF_UP)


def pool(rows):
    n = sum(int(r["n"]) for r in rows)
    return n, 100 * sum(D(r["positive"]) for r in rows) / sum(
        D(r["denominator"]) for r in rows
    )


def replay(frozen, source, out):
    areas = read(frozen / "areas.csv")
    dn = read(frozen / "national.csv")
    age = read(frozen / "age.csv")
    cells = [
        r
        for r in read(source / "cells.csv")
        if r["measure"] == "obesity" and r["pair"] == PAIRS[int(r["year"])]
    ]
    annual = {
        (int(r["year"]), r["scheme"]): r
        for r in read(source / "annual.csv")
        if r["measure"] == "obesity" and r["pair"] == PAIRS[int(r["year"])]
    }
    check(
        len(areas) == len({(r["year"], r["code"]) for r in areas}) == 261,
        "Area-year keys",
    )
    check(
        len(dn) == 5 and len(age) == 30 and {int(r["year"]) for r in dn} == set(YEARS),
        "National or age coverage",
    )
    check(all(r["code"] in STATES | TERRITORIES for r in areas), "Unknown area")
    check(
        all(
            int(r["dnpao_n"])
            == sum(
                int(r[k])
                for k in ["n_obese", "n_overweight", "n_normal", "n_underweight"]
            )
            for r in areas
        ),
        "BMI category counts",
    )
    print(
        "All 261 reported jurisdiction-year denominators match the four BMI category counts."
    )
    comparison = []
    ages = []
    intervals = []
    states = {}
    for row in dn:
        y = int(row["year"])
        total = D(row["dnpao_us_pct"])
        n = int(row["dnpao_us_n"])
        g = [r for r in areas if int(r["year"]) == y]
        state = [r for r in g if r["code"] in STATES]
        states[y] = {r["code"]: r for r in state}
        check(
            len(state) == int(row["uw_areas"]) and len(g) == int(row["us_areas"]),
            "Median jurisdiction counts",
        )
        check(n == sum(int(r["dnpao_n"]) for r in state), "DNPAO national sample")
        uw = median(D(r["brfss_pct"]) for r in state)
        us = median(D(r["brfss_pct"]) for r in g)
        check(
            round1(uw) == D(row["brfss_uw_pct"])
            and round1(us) == D(row["brfss_us_pct"]),
            "Median recomputation",
        )
        c = [r for r in cells if int(r["year"]) == y]
        count, pooled = pool(c)
        check(
            count == n and abs(pooled - D(annual[y, "crude"]["available"])) < D("1e-8"),
            "Pooled age-cell sums",
        )
        f6 = D(annual[y, "fixed6"]["available"])
        f3 = D(annual[y, "fixed3"]["available"])
        if y in (2024, 2025):
            check(
                all(round1(v) == total for v in (pooled, f6, f3)),
                "Alternative estimators",
            )
        # Post hoc checks of two conventional intervals. Neither is asserted to be CDC's formula.
        for scheme in ("crude", "fixed6", "fixed3"):
            a = annual[y, scheme]
            v = D(a["available"])
            half_width = D("1.96") * D(a["v_available"]).sqrt()
            for sign, label in ((-1, "low"), (1, "high")):
                official = D(row["dnpao_" + label])
                wald = v + sign * half_width
                proportion = v / 100
                log_odds = (proportion / (1 - proportion)).ln()
                step = half_width / (100 * proportion * (1 - proportion))
                transformed = 100 / (1 + (-log_odds - sign * step).exp())
                intervals.append(
                    dict(
                        year=y,
                        scheme=scheme,
                        endpoint=label,
                        dnpao=official,
                        wald=show(wald),
                        logit=show(transformed),
                        wald_match=int(round1(wald) == official),
                        logit_match=int(round1(transformed) == official),
                    )
                )
        comparison.append(
            dict(
                year=y,
                missing_states=" ".join(sorted(STATES - set(states[y]))),
                n=n,
                dnpao=total,
                pooled=show(pooled),
                rounded=round1(pooled),
                two_stage=round1(pooled.quantize(D(".01"), rounding=ROUND_HALF_UP)),
                fixed6=show(f6),
                fixed3=show(f3),
                median_states_dc=uw,
                median_with_territories=us,
            )
        )
        age_y = [r for r in age if int(r["year"]) == y]
        check(
            {int(r["age"]) for r in age_y} == set(range(1, 7))
            and sum(int(r["dnpao_n"]) for r in age_y) == n,
            "Age coverage",
        )
        for a in age_y:
            num, rate = pool([r for r in c if r["age"] == a["age"]])
            check(num == int(a["dnpao_n"]), "Age count")
            ages.append(
                dict(
                    year=y,
                    band=a["band"],
                    n=num,
                    dnpao=a["dnpao_pct"],
                    pooled=show(rate),
                    rounded=round1(rate),
                    two_stage=round1(rate.quantize(D(".01"), rounding=ROUND_HALF_UP)),
                )
            )
    print(
        "Five national counts and 30 age counts match. All 10 published medians reproduce."
    )
    mismatches = [
        (int(r["year"]), r.get("band", "all"))
        for r in comparison + ages
        if D(r["dnpao"]) != r["rounded"]
    ]
    check(
        mismatches == [(2019, "all"), (2025, "45 - 54")],
        "Direct decimal rounding differences changed",
    )
    print(
        "Direct rounding matches 33 of 35 national percentages. Review 2019 overall and 2025 ages 45-54."
    )
    double = [
        (int(r["year"]), r.get("band", "all"))
        for r in comparison + ages
        if D(r["dnpao"]) != r["two_stage"]
    ]
    check(double == [(2024, "55 - 64")], "Two-step rounding profile")
    print(
        "Two-step rounding resolves both discrepancies but creates one in 2024 ages 55-64."
    )
    for method in ("wald_match", "logit_match"):
        for scheme, n in (("crude", 10), ("fixed3", 3), ("fixed6", 3)):
            check(
                sum(i[method] for i in intervals if i["scheme"] == scheme) == n,
                "Interval profiles",
            )
    print(
        "All 10 crude interval endpoints agree at printed precision with either interval method."
    )
    current = (2024, 2025)
    common = set(states[2024]) & set(states[2025])
    check(len(common) == 47, "Expected 46 states and DC")
    panel = []
    for y in current:
        avail = states[y]
        only = set(avail) - common
        c = [r for r in cells if int(r["year"]) == y and r["common"] == "1"]
        n, rate = pool(c)
        added = sum(int(avail[k]["dnpao_n"]) for k in only)
        check(n == sum(int(avail[k]["dnpao_n"]) for k in common), "Common panel count")
        check(
            abs(rate - D(annual[y, "crude"]["common"])) < D("1e-8"),
            "Common panel rates",
        )
        panel.append(
            dict(
                year=y,
                extra_states=" ".join(sorted(only)),
                extra_n=added,
                common_n=n,
                available_pooled=show(annual[y, "crude"]["available"]),
                common_pooled=show(rate),
                available_median=median(D(v["brfss_pct"]) for v in avail.values()),
                common_median=median(D(avail[k]["brfss_pct"]) for k in common),
            )
        )
    changes = {
        k: panel[1][k] - panel[0][k]
        for k in [
            "available_pooled",
            "common_pooled",
            "available_median",
            "common_median",
        ]
    }
    check((panel[0]["extra_n"], panel[1]["extra_n"]) == (12747, 5276), "Extra counts")
    check(
        changes["available_median"] - changes["common_median"] == D(".06"),
        "Median shift",
    )
    check(
        changes["available_pooled"] > 0 and changes["common_pooled"] < 0,
        "Pooled sign change",
    )
    print(
        "Both analyst-selected fixed-age mixes also match 2024 and 2025 national percentages to one decimal."
    )
    print(
        "2024-25 pooled change %.4f vs %.4f points, state + DC median change %.2f vs %.2f points."
        % tuple(changes.values())
    )
    out.mkdir(exist_ok=True, parents=True)
    for name, rows in [
        ("comparison", comparison),
        ("age_comparison", ages),
        ("panel", panel),
        ("intervals", intervals),
    ]:
        write(out / (name + ".csv"), rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, default=HERE / "frozen")
    p.add_argument("--brfss", type=Path, default=HERE.parent / "brfss" / "age_results")
    p.add_argument("--out", type=Path)
    args = p.parse_args()
    if args.out:
        replay(args.inputs, args.brfss, args.out)
    else:
        with TemporaryDirectory() as path:
            out = Path(path)
            replay(args.inputs, args.brfss, out)
            for file in out.glob("*.csv"):
                check(
                    file.read_bytes() == (HERE / file.name).read_bytes(),
                    "Different output " + file.name,
                )
            print("All four comparison tables reproduced.")
