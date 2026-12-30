#!/usr/bin/env bash
# Staging screen: payload = STAGING-ALLOWLIST.md entries only.
# Fails on unlisted files, raw data, unfilled template slots, credential
# patterns, or missing license/disclosure furniture. Held-topic terms are
# supplied by the coordinator at staging time via HELD_TERMS (pipe-separated
# grep -E pattern); they are not hard-coded into the record.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
fail=0
allowed=$(grep -oE '^[A-Za-z0-9_./-]+' STAGING-ALLOWLIST.md | sort -u)
present=$(find . -type f | sed 's|^\./||' | sort)
for f in $present; do
  echo "$allowed" | grep -qx "$f" || { echo "UNLISTED: $f"; fail=1; }
done
for f in $allowed; do
  [ -f "$f" ] || { echo "MISSING: $f"; fail=1; }
done
if find . -name '*.xpt' -o -name '*.zip' -o -name '*.sas7bdat' | grep -q .; then
  echo "RAW DATA PRESENT"; fail=1
fi
if grep -RInE '<[A-Z][A-Z0-9_ -]*>' --exclude=staging_screen.sh . ; then
  echo "UNFILLED TEMPLATE SLOT"; fail=1
fi
if grep -RInEi 'api[_-]?key|password|BEGIN [A-Z ]*KEY' --exclude=staging_screen.sh . ; then
  echo "CREDENTIAL PATTERN"; fail=1
fi
if [ -n "${HELD_TERMS:-}" ]; then
  if grep -RInEi "$HELD_TERMS" --exclude=staging_screen.sh . ; then
    echo "HELD TERM PRESENT"; fail=1
  fi
else
  echo "note: HELD_TERMS not set; held-topic grep skipped (coordinator supplies at staging)"
fi
for needle in "LICENSE-MIT" "LICENSE-CC-BY-4.0" "AI-use disclosure" "Settled is not peer review"; do
  grep -q "$needle" README.md || { echo "README MISSING: $needle"; fail=1; }
done
[ "$fail" -eq 0 ] && echo "STAGING SCREEN: PASS" || { echo "STAGING SCREEN: FAIL"; exit 1; }
