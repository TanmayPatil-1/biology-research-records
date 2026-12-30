#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
#
# Default (offline, frozen record): reruns code/02_dual_extract.py in
# shipped mode from the derived inputs in data/ (included 56 trials, their
# 1,211 outcome measure+description rows, the 6 BMI-broad sensitivity
# trials + outcomes, flattened baseline age measures), then
# code/03_summary_tables.py and code/make_figure.py. No network needed.
# It then asserts the frozen headlines exactly (named grip/chair/SPPB/
# gait/TUG/stair/strength/sarcopenia-frailty 0/56, any objective
# performance 5/56, post-hoc excl. HF+CKD 0/50, lean 5/56, %>=65
# extractable 0/20) and fails if any differs. Outputs overwrite the
# committed results/ tables and figure; on the frozen inputs they
# regenerate byte-identically (verified 2026-12-29), except the
# figure under the pinned matplotlib 3.8.4, which redraws the same
# numbers with different file bytes (the committed figure was made
# with matplotlib 3.6.3; see requirements.txt).
#
# What the offline run cannot rerun: the 891-record funnel and the
# selection of the 56 included (and 6 BMI-broad) trials. The raw registry
# extracts and all-pulled tables are withheld (hashes in data/README.txt).
#
# Live mode:  bash reproduce.sh --live
#   Runs code/01_rebuild_funnel.py (fresh ClinicalTrials.gov API v2 pull
#   into scratch outside this package, raw extracts; funnel + pull
#   metadata into results/, included.csv into scratch -- the shipped
#   data/ inputs are never overwritten), then 02 in full mode, 03,
#   and the figure. This is a live-registry record: a fresh pull will
#   differ from the frozen 2026-12-29 record as the registry changes
#   (start-date cutoff stays 2026-12-29), so drift vs the frozen snapshot
#   is reported as a warning, not a failure. Needs an internet connection.
#
# Both modes first make sure pandas/numpy/scipy/matplotlib are importable;
# if not, requirements.txt is installed into a .venv in scratch (a bare
# `pip install` fails on PEP 668 externally-managed Pythons, e.g.
# Debian/Ubuntu system python3). Public source:
# https://clinicaltrials.gov/api/v2/studies
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3.12.3 (the version verified for this record) first, then re-run: bash reproduce.sh" >&2
  exit 1
fi

MODE=offline
if [ "${1:-}" = "--live" ]; then
  MODE=live
elif [ $# -gt 0 ]; then
  echo "Usage: bash reproduce.sh [--live]" >&2
  exit 2
fi
# Raw downloads and trial/participant-level intermediates go to scratch
# OUTSIDE this package tree (never data/); only aggregate results/ and
# figures/ are written in-package. Default: a fresh temp directory,
# deleted on exit. Set OPENBIOLOGY_SCRATCH=/path/with/room to choose the
# location (e.g. if your temp directory is small or full); a directory
# you set yourself is kept after the run, so downloads can be reused.
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/glp1-function-gap-scratch.XXXXXX")"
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
want = {"pandas": "2.1.4", "numpy": "1.26.4", "scipy": "1.11.4", "matplotlib": "3.8.4"}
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

if [ "$MODE" = "live" ]; then
  "$PY" code/01_rebuild_funnel.py
  "$PY" code/02_dual_extract.py --full
else
  echo "Offline frozen-record rerun from shipped derived inputs (data/)."
  echo "Boundary: funnel/selection of the 56 is not rerun offline; use --live to re-pull."
  "$PY" code/02_dual_extract.py --shipped
fi
"$PY" code/03_summary_tables.py
"$PY" code/make_figure.py

echo
if [ "$MODE" = "live" ]; then
  echo "Headline check, regenerated vs committed 2026-12-29 snapshot:"
  "$PY" - <<'PYEOF'
import csv
import json

with open("results/pull_metadata.json") as f:
    meta = json.load(f)
print(f"  Pull {meta['pull_ts_utc']}: deduped {meta['deduped_n']}, "
      f"included {meta['included_n']} (committed snapshot: 891 deduped, "
      f"56 included, pull 2026-12-29T22:26:45Z)")
with open("results/headline_and_sensitivities.csv") as f:
    rows = {(r["denominator"], r["measure"]): r for r in csv.DictReader(f)}
for measure, snap in [("objective_any", "5/56 = 8.9%"),
                      ("battery_any", "1/56 = 1.8%"),
                      ("grip", "0/56 = 0.0%")]:
    r = next(v for (d, m), v in rows.items()
             if m == measure and d.startswith("PRIMARY"))
    print(f"  {measure}: {r['k']}/{r['n']} = {r['pct']}% "
          f"(committed snapshot: {snap})")
if meta["included_n"] != 56:
    print("  NOTE: included count differs from the committed snapshot. "
          "Expected if the registry has changed since 2026-12-29; see "
          "README/FUNNEL.md before citing either number.")
else:
    print("  Included count matches committed snapshot.")
PYEOF
else
  echo "Frozen headline assertion (offline rerun must match exactly):"
  "$PY" - <<'PYEOF'
import csv
import sys

with open("results/headline_and_sensitivities.csv") as f:
    rows = {(r["denominator"], r["measure"]): (int(r["k"]), int(r["n"]))
            for r in csv.DictReader(f)}
primary = next(d for d, _ in rows if d.startswith("PRIMARY"))
expected = {}
for m in ["grip", "chair", "sppb_named", "gait", "tug", "stair",
          "strength", "sarcopenia_frailty", "named_battery"]:
    expected[(primary, m)] = (0, 56)
expected[(primary, "objective_any")] = (5, 56)
expected[(primary, "lean")] = (5, 56)
expected[("post-hoc descriptive subset excl. all 6 HF+CKD disease-endpoint trials (not prespecified)", "objective_any")] = (0, 50)
fail = False
for key, want in sorted(expected.items()):
    got = rows.get(key)
    ok = got == want
    fail |= not ok
    print(f"  {'OK ' if ok else 'FAIL'} {key[1]} [{key[0]}]: "
          f"{got[0]}/{got[1]} (expected {want[0]}/{want[1]})")
with open("results/age_extraction.csv") as f:
    age = list(csv.DictReader(f))
posted = [r for r in age if r["has_results"] == "True"]
extractable = sum(r["pct_ge65_extractable"] == "True" for r in posted)
ok = (extractable, len(posted)) == (0, 20)
fail |= not ok
print(f"  {'OK ' if ok else 'FAIL'} pct_ge65_extractable: "
      f"{extractable}/{len(posted)} (expected 0/20)")
if fail:
    sys.exit("Frozen headline assertion FAILED - see above.")
print("  All frozen headlines match exactly.")
PYEOF
fi
echo "Done. Regenerated: results/*.csv, figures/fig1 PNG$([ "$MODE" = live ] && echo ', results/pull_metadata.json')."
echo "REPRODUCE_STATUS=FULL"
