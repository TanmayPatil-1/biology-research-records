#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# Non-destructive: run in scratch copy, never overwrite committed snapshot.
SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT
cp -r code results "$SCRATCH"/
cd "$SCRATCH"
python3 code/census.py
python3 code/rescan_pdp.py
echo "REPRODUCE_STATUS=SCRATCH_RERUN_DONE compare scratch summary_pdp.json counts with README snapshot (openFDA drift expected)"
