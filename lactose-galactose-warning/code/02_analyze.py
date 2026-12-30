#!/usr/bin/env python3
"""Lactose/galactose-warning census (fetch + classify, live openFDA).
Definitions frozen in PRESTATE.md. Stdlib only. Aggregates ->
results/census_summary.json + census_key_numbers.csv in the scratch
copy; per-doc rows/snippets -> scratch/ only, never committed.
429 = hard stop for openFDA. Committed amount figure is
 hand-adjudicated (18/2,864); this classifier outputs the strict
23/2,864 upper bound at snapshot. See README Results."""
import csv, gzip, json, random, re, sys, time, urllib.parse, urllib.request, urllib.error
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SCRATCH, RESULTS = BASE / "scratch", BASE / "results"
API = "https://api.fda.gov/drug/label.json"
EFF = "effective_time:[20240101 TO 20261231]"
WARN_FIELDS = ["warnings_and_cautions", "warnings", "precautions", "contraindications"]
PATIENT_FIELDS = ["spl_medguide", "spl_patient_package_insert",
                  "information_for_patients", "patient_counseling_information",
                  "patient_medication_information"]
PDP = "package_label_principal_display_panel"
COMPOSITION = {"description", "inactive_ingredient"}
META_KEYS = {"openfda", "set_id", "id", "version", "effective_time"}
EMA_PHRASES = ["galactose intolerance", "lapp lactase",
               "glucose-galactose malabsorption", "glucose galactose malabsorption"]
SUBSTITUTES = ["lactose intolerance", "lactose intolerant", "lactase deficiency",
               "galactosemia", "galactosaemia", "hereditary intolerance"]
AMOUNT_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:mg|mcg|µg|g|%)\b", re.I)
# REPAIR (documented in PRESTATE outcome note): strict syntactic amount attachment to lactose
AMOUNT_STRICT_RES = [
    re.compile(r"\d+(?:\.\d+)?\s*(?:mg|mcg|µg|g|%)\s+(?:of\s+)?(?:anhydrous\s+)?lactose\b", re.I),
    re.compile(r"lactose(?:\s+(?:monohydrate|anhydrous))?\s*[:\-]?\s*\(?\s*\d+(?:\.\d+)?\s*(?:mg|mcg|µg|g|%)\b", re.I),
    re.compile(r"lactose[^.;]{0,30}\(\d+(?:\.\d+)?\s*(?:mg|mcg|g)\)", re.I),
]
FORM_KEYWORDS = ["TABLET", "CAPSULE", "SOLUTION", "SUSPENSION", "POWDER",
                 "GRANULE", "LOZENGE", "SYRUP", "ELIXIR", "FILM", "WAFER"]

def amount_strict(comp_text):
    return any(r.search(comp_text) for r in AMOUNT_STRICT_RES)

def form_set(doc):
    src = text_of(doc, "dosage_forms_and_strengths") or text_of(doc, "description")
    up = src.upper()
    forms = [f for f in FORM_KEYWORDS if re.search(r"\b" + f + r"S?\b", up)]
    return "+".join(forms) if forms else "UNKNOWN"

LACTOSE_RE = re.compile(r"lactose", re.I)

req_count = 0
snapshot = None

def fetch(params):
    global req_count, snapshot
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip",
                                                "User-Agent": "openbiology-label-census/1.0"})
    req_count += 1
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
            if r.headers.get("Content-Encoding") == "gzip":
                raw = gzip.decompress(raw)
    except urllib.error.HTTPError as e:
        if e.code == 429:
            print("HTTP 429 from openFDA - HARD STOP", file=sys.stderr); sys.exit(3)
        if e.code == 404:  # openFDA: no matches
            return {"meta": {"results": {"total": 0}}, "results": []}
        raise
    data = json.loads(raw)
    if snapshot is None:
        snapshot = data.get("meta", {}).get("last_updated")
    time.sleep(0.35)
    return data

def total(search):
    d = fetch({"search": search, "limit": 1})
    return d["meta"]["results"]["total"]

def fetch_all(search, label):
    docs, skip = [], 0
    while True:
        d = fetch({"search": search, "limit": 1000, "skip": skip})
        batch = d.get("results", [])
        docs.extend(batch)
        print(f"{label}: fetched {len(docs)}/{d['meta']['results']['total']}", flush=True)
        if len(docs) >= d["meta"]["results"]["total"] or not batch:
            return docs, d["meta"]["results"]["total"]
        skip += 1000

