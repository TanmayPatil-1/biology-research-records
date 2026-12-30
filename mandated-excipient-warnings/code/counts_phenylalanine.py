#!/usr/bin/env python3
"""Phenylalanine/aspartame third arm, 21 CFR 201.21(c).
Same universe/method as team-a4 package counts.py. Aggregates + genuine-absence
See ../PRESTATE-ADAPTATION.md (written before counting)."""
import gzip, json, re, time, urllib.parse, urllib.request
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results"
BASE = ('openfda.product_type:"HUMAN PRESCRIPTION DRUG" AND '
        'openfda.is_original_packager:true AND effective_time:[20240101 TO 20261230]')
WARN_FIELDS = ["boxed_warning", "warnings_and_cautions", "warnings", "precautions"]
COMP_FIELDS = ["description", "spl_product_data_elements", "inactive_ingredient"]
ASP = re.compile(r'aspartame', re.I)
PHE = re.compile(r'phenylalanine', re.I)
PKU = re.compile(r'phenylketonur|phenylketonuria|\bPKU\b', re.I)
MG_AFTER = re.compile(r'phenylalanine[^.]{0,120}?\d+(?:\.\d+)?\s*mg', re.I)
NEG = re.compile(r'\b(no|not|without|free of|does not contain|contains no)\b[^.]{0,60}$', re.I)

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

def tier2(text):
    for m in PHE.finditer(text):
        if PKU.search(text[max(0, m.start()-400): m.end()+400]):
            return True
    return False

def substance_set(doc):
    o = doc.get("openfda", {})
    subs = sorted(s.upper() for s in o.get("substance_name", [])) or \
           sorted(s.upper() for s in o.get("generic_name", ["UNKNOWN"]))
    route = ",".join(sorted(o.get("route", ["?"])))
    return "+".join(subs) + " | " + route

def negation_only(doc):
    text = field_text(doc, COMP_FIELDS)
    ms = list(ASP.finditer(text))
    if not ms: return False
    return all(NEG.search(text[max(0, m.start()-80):m.start()]) for m in ms)

    return [re.sub(r'\s+', ' ', text[max(0, m.start()-w):m.end()+w])
            for m in list(pat.finditer(text))[:n]]

