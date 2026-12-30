#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 code/reproduce_break.py
echo REPRODUCE_STATUS=FULL