def text_of(doc, field):
    v = doc.get(field)
    if isinstance(v, list):
        return "\n".join(x for x in v if isinstance(x, str))
    return v if isinstance(v, str) else ""

def whole_text(doc, include_composition=False):
    parts = []
    for k, v in doc.items():
        if k in META_KEYS or (k in COMPOSITION and not include_composition):
            continue
        if isinstance(v, list):
            parts.extend(x for x in v if isinstance(x, str))
        elif isinstance(v, str):
            parts.append(v)
    return "\n".join(parts)

def snippet(text, needle_re, width=220):
    m = needle_re.search(text)
    if not m:
        return ""
    return text[max(0, m.start() - width): m.end() + width].replace("\n", " ")

def amount_stated(comp_text):
    """Frozen proximity rule: number+unit within 40 chars of a lactose mention,
    or skeleton phrase 'mg lactose'."""
    low = comp_text.lower()
    if "mg lactose" in low:
        return True
    for m in LACTOSE_RE.finditer(comp_text):
        window = comp_text[max(0, m.start() - 40): m.end() + 40]
        if AMOUNT_RE.search(window):
            return True
    return False

def norm_join(vals):
    if not vals:
        return "MISSING"
    return "+".join(sorted({str(v).strip().upper() for v in vals if str(v).strip()})) or "MISSING"

def classify(doc, comp_field):
    of = doc.get("openfda", {})
    warn = "\n".join(text_of(doc, f) for f in WARN_FIELDS).lower()
    patient = "\n".join(text_of(doc, f) for f in PATIENT_FIELDS).lower()
    pdp = text_of(doc, PDP).lower()
    whole = whole_text(doc).lower()
    whole_incl = whole_text(doc, include_composition=True).lower()
    comp = text_of(doc, comp_field)
    generic = norm_join(of.get("generic_name"))
    substance = norm_join(of.get("substance_name"))
    return {
        "set_id": doc.get("set_id", ""),
        "eff_year": str(doc.get("effective_time", ""))[:4],
        "generic": generic, "substance": substance,
        "manufacturer": norm_join(of.get("manufacturer_name")),
        "dosage_form": form_set(doc),
        "routes": norm_join(of.get("route")),
        "brand": norm_join(of.get("brand_name")),
        "lactulose_active": "LACTULOSE" in generic or "LACTULOSE" in substance,
        "tierB_warn": "galactose" in warn,
        "tierA_warn": any(p in warn for p in EMA_PHRASES),
        "tierBplus_warn": ("galactose" in warn or "galactosemia" in warn
                           or "galactosaemia" in warn or "lapp lactase" in warn),
        "boxed_galactose": "galactose" in text_of(doc, "boxed_warning").lower(),
        "patient_galactose": "galactose" in patient,
        "pdp_galactose": "galactose" in pdp,
        "anywhere_excl_comp": "galactose" in whole,
        "anywhere_incl_comp": "galactose" in whole_incl,
        "ema_anywhere": any(p in whole for p in EMA_PHRASES),
        "substitute_warn": [s for s in SUBSTITUTES if s in warn],
        "substitute_whole": [s for s in SUBSTITUTES if s in whole],
        "milk_allergy_whole": "milk protein" in whole or "allergic to milk" in whole,
        "amount_proximity": amount_stated(comp),
        "amount_strict": amount_strict(comp),
        "amount_mg_lactose_phrase": "mg lactose" in comp.lower(),
        "comp_has_lactose": bool(LACTOSE_RE.search(comp)),
        "fields_present": sorted(k for k in doc.keys() if k not in META_KEYS),
        # scratch-only snippets for hand validation
        "_comp_snip": snippet(comp, LACTOSE_RE),
        "_warn_snip": snippet("\n".join(text_of(doc, f) for f in WARN_FIELDS),
                              re.compile(r"galactose|lactase|lactose intolerance", re.I)),
        "_whole_gal_snip": snippet(whole_text(doc), re.compile(r"galactose", re.I)),
        "_amount_snip": snippet(comp, AMOUNT_STRICT_RES[0]) or snippet(comp, AMOUNT_STRICT_RES[1]) or snippet(comp, AMOUNT_STRICT_RES[2]),
        "_form_src_snip": (text_of(doc, "dosage_forms_and_strengths") or "")[:300].replace("\n", " "),
    }

