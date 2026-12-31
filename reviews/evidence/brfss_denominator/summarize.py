"""Reconstruct the 2021 display comparisons using only jurisdiction-level sums."""

import argparse, csv
from decimal import Decimal as D, ROUND_HALF_UP, localcontext
from itertools import product
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
M = D(1_000_000)
HALF_UNIT = D("0.05")


def read(path):
    with path.open(newline="", encoding="utf-8") as h:
        return list(csv.DictReader(h))


def tenth(d):
    return d.quantize(D("0.1"), rounding=ROUND_HALF_UP)


def dec(d):
    return f"{d:.9f}"


def frame(rows, dc, gu, pr):
    # Each frame starts with all 50 states. Toggle DC and the two reporting territories.
    include = {11: dc, 66: gu, 72: pr}
    f = [r for r in rows if include.get(int(r["fips"]), 1)]

    def total(col):
        return sum(D(r[col]) for r in f)

    def rate(r):
        return D(r["event_w"]) * 100 / D(r["valid_w"])

    med = median([rate(r) for r in f])
    w, v, e = map(total, ("total_w", "valid_w", "event_w"))
    return dict(
        item=f[0]["item"],
        dc=dc,
        gu=gu,
        pr=pr,
        areas=len(f),
        n=total("n"),
        valid_n=total("valid_n"),
        event_n=total("event_n"),
        total_w=w,
        valid_w=v,
        event_w=e,
        median_pct=dec(med),
        median_display=tenth(med),
        valid_pct=dec(100 * e / v),
        total_pct=dec(100 * e / w),
        event_display_m=tenth(e / M),
    )


def alternatives(rows):
    # Only states and DC have Census totals in this file.
    states = [r for r in rows if int(r["fips"]) < 60]

    def rate(r):
        return D(r["event_w"]) * 100 / D(r["valid_w"])

    def total(col):
        return sum(D(r[col]) for r in states)

    census, w, v, e = map(total, ("census_adults", "total_w", "valid_w", "event_w"))
    med = median([rate(r) for r in states])
    pooled = 100 * e / v
    return dict(
        item=states[0]["item"],
        census_adults=census,
        event_over_census_pct=dec(100 * e / census),
        median_x_total_m=dec(med * w / (100 * M)),
        median_x_census_m=dec(med * census / (100 * M)),
        pooled_valid_x_total_m=dec(pooled * w / (100 * M)),
        pooled_valid_x_census_m=dec(pooled * census / (100 * M)),
        state_rates_x_state_census_m=dec(
            sum(rate(r) * D(r["census_adults"]) for r in states) / (100 * M)
        ),
    )


def bounds(pair, main, full, census):
    item = pair["item"]
    r = D(pair["percent"])
    c = D(pair["millions"])
    # Stress bands examine sensitivity to prose. They do not encode a publisher rule.
    for name, left, right in [
        ("round", HALF_UNIT, HALF_UNIT),
        ("prose_0.1", D("0.1"), D("0") if item == "cost" else D("0.1")),
        ("stress_0.5", D("0.5"), D("0.5")),
    ]:
        lower = 100 * (c - left) / (r + HALF_UNIT)
        upper = 100 * (c + right) / (r - HALF_UNIT)

        def within(weight):
            return int(lower < weight / M < upper)

        yield dict(
            item=item,
            model=name,
            rate_low=r - HALF_UNIT,
            rate_high=r + HALF_UNIT,
            count_low_m=c - left,
            count_high_m=c + right,
            denom_low_m=dec(lower),
            denom_high_m=dec(upper),
            supports_main_valid=within(main["valid_w"]),
            supports_main_total=within(main["total_w"]),
            supports_full_total=within(full["total_w"]),
            supports_census=within(census),
        )


def tables(source):
    frames = []
    ranges = []
    checks = []
    with localcontext() as ctx:
        ctx.prec = 90
        data = read(source)
        for pair in read(HERE / "pairs.csv"):
            rows = [r for r in data if r["item"] == pair["item"]]
            subsets = {
                (a, b, c): frame(rows, a, b, c) for a, b, c in product([0, 1], repeat=3)
            }
            frames.extend(subsets.values())
            check = alternatives(rows)
            checks.append(check)
            ranges.extend(
                bounds(pair, subsets[1, 0, 0], subsets[1, 1, 1], check["census_adults"])
            )
    return {"frames.csv": frames, "bounds.csv": ranges, "alternatives.csv": checks}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("jurisdictions", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, rows in tables(args.jurisdictions).items():
        with (args.output / name).open("x", newline="") as h:
            w = csv.DictWriter(h, fieldnames=rows[0].keys(), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
