#!/usr/bin/env bash
# One command: ./reproduce.sh  (needs internet for CDC public files; Python 3)
# Downloads go to data/ inside this folder (git-ignored, not redistributed).
# NOTE (Preliminary): requirements.txt is not yet exact-pinned and no
# virtual-environment isolation is done here -- see README "Reproduce".
set -euo pipefail
cd "$(dirname "$0")"
python3 code/download_inspect.py
python3 code/analyze.py
python3 code/supplement_ratios.py
python3 code/probe_session_calibration.py
python3 code/make_figure.py
python3 code/check_headlines.py
echo REPRODUCE_STATUS=FULL
