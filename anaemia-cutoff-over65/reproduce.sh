#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Makes sure the pinned Python packages in requirements.txt are available
# (if python3 does not already have the exact pinned versions, they are
# installed into a .venv in scratch -- never by bare `pip install`, which
# fails on PEP 668 externally-managed Pythons, e.g. Debian/Ubuntu system
# python3), downloads the public NHANES files from CDC/NCHS into scratch
# outside this package (raw data are not redistributed here), then
# re-runs scripts 01-13 and the figure. Preliminary record - see README.md.
# Needs Python 3 (clean install verified on Python 3.12.3 only;
# other Python versions are untested for this record; the pinned
# packages have no Python 3.13+ wheels, so the fresh-install gate
# accepts 3.9-3.12 for wheel availability, not as a
# verified-version claim) and an internet connection.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3.12.3 (the version verified for this record) first, then re-run: bash reproduce.sh" >&2
  exit 1
fi
# Raw downloads and trial/participant-level intermediates go to scratch
# OUTSIDE this package tree (never data/); only aggregate results/
# (tables and figure) are written in-package. Replication file outputs
# (scripts 05/06/07/13) go to OUTPUTS_DIR (scratch by default; see
# below), never the package outputs/, so the verbatim preserved
# outputs shipped there are not overwritten. Default scratch: a fresh
# temp directory, deleted on exit. Set
# OPENBIOLOGY_SCRATCH=/path/with/room to choose the
# location (e.g. if your temp directory is small or full); a directory
# you set yourself is kept after the run, so downloads can be reused.
export PYTHONDONTWRITEBYTECODE=1
if [ -n "${OPENBIOLOGY_SCRATCH:-}" ]; then
  : # user-chosen scratch: keep it
elif [ -n "${RECORD_SCRATCH:-}" ]; then
  OPENBIOLOGY_SCRATCH="$RECORD_SCRATCH"; export OPENBIOLOGY_SCRATCH
elif [ -n "${NHANES_DATA_DIR:-}" ]; then
  OPENBIOLOGY_SCRATCH="$NHANES_DATA_DIR"; export OPENBIOLOGY_SCRATCH
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/anaemia-cutoff-over65-scratch.XXXXXX")"
  export OPENBIOLOGY_SCRATCH
  trap 'rm -rf "$OPENBIOLOGY_SCRATCH"' EXIT
