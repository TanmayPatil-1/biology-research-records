#!/usr/bin/env python3
"""Recompute the Elevidys payer age-gate census counts from data/census.csv.

Document counts only: 29 counted public payer/PBM/state policy documents
whose full text was retrieved and coded (access date 2026-12-30). Counts
are not covered lives, requests, denials, or access/outcome estimates.
The script checks the headline age-ceiling categories, stance split,
largest template families, and the two sensitivity exclusions stated in
the README, and exits non-zero with a named failure if any disagree.
Python 3 standard library only; no network.
"""
import csv
import pathlib
import sys
from collections import Counter

CSV_PATH = pathlib.Path(__file__).resolve().parent.parent / "data" / "census.csv"

NO_COVERAGE = {"not-medically-necessary", "exclusion/investigational",
               "investigational", "not-covered"}


def main():
    with CSV_PATH.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    failures = []

    def check(label, got, want):
        print(f"{label}: {got}")
        if got != want:
            failures.append(f"{label}: got {got}, README states {want}")

    check("counted policy documents", len(rows), 29)

    ceiling_lt6 = [r for r in rows if r["age_ceiling"].startswith("<6")]
    ceiling_lt8 = [r for r in rows if r["age_ceiling"] == "<8"]
    no_ceiling = [r for r in rows if r["age_ceiling"] == "none"]
    split_no_ceiling = [r for r in rows
                        if r["age_ceiling"] == "none (Medicaid)"]
    no_coverage = [r for r in rows if r["stance"] in NO_COVERAGE]

    check("age ceiling <6 years (documents)", len(ceiling_lt6), 7)
    check("age ceiling <8 years (documents)", len(ceiling_lt8), 2)
    check("no upper ceiling, floor >=4 or >4 (documents)",
          len(no_ceiling), 12)
    check("split document with Medicaid >=4/no-ceiling criteria "
          "(Excellus, counted once)", len(split_no_ceiling), 1)
    check("no-coverage stance (documents)", len(no_coverage), 7)
    check("categories sum to sample total",
          len(ceiling_lt6) + len(ceiling_lt8) + len(no_ceiling)
          + len(split_no_ceiling) + len(no_coverage), 29)

    families = Counter(r["template_family"] for r in rows)
    largest = max(families.values())
    check("largest template family size (documents)", largest, 3)
    print("template families at size 3: "
          + ", ".join(sorted(f for f, n in families.items() if n == 3)))

    # Sensitivity exclusions named in the README, by census id:
    # 2 Aetna (access-dated only), 4 BCBS Tennessee (upcoming),
    # 6 BCBS Massachusetts (stale), 7 Minnesota (stale/footnote);
    # then 25 NHPRI and 26 VIVA (last reviewed before the Nov. 2025
    # label restriction).
    ids = {int(r["id"]) for r in rows}
    check("sensitivity set excluding ids 2,4,6,7 (documents)",
          len(ids - {2, 4, 6, 7}), 25)
    check("sensitivity set also excluding ids 25,26 (documents)",
          len(ids - {2, 4, 6, 7, 25, 26}), 23)

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print("All headline document counts match the README. Document counts "
          "only: not covered lives, denials, or access estimates.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
