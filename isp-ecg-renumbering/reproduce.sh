#!/usr/bin/env bash
# One-command reproduction: downloads both Zenodo zips to a temp dir
# (CC BY-ND source; nothing is redistributed), verifies MD5 against the
# Zenodo API metadata values recorded in DATA_PROVENANCE.md, runs the
# audit, and diffs the headline fields against results/summary.json.
set -euo pipefail
cd "$(dirname "$0")"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
python3 - "$TMP" <<'PY'
import hashlib, json, sys, urllib.request
tmp = sys.argv[1]
expected = {  # record id -> (zip filename, size, md5)
  "11472366": ("isp_segmentation_dataset.zip", 43091833, "1ccd51e502d1af69b26e7e2b8af0cce7"),
  "14679837": ("isp_delineation_dataset.zip", 41016366, "a070d5f7d5ff88ce823dbedc7412ee28"),
}
for rid, (name, size, md5) in expected.items():
    with urllib.request.urlopen(f"https://zenodo.org/api/records/{rid}") as r:
        meta = json.load(r)
    f = [x for x in meta["files"] if x["key"] == name][0]
    assert f["size"] == size and f["checksum"] == "md5:" + md5, (rid, f)
    urllib.request.urlretrieve(f["links"]["self"], f"{tmp}/{rid}.zip")
    h = hashlib.md5(open(f"{tmp}/{rid}.zip", "rb").read()).hexdigest()
    assert h == md5, (rid, h)
    print(rid, "download MD5 verified")
PY
python3 code/01_renumbering_audit.py "$TMP/11472366.zip" "$TMP/14679837.zip" --out "$TMP/summary.json" > "$TMP/out.txt"
grep -q HEADLINE_ASSERTS=PASS "$TMP/out.txt"
python3 - "$TMP/summary.json" results/summary.json <<'PY'
import json, sys
new, old = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
for k, v in old.items():
    assert new.get(k) == v, (k, new.get(k), v)
print("MATCH")
PY
echo "REPRODUCE_STATUS=FULL"
