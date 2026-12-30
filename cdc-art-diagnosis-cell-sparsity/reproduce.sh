#!/usr/bin/env bash
# One-command reproduction: re-pull grouped aggregates from the public CDC
# Socrata API (no raw rows downloaded or redistributed), then rebuild Figure 1.
# Requires python3 (standard library) and matplotlib for the figure step.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/reproduce.py
python3 code/figure.py
echo "REPRODUCE_STATUS=FULL"
