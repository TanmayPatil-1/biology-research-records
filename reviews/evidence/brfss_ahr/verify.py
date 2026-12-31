"""Recount aggregate comparisons and the earlier-edition checks without external access."""

from pathlib import Path
from decimal import Decimal as D
import csv

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def one(z):
    # All values considered here are nonnegative percentages.
    return D(int(D(z) * 10 + D("0.5"))) / 10


def require(ok, what):
    if not ok:
        raise ValueError(what)


def check():
    rows = read("screen.csv")
    require(
        len(rows) == len({(r["measure"], r["edition"]) for r in rows}) == 78, "panel"
    )
    expected = {
        2024: (25, 25, 9, 4, 23, 2, 1, 1127, 0),
        2025: (27, 27, 15, 5, 24, 4, 2, 1200, 0),
        2026: (26, 25, 10, 2, 24, 4, 3, 1151, 0),
    }
    for year, targets in expected.items():
        group = [r for r in rows if int(r["edition"]) == year]
        pairs = [r for r in group if r["us_gap"] != ""]
        for r in group:
            require(int(r["survey"]) == year - 1, "year")
            require(
                (D(r["mid_low"]) + D(r["mid_high"])) / 2 == D(r["median_dc"]), "median"
            )
            if r in pairs:
                x = D(r["us"])
                l, h = sorted((D(r["female_us"]), D(r["male_us"])))
                require(D(r["us_gap"]) == max(l - x, x - h, 0), "outside")

        def matches(col):
            return sum(D(r["us"]) == one(r[col]) for r in group)

        direct = sum(
            D(r[s + "_us"]) == one(r[s + "_median_dc"])
            for s in ("female", "male")
            for r in pairs
        )
        n = sum(int(r["local_n"]) for r in pairs)
        k = sum(D(r["us_gap"]) > D(".1") for r in pairs)
        exceptions = sum(int(r["local_gap_gt_01"]) for r in pairs)
        vals = (
            len(group),
            matches("median_dc"),
            matches("median_states"),
            matches("mean_dc"),
            len(pairs),
            direct,
            k,
            n,
            exceptions,
        )
        require(vals == targets, year)
        print(
            f"{year} Annual | median + DC {vals[1]}/{vals[0]} | states only {vals[2]} | mean + DC {vals[3]} | subgroup median {direct}/{2*len(pairs)} | outside by >0.1 US {k}/{len(pairs)}, state/DC {exceptions}/{n}"
        )
        if year == 2024:
            within = sum(D(r["us"]) == one(r["median_dc"]) for r in pairs)
            require(vals[1] > max(vals[0] / 2, vals[2], vals[3]), "prediction 1")
            require(direct < min(len(pairs), 2 * within), "prediction 2")
            require(k / len(pairs) > exceptions / n, "prediction 3")
            print("All three earlier-edition directional checks passed.")
    require(
        sum(int(r["local_outside"]) for r in rows if r["us_gap"] != "") == 0,
        "state control",
    )
    require(
        [
            (r["edition"], r["measure"])
            for r in rows
            if D(r["us"]) != one(r["median_dc"])
        ]
        == [("2026", "Binge Drinking")],
        "exception",
    )
    paired = [r for r in rows if r["us_gap"] != ""]
    require(
        len(paired) == 71
        and all(
            r["has_ci"] == "0" and D(r["us"]) == one(r["median_dc"]) for r in paired
        ),
        "paired headlines",
    )
    strata = [(r, p) for r in paired for p in ("female", "male")]
    require(
        len(strata) == 142 and all(r[p + "_has_ci"] == "1" for r, p in strata),
        "interval flags",
    )
    near = sum(
        abs(D(r[p + "_us"]) - D(r[p + "_median_dc"])) <= D(".1") for r, p in strata
    )
    require(near == 22, "subgroup rounding stress")
    print(
        "Same-measure check | 71/71 headline median matches, 0 reported intervals | 142 subgroup intervals, 22/142 within 0.1 point of the median"
    )
    a, b = read("obesity.csv")[-2:]
    require(a["common_n"] == b["common_n"] == "47", "obesity overlap")
    for field, goal in [
        ("ahr", "-0.6"),
        ("common_median", "-0.7"),
        ("pooled", "0.38"),
        ("common_pooled", "-0.18"),
    ]:
        require((D(b[field]) - D(a[field])).quantize(D(".01")) == D(goal), field)
    print(
        "2024 to 2025 obesity change | AHR -0.6 | common median -0.7 | pooled +0.38 | common pooled -0.18 points"
    )


if __name__ == "__main__":
    check()
