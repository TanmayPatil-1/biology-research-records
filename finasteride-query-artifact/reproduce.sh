#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Re-runs the openFDA count queries and the record-level classification
# (stdlib-only Python >=3.9, no installs, no API key), writing fresh
# aggregates to scratch (OPENBIOLOGY_SCRATCH or /tmp). The record pull is
# ~1,671 reports / ~170 MB JSON and can take several minutes on a slow
# connection; pages are cached in scratch, so re-runs are fast.
# Snapshot drift vs the frozen results/ is reported as a WARNING (openFDA
# updates; 2026 is a partial year in the frozen snapshot), not a failure.
# Exit 0 = ran (match or drift warned), 1 = hard failure.
# Committed results/ are never overwritten.
set -u
cd "$(dirname "$0")"
SCRATCH="${OPENBIOLOGY_SCRATCH:-/tmp/openbiology-finasteride-scratch}"
mkdir -p "$SCRATCH/rerun-results"
OPENBIOLOGY_SCRATCH="$SCRATCH" python3 code/01_fetch_and_analyze.py "$SCRATCH/rerun-results" || { echo "REPRODUCE_STATUS=HARD_FAIL"; exit 1; }
python3 - "$SCRATCH/rerun-results/results.json" <<'PY'
import json, sys
fresh = json.load(open(sys.argv[1]))
frozen = json.load(open("results/results.json"))
fh, zh = fresh["headline_2019_2024"], frozen["headline_2019_2024"]
keys = ["naive061_n", "contaminant_share_pct", "inflation_naive_over_suspect061",
        "suspect_broad_routes_n"]
drift = [k for k in keys if fh[k] != zh[k]]
print("snapshot frozen:", frozen["meta"]["snapshot_last_updated"],
      "| fresh:", fresh["meta"]["snapshot_last_updated"])
if drift:
    print("WARNING snapshot drift in:", {k: (zh[k], fh[k]) for k in drift})
else:
    print("Headline 2019-2024 numbers match frozen results exactly.")
PY
echo "REPRODUCE_STATUS=OK"
exit 0
