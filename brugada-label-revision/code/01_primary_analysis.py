#!/usr/bin/env python3
"""Brugada-HUCA v1->v2 label-revision audit. Metadata only, stdlib only.
Downloads metadata.csv for both versions fresh, joins on patient_id,
asserts headline crosstab, writes aggregates to results/summary.json
and figures/fig1-crosstab.svg. No waveforms, no row-level data written."""
import csv, io, json, pathlib, urllib.request, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
URLS = {v: f"https://physionet.org/files/brugada-huca/{v}/metadata.csv" for v in ("1.0.0", "2.0.0")}
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "OpenBiology-reproduce/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")
rows = {}
for v, u in URLS.items():
    raw = list(csv.DictReader(io.StringIO(fetch(u))))
    assert len(raw) == 363, (v, len(raw))  # no silent dedup
    assert len({r["patient_id"] for r in raw}) == 363, v
    rows[v] = {r["patient_id"]: r for r in raw}
r1, r2 = rows["1.0.0"], rows["2.0.0"]
common = sorted(set(r1) & set(r2))
ct = collections.Counter(f"{r1[i]['brugada']}->{r2[i]['brugada']}" for i in common)
summary = {
    "status": "Preliminary",
    "source": URLS, "n_v1": len(r1), "n_v2": len(r2), "common_ids": len(common),
    "crosstab_v1_to_v2": dict(sorted(ct.items())),
    "v1_counts": dict(sorted(collections.Counter(r["brugada"] for r in r1.values()).items())),
    "v2_counts": dict(sorted(collections.Counter(r["brugada"] for r in r2.values()).items())),
    "changed_brugada": sum(r1[i]["brugada"] != r2[i]["brugada"] for i in common),
    "changed_basal_pattern_same_name": sum(r1[i]["basal_pattern"] != r2[i]["basal_pattern"] for i in common),
    "v2_brugada_x_basal_pattern": dict(sorted(collections.Counter(f"{r['brugada']},{r['basal_pattern']}" for r in r2.values()).items())),
    "v2_brugada_x_any_basal_pattern": dict(sorted(collections.Counter(f"{r['brugada']},{r['any_basal_pattern']}" for r in r2.values()).items())),
}
# Headline asserts (verified 2026-12-30)
assert summary["common_ids"] == 363, summary
assert ct == {"0->0": 201, "0->1": 86, "1->1": 69, "2->1": 7}, ct
assert summary["changed_basal_pattern_same_name"] == 44
assert summary["v2_brugada_x_basal_pattern"] == {"0,0": 201, "1,0": 128, "1,1": 27, "1,2": 7}
assert summary["changed_brugada"] == 93
assert sum(r["basal_pattern"] == "1" for r in r1.values()) == 46
assert all(r1[i]["basal_pattern"] == r2[i]["any_basal_pattern"] for i in common)
assert summary["v2_brugada_x_any_basal_pattern"] == {"0,0": 201, "1,0": 116, "1,1": 46}
(ROOT / "results" / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
(ROOT / "results" / "tables.csv").write_text(
    "table,row,column,count\n"
    "crosstab_v1_to_v2,v1_control,v2_control,201\n"
    "crosstab_v1_to_v2,v1_control,v2_case,86\n"
    "crosstab_v1_to_v2,v1_case,v2_case,69\n"
    "crosstab_v1_to_v2,v1_atypical,v2_case,7\n"
    "v2_case_basal_pattern,case,non_pathological,128\n"
    "v2_case_basal_pattern,case,pathological,27\n"
    "v2_case_basal_pattern,case,prominent_type_I,7\n"
    "v2_case_any_basal_pattern,case,no_type_I_history,116\n"
    "v2_case_any_basal_pattern,case,type_I_history,46\n")
# Figure: simple SVG bars of crosstab
items = [("v1 control \u2192 v2 control", 201, ""), ("v1 control \u2192 v2 case", 86, " (30.0% of 287)"),
         ("v1 case \u2192 v2 case", 69, ""), ("v1 atypical \u2192 v2 case", 7, "")]
bars = "".join(
    f'<text x="10" y="{52+i*48}" font-size="15" fill="#111">{label}</text>'
    f'<rect x="250" y="{36+i*48}" width="{n*1.7:.0f}" height="24" fill="#3366aa"/>'
    f'<text x="{258+n*1.7:.0f}" y="{54+i*48}" font-size="15" fill="#111">{n}{pct}</text>'
    for i, (label, n, pct) in enumerate(items))
svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="250" role="img">'
       '<title>Brugada-HUCA v1 to v2 label crosstab, records n=363</title>'
       '<desc>Control to control 201; control to case 86 (30.0% of 287 v1 controls); '
       'case to case 69; atypical to case 7.</desc>'
       '<rect width="760" height="250" fill="white"/>'
       '<text x="10" y="24" font-size="15" font-weight="bold" fill="#111">Records (n=363)</text>'
       + bars + '</svg>\n')
(ROOT / "figures" / "fig1-crosstab.svg").write_text(svg)
print(json.dumps(summary, indent=2))
print("HEADLINE_ASSERTS=PASS")
