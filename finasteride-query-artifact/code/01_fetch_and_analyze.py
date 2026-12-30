#!/usr/bin/env python3
"""Finasteride openFDA query-artifact audit: fetch + aggregate analysis.

Stdlib only. Fetches the broad retrieval superset from openFDA drug/event
(gzip, parallel pages, cached in scratch), classifies every report at
record level (same drug entry must carry finasteride name + route +
suspect role), and writes AGGREGATES ONLY (JSON/CSV) to the output dir.
No case-level data are written to the package.

Usage: python3 code/01_fetch_and_analyze.py [output_dir]
Scratch/cache: $OPENBIOLOGY_SCRATCH or /tmp/openbiology-finasteride-scratch
Snapshot drift is reported, not hidden: meta.last_updated is recorded.
"""
import collections, concurrent.futures, csv, gzip, json, os, sys, time
import urllib.parse, urllib.request

API = "https://api.fda.gov/drug/event.json"
BROAD_Q = ('patient.drug.medicinalproduct:FINASTERIDE AND '
           '(patient.drug.drugadministrationroute:"061" OR '
           'patient.drug.drugadministrationroute:"003" OR '
           'patient.drug.drugadministrationroute:"062") AND '
           'receivedate:[20190101 TO 20261231]')
COUNT_QUERIES = {
    "naive061_2019_2024": 'patient.drug.medicinalproduct:FINASTERIDE AND patient.drug.drugadministrationroute:"061" AND receivedate:[20190101 TO 20241231]',
    "naive061_plus_suspect_mention_2019_2024": 'patient.drug.medicinalproduct:FINASTERIDE AND patient.drug.drugadministrationroute:"061" AND patient.drug.drugcharacterization:"1" AND receivedate:[20190101 TO 20241231]',
    "activesubstance061_2019_2024": 'patient.drug.activesubstance.activesubstancename:FINASTERIDE AND patient.drug.drugadministrationroute:"061" AND receivedate:[20190101 TO 20241231]',
    "openfda_generic061_2019_2024": 'patient.drug.openfda.generic_name:FINASTERIDE AND patient.drug.drugadministrationroute:"061" AND receivedate:[20190101 TO 20241231]',
    "broad_routes_2019_2024": 'patient.drug.medicinalproduct:FINASTERIDE AND (patient.drug.drugadministrationroute:"061" OR patient.drug.drugadministrationroute:"003" OR patient.drug.drugadministrationroute:"062") AND receivedate:[20190101 TO 20241231]',
    "naive061_2025": 'patient.drug.medicinalproduct:FINASTERIDE AND patient.drug.drugadministrationroute:"061" AND receivedate:[20250101 TO 20251231]',
    "naive061_2026": 'patient.drug.medicinalproduct:FINASTERIDE AND patient.drug.drugadministrationroute:"061" AND receivedate:[20260101 TO 20261231]',
}
TOPICAL = {"061", "003", "062"}  # topical, cutaneous, transdermal (ICH E2B route codes)

def fetch_json(params, timeout=600):
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return json.loads(data), url

def count_query(search):
    d, url = fetch_json({"search": search, "limit": 1}, timeout=120)
    return {"search": search, "total": d["meta"]["results"]["total"],
            "last_updated": d["meta"]["last_updated"], "url": url}

def fetch_page(args):
    skip, cache = args
    fn = os.path.join(cache, f"broad_{skip}.json")
    if os.path.exists(fn) and os.path.getsize(fn) > 1000:
        try:
            return json.load(open(fn))["results"]
        except Exception:
            pass
    for attempt in range(3):
        try:
            d, _ = fetch_json({"search": BROAD_Q, "limit": 100, "skip": skip})
            with open(fn, "w") as f:
                json.dump(d, f)
            return d["results"]
        except Exception:
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))

# ---- record-level helpers ----
def drugs(r): return (r.get("patient") or {}).get("drug") or []
def is_fin(d): return "FINASTERIDE" in (d.get("medicinalproduct") or "").upper()
def route(d): return str(d.get("drugadministrationroute") or "")
def char(d): return str(d.get("drugcharacterization") or "")  # 1=suspect
def year(r): return (r.get("receivedate") or "")[:4]
def in_naive061(r):
    ds = drugs(r)
    return any(is_fin(d) for d in ds) and any(route(d) == "061" for d in ds)
