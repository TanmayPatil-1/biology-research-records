#!/usr/bin/env python3
"""PLLR dedupe pull: numerator labels (openFDA label) + marketed original-packager
Rx products (openFDA NDC directory). Metadata only; raw label text not stored
except a short snippet around the phrase for spot-checking. Raw pulls
(counts.json, *.jsonl) go to scratch outside this package (never code/
or data/; not redistributed)."""
import urllib.request, urllib.parse, urllib.error, json, time, re, os, sys, tempfile

# Raw downloads/intermediates live in scratch OUTSIDE this package tree
# (never in code/ or data/): $OPENBIOLOGY_SCRATCH (or $RECORD_SCRATCH) if set,
# else a named folder in the system temp directory. reproduce.sh sets
# OPENBIOLOGY_SCRATCH to a fresh temp dir and deletes it on exit; set
# it yourself to a folder with room if your temp directory is small
# or full, and the downloaded files are then kept for reuse.
SCRATCH = (os.environ.get("OPENBIOLOGY_SCRATCH")
           or os.environ.get("RECORD_SCRATCH")
           or os.path.join(tempfile.gettempdir(), "pllr-pregnancy-letter-persistence-scratch"))
os.makedirs(SCRATCH, exist_ok=True)
SNAP = "20261229"

def get(base, params, tries=4):
    url = base + urllib.parse.urlencode(params)
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"meta": {"results": {"total": 0}}, "results": []}
            if i == tries - 1: raise
            time.sleep(5 * (i + 1))
        except Exception:
            if i == tries - 1: raise
            time.sleep(5 * (i + 1))

def count(base, search):
    return get(base, {"search": search, "limit": 1})["meta"]["results"]["total"]

LABEL = "https://api.fda.gov/drug/label.json?"
NDC = "https://api.fda.gov/drug/ndc.json?"
RXL = 'openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
PHRASE_SEC = '(pregnancy:"Pregnancy Category" OR use_in_specific_populations:"Pregnancy Category")'
EFF24 = f"effective_time:[20240101 TO {SNAP}]"

counts = {}
for k, s in {
    "label_rx_total": RXL,
    "label_rx_phrase_anywhere": RXL + ' AND "Pregnancy Category"',
    "label_rx_phrase_section": RXL + " AND " + PHRASE_SEC,
    "label_rx_phrase_section_eff24": RXL + " AND " + PHRASE_SEC + " AND " + EFF24,
    "label_rx_phrase_anywhere_eff24": RXL + ' AND "Pregnancy Category" AND ' + EFF24,
    "label_rx_eff24": RXL + " AND " + EFF24,
    "label_rx_eff24_repack_marker": RXL + " AND " + EFF24 + " AND _exists_:openfda.original_packager_product_ndc",
    "label_rx_phrase_section_eff24_repack_marker": RXL + " AND " + PHRASE_SEC + " AND " + EFF24 + " AND _exists_:openfda.original_packager_product_ndc",
    "label_rx_phrase_section_repack_marker_alldates": RXL + " AND " + PHRASE_SEC + " AND _exists_:openfda.original_packager_product_ndc",
}.items():
    counts[k] = count(LABEL, s); print(k, counts[k], flush=True); time.sleep(0.3)

RXN = 'product_type:"HUMAN PRESCRIPTION DRUG"'
for k, s in {
    "ndc_rx": RXN,
    "ndc_rx_finished": RXN + " AND finished:true",
    "ndc_rx_finished_origpack": RXN + " AND finished:true AND openfda.is_original_packager:true",
    "ndc_rx_finished_origpack_listing_expired": RXN + f" AND finished:true AND openfda.is_original_packager:true AND listing_expiration_date:[20000101 TO 20261228]",
    "ndc_rx_finished_origpack_future_start": RXN + f" AND finished:true AND openfda.is_original_packager:true AND marketing_start_date:[20261230 TO 20991231]",
    "ndc_rx_finished_origpack_end_past_or_today": RXN + f" AND finished:true AND openfda.is_original_packager:true AND marketing_end_date:[20000101 TO {SNAP}]",
}.items():
    counts[k] = count(NDC, s); print(k, counts[k], flush=True); time.sleep(0.3)
json.dump(counts, open(os.path.join(SCRATCH, "counts.json"), "w"), indent=2)

