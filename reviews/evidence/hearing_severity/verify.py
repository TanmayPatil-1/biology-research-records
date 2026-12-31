"""Verify aggregate severity calculations from the published CSV files offline."""

import argparse
import csv
from math import sqrt, isclose
from pathlib import Path

HERE = Path(__file__).resolve().parent
# t quantiles at .975 and 1 − .05/(2 × 64)
T = {
    15: (2.131449546, 4.194682632),
    16: (2.119905299, 4.132629149),
    30: (2.042272456, 3.737529319),
}


def equal(x, y):
    if not isclose(float(x), float(y), rel_tol=0, abs_tol=1e-7):
        raise ValueError(f"mismatch {x} and {y}")


def read(folder, file):
    with (folder / (file + ".csv")).open() as f:
        return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", type=Path, default=HERE)
    args = parser.parse_args()
    levels = read(args.folder, "grades")
    change = read(args.folder, "changes")
    adj = lambda r: int(r["age_adjusted"])
    year = lambda r: int(r["start"]) if "end" not in r else 0
    data = {(year(r), r["rule"], adj(r), r["grade"]): r for r in levels + change}
    equal(len(levels), 90)
    equal(len(change), 30)
    equal(len(data), 120)
    nwide = 0
    for (y, rule, a, g), r in data.items():
        val = lambda k: float(r[k])
        for k in ["value7", "value4", "delta_pp"] + (
            [] if not y else ["cases7", "cases4", "added_cases"]
        ):
            if g in ("all", "ge35"):
                parts = ("ge35", "mild") if g == "all" else ("moderate", "ge50")
                equal(r[k], sum(float(data[y, rule, a, j][k]) for j in parts))
        if y:
            equal(val("n4") - val("n7"), r["added"])
            equal(val("cases4") - val("cases7"), r["added_cases"])
            for k in ["n4", "n7", "cases4", "cases7"]:
                equal(r[k], data[y, rule, 0, g][k])
        else:
            early = data[2005, rule, a, g]
            late = data[2017, rule, a, g]
            for k in ["value7", "value4", "delta_pp"]:
                equal(r[k], float(late[k]) - float(early[k]))
            for k in ["var7", "var4", "cov74", "df"]:
                equal(r[k], float(late[k]) + float(early[k]))
        if rule == "strict_outside_666_ok":
            equal(val("delta_pp"), 0)
            equal(val("se_pp"), 0)
            equal(val("value7"), data[y, "strict", a, g]["value4"])
        nominal, wide = T[int(r["df"])]
        equal(r["critical"], nominal)
        equal(val("value4") - val("value7"), r["delta_pp"])
        equal(val("se_pp") ** 2, val("var4") + val("var7") - 2 * val("cov74"))
        for s, k in [(-1, "low"), (1, "high")]:
            for i in ["7", "4"]:
                equal(r[k + i], val("value" + i) + s * nominal * sqrt(val("var" + i)))
            equal(r[k], val("delta_pp") + s * nominal * val("se_pp"))
            if r["critical64"]:
                equal(r["critical64"], wide)
                equal(r[k + "64"], val("delta_pp") + s * wide * val("se_pp"))
        nwide += bool(r["critical64"])
    equal(nwide, 64)
    print(
        "PASS 90 levels and 30 changes, grade decomposition, control, paired covariance and 64 adjusted intervals."
    )
    parent = HERE.parent / "hearing_quality" / "results"
    compared = 0
    for file in ("rules", "contrasts"):
        for r in read(parent, file):
            if file == "contrasts" and r["start"] != "2005":
                continue
            ref = data.get((year(r), r["rule"], adj(r), "all"))
            if ref is None:
                continue
            for k in ("delta_pp", "se_pp", "low", "high"):
                equal(ref[k], r[k])
            for i in ("4", "7"):
                equal(
                    ref["value" + i],
                    r["rate" + i] if file == "rules" else r["change" + i + "_pp"],
                )
            compared += 1
    equal(compared, 24)
    print("PASS 24 comparisons to the prior ≥20 dB reanalysis.")
    all_complete = read(args.folder, "complete")
    equal(len(all_complete), 18)
    bounds = {
        (int(r["start"]), int(r["mix"] == "fixed_2000")): r
        for r in read(HERE.parent / "hearing_bounds", "bounds")
        if r["target"] == "complete"
    }
    for r in all_complete:
        y, a, g = year(r), adj(r), r["grade"]
        b = bounds[y, a]
        equal(r["full_n"], b["denominator_n"])
        equal(r["unknown_n"], b["unresolved_n"])
        equal(float(r["upper_pct"]) - float(r["lower_pct"]), b["unresolved_pct"])
        if g == "all":
            equal(r["lower_pct"], b["lower"])
            equal(r["upper_pct"], b["upper"])
        if not a:
            observed = float(data[y, "strict", a, g]["value4"])
            equal(r["lower_pct"], observed * (1 - float(b["unresolved_pct"]) / 100))
    print(
        "PASS 18 completed-component point ranges and comparison with the existing bounds."
    )

    study = {
        (r["start"], r["group"]): r
        for r in read(HERE.parent / "hearing" / "data", "paper")
    }
    paper = read(args.folder, "paper")
    equal(len(paper), 15)
    misses = set()
    for r in paper:
        y, g = r["start"], r["grade"]
        p = study[y, g]
        for field in ("n", "cases"):
            equal(p[field], r["reported_" + field])
            equal(p[field], r["rebuilt_" + field])
        equal(p["percent"], r["reported_pct"])
        if g != "unilateral":
            ref = data[int(y), "reconstruct", 0, g]
            equal(r["rebuilt_pct"], ref["value7"])
            equal(r["rebuilt_cases"], ref["cases7"])
        match = abs(float(p["percent"]) - float(r["rebuilt_pct"])) <= 0.05000001
        equal(int(match), r["matches_precision"])
        if not match:
            misses.add((y, g))
    if misses != {("2005", "ge50"), ("2009", "ge50")}:
        raise ValueError("published comparisons changed")
    print(
        "PASS 15 published denominators and counts. 13 of 15 weighted percentages agree to printed precision."
    )
    jk = read(args.folder, "jackknife_check")
    equal(len(jk), 16)
    for r in jk:
        y = 0 if r["period"] == "2017-2005" else int(r["period"])
        a = int(r["mix"] == "fixed_2000")
        ref = data[y, "strict", a, r["grade"]]
        for k, j in [
            ("value7", "seven"),
            ("value4", "four"),
            ("delta_pp", "four_minus_seven"),
            ("se_pp", "linearized_se_check"),
        ]:
            equal(ref[k], r[j])
        t = T[int(r["df"])][0]
        for s, k in [(-1, "low"), (1, "high")]:
            equal(float(r["four_minus_seven"]) + s * t * float(r["se_paired"]), r[k])
    print(
        "PASS all 16 comparisons with a second XPT reader, separate membership rules and numerical SE derivatives."
    )


if __name__ == "__main__":
    main()
