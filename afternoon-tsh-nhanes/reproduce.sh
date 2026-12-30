#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
#
# Downloads the public NHANES 2007-2012 files from CDC/NCHS into scratch
# outside this package (raw data are not redistributed here; see
# OPENBIOLOGY_SCRATCH below),
# then runs the full pipeline in order:
#   analysis/01_primary_analysis.py   headline results; writes analytic_sample.csv.gz to scratch
#   analysis/02_robustness.py         SES/health adjustment, anti-TPO strata, burden, etc.
#   analysis/03_addendum_figures.py   sex/employment strata + figures/fig1-fig3
#   analysis/04_make_csvs.py          flat CSVs from the JSON outputs
# Outputs land in results/ and figures/, overwriting the committed copies.
# Runtime is a few minutes on a laptop; the download is skipped for files
# already present in scratch (only possible with a kept, user-set scratch).
# Needs Python 3 (clean install verified on Python 3.12.3 only;
# other Python versions are untested for this record; the pinned
# packages have no Python 3.13+ wheels, so the fresh-install gate
# accepts 3.9-3.12 for wheel availability, not as a
# verified-version claim) and an internet connection. If python3 does not already have the exact
# pinned versions, they are installed into a .venv in scratch -- never by
# bare `pip install`, which fails on PEP 668 externally-managed Pythons
# (e.g. Debian/Ubuntu system python3).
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
else
  OPENBIOLOGY_SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/afternoon-tsh-nhanes-scratch.XXXXXX")"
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
mkdir -p "$MPLCONFIGDIR"
echo "Scratch (raw downloads/intermediates, outside package): $OPENBIOLOGY_SCRATCH"

# Use python3 as-is only if it already has the exact pinned versions in
# requirements.txt; otherwise install the pins into a .venv in scratch
# (outside this package, so nothing is left in the tree). No bare
# `pip install` is ever attempted: it fails on PEP 668 externally-managed
# Pythons (e.g. Debian/Ubuntu system python3).
export PIP_CACHE_DIR="$OPENBIOLOGY_SCRATCH/.pipcache"
mkdir -p "$PIP_CACHE_DIR"
PY=python3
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

"$PY" download_data.py
"$PY" analysis/01_primary_analysis.py
"$PY" analysis/02_robustness.py
"$PY" analysis/03_addendum_figures.py
"$PY" analysis/04_make_csvs.py

echo
echo "Done. Headline check (survey-weighted SCH % by session; adjusted ORs):"
"$PY" - <<'PY'
import csv
import sys

with open("results/by_session.csv") as f:
    rows = {r["session"]: r for r in csv.DictReader(f)}
sch = [float(rows[s]["sch45_pct"]) for s in ("morning", "afternoon", "evening")]
print("  SCH morning/afternoon/evening = "
      + "/".join(f"{v:.2f}%" for v in sch)
      + "  (README: 4.15% / 2.07% / 4.21%)")

with open("results/adjusted_odds_ratios.csv") as f:
    # Headline outcome only: other rows reuse the same contrast/model labels
    # for sensitivity outcomes (TSH > 5.6, fasting < 8 h, subgroups).
    ors = {(r["contrast"], r["model"]): r for r in csv.DictReader(f)
           if r["outcome"].startswith("SCH (TSH>4.5")}
headline_ors = {}
for contrast, model, readme in [
    ("afternoon vs morning", "demographic-adjusted", "0.496"),
    ("evening vs afternoon", "demographic-adjusted", "2.104"),
    ("evening vs afternoon", "demographic + SES + health", "1.824, CI includes 1"),
]:
    r = ors[(contrast, model)]
    headline_ors[(contrast, model)] = float(r["or"])
    print(f"  {contrast}, {model}: OR {float(r['or']):.3f} "
          f"({float(r['ci_lo']):.3f}-{float(r['ci_hi']):.3f})  (README: {readme})")

ok = ([round(v, 2) for v in sch] == [4.15, 2.07, 4.21]
      and abs(headline_ors[("afternoon vs morning",
                            "demographic-adjusted")] - 0.496) < 0.001
      and abs(headline_ors[("evening vs afternoon",
                            "demographic-adjusted")] - 2.104) < 0.001
      and abs(headline_ors[("evening vs afternoon",
                            "demographic + SES + health")] - 1.824) < 0.001)
if not ok:
    print("  MISMATCH vs committed record -- see README before citing.")
    sys.exit(1)
print("  MATCH.")
PY
echo "REPRODUCE_STATUS=FULL"
