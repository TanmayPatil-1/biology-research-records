#!/usr/bin/env python3
"""Independent rerun: benzodiazepine 2020 boxed-warning harmonization.
Frame (reconstructed, stated explicitly): openFDA drug/label, current snapshot
downloaded fresh; openfda.generic_name exact-phrase for 11 core generics +
midazolam/remimazolam as excluded strata; product_type=HUMAN PRESCRIPTION DRUG;
NO effective_time filter (all dates; hunt residue eff 2022-2026 subset implies
no 2024-2026 frame). One record per SPL set_id as returned by openFDA.
Tier: harmonized2020 if boxed_warning contains 'physical dependence' or
'abuse, misuse'; boxed_no_dependence if boxed present without those;
no_boxed if boxed_warning absent/empty.
DailyMed validation: SPL XML (services/v2/spls/{setid}.xml), boxed section
LOINC 34066-1 extracted, same tier rule; dependence-elsewhere = 'dependence'
in full text outside boxed section.
NDC join: openFDA drug/ndc by product_ndc for residue docs.
Aggregates only written; raw downloads held in memory only, never retained.
"""
import urllib.request, urllib.parse, json, csv, re, os, collections, xml.etree.ElementTree as ET, time

OUT = os.path.dirname(os.path.abspath(__file__))
CACHE = None  # in-memory only: label payloads are large, no raw dumps retained
CORE = ["alprazolam","chlordiazepoxide hydrochloride","clonazepam","clorazepate dipotassium",
        "diazepam","estazolam","flurazepam hydrochloride","lorazepam","oxazepam","temazepam","triazolam"]
EXCLUDED = ["midazolam","remimazolam"]

def fetch(url, cache_name=None):
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 research-rerun"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: return r.read()
        except Exception as e:
            if attempt == 2: raise
            time.sleep(3)

def openfda(endpoint, search, limit=1000):
    url = f"https://api.fda.gov/drug/{endpoint}.json?" + urllib.parse.urlencode({"search":search,"limit":limit})
    return json.loads(fetch(url, re.sub(r'[^A-Za-z0-9]+','_',endpoint+search)[:120]+".json"))

def tier(boxed_text):
    t = (boxed_text or "").lower()
    if not t.strip(): return "no_boxed"
    if "physical dependence" in t or "abuse, misuse" in t: return "harmonized2020"
    return "boxed_no_dependence"

records = []
for g in CORE + EXCLUDED:
    d = openfda("label", f'openfda.generic_name:"{g}" AND openfda.product_type:"HUMAN PRESCRIPTION DRUG"')
    assert d["meta"]["results"]["total"] == len(d["results"]), (g, d["meta"]["results"])
    for r in d["results"]:
        o = r.get("openfda", {})
        boxed = " ".join(r.get("boxed_warning") or [])
        elsewhere_fields = ["warnings","warnings_and_cautions","precautions","drug_abuse_and_dependence","general_precautions"]
        elsewhere = " ".join(" ".join(r.get(f) or []) for f in elsewhere_fields).lower()
        records.append(dict(
            generic_query=g, core=g in CORE, set_id=r.get("set_id"),
            effective_time=r.get("effective_time",""),
            manufacturer=(o.get("manufacturer_name") or [""])[0],
            generic_name=(o.get("generic_name") or [""])[0],
            route=tuple(sorted(o.get("route") or [])),
            original=bool((o.get("is_original_packager") or [False])[0]),
            product_ndc=o.get("product_ndc") or [], package_ndc=o.get("package_ndc") or [],
            tier=tier(boxed), boxed_opioid="opioid" in boxed.lower(),
            dependence_elsewhere=("dependence" in elsewhere),
            content_bearing=bool(r.get("indications_and_usage")) and bool(r.get("warnings") or r.get("warnings_and_cautions")) and bool(r.get("contraindications")),
        ))
    print(g, len(d["results"]))

