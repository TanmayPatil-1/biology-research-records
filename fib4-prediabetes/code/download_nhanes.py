"""Download the NHANES 2017-Mar 2020 pre-pandemic (P_*) public-use files
needed for this analysis, directly from CDC. No raw data are redistributed
in this repository; run this script to fetch them yourself.

Files: P_DEMO, P_BMX, P_LUX, P_BIOPRO, P_CBC, P_DIQ, P_GHB, P_ALQ,
P_HEQ, P_HDL, P_BPQ, P_MCQ, P_BPXO (last four for the ADA-prioritized
subgroup operationalization), P_TRIGLY (fasting triglycerides, for the
where-available triglyceride-CMRF sensitivity definition only)
Source pattern (verified HTTP 200 on 2026-12-29):
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/{name}.xpt

Downloads go to scratch outside this package tree (never ./data/;
$OPENBIOLOGY_SCRATCH or $RECORD_SCRATCH if set, else a temp-dir
folder; reproduce.sh sets OPENBIOLOGY_SCRATCH and deletes it on exit).
Usage: python3 code/download_nhanes.py [--data-dir DIR]
"""
import argparse
import datetime
import os
import sys
import tempfile
import urllib.request

FILES = ["P_DEMO", "P_BMX", "P_LUX", "P_BIOPRO", "P_CBC",
         "P_DIQ", "P_GHB", "P_ALQ", "P_HEQ", "P_HDL", "P_BPQ",
         "P_MCQ", "P_BPXO", "P_TRIGLY"]
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/{name}.xpt"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=(
        os.environ.get("OPENBIOLOGY_SCRATCH") or os.environ.get("RECORD_SCRATCH")
        or os.path.join(tempfile.gettempdir(), "fib4-prediabetes-scratch")),
        help="scratch dir for raw XPTs, outside this package")
    args = ap.parse_args()
    os.makedirs(args.data_dir, exist_ok=True)
    failures = 0
    log = [f"download (UTC): {datetime.datetime.now(datetime.timezone.utc).isoformat()}"]
    for name in FILES:
        url = BASE.format(name=name)
        path = os.path.join(args.data_dir, name + ".xpt")
        if os.path.exists(path) and os.path.getsize(path) > 1000:
            log.append(f"SKIP exists {url}")
            print(log[-1], flush=True)
            continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                body, status = r.read(), r.status
            if not body[:20].decode("latin1", "ignore").startswith("HEADER"):
                log.append(f"FAIL not-xpt HTTP{status} {url} {len(body)} bytes")
                failures += 1
                print(log[-1], flush=True)
                continue
            with open(path, "wb") as f:
                f.write(body)
            log.append(f"OK HTTP{status} {url} {len(body)} bytes")
        except Exception as e:  # noqa: BLE001 - log and continue with other files
            log.append(f"FAIL {url} {type(e).__name__}: {e}")
            failures += 1
        print(log[-1], flush=True)
    with open(os.path.join(args.data_dir, "download_log.txt"), "a") as f:
        f.write("\n".join(log) + "\n")
    if failures:
        print(f"{failures} file(s) failed to download; see log above.",
              file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
