"""Aggregate-only analysis. All quantities are weighted point sensitivities."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
YEARS = (2005, 2009, 2017)
MIXES = ("broad", "fine", "fixed_2000")
MODELS = ("age_only", "age_rating")
RULES = ("all_unknowns_capped", "not_done_free")
GRID = (0, 0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 1)


def read(path):
    with path.open() as source:
        rows = list(csv.DictReader(source))
    for r in rows:
        for key in ["start", "reference", "classified_n", "total_n", "case_n"]:
            r[key] = int(r[key])
        for key in ["total_wt", "classified_wt", "case_wt", "not_done_wt"]:
            r[key] = float(r[key])
        if not (
            0
            <= r["case_wt"]
            <= r["classified_wt"]
            <= r["total_wt"] - r["not_done_wt"] + 0.0002
        ):
            raise ValueError("inconsistent aggregate weights")
    if (
        len(rows) != 18
        or len({(r["start"], r["age"], r["rating"]) for r in rows}) != 18
    ):
        raise ValueError("incomplete cells")
    return rows


def groups(rows, year, mix, model, rule):
    pool = [r for r in rows if r["start"] == year]
    ref = {r["age"]: r["reference"] for r in pool}
    den = sum(r["total_wt"] for r in pool)
    cells = defaultdict(list)
    for r in pool:
        age = r["age"]
        if mix == "broad" and age in ("70-74", "75-79"):
            age = "70-79"
        rating = r["rating"] if model == "age_rating" else "any"
        cells[age, rating].append(r)
    result = []
    for (age, rating), members in sorted(cells.items()):

        def sum_field(field):
            return sum(r[field] for r in members)

        multiplier = 1 / den
        if mix == "fixed_2000":
            age_wt = sum(r["total_wt"] for r in pool if r["age"] == age)
            multiplier = ref[age] / sum(ref.values()) / age_wt
        total = sum_field("total_wt")
        classified = sum_field("classified_wt")
        cases = sum_field("case_wt")
        n = sum_field("classified_n")
        missing = total - classified
        if n < 30 or rating == "unknown":
            free = missing
        else:
            free = sum_field("not_done_wt") if rule == "not_done_free" else 0.0
        result.append(
            dict(
                age=age,
                rating=rating,
                n=n,
                risk=cases / classified if classified else 0.0,
                observed=cases * multiplier,
                capped=(missing - free) * multiplier,
                free=free * multiplier,
            )
        )
    return result


def endpoints(records, d):
    """Within-cap extrema from independently clipped stratum risks."""
    lower = upper = 0.0
    for r in records:
        lower += r["observed"] + r["capped"] * max(0.0, r["risk"] - d)
        upper += r["observed"] + r["capped"] * min(1.0, r["risk"] + d) + r["free"]
    return lower, upper


def diff(g, d):
    early = endpoints(g[2005], d)
    late = endpoints(g[2017], d)
    return late[0] - early[1], late[1] - early[0]


def tip(g):
    if diff(g, 0)[1] >= 0:
        return 0.0
    if diff(g, 1)[1] < 0:
        raise ValueError("no reversal under full support")
    a, b = 0.0, 1.0
    for _ in range(70):
        m = (a + b) / 2
        if diff(g, m)[1] >= 0:
            b = m
        else:
            a = m
    return b


def pct(x):
    return format(100 * x, ".8f")


def table(path, rows):
    with path.open("w", newline="") as w:
        writer = csv.DictWriter(w, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def rating_contrast(data):
    # Exploratory within-cycle profile, separate from the case-rate assumptions.
    for year in YEARS:
        for ages in [("70-74", "75-79", "80+"), ("70-74", "75-79"), ("80+",)]:
            g = [r for r in data if r["start"] == year and r["age"] in ages]
            trouble = [r for r in g if r["rating"] == "trouble_or_deaf"]

            def known(s):
                return sum(r["classified_wt"] for r in s)

            def missing(s):
                return sum(r["total_wt"] for r in s) - known(s)

            a, b = known(trouble) / known(g), missing(trouble) / missing(g)
            yield dict(
                start=year,
                age={3: "70+", 2: "70-79", 1: "80+"}[len(ages)],
                classified_n=sum(r["classified_n"] for r in g),
                unresolved_n=sum(r["total_n"] - r["classified_n"] for r in g),
                trouble_classified_pct=pct(a),
                trouble_unresolved_pct=pct(b),
                unresolved_minus_classified_pp=pct(b - a),
            )


def analyze(data, out):
    cycle = []
    change = []
    thresholds = []
    primary = []
    edge = []
    for mix in MIXES:
        for model in MODELS:
            for rule in RULES:
                g = {y: groups(data, y, mix, model, rule) for y in YEARS}
                key = dict(mix=mix, model=model, rule=rule)
                for year, v in g.items():
                    lower, upper = endpoints(v, 0)
                    capped = sum(r["capped"] for r in v)
                    free = sum(r["free"] for r in v)
                    pred = sum(r["capped"] * r["risk"] for r in v) / capped
                    cycle.append(
                        dict(
                            **key,
                            start=year,
                            min_classified_n=min(r["n"] for r in v),
                            restricted_weight_pct=pct(capped),
                            free_weight_pct=pct(free),
                            cap0_risk_in_restricted_pct=pct(pred),
                            cap0_lower_pct=pct(lower),
                            cap0_upper_pct=pct(upper)
                        )
                    )
                    if (mix, model, rule) == (
                        "broad",
                        "age_rating",
                        "all_unknowns_capped",
                    ):
                        for r in v:
                            primary.append(
                                dict(
                                    start=year,
                                    age=r["age"],
                                    rating=r["rating"],
                                    classified_n=r["n"],
                                    classified_loss_pct=pct(r["risk"]),
                                    unresolved_pct_of_all_weight=pct(r["capped"]),
                                    share_of_unresolved_weight_pct=pct(
                                        r["capped"] / capped
                                    ),
                                )
                            )
                for d in GRID:
                    low, high = diff(g, d)
                    change.append(
                        dict(
                            **key,
                            cap_pp=pct(d),
                            change_low_pp=pct(low),
                            change_high_pp=pct(high)
                        )
                    )
                    if rule == "not_done_free" and d <= 0.3:
                        # At the upper endpoint all untested earlier outcomes are
                        # negative and all untested later outcomes positive.
                        early = sum(r["free"] for r in g[2005])
                        late = sum(r["free"] for r in g[2017])
                        if not (0 < late <= early and high < late):
                            raise ValueError("revisit the one-sided tipping formula")
                        possible = high >= 0
                        edge.append(
                            dict(
                                mix=mix,
                                model=model,
                                cap_for_rest_pp=pct(d),
                                max_change_pp=pct(high),
                                reversal_possible=int(possible),
                                max_untested_early_pct=(
                                    pct(high / early) if possible else ""
                                ),
                                min_untested_late_pct=(
                                    pct(1 - high / late) if possible else ""
                                ),
                                min_increase_untested_pp=(
                                    pct(1 - high / late) if possible else ""
                                ),
                            )
                        )
                d = tip(g)
                u, v = endpoints(g[2005], d)[0], endpoints(g[2017], d)[1]

                def implied(rows, full):
                    positives = sum(r["observed"] for r in rows)
                    missing = sum(r["capped"] + r["free"] for r in rows)
                    return (full - positives) / missing

                thresholds.append(
                    dict(
                        **key,
                        cap0_change_low_pp=pct(diff(g, 0)[0]),
                        cap0_change_high_pp=pct(diff(g, 0)[1]),
                        min_cap_pp=pct(d),
                        early_lower_at_tip_pct=pct(u),
                        late_upper_at_tip_pct=pct(v),
                        unknown_early_risk_at_tip_pct=pct(implied(g[2005], u)),
                        unknown_late_risk_at_tip_pct=pct(implied(g[2017], v))
                    )
                )
    out.mkdir(exist_ok=True, parents=True)
    for name, rows in [
        ("ratings", list(rating_contrast(data))),
        ("untested", edge),
        ("cycles", cycle),
        ("change", change),
        ("thresholds", thresholds),
        ("primary_groups", primary),
    ]:
        table(out / (name + ".csv"), rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=HERE / "aggregates.csv")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    analyze(read(args.input), args.out)