def dedup(rows, key_fn, flag="tierB_warn"):
    units = defaultdict(list)
    for r in rows:
        units[key_fn(r)].append(r[flag])
    any_present = sum(1 for v in units.values() if any(v))
    all_present = sum(1 for v in units.values() if all(v))
    return {"units": len(units), "any_present": any_present,
            "all_present": all_present,
            "any_rate": round(any_present / len(units), 4) if units else None}

def rate(n, d):
    return {"n": n, "d": d, "pct": round(100 * n / d, 2) if d else None}

def summarize(rows, label):
    n = len(rows)
    s = {"label": label, "docs": n}
    for flag in ["tierB_warn", "tierA_warn", "tierBplus_warn", "boxed_galactose",
                 "patient_galactose", "pdp_galactose", "anywhere_excl_comp",
                 "anywhere_incl_comp", "ema_anywhere", "amount_proximity", "amount_strict",
                 "amount_mg_lactose_phrase"]:
        s[flag] = rate(sum(r[flag] for r in rows), n)
    absent = [r for r in rows if not r["tierB_warn"]]
    s["absent_docs"] = len(absent)
    s["relocation_rescue"] = {
        "patient_or_pdp": rate(sum(r["patient_galactose"] or r["pdp_galactose"] for r in absent), len(absent)),
        "anywhere_excl_comp": rate(sum(r["anywhere_excl_comp"] for r in absent), len(absent)),
        "ema_anywhere": rate(sum(r["ema_anywhere"] for r in absent), len(absent)),
    }
    s["substitute_among_absent"] = {
        "warn_fields_any": rate(sum(bool(r["substitute_warn"]) for r in absent), len(absent)),
        "whole_label_any": rate(sum(bool(r["substitute_whole"]) for r in absent), len(absent)),
        "by_term_whole": {t: sum(t in r["substitute_whole"] for r in absent) for t in SUBSTITUTES},
        "milk_allergy_whole_non_equivalent": sum(r["milk_allergy_whole"] for r in absent),
    }
    s["dedup_tierB"] = {
        "document": dedup(rows, lambda r: r["set_id"]),
        "generic_x_manufacturer_x_form": dedup(rows, lambda r: (r["generic"], r["manufacturer"], r["dosage_form"])),
        "generic": dedup(rows, lambda r: r["generic"]),
        "substance_set": dedup(rows, lambda r: r["substance"]),
    }
    s["dedup_amount_strict"] = {
        "generic_x_manufacturer_x_form": dedup(rows, lambda r: (r["generic"], r["manufacturer"], r["dosage_form"]), "amount_strict"),
        "generic": dedup(rows, lambda r: r["generic"], "amount_strict"),
    }
    s["dedup_amount"] = {
        "generic_x_manufacturer_x_form": dedup(rows, lambda r: (r["generic"], r["manufacturer"], r["dosage_form"]), "amount_proximity"),
        "generic": dedup(rows, lambda r: r["generic"], "amount_proximity"),
    }
    present = [r for r in rows if r["tierB_warn"]]
    for name, key in [("generic", "generic"), ("manufacturer", "manufacturer")]:
        denom_c, pres_c = Counter(r[key] for r in rows), Counter(r[key] for r in present)
        top_d = denom_c.most_common(3)
        top_p = pres_c.most_common(3)
        s[f"concentration_{name}"] = {
            "distinct": len(denom_c),
            "top3_denom_share_pct": round(100 * sum(c for _, c in top_d) / n, 2) if n else None,
            "top1_present_share_pct": round(100 * top_p[0][1] / len(present), 2) if present else None,
            "top3_present_share_pct": round(100 * sum(c for _, c in top_p) / len(present), 2) if present else None,
            "present_distinct": len(pres_c),
        }
    s["era"] = {}
    for y in sorted({r["eff_year"] for r in rows}):
        yr = [r for r in rows if r["eff_year"] == y]
        s["era"][y] = {"docs": len(yr),
                       "tierB_warn": rate(sum(r["tierB_warn"] for r in yr), len(yr)),
                       "amount_proximity": rate(sum(r["amount_proximity"] for r in yr), len(yr)),
                       "amount_strict": rate(sum(r["amount_strict"] for r in yr), len(yr))}
    s["dosage_forms_top"] = Counter(r["dosage_form"] for r in rows).most_common(8)
    s["routes"] = Counter(r["routes"] for r in rows).most_common(8)
    s["missing"] = {k: sum(r[k] == "MISSING" for r in rows)
                    for k in ["generic", "manufacturer", "dosage_form", "substance"]}
    return s

