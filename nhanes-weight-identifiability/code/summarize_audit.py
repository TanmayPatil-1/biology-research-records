#!/usr/bin/env python3
"""Recompute headline categories from results/audit.csv."""
import csv, collections, pathlib, json
root=pathlib.Path(__file__).parent.parent
rows=list(csv.DictReader(open(root/"results/audit.csv")))
elig=[r for r in rows if r["verdict"] not in ("ineligible","missing_fulltext")]
def cat(v):
    if v in ("correct_explicit","correct_implicit"): return "identifiably_correct"
    if v in ("generic","generic_unidentifiable","weighted_only_unidentifiable"): return "generic_weighted_only"
    if v.startswith("explicitly_unweighted"): return "explicitly_unweighted"
    return v
c=collections.Counter(cat(r["verdict"]) for r in elig)
out={"eligible":len(elig),"counts":dict(sorted(c.items())),"percent":{k:round(100*v/len(elig),1) for k,v in sorted(c.items())}}
print(json.dumps(out,indent=2))
(root/"results/summary.json").write_text(json.dumps(out,indent=2)+"\n")