def classify(r, routes):
    """Same-entry classification: name, route, role on ONE drug entry."""
    top = [d for d in drugs(r) if is_fin(d) and route(d) in routes]
    if any(char(d) == "1" for d in top):
        return "suspect_topical_same_entry"
    if top:
        return "nonsuspect_topical_same_entry"
    return "contaminant_no_topical_finasteride_entry"
def clean_screen(r):
    """Plausibility screen: <=5 drug entries and (alopecia indication on a
    finasteride entry OR combination/topical product name)."""
    if len(drugs(r)) > 5:
        return False
    for d in drugs(r):
        if is_fin(d):
            ind = (d.get("drugindication") or "").upper()
            name = (d.get("medicinalproduct") or "").upper()
            if "ALOPECIA" in ind or "MINOXIDIL" in name or "%" in name \
               or "SOLUTION" in name or "SPRAY" in name:
                return True
    return False
def fingerprint(r):
    p = r.get("patient") or {}
    reacts = tuple(sorted((x.get("reactionmeddrapt") or "")
                           for x in p.get("reaction") or []))
    return (p.get("patientsex"), p.get("patientonsetage"), reacts)
def has_application_site(r):
    return any("APPLICATION SITE" in (x.get("reactionmeddrapt") or "").upper()
               for x in (r.get("patient") or {}).get("reaction") or [])
def counter_dict(c, top=None):
    items = c.most_common(top) if top else c.most_common()
    return {str(k): v for k, v in items}

