"""Offline checks from the released aggregate tables. Standard library only."""

import csv, hashlib, tempfile, subprocess, sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
YEARS = (2023, 2024, 2025)
CODES = ("_SEX", "SEXVAR")
SEXES = ("Female", "Male")
EXTRA = {"GU", "PR", "VI"}
EXPECTED = {2023: (34.3, 33.5, 32.1), 2024: (34.2, 34, 32.3), 2025: (33.6, 34.3, 32.7)}
MISSING = {2023: {"KY", "PA"}, 2024: {"TN"}, 2025: {"CA", "MS", "NV"}}


def require(ok, context):
    if not ok:
        raise ValueError(context)


def table(name):
    with (ROOT / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def index(name, *cols):
    rows = table(name)
    idx = {tuple(r[k] for k in cols): r for r in rows}
    require(len(rows) == len(idx), "keys " + name)
    return idx


def q(p):
    return p.quantize(D(".1"), ROUND_HALF_UP)


def close(p, v, tolerance="0.000000006"):
    require(abs(p - D(v)) < D(tolerance), f"values {p}, {v}")


def sumcol(cells, k):
    return sum(D(d[k]) for d in cells)


def rate(rows):
    return 100 * sumcol(rows, "case_w") / sumcol(rows, "den_w")


def verify():
    sums = ROOT / "SHA256SUMS"
    if sums.exists():
        for line in sums.read_text().splitlines():
            sha, file = line.split("  ")
            require(hashlib.sha256((ROOT / file).read_bytes()).hexdigest() == sha, file)
    cells = index("cells", "year", "area", "variable", "group")
    pub = index("published", "survey", "area", "group")
    coverage = index("coverage", "year", "scope")
    books = index("books", "year")
    flags = index("flags", "year", "area", "group")
    nt = index("national", "survey", "group")
    states = {k[1] for k, v in cells.items() if v["scope"] == "state_dc"}
    require(
        len(states) == 51 and "DC" in states and len(cells) == 775 and len(pub) == 495,
        "rows",
    )
    common = states - MISSING[2024] - MISSING[2025]
    require(len(common) == 47, "fixed panel")

    def get(y, areas, g="Total", c="_SEX"):
        return [
            cells[str(y), a, c if g != "Total" else "_SEX", g] for a in sorted(areas)
        ]

    def A(y, a, g):
        return D(pub[str(y), a, g]["ahr"])

    sex_rows = []
    changes = [0, 0, 0]
    for year in YEARS:
        y = str(year)
        frame = states - MISSING[year]
        areas = frame | (EXTRA - ({"VI"} if year == 2025 else set()))
        require({a for (t, a, _, _) in cells if t == y} == areas, "coverage")
        require(
            {a for (t, a, g), r in pub.items() if t == y and a != "US" and r["ahr"]}
            == frame,
            "AHR coverage",
        )
        require(
            {a for (t, a, g), r in pub.items() if t == y and a != "US" and r["cdc"]}
            == areas,
            "CDC coverage",
        )
        require(
            tuple(float(A(year, "US", g)) for g in ("Total",) + SEXES)
            == EXPECTED[year],
            "national transcription",
        )
        for scope, which in [("all", areas), ("state_dc", frame)]:
            summary = coverage[y, scope]
            for target, src in [
                ("records", "all_n"),
                ("valid_n", "n"),
                ("cases", "cases"),
            ]:
                require(
                    sumcol(get(y, which), src) == D(summary[target]), "survey counts"
                )
            require(
                summary["pregnant_valid_n"] == "0"
                and int(summary["sex_different_valid_n"]) == [162, 121, 0][year - 2023],
                "coding checks",
            )
            for code, label in zip(CODES, ("calculated", "recorded")):
                for g in SEXES:
                    count = sumcol(get(y, which, g, code), "all_n")
                    if scope == "all":
                        require(
                            count == D(books[y,][g.lower() + "_" + label + "_n"]),
                            "sex coding vs CDC book",
                        )
                    if g == "Male":
                        require(
                            count == D(summary["male_" + label + "_n"]), "male count"
                        )
        require(
            coverage[y, "all"]["cases"] == books[y,]["cases"]
            and D(coverage[y, "all"]["records"]) - D(coverage[y, "all"]["valid_n"])
            == D(books[y,]["missing_bmi"]),
            "BMI counts vs CDC book",
        )
        for a in areas:
            total = cells[y, a, "_SEX", "Total"]
            require(int(total["n"]) == int(pub[y, a, "Total"]["cdc_n"]), "CDC area n")
            for code in CODES:
                pair = [cells[y, a, code, g] for g in SEXES]
                for k in ["all_n", "n", "cases", "den_w", "case_w"]:
                    close(sumcol(pair, k), total[k], "0.000002")
        base = rate(get(y, frame))
        headline = A(y, "US", "Total")
        for g in ("Total",) + SEXES:
            r = nt[y, g]
            local = [A(y, a, g) for a in frame]
            require(
                (
                    q(median(local)) == A(y, "US", g)
                    if g == "Total"
                    else q(median(local)) != A(y, "US", g)
                ),
                "display medians",
            )
            close(rate(get(y, frame, g)), r["p"])
            close(rate(get(y, areas, g)), r["all_p"])
            if year >= 2024:
                close(rate(get(y, common, g)), r["fixed47"])
            require(
                sumcol(get(y, frame, g, "SEXVAR"), "n") == D(pub[y, "US", g]["cdc_n"]),
                "CDC national n",
            )
            require(
                q(rate(get(y, frame, g, "SEXVAR"))) == D(pub[y, "US", g]["cdc"]),
                "CDC national p",
            )
            for a in frame:
                p = rate(get(y, {a}, g))
                value = A(y, a, g)
                require(q(p) == value, "AHR local value")
                if g == "Total":
                    continue
                sex_rows.append((y, a, g))
                r = flags[y, a, g]
                cdc_local = D(pub[y, a, g]["cdc"])
                cdc_total = D(pub[y, "US", "Total"]["cdc"])
                require(
                    cdc_local == D(r["cdc_local"]) and cdc_total == D(r["cdc_total"]),
                    "CDC flag source",
                )
                require(
                    (cdc_local > cdc_total) == (value > q(base)), "official-only yield"
                )
                flips = (
                    int((value > headline) != (q(p) > q(base))),
                    int((value > headline) != (p > base)),
                    int(base + D(".05") < value < headline - D(".10")),
                )
                require(
                    flips
                    == tuple(
                        int(r[k])
                        for k in ("switch_display", "switch_full", "strict_separation")
                    ),
                    "benchmark flags",
                )
                changes = [x + z for x, z in zip(changes, flips)]
        require(
            (A(y, "US", "Female") > headline) == (year == 2025)
            and rate(get(y, frame, "Female")) > base,
            "Female comparison",
        )
        require(
            A(y, "US", "Male") < headline and rate(get(y, frame, "Male")) < base,
            "Male comparison",
        )
    require(
        changes == [25, 27, 21] and len(sex_rows) == len(flags) == 294,
        "benchmark counts",
    )
    require(
        sum(D(pub[y, a, g]["ahr"]) != D(pub[y, a, g]["cdc"]) for y, a, g in sex_rows)
        == 32,
        "local differences",
    )

    def above(y, a, g, src):
        return D(pub[y, a, g][src]) > D(pub[y, "US", "Total"][src])

    official = [{k for k in sex_rows if above(*k, src)} for src in ("ahr", "cdc")]
    require(
        list(map(len, official)) == [139, 164]
        and official[0] < official[1]
        and len({k[1] for k in official[1] - official[0]}) == 16,
        "published comparisons",
    )
    print(
        "PASS published-only benchmark check, 139 vs 164 above, identical 25 changes in 16 jurisdictions despite 32 local value differences."
    )
    print(
        "PASS codebooks, survey coverage, 155 local partitions under both codings, 147 AHR totals, 294 AHR sex estimates."
    )
    for code, expect in zip(CODES, [(294, 262, 262), (272, 282, 294)]):
        vals = [
            (rate([cells[y, a, code, g]]), D(cells[y, a, code, g]["n"]), pub[y, a, g])
            for y, a, g in sex_rows
        ]
        require(
            tuple(
                sum(q(p) == D(r[source]) for p, n, r in vals)
                for source in ["ahr", "cdc"]
            )
            + (sum(n == D(r["cdc_n"]) for p, n, r in vals),)
            == expect,
            "local controls",
        )
        if code == "SEXVAR":
            require(
                max(abs(p - D(r["cdc"])) for p, n, r in vals) < D(".055"),
                "CDC residual",
            )
    print(
        "PASS official national counts, six CDC subgroup points, local coding controls, 25 displayed switches, 27 full precision, 21 strictly separated."
    )
    grid = table("controls")
    candidates = index(
        "candidates", "variable", "DC", "GU", "PR", "VI", "year", "group"
    )
    require(len(grid) == 32 and len(candidates) == 192, "grid")
    winners = []
    via = []
    for row in grid:
        spec = tuple(row[k] for k in ("variable", "DC", "GU", "PR", "VI"))
        code = spec[0]
        added = {a for a, b in zip(("DC", "GU", "PR", "VI"), spec[1:]) if b == "1"}
        counts = [0, 0, 0]
        for year in YEARS:
            y = str(year)
            frame = (states - MISSING[year] - {"DC"}) | (
                added - ({"VI"} if year == 2025 else set())
            )
            require(q(rate(get(y, frame))) != A(y, "US", "Total"), "headline control")
            for g in SEXES:
                subset = get(y, frame, g, code)
                r = candidates[spec + (y, g)]
                p = rate(subset)
                close(p, r["p"])
                ratio = p / 100
                # Form the variance contribution per jurisdiction before summing.
                variance = sum(
                    D(t["vxx"]) + ratio * (ratio * D(t["vww"]) - 2 * D(t["vwx"]))
                    for t in subset
                )
                se = 100 * variance.sqrt() / sumcol(subset, "den_w")
                close(se, r["se"])
                counts[0] += q(p) == A(y, "US", g)
                counts[1] += q(p.quantize(D(".01"), ROUND_HALF_UP)) == A(y, "US", g)
                for sign, key in [(-1, "low"), (1, "high")]:
                    bound = p + sign * D("1.959963984540054") * se
                    close(bound, r[key])
                    counts[2] += q(bound) == D(pub[y, "US", g]["ahr_" + key])
        require(
            counts == [int(row[k]) for k in ("point", "via_hundredth", "wald_limits")],
            "candidate controls",
        )
        if counts[0] == 6 and counts[2] == 12:
            winners.append(spec)
        if counts[1] == 6 and counts[2] == 12:
            via.append(spec)
    require(
        set(winners) == {("_SEX", "1", "1", "1", vi) for vi in "01"} and len(via) == 8,
        "specificity",
    )
    print(
        "PASS decimal reconstruction of all 192 candidate points and Wald intervals, two exact rules, eight with two-step rounding."
    )
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [sys.executable, "-B", str(ROOT / "analyze.py"), "--out", tmp],
            check=True,
            capture_output=True,
        )
        files = list(Path(tmp).glob("*.csv"))
        require(
            len(files) == 7
            and all(f.read_bytes() == (ROOT / f.name).read_bytes() for f in files),
            "output replay",
        )
    print("PASS seven output files replayed offline from aggregate inputs.")


if __name__ == "__main__":
    verify()
