#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -m pip install -r requirements.txt
echo 'Download the CDC files listed in README into data/, then run the analysis script named there.'
