#!/usr/bin/env bash
# One-command reproduction: bash reproduce.sh
# Downloads the 8 public CDC NHANES files to a temporary scratch folder
# (deleted on exit; nothing participant-level is kept or redistributed),
# recomputes every prevalence in the README, asserts the headline values,
# and regenerates Figure 1. The uptake census is manual coding and is
# NOT rerun here (see README, Methods).
# Requires: bash, curl, python3 with pandas, numpy, matplotlib.
set -euo pipefail
cd "$(dirname "$0")"
SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT
BASE="https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public"
for spec in "2015 DPQ_I" "2015 DEMO_I" "2017 DPQ_J" "2017 DEMO_J" \
            "2017 P_DPQ" "2017 P_DEMO" "2021 DPQ_L" "2021 DEMO_L"; do
  set -- $spec
  echo "downloading $2.xpt"
  curl -fsSL "$BASE/$1/DataFiles/$2.xpt" -o "$SCRATCH/$2.xpt"
done
python3 code/analysis.py "$SCRATCH"
python3 code/make_figure.py
echo "REPRODUCE_STATUS=FULL"
