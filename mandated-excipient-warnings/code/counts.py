#!/usr/bin/env python3
"""HUNT-A4 worker4: sulfite (201.22) & tartrazine (201.20) mandated-warning census.
openFDA drug/label, human Rx, original-packager, effective 2024+. Aggregates only;
raw label text processed in memory, never written. See ../PRESTATE.md."""
import gzip, json, re, time, urllib.parse, urllib.request
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results"
BASE = ('openfda.product_type:"HUMAN PRESCRIPTION DRUG" AND '
        'openfda.is_original_packager:true AND effective_time:[20240101 TO 20261230]')
WARN_FIELDS = ["boxed_warning", "warnings_and_cautions", "warnings", "precautions"]
ALLERGY = re.compile(r'allergic|asthma|hypersensitiv|sensitiv', re.I)

ANGLES = {
 "sulfite": dict(
   query_inactive='(description:"metabisulfite" OR description:"bisulfite" OR description:"sodium sulfite" '
                  'OR description:"potassium sulfite" OR spl_product_data_elements:"metabisulfite" '
                  'OR spl_product_data_elements:"bisulfite" OR spl_product_data_elements:"sodium sulfite")',
   stem=re.compile(r'sulfit|sulphit', re.I),
   active_exclude=re.compile(r'sulfite|bisulfite|metabisulfite', re.I),
   routes=None, warn_words=["sulfite"]),
 "tartrazine": dict(
   query_inactive='(description:"tartrazine" OR description:"yellow no. 5" '
                  'OR spl_product_data_elements:"yellow no. 5" OR inactive_ingredient:"tartrazine")',
   stem=re.compile(r'tartrazine|yellow\s*no\.?\s*5', re.I),
   active_exclude=re.compile(r'tartrazine', re.I),
   routes={"ORAL", "NASAL", "VAGINAL", "RECTAL", "OPHTHALMIC"}, warn_words=["tartrazine", "yellow no. 5"]),
}

def fetch(q):
    docs, skip, total = [], 0, None
    while total is None or skip < total:
        url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode(
            {"search": q, "limit": 100, "skip": skip})
        req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=90) as r:
                    raw = r.read()
                    if r.headers.get("Content-Encoding") == "gzip":
                        raw = gzip.decompress(raw)
                break
            except urllib.error.HTTPError as e:
                if e.code == 404: return [], 0
                if attempt == 3: raise
                time.sleep(5 * (attempt + 1))
            except Exception:
                if attempt == 3: raise
                time.sleep(5 * (attempt + 1))
        d = json.loads(raw)
        total = d["meta"]["results"]["total"]
        docs += d["results"]; skip += 100
        print("fetched", len(docs), "/", total, flush=True)
        time.sleep(0.4)
    return docs, total

def count_only(q):
    url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode(
        {"search": q, "limit": 1})
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.loads(r.read())["meta"]["results"]["total"]
    except urllib.error.HTTPError as e:
        if e.code == 404: return 0
        raise

def field_text(doc, fields):
    return "\n".join(" ".join(str(x) for x in doc.get(f, [])) for f in fields)

def tier2(text, stem):
    for m in stem.finditer(text):
        if ALLERGY.search(text[max(0, m.start()-400): m.end()+400]):
            return True
    return False

def substance_set(doc):
    o = doc.get("openfda", {})
    subs = sorted(s.upper() for s in o.get("substance_name", [])) or \
           sorted(s.upper() for s in o.get("generic_name", ["UNKNOWN"]))
    route = ",".join(sorted(o.get("route", ["?"])))
    return "+".join(subs) + " | " + route

NEG = re.compile(r'\b(no|not|without|free of|does not contain|contains no)\b[^.]{0,60}$', re.I)
def negation_only(doc, cfg):
    text = field_text(doc, ["description", "spl_product_data_elements", "inactive_ingredient"])
    ms = list(cfg["stem"].finditer(text))
    if not ms: return False
    return all(NEG.search(text[max(0, m.start()-80):m.start()]) for m in ms)