def main():
    rx_frame = (f'{EFF} AND openfda.is_original_packager:true AND '
                f'openfda.product_type:"HUMAN PRESCRIPTION DRUG" AND '
                f'openfda.route:"ORAL" AND description:"lactose"')
    warn_q = ' AND (warnings_and_cautions:"galactose" OR warnings:"galactose" OR precautions:"galactose" OR contraindications:"galactose")'
    counts = {}
    # replication count queries (skeleton numbers)
    counts["rx_frame_total"] = total(rx_frame)
    counts["rx_warn_galactose_pre_exclusion"] = total(rx_frame + warn_q)
    counts["rx_patient_galactose_pre_exclusion"] = total(
        rx_frame + ' AND (spl_medguide:"galactose" OR spl_patient_package_insert:"galactose" OR information_for_patients:"galactose" OR patient_counseling_information:"galactose")')
    counts["rx_pdp_galactose_pre_exclusion"] = total(rx_frame + ' AND package_label_principal_display_panel:"galactose"')
    counts["rx_mg_lactose_pre_exclusion"] = total(rx_frame + ' AND description:"mg lactose"')
    counts["rx_anywhere_unfielded_pre_exclusion"] = total(rx_frame + ' AND "galactose"')
    counts["patient_medication_information_field_exists_in_frame"] = total(rx_frame + ' AND _exists_:patient_medication_information')
    counts["spl_medguide_exists"] = total(rx_frame + ' AND _exists_:spl_medguide')
    counts["spl_patient_package_insert_exists"] = total(rx_frame + ' AND _exists_:spl_patient_package_insert')
    # all-packager / repackager split via counts
    all_frame = rx_frame.replace("openfda.is_original_packager:true AND ", "")
    counts["allpack_frame_total"] = total(all_frame)
    counts["allpack_warn_galactose"] = total(all_frame + warn_q)
    counts["nonoriginal_frame_total"] = total(all_frame.replace(
        'openfda.product_type', 'openfda.is_original_packager:false AND openfda.product_type'))
    counts["nonoriginal_warn_galactose"] = total(all_frame.replace(
        'openfda.product_type', 'openfda.is_original_packager:false AND openfda.product_type') + warn_q)
    # OTC counts
    otc_frame = (f'{EFF} AND openfda.is_original_packager:true AND '
                 f'openfda.product_type:"HUMAN OTC DRUG" AND inactive_ingredient:"lactose"')
    counts["otc_frame_total"] = total(otc_frame)
    counts["otc_anywhere_unfielded"] = total(otc_frame + ' AND "galactose"')
    counts["otc_warn_galactose"] = total(otc_frame + warn_q)
    otc_oral = otc_frame + ' AND openfda.route:"ORAL"'
    counts["otc_oral_frame_total"] = total(otc_oral)
    counts["otc_oral_anywhere_unfielded"] = total(otc_oral + ' AND "galactose"')
    print(json.dumps(counts, indent=1), flush=True)

    rx_docs, rx_total = fetch_all(rx_frame, "rx")
    rx_rows_all = [classify(d, "description") for d in rx_docs]
    lactulose = [r for r in rx_rows_all if r["lactulose_active"]]
    rx_rows = [r for r in rx_rows_all if not r["lactulose_active"]]
    print(f"rx docs {len(rx_rows_all)} lactulose-active excluded {len(lactulose)} headline {len(rx_rows)}")

    otc_docs, otc_total = fetch_all(otc_frame, "otc")
    otc_rows_all = [classify(d, "inactive_ingredient") for d in otc_docs]
    otc_lactulose = [r for r in otc_rows_all if r["lactulose_active"]]
    otc_rows = [r for r in otc_rows_all if not r["lactulose_active"]]
    otc_oral_rows = [r for r in otc_rows if "ORAL" in r["routes"].split("+")]
    print(f"otc docs {len(otc_rows_all)} lactulose excluded {len(otc_lactulose)} oral-route {len(otc_oral_rows)}")

    # field census + known-positive control (aggregate only)
    field_census = Counter()
    for r in rx_rows:
        field_census.update(r["fields_present"])
    present = [r for r in rx_rows if r["tierB_warn"]]
    control_fields = present[0]["fields_present"] if present else []

    summary = {
        "snapshot_meta_last_updated": snapshot,
        "openfda_requests": req_count,
        "counts_replication": counts,
        "rx_headline_excl_lactulose": summarize(rx_rows, "rx_headline"),
        "rx_pre_exclusion": summarize(rx_rows_all, "rx_pre_exclusion"),
        "lactulose_excluded": {"docs": len(lactulose),
                               "tierB_warn": sum(r["tierB_warn"] for r in lactulose)},
        "otc_replication_excl_lactulose": summarize(otc_rows, "otc"),
        "otc_lactulose_excluded_docs": len(otc_lactulose),
        "otc_oral_sensitivity": summarize(otc_oral_rows, "otc_oral"),
        "field_census_rx_headline_top40": field_census.most_common(40),
        "patient_field_presence_rx": {f: field_census.get(f, 0) for f in PATIENT_FIELDS + [PDP]},
        "known_positive_control_fields": control_fields,
        "present_generics_counts": Counter(r["generic"] for r in present).most_common(),
    }
    (RESULTS / "census_summary.json").write_text(json.dumps(summary, indent=1))

    # key_numbers.csv (aggregates only)
    rows_csv = []
    def add(metric, stratum, r):
        rows_csv.append([metric, stratum, r["n"], r["d"], r["pct"]])
    h, o = summary["rx_headline_excl_lactulose"], summary["otc_replication_excl_lactulose"]
    for flag in ["tierB_warn", "tierA_warn", "tierBplus_warn", "patient_galactose",
                 "pdp_galactose", "anywhere_excl_comp", "amount_proximity", "amount_strict",
                 "amount_mg_lactose_phrase"]:
        add(flag, "rx_headline_excl_lactulose", h[flag])
    for flag in ["tierB_warn", "anywhere_excl_comp", "amount_proximity", "amount_strict"]:
        add(flag, "otc_replication_excl_lactulose", o[flag])
    for unit, d in h["dedup_tierB"].items():
        rows_csv.append([f"dedup_tierB_any_present_{unit}", "rx_headline",
                         d["any_present"], d["units"],
                         round(100 * d["any_rate"], 2) if d["any_rate"] is not None else ""])
    with open(RESULTS / "census_key_numbers.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "stratum", "n", "d", "pct"]); w.writerows(rows_csv)

    # scratch-only rows for hand validation (set_ids + snippets; never staged)
    rng = random.Random(20261230)
    absent = [r for r in rx_rows if not r["tierB_warn"]]
    amount_absent = [r for r in rx_rows if not r["amount_proximity"]]
    sample = {
        "present_all": present,
        "absent_sample40": rng.sample(absent, 40),
        "amount_present_all": [r for r in rx_rows if r["amount_proximity"]],
        "amount_absent_sample40": rng.sample(amount_absent, 40),
        "dailymed_absent_sample12": rng.sample(absent, 12),
    }
    (SCRATCH / "hand_sample.json").write_text(json.dumps(sample, indent=1))
    rng2 = random.Random(20261231)
    strict_present = [r for r in rx_rows if r["amount_strict"]]
    strict_absent = [r for r in rx_rows if not r["amount_strict"]]
    fresh = {
        "amount_strict_present_all": strict_present,
        "amount_strict_absent_sample40": rng2.sample(strict_absent, 40),
        "form_sample30": rng2.sample(rx_rows, 30),
        "otc_amount_strict_present": [r for r in otc_rows if r["amount_strict"]],
    }
    (SCRATCH / "hand_sample_fresh.json").write_text(json.dumps(fresh, indent=1))
    print("amount_strict rx present:", len(strict_present))
    (SCRATCH / "rx_rows_flags.json").write_text(json.dumps(
        [{k: v for k, v in r.items() if not k.startswith("_")} for r in rx_rows]))
    print("DONE requests:", req_count, "snapshot:", snapshot)
    print(json.dumps({k: h[k] for k in ["docs", "tierB_warn", "tierA_warn", "anywhere_excl_comp",
                                        "patient_galactose", "amount_proximity", "dedup_tierB",
                                        "relocation_rescue", "substitute_among_absent", "era"]}, indent=1))

if __name__ == "__main__":
    main()
