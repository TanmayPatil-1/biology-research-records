#!/usr/bin/env bash
# One-command reproduction: bash reproduce.sh
# Recomputes headlines from packaged aggregates + census, regenerates
# Figure 1, asserts headlines. No download; census is manual coding.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/reproduce.py
python3 code/make_figure.py
python3 code/check_headlines.py
echo "REPRODUCE_STATUS=FULL"
