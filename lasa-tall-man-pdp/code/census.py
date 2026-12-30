#!/usr/bin/env python3
"""HUNT-A5 worker4 LASA/tall-man: SPL surface census for FDA-listed established names.
openFDA human Rx, original-packager, effective 2024+. Case-SENSITIVE tiers per PRESTATE.md.
Aggregates + short token contexts only; raw label text never written."""
import gzip, json, random, re, time, urllib.parse, urllib.request, urllib.error
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results"
BASE = ('openfda.product_type:"HUMAN PRESCRIPTION DRUG" AND '
        'openfda.is_original_packager:true AND effective_time:[20240101 TO 20261230]')

# FDA Name Differentiation Project list, verbatim recommended forms (43 names, 23 rows)
FDA_TML = {
 "acetohexamide":"acetoHEXAMIDE","acetazolamide":"acetaZOLAMIDE","bupropion":"buPROPion",
 "buspirone":"busPIRone","chlorpromazine":"chlorproMAZINE","chlorpropamide":"chlorproPAMIDE",
 "cisplatin":"CISplatin","carboplatin":"CARBOplatin","clomiphene":"clomiPHENE",
 "clomipramine":"clomiPRAMINE","cyclosporine":"cycloSPORINE","cycloserine":"cycloSERINE",
 "daunorubicin":"DAUNOrubicin","doxorubicin":"DOXOrubicin","dimenhydrinate":"dimenhyDRINATE",
 "diphenhydramine":"diphenhydrAMINE","dobutamine":"DOBUTamine","dopamine":"DOPamine",
 "glipizide":"glipiZIDE","glyburide":"glyBURIDE","hydralazine":"hydrALAZINE",
 "hydroxyzine":"hydrOXYzine","hydromorphone":"HYDROmorphone",
 "medroxyprogesterone":"medroxyPROGESTERone","methylprednisolone":"methylPREDNISolone",
 "methyltestosterone":"methylTESTOSTERone","migalastat":"migALAstat","miglustat":"migLUstat",
 "mitoxantrone":"mitoXANTRONE","nicardipine":"niCARdipine","nifedipine":"NIFEdipine",
 "prednisone":"predniSONE","prednisolone":"prednisoLONE","risperidone":"risperiDONE",
 "ropinirole":"rOPINIRole","sulfadiazine":"sulfADIAZINE","sulfisoxazole":"sulfiSOXAZOLE",
 "tolazamide":"TOLAZamide","tolbutamide":"TOLBUTamide","trazodone":"traZODone",
 "tramadol":"traMADol","vinblastine":"vinBLAStine","vincristine":"vinCRIStine",
}
CONTROLS = ["metformin", "lisinopril", "atorvastatin"]  # metformin is ISMP Table 2; lisinopril/atorvastatin clean controls
MIXED_RE = re.compile(r'\b[A-Za-z]{2,}[a-z][A-Z][A-Za-z]*\b')

def fetch(q, cap=None):
    docs, skip, total = [], 0, None
    while total is None or skip < total:
        if cap and len(docs) >= cap: break
        url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode(
            {"search": q, "limit": 100, "skip": skip})
        req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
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
        time.sleep(0.35)
    return (docs[:cap] if cap else docs), total

def classify_token(tok, tml_form):
    if tml_form and tok == tml_form: return "t1_exact"
    if tok.islower(): return "lower"
    if tok.isupper(): return "caps"
    if tok == tok.capitalize(): return "title"
    if sum(c.isupper() for c in tok) >= 2: return "t2_variant"
    return "other_mixed"  # single internal capital etc.

def scan_doc(doc, name, tml_form):
    pat = re.compile(r'\b' + re.escape(name) + r'\b', re.I)
    counts = Counter(); contexts = []; spde_present = False; fields_hit = Counter()
    for k, v in doc.items():
        if not isinstance(v, list) or k == "openfda": continue
        text = " ".join(str(x) for x in v)
        for m in pat.finditer(text):
            cls = classify_token(m.group(0), tml_form)
            counts[cls] += 1; fields_hit[k] += 1
            if k == "spl_product_data_elements" and cls in ("t1_exact", "t2_variant"):
                spde_present = True
            if cls in ("t1_exact", "t2_variant") and len(contexts) < 3:
                contexts.append({"field": k, "cls": cls, "rendering": m.group(0),
                    "ctx": re.sub(r'\s+', ' ', text[max(0, m.start()-90):m.end()+90])})
    return counts, contexts, spde_present, fields_hit

