#!/usr/bin/env bash
# One-command reproduction. Fetches live ClinicalTrials.gov API v2
# data into temporary scratch OUTSIDE the tree, reruns census +
# effect-flip leg + rule coder + coding sheet there, compares
# headline aggregates with committed results/, and deletes the
# scratch (sampled titles + ID lists) on exit. Committed results
# are never overwritten. Registry drift vs the 2026-12-30 snapshot
# is expected and reported as DRIFT, not hidden.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT

echo "Scratch (deleted on exit): $SCRATCH"
AGG_OUT="$SCRATCH/aggregates_b13.json" \
HAND_SAMPLE="$SCRATCH/hand_b13.json" \
POS_IDS="$SCRATCH/pos_outcome_ids.json" \
  python3 "$ROOT/code/reproduce_b13.py"

(cd "$SCRATCH" && python3 "$ROOT/code/flip_leg.py" "$SCRATCH/pos_outcome_ids.json")
python3 "$ROOT/code/rule_coder_binary.py" "$SCRATCH/hand_b13.json" "$SCRATCH/rule_codes.json"
(cd "$SCRATCH" && python3 "$ROOT/code/make_sheet_b13.py" "$SCRATCH/hand_b13.json" "$SCRATCH/rule_codes.json")

python3 - "$ROOT/results" "$SCRATCH" <<'PY'
import csv, json, sys, pathlib
committed, scratch = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
def load(d, name):
    with open(d / name) as f:
        return json.load(f)
checks = []
a_old, a_new = load(committed, "aggregates_b13.json"), load(scratch, "aggregates_b13.json")
for key in ("n_pulled", "headline_arm_flow", "positional_arm_flow", "positional_arm_outcome"):
    checks.append((f"aggregates:{key}", a_old.get(key) == a_new.get(key),
                   a_old.get(key), a_new.get(key)))
f_old, f_new = load(committed, "flip_aggregates.json"), load(scratch, "flip_aggregates.json")
for key in ("n_ids", "estimable", "values_differ_sign_flip", "values_equal_no_flip"):
    checks.append((f"flip:{key}", f_old.get(key) == f_new.get(key),
                   f_old.get(key), f_new.get(key)))
c_old, c_new = load(committed, "coding_aggregates_binary.json"), load(scratch, "coding_aggregates_binary.json")
checks.append(("coding:aggregates", c_old == c_new, c_old, c_new))
def sheet(d):
    with open(d / "coding_sheet_binary.csv", newline="") as f:
        return list(csv.DictReader(f))
s_old, s_new = sheet(committed), sheet(scratch)
checks.append(("coding:sheet_rows_in_order", s_old == s_new,
               f"{len(s_old)} rows", f"{len(s_new)} rows"))
# AI codes are tied to the sampled NCT IDs in sample order. If the
# sampled set/order changed, the sheet comparison above reports
# DRIFT and coding must be redone by a coder, not reused.
drift = 0
for name, ok, old, new in checks:
    print(f"{'MATCH' if ok else 'DRIFT'} {name}: committed={old!r} rerun={new!r}")
    drift += (not ok)
print("REPRODUCE_STATUS=" + ("FULL_MATCH" if drift == 0 else f"DRIFT_{drift}_CHECKS"))
PY
echo "Done. Scratch deleted; committed results untouched."
