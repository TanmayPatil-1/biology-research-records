#!/usr/bin/env python3
"""Recompute every derived number in README.md from printed aggregates.

Aggregates only; standard library only. Run from this directory:
    python3 reproduce.py
Exits non-zero if any check fails or aggregates.csv is missing rows.

Qualifier locks enforced by construction:
- NY crude -1.4pp and adjusted -3.2pp (Q10 only) checked together.
- SEP-1 ecological/ITS nulls: no lives number is computed.
- Townsend 5.67 -> 4.06 checked as a pair, never bare.
- No pooled SEP-1 effect and no summed deaths total is computed.
- VBP dollars are derived allocations, labelled derived.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
checks = []


def chk(name, got, want, tol=0.06):
    ok = abs(got - want) <= tol
    checks.append(ok)
    print(f"{'MATCH' if ok else 'FLAG '} {name}: {got:.4f} vs {want}")


with open(os.path.join(HERE, "aggregates.csv"), newline="") as f:
    rows = {r["record"]: r for r in csv.DictReader(f)}
expected = {
    "ny_kahn_cohort", "ny_crude_did", "ny_adjusted_q10", "partition_dates",
    "sep1_compliance_national", "population_mortality_national", "state_panel",
    "rhee_its", "barbash_its", "townsend_patient_level",
    "aim_systematic_review", "vbp_derived_swing", "vbp_thresholds",
    "antibiotic_harm", "coding_drift",
}
missing = expected - set(rows)
checks.append(not missing)
print(f"{'MATCH' if not missing else 'FLAG '} aggregates.csv records: "
      f"{len(rows)} rows, missing={sorted(missing)}")
# Qualifier locks must travel inside the CSV rows themselves.
for rec, needle in [("ny_adjusted_q10", "Q10 ONLY"),
                    ("townsend_patient_level", "NEVER bare"),
                    ("aim_systematic_review", "NO pooled"),
                    ("partition_dates", "never summed"),
                    ("vbp_derived_swing", "DERIVED")]:
    ok = needle in rows[rec]["qualifier"]
    checks.append(ok)
    print(f"{'MATCH' if ok else 'FLAG '} qualifier lock in {rec}: {needle!r}")

# --- NY: crude AND adjusted Q10 only, together ---
chk("NY cohort total", 139019 + 186767 + 289225 + 397399, 1012410, 0.1)
chk("NY crude DiD pp (quote AND adjusted -3.2 Q10 only)",
    (22.0 - 26.3) - (19.1 - 22.0), -1.4, 0.01)
chk("adjusted/crude ratio (different estimands, not sensitivity)", 3.2 / 1.4, 2.29, 0.01)
chk("NY post share % of cohort", 186767 / 1012410 * 100, 18.4)

# --- SEP-1 ecological nulls: documents vs population, no lives ---
chk("compliance change pp 2017-24 (documents)", 64 - 50, 14, 0.01)
chk("compliance relative change %", (64 - 50) / 50 * 100, 28.0, 0.01)
chk("population mortality change /100k (ecological, flat)",
    52.4 - 52.5, -0.1, 0.01)
chk("state compliance-up share %", 35 / 50 * 100, 70.0, 0.01)
chk("state mortality-unchanged share %", 43 / 50 * 100, 86.0, 0.01)
chk("state inverse-association share %", 11 / 50 * 100, 22.0, 0.01)
chk("+10pp low as % of 52.4 base", 0.05 / 52.4 * 100, 0.10, 0.01)
chk("+10pp high as % of 52.4 base", 0.3 / 52.4 * 100, 0.57, 0.01)
chk("Rhee lactate change pp", 76.7 - 55.1, 21.6, 0.01)
chk("Rhee mortality change pp (null)", 20.4 - 20.3, 0.1, 0.01)

# --- Townsend pair, never bare ---
chk("Townsend shrink % (5.67->4.06 stringent, shock null)",
    (5.67 - 4.06) / 5.67 * 100, 28.4)

# --- Derived VBP dollars (label derived, not observed) ---
chk("SEP-1 max TPS swing, 6-measure (derived)", 10 / 60 * 25, 4.17, 0.01)
chk("derived swing % of base DRG", 0.02 * (4.1667 / 100) * 3.45 * 100,
    0.2875, 0.001)
chk("derived $ per $10M base", 0.002875 * 10_000_000, 28750, 1)
chk("derived 2-measure TPS swing", 10 / 20 * 25, 12.5, 0.01)
chk("derived 2-measure % of base", 0.02 * (12.5 / 100) * 3.45 * 100,
    0.8625, 0.001)
chk("FY27 benchmark gap vs 2024 national 64% pp", 86.0833 - 64, 22.1)
chk("net-moved share of pool % (secondary)", 217 / 1790 * 100, 12.1)

print(f"\n{sum(checks)}/{len(checks)} MATCH")
sys.exit(0 if all(checks) else 1)
