#!/usr/bin/env bash
# Stdlib-only Python 3. Queries live openFDA; rewrites results/*.json.
# Snapshot of record: 2026-12-29 (values in README). Live counts may drift.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/counts.py
python3 code/counts_phenylalanine.py
python3 code/figure.py
python3 - <<'PY'
import json
d = json.load(open("results/summary.json"))
assert (d["tartrazine"]["n_docs"], d["tartrazine"]["tier2_present"],
        d["tartrazine"]["genuine_absent"]) == (110, 89, 17)
assert (d["sulfite"]["n_docs"], d["sulfite"]["tier2_present"],
        d["sulfite"]["genuine_absent"],
        d["sulfite"]["genuine_route_present"]) == (258, 240, 10, 6)
print("HEADLINE_ASSERTS=PASS")
print("REPRODUCE_STATUS=FULL")
PY