fi
# Canonicalize so a parent-relative path that resolves back inside this
# package (e.g. ../<this-folder>/x) cannot bypass the outside-tree check.
# The package folder is canonicalized too, so reaching it through a
# symlinked path cannot bypass the check either.
PACKAGE_DIR="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$PWD")"
OPENBIOLOGY_SCRATCH="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OPENBIOLOGY_SCRATCH")"
export OPENBIOLOGY_SCRATCH
case "$OPENBIOLOGY_SCRATCH" in
  "$PACKAGE_DIR"|"$PACKAGE_DIR"/*)
    echo "OPENBIOLOGY_SCRATCH must be outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
  /*|..|../*) : ;;  # absolute (outside, checked above) or parent-relative
  *)
    echo "OPENBIOLOGY_SCRATCH must be an absolute path outside this package folder: $OPENBIOLOGY_SCRATCH" >&2
    exit 1 ;;
esac
mkdir -p "$OPENBIOLOGY_SCRATCH"
# Replication file outputs (scripts 05/06/07/13, which honour
# OUTPUTS_DIR) go to scratch by default, never the package outputs/:
# the outputs shipped there are verbatim preserved originals and a
# re-run must not overwrite them in place. Set OUTPUTS_DIR yourself to
# keep the regenerated files somewhere else; it must still resolve
# outside this package folder (canonicalized first, so a relative or
# symlinked path back inside fails instead of overwriting).
if [ -z "${OUTPUTS_DIR:-}" ]; then
  OUTPUTS_DIR="$OPENBIOLOGY_SCRATCH/outputs"
fi
OUTPUTS_DIR="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$OUTPUTS_DIR")"
export OUTPUTS_DIR
case "$OUTPUTS_DIR" in
  "$PACKAGE_DIR"|"$PACKAGE_DIR"/*)
    echo "OUTPUTS_DIR must be outside this package folder (preserved outputs/ must not be overwritten): $OUTPUTS_DIR" >&2
    exit 1 ;;
  /*) : ;;  # absolute and outside the package (checked above)
  *)
    echo "OUTPUTS_DIR must be an absolute path outside this package folder: $OUTPUTS_DIR" >&2
    exit 1 ;;
esac
mkdir -p "$OUTPUTS_DIR"
# Temp/cache files also stay in scratch, out of the package tree.
export TMPDIR="$OPENBIOLOGY_SCRATCH"
export MPLCONFIGDIR="$OPENBIOLOGY_SCRATCH/.mplconfig"
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$MPLCONFIGDIR" "$PIP_CACHE_DIR"
echo "Scratch (raw downloads/intermediates, outside package): $OPENBIOLOGY_SCRATCH"
echo "Outputs (replication file outputs, outside package): $OUTPUTS_DIR"
PY=python3
# Use python3 as-is only if it already has the exact pinned versions in
# requirements.txt; otherwise install the pins into a .venv in scratch
# (outside this package, so nothing is left in the tree). No bare
# `pip install` is ever attempted: it fails on PEP 668 externally-managed
# Pythons (e.g. Debian/Ubuntu system python3).
if python3 - <<'PYEOF' >/dev/null 2>&1
import importlib.metadata as m, sys
want = {"numpy": "1.26.4", "pandas": "2.1.4",
        "scipy": "1.11.4", "matplotlib": "3.8.4"}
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
"$PY" code/download_nhanes.py
for s in code/0[1-9]_*.py code/1[0-3]_*.py; do echo "== $s"; "$PY" "$s"; done
"$PY" code/make_figure.py
echo
echo "Headline self-check against the committed record:"
"$PY" - <<'PYEOF'
import json
import os
import sys

# Headline age band 76-80 (includes everyone top-coded at 80, i.e.
# 80+), primary definition only (Braat-inspired, MCV>=80 proxy,
# duration-pooled phlebotomy weights), at the precision printed in
# the README. Reads the file code/13_ageband_design_cis.py just
# regenerated into OUTPUTS_DIR -- not the committed
# results/table8_age_bands_design_cis.csv, which reproduce.sh does
# not rewrite, so checking that would check the record against
# itself. Rao-Wu bootstrap in code/13 uses a fixed seed.
path = os.path.join(os.environ.get("OUTPUTS_DIR", "outputs"),
                    "13_ageband_design_results.json")
try:
    with open(path) as f:
        data = json.load(f)
    primary = data["braat_like_mcv_phleb"]
    rao_wu = data["rao_wu_primary"]
    men = primary["76-80_men"]
    women = primary["76-80_women"]
    men_ci = rao_wu["76-80_men_p5"]["ci90"]
    women_ci = rao_wu["76-80_women_p5"]["ci90"]
except (OSError, KeyError, TypeError) as exc:
    print(f"  MISMATCH: headline rows missing/unreadable in {path} "
          f"({exc!r}) -- see README before citing.")
    sys.exit(1)

checks = [
    ("Men 76-80 healthy-reference p5 (g/L)", men["p5"], 116.5, 1),
    ("Men 76-80 p5 Rao-Wu 90% CI lo (g/L)", men_ci[0], 116.0, 1),
    ("Men 76-80 p5 Rao-Wu 90% CI hi (g/L)", men_ci[1], 120.1, 1),
    ("Men 76-80 healthy below 130 (%)", men["pct_below"], 15.3, 1),
    ("Women 76-80 healthy-reference p5 (g/L)", women["p5"], 118.4, 1),
    ("Women 76-80 p5 Rao-Wu 90% CI lo (g/L)", women_ci[0], 115.0, 1),
    ("Women 76-80 p5 Rao-Wu 90% CI hi (g/L)", women_ci[1], 122.0, 1),
    ("Women 76-80 healthy below 120 (%)", women["pct_below"], 5.5, 1),
]
for label, value, expected, ndigits in checks:
    print(f"  {label}: {value:.{ndigits}f} (README: {expected:.{ndigits}f})")
print(f"  Men 76-80 n_healthy: {men['n']} (README: 174); "
      f"women 76-80 n_healthy: {women['n']} (README: 194)")
# The women's interval including the carried-over 120 cutoff is
# part of the headline claim, not a footnote: assert it directly.
women_ci_includes_120 = women_ci[0] <= 120 <= women_ci[1]
print(f"  Women 76-80 Rao-Wu 90% CI includes 120: "
      f"{women_ci_includes_120} (README: True)")

ok = (all(round(value, ndigits) == expected
          for _, value, expected, ndigits in checks)
      and men["n"] == 174 and women["n"] == 194
      and women_ci_includes_120)
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH. Preliminary, Braat-inspired (MCV>=80 proxy); 76-80 "
      "includes top-coded 80+; healthy-reference centile, not a "
      "clinical cutoff; women's CI includes 120 and does not "
      "exclude the carried-over cutoff (see README).")
PYEOF
echo "Done. Results in results/; replication file outputs in $OUTPUTS_DIR (preserved outputs/ untouched)."
echo "REPRODUCE_STATUS=FULL"
