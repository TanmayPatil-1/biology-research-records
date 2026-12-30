#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Preliminary record - see README.md.
#
# What it does, end to end:
#   0. Checks pdftotext (poppler) is on PATH FIRST, before any download:
#      steps 06/07 need it to extract geriatric sections from initial-
#      label PDFs. Install: Debian/Ubuntu `sudo apt install poppler-utils`,
#      macOS `brew install poppler`.
#   1. Makes sure requests/matplotlib are importable. If they already are,
#      it uses your python3 as-is; if not, it installs requirements.txt
#      into a .venv in scratch (a bare `pip install` fails on PEP 668
#      externally-managed Pythons, e.g. Debian/Ubuntu system python3).
#   2. Runs code/01..08 in order: openFDA cohort pull (scratch, ~17 MB),
#      era/relevance rates, seeded holdout draw + scoring against the
#      frozen manual codes in results/manual_codes.txt, at-approval
#      initial-label PDF fetch (scratch pdfs/, ~144 MB) + rescore, and the
#      figure. Raw pulls/PDFs land in scratch outside this package (not
#      redistributed); regenerated tables land in scratch, the figure in
#      figures/. The committed results/ tables are the 2026-12-29
#      snapshot and are NOT overwritten by this chain (08 draws the
#      figure from them).
#   3. Prints the regenerated headline vs the committed 2026-12-29
#      snapshot. This is a live-API snapshot record: re-running later
#      will move the numbers as labels revise, and the holdout manual
#      codes correspond to the 2026-12-29 label text, so drift is
#      reported as a warning, not a failure.
#
# Needs: Python 3, pdftotext, and an internet connection (openFDA +
# Drugs@FDA PDFs, and pip only if requirements are not already
# installed). Public sources: https://api.fda.gov/ and
# https://www.accessdata.fda.gov/drugsatfda_docs/label/
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3.12.3 (the version verified for this record) first, then re-run: bash reproduce.sh" >&2
  exit 1
fi

if ! command -v pdftotext >/dev/null 2>&1; then
  # printf is a bash builtin, so this error prints even on a bare PATH.
  printf '%s\n' \
    "ERROR: pdftotext (poppler) not found on PATH; steps 06/07 need it." \
    "It is a system tool and cannot be installed by pip." \
    "Install it first, then re-run:" \
    "  Debian/Ubuntu:  sudo apt install poppler-utils" \
    "  macOS:          brew install poppler" \
    "Stopping before any install or download." >&2
  exit 1
fi

# Raw downloads and trial/participant-level intermediates go to scratch
# OUTSIDE this package tree (never data/); only the figure in figures/ is
# written in-package and the committed results/ snapshot is not
# overwritten. Default: a fresh temp directory,
# deleted on exit. Set OPENBIOLOGY_SCRATCH=/path/with/room to choose the
# location (e.g. if your temp directory is small or full); a directory
# you set yourself is kept after the run, so downloads can be reused.
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/geriatric-label-insufficiency-scratch.XXXXXX")"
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
want = {"requests": "2.31.0", "matplotlib": "3.8.4"}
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

"$PY" code/01_fetch_cohort.py
"$PY" code/02_analyze.py
"$PY" code/03_relevance.py
"$PY" code/04_draw_holdout.py
"$PY" code/05_score_holdout.py
"$PY" code/06_at_approval_fetch.py
"$PY" code/07_at_approval_rescore.py
"$PY" code/08_make_figure.py

echo
echo "Headline check, regenerated (scratch) vs committed 2026-12-29 snapshot:"
"$PY" - <<'PYEOF'
import json, os

with open(os.path.join(os.environ["OPENBIOLOGY_SCRATCH"], "era_summary.json")) as f:
    eras = {r["era"]: r for r in json.load(f)["n2_eras"]}
r = eras["2012-2025"]
print(f"  Geriatric insufficiency 2012-2025: {r['ins65_n']}/{r['geriatric_section']}"
      f" = {r['ins65_pct']}% (committed snapshot: 216/535 = 40.4%)")
with open(os.path.join(os.environ["OPENBIOLOGY_SCRATCH"], "holdout_results.json")) as f:
    h = json.load(f)
print(f"  Holdout accuracy: {h.get('accuracy', h.get('acc'))} "
      f"(committed snapshot: 141/150 = 94.0%; manual codes are frozen to "
      f"the 2026-12-29 label text)")
if not (r["ins65_n"] == 216 and r["geriatric_section"] == 535):
    print("  NOTE: differs from the committed snapshot. Expected if FDA "
          "labels have revised since 2026-12-29; see README snapshot note "
          "before citing either number.")
else:
    print("  MATCH with committed snapshot.")
PYEOF
echo "Done. Regenerated tables in scratch ($OPENBIOLOGY_SCRATCH), figure in figures/."
echo "Committed results/ snapshot tables were not overwritten."
echo "REPRODUCE_STATUS=FULL"
