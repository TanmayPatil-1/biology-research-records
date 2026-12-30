#!/usr/bin/env python3
"""Download NHANES public-use XPT files for the pooled CKD frontier analysis.

Cycles (non-overlapping): 2011-12 (G), 2013-14 (H), 2015-16 (I),
2017-Mar 2020 pre-pandemic (P_*; contains 2017-18, so J is NOT pooled),
Aug 2021-Aug 2023 (L). 2017-18 (J) files are also fetched only to
replicate the original 2015-2018 package numbers as a validation check.

Source pattern: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt
Raw data are NOT redistributed in this package. Downloads go to a scratch
directory outside the package tree ($CKD_SCRATCH or --data-dir).

Usage: python3 code/download_nhanes.py [--data-dir DIR]
"""
import argparse
import datetime
import hashlib
import json
import os
import tempfile
import urllib.request

STEMS = ["DEMO", "BMX", "BPX", "DIQ", "BPQ", "MCQ", "ALB_CR",
         "BIOPRO", "GHB", "KIQ_U", "RXQ_RX"]
# (start year for URL, suffix); P files live under the 2017 directory.
CYCLES = [(2011, "G"), (2013, "H"), (2015, "I"), (2017, "J"), (2021, "L")]
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt"


def file_list():
    jobs = []
    for year, suffix in CYCLES:
        for stem in STEMS:
            # Oscillometric BP file replaces auscultatory BPX in 2021-23.
            s = "BPXO" if (suffix == "L" and stem == "BPX") else stem
            jobs.append((year, f"{s}_{suffix}"))
    for stem in STEMS:
        s = "BPXO" if stem == "BPX" else stem
        jobs.append((2017, f"P_{s}"))
    return jobs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=(
        os.environ.get("CKD_SCRATCH")
        or os.path.join(tempfile.gettempdir(), "ckd-screening-frontier-scratch")))
    args = ap.parse_args()
    os.makedirs(args.data_dir, exist_ok=True)
    manifest = {"downloaded_utc": datetime.datetime.now(
        datetime.timezone.utc).isoformat(), "files": {}}
    failures = 0
    for year, name in file_list():
        url = BASE.format(year=year, name=name)
        path = os.path.join(args.data_dir, name + ".xpt")
        if not (os.path.exists(path) and os.path.getsize(path) > 1000):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=120) as r:
                    body = r.read()
                if not body[:20].decode("latin1", "ignore").startswith("HEADER"):
                    print(f"FAIL not-xpt {url} {len(body)} bytes")
                    failures += 1
                    continue
                with open(path, "wb") as f:
                    f.write(body)
            except Exception as e:  # noqa: BLE001
                print(f"FAIL {url} {type(e).__name__}: {e}")
                failures += 1
                continue
        with open(path, "rb") as f:
            digest = hashlib.sha256(f.read()).hexdigest()
        manifest["files"][name + ".xpt"] = {
            "url": url, "bytes": os.path.getsize(path), "sha256": digest}
        print(f"OK {name}.xpt {os.path.getsize(path)} bytes")
    with open(os.path.join(args.data_dir, "download_manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    print(f"data dir: {args.data_dir}; failures: {failures}")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
