"""Compare only aggregate obesity estimates under explicit candidate rules."""

import argparse, csv, itertools, math
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import mean, median, NormalDist

ROOT = Path(__file__).resolve().parent
YEARS = range(2023, 2026)
GROUPS = ("Female", "Male")
CODES = ("_SEX", "SEXVAR")
EXTRAS = ("DC", "GU", "PR", "VI")
Z = NormalDist().inv_cdf(0.975)


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        wr.writeheader()
        for row in rows:
            wr.writerow(
                {
                    k: (round(v, 8) if isinstance(v, float) else v)
                    for k, v in row.items()
                }
            )


def rounded(p, q=".1"):
    return D(str(p)).quantize(D(q), ROUND_HALF_UP)


def twice(p):
    return rounded(rounded(p, ".01"))


def estimate(cells):
    def S(k):
        return math.fsum(float(r[k]) for r in cells)

    n, cases = int(S("n")), int(S("cases"))
    den = S("den_w")
    p = S("case_w") / den
    se = math.sqrt(S("vxx") - 2 * p * S("vwx") + p * p * S("vww")) / den

    def logit_bound(sign):
        t = math.log(p / (1 - p)) + sign * Z * se / (p * (1 - p))
        return 100 / (1 + math.exp(-t))

    return dict(
        n=n,
        cases=cases,
        p=100 * p,
        unweighted=100 * cases / n,
        se=100 * se,
        low=100 * (p - Z * se),
        high=100 * (p + Z * se),
        logit_low=logit_bound(-1),
        logit_high=logit_bound(1),
    )


def matches(rows, source):
    # One row is a point and its two confidence limits.
    def score(key, ref, fn=rounded):
        return sum(fn(r[key]) == D(pub[ref]) for r, pub in rows)

    def endpoints(prefix):
        return sum(score(prefix + k, source + "_" + k) for k in ("low", "high"))

    return dict(
        rows=len(rows),
        point=score("p", source),
        via_hundredth=score("p", source, twice),
        unweighted=score("unweighted", source),
        wald_limits=endpoints(""),
        logit_limits=endpoints("logit_"),
        n_matches=(
            sum(r["n"] == int(pub["cdc_n"]) for r, pub in rows)
            if source == "cdc"
            else ""
        ),
    )


