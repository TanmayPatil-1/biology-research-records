#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Re-runs aggregate openFDA queries (stdlib-only Python >=3.9, no installs, no API key),
# writes fresh counts to scratch (OPENBIOLOGY_SCRATCH or /tmp), compares headline
# counts to frozen results/aggregates.json. Snapshot drift is a WARNING, not a failure.
# Exit 0 = queries ran (match or drift warned), 1 = hard failure. Committed results/ never overwritten.
set -u
cd "$(dirname "$0")"
python3 code/01_counts.py || { echo "REPRODUCE_STATUS=HARD_FAIL"; exit 1; }
echo "REPRODUCE_STATUS=OK"
exit 0
