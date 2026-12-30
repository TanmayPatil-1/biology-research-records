#!/usr/bin/env bash
# One-command reproduction: bash reproduce.sh
# Downloads public CDC NHANES .xpt files to a temp dir (deleted on exit;
# nothing participant-level kept/redistributed), prints design-based
# aggregates, regenerates Figure 1, asserts staged headlines.
# Literature census is manual coding, NOT rerun here (see README).
set -euo pipefail
cd "$(dirname "$0")"
python3 code/reproduce.py
python3 code/make_figure.py
python3 code/check_headlines.py
echo "REPRODUCE_STATUS=FULL"
