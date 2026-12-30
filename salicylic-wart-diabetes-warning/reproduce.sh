#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 code/reproduce.py
python3 code/make_figure.py
