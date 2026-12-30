#!/usr/bin/env python3
"""HCTZ NMSC label census replication+deepening. Public openFDA only. Aggregates out.
Frames: generic_name HYDROCHLOROTHIAZIDE, effective 2024-2026; original vs all packager.
NMSC coding: whole-label + per-section phrase search, multiple variants (relocation rescue).
"""
import urllib.request, urllib.parse, json, re, time, collections, csv, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_reproduced")
os.makedirs(OUT, exist_ok=True)

def fetch(search, limit=100):
    docs, skip = [], 0
    while True:
        url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode(
            {"search": search, "limit": limit, "skip": skip})
        with urllib.request.urlopen(url, timeout=60) as r:
            d = json.load(r)
        docs += d["results"]
        total = d["meta"]["results"]["total"]
        skip += len(d["results"])
        if skip >= total:
            return docs, total
        time.sleep(0.3)

def text_of(v):
    if v is None: return ""
    if isinstance(v, list): return " ".join(text_of(x) for x in v)
    return str(v)

# NMSC phrase variants — broad rescue set
PATTERNS = {
    "nonmelanoma": r"non[\s\-]?melanoma",
    "nmsc_abbrev": r"\bNMSC\b",
    "skin_cancer": r"skin cancer",
    "basal_cell": r"basal cell",
    "squamous_cell_skin": r"squamous cell carcinoma of the skin|squamous cell skin",
    "photosensitivity": r"photosensitiv",
    "sun_protection_counsel": r"sun protection|protect.*skin from.*sun|sunscreen",
    "skin_screening": r"skin (cancer )?screening",
}
RX = {k: re.compile(v, re.I) for k, v in PATTERNS.items()}
NMSC_KEYS = ["nonmelanoma", "nmsc_abbrev", "skin_cancer", "basal_cell", "squamous_cell_skin"]

SECTION_FIELDS = ["boxed_warning","warnings","warnings_and_cautions","precautions",
    "adverse_reactions","patient_counseling_information","information_for_patients",
    "patient_information","medication_guide","instructions_for_use",
    "clinical_pharmacology","indications_and_usage","description","contraindications",
    "drug_interactions","use_in_specific_populations","overdosage","how_supplied",
    "dosage_and_administration","recent_major_changes","clinical_studies",
    "nonclinical_toxicology","pharmacodynamics","pharmacokinetics","microbiology"]

def code(doc):
    whole = " ".join(text_of(doc.get(f)) for f in SECTION_FIELDS)
    # also any other string fields (catch-all relocation)
    extra = " ".join(text_of(v) for k, v in doc.items()
                     if k not in SECTION_FIELDS and k not in ("openfda",) and isinstance(v, (str, list)))
    hits = {k: bool(rx.search(whole)) for k, rx in RX.items()}
    hits_extra = {k: bool(rx.search(extra)) for k, rx in RX.items()}
    sec_hits = {}
    for f in SECTION_FIELDS:
        t = text_of(doc.get(f))
        if t and any(RX[k].search(t) for k in NMSC_KEYS):
            sec_hits[f] = [k for k in NMSC_KEYS if RX[k].search(t)]
    return {
        "nmsc_whole": any(hits[k] for k in NMSC_KEYS),
        "nmsc_extra_fields": any(hits_extra[k] for k in NMSC_KEYS),
        "hits": hits, "sections_with_nmsc": sec_hits,
        "whole_len": len(whole),
    }

def meta(doc):
    o = doc.get("openfda", {})
    g = lambda k: (o.get(k) or [None])[0]
    return {
        "set_id": doc.get("set_id"), "id": doc.get("id"),
        "effective_time": doc.get("effective_time"), "version": doc.get("version"),
        "generic_name": g("generic_name"), "brand_name": g("brand_name"),
        "manufacturer_name": g("manufacturer_name"), "labeler_name": g("labeler_name"),
        "product_type": g("product_type"), "route": g("route"),
        "is_original_packager": g("is_original_packager"),
        "application_number": g("application_number"),
        "product_ndc": o.get("product_ndc") or [],
        "substance_name": o.get("substance_name") or [],
        "dosage_form": g("dosage_form"),
    }

def combo_key(m):
    gn = (m["generic_name"] or "").upper()
    parts = sorted(p.strip() for p in re.split(r"\s+AND\s+|,", gn) if p.strip())
    return " + ".join(parts)

frames = {}
for name, search in [
    ("orig_generic", 'openfda.generic_name:"HYDROCHLOROTHIAZIDE" AND openfda.is_original_packager:true AND effective_time:[20240101 TO 20261231]'),
    ("all_generic", 'openfda.generic_name:"HYDROCHLOROTHIAZIDE" AND effective_time:[20240101 TO 20261231]'),
    ("orig_substance", 'openfda.substance_name:"HYDROCHLOROTHIAZIDE" AND openfda.is_original_packager:true AND effective_time:[20240101 TO 20261231]'),
    ("orig_generic_alltime", 'openfda.generic_name:"HYDROCHLOROTHIAZIDE" AND openfda.is_original_packager:true'),
]:
    docs, total = fetch(search)
    frames[name] = docs
    print(name, "total", total, "fetched", len(docs))

