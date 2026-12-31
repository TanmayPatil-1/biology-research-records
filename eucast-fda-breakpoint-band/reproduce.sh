#!/bin/sh
# One-command reproduction: recompute the five discordant-band shares.
# Exit 0 = arithmetic matches README. No network; Python 3 standard library only.
set -eu
cd "$(dirname "$0")"
exec python3 code/reproduce.py
