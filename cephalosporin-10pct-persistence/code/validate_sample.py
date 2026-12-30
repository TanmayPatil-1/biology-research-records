#!/usr/bin/env python3
"""Print hand-validation snippets from classified scratch (not committed).
Selection per PRESTATE: all numeric_other + no_mention, all numeric_10 hits
in ingredients with <50% hit rate, random sample (seed 20261230) of 30
numeric_10 docs from high-prevalence ingredients, plus 15 warning_no_number.
"""
import json, os, random
from collections import Counter, defaultdict

RAW = os.environ.get("CEPH_RAW", "/tmp/ceph-census")
d = json.load(open(os.path.join(RAW, "classified.json")))
rows = [r for r in d["rows"] if not r["stub"]]
by_ing = defaultdict(list)
for r in rows:
    by_ing[r["ingredients"][0]].append(r)
rate = {i: sum(r["category"] == "numeric_10" for r in v) / len(v) for i, v in by_ing.items()}

sel = []
sel += [r for r in rows if r["category"] in ("numeric_other", "no_mention")]
sel += [r for r in rows if r["category"] == "numeric_10" and rate[r["ingredients"][0]] < 0.5]
rng = random.Random(20261230)
hi = [r for r in rows if r["category"] == "numeric_10" and rate[r["ingredients"][0]] >= 0.5]
sel += rng.sample(hi, min(30, len(hi)))
warn = [r for r in rows if r["category"] == "warning_no_number"]
sel += rng.sample(warn, min(15, len(warn)))
seen = set()
for r in sel:
    if r["id"] in seen:
        continue
    seen.add(r["id"])
    print(f"\n=== {r['ingredients']} | {r['generic_name']} | {r['brand_name']} | "
          f"{r['manufacturer']} | orig={r['original_packager']} | {r['category']} "
          f"| eff {r['effective_time']} | chars {r['text_chars']}")
    for h in r["hits10"] + r["hits_other"]:
        print("  HIT:", h["match"], "|", h["snippet"][:340])
print("\nvalidated docs:", len(seen), Counter(r["category"] for r in rows if r["id"] in seen))
