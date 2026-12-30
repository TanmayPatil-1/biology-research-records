#!/bin/sh
# One command: ./reproduce.sh          (fresh download + rebuild + headline asserts)
# Offline check of shipped aggregates: ./reproduce.sh --check-only
# REPRODUCE_STATUS: PARTIAL in staging (see README) - check-only was run at
# staging; the fresh-download path is the worker's same-day rerun route and
# must be re-run on the publication date (file-vintage drift gate).
set -eu
cd "$(dirname "$0")"
check() {
python3 - <<'PY'
import csv,sys
exp={("2019","county_days_max_monitor"):(177542,26774,15.08),
 ("2023","county_days_max_monitor"):(200832,32063,15.97),
 ("2019","person_days_popweighted"):(71402074545,13326259769,18.66),
 ("2023","person_days_popweighted"):(76063399713,14254638242,18.74),
 ("2019","all_pollutant_pm_county_days"):(177542,22710,12.79),
 ("2023","all_pollutant_pm_county_days"):(200832,26886,13.39)}
got={(r["year"],r["unit"]):(int(r["n"]),int(r["changed"]),float(r["changed_pct"]))
     for r in csv.DictReader(open("results/table.csv"))}
bad=0
for k,v in exp.items():
    ok=got.get(k)==v; print(("MATCH " if ok else "DRIFT ")+str(k),got.get(k),"expected",v)
    bad+=not ok
sys.exit(1 if bad else 0)
PY
}
if [ "${1:-}" = "--check-only" ]; then check; exit 0; fi
DATA="${AQI_DATA:-$(mktemp -d /tmp/aqi-data.XXXXXX)}"; mkdir -p "$DATA"
for p in 88101 88502 44201 81102 42602; do for y in 2019 2023; do
  curl -fL -o "$DATA/daily_${p}_${y}.zip" "https://aqs.epa.gov/aqsweb/airdata/daily_${p}_${y}.zip"
  unzip -t "$DATA/daily_${p}_${y}.zip" >/dev/null || { echo "DRIFT truncated zip $p $y - re-fetch"; exit 1; }
done; done
curl -fL -o "$DATA/co-est2019-alldata.csv" "https://www2.census.gov/programs-surveys/popest/datasets/2010-2019/counties/totals/co-est2019-alldata.csv"
curl -fL -o "$DATA/co-est2023-alldata.csv" "https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/totals/co-est2023-alldata.csv"
AQI_DATA="$DATA" python3 code/analyze.py
check
echo "Raw downloads in $DATA (outside package; delete after use). Aggregates only are shipped."
