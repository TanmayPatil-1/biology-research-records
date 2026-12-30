#!/usr/bin/env bash
# Re-pull public APIs -> aggregates + Figure 1. Aggregates only; no raw rows ship.
# Expected runtime ~30 min (Crossref / Europe PMC rate limits). The published
# field is mutable: a later pull will drift as links backfill (see README).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p results figures
echo "Pull date (UTC): $(date -u +%Y-%m-%dT%H:%M:%SZ)"
cd code
python3 analysis.py --census-only > /dev/null
for args in "2021 300 200 1" "2023 300 200 1" "2022 200 100 0" "2024 200 100 0"; do
  python3 validate_year.py $args > /dev/null
done
python3 summarize.py
cd ..
python3 code/03_figures.py
echo "REPRODUCE_STATUS=FULL"
