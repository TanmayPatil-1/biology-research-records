#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 code/analyze.py
echo REPRODUCE_STATUS=FULL
