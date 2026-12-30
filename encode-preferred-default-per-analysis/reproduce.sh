#!/bin/bash
# One command: bash reproduce.sh   (network: www.encodeproject.org)
# Re-queries public ENCODE portal metadata (aggregates only, no file
# downloads), writes results/reproduced-results.json, and regenerates
# Figure 1 from the frozen 2026-12-30 snapshot. Portal counts drift;
# compare ratios/shares and excess-within-default=0 with
# results/results.json, not absolute totals.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/reproduce.py
python3 code/02_make_figure.py
echo "Done. Compare results/reproduced-results.json with results/results.json (2026-12-30 snapshot)."
