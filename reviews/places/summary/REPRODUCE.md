# Reproduce the area summary check

The quick check uses Python 3.10 or later and no network. Run it from this directory with assertions enabled.

```sh
python verify.py
```

The full run uses ordinary public HTTPS downloads and a disposable checkout. We used Python 3.12.14, FastMCP 3.4.4, httpx 0.28.1, pandas 3.0.5, requests 2.34.2, pytest 9.1.1 and pytest-asyncio 1.4.0. Use Python 3.12 for the pre-fix singleton exception. Earlier and newer runtimes can differ. Set WORK to a new temporary directory.

```sh
set -eu
AUDIT="$PWD"
WORK="$(mktemp -d)"
PROJECT="$WORK/prototype"
git clone -q https://github.com/GSA-TTS/cdc-places-mcp-server.git "$PROJECT"
git -C "$PROJECT" checkout -q --detach 047efc1c7b2514b56045a6e056d69cc5d55d14b8
python3.12 -m venv "$WORK/venv"
. "$WORK/venv/bin/activate"
python -m pip install fastmcp==3.4.4 httpx==0.28.1 pandas==3.0.5 requests==2.34.2 pytest==9.1.1 pytest-asyncio==1.4.0
export PYTHONPATH="$PROJECT/src" FASTMCP_CHECK_FOR_UPDATES=off
python obtain.py --cache "$WORK/cdc" --out "$WORK/fresh"
python run.py --cache "$WORK/cdc" --project "$PROJECT" --out "$WORK/before"
python jurisdictions.py --cache "$WORK/cdc" --project "$PROJECT" --out "$WORK/pooled.csv"
python live.py --project "$PROJECT" --groups "$WORK/before/groups_centi_pp.csv" > "$WORK/direct_before.json"
(cd "$PROJECT" && python -m pytest -q tests)
git -C "$PROJECT" apply --check "$AUDIT/county_fips.patch"
git -C "$PROJECT" apply "$AUDIT/county_fips.patch"
git -C "$PROJECT" apply --check "$AUDIT/median.patch"
git -C "$PROJECT" apply "$AUDIT/median.patch"
(cd "$PROJECT" && python -m pytest -q tests)
python run.py --cache "$WORK/cdc" --project "$PROJECT" --out "$WORK/after" --patched
python jurisdictions.py --cache "$WORK/cdc" --project "$PROJECT" --out "$WORK/disambiguated.csv" --patched
python reference.py --cache "$WORK/cdc" --before "$WORK/before" --after "$WORK/after" --out "$WORK/check"
python live.py --project "$PROJECT" --groups "$WORK/before/groups_centi_pp.csv" --patched > "$WORK/direct_after.json"
diff results/overall_before.csv "$WORK/before/overall.csv"
diff results/overall_after.csv "$WORK/after/overall.csv"
diff results/disambiguated.csv "$WORK/disambiguated.csv"
diff results/pooled.csv "$WORK/pooled.csv"
for k in gaps by_name_2025 sql; do diff "results/$k.csv" "$WORK/check/$k.csv"; done
```

The two patches work separately on the pinned checkout. Apply the county-code patch first when combining them. Tests passed on the original checkout (46), with the geographic patch alone (59), with the median patch alone (55), and together (68). The five stored post-fix integration responses used the median change alone. Adding the geographic change also adds the county code to the response. Compare statistics and geographic level, allowing for retrieval dates.

## What is checked

- The [source register](sources.csv) records exact URLs, data hashes and schema hashes for 18 release and geography combinations. Downloads retain only the required columns in local scratch. All releases map to survey year equal to release year minus two for this measure. National rows with state US are excluded. Numeric values contribute to a summary. A single blank value for Loving County, Texas, was omitted from the 2025 county summary. ACCESS2 coverage varies by year. The 2021 files lack New Jersey, 2023 lacks Florida, and 2025 lacks Kentucky and Pennsylvania.
- The national check calls the pinned helper directly, once per group. It does not assume that every name is reachable through the front end. In particular, four short names contain an apostrophe. Public endpoints, schemas, and service behavior can drift. The full script stops on changed data file hashes. Inspect the new source register before comparing a different snapshot.
- The registered callback replay supplies the relevant archived public fields at the network boundary and checks the requested endpoint and selection. There are 12 calls before and 36 after to check all paired names. Direct FastMCP examples use the real public endpoints without substitution.
- The SQL reference ranks published integer tenths with two window functions and selects the two middle order statistics. This is a second computation on the same estimates. Both implementations were AI-assisted. There has been no outside verification.
- In the tables, `valid` counts numeric source values, `pooled` counts groups with more than one county code, and `different` counts returned medians unequal to the conventional midpoint. The `examples` and `gaps` files use integer hundredths of a percentage point for order statistics and magnitudes. The 2025 name roster uses percentage units. Preserve leading zeros in all geographic codes.