def run(path, out):
    out.mkdir(parents=True, exist_ok=True)
    cells = {
        (int(r["year"]), r["area"], r["variable"], r["group"]): r
        for r in read(path / "cells.csv")
    }
    pub = {
        (int(r["survey"]), r["area"], r["group"]): r
        for r in read(path / "published.csv")
    }

    def pool(y, geos, g, c="_SEX"):
        return estimate(
            [cells[y, a, c if g != "Total" else "_SEX", g] for a in sorted(geos)]
        )

    def states(y):
        return {
            a
            for (yy, a, c, g), r in cells.items()
            if yy == y and r["scope"] == "state_dc"
        }

    def geos(y, mask):
        want = (states(y) - {"DC"}) | set(k for k, b in zip(EXTRAS, mask) if b)
        return {a for a in want if (y, a, "_SEX", "Total") in cells}

    def compare(y, a, g, frame, c):
        return pool(y, frame, g, c), pub[y, a, g]

    def totals(y, area):
        return pool(y, area, "Total")["p"]

    national = []
    flags = []
    summary = []
    fixed = states(2024) & states(2025)
    for y in YEARS:
        main = states(y)
        full = geos(y, (1, 1, 1, 1))
        base = totals(y, main)
        headline = D(pub[y, "US", "Total"]["ahr"])
        for g in ("Total",) + GROUPS:
            v = {a: D(pub[y, a, g]["ahr"]) for a in sorted(main)}
            p = pool(y, main, g)
            alt = pool(y, main, g, "SEXVAR")
            whole = pool(y, full, g)
            national.append(
                dict(
                    **pub[y, "US", g],
                    areas=len(main),
                    median=median(v.values()),
                    median_no_dc=median(x for k, x in v.items() if k != "DC"),
                    mean=mean(v.values()).quantize(D(".000001")),
                    **p,
                    states_no_dc=pool(y, main - {"DC"}, g)["p"],
                    sexvar=alt["p"],
                    sexvar_n=alt["n"],
                    all_p=whole["p"],
                    all_n=whole["n"],
                    all_low=whole["low"],
                    all_high=whole["high"],
                    all_sexvar=pool(y, full, g, "SEXVAR")["p"],
                    fixed47=pool(y, fixed, g)["p"] if y >= 2024 else ""
                )
            )
            if g == "Total":
                continue
            # Illustrative strict threshold, using like-precision comparisons.
            row = []
            for a, local in v.items():
                exact = pool(y, {a}, g)["p"]
                cdc_local = D(pub[y, a, g]["cdc"])
                cdc_total = D(pub[y, "US", "Total"]["cdc"])
                h = local > headline
                b = local > rounded(base)
                e = exact > base
                # Treat displayed nearest-tenth values as closed intervals for a conservative check.
                robust = local - D(".05") > D(str(base)) and local + D(
                    ".05"
                ) < headline - D(".05")
                row.append(
                    dict(
                        year=y,
                        area=a,
                        group=g,
                        ahr=local,
                        local_p=exact,
                        headline=headline,
                        pooled=base,
                        cdc_local=cdc_local,
                        cdc_total=cdc_total,
                        above_headline=int(h),
                        above_pooled_display=int(b),
                        above_pooled_full=int(e),
                        switch_display=int(h != b),
                        switch_full=int(h != e),
                        strict_separation=int(robust),
                        printed_local_differs=int(local != cdc_local),
                        above_cdc=int(cdc_local > cdc_total),
                        switch_cdc=int(h != (cdc_local > cdc_total)),
                    )
                )
            flags.extend(row)
            summary.append(
                dict(
                    year=y,
                    group=g,
                    areas=len(main),
                    ties_headline=sum(vv == headline for vv in v.values()),
                    ties_pooled_display=sum(vv == rounded(base) for vv in v.values()),
                    **{
                        key: sum(r[key] for r in row)
                        for key in row[0]
                        if key.startswith(("above_", "switch_"))
                        or key in ("strict_separation", "printed_local_differs")
                    }
                )
            )
    write(out / "national.csv", national)
    write(out / "benchmark.csv", summary)
    write(out / "flags.csv", flags)

    quality = []
    residual = []
    for c, source in itertools.product(CODES, ["ahr", "cdc"]):
        for level in ["local", "national"]:
            for yr in [None, *YEARS]:
                rr = []
                for y in YEARS:
                    if yr is not None and yr != y:
                        continue
                    for a, g in itertools.product(
                        sorted(states(y)) if level == "local" else ["US"], GROUPS
                    ):
                        r, t = compare(
                            y, a, g, {a} if level == "local" else states(y), c
                        )
                        rr.append((r, t))
                        if yr is None and (
                            rounded(r["p"]) != D(t[source])
                            or (source == "cdc" and r["n"] != int(t["cdc_n"]))
                        ):
                            residual.append(
                                dict(
                                    source=source,
                                    variable=c,
                                    year=y,
                                    area=a,
                                    group=g,
                                    published=t[source],
                                    calculated=r["p"],
                                    rounded=rounded(r["p"]),
                                    via_hundredth=twice(r["p"]),
                                    n=r["n"],
                                    published_n=t["cdc_n"] if source == "cdc" else "",
                                )
                            )
                quality.append(
                    dict(
                        scope=level,
                        source=source,
                        variable=c,
                        year=yr or "all",
                        **matches(rr, source)
                    )
                )
    write(out / "agreement.csv", quality)
    write(out / "mismatches.csv", residual)

    # Test every fixed inclusion rule for DC and the three represented territories.
    controls = []
    detail = []
    for c in CODES:
        for mask in itertools.product((1, 0), repeat=4):
            spec = dict(variable=c, **dict(zip(EXTRAS, mask)))
            rr = []
            headlines = 0
            for y in YEARS:
                frame = geos(y, mask)
                headlines += rounded(totals(y, frame)) == D(
                    pub[y, "US", "Total"]["ahr"]
                )
                for g in GROUPS:
                    r, t = compare(y, "US", g, frame, c)
                    rr.append((r, t))
                    detail.append(
                        dict(
                            **spec,
                            year=y,
                            group=g,
                            ahr=t["ahr"],
                            ahr_low=t["ahr_low"],
                            ahr_high=t["ahr_high"],
                            **r,
                            direct=rounded(r["p"]),
                            via_hundredth=twice(r["p"])
                        )
                    )
            scores = matches(rr, "ahr")
            del scores["n_matches"]
            controls.append(dict(**spec, **scores, headlines=headlines))
    write(out / "controls.csv", controls)
    write(out / "candidates.csv", detail)
    print(
        "PASS wrote aggregate tables for three surveys and",
        len(controls),
        "candidate combinations.",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs", type=Path, default=ROOT)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    run(args.inputs, args.out)