# ---- numerator labels ----
search = RXL + " AND " + PHRASE_SEC + " AND " + EFF24
total = counts["label_rx_phrase_section_eff24"]
letter_re = re.compile(r"Pregnancy Category\s*[:\-]?\s*([ABCDX])\b", re.I)
out = open(os.path.join(SCRATCH, "numerator_labels.jsonl"), "w")
n = 0
for skip in range(0, total, 100):
    d = get(LABEL, {"search": search, "limit": 100, "skip": skip})
    for r in d.get("results", []):
        o = r.get("openfda", {})
        text = " ".join((r.get("pregnancy") or []) + (r.get("use_in_specific_populations") or []))
        m = re.search(r"Pregnancy Category", text, re.I)
        snip = text[max(0, m.start() - 120): m.start() + 200] if m else ""
        letters = sorted(set(x.upper() for x in letter_re.findall(text)))
        out.write(json.dumps({
            "set_id": r.get("set_id"), "effective_time": r.get("effective_time"),
            "generic_name": (o.get("generic_name") or [None])[0],
            "brand_name": (o.get("brand_name") or [None])[0],
            "manufacturer_name": (o.get("manufacturer_name") or [None])[0],
            "application_number": o.get("application_number"),
            "route": o.get("route"),
            "original_packager_product_ndc": o.get("original_packager_product_ndc"),
            "product_ndc": o.get("product_ndc"),
            "letters": letters, "snippet": snip,
            "has_risk_summary": "risk summary" in text.lower(),
        }) + "\n")
        n += 1
    print("labels", skip + len(d.get("results", [])), "/", total, flush=True)
    time.sleep(0.3)
out.close()
print("numerator labels written", n)

# ---- denominator NDC products, partitioned by marketing_start_date ----
base_search = RXN + " AND finished:true AND openfda.is_original_packager:true"
out = open(os.path.join(SCRATCH, "ndc_products.jsonl"), "w")
seen = set(); n = 0
def pull_range(lo, hi):
    global n
    s = base_search + f" AND marketing_start_date:[{lo} TO {hi}]"
    tot = count(NDC, s)
    if tot == 0: return
    if tot > 20000:  # split by year midpoint
        ylo, yhi = int(lo[:4]), int(hi[:4])
        if yhi > ylo:
            mid = (ylo + yhi) // 2
            pull_range(lo, f"{mid}1231"); pull_range(f"{mid+1}0101", hi); return
    for skip in range(0, tot, 1000):
        d = get(NDC, {"search": s, "limit": 1000, "skip": skip})
        for r in d.get("results", []):
            pid = r.get("product_id") or r.get("product_ndc")
            if pid in seen: continue
            seen.add(pid)
            o = r.get("openfda", {})
            out.write(json.dumps({
                "product_ndc": r.get("product_ndc"), "generic_name": r.get("generic_name"),
                "brand_name": r.get("brand_name"), "labeler_name": r.get("labeler_name"),
                "marketing_category": r.get("marketing_category"),
                "application_number": r.get("application_number"),
                "dosage_form": r.get("dosage_form"), "route": r.get("route"),
                "marketing_start_date": r.get("marketing_start_date"),
                "marketing_end_date": r.get("marketing_end_date"),
                "listing_expiration_date": r.get("listing_expiration_date"),
                "finished": r.get("finished"),
                "active_ingredients": sorted({a.get("name") for a in r.get("active_ingredients", []) if a.get("name")}),
                "spl_set_id": (o.get("spl_set_id") or [None])[0],
                "is_original_packager": (o.get("is_original_packager") or [None])[0],
            }) + "\n")
            n += 1
        time.sleep(0.3)
    print("ndc range", lo, hi, tot, "cumulative", n, flush=True)

pull_range("19000101", "20991231")
# records with no marketing_start_date
s = base_search + " AND NOT _exists_:marketing_start_date"
tot = count(NDC, s); print("ndc no start date", tot)
for skip in range(0, tot, 1000):
    d = get(NDC, {"search": s, "limit": 1000, "skip": skip})
    for r in d.get("results", []):
        pid = r.get("product_id") or r.get("product_ndc")
        if pid in seen: continue
        seen.add(pid); o = r.get("openfda", {})
        out.write(json.dumps({
            "product_ndc": r.get("product_ndc"), "generic_name": r.get("generic_name"),
            "brand_name": r.get("brand_name"), "labeler_name": r.get("labeler_name"),
            "marketing_category": r.get("marketing_category"),
            "application_number": r.get("application_number"),
            "dosage_form": r.get("dosage_form"), "route": r.get("route"),
            "marketing_start_date": r.get("marketing_start_date"),
            "marketing_end_date": r.get("marketing_end_date"),
            "listing_expiration_date": r.get("listing_expiration_date"),
            "finished": r.get("finished"),
            "active_ingredients": sorted({a.get("name") for a in r.get("active_ingredients", []) if a.get("name")}),
            "spl_set_id": (o.get("spl_set_id") or [None])[0],
            "is_original_packager": (o.get("is_original_packager") or [None])[0],
        }) + "\n"); n += 1
out.close()
print("ndc products written", n)
