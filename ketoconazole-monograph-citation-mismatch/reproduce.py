"""Aggregates-only reproduction: ketoconazole OTC monograph citation mismatch.

Preliminary record, snapshot 2026-12-30 (openFDA vintage 2026-12-29).
Pulls public openFDA label documents, prints aggregate counts only,
stores nothing, prints no product/brand/labeler names. Ends with
PASS (exact match to snapshot, exit 0) or DRIFT (exit 1).
Python 3 standard library only; no key needed:  python3 reproduce.py
"""
import urllib.request, urllib.parse, json, re, itertools, statistics, collections, sys

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "openbiology-reproduce/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def total(q):
    u = "https://api.fda.gov/drug/label.json?limit=1&search=" + urllib.parse.quote(q)
    try:
        d = get(u)
        return d["meta"]["results"]["total"], d["meta"].get("last_updated")
    except Exception:
        return 0, None

S = 'openfda.substance_name:"KETOCONAZOLE"'
OTC = S + ' AND openfda.product_type:"HUMAN OTC DRUG"'
EFF = "effective_time:[20240101 TO 20261231]"

denom, vintage = total(OTC + " AND " + EFF)
all_years, _ = total(OTC)
pre2024, _ = total(OTC + " AND effective_time:[20000101 TO 20231231]")

u = "https://api.fda.gov/drug/label.json?limit=100&search=" + urllib.parse.quote(OTC + " AND " + EFF)
docs = get(u)["results"]

def cit(d):
    return (d["openfda"].get("application_number") or ["NONE"])[0]

counts = dict(collections.Counter(cit(d) for d in docs))
mono = [d for d in docs if cit(d) in ("M005", "M032", "505G(a)(3)")]
nda = [d for d in docs if cit(d) == "NDA020310"]
mono_labelers = len(set(d["openfda"]["manufacturer_name"][0] for d in mono))
all_labelers = len(set(d["openfda"]["manufacturer_name"][0] for d in docs))
original = sum(d["openfda"].get("is_original_packager") == [True] for d in mono)
lab = collections.defaultdict(set)
for d in docs:
    lab[d["openfda"]["manufacturer_name"][0]].add(cit(d))
spanning = sum(1 for v in lab.values()
               if v & {"M005", "M032", "505G(a)(3)"} and v & {"NDA020310"})
floors = {}
for floor in ("20250101", "20260101", "20260701", "20261001"):
    sub = [d for d in docs if d["effective_time"] >= floor]
    floors[floor] = (sum(d in mono for d in sub), len(sub))

FIELDS = ["purpose", "indications_and_usage", "warnings", "active_ingredient",
          "inactive_ingredient", "dosage_and_administration", "do_not_use",
          "ask_doctor", "stop_use", "when_using"]

def words(d):
    t = " ".join(" ".join(d.get(f, [])) for f in FIELDS)
    return set(re.findall(r"[a-z0-9%]+", t.lower()))

for d in docs:
    d["_words"] = words(d)

def jac(a, b):
    union = a["_words"] | b["_words"]
    return len(a["_words"] & b["_words"]) / len(union) if union else 0

def pair_stats(pairs):
    v = [jac(a, b) for a, b in pairs]
    return len(v), round(statistics.median(v), 3), sum(x >= 0.9 for x in v)

mono_mono = pair_stats(list(itertools.combinations(mono, 2)))
mono_nda = pair_stats([(a, b) for a in mono for b in nda])
nda_nda = pair_stats(list(itertools.combinations(nda, 2)))

parent = list(range(len(docs)))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
for i, j in itertools.combinations(range(len(docs)), 2):
    if jac(docs[i], docs[j]) >= 0.9:
        parent[find(i)] = find(j)
groups = collections.defaultdict(list)
for i in range(len(docs)):
    groups[find(i)].append(docs[i])
clusters = list(groups.values())
mono_clusters = sum(1 for g in clusters if any(d in mono for d in g))

# (label, observed, snapshot 2026-12-30)
checks = [
    ("openFDA vintage", vintage, "2026-12-29"),
    ("OTC documents effective 2024-2026", denom, 25),
    ("OTC documents all years", all_years, 25),
    ("OTC documents effective <=2023", pre2024, 0),
    ("cite M005 documents", counts.get("M005", 0), 8),
    ("cite M032 documents", counts.get("M032", 0), 8),
    ("cite 505G(a)(3) documents", counts.get("505G(a)(3)", 0), 3),
    ("mono/505G-cited documents", len(mono), 19),
    ("cite NDA020310 documents", counts.get("NDA020310", 0), 5),
    ("no-application documents", counts.get("NONE", 0), 1),
    ("mono-cited labelers", mono_labelers, 12),
    ("all labelers", all_labelers, 13),
    ("mono original-packager", (original, len(mono)), (19, 19)),
    ("labelers spanning mono and NDA arms", spanning, 0),
    ("floor >=2025-01-01 mono/total documents", floors["20250101"], (19, 25)),
    ("floor >=2026-01-01 mono/total documents", floors["20260101"], (17, 23)),
    ("floor >=2026-07-01 mono/total documents", floors["20260701"], (15, 20)),
    ("floor >=2026-10-01 mono/total documents", floors["20261001"], (6, 10)),
    ("mono-mono pairs/median Jaccard/pairs>=0.9", mono_mono, (171, 0.28, 4)),
    ("mono-NDA pairs/median Jaccard/pairs>=0.9", mono_nda, (95, 0.408, 0)),
    ("NDA-NDA pairs/median Jaccard/pairs>=0.9", nda_nda, (10, 0.966, 10)),
    ("text clusters >=0.9 total", len(clusters), 18),
    ("text clusters containing mono-cited", mono_clusters, 16),
]

ok = True
for label, observed, snapshot in checks:
    match = observed == snapshot
    ok = ok and match
    print(f"{'ok  ' if match else 'DIFF'} {label}: {observed} (snapshot {snapshot})")

# Manual dated checks, not recomputed here (see aggregates.csv):
# M005/M032 final-order PDFs full-text search for 'ketoconazole' = 0 hits
# each; DailyMed SPL XML cited basis confirmed 19/19 mono-cited documents;
# NDC Directory join 25/25, expiration 2027-12-31, no marketing end;
# enforcement records on this pattern 0/10. All checked 2026-12-30.

print("PASS" if ok else "DRIFT")
sys.exit(0 if ok else 1)