def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "results"
    scratch = os.environ.get("OPENBIOLOGY_SCRATCH",
                             "/tmp/openbiology-finasteride-scratch")
    cache = os.path.join(scratch, "cache")
    os.makedirs(cache, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)

    counts = {k: count_query(q) for k, q in COUNT_QUERIES.items()}
    head, _ = fetch_json({"search": BROAD_Q, "limit": 1}, timeout=120)
    total = head["meta"]["results"]["total"]
    last_updated = head["meta"]["last_updated"]
    print(f"broad superset total={total} last_updated={last_updated}")
    with concurrent.futures.ThreadPoolExecutor(max_workers=17) as ex:
        pages = list(ex.map(fetch_page,
                            [(s, cache) for s in range(0, total, 100)]))
    recs = [r for page in pages for r in page]
    assert len(recs) == total, (len(recs), total)

    R = {"meta": {"source": "openFDA drug/event (FAERS)",
                  "snapshot_last_updated": last_updated,
                  "broad_retrieval_query": BROAD_Q,
                  "broad_superset_n": total,
                  "date_basis": "receivedate (date FDA received the report)",
                  "route_codes": {"061": "topical", "003": "cutaneous",
                                  "062": "transdermal", "048": "oral"},
                  "suspect_role": 'drugcharacterization="1"',
                  "aggregates_only": True},
         "mention_level_count_queries": counts}

    def subset(years=None, lo=None, hi=None, naive=True):
        out = []
        for r in recs:
            if years and year(r) not in years:
                continue
            if lo and not (lo <= (r.get("receivedate") or "") <= hi):
                continue
            if naive and not in_naive061(r):
                continue
            out.append(r)
        return out

    # Headline decomposition, 2019-2024 (FDA alert window)
    pre = subset(years={str(y) for y in range(2019, 2025)})
    cls = collections.Counter(classify(r, {"061"}) for r in pre)
    broad_susp_pre = [r for r in subset(years={str(y) for y in range(2019, 2025)},
                                        naive=False)
                      if classify(r, TOPICAL) == "suspect_topical_same_entry"]
    susp61 = [r for r in pre if classify(r, {"061"}) == "suspect_topical_same_entry"]
    cont = [r for r in pre if classify(r, {"061"}) == "contaminant_no_topical_finasteride_entry"]
    R["headline_2019_2024"] = {
        "naive061_n": len(pre),
        "decomposition_route061": dict(cls),
        "contaminant_share_pct": round(100 * len(cont) / len(pre), 1),
        "inflation_naive_over_suspect061": round(len(pre) / len(susp61), 1),
        "suspect_broad_routes_n": len(broad_susp_pre),
        "suspect61_primarysourcecountry": counter_dict(
            collections.Counter(r.get("primarysourcecountry") for r in susp61)),
        "suspect_broad_primarysourcecountry": counter_dict(
            collections.Counter(r.get("primarysourcecountry") for r in broad_susp_pre)),
        "suspect61_occurcountry": counter_dict(
            collections.Counter(r.get("occurcountry") for r in susp61)),
        "suspect61_sex": counter_dict(collections.Counter(
            (r.get("patient") or {}).get("patientsex") for r in susp61)),
        "suspect61_reporter_qualification": counter_dict(collections.Counter(
            (r.get("primarysource") or {}).get("qualification") for r in susp61)),
        "us_ladder": {"naive061": len(pre), "suspect_topical061_same_entry": len(susp61),
                      "of_which_primarysource_US": sum(
                          1 for r in susp61 if r.get("primarysourcecountry") == "US")},
    }
    # Contaminant anatomy 2019-2024
    def topical_name_count(rs, token):
        return sum(1 for r in rs if any(route(d) == "061" and token in
                   (d.get("medicinalproduct") or "").upper() for d in drugs(r)))
    R["contaminant_anatomy_2019_2024"] = {
        "n": len(cont),
        "finasteride_no_suspect_entry": sum(
            1 for r in cont if not any(is_fin(d) and char(d) == "1" for d in drugs(r))),
        "finasteride_oral_route048_entry": sum(
            1 for r in cont if any(is_fin(d) and route(d) == "048" for d in drugs(r))),
        "topical_minoxidil_entry": topical_name_count(cont, "MINOXIDIL"),
        "topical_ketoconazole_entry": topical_name_count(cont, "KETOCONAZOLE"),
        "topical_clobetasol_entry": topical_name_count(cont, "CLOBETASOL"),
        "topical_diclofenac_entry": topical_name_count(cont, "DICLOFENAC"),
        "topical_flumist_entry": topical_name_count(cont, "FLUMIST"),
    }
    R["negative_control_application_site_2019_2024"] = {
        "suspect_broad": {"n_with": sum(map(has_application_site, broad_susp_pre)),
                          "n": len(broad_susp_pre)},
        "contaminant": {"n_with": sum(map(has_application_site, cont)),
                        "n": len(cont)},
    }
    # Yearly table
    yearly = []
    for y in range(2019, 2027):
        sub = subset(years={str(y)})
        c = collections.Counter(classify(r, {"061"}) for r in sub)
        bs = [r for r in subset(years={str(y)}, naive=False)
              if classify(r, TOPICAL) == "suspect_topical_same_entry"]
        yearly.append({"year_received": y, "naive061_n": len(sub),
                       "suspect061": c["suspect_topical_same_entry"],
                       "nonsuspect061": c["nonsuspect_topical_same_entry"],
                       "contaminant": c["contaminant_no_topical_finasteride_entry"],
                       "suspect_broad_routes": len(bs),
                       "max_receivedate": max((r.get("receivedate") or "")
                                              for r in sub) if sub else None})
    R["yearly"] = yearly
    # Period analyses: pre-alert / 2025 pre / 2025 post / 2026
    periods = {"2019_2024": subset(years={str(y) for y in range(2019, 2025)}, naive=False),
               "2025_pre_alert": subset(lo="20250101", hi="20250422", naive=False),  # alert day counted pre
               "2025_post_alert": subset(lo="20250423", hi="20251231", naive=False),
               "2026": subset(years={"2026"}, naive=False)}
    R["periods_broad_suspect"] = {}
    for name, rs in periods.items():
        s = [r for r in rs if classify(r, TOPICAL) == "suspect_topical_same_entry"]
        fps = collections.Counter(fingerprint(r) for r in s)
        fps_ar = collections.Counter(
            ((r.get("patient") or {}).get("patientonsetage"),
             fingerprint(r)[2]) for r in s)
        cl = [r for r in s if clean_screen(r)]
        R["periods_broad_suspect"][name] = {
            "n": len(s), "fingerprint_unique": len(fps),
            "fingerprint_excess": len(s) - len(fps),
            "largest_fingerprint_cluster": max(fps.values()) if fps else 0,
            "fingerprint_age_reaction_unique": len(fps_ar),
            "fingerprint_age_reaction_excess": len(s) - len(fps_ar),
            "largest_age_reaction_cluster": max(fps_ar.values()) if fps_ar else 0,
            "clean_screen_n": len(cl),
            "clean_screen_primarysource_US": sum(
                1 for r in cl if r.get("primarysourcecountry") == "US"),
            "primarysourcecountry_top": counter_dict(collections.Counter(
                r.get("primarysourcecountry") for r in s), top=6),
            "reporter_qualification": counter_dict(collections.Counter(
                (r.get("primarysource") or {}).get("qualification") for r in s)),
        }
    # 2025 naive split around alert (2025-04-22)
    for name, lo, hi in [("2025_pre_alert_naive061", "20250101", "20250422"),
                         ("2025_post_alert_naive061", "20250423", "20251231")]:
        sub = subset(lo=lo, hi=hi)
        R[name] = {"n": len(sub),
                   "decomposition_route061": dict(collections.Counter(
                       classify(r, {"061"}) for r in sub))}
    # 2026 contaminant anatomy
    cont26 = [r for r in subset(years={"2026"})
              if classify(r, {"061"}) == "contaminant_no_topical_finasteride_entry"]
    top_names = collections.Counter()
    for r in cont26:
        for n in {(d.get("medicinalproduct") or "").upper() for d in drugs(r)
                  if route(d) == "061" and not is_fin(d)}:
            top_names[n] += 1
    R["contaminant_anatomy_2026"] = {
        "n": len(cont26),
        "finasteride_no_suspect_entry": sum(
            1 for r in cont26 if not any(is_fin(d) and char(d) == "1" for d in drugs(r))),
        "topical_minoxidil_entry": topical_name_count(cont26, "MINOXIDIL"),
        "top_topical_route061_entry_names": counter_dict(top_names, top=12),
        "top_sender_organizations": counter_dict(collections.Counter(
            (r.get("sender") or {}).get("senderorganization") for r in cont26), top=8),
    }
    # 2026 duplicate / batch descriptors (aggregates only)
    s26 = [r for r in periods["2026"]
           if classify(r, TOPICAL) == "suspect_topical_same_entry"]
    sui = [r for r in s26 if any((x.get("reactionmeddrapt") or "") ==
           "Completed suicide" for x in (r.get("patient") or {}).get("reaction") or [])]
    batch = [r for r in s26 if r.get("receivedate") == "20260915"]
    modal_reacts = collections.Counter(fingerprint(r)[2] for r in s26)
    R["duplicates_2026"] = {
        "largest_identical_reaction_set_n": max(modal_reacts.values()),
        "completed_suicide_reports": len(sui),
        "completed_suicide_fingerprint_unique": len({fingerprint(r) for r in sui}),
        "received_2026_09_15_broad_suspect_n": len(batch),
        "received_2026_09_15_senders": counter_dict(collections.Counter(
            (r.get("sender") or {}).get("senderorganization") for r in batch)),
    }

    with open(os.path.join(out_dir, "results.json"), "w") as f:
        json.dump(R, f, indent=1)
    with open(os.path.join(out_dir, "yearly.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(yearly[0].keys()))
        w.writeheader(); w.writerows(yearly)
    with open(os.path.join(out_dir, "decomposition_2019_2024.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["stratum", "n", "share_of_naive061_pct", "definition"])
        defs = {"suspect_topical_same_entry":
                "one drug entry: finasteride in medicinalproduct AND route 061 AND drugcharacterization=1",
                "nonsuspect_topical_same_entry":
                "finasteride entry with route 061, none suspect",
                "contaminant_no_topical_finasteride_entry":
                "no finasteride entry with route 061 (route 061 belongs to another drug entry)"}
        for k, v in cls.items():
            w.writerow([k, v, round(100 * v / len(pre), 1), defs[k]])
    print(json.dumps(R["headline_2019_2024"], indent=1))
    print("wrote", out_dir)

if __name__ == "__main__":
    main()