summary = {}
rows_all = []
for name, docs in frames.items():
    rows = []
    for d in docs:
        m, c = meta(d), code(d)
        rows.append({**m, **{k: c[k] for k in ("nmsc_whole","nmsc_extra_fields","whole_len")},
                     "hits": c["hits"], "sections": c["sections_with_nmsc"],
                     "combo": combo_key(m), "frame": name})
    rows_all += rows
    n = len(rows); pres = sum(r["nmsc_whole"] for r in rows)
    summary[name] = {"N": n, "nmsc_present": pres, "nmsc_absent": n - pres,
        "product_types": dict(collections.Counter(r["product_type"] for r in rows)),
        "routes": dict(collections.Counter(r["route"] for r in rows)),
        "eff_years": dict(sorted(collections.Counter((r["effective_time"] or "")[:4] for r in rows).items())),
        "unique_set_ids": len({r["set_id"] for r in rows}),
        "unique_labelers": len({r["labeler_name"] for r in rows}),
        "unique_combos": len({r["combo"] for r in rows})}
    print(name, summary[name])

# Detail on primary frame
prim = [r for r in rows_all if r["frame"] == "orig_generic"]
absent = [r for r in prim if not r["nmsc_whole"]]
present = [r for r in prim if r["nmsc_whole"]]
print("\n=== PRIMARY absent", len(absent), "/", len(prim))
for r in absent:
    print(r["combo"], "|", r["labeler_name"], "| eff", r["effective_time"], "| set", r["set_id"],
          "| hits", {k: v for k, v in r["hits"].items() if v}, "| extra_nmsc", r["nmsc_extra_fields"],
          "| ndc", r["product_ndc"][:3], "| app", r["application_number"], "| brand", r["brand_name"])
print("\n=== combo table (primary)")
by_combo = collections.defaultdict(lambda: [0, 0])
for r in prim:
    by_combo[r["combo"]][0] += 1
    by_combo[r["combo"]][1] += (not r["nmsc_whole"])
for k, (n, a) in sorted(by_combo.items(), key=lambda x: -x[1][0]):
    print(f"{a}/{n} absent  {k}")
print("\n=== section location among present (primary)")
sec = collections.Counter()
for r in present:
    for f in r["sections"]: sec[f] += 1
print(dict(sec), "present N=", len(present))
print("present with NMSC only outside warnings/warnings_and_cautions/precautions/adverse:",
      sum(1 for r in present if not (set(r["sections"]) & {"warnings","warnings_and_cautions","precautions","adverse_reactions"})))
print("\n=== phrase variants (primary)")
for k in PATTERNS:
    print(k, sum(r["hits"][k] for r in prim), "/", len(prim),
          " absent-subset:", sum(r["hits"][k] for r in absent), "/", len(absent))
print("\n=== labeler table absent (primary)")
print(collections.Counter(r["labeler_name"] for r in absent))
print("eff years absent:", collections.Counter((r["effective_time"] or "")[:4] for r in absent))
print("eff years present:", collections.Counter((r["effective_time"] or "")[:4] for r in present))
print("product_type primary:", collections.Counter(r["product_type"] for r in prim))

# substance-frame extra doc
prim_sets = {r["set_id"] for r in prim}
for r in rows_all:
    if r["frame"] == "orig_substance" and r["set_id"] not in prim_sets:
        print("\nSUBSTANCE-ONLY doc:", r["generic_name"], r["brand_name"], r["labeler_name"],
              "nmsc", r["nmsc_whole"], "eff", r["effective_time"], "substances", r["substance_name"])

# all-packager absent breakdown
allr = [r for r in rows_all if r["frame"] == "all_generic"]
nonorig = [r for r in allr if str(r["is_original_packager"]).lower() != "true"]
print("\nall-packager N", len(allr), "absent", sum(not r["nmsc_whole"] for r in allr),
      "| non-original N", len(nonorig), "absent", sum(not r["nmsc_whole"] for r in nonorig))

# dedup analyses (primary): by combo, by combo+labeler, by application_number, template text hash proxy
print("\ndedup primary: combos", len(by_combo),
      "combos with any absent", sum(1 for n, a in by_combo.values() if a),
      "combos fully absent", sum(1 for n, a in by_combo.values() if a == n))
cl = collections.defaultdict(lambda: [0, 0])
for r in prim:
    cl[(r["combo"], r["labeler_name"])][0] += 1
    cl[(r["combo"], r["labeler_name"])][1] += (not r["nmsc_whole"])
print("combo x labeler cells", len(cl), "cells any-absent", sum(1 for n, a in cl.values() if a),
      "cells fully absent", sum(1 for n, a in cl.values() if a == n))
apps = collections.defaultdict(lambda: [0, 0])
for r in prim:
    apps[r["application_number"]][0] += 1
    apps[r["application_number"]][1] += (not r["nmsc_whole"])
print("application numbers", len(apps), "apps any-absent", sum(1 for n, a in apps.values() if a))

with open(os.path.join(OUT, "summary.json"), "w") as f:
    json.dump(summary, f, indent=1)
with open(os.path.join(OUT, "primary_rows.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["set_id","effective_time","combo","brand_name","labeler_name","product_type",
                "route","application_number","nmsc_present","sections_with_nmsc","product_ndc"])
    for r in sorted(prim, key=lambda x: (x["nmsc_whole"], x["combo"])):
        w.writerow([r["set_id"], r["effective_time"], r["combo"], r["brand_name"], r["labeler_name"],
                    r["product_type"], r["route"], r["application_number"], int(r["nmsc_whole"]),
                    ";".join(sorted(r["sections"])), ";".join(r["product_ndc"][:5])])
with open(os.path.join(OUT, "all_rows.json"), "w") as f:
    json.dump([{k: v for k, v in r.items()} for r in rows_all], f)
print("\nwrote results/")
