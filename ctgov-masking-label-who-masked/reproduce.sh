#!/usr/bin/env bash
# One-command reproduction. Reruns the masking label-vs-who census
# against the live ClinicalTrials.gov API v2 into temporary scratch
# OUTSIDE the tree, compares every cell with the committed
# results/aggregates_census.json, prints MATCH or DRIFT for the
# headline cells, and deletes the scratch on exit. Committed
# results are never overwritten. Registry drift vs the 2026-12-30
# snapshot is expected and reported as DRIFT, not hidden.
# The description-coding leg needs a coder (human second coder
# still owed; see README) and is not auto-reproduced here.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT

echo "Scratch (deleted on exit): $SCRATCH"
AGG_OUT="$SCRATCH/aggregates_census.json" python3 "$ROOT/code/census.py" > "$SCRATCH/census.log"

python3 - "$ROOT/results/aggregates_census.json" "$SCRATCH/aggregates_census.json" <<'PY'
import json, sys
with open(sys.argv[1]) as f:
    committed = json.load(f)
with open(sys.argv[2]) as f:
    rerun = json.load(f)
headline = [
    "NONE_total", "SINGLE_total", "SINGLE_PARTICIPANT",
    "SINGLE_OUTCOMES_ASSESSOR", "DOUBLE_total", "DOUBLE_PARTICIPANT",
    "DOUBLE_nopart_nonempty", "DOUBLE_who_empty",
    "TRIPLE_total", "TRIPLE_PARTICIPANT", "QUADRUPLE_total",
]
drift = 0
for key in headline:
    ok = committed.get(key) == rerun.get(key)
    drift += (not ok)
    print(f"{'MATCH' if ok else 'DRIFT'} {key}: "
          f"committed={committed.get(key)!r} rerun={rerun.get(key)!r}")
all_keys = sorted(set(committed) | set(rerun))
changed = [k for k in all_keys if committed.get(k) != rerun.get(k)]
print(f"cells compared: {len(all_keys)}; changed: {len(changed)}")
if changed:
    print("changed cells:", ", ".join(changed))
print("REPRODUCE_STATUS=" + ("FULL_MATCH" if not changed
                             else f"DRIFT_{len(changed)}_CELLS"))
PY
echo "Done. Scratch deleted; committed results untouched."
