#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 code/01_primary_analysis.py > /tmp/nhsn-appendix-reproduce.log
grep -q "HEADLINE_ASSERTS=PASS" /tmp/nhsn-appendix-reproduce.log
echo HEADLINE_ASSERTS=PASS
echo REPRODUCE_STATUS=FULL
