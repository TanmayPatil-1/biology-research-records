#!/usr/bin/env bash
# Reproduce from live ClinicalTrials.gov API v2 into scratch OUTSIDE the tree.
# Scratch: $OPENBIOLOGY_SCRATCH > $RECORD_SCRATCH > fresh mktemp -d (deleted
# on exit only when we created it). Refuses scratch inside the package tree.
# Headline counts are compared to the committed snapshot: MATCH/DRIFT is
# reported, not failed (the registry is live and grows/changes daily).
set -euo pipefail
cd "$(dirname "$0")"
PKG="$(pwd -P)"

CREATED_SCRATCH=0
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  SCRATCH="$OPENBIOLOGY_SCRATCH"
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  SCRATCH="$RECORD_SCRATCH"
else
  SCRATCH="$(mktemp -d)"
  CREATED_SCRATCH=1
fi
mkdir -p "$SCRATCH"
SCRATCH="$(cd "$SCRATCH" && pwd -P)"
case "$SCRATCH/" in
  "$PKG"/*)
    echo "ERROR: scratch ($SCRATCH) is inside package tree ($PKG); refusing." >&2
    exit 1
    ;;
esac
cleanup() {
  if [ "$CREATED_SCRATCH" = "1" ]; then rm -rf "$SCRATCH"; fi
}
trap cleanup EXIT

export TMPDIR="$SCRATCH/tmp"
export MPLCONFIGDIR="$SCRATCH/mplconfig"
export PIP_CACHE_DIR="$SCRATCH/pip-cache"
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$TMPDIR" "$MPLCONFIGDIR" "$PIP_CACHE_DIR" \
         "$SCRATCH/results" "$SCRATCH/figures"

# Analysis is Python 3 standard library only (verified on Python 3.12.3).
# Figure needs the pinned matplotlib; install into a scratch venv only if the
# exact pin is not already importable. Never bare pip into the system env.
PYTHON="python3"
if ! python3 -c "import matplotlib,sys; sys.exit(0 if matplotlib.__version__=='3.6.3' else 1)" 2>/dev/null; then
  python3 -m venv "$SCRATCH/.venv"
  "$SCRATCH/.venv/bin/pip" install --quiet -r requirements.txt
  PYTHON="$SCRATCH/.venv/bin/python"
fi

"$PYTHON" code/01_fetch_and_analyze.py "$SCRATCH/results" \
  > "$SCRATCH/rerun.log" 2>&1
cat "$SCRATCH/rerun.log"
"$PYTHON" code/make_figures.py "$SCRATCH/results/summary.json" \
  "$SCRATCH/figures/fig1_ipd_unresolved_split.png"

python3 - "$SCRATCH" "$PKG" <<'PY'
import json, pathlib, sys
scratch, pkg = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
old = json.load(open(pkg / "results" / "summary.json"))
new = json.load(open(scratch / "results" / "summary.json"))
checks = [
    ("denominator retrieved", old["retrieved"], new["retrieved"]),
    ("ABSENT n", old["overall_ipd"]["ABSENT"], new["overall_ipd"]["ABSENT"]),
    ("UNDECIDED n", old["overall_ipd"]["UNDECIDED"],
     new["overall_ipd"]["UNDECIDED"]),
    ("YES n", old["overall_ipd"]["YES"], new["overall_ipd"]["YES"]),
    ("NO n", old["overall_ipd"]["NO"], new["overall_ipd"]["NO"]),
    ("start>=2019 denominator", old["subset_start_ge_2019"]["denominator"],
     new["subset_start_ge_2019"]["denominator"]),
    ("start>=2019 ABSENT n",
     old["subset_start_ge_2019"]["counts"]["ABSENT"],
     new["subset_start_ge_2019"]["counts"]["ABSENT"]),
    ("start>=2019 UNDECIDED n",
     old["subset_start_ge_2019"]["counts"]["UNDECIDED"],
     new["subset_start_ge_2019"]["counts"]["UNDECIDED"]),
    ("YES all-3 n", old["yes_completeness_overall"]["all3"]["n"],
     new["yes_completeness_overall"]["all3"]["n"]),
    ("YES all-3 %", old["yes_completeness_overall"]["all3"]["pct"],
     new["yes_completeness_overall"]["all3"]["pct"]),
    ("handcheck concordant", old["handcheck"]["concordant"],
     new["handcheck"]["concordant"]),
]
for label, o, n in checks:
    print(f"{label}: snapshot={o} rerun={n} "
          f"{'MATCH' if o == n else 'DRIFT (registry is live)'}")
PY
"$PYTHON" code/02_appendix_access_pointers.py \
  > "$SCRATCH/appendix_aggregates_rerun.json" 2> "$SCRATCH/appendix_rerun.log"
cat "$SCRATCH/appendix_rerun.log"
python3 - "$SCRATCH" "$PKG" <<'PY'
import json, pathlib, sys
scratch, pkg = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
old = json.load(open(pkg / "results" / "appendix_aggregates.json"))
new = json.load(open(scratch / "appendix_aggregates_rerun.json"))
def era(cohort, lo, hi):
    yrs = cohort["completion_year"]
    n = sum(v["n"] for y, v in yrs.items() if lo <= int(y) <= hi)
    av = sum(v["avail_any"] for y, v in yrs.items() if lo <= int(y) <= hi)
    ne = sum(v["neither_avail_nor_url"] for y, v in yrs.items() if lo <= int(y) <= hi)
    return (n, av, ne)
checks = [
    ("appendix <=2015 (n, avail, neither)", era(old[0], 1900, 2015), era(new[0], 1900, 2015)),
    ("appendix 2016-2020 (n, avail, neither)", era(old[0], 2016, 2020), era(new[0], 2016, 2020)),
    ("appendix 2021-2023 (n, avail, neither)", era(old[1], 2021, 2023), era(new[1], 2021, 2023)),
    ("appendix pooled avail (artifact)", old[0]["cells"]["avail_any"]["n"], new[0]["cells"]["avail_any"]["n"]),
    ("appendix INDUSTRY avail", old[0]["sponsor"]["INDUSTRY"]["avail_any"], new[0]["sponsor"]["INDUSTRY"]["avail_any"]),
]
for label, o, n in checks:
    print(f"{label}: snapshot={o} rerun={n} {'MATCH' if o == n else 'DRIFT (registry is live)'}")
PY
echo "REPRODUCE_STATUS=FULL"
