#!/bin/bash
# Reproduce aggregates from a fresh EPA pull. No raw data is redistributed
# in this package; the script downloads the public EPA bulk file itself.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p raw_tmp
if [ ! -f raw_tmp/SDWA_latest_downloads.zip ]; then
  curl -L -o raw_tmp/SDWA_latest_downloads.zip \
    https://echo.epa.gov/files/echodownloads/SDWA_latest_downloads.zip
fi
sha256sum raw_tmp/SDWA_latest_downloads.zip
python3 code/01_analyze.py raw_tmp/SDWA_latest_downloads.zip results
python3 code/02_make_figure.py
echo "Done. Compare results/summary.json with README headline numbers;"
echo "note EPA refreshes quarterly, so a later vintage will differ."
