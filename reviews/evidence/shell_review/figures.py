"""Check figure numerators, denominators, displayed rates and source-table joins."""

import argparse
import csv
import sys
import json
import re
from copy import deepcopy
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
SDV = "single-dose-vial-discard-statement"
SUL = "sulfonamide-cross-allergy-discordance"
MAPPING = {
    "Overall eff. 2024-2026": "headline_core_fields_medguide_pdp",
    "Whole-label floor": "whole_label_floor",
    "SDV-only": "sdv_only",
    "2024 cohort": "eff_2024",
    "2025 cohort": "eff_2025",
    "2026 cohort": "eff_2026",
    "Repackager-inclusive": "repackager_inclusive",
}
ALIASES = {
    "glyburide (thin n=2)": "glyburide",
    "dorzolamide": "dorzolamide hydrochloride",
    "sotalol": "sotalol hydrochloride",
}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def index(rows, key):
    result = {r[key]: r for r in rows}
    require(len(result) == len(rows), "repeated key in " + key)
    return result


def pair(r):
    return int(r["numerator"]), int(r["denominator"])


def check(rows):
    keys = {(r["record"], r["label"]) for r in rows}
    require(len(rows) == len(keys) == 21, "expected 21 unique plot rows")
    require({k for s, k in keys if s == SDV} == set(MAPPING), "vial strata")
    require(sum(s == SUL for s, k in keys) == 14, "allergy strata")
    for r in rows:
        n, d = pair(r)
        require(d > 0 and 0 <= n <= d, "invalid counts")
        require(n == int(r["table_n"]) and d == int(r["table_d"]), "different counts")
        rate = (Decimal(100 * n) / d).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        require(rate == Decimal(r["pct"]), "percentage " + r["label"])
    v = {r["label"]: pair(r) for r in rows if r["record"] == SDV}
    totals = tuple(
        sum(v[str(year) + " cohort"][j] for year in (2024, 2025, 2026)) for j in (0, 1)
    )
    require(totals == v["Overall eff. 2024-2026"], "year totals")


def source_rows(repo):
    out = []
    for slug in (SDV, SUL):
        base = repo / slug / "results"
        data = read(base / "figure-data.csv")
        keyrows = read(base / "key_numbers.csv")
        allrows = read(base / "aggregates.csv")
        summary = json.loads((base / "summary.json").read_text(encoding="utf-8"))
        require(summary["status"] == "Preliminary", "status")
        head = summary["headline"]
        if slug == SDV:
            agg = index(allrows, "stratum")
            require(agg == index(keyrows, "stratum"), "vial tables differ")
            pairs = {lab: pair(agg[source]) for lab, source in MAPPING.items()}
            require(
                pair(head) == pairs["Overall eff. 2024-2026"], "vial headline counts"
            )
            for k, label in (
                ("pct", "Overall eff. 2024-2026"),
                ("whole_label_floor_pct", "Whole-label floor"),
            ):
                require(
                    Decimal(str(head[k])) == Decimal(agg[MAPPING[label]]["pct"]),
                    "vial headline percentage",
                )
            n, d = pairs["SDV-only"]
            require(
                head["sdv_only"] == f"{n}/{d} ({agg['sdv_only']['pct']}%)",
                "vial subset",
            )
            for r in data:
                require(
                    Decimal(r["pct"]) == Decimal(agg[MAPPING[r["stratum"]]]["pct"]),
                    "vial table percentage",
                )
        else:
            agg = index([r for r in allrows if r["stratum"] == "original"], "generic")
            keys = index(keyrows, "generic")
            require(set(agg) == set(keys) and len(agg) == 15, "original panel")
            pairs = {}
            for r in data:
                require(r["in_figure"].startswith("yes"), "panel selection")
                lab = r["generic"]
                name = ALIASES.get(lab, lab)
                a = agg[name]
                b = keys[name]
                n, d = int(a["warn_or_contra"]), int(a["n"])
                require(
                    n == int(b["orig_contra"]) + int(b["orig_warning"])
                    and d == int(b["orig_docs"]),
                    "allergy panel counts",
                )
                pairs[lab] = (n, d)
            require(
                set(agg) - {ALIASES.get(k, k) for k in pairs} == {"indapamide"},
                "unplotted row",
            )
            terms = re.findall(r"([a-z]+) (\d+)/(\d+)", head)
            expected = {
                "furosemide",
                "bumetanide",
                "torsemide",
                "celecoxib",
                "sumatriptan",
            }
            require(
                len(terms) == 5
                and {term[0] for term in terms} == expected
                and all(pairs[lab] == (int(n), int(d)) for lab, n, d in terms),
                "allergy headline counts",
            )
        for r in data:
            label = r["stratum" if slug == SDV else "generic"]
            n, d = pairs[label]
            out.append(
                dict(
                    record=slug,
                    label=label,
                    numerator=r["numerator"],
                    denominator=r["denominator"],
                    pct=r["pct"],
                    table_n=str(n),
                    table_d=str(d),
                )
            )
    return out


def verify(repo=None):
    rows = read(HERE / "plots.csv")
    check(rows)
    print("21 stored figure rows agree with paired counts and one-decimal percentages.")
    if repo is not None:
        direct = source_rows(repo)
        check(direct)
        require(rows == direct, "derived CSV differs from checkout")
        print(
            "Both figure panels, primary headline counts and corresponding table rows matched."
        )
    failures = 0
    for i in range(len(rows)):
        altered = deepcopy(rows)
        original = Decimal(altered[i]["pct"])
        altered[i]["pct"] = str(
            original + (Decimal("0.1") if original < 100 else Decimal("-0.1"))
        )
        try:
            check(altered)
        except ValueError as err:
            if not str(err).startswith("percentage "):
                raise
            failures += 1
    require(failures == len(rows), "a changed value escaped verification")
    print("21 one-cell changes of 0.1 point rejected on in-memory copies.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, help="Root of the pinned local checkout")
    parser.add_argument(
        "--csv", action="store_true", help="Write recomputed figure rows to stdout"
    )
    args = parser.parse_args()
    if args.csv:
        if not args.repo:
            parser.error("--csv requires --repo")
        rows = source_rows(args.repo)
        check(rows)
        writer = csv.DictWriter(
            sys.stdout, fieldnames=list(rows[0]), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)
    else:
        verify(args.repo)