def classify(doc, cfg):
    warn = field_text(doc, WARN_FIELDS)
    other_fields = [k for k, v in doc.items()
                    if isinstance(v, list) and k not in WARN_FIELDS
                    and k not in ("inactive_ingredient", "openfda", "description",
                                  "description_table", "spl_product_data_elements")]
    other = field_text(doc, other_fields)
    return dict(
        tier1=bool(cfg["stem"].search(warn)),
        tier2=tier2(warn, cfg["stem"]),
        relocated_tier2=tier2(other, cfg["stem"]),
        stub="indications_and_usage" not in doc,
        n_fields=len([k for k, v in doc.items() if isinstance(v, list)]),
        set_id=doc.get("set_id"), effective=doc.get("effective_time"),
        substance_set=substance_set(doc),
        brand=(doc.get("openfda", {}).get("brand_name") or ["?"])[0],
        routes=sorted(doc.get("openfda", {}).get("route", [])),
    )

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    summary = {}
    for name, cfg in ANGLES.items():
        docs, total = fetch(f"{BASE} AND {cfg['query_inactive']}")
        rows, excluded_active, out_scope, neg_excluded = [], 0, [], []
        for doc in docs:
            subs = " ".join(doc.get("openfda", {}).get("substance_name", []))
            if cfg["active_exclude"].search(subs):
                excluded_active += 1; continue
            if negation_only(doc, cfg):
                excluded_active += 0; neg_excluded.append(doc.get("set_id")); continue
            r = classify(doc, cfg)
            if cfg["routes"] and not (set(r["routes"]) & cfg["routes"]):
                out_scope.append(r); continue
            rows.append(r)
        def agg(rs):
            n = len(rs)
            t1 = sum(r["tier1"] for r in rs); t2 = sum(r["tier2"] for r in rs)
            absent = [r for r in rs if not r["tier2"]]
            genuine = [r for r in absent if not r["relocated_tier2"] and not r["stub"]]
            return dict(n_docs=n, n_substance_sets=len({r["substance_set"] for r in rs}),
                        tier1_present=t1, tier2_present=t2,
                        tier2_absent=len(absent),
                        absent_relocated=sum(r["relocated_tier2"] for r in absent),
                        absent_stub=sum(r["stub"] and not r["relocated_tier2"] for r in absent),
                        genuine_absent=len(genuine),
                        genuine_sets=len({r["substance_set"] for r in genuine}),
                        genuine_top_sets=Counter(r["substance_set"] for r in genuine).most_common(10),
                        genuine_docs=genuine)
        s = agg(rows)
        s.update(api_total=total, excluded_active_ingredient=excluded_active,
                 out_of_scope_route_docs=len(out_scope), negation_only_excluded=len(neg_excluded),
                 route_missing_docs=sum(1 for r in rows if not r['routes']),
                 genuine_route_present=sum(1 for r in s['genuine_docs'] if r['routes']))
        if name == "sulfite":
            epi = [r for r in rows if "EPINEPHRINE" in r["substance_set"]]
            s["positive_control_epinephrine"] = dict(
                n=len(epi), tier2_present=sum(r["tier2"] for r in epi))
            # specificity: tier2-ish language without sulfite inactive (API count approx:
            # warnings contain sulfite+allergic phrase; denominator = all base docs)
            s["specificity"] = dict(
                base_docs=count_only(BASE),
                warn_sulfite_allergic_all=count_only(
                    BASE + ' AND (warnings_and_cautions:"sulfite" OR warnings:"sulfite" '
                           'OR precautions:"sulfite")'))

        # undercapture decomposition: warning-field stem docs vs composition capture
        warn_q = ' OR '.join(f'{f}:"{w}"' for f in WARN_FIELDS for w in cfg.get("warn_words", []))
        if warn_q:
            wdocs, wtotal = fetch(f"{BASE} AND ({warn_q})")
            denom_ids = {r["set_id"] for r in rows}
            out_ids = {r["set_id"] for r in out_scope}
            wrows = [classify(d, cfg) for d in wdocs]
            wpresent = [r for r in wrows if r["tier2"]]
            s["undercapture"] = dict(
                warning_field_docs=wtotal,
                warning_present=len(wpresent),
                in_denominator=sum(r["set_id"] in denom_ids for r in wpresent),
                out_of_scope_route=sum(r["set_id"] in out_ids for r in wpresent),
                composition_escape=sum(r["set_id"] not in denom_ids and r["set_id"] not in out_ids for r in wpresent))
        summary[name] = s
        print(name, {k: v for k, v in s.items() if k != "genuine_docs"})
    summary["_qualifiers"] = "Label documents, not drugs; SPL absence is not proof of regulatory error; denominators are composition-captured original-packager human Rx documents effective 2024-01-01 to 2026-12-30, snapshot 2026-12-29."
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1))
    print("wrote", OUT / "summary.json")

if __name__ == "__main__":
    main()
