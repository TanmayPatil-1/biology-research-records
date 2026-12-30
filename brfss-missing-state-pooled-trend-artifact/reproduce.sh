#!/bin/sh
# One command: ./reproduce.sh
# Prerequisite (honest status, see README): download the public CDC BRFSS
# LLCP SAS-transport (XPT) files for 2021-2025 from each year's page at
# https://www.cdc.gov/brfss/annual_data/annual_<YEAR>.html and unzip them
# into scratch/ (or set BRFSS_SCRATCH to that folder). Raw microdata are
# never shipped in this package. Download URLs were not verified end-to-end
# in the accessibility audit, so this script does not auto-download.
set -eu
cd "$(dirname "$0")"
mkdir -p scratch
if ! ls scratch/LLCP*.XPT scratch/LLCP*.xpt >/dev/null 2>&1; then
  echo "DRIFT/BLOCKED: no LLCP*.XPT in scratch/ - download from CDC annual pages first (see README)." >&2
  exit 2
fi
cp -r results results-shipped-backup
python3 code/01_brfss_episodes.py
python3 code/02_brfss_design_ses.py
python3 code/03_make_figure.py
python3 - <<'PY'
import json
m=json.load(open("results/meta.json")); e=m["episode_2024_2025"]
assert abs(e["median_abs_artifact"]-0.2088)<0.01, e
assert abs(e["max_abs_artifact"]-2.8895)<0.01, e
assert e["n_sign_flips"]==4, e
print("MATCH headline asserts PASS (median 0.21pp, max 2.89pp, 4 sign flips)")
PY
