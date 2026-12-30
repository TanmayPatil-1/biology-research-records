#!/usr/bin/env bash
# One-command reproduction. Fetches live ClinicalTrials.gov API v2 data
# into a scratch directory OUTSIDE this record, aggregates there
# (aggregates only), and compares headline cells with the frozen
# 2026-12-30 snapshot. Drift vs frozen is expected, not failure.
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/ctgov-p-only-reproduce.XXXXXX")"
echo "Scratch (outside record tree): $SCRATCH"
python3 code/01_fetch_and_analyze.py "$SCRATCH" "$SCRATCH/results" results/summary.json
echo "Fresh aggregates: $SCRATCH/results/aggregates.json"
echo "Fresh tables:     $SCRATCH/results/tables_fresh.csv"
