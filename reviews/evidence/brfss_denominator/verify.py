"""Offline integrity, codebook totals, arithmetic and interval checks."""

import hashlib
from decimal import Decimal as D, localcontext
from summarize import HERE, read, tenth, tables


def check(value, label):
    if not value:
        raise ValueError(label)


def verify():
    for line in (HERE / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        check(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == expected, name)
    for spec in read(HERE / "sources.csv"):
        check(
            len(spec["sha256"]) == 64
            and int(spec["bytes"]) > 0
            and spec["url"].startswith("https://"),
            spec["name"],
        )
    source = HERE / "jurisdictions.csv"
    base = read(source)
    codes = (set(range(1, 57)) - {3, 7, 14, 43, 52}) | {66, 72}
    check(
        len(base) == 106
        and {(r["item"], int(r["fips"])) for r in base}
        == {(item, n) for n in codes for item in ["cost", "distress"]},
        "jurisdictions",
    )
    for r in base:
        for suffix in ["n", "w"]:
            check(
                0
                < D(r["event_" + suffix])
                < D(r["valid_" + suffix])
                <= D(r["n" if suffix == "n" else "total_w"]),
                "nested totals",
            )
        check((int(r["fips"]) < 60) == bool(r["census_adults"]), "Census coverage")
    for name, rows in tables(source).items():
        check(
            [{k: str(v) for k, v in row.items()} for row in rows] == read(HERE / name),
            name,
        )
    pairs = {r["item"]: r for r in read(HERE / "pairs.csv")}
    frames = read(HERE / "frames.csv")
    limits = read(HERE / "bounds.csv")
    alt = read(HERE / "alternatives.csv")
    check(len(frames) == 16 and len(limits) == 6 and len(alt) == 2, "dimensions")
    common = set()
    for item, case_count, valid_count in [
        ("cost", 34568, 400820),
        ("distress", 48343, 394029),
    ]:
        p = pairs[item]
        subset = [r for r in frames if r["item"] == item]

        def switches(r):
            return r["dc"] + r["gu"] + r["pr"]

        by_code = {switches(r): r for r in subset}
        matching = {
            k
            for k, r in by_code.items()
            if D(r["event_display_m"]) == D(p["millions"])
            and D(r["median_display"]) == D(p["percent"])
        }
        common = matching if item == "cost" else common & matching
        main = by_code["100"]
        full = by_code["111"]
        check(
            (int(full["n"]), int(full["valid_n"]), int(full["event_n"]))
            == (401958, valid_count, case_count),
            "CDC counts",
        )
        check(D(main["median_display"]) == D(p["percent"]), "AHR median")
        check(
            {switches(f) for f in subset if D(f["event_display_m"]) == D(p["millions"])}
            == {"100", "110"},
            "event weights",
        )
        check(
            all(tenth(D(f["valid_pct"])) != D(p["percent"]) for f in subset),
            "pooled valid",
        )
        census = next(r for r in alt if r["item"] == item)
        check(int(census["census_adults"]) == 257310949, "resident adult total")
        # Directly intersect count bands for each denominator, without dividing by rate.
        for interval in (r for r in limits if r["item"] == item):
            for label, value in [
                ("main_valid", main["valid_w"]),
                ("main_total", main["total_w"]),
                ("full_total", full["total_w"]),
                ("census", census["census_adults"]),
            ]:
                scale = D(value) / D("100000000")
                a, b = (D(interval["rate_" + side]) * scale for side in ["low", "high"])
                inside = max(a, D(interval["count_low_m"])) < min(
                    b, D(interval["count_high_m"])
                )
                check(int(interval["supports_" + label]) == int(inside), "overlap")
                if item == "cost":
                    check(not inside, "cost incompatibility on tested denominators")
        print(
            f"PASS {item} medians, CDC codebook frequencies, weight sums and feasibility checks"
        )
    check(common == {"100"}, "joint median and event match")
    print("PASS 16 frames, 6 denominator bands, 2 Census comparisons")


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 90
        verify()
