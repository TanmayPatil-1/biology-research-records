#!/usr/bin/env bash
# One-command reproduction, from this folder:  bash reproduce.sh
# Standard-library Python 3 only; no downloads, no installs.
# Re-runs code/repool.py (DerSimonian-Laird re-pool of the 13 extracted
# rows in data/extracted_rows.csv, values also embedded in the script)
# and checks the output is identical to results/repool_output.txt.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3, then re-run: bash reproduce.sh" >&2
  exit 1
fi
export PYTHONDONTWRITEBYTECODE=1
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
python3 code/repool.py > "$tmp"
cat "$tmp"
if diff -u results/repool_output.txt "$tmp"; then
  echo "MATCH: output identical to results/repool_output.txt"
  echo "REPRODUCE_STATUS=FULL"
else
  echo "MISMATCH vs committed results/repool_output.txt -- see diff above." >&2
  exit 1
fi
