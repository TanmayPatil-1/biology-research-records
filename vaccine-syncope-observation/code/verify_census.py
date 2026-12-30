#!/usr/bin/env python3
"""Offline aggregate check for the vaccine syncope observation record.

Preliminary record - see README.md. Standard library only.

Recomputes every count derivable from the shipped results/census.csv
(87 per-label classification rows) and checks them against the
committed 2026-12-30 snapshot. All label aggregates, including marketed-sensitivity 72,
adolescent-platform 9, and broad-youth 29, are derivable from
census.csv flag columns; VIS (0/34) and standing-order (8/8)
aggregates are recomputed from their shipped census CSVs. To rebuild
the census from source, follow the live DailyMed/CDC steps in
reproduce.md.
"""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def count(rows):
    named = sum(r["syncope_named"] == "True" for r in rows)
    timed = sum(r["timed_15min_instruction"] == "True" for r in rows)
    return named, timed, len(rows)


def main():
    rows = list(csv.DictReader(open(ROOT / "results" / "census.csv")))
    checks = [
        ("name frame (57)", [r for r in rows if r["in57_name_frame"] == "True"], (38, 2, 57)),
        ("content-bearing (80)", [r for r in rows if r["content_bearing"] == "True"], (62, 2, 80)),
        ("deduplicated (78)", [r for r in rows if r["dedup_kept"] == "True"], (60, 2, 78)),
        ("marketed-sensitivity (72)", [r for r in rows if r["marketed_sensitivity"] == "True"], (55, 1, 72)),
        ("adolescent platform (9)", [r for r in rows if r["adolescent_platform"] == "True"], (9, 1, 9)),
        ("broad youth sensitivity (29)", [r for r in rows if r["broad_youth_sensitivity"] == "True"], (27, 1, 29)),
    ]
    ok = True
    for label, subset, expected in checks:
        got = count(subset)
        status = "MATCH" if got == expected else "MISMATCH"
        if got != expected:
            ok = False
        print(f"{label}: syncope named {got[0]}/{got[2]}, timed {got[1]}/{got[2]}"
              f" (committed {expected[0]}/{expected[2]}, {expected[1]}/{expected[2]}) {status}")
    timed_brands = sorted(r["brand"] for r in rows if r["timed_15min_instruction"] == "True")
    print(f"Timed-instruction labels in census: {timed_brands}")
    vis = list(csv.DictReader(open(ROOT / "results" / "vis_census.csv")))
    so = list(csv.DictReader(open(ROOT / "results" / "standing_orders_census.csv")))
    vis_timed = sum(r["timed_15min_or_sit_lie"] == "True" for r in vis)
    vis_faint = sum(r["faint_named"] == "True" for r in vis)
    so_timed = sum(r["timed_sentence_present"] == "True" for r in so)
    print(f"VIS census: {vis_timed}/{len(vis)} with 15-min/sit-lie, {vis_faint}/{len(vis)} faint-named "
          f"(committed 0/34, 28/34) {'MATCH' if (vis_timed, vis_faint, len(vis)) == (0, 28, 34) else 'MISMATCH'}")
    print(f"Standing-order templates checked: {so_timed}/{len(so)} with timed sentence "
          f"(committed 8/8) {'MATCH' if (so_timed, len(so)) == (8, 8) else 'MISMATCH'}")
    if (vis_timed, vis_faint, len(vis)) != (0, 28, 34) or (so_timed, len(so)) != (8, 8):
        ok = False
    print("Caveats: ACIP standard is external, not an FDA mandate; "
          "absence != noncompliance; documents != practice.")
    print("REPRODUCE_STATUS=OFFLINE_AGGREGATE_CHECK" if ok else "REPRODUCE_STATUS=MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
