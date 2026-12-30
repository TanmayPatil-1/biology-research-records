#!/usr/bin/env bash
# Pre-staging screen. Run from the package root before any staging/publish.
# Held-topic terms are supplied by the coordinator at staging time via
# HELD_TERMS (pipe-separated) and are not hard-coded into this record.
set -euo pipefail
cd "$(dirname "$0")"
fail=0
# 1. No raw participant data.
if find . -name '*.xpt' -o -name '*.zip' -o -name '*.sas7bdat' | grep -q .; then
  echo "FAIL raw data file present"; fail=1
fi
# 2. Every file present must be listed in STAGING-ALLOWLIST.md.
while IFS= read -r f; do
  rel="${f#./}"
  grep -qxF "$rel" STAGING-ALLOWLIST.md || { echo "FAIL unlisted file: $rel"; fail=1; }
done < <(find . -type f)
# 3. No unfilled template slots.
if grep -RInE '<[A-Z][A-Z _-]*>' --exclude=staging_screen.sh . ; then
  echo "FAIL unfilled template slot"; fail=1
fi
# 4. Held-material grep (terms supplied by coordinator).
if [ -n "${HELD_TERMS:-}" ] && grep -RIniE "$HELD_TERMS" --exclude=staging_screen.sh . ; then
  echo "FAIL held-topic term present"; fail=1
fi
# 5. Credential grep.
if grep -RIniE 'api[_-]?key|password|secret|BEGIN [A-Z ]*KEY' --exclude=staging_screen.sh . ; then
  echo "FAIL credential-like string"; fail=1
fi
# 6. Required furniture.
for f in LICENSE-MIT LICENSE-CC-BY-4.0 README.md; do
  [ -f "$f" ] || { echo "FAIL missing $f"; fail=1; }
done
grep -q "AI-use disclosure" README.md || { echo "FAIL no AI disclosure"; fail=1; }
grep -q "not peer" README.md || { echo "FAIL no not-peer-reviewed line"; fail=1; }
[ "$fail" -eq 0 ] && echo "STAGING SCREEN PASS"
exit "$fail"
