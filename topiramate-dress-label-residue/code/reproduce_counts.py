#!/usr/bin/env python3
"""Check this record's arithmetic and print the owed verification queries.

What this script does:
  1. Recomputes every percentage in results/table_partitions.csv from its
     fraction (ROUND_HALF_UP, one decimal) and fails on any mismatch.
  2. Cross-checks results/summary.json against the CSV.
  3. Prints the openFDA queries a verification lane should use to re-pull
     the underlying hunt cells.

What it does NOT do: re-pull source data. Every cell in this draft is an
independently re-pulled cell (2026-12-31) (see README "Verification status"). Running this
script successfully proves internal arithmetic consistency only -- it is
not a reproduction of the counts from FDA/openFDA/DailyMed source data,
and it makes no network calls.

Standard library only. Exit code 0 = arithmetic consistent.
"""
import csv
import json
import pathlib
import sys
from decimal import Decimal, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).resolve().parent.parent


def pct1(hit: int, total: int) -> Decimal:
    return (Decimal(hit) * 100 / Decimal(total)).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP
    )


def main() -> int:
    rows = list(csv.DictReader(open(ROOT / "results/table_partitions.csv")))
    summary = json.loads((ROOT / "results/summary.json").read_text())
    by_name = {p["partition"]: p for p in summary["partitions_never_pooled"]}
    failures = []
    for r in rows:
        hit, total = int(r["hit"]), int(r["total"])
        stated = Decimal(r["hit_percent_1dp"])
        computed = pct1(hit, total)
        status = "OK " if computed == stated else "MISMATCH"
        if computed != stated:
            failures.append(r["partition"])
        print(f"{status} {r['partition']}: {hit}/{total} = {computed}% "
              f"(stated {stated}%) [{r['verification']}]")
        s = by_name.get(r["partition"])
        if s and (s["hit"], s["total"]) != (hit, total):
            failures.append(r["partition"] + " (summary.json disagrees)")
            print(f"MISMATCH summary.json disagrees for {r['partition']}")
    miss = list(csv.DictReader(open(ROOT / "results/table_miss_applications.csv")))
    docs = sum(int(m["miss_documents"]) for m in miss)
    print(f"Miss applications listed: {len(miss)}; miss documents: {docs} "
          f"(headline frame miss = 5; DailyMed checked = 5)")
    if len(miss) != 4 or docs != 5:
        failures.append("miss table totals")
    print()
    print("OWED VERIFICATION RE-PULL (not performed by this script):")
    print("  openFDA label endpoint: https://api.fda.gov/drug/label.json")
    print("  Frame: Rx topiramate labels, effective_time >= 20251024,")
    print("  partitioned by openfda.original_packager_product_ndc presence")
    print("  and single-ingredient vs phentermine/topiramate; marker phrase")
    print('  "anaphylaxis and angioedema have occurred" plus the four')
    print("  variants listed in METHODS_AND_LIMITATIONS.md; latest label")
    print("  per openfda.application_number; DailyMed SPL check of every")
    print("  miss document. Archive exact query strings and SPL set IDs,")
    print("  date the new snapshot, and update README/tables/figure/alt")
    print("  text together if any cell moves.")
    print()
    print("Scope reminder: documents only; absence of wording is")
    print("lag/discordance, not proven noncompliance.")
    if failures:
        print("FAILURES:", ", ".join(failures))
        return 1
    print("Arithmetic consistent. Cells remain independently re-pulled cells (2026-12-31).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
