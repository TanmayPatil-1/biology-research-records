#!/usr/bin/env python3
"""Recompute every headline number in README.md from the per-drug CSV.

Standard library only, no network. Exit 0 = all values match README.
This verifies the arithmetic from the shipped table; it does not fetch
the VA newsletters or verify the extraction (that is the manual re-extraction step).
"""
import csv
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "va_formulary_decisions_2025_cohort.csv"
OUT = ROOT / "results" / "aggregate_results.csv"


def lag_months(approval_date, newsletter_month):
    ay, am = map(int, approval_date.split("-")[:2])
    ny, nm = map(int, newsletter_month.split("-"))
    return (ny - ay) * 12 + (nm - am)


def main():
    with DATA.open(newline="") as f:
        rows = list(csv.DictReader(f))

    # Recompute lag from dates; do not trust the shipped lag column.
    for r in rows:
        expected = (
            lag_months(r["fda_approval"], r["newsletter_month"])
            if r["newsletter_month"]
            else None
        )
        shipped = int(r["lag_months"]) if r["lag_months"] else None
        if expected != shipped:
            print(f"FAIL lag mismatch for {r['drug']}: {shipped} != {expected}")
            return 1
        r["_lag"] = expected

    decided = [r for r in rows if r["newsletter_month"]]
    not_added = [r for r in rows if r["va_decision_by_2026_10"] == "Not Added"]
    added_pa = [r for r in rows if "with prior authorization" in r["va_decision_by_2026_10"]]
    added_no_pa = [r for r in rows if "without prior authorization" in r["va_decision_by_2026_10"]]
    removed = [r for r in rows if r["va_decision_by_2026_10"] == "Removed"]
    undecided = [r for r in rows if not r["newsletter_month"]]
    lags = sorted(r["_lag"] for r in decided)
    eligible = [r for r in rows if r["fda_approval"] <= "2025-10-31"]
    eligible_decided = [r for r in eligible if r["newsletter_month"]]
    eligible_le12 = [r for r in eligible_decided if r["_lag"] <= 12]
    eligible_undecided = [r for r in eligible if not r["newsletter_month"]]
    h1 = [r for r in rows if r["fda_approval"] <= "2025-06-30"]
    nov_dec = [r for r in rows if r["fda_approval"] >= "2025-11-01"]

    results = {
        "cohort_n": len(rows),
        "decided_by_oct_2026": len(decided),
        "not_added": len(not_added),
        "added_with_prior_authorization": len(added_pa),
        "added_without_prior_authorization": len(added_no_pa),
        "removed": len(removed),
        "no_decision_in_archive": len(undecided),
        "decided_only_median_lag_months": statistics.median(lags),
        "decided_only_lag_min_months": min(lags),
        "decided_only_lag_max_months": max(lags),
        "decided_lag_le_6mo": sum(1 for x in lags if x <= 6),
        "decided_lag_7_12mo": sum(1 for x in lags if 7 <= x <= 12),
        "decided_lag_gt_12mo": sum(1 for x in lags if x > 12),
        "eligible_ge12mo_followup_n": len(eligible),
        "eligible_decided_by_oct_2026": len(eligible_decided),
        "eligible_decided_le12mo_lower_bound": len(eligible_le12),
        # Upper bound adds only the 10 eligible undecided drugs approved by
        # August 2025 that could hide in a hypothetical September 2025 issue.
        # Forzinity (approved 2025-09-19) would need a same-month lag-0
        # decision, and any post-archive decision (November 2026 or later)
        # for an approval by October 2025 has lag at least 13 months, so
        # neither can raise the decided-within-12-months count.
        "eligible_decided_le12mo_upper_bound": len(eligible_le12)
        + sum(1 for r in eligible_undecided if r["fda_approval"] <= "2025-08-31"),
        "h1_2025_n": len(h1),
        "h1_2025_decided": sum(1 for r in h1 if r["newsletter_month"]),
        "nov_dec_2025_n": len(nov_dec),
        "nov_dec_2025_decided": sum(1 for r in nov_dec if r["newsletter_month"]),
    }

    expected = {
        "cohort_n": 46,
        "decided_by_oct_2026": 28,
        "not_added": 24,
        "added_with_prior_authorization": 4,
        "added_without_prior_authorization": 0,
        "removed": 0,
        "no_decision_in_archive": 18,
        "decided_only_median_lag_months": 8.5,
        "decided_only_lag_min_months": 3,
        "decided_only_lag_max_months": 17,
        "decided_lag_le_6mo": 10,
        "decided_lag_7_12mo": 11,
        "decided_lag_gt_12mo": 7,
        "eligible_ge12mo_followup_n": 34,
        "eligible_decided_by_oct_2026": 23,
        "eligible_decided_le12mo_lower_bound": 16,
        "eligible_decided_le12mo_upper_bound": 26,
        "h1_2025_n": 16,
        "h1_2025_decided": 12,
        "nov_dec_2025_n": 12,
        "nov_dec_2025_decided": 5,
    }

    ex_qlex = [r for r in decided if not r["drug"].startswith("Keytruda Qlex")]
    ex_indication = [
        r for r in decided
        if r["drug"].split(" (")[0] not in ("Brinsupri", "Imaavy", "Rhapsido")
    ]
    results.update({
        "sensitivity_excl_keytruda_qlex_decided": len(ex_qlex),
        "sensitivity_excl_keytruda_qlex_not_added": sum(
            1 for r in ex_qlex if r["va_decision_by_2026_10"] == "Not Added"),
        "sensitivity_excl_keytruda_qlex_added_with_pa": sum(
            1 for r in ex_qlex if "with prior authorization" in r["va_decision_by_2026_10"]),
        "sensitivity_excl_keytruda_qlex_median_lag_months": statistics.median(
            sorted(r["_lag"] for r in ex_qlex)),
        "sensitivity_excl_indication_qualified_decided": len(ex_indication),
        "sensitivity_excl_indication_qualified_median_lag_months": statistics.median(
            sorted(r["_lag"] for r in ex_indication)),
    })
    expected.update({
        "sensitivity_excl_keytruda_qlex_decided": 27,
        "sensitivity_excl_keytruda_qlex_not_added": 24,
        "sensitivity_excl_keytruda_qlex_added_with_pa": 3,
        "sensitivity_excl_keytruda_qlex_median_lag_months": 9.0,
        "sensitivity_excl_indication_qualified_decided": 25,
        "sensitivity_excl_indication_qualified_median_lag_months": 10,
    })

    failures = [
        f"{k}: computed {results[k]} != README {expected[k]}"
        for k in expected
        if results[k] != expected[k]
    ]

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["measure", "value"])
        for k in sorted(results):
            w.writerow([k, results[k]])

    for k in sorted(results):
        print(f"{k} = {results[k]}")
    print(f"decided-only Not Added share = {len(not_added)}/{len(decided)} "
          f"= {100 * len(not_added) / len(decided):.1f}% (decided-only, never a population rate)")
    print(f"decided share of cohort = {len(decided)}/{len(rows)} "
          f"= {100 * len(decided) / len(rows):.1f}%")

    if failures:
        print("FAIL: " + "; ".join(failures))
        return 1
    print("PASS: all headline numbers reproduce from the per-drug CSV.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