def classify(doc):
    warn = field_text(doc, WARN_FIELDS)
    other_fields = [k for k, v in doc.items()
                    if isinstance(v, list) and k not in WARN_FIELDS
                    and k not in ("inactive_ingredient", "openfda", "description",
                                  "description_table", "spl_product_data_elements")]
    other = field_text(doc, other_fields)
    comp = field_text(doc, COMP_FIELDS)
    desc = field_text(doc, ["description"])
    t2 = tier2(warn)
    return dict(
        tier1=bool(PHE.search(warn) or PKU.search(warn)),
        tier2=t2,
        tier2_strict_mg=bool(t2 and MG_AFTER.search(warn)),
        mg_anywhere_warn=bool(MG_AFTER.search(warn)),
        relocated_tier2=tier2(other),
        relocated_fields=[f for f in other_fields if tier2(field_text(doc, [f]))],
        tier2_in_description=tier2(desc),
        phe_in_warn_no_pku=bool(PHE.search(warn) and not PKU.search(warn)),
        stub="indications_and_usage" not in doc,
        n_fields=len([k for k, v in doc.items() if isinstance(v, list)]),
        field_names=sorted(k for k, v in doc.items() if isinstance(v, list)),
        set_id=doc.get("set_id"), effective=doc.get("effective_time"),
        substance_set=substance_set(doc),
        brand=(doc.get("openfda", {}).get("brand_name") or ["?"])[0],
        generic=(doc.get("openfda", {}).get("generic_name") or ["?"])[0],
        manufacturer=(doc.get("openfda", {}).get("manufacturer_name") or ["?"])[0],
        routes=sorted(doc.get("openfda", {}).get("route", [])),
        dosage_forms=sorted(doc.get("openfda", {}).get("dosage_form", [])),
    )

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    q = (f'{BASE} AND (description:"aspartame" OR '
         f'spl_product_data_elements:"aspartame" OR inactive_ingredient:"aspartame")')
    docs, total = fetch(q)
    rows, excluded_active, neg_excluded, phe_active = [], 0, [], []
    for doc in docs:
        subs = " ".join(doc.get("openfda", {}).get("substance_name", []))
        if ASP.search(subs):
            excluded_active += 1; continue
        if re.search(r'phenylalanine', subs, re.I):
            phe_active.append(doc.get("set_id"))
        if negation_only(doc):
            neg_excluded.append(doc.get("set_id")); continue
        rows.append(classify(doc))
    n = len(rows)
    absent = [r for r in rows if not r["tier2"]]
    genuine = [r for r in absent if not r["relocated_tier2"] and not r["stub"]]
    present = [r for r in rows if r["tier2"]]
    summary = dict(
        api_total=total, excluded_active_aspartame=excluded_active,
        negation_only_excluded=len(neg_excluded), negation_set_ids=neg_excluded,
        phenylalanine_active_flagged=len(phe_active),
        n_docs=n, n_substance_sets=len({r["substance_set"] for r in rows}),
        tier1_present=sum(r["tier1"] for r in rows),
        tier2_present=len(present),
        tier2_strict_mg_present=sum(r["tier2_strict_mg"] for r in rows),
        tier2_present_no_mg=sum(r["tier2"] and not r["tier2_strict_mg"] for r in rows),
        tier2_absent=len(absent),
        absent_relocated=sum(r["relocated_tier2"] for r in absent),
        absent_stub=sum(r["stub"] and not r["relocated_tier2"] for r in absent),
        absent_tier2_in_description=sum(r["tier2_in_description"] for r in absent),
        genuine_absent=len(genuine),
        genuine_sets=len({r["substance_set"] for r in genuine}),
        genuine_top_sets=Counter(r["substance_set"] for r in genuine).most_common(15),
        route_counter=Counter(",".join(r["routes"]) or "MISSING" for r in rows),
        genuine_route_counter=Counter(",".join(r["routes"]) or "MISSING" for r in genuine),
        dosage_form_counter=Counter(",".join(r["dosage_forms"]) or "MISSING" for r in rows),
        all_substance_sets=Counter(r["substance_set"] for r in rows).most_common(40),
        genuine_docs=genuine,
        relocated_docs=[r for r in absent if r["relocated_tier2"]],
        stub_docs=[r for r in absent if r["stub"] and not r["relocated_tier2"]],
        present_no_mg_docs=[r for r in present if not r["tier2_strict_mg"]],
    )
    # controls / bounds (API counts)
    warn_pku = ('(warnings_and_cautions:"phenylketonurics" OR warnings:"phenylketonurics" '
                'OR precautions:"phenylketonurics" OR boxed_warning:"phenylketonurics")')
    summary["controls"] = dict(
        base_docs=count_only(BASE),
        base_warn_phenylketonurics=count_only(BASE + " AND " + warn_pku),
        base_warn_pku_and_aspartame_comp=count_only(BASE + " AND " + warn_pku +
            ' AND (description:"aspartame" OR spl_product_data_elements:"aspartame"'
            ' OR inactive_ingredient:"aspartame")'),
        base_comp_nutrasweet=count_only(BASE + ' AND (description:"nutrasweet" OR '
            'spl_product_data_elements:"nutrasweet")'),
        base_comp_e951=count_only(BASE + ' AND (description:"e951" OR '
            'spl_product_data_elements:"e951")'),
        base_any_phenylketonurics=count_only(BASE + ' AND "phenylketonurics"'),
        base_any_aspartame=count_only(BASE + ' AND "aspartame"'),
    )
    # Counter -> dict for json
    for k in ("route_counter", "genuine_route_counter", "dosage_form_counter"):
        summary[k] = dict(summary[k])
    (OUT / "phenylalanine.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: v for k, v in summary.items()
                      if k not in ("genuine_docs", "relocated_docs", "stub_docs",
                                   "present_no_mg_docs")}, indent=1))
    print("wrote", OUT / "phenylalanine.json")

if __name__ == "__main__":
    main()
