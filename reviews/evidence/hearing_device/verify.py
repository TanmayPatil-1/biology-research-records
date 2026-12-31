"""Offline arithmetic and cross-implementation checks for the range exercise."""

import argparse
import csv
from math import isclose
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = {15: 2.131449546, 16: 2.119905299, 30: 2.042272456}


def check(v, msg):
    if not v:
        raise ValueError(msg)


def same(a, b):
    check(isclose(float(a), float(b), rel_tol=0.0, abs_tol=1e-7), f"{a} versus {b}")


def rows(folder, name):
    with (folder / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--folder", type=Path, default=HERE)
    root = p.parse_args().folder
    get = lambda n: rows(root, n)
    name = lambda r: (r["rule"], r["screen"], r["cutoff_db"], r["age_adjusted"])
    levels = {(name(r), r["start"]): r for r in get("levels")}
    change = {name(r): r for r in get("changes")}
    jk = {name(r): r for r in get("jackknife")}
    screens = {(r["rule"], r["screen"], r["start"]): r for r in get("screens")}
    sources = {(r["rule"], r["start"]): r for r in get("support")}
    for d, n in [
        (levels, 264),
        (change, 88),
        (jk, 88),
        (screens, 66),
        (sources, 6),
        (get("tails"), 12),
        (get("mode"), 12),
    ]:
        same(len(d), n)
    nmax = {"2005": 110, "2009": 110, "2017": 95}
    book = {(r["start"], r["field"]): r for r in rows(HERE, "codebooks")}
    same(len(book), 12)
    for r in get("tails"):
        field = (
            "AUX"
            + ("U" if r["source"] == "original" else "R")
            + "8K"
            + r["ear"][0].upper()
        )
        doc = book[r["start"], field]
        same(doc["codebook_all_ages_max"], r["max_db"])
        check(
            int(doc["codebook_all_ages_n"]) >= int(r["numeric"]),
            "older counts vs codebook",
        )

        same(
            r["people"],
            sum(
                int(r[k])
                for k in ("numeric", "no_response", "could_not_obtain", "blank")
            ),
        )
        bins = {int(k[2:]): int(x) for k, x in r.items() if k.startswith("at")}
        same(r["numeric"], sum(bins.values()) + int(r["below80"]))
        same(r["max_db"], max(k for k in bins if bins[k]))
        if r["source"] == "original":
            same(r["max_db"], nmax[r["start"]])
    for y, total in zip(("2005", "2009", "2017"), (827, 1058, 961)):
        mb = [r for r in get("mode") if r["start"] == y]
        same(sum(int(r["n"]) for r in mb), total)
    for (rule, sc, y), r in screens.items():
        base = sources[rule, y]
        for k in ["4", "7"]:
            same(int(r["n" + k]) + int(r["excluded" + k]), base["n" + k])
        if sc != "all_100_except_8k_90":
            same(r["excluded4"], 0)
        if sc == "unused_common_observed":
            for f in ("3k", "6k", "8k"):
                same(
                    r["limit_" + f],
                    min(
                        int(x["max_" + f]) for (k, t), x in sources.items() if k == rule
                    ),
                )
        check(int(r["n7"]) <= int(r["n4"]), "nesting")
        check(
            int(r["excluded7_ge35"]) <= int(r["excluded7_ge20"]) <= int(r["excluded7"]),
            "exclusions",
        )
        if sc == "unchanged":
            n = [
                int(screens[rule, "only_8k_" + str(z), y]["n7"])
                for z in range(80, 111, 5)
            ]
            check(n == sorted(n), "threshold nesting")
            same(n[-1], r["n7"])
    print(
        "PASS ear totals and support, empirical maxima, threshold nesting and 66 count comparisons."
    )
    for r in [*levels.values(), *change.values()]:
        v = lambda k: float(r[k])
        same(v("value4") - v("value7"), r["delta_pp"])
        same(v("var4") + v("var7") - 2 * v("cov74"), v("se_pp") ** 2)
        for prefix in ["", "vs_unchanged_"] if "vs_unchanged_low" in r else [""]:
            for k, sign in [("low", -1), ("high", 1)]:
                same(
                    v(prefix + k),
                    v(prefix + "delta_pp")
                    + sign * T[int(r["df"])] * v(prefix + "se_pp"),
                )
    print(
        "PASS nominal intervals for 264 levels, 88 changes and 88 changes relative to the original."
    )
    for key, r in change.items():
        rule, sc, cut, adj = key
        ref = change[rule, "unchanged", cut, adj]
        a, b = [levels[key, t] for t in ("2005", "2017")]
        for k in ("value7", "value4", "delta_pp"):
            same(r[k], float(b[k]) - float(a[k]))
        for k in ("var7", "var4", "cov74", "df"):
            same(r[k], float(b[k]) + float(a[k]))
        same(r["vs_unchanged_delta_pp"], float(r["delta_pp"]) - float(ref["delta_pp"]))
        if sc != "all_100_except_8k_90":
            same(r["value4"], ref["value4"])
        if sc == "only_8k_110":
            for k in ("value7", "value4", "delta_pp", "se_pp"):
                same(r[k], ref[k])
            same(r["vs_unchanged_se_pp"], 0)
        for i in ["7", "4"]:
            same(float(r["change" + i + "_se"]) ** 2, r["var" + i])
        alt = jk[key]
        for k, j in [
            ("value7", "change7"),
            ("value4", "change4"),
            ("delta_pp", "paired"),
            ("se_pp", "se_derivative"),
            ("vs_unchanged_delta_pp", "vs_unchanged"),
            ("vs_unchanged_se_pp", "vs_unchanged_se_derivative"),
        ]:
            same(r[k], alt[j])
        for y in nmax:
            for k in ("n4", "n7"):
                same(screens[rule, sc, y][k], alt[k + "_" + y])
    print(
        "PASS alternate XPT reader on every denominator, 88 changes and 176 numerical derivative SEs."
    )
    for file in ("grades", "changes"):
        count = 0
        for r in rows(HERE.parent / "hearing_severity", file):
            if r["rule"] not in ("strict", "reconstruct") or r["grade"] not in (
                "ge35",
                "all",
            ):
                continue
            key = (
                r["rule"],
                "unchanged",
                "35" if r["grade"] == "ge35" else "20",
                r["age_adjusted"],
            )
            new = levels[key, r["start"]] if file == "grades" else change[key]
            for col in ["value7", "value4", "delta_pp", "se_pp", "low", "high"]:
                same(new[col], r[col])
            count += 1
        same(count, 24 if file == "grades" else 8)
    print("PASS 32 unchanged comparisons against the previous severity analysis.")


if __name__ == "__main__":
    main()
