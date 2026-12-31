#!/bin/sh
# One-command reproduction: recompute the census document counts.
# Exit 0 = counts match README. No network; Python 3 standard library only.
set -eu
cd "$(dirname "$0")"
exec python3 code/reproduce.py
