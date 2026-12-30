#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
#
# Runs code/verify_census.py (Python standard library only): it
# recomputes every count from the shipped CSVs (census, VIS,
# standing orders) and checks them against the committed
# 2026-12-30 snapshot. To rebuild the census from
# source, follow the live DailyMed/CDC steps in reproduce.md
# (public endpoints, no account needed); re-running later will
# move the numbers as labels revise.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 code/verify_census.py
