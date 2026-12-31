#!/bin/sh
# Offline reproduction: classification self-test + figure regeneration.
# The live census (python3 reproduce.py census.json) re-downloads
# hundreds of PhysioNet index files (minutes, substantial bandwidth)
# and is deliberately NOT run by default; see README Reproduce.
set -eu
cd "$(dirname "$0")"
python3 reproduce.py --self-test
python3 code/make_figure.py
echo "REPRODUCE_STATUS: PARTIAL (offline checks + figure only; live census is the separate command in README, and counts drift if indexes are fixed in place)"
