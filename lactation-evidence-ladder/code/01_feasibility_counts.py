#!/usr/bin/env python3
"""Re-run frozen openFDA feasibility count queries; compare to committed
results/feasibility_counts.json. Snapshot drift = warning, not failure.
Exit 0 feasibility reproduced (drift ok), 1 hard failure.
Gated dedupe/handval stages are NOT run here (placeholders); reproduce.sh
reports PARTIAL (exit 3) until those gates clear. Stdlib only."""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error

BASE = "https://api.fda.gov/drug/label.json"
RX = 'openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
QUERIES = {
    "rx_labels_harmonized": RX,
    "rx_use_in_specific_populations_exists":
        f"_exists_:use_in_specific_populations AND {RX}",
    "rx_lactation_mention_uisp":
        f'use_in_specific_populations:"lactation" AND {RX}',
    "rx_lactation_mention_uisp_no_data_and_human_milk":
        f'use_in_specific_populations:"no data" AND '
        f'use_in_specific_populations:"human milk" AND {RX}',
    "rx_nursing_mothers_exists": f"_exists_:nursing_mothers AND {RX}",
    "rx_nursing_mothers_no_data_or_not_known_or_no_information":
        f'(nursing_mothers:"no data" OR nursing_mothers:"not known" OR '
        f'nursing_mothers:"no information") AND {RX}',
    "rx_nursing_mothers_no_data_on_the_presence":
        f'nursing_mothers:"no data on the presence" AND {RX}',
    "rx_uisp_no_data_on_the_presence":
        f'use_in_specific_populations:"no data on the presence" AND {RX}',
}
# Revised>=2024 rows need effective_time range; included as separate keys.
QUERIES["rx_revised_ge_2024"] = f"effective_time:[20240101 TO 20261231] AND {RX}"
QUERIES["rx_revised_ge_2024_lactation_mention"] = (
    f'effective_time:[20240101 TO 20261231] AND '
    f'use_in_specific_populations:"lactation" AND {RX}')
QUERIES["rx_revised_ge_2024_lactation_no_data_and_human_milk"] = (
    f'effective_time:[20240101 TO 20261231] AND '
    f'use_in_specific_populations:"no data" AND '
    f'use_in_specific_populations:"human milk" AND {RX}')

def total(search):
    url = BASE + "?" + urllib.parse.urlencode({"search": search, "limit": 1})
    req = urllib.request.Request(url, headers={"User-Agent": "openbiology-reproduce/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:  # openFDA: zero matches
            return 0, None
        raise
    return d["meta"]["results"]["total"], d["meta"].get("last_updated")

def main():
    pkg = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    frozen = json.load(open(os.path.join(pkg, "results", "feasibility_counts.json")))
    scratch = os.environ.get("OPENBIOLOGY_SCRATCH", "/tmp")
    os.makedirs(scratch, exist_ok=True)
    fresh, snap = {}, None
    for k, q in QUERIES.items():
        fresh[k], snap = total(q)
        time.sleep(0.7)  # polite rate
    out = os.path.join(scratch, "lactation_feasibility_fresh.json")
    json.dump({"snapshot_last_updated": snap, "counts": fresh},
              open(out, "w"), indent=1)
    print(f"fresh counts -> {out} (snapshot last_updated={snap}; "
          f"frozen={frozen['snapshot_last_updated']})")
    drift = 0
    for k, v in fresh.items():
        f = frozen["counts"].get(k)
        if f is not None and f != v:
            drift += 1
            print(f"  DRIFT {k}: frozen {f} -> fresh {v} "
                  f"(expected as snapshot moves; warning only)")
    print(f"feasibility queries reproduced; {drift} drifted vs frozen snapshot")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # network/API/parse = hard failure
        print(f"HARD FAILURE: {e}", file=sys.stderr)
        sys.exit(1)
