#!/bin/sh
# One command, from this folder: bash reproduce.sh
# Needs network access to www.ncei.noaa.gov (51 pinned bulk files) and
# Python 3 with pandas. Downloads raw bulk into scratch/, recomputes
# the aggregate tables in results/, rebuilds the figure offline, then
# deletes scratch/ (raw bulk is never packaged).
set -eu
cd "$(dirname "$0")"
python3 code/analyze.py scratch results --download
python3 code/make_figure.py
rm -rf scratch
echo REPRODUCE_STATUS=NETWORK_RERUN
