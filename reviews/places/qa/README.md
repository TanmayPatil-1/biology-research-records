# Offline FastMCP check of both area-summary patches

**31 December 2026 · AI-assisted internal replication**

The combined proposal passed [102 in-process calls](verified.txt) against six pinned public CDC PLACES extracts of crude ACCESS2 estimates. This checks the registered tool, input handling, geographic selection, statistics and response serialization. The CDC fetch is replaced with archived rows in reverse order. No live service behavior or clinical outcome is inferred.

| Result | Calls |
|---|---:|
| Numeric response for a known code or an unambiguous name | 60 |
| Request for clarification with both matching FIPS codes | 12 |
| Rejection of a code absent from the group | 30 |
| Total | 102 |

The numeric responses comprise 12 singletons, 26 other observed medians and 22 interpolated medians. The replay compares the median against Python’s standard median of the original decimal strings. It checks the count, two-decimal mean, selected code, release and survey year, source identifier, extrema, attribution of the central observation or pair, and quartiles for one or two tracts. An interpolated value must have a null location.

The 30 name-by-release groups comprise the 12 shared state/name cases in 2024–2025 and three deliberate controls in all six releases. Stewart, Georgia, Howard, Maryland and Aleutians East, Alaska exercise small, larger and singleton groups. Each name is tried without a code, with each valid code, and with the absent code `99999`. Calls reuse observations and do not estimate error frequency. The [main audit](../summary/README.md) reports the broader denominators. This check has no external reviewer.

## Replay on prepared inputs

Run in this directory with Python 3.12, FastMCP 3.4.4, pandas 3.0.5 and httpx 0.28.1. Set `PROJECT` to the combined patched tree and `CACHE` to the directory with the six census CSVs. The script verifies the [runtime file hashes](runtime.sha256) and [input hashes](inputs.csv) and blocks Python socket connections.

```sh
python replay.py --project "$PROJECT" --cache "$CACHE"
```

Compare with [verified.txt](verified.txt). Only the Python patch version may differ if using another Python 3.12 release.

## Prepare a clean copy

These optional setup commands require internet access. The replay itself runs offline. Start in this directory beside the [county](../summary/county_fips.patch) and [median](../summary/median.patch) patches in the adjacent summary directory.

```sh
set -eu
QA="$PWD"
WORK="$(mktemp -d)"
PROJECT="$WORK/prototype"
CACHE="$WORK/cdc"
python3.12 -m venv "$WORK/venv"
. "$WORK/venv/bin/activate"
python -m pip install fastmcp==3.4.4 pandas==3.0.5 httpx==0.28.1
git clone -q https://github.com/GSA-TTS/cdc-places-mcp-server.git "$PROJECT"
git -C "$PROJECT" checkout -q --detach 047efc1c7b2514b56045a6e056d69cc5d55d14b8
git -C "$PROJECT" apply "$QA/../summary/county_fips.patch"
git -C "$PROJECT" apply "$QA/../summary/median.patch"
python - "$CACHE" <<'PY'
import csv, hashlib, sys, urllib.request
from pathlib import Path
cache = Path(sys.argv[1])
cache.mkdir()
with open("inputs.csv", encoding="utf-8") as f:
    for source in csv.DictReader(f):
        req = urllib.request.Request(source["url"], headers={"User-Agent": "PlacesSummaryReplay/1.0"})
        with urllib.request.urlopen(req, timeout=160) as reply:
            data = reply.read(int(source["bytes"]) + 1)
        if hashlib.sha256(data).hexdigest() != source["sha256"]:
            raise SystemExit("Source changed. Review the snapshot before comparing results.")
        (cache / source["file"]).write_bytes(data)
PY
python replay.py --project "$PROJECT" --cache "$CACHE"
```

The [pinned prototype](https://github.com/GSA-TTS/cdc-places-mcp-server/tree/047efc1c7b2514b56045a6e056d69cc5d55d14b8) is a proof of concept. No source rows or upstream code are redistributed in this directory.
