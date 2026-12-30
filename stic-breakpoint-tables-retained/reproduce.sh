#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -u code/01_stic_audit.py
echo REPRODUCE_STATUS=FULL
