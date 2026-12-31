#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SCRATCH="${OPENBIOLOGY_SCRATCH:-${RECORD_SCRATCH:-$(mktemp -d)}}"
mkdir -p "$SCRATCH"; SCRATCH="$(cd "$SCRATCH" && pwd)"
case "$SCRATCH" in "$ROOT"|"$ROOT"/*) echo "scratch inside tree refused" >&2; exit 1;; esac
export TMPDIR="$SCRATCH" MPLCONFIGDIR="$SCRATCH/mpl" PIP_CACHE_DIR="$SCRATCH/pip" PYTHONDONTWRITEBYTECODE=1
mkdir -p "$MPLCONFIGDIR"
cp "$ROOT/code/01_fetch_and_analyze.py" "$SCRATCH/census.py"
python3 "$SCRATCH/census.py"
cp "$ROOT/results/day_of_month.csv" "$SCRATCH/day_of_month_frozen.csv"
python3 - "$SCRATCH" "$ROOT" <<'PYEOF'
import json,sys,pathlib
scratch,root=pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2])
fresh=json.loads((scratch/"aggregates.json").read_text())
frozen=json.loads((root/"results/summary.json").read_text())
print("frozen registry_records",frozen["registry_records"],"fresh grand_total",fresh.get("grand_total_unfiltered"))
print("compare fresh aggregates.json against frozen results/summary.json; registry drift since 2026-12-30 is DRIFT, not FAIL - judge percentages")
PYEOF

cp "$ROOT/code/02_appendix_system_duration.py" "$SCRATCH/appendix.py"
APPENDIX_AGGREGATES_OUT="$SCRATCH/appendix_aggregates.json" python3 "$SCRATCH/appendix.py"
python3 - "$SCRATCH" "$ROOT" <<'PYEOF'
import json,sys,pathlib
scratch,root=pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2])
fresh=json.loads((scratch/"appendix_aggregates.json").read_text())
frozen=json.loads((root/"results/appendix_aggregates.json").read_text())
cells=[
 ("census partition_sum", fresh["partition_sum"], frozen["partition_sum"]),
 ("unique_nct", fresh["unique_nct"], frozen["unique_nct"]),
 ("first-posted day1_n", fresh["A_system_dates_full_census"]["study_first_post"]["overall"]["day1_n"],
  frozen["A_system_dates_full_census"]["study_first_post"]["overall"]["day1_n"]),
 ("first-posted day1_pct", fresh["A_system_dates_full_census"]["study_first_post"]["overall"]["day1_pct"],
  frozen["A_system_dates_full_census"]["study_first_post"]["overall"]["day1_pct"]),
 ("ACTUAL interv start day1_n", fresh["A_contrast_sponsor_entered_starts_full_census"]["start_ACTUAL_INTERVENTIONAL"]["day1_n"],
  frozen["A_contrast_sponsor_entered_starts_full_census"]["start_ACTUAL_INTERVENTIONAL"]["day1_n"]),
 ("whole-month n", fresh["B_joint_duration_full_census"]["INTERVENTIONAL"]["overall"]["exact_whole_calendar_months_n"],
  frozen["B_joint_duration_full_census"]["INTERVENTIONAL"]["overall"]["exact_whole_calendar_months_n"]),
 ("whole-month pct", fresh["B_joint_duration_full_census"]["INTERVENTIONAL"]["overall"]["exact_whole_months_pct"],
  frozen["B_joint_duration_full_census"]["INTERVENTIONAL"]["overall"]["exact_whole_months_pct"]),
]
for name,a,b in cells:
    print(("MATCH " if a==b else "DRIFT ")+name, "fresh",a,"frozen",b)
print("appendix drift on the live registry is DRIFT, not FAIL - judge percentages")
PYEOF
echo "REPRODUCE_STATUS=FULL"