core = [r for r in records if r["core"]]
residue = [r for r in core if r["tier"] != "harmonized2020"]
orig = [r for r in core if r["original"]]; repack = [r for r in core if not r["original"]]
def tiers(rs): return dict(collections.Counter(r["tier"] for r in rs))

agg = {"frame": "openFDA drug/label fresh download; generic_name exact phrase; HUMAN PRESCRIPTION DRUG; no effective_time filter",
       "core_n": len(core), "core_tiers": tiers(core),
       "original_n": len(orig), "original_tiers": tiers(orig),
       "repackager_n": len(repack), "repackager_tiers": tiers(repack),
       "per_generic": {}, "excluded_strata": {}}
for g in CORE:
    rs = [r for r in core if r["generic_query"]==g]
    agg["per_generic"][g] = {"n":len(rs),"tiers":tiers(rs),
        "orig_n":sum(r["original"] for r in rs),
        "orig_tiers":tiers([r for r in rs if r["original"]]),
        "residue_routes":dict(collections.Counter(str(r["route"]) for r in rs if r["tier"]!="harmonized2020"))}
for g in EXCLUDED:
    rs = [r for r in records if r["generic_query"]==g]
    agg["excluded_strata"][g] = {"n":len(rs),"tiers":tiers(rs),
        "orig_n":sum(r["original"] for r in rs),"orig_tiers":tiers([r for r in rs if r["original"]])}

# residue descriptors
agg["residue"] = {
  "n": len(residue),
  "boxed_opioid_among_boxed_no_dependence": sum(r["boxed_opioid"] for r in residue if r["tier"]=="boxed_no_dependence"),
  "content_bearing": sum(r["content_bearing"] for r in residue),
  "dependence_elsewhere_openfda_fields": sum(r["dependence_elsewhere"] for r in residue),
  "product_and_package_ndc_listed": sum(bool(r["product_ndc"]) and bool(r["package_ndc"]) for r in residue),
  "effective_year_counts": dict(sorted(collections.Counter(r["effective_time"][:4] for r in residue).items())),
  "harmonized_effective_year_counts": dict(sorted(collections.Counter(r["effective_time"][:4] for r in core if r["tier"]=="harmonized2020").items())),
  "manufacturer_counts_top10": collections.Counter(r["manufacturer"] for r in residue).most_common(10),
  "original_residue_detail": [ {k:r[k] for k in ("generic_query","generic_name","manufacturer","effective_time","tier","set_id")} for r in residue if r["original"]],
}
# NuCare variants merged
def norm_mfr(m): return "NuCare (merged variants)" if "nucare" in m.lower().replace(" ","") else m
mc = collections.Counter(norm_mfr(r["manufacturer"]) for r in residue)
agg["residue"]["manufacturer_counts_nucare_merged_top10"] = mc.most_common(10)
agg["residue"]["top4_repackagers_nucare_merged"] = sum(n for _,n in mc.most_common(4))

# --- NDC Directory join for residue (doc-level, by product_ndc) ---
ndc_rows = []
for r in residue:
    found = []
    for pndc in r["product_ndc"]:
        try:
            d = openfda("ndc", f'product_ndc:"{pndc}"', limit=10)
            found += d.get("results", [])
        except Exception:
            pass
    ndc_rows.append((r, found))
agg["ndc_join_residue"] = {
  "docs_with_ndc_directory_record": sum(bool(f) for _,f in ndc_rows),
  "docs_finished_true": sum(any(x.get("finished") for x in f) for _,f in ndc_rows),
  "marketing_category_counts": dict(collections.Counter(x.get("marketing_category","?") for _,f in ndc_rows for x in f)),
  "listing_expiration_year_counts": dict(sorted(collections.Counter((x.get("listing_expiration_date") or "?")[:4] for _,f in ndc_rows for x in f).items())),
  "marketing_start_year_min_max": [min((x.get("marketing_start_date") or "9999")[:4] for _,f in ndc_rows for x in f),
                                   max((x.get("marketing_start_date") or "0000")[:4] for _,f in ndc_rows for x in f)],
  "note": "NDC Directory listing (finished, unexpired listing) is a marketed proxy only; listed != dispensing/sales volume. Records per doc may exceed 1 if multiple product_ndcs.",
}

