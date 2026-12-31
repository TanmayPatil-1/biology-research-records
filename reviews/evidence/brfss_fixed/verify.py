"""Recheck the fixed mix and reversal threshold from published aggregate files."""

from pathlib import Path
from math import sqrt, isclose
import csv
from decimal import Decimal as D, ROUND_HALF_UP

HERE = Path(__file__).resolve().parent


def rows(f):
    return list(csv.DictReader((HERE / f).open()))


def eq(a, b):
    assert isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-8), (a, b)


def main():
    ref = {
        (int(r["STATE"]), int(r["band"])): int(r["POPESTIMATE2024"])
        for r in rows("results/reference.csv")
    }
    assert len(ref) == 306 and min(ref.values()) > 0
    total = sum(ref.values())
    changed = {6, 28, 32, 47}
    absent = sum(v for (state, age), v in ref.items() if state in changed)
    ret = sum(v for (state, age), v in ref.items() if state == 47)
    assert total == 266978268 and absent == 41505398
    share = absent / total
    annual = {(int(r["year"]), r["mode"]): r for r in rows("results/annual.csv")}
    assert len(annual) == 24 and all(
        int(r["cells_under_50"]) == 0 for r in annual.values()
    )
    assert all(
        int(r["states"]) == 4 for (year, group), r in annual.items() if year <= 2023
    )
    summary = {r["mode"]: r for r in rows("results/summary.csv")}
    assert set(summary) == {"all", "three", "six"}
    for mix, r in summary.items():
        a, b = annual[2024, mix], annual[2025, mix]
        eq(r["reference_adults"], total)
        eq(r["missing_share"], share)
        point = float(b["contribution"]) - float(a["contribution"])
        se = sqrt(float(a["variance"]) + float(b["variance"]))
        eq(r["contribution_se"], se)
        eq(point, r["common_contribution"])
        eq(r["common_only_pp"], point / (1 - share))
        eq(r["needed_pp"], -point / share)
        for sign, name, reverse in [(-1, "low", "high"), (1, "high", "low")]:
            eq(r["contribution_" + name], point + sign * 1.96 * se)
            eq(r["needed_" + reverse], -(point + sign * 1.96 * se) / share)
        cross = point - float(a["switch_observed"]) + float(b["switch_observed"])
        eq(r["worst_low"], cross - 100 * ret / total)
        eq(r["worst_high"], cross + 100 * (absent - ret) / total)
        eq(float(r["worst_high"]) - float(r["worst_low"]), 100 * share)
    prior = rows("results/history.csv")
    assert len(prior) == 15
    for r in prior:
        a, b = annual[int(r["start"]), r["mode"]], annual[int(r["end"]), r["mode"]]
        val = float(b["contribution"]) - float(a["contribution"])
        se = sqrt(float(a["variance"]) + float(b["variance"]))
        eq(val, r["change"])
        eq(se, r["se"])
        eq(r["low"], val - 1.96 * se)
        eq(r["high"], val + 1.96 * se)
    pub = rows("agency/published_age.csv")
    labels = {int(r["state"]): r["code"] for r in pub}
    assert len(pub) == 612 and {labels[k] for k in changed} == {"TN", "CA", "NV", "MS"}
    rates = {}
    for y, expect, n in [(2024, {47}, 407742), (2025, {6, 28, 32}, 318092)]:
        collect = [r for r in pub if int(r["year"]) == y]
        assert len(collect) == 306
        assert {int(r["state"]) for r in collect if not r["percent"]} == expect
        assert sum(int(r["n"] or 0) for r in collect) == n
        rates[y] = {
            (int(r["state"]), int(r["band"])): float(r["percent"])
            for r in collect
            if r["percent"]
        }
    common = set(rates[2024]) & set(rates[2025])
    assert len(common) == 47 * 6 and len(rates[2024]) + len(rates[2025]) == 588
    weighted = sum((rates[2025][k] - rates[2024][k]) * ref[k] for k in common)
    eq(weighted / total, -0.11775256179278)
    eq(-weighted / absent, 0.75742858796343)
    assert abs(weighted / total - float(summary["six"]["common_contribution"])) < 0.01
    published = {(r["year"], r["code"], r["band"]): r for r in pub if r["percent"]}
    raw = {
        (r["year"], r["code"], r["band"]): D(r["estimated"])
        for r in rows("agency/raw_rates.csv")
    }
    assert set(published) == set(raw) and len(raw) == 588
    common_part = 0
    for yearly in rows("agency/check.csv"):
        y = yearly["year"]
        keys = [k for k in published if k[0] == y]
        direct = sum(
            raw[k].quantize(D(".1"), rounding=ROUND_HALF_UP)
            == D(published[k]["percent"])
            for k in keys
        )
        double = sum(
            raw[k]
            .quantize(D(".01"), rounding=ROUND_HALF_UP)
            .quantize(D(".1"), rounding=ROUND_HALF_UP)
            == D(published[k]["percent"])
            for k in keys
        )
        assert len(keys) == int(yearly["compared_cells"]) == int(yearly["exact_counts"])
        assert (direct, double) == (
            int(yearly["within_half_unit"]),
            int(yearly["two_stage_matches"]),
        )
        for k in keys:
            key = (int(published[k]["state"]), int(k[2]))
            if key in common:
                common_part += float(raw[k]) * ref[key] * (1 if y == "2025" else -1)
        print(
            f"{y}: direct rounding {direct}/{len(keys)}, two-step rounding {double}/{len(keys)}"
        )
    eq(common_part / total, summary["six"]["common_contribution"])
    print(
        "PASS 306 Census cells, three fixed-reference sensitivity analyses and 15 earlier changes"
    )
    print("PASS independent published-rate reconstruction, 282 common state-age cells")
    print(
        f"Contribution {weighted/total:+.5f} points, change in common frame {weighted/(total-absent):+.5f}, offset {-weighted/absent:+.5f}"
    )
    print(
        "The threshold is conditional on a noisy contribution. No probability is attached to unobserved changes."
    )


if __name__ == "__main__":
    main()
