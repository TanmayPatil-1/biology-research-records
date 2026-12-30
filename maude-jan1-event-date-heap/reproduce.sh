#!/bin/sh
# One command, from this folder: bash reproduce.sh
# Needs network access to api.fda.gov (openFDA count/total endpoints,
# ~270 + ~260 requests, several minutes, no API key). Stdlib Python 3 only.
# Overwrites results/*.csv|json except the manual uptake censuses;
# counts drift as openFDA updates. Figure step is offline.
set -eu
cd "$(dirname "$0")"
python3 code/analyze.py
python3 code/standardize_death_share.py
python3 code/make_figure.py
echo REPRODUCE_STATUS=NETWORK_RERUN