def doc_meta(doc, name):
    o = doc.get("openfda", {})
    brand = (o.get("brand_name") or ["?"])[0]
    subs = o.get("substance_name", [])
    return dict(
        set_id=doc.get("set_id"), effective=doc.get("effective_time"),
        year=(doc.get("effective_time") or "????")[:4],
        brand=brand, generic=(o.get("generic_name") or ["?"])[0],
        substances=subs, combo=len(subs) > 1,
        generic_product=name in brand.lower(),
        stub="indications_and_usage" not in doc,
        generic_name_case=("caps" if (o.get("generic_name") or [""])[0].isupper()
                           else "non-caps"),
    )

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    per_name, rows, mixed_examples = {}, [], Counter()
    pooled = {}  # set_id -> dict(names=set, present=bool, absent=bool, meta)
    for name, tml in sorted(FDA_TML.items()):
        docs, total = fetch(f'{BASE} AND openfda.substance_name:"{name}"')
        agg = Counter(); tok_counts = Counter()
        for doc in docs:
            counts, contexts, spde, fields_hit = scan_doc(doc, name, tml)
            meta = doc_meta(doc, name)
            tok_counts.update(counts)
            occurs = sum(counts.values()) > 0
            present = counts["t1_exact"] + counts["t2_variant"] > 0
            caps_only = occurs and counts["caps"] == sum(counts.values())
            agg["docs"] += 1
            agg["stub"] += meta["stub"]; agg["combo"] += meta["combo"]
            agg["generic_product"] += meta["generic_product"]
            agg["brand_product"] += not meta["generic_product"]
            agg["name_absent"] += not occurs
            agg["present_t1"] += counts["t1_exact"] > 0
            agg["present_t2only"] += present and counts["t1_exact"] == 0
            agg["present_any"] += present
            agg["present_spde"] += spde
            agg["absent"] += occurs and not present
            agg["absent_caps_only"] += occurs and not present and caps_only
            agg["absent_brand"] += occurs and not present and not meta["generic_product"]
            agg["absent_generic"] += occurs and not present and meta["generic_product"]
            agg["absent_combo"] += occurs and not present and meta["combo"]
            agg[f"year_{meta['year']}"] += 1
            agg[f"absent_year_{meta['year']}"] += occurs and not present
            agg[f"present_year_{meta['year']}"] += present
            if len(mixed_examples) < 400:
                text = " ".join(str(x) for k, v in doc.items()
                                if isinstance(v, list) and k != "openfda" for x in v)
                for m in MIXED_RE.finditer(text[:200000]):
                    mixed_examples[m.group(0)] += 1
                    if sum(mixed_examples.values()) > 20000: break
            rows.append(dict(name=name, tml=tml, occurs=occurs, present=present,
                t1=counts["t1_exact"], t2=counts["t2_variant"], caps_only=caps_only,
                contexts=contexts, **{k: meta[k] for k in
                ("set_id","effective","year","brand","generic","combo",
                 "generic_product","stub","generic_name_case")}))
            p = pooled.setdefault(meta["set_id"], dict(names=set(), present=False,
                                                      absent=False, occurs=False))
            p["names"].add(name); p["present"] |= present
            p["occurs"] |= occurs; p["absent"] |= occurs and not present
        per_name[name] = dict(tml=tml, api_total=total, **dict(agg),
                              token_counts=dict(tok_counts))
        print(name, "total", total, "present", agg["present_any"],
              "absent", agg["absent"], "name_absent", agg["name_absent"], flush=True)

    controls = {}
    for name in CONTROLS:
        docs, total = fetch(f'{BASE} AND openfda.substance_name:"{name}"', cap=100)
        agg = Counter(); tok = Counter()
        for doc in docs:
            counts, contexts, spde, _ = scan_doc(doc, name, None)
            tok.update(counts); agg["docs"] += 1
            agg["present_t2style"] += counts["t2_variant"] > 0
            agg["occurs"] += sum(counts.values()) > 0
        controls[name] = dict(api_total=total, fetched=len(docs), **dict(agg),
                              token_counts=dict(tok))
        print("CONTROL", name, dict(agg), dict(tok), flush=True)

    pooled_agg = Counter()
    for sid, p in pooled.items():
        pooled_agg["docs"] += 1
        pooled_agg["multi_name_docs"] += len(p["names"]) > 1
        pooled_agg["present_any"] += p["present"]
        pooled_agg["absent_all_names"] += p["occurs"] and not p["present"]
        pooled_agg["name_absent_all"] += not p["occurs"]
    rng = random.Random(20261230)
    present_rows = [r for r in rows if r["present"]]
    absent_rows = [r for r in rows if r["occurs"] and not r["present"]]
    validation = dict(
        present_sample=rng.sample(present_rows, min(30, len(present_rows))),
        absent_sample=rng.sample(absent_rows, min(30, len(absent_rows))))
    summary = dict(per_name=per_name, pooled=dict(pooled_agg), controls=controls,
                   mixed_case_examples=dict(mixed_examples.most_common(40)),
                   n_doc_name_rows=len(rows))
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1))
    (OUT / "rows.json").write_text(json.dumps(rows, indent=1))
    (OUT / "validation_sample.json").write_text(json.dumps(validation, indent=1))
    print("POOLED", dict(pooled_agg))
    print("MIXED EXAMPLES", mixed_examples.most_common(20))

if __name__ == "__main__":
    main()
