#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 code/01_primary_analysis.py
