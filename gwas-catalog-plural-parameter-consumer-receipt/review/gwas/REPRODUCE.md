# Reproduce the query comparison

**31 December 2026 UTC · public software and aggregate API results only**

## Quick check

Run `python verify.py` here with Python 3.11 or newer and assertions enabled. It checks the four comparisons, hashes and counts from 20 full ID-set traversals, 32 caller runs, 12 paired comparisons against the [separate implementation](../consumer_qa/check.py) and source-receipt consistency. It cannot regenerate the original response bodies from hashes.

## Code and network replay

The live replay reads EBI’s public endpoints and can take tens of minutes. Use a disposable scratch folder. The checks were run with Python 3.12.14, requests 2.34.2 and Git. No API key is required. Source responses and the upstream program are not redistributed here. Upstream and ontology data can change even if the source commit stays fixed.

```sh
set -eu
W="$(mktemp -d)"
P="$W/plugins"
DATA="$W/responses"
OUT="$W/out"
mkdir -p "$OUT"
git clone --filter=blob:none --no-checkout https://github.com/openai/plugins.git "$P"
git -C "$P" checkout e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3 -- plugins/life-science-research/skills/locus-to-gene-mapper-skill/scripts
python -m venv "$W/venv"
. "$W/venv/bin/activate"
python -m pip install requests==2.34.2
python build_patches.py --root "$P" --out "$OUT"
python test_consumer.py --root "$P"
python docs.py --out "$OUT/documentation.csv"
python collect.py --cache "$DATA" --out "$OUT"
python members.py --cache "$DATA" --out "$OUT"
python replay.py --cache "$DATA" --root "$P" --out "$OUT"
python identifier_forms.py --cache "$DATA" --out "$OUT"
python cap.py --cache "$DATA" --root "$P" --out "$OUT"
python ../consumer_qa/check.py --cache "$DATA" --results "$OUT" > "$W/selection.csv"
diff ../consumer_qa/selection.csv "$W/selection.csv"
for f in catalog_counts membership page_repeat set_comparison anchor_runs anchor_contrasts identifier_forms cap cap_order; do diff "$f.csv" "$OUT/$f.csv"; done
```

The identifier control is based on the two original OLS responses. Check whether the lookup result has changed before interpreting a drift. `collect.py`, `members.py`, `identifier_forms.py` and `replay.py` accept `--offline` to prohibit cache misses. The cap and independent checks always use cached pages. To inspect changes compare both the [URL receipts](catalog_sources.csv) and the [ID hashes](page_repeat.csv). The evidence also records [secondary traversals](membership_sources.csv), [identifier probes](identifier_sources.csv) and [anchor selections](anchor_sources.csv). Distinct page orders may yield identical full sets but different capped outputs.

## Scope and evidence

- `build_patches.py` checks the program’s SHA-256 against `9844fcad187346a045712ef2975691f20028308349c9f772b5c13065248cb543` before compiling a local test copy. The [parameter patch](wire.patch) and [resolver experiment](exact-label.patch) apply independently and in either order. All 11 added contract checks passed. The three original unit tests also passed before and after applying both proposals. They cover other behavior in the mapper.
- `members.py` compares association IDs and study accession IDs separately. Set hashes sort IDs as text, append a newline after each ID, and use SHA-256. The empty-set hash here includes one newline. No raw identifiers are distributed. All four comparisons were repeated at two page sizes for the two spellings and at the second size for omission.
- `replay.py` starts at the caller’s original entry function with name, exact ID, both or compact ID alone. It retains default seeds, per-query caps and selection behavior. It stops immediately after selection, replacing coordinate and study metadata requests with empty results. Zero selected IDs describe that intermediate state. A full run would stop on an empty list. None of the tests assessed later evidence integration.
- `cap.py` increases the overall candidate request from 1,200 to 10,000 solely to exhaust both terms under the original pagination limit. It asserts actual fetched row counts before labeling the run complete. No simulation establishes whether a caller used these settings in practice.
- The independent implementation uses only the same HTTP responses and standard-library arithmetic. It compares sorted selection, numeric precision, tie handling and cap dependence. Its word “independent” refers to code. No separate data provider or human reviewer has verified the work.
