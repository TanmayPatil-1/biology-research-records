#!/bin/sh
# One-command reproduce: public APIs only (api.fda.gov, dailymed.nlm.nih.gov).
# No API key needed. Expected runtime ~6-10 minutes (openFDA is slow
# per record). This is a snapshot census retrieved 2026-12-30: a later
# re-run will legitimately DRIFT as label revisions land. The script
# compares rebuilt key numbers against the shipped snapshot, prints
# MATCH or DRIFT, and exits 2 on DRIFT so drift is never silent.
set -e
cd "$(dirname "$0")"
TMP=$(mktemp -d)
cp results/key_numbers.csv "$TMP/key_numbers.shipped.csv"
python3 -u code/01_census.py
python3 -u code/02_validate_dailymed.py
python3 -u code/03_relocation_fields.py
python3 code/04_figure.py
echo "--- rebuilt key numbers ---"
cat results/key_numbers.csv
if cmp -s "$TMP/key_numbers.shipped.csv" results/key_numbers.csv; then
  echo "REPRODUCE_STATUS=MATCH (key numbers identical to shipped 2026-12-30 snapshot)"
else
  echo "REPRODUCE_STATUS=DRIFT (key numbers differ from shipped 2026-12-30 snapshot;"
  echo "expected on a later date as revisions land - diff below)"
  diff "$TMP/key_numbers.shipped.csv" results/key_numbers.csv || true
  rm -rf "$TMP"
  exit 2
fi
rm -rf "$TMP"