# --- DailyMed full-text validation: all original-packager residue + systematic sample to >=36 ---
res_sorted = sorted(residue, key=lambda r: r["set_id"])
orig_res = [r for r in res_sorted if r["original"]]
others = [r for r in res_sorted if not r["original"]]
step = max(1, len(others)//31)
sample = orig_res + others[::step][:31]
NS = {"hl7":"urn:hl7-org:v3"}
def dailymed_tier(set_id):
    url = f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{set_id}.xml"
    data = fetch(url, f"dailymed_{set_id}.xml")
    root = ET.fromstring(data)
    boxed_texts, all_text = [], []
    for sec in root.iter("{urn:hl7-org:v3}section"):
        code = sec.find("hl7:code", NS)
        txt = " ".join("".join(sec.itertext()).split())
        all_text.append(txt)
        if code is not None and code.get("code") == "34066-1":
            boxed_texts.append(txt)
    boxed = " ".join(boxed_texts)
    # dependence outside boxed: full text minus boxed sections (approx by section list)
    nonboxed = " ".join(t for t in all_text if t not in boxed_texts)
    return tier(boxed), ("dependence" in nonboxed.lower()), bool(boxed_texts)

val = []
for r in sample:
    try:
        dt, dep_else, has_boxed_sec = dailymed_tier(r["set_id"])
        val.append(dict(set_id=r["set_id"], generic=r["generic_query"], manufacturer=r["manufacturer"],
                        original=r["original"], openfda_tier=r["tier"], dailymed_tier=dt,
                        agree=dt==r["tier"], dailymed_dependence_outside_boxed=dep_else,
                        dailymed_has_boxed_section=has_boxed_sec))
    except Exception as e:
        val.append(dict(set_id=r["set_id"], generic=r["generic_query"], error=str(e)))
agg["dailymed_validation"] = {
  "sample_n": len(val), "errors": sum("error" in v for v in val),
  "tier_agree": sum(v.get("agree",False) for v in val),
  "original_packager_in_sample": sum(v.get("original",False) for v in val),
  "dependence_outside_boxed_in_sample": sum(v.get("dailymed_dependence_outside_boxed",False) for v in val),
  "rows": val,
}

json.dump(agg, open(os.path.join(OUT,"aggregates.json"),"w"), indent=1)
with open(os.path.join(OUT,"aggregates.csv"),"w",newline="") as f:
    w = csv.writer(f); w.writerow(["generic","n","harmonized2020","boxed_no_dependence","no_boxed","orig_n","orig_harmonized","orig_residue"])
    for g in CORE+EXCLUDED:
        src = agg["per_generic"].get(g) or agg["excluded_strata"][g]
        t, ot = src["tiers"], src["orig_tiers"]
        w.writerow([g,src["n"],t.get("harmonized2020",0),t.get("boxed_no_dependence",0),t.get("no_boxed",0),
                    src["orig_n"],ot.get("harmonized2020",0),src["orig_n"]-ot.get("harmonized2020",0)])
print(json.dumps({k:agg[k] for k in ("core_n","core_tiers","original_n","original_tiers","repackager_n","repackager_tiers")}, indent=1))
print("residue", {k:v for k,v in agg["residue"].items() if k!="original_residue_detail"})
print("orig residue", agg["residue"]["original_residue_detail"])
print("ndc", agg["ndc_join_residue"])
print("dailymed", {k:v for k,v in agg["dailymed_validation"].items() if k!="rows"})
print("disagreements", [v for v in val if not v.get("agree")])
