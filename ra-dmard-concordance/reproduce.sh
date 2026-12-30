#!/usr/bin/env bash
# One command: bash reproduce.sh
# Regenerates the figure from committed aggregates and asserts the
# README headline values. This is AGGREGATES_ONLY: a full rerun from
# fresh CDC downloads is not yet consolidated (see README Reproduction
# and CHANGELOG). Never prints FULL until that rerun is recorded.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/make_figure.py
python3 code/check_headlines.py
echo "REPRODUCE_STATUS=AGGREGATES_ONLY"
