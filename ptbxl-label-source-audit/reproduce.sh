#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
#
# What it does, end to end, with no other manual step:
#   1. Makes sure the Python packages in requirements.txt are importable.
#      If they already are, it uses your python3 as-is; if not, it installs
#      them into a .venv in scratch (outside the package) (a bare `pip install` fails on PEP 668
#      externally-managed Pythons, e.g. Debian/Ubuntu system python3).
#   2. Downloads the two public PTB-XL v1.0.3 metadata CSVs from PhysioNet
#      into scratch outside this package (open access, CC BY 4.0; no
#      waveforms; raw data are NOT redistributed here; see
#      OPENBIOLOGY_SCRATCH below; files already in scratch are skipped).
#   3. Runs the audit: code/01_... (tables 1-5 + summary.json),
#      code/02_... (tables 6-7), code/make_figures.py (fig1-fig3).
#      Outputs overwrite the committed copies in results/ and figures/.
#   4. Self-checks the regenerated headline numbers against the committed
#      record and exits nonzero if they do not match.
#
# Needs: Python 3 and an internet connection (PhysioNet download, and pip
# only if the requirements are not already installed). Runtime is about a
# minute once dependencies are present; the metadata download is a few MB.
#
# If the download cannot reach PhysioNet, the script stops and prints the
# public links for fetching the two CSVs by hand into a scratch
# directory you set with OPENBIOLOGY_SCRATCH; re-running then picks up
# from there. Manual source:
#   https://physionet.org/content/ptb-xl/1.0.3/   (DOI 10.13026/kfzx-aw45)
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3.12.3 (the version verified for this record) first, then re-run: bash reproduce.sh" >&2
  exit 1
fi
# Raw downloads and participant-level intermediates go to scratch OUTSIDE
# this package tree (never data/); only aggregate results/ and figures/
# are written in-package. Default: a fresh temp directory, deleted on
# exit. Set OPENBIOLOGY_SCRATCH=/path/with/room to choose the location
# (e.g. if your temp directory is small or full); a directory you set
# yourself is kept after the run, so downloaded files can be reused.
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
elif [ -n "${PTBXL_DATA_DIR:-}" ]; then
  OPENBIOLOGY_SCRATCH="$PTBXL_DATA_DIR"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/ptbxl-label-source-audit-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
