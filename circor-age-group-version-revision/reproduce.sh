#!/bin/sh
# One command: ./reproduce.sh  (downloads 4 small metadata CSVs from PhysioNet;
# no audio/waveforms; asserts headline numbers; exits non-zero on drift)
set -eu
cd "$(dirname "$0")"
python3 code/01_reproduce_circor.py
python3 code/02_make_figure.py
echo "MATCH headline asserts PASS"
