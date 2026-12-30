#!/usr/bin/env bash
# One command: bash reproduce.sh
# Fresh-downloads public CDC NHANES files to scratch OUTSIDE the package,
# reruns the analysis and figure, and asserts the README headline values.
# Prints REPRODUCE_STATUS=FULL only if every step and assertion passes.
# The literature uptake census (results/uptake_census.csv) is a live-API /
# manual-coding step and is NOT rerun here; see README Methods.
set -euo pipefail
cd "$(dirname "$0")"
PKG_DIR="$(pwd)"

SCRATCH_DIR="${SCRATCH_DIR:-$(mktemp -d)}"
case "$SCRATCH_DIR" in
  "$PKG_DIR"|"$PKG_DIR"/*)
    echo "ERROR: SCRATCH_DIR must be outside the package tree" >&2; exit 1;;
esac
mkdir -p "$SCRATCH_DIR/data" "$SCRATCH_DIR/outputs"
export SCRATCH_DIR
OUTPUTS_DIR="${OUTPUTS_DIR:-results}"

# --- pinned environment: use system python only if it matches the pins ---
if python3 - <<'PYEOF'
import sys
want = {"numpy": "1.26.4", "pandas": "2.1.4", "matplotlib": "3.6.3"}
try:
    import numpy, pandas, matplotlib
    got = {"numpy": numpy.__version__, "pandas": pandas.__version__,
           "matplotlib": matplotlib.__version__}
except ImportError:
    sys.exit(1)
print("system python packages:", got)
sys.exit(0 if got == want else 1)
PYEOF
then
  PY=python3
  echo "Using system python3 (matches requirements.txt pins)"
else
  python3 -m venv "$SCRATCH_DIR/venv"
  PY="$SCRATCH_DIR/venv/bin/python"
  "$PY" -m pip install -q -r requirements.txt
  echo "Using scratch venv with requirements.txt pins"
fi
"$PY" --version

# --- fresh-download public CDC files to scratch (never into the package) ---
# DEMO/SXQ for 2009-10 (F), 2011-12 (G), 2013-14 (H), 2015-16 (I).
for spec in "2009 DEMO_F" "2009 SXQ_F" "2011 DEMO_G" "2011 SXQ_G" \
            "2013 DEMO_H" "2013 SXQ_H" "2015 DEMO_I" "2015 SXQ_I"; do
  set -- $spec
  echo "Downloading $2.xpt (NHANES $1) ..."
  curl -fsSL --retry 3 -o "$SCRATCH_DIR/data/$2.xpt" \
    "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/$1/DataFiles/$2.xpt"
done
( cd "$SCRATCH_DIR/data" && sha256sum ./*.xpt ) \
  > "$SCRATCH_DIR/outputs/download_sha256.txt"
cat "$SCRATCH_DIR/outputs/download_sha256.txt"

# --- numbered pipeline ---
"$PY" code/01_download_check.py --data "$SCRATCH_DIR/data"
"$PY" code/02_analysis.py --data "$SCRATCH_DIR/data" --out "$OUTPUTS_DIR"
"$PY" code/03_figure.py --results "$OUTPUTS_DIR" --out figures

# --- headline assertions: fail loudly, never silently drift from README ---
"$PY" - <<'PYEOF'
import csv, sys
rows = list(csv.DictReader(
    open("results/sexual-identity-spanish-break_results.csv")))
def get(measure, group, period):
    hits = [r for r in rows if r["measure"] == measure
            and r["group"] == group and r["period"] == period]
    assert len(hits) == 1, (measure, group, period)
    return float(hits[0]["est_pct"])
checks = [
    ("Spanish nonspecific pooled 2009-14", get("share_nonspec", "spanish_acasi", "pooled_2009_14"), 6.19),
    ("Spanish nonspecific 2015-16", get("share_nonspec", "spanish_acasi", "2015-16"), 30.39),
    ("Spanish nonspecific change pp", get("change_nonspec_pp", "spanish_acasi", "2015_16_minus_pooled_2009_14"), 24.20),
    ("Spanish uncertain 2015-16", get("share_uncertain", "spanish_acasi", "2015-16"), 24.68),
    ("Spanish straight pooled 2009-14", get("share_straight", "spanish_acasi", "pooled_2009_14"), 92.07),
    ("Spanish straight 2015-16", get("share_straight", "spanish_acasi", "2015-16"), 67.67),
    ("English nonspecific pooled 2009-14", get("share_nonspec", "english_acasi", "pooled_2009_14"), 1.62),
    ("English nonspecific 2015-16", get("share_nonspec", "english_acasi", "2015-16"), 2.14),
    ("Overall nonspecific 2015-16", get("share_nonspec", "all_respondents", "2015-16"), 4.38),
    ("DiD Spanish-English pp", get("did_nonspec_spanish_minus_english_pp", "spanish_vs_english_acasi", "2015_16_minus_pooled_2009_14"), 23.69),
    ("Ever same-sex, Spanish nonspecific 2015-16", get("ever_same_sex_partner", "spanish_acasi_nonspec_respondents", "2015-16"), 0.81),
    ("Ever same-sex, Spanish straight 2015-16", get("ever_same_sex_partner", "spanish_acasi_straight_respondents", "2015-16"), 0.67),
]
ok = True
for name, got, want in checks:
    match = abs(got - want) <= 0.05
    ok = ok and match
    print(f"headline check: {name}: got {got:.2f}, README {want:.2f} "
          f"-> {'MATCH' if match else 'MISMATCH'}")
sys.exit(0 if ok else 1)
PYEOF

echo "REPRODUCE_STATUS=FULL"