# Canonicalize so a parent-relative path that resolves back inside this
# package (e.g. ../<this-folder>/x) cannot bypass the outside-tree check.
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PWD"|"$PWD"/*)
    echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
  /*|..|../*) : ;;  # absolute (outside, checked above) or parent-relative
  *)
    echo "OPENBIOLOGY_SCRATCH must be an absolute path outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
# Temp/cache files also stay in scratch, out of the package tree.
export TMPDIR="$OPENBIOLOGY_SCRATCH"
export MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig"
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw downloads/intermediates, outside package): $OPENBIOLOGY_SCRATCH"


PY=python3
# Use python3 as-is only if it already has the exact pinned versions in
# requirements.txt; otherwise install the pins into a .venv in scratch
# (outside this package, so nothing is left in the tree). No bare
# `pip install` is ever attempted: it fails on PEP 668 externally-managed
# Pythons (e.g. Debian/Ubuntu system python3).
if python3 - <<'PYEOF' >/dev/null 2>&1
import importlib.metadata as m, sys
want = {"numpy": "1.26.4", "pandas": "2.1.4", "scipy": "1.11.4", "matplotlib": "3.8.4"}
try:
    # split("+") ignores distro suffixes such as pandas 2.1.4+dfsg.
    ok = all(m.version(k).split("+")[0] == v for k, v in want.items())
    sys.exit(0 if ok else 1)
except m.PackageNotFoundError:
    sys.exit(1)
PYEOF
then
  echo "Pinned dependencies already present; skipping install."
else
  # The pins have wheels for Python 3.9-3.12 only; a clean install is
  # verified on Python 3.12.3 only (other versions are untested for
  # this record). On 3.13+ pip would fall back to source builds and
  # fail. Say so plainly instead of leaving a long build error.
  # The 3.9-3.12 gate range is wheel availability, not a
  # verified-version claim.
  if ! python3 -c 'import sys; sys.exit(0 if (3, 9) <= sys.version_info[:2] <= (3, 12) else 1)'; then
    echo "error: pinned requirements need Python 3.9-3.12 for a wheel install (clean install verified on Python 3.12.3 only; other versions untested for this record);" >&2
    echo "       this python3 is $(python3 -V 2>&1). Re-run with Python 3.12.3 first on PATH." >&2
    exit 1
  fi
  echo "Installing pinned requirements into a .venv in scratch..."
  if [ ! -x "$OPENBIOLOGY_SCRATCH/.venv/bin/python" ]; then
    if ! python3 -m venv "$OPENBIOLOGY_SCRATCH/.venv"; then
      echo "error: could not create a virtual environment. On Debian/Ubuntu" >&2
      echo "       install the venv support first, e.g.:" >&2
      echo "         sudo apt install python3-venv" >&2
      echo "       (or the version-matched package, e.g. python3.12-venv)," >&2
      echo "       then re-run: bash reproduce.sh" >&2
      exit 1
    fi
  fi
  "$OPENBIOLOGY_SCRATCH/.venv/bin/python" -m pip install -r requirements.txt
  PY="$OPENBIOLOGY_SCRATCH/.venv/bin/python"
fi

if ! "$PY" code/download_ptbxl.py; then
  cat >&2 <<'EOF'

Download from PhysioNet failed (see the error above). The data are public
and small; fetch the two metadata CSVs by hand and re-run this script:
  https://physionet.org/content/ptb-xl/1.0.3/   (DOI 10.13026/kfzx-aw45)
  files: ptbxl_database.csv, scp_statements.csv
  Put both in a folder outside this package and re-run with
  OPENBIOLOGY_SCRATCH=/that/folder bash reproduce.sh
Direct file URLs:
  https://physionet.org/files/ptb-xl/1.0.3/ptbxl_database.csv
  https://physionet.org/files/ptb-xl/1.0.3/scp_statements.csv
EOF
  exit 1
fi

"$PY" code/01_label_source_audit.py
"$PY" code/02_robustness_counting_rules.py
"$PY" code/make_figures.py

echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import csv
import json
import sys

with open("results/summary.json") as f:
    s = json.load(f)
with open("results/table4_fold_composition.csv") as f:
    folds = {r["group"]: r for r in csv.DictReader(f)}

train = float(folds["folds_1_8_train"]["pct_not_certainly_validated"])
val = float(folds["fold_9_validation"]["pct_not_certainly_validated"])
test = float(folds["fold_10_test"]["pct_not_certainly_validated"])
print(f"  Records: {s['n_total']:,} total, {s['n_validated']:,} human-validated, "
      f"{s['n_not_certainly_validated']:,} not certainly validated "
      f"({s['pct_not_certainly_validated']:.2f}%; README: 21,799 / 16,056 / "
      f"5,743 / 26.3%)")
print(f"  Not-certainly-validated share: folds 1-8 train {train:.2f}%, "
      f"fold 9 validation {val:.1f}%, fold 10 test {test:.1f}% "
      f"(README: 33.0% / 0% / 0%)")
print(f"  By device: {s['unvalidated_by_device']} "
      f"(README: all 5,743 on CS100 3); by site: "
      f"{s['unvalidated_by_site_top']} (README: 5,741 site 0, 2 site 47)")

ok = (s["n_total"] == 21799 and s["n_validated"] == 16056
      and s["n_not_certainly_validated"] == 5743
      and abs(s["pct_not_certainly_validated"] - 26.35) < 0.01
      and abs(train - 32.97) < 0.01 and val == 0.0 and test == 0.0
      and s["unvalidated_by_device"] == {"CS100 3": 5743})
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH. Language rule: \"potentially machine-only\" / \"not certainly "
      "human-validated\" -- never flat \"machine-only\".")
PYEOF
echo "Done. Regenerated: results/table1-table7 CSVs, results/summary.json,"
echo "figures/fig1-fig3 PNGs."
echo "REPRODUCE_STATUS=FULL"
