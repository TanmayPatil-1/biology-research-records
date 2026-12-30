#!/usr/bin/env python3
"""Full census: cephalosporin SPL documents carrying the penicillin
cross-hypersensitivity "10%" figure. See ../PRESTATE.md for the frozen
universe/classification definitions.

Usage:
  python3 census.py fetch    # RxClass ingredient list + openFDA label docs -> $CEPH_RAW (default /tmp/ceph-census)
  python3 census.py analyze  # classify, write aggregate CSV/JSON to ../results/, validation snippets to $CEPH_RAW
Raw label documents are never written into the package; only aggregates are.
"""
import csv, gzip, json, os, re, sys, time, urllib.parse, urllib.request
from collections import Counter, defaultdict

RAW = os.environ.get("CEPH_RAW", "/tmp/ceph-census")
HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "..", "results")
SNAPSHOT = "2026-12-30"
BASE = ('openfda.product_type:"HUMAN PRESCRIPTION DRUG" '
        'AND effective_time:[20240101 TO 20261230]')
QUERIES = {
    "substance": BASE + " AND (openfda.substance_name:CEF* OR openfda.substance_name:CEPH*)",
    "generic":   BASE + " AND (openfda.generic_name:CEF* OR openfda.generic_name:CEPH*)",
}
RXCLASS_URL = ("https://rxnav.nlm.nih.gov/REST/rxclass/classMembers.json"
               "?classId=N0000175488&relaSource=DAILYMED")  # DailyMed EPC Cephalosporin Antibacterial

# Conventional generation assignment (cefoxitin/cefotetan = cephamycins, grouped 2nd;
# cefiderocol = siderophore, grouped 5th/other). Assignment is ours, stated in REPORT.
GENERATION = {
    "cefazolin": "1st", "cefadroxil": "1st", "cephalexin": "1st",
    "cefaclor": "2nd", "cefuroxime": "2nd", "cefprozil": "2nd",
    "cefoxitin": "2nd (cephamycin)", "cefotetan": "2nd (cephamycin)",
    "cefdinir": "3rd", "cefditoren": "3rd", "cefixime": "3rd",
    "cefpodoxime": "3rd", "ceftibuten": "3rd", "cefotaxime": "3rd",
    "ceftizoxime": "3rd", "ceftriaxone": "3rd", "ceftazidime": "3rd",
    "cefepime": "4th",
    "ceftaroline": "5th/other", "ceftobiprole": "5th/other",
    "ceftolozane": "5th/other", "cefiderocol": "5th/other (siderophore)",
}
SALT_WORDS = {"SODIUM", "HYDROCHLORIDE", "AXETIL", "PROXETIL", "FOSAMIL",
              "MEDOCARIL", "SULFATE", "TOSYLATE", "DISODIUM", "MONOHYDRATE",
              "ANHYDROUS", "DIHYDRATE", "INJECTION"}

def get_json(url):
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip",
                                                "User-Agent": "openbiology-census/1.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return json.loads(raw)

def fetch():
    os.makedirs(RAW, exist_ok=True)
    rx = get_json(RXCLASS_URL)
    json.dump(rx, open(os.path.join(RAW, "rxclass.json"), "w"))
    members = sorted({m["minConcept"]["name"] for m in rx["drugMemberGroup"]["drugMember"]})
    print("RxClass ingredients:", len(members), members)
    meta = {}
    docs = {}
    for name, q in QUERIES.items():
        skip, total = 0, None
        while total is None or skip < total:
            url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode(
                {"search": q, "limit": 100, "skip": skip})
            d = get_json(url)
            total = d["meta"]["results"]["total"]
            meta[name] = {"query": q, "total": total,
                          "api_last_updated": d["meta"].get("last_updated")}
            for doc in d["results"]:
                docs[doc["id"]] = doc
            skip += 100
            print(name, "total", total, "fetched skip", skip, "union", len(docs), flush=True)
            time.sleep(0.4)
    json.dump({"snapshot": SNAPSHOT, "queries": meta, "rxclass_url": RXCLASS_URL,
               "rxclass_members": members, "docs": list(docs.values())},
              open(os.path.join(RAW, "labels.json"), "w"))
    print("union docs", len(docs))

# ---------- classification ----------
EXCLUDE_FIELDS = {"openfda", "id", "set_id", "version", "effective_time",
                  "spl_product_data_elements"}
# v2 (post-validation amendment, see REPORT): allergy-specific context only.
# v1 "penicillin" anywhere let microbiology "penicillin-binding proteins" +
# unrelated % (protein binding, probenecid AUC) manufacture numeric_other.
PEN = r"penicill[iIl]n"  # OCR-tolerant: SPL text contains "PENICILLlNS"
CTX = re.compile(r"cross[-\s]?(hypersensitiv|sensitiv|reactiv)|" + PEN +
                 r"[-\s]?(allergy|sensitive)|history of " + PEN +
                 r"|hypersensitivity to " + PEN, re.I)
PCT = re.compile(r"(up to|approximately|approx\.?|about|less than|under|over|>|<|≤|≥)?\s*"
                 r"(\d+(?:\.\d+)?)\s*(?:[-–—]|to)\s*(\d+(?:\.\d+)?)\s*%|"
                 r"(up to|approximately|approx\.?|about|less than|under|over|>|<|≤|≥)?\s*"
                 r"(\d+(?:\.\d+)?)\s*%|"
                 r"(up to\s+)?ten\s+percent", re.I)
WARN_CTX = re.compile(r"hypersensitiv|allerg|cross[-\s]?reactiv|caution|contraindicat|anaphylax", re.I)

def narrative(doc, include_pde=False):
    parts = {}
    for k, v in doc.items():
        if k in EXCLUDE_FIELDS and not (include_pde and k == "spl_product_data_elements"):
            continue
        if isinstance(v, list):
            parts[k] = "\n".join(str(x) for x in v)
        elif isinstance(v, str):
            parts[k] = v
    return parts

def classify(doc, include_pde=False):
    fields = narrative(doc, include_pde)
    text = "\n".join(fields.values())
    low = text.lower()
    hits10, hits_other, subtypes = [], [], Counter()
    for m in PCT.finditer(text):
        window = text[max(0, m.start() - 300): m.end() + 300]
        if not CTX.search(window):
            continue
        if m.group(0).lower().strip().endswith("ten percent"):
            val, sub = 10.0, "ten_percent_spelled"
        elif m.group(3) is not None:  # range a-b% / a to b%
            val = float(m.group(3)); sub = "range_ending_10" if val == 10 else "range_other"
        else:
            val = float(m.group(5))
            qual = (m.group(4) or "").lower()
            sub = ("up_to_10" if qual == "up to" else
                   "approx_10" if qual.startswith(("approx", "about")) else
                   "bare_10") if val == 10 else "other_number"
        snip = re.sub(r"\s+", " ", text[max(0, m.start() - 160): m.end() + 160])
        (hits10 if val == 10 else hits_other).append({"match": m.group(0), "subtype": sub, "snippet": snip})
        subtypes[sub] += 1
    # warning without number: penicillin (not penicillin-binding) near allergy context
    warn = False
    for m in re.finditer(r"penicill[iIl]n(?![-\s]?binding|ase)|beta[-\s]?lactam(?!ase)", low):
        if WARN_CTX.search(low[max(0, m.start() - 300): m.end() + 300]):
            warn = True; break
    if not warn and re.search(r"cross[-\s]?(hypersensitiv|sensitiv|reactiv)", low):
        warn = True
    cat = ("numeric_10" if hits10 else "numeric_other" if hits_other else
           "warning_no_number" if warn else "no_mention")
    sections = sorted(k for k, v in fields.items()
                      if re.search(r"up to\s+10\s*%", v, re.I) and CTX.search(v))
    return {"category": cat, "subtypes": dict(subtypes),
            "hits10": hits10, "hits_other": hits_other,
            "up_to_10_anywhere": bool(re.search(r"up to\s+10\s*%", text, re.I)),
            "pct10_anywhere": bool(re.search(r"(?<![\d.])10\s*%", text)),
            "figure_sections": sections, "text_chars": len(text),
            "has_warning_field": any(k in doc for k in
                ("warnings", "warnings_and_cautions", "contraindications")),
            "has_indications": "indications_and_usage" in doc}

def canonical(name, ingredients):
    toks = [t for t in re.split(r"[^A-Z]+", name.upper()) if t and t not in SALT_WORDS]
    for t in toks:
        if t.lower() in ingredients:
            return t.lower()
    return None

def analyze():
    data = json.load(open(os.path.join(RAW, "labels.json")))
    ingredients = sorted({re.sub(r"\s+(anhydrous)$", "", m) for m in data["rxclass_members"]})
    rows, unmapped = [], []
    for doc in data["docs"]:
        of = doc.get("openfda", {})
        ings = []
        for s in of.get("substance_name", []):
            c = canonical(s, ingredients)
            if c and c not in ings:
                ings.append(c)
        if not ings:
            for g in of.get("generic_name", []):
                c = canonical(g, ingredients)
                if c and c not in ings:
                    ings.append(c)
        cls = classify(doc)
        cls_pde = classify(doc, include_pde=True)
        app = (of.get("application_number") or [""])[0]
        row = {
            "id": doc["id"], "set_id": doc.get("set_id", ""),
            "ingredients": ings, "generic_name": (of.get("generic_name") or [""])[0],
            "brand_name": (of.get("brand_name") or [""])[0],
            "manufacturer": (of.get("manufacturer_name") or [""])[0],
            "route": ";".join(of.get("route", [])),
            "original_packager": (of.get("is_original_packager") or [None])[0],
            "application": app,
            "app_type": ("ANDA (generic)" if app.startswith("ANDA") else
                         "NDA/BLA (brand-originator)" if app[:3] in ("NDA", "BLA") else "unknown"),
            "effective_time": doc.get("effective_time", ""),
            # v2 stub: no warning/contraindication AND no indications field
            # (Dear-HCP-letter / PDP-only SPLs), regardless of length
            "stub": (not cls["has_warning_field"] and not cls["has_indications"]),
            **{k: cls[k] for k in ("category", "subtypes", "up_to_10_anywhere",
                                   "pct10_anywhere", "figure_sections", "text_chars")},
            "category_incl_pde": cls_pde["category"],
            "hits10": cls["hits10"], "hits_other": cls["hits_other"],
        }
        (rows if ings else unmapped).append(row)
    json.dump({"rows": rows, "unmapped": unmapped, "ingredients": ingredients,
               "queries": data["queries"], "snapshot": data["snapshot"]},
              open(os.path.join(RAW, "classified.json"), "w"))
    print("docs mapped", len(rows), "unmapped", len(unmapped),
          [(u["generic_name"], u["brand_name"]) for u in unmapped])
    print("stubs", sum(r["stub"] for r in rows))
    print(Counter(r["category"] for r in rows if not r["stub"]))
    write_aggregates(rows, unmapped, ingredients, data)

CATS = ["numeric_10", "numeric_other", "warning_no_number", "no_mention"]

def agg(rows):
    c = Counter(r["category"] for r in rows)
    n = len(rows)
    return {"n_docs": n, **{k: c.get(k, 0) for k in CATS},
            "pct_numeric_10": round(100 * c["numeric_10"] / n, 1) if n else None}

def write_aggregates(rows, unmapped, ingredients, data):
    os.makedirs(RESULTS, exist_ok=True)
    primary = [r for r in rows if not r["stub"]]
    # per-ingredient
    with open(os.path.join(RESULTS, "per_ingredient.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ingredient", "generation", "n_docs", "numeric_10", "numeric_other",
                    "warning_no_number", "no_mention", "pct_numeric_10",
                    "n_original_packager", "numeric_10_original_packager",
                    "routes", "n_manufacturers"])
        for ing in ingredients:
            sub = [r for r in primary if ing in r["ingredients"]]
            orig = [r for r in sub if r["original_packager"] is True]
            a = agg(sub)
            w.writerow([ing, GENERATION.get(ing, "?"), a["n_docs"], a["numeric_10"],
                        a["numeric_other"], a["warning_no_number"], a["no_mention"],
                        a["pct_numeric_10"], len(orig),
                        sum(r["category"] == "numeric_10" for r in orig),
                        ";".join(sorted({r["route"] for r in sub if r["route"]})),
                        len({r["manufacturer"] for r in sub})])
    # strata
    def strata(keyfn, fname, label):
        groups = defaultdict(list)
        for r in primary:
            for k in keyfn(r):
                groups[k].append(r)
        with open(os.path.join(RESULTS, fname), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow([label, "n_docs", *CATS, "pct_numeric_10"])
            for k in sorted(groups, key=lambda x: -len(groups[x])):
                a = agg(groups[k])
                w.writerow([k, a["n_docs"], *[a[c] for c in CATS], a["pct_numeric_10"]])
    strata(lambda r: [GENERATION.get(r["ingredients"][0], "?")], "by_generation.csv", "generation")
    strata(lambda r: [r["route"] or "unknown"], "by_route.csv", "route")
    strata(lambda r: ["original_packager" if r["original_packager"] is True else
                      "repackager_or_unflagged"], "by_packager.csv", "packager")
    strata(lambda r: [r["app_type"]], "by_application_type.csv", "application_type")
    strata(lambda r: [r["effective_time"][:4]], "by_effective_year.csv", "effective_year")
    # manufacturer concentration among numeric_10
    mfr = Counter(r["manufacturer"] for r in primary if r["category"] == "numeric_10")
    with open(os.path.join(RESULTS, "manufacturer_concentration.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["manufacturer", "numeric_10_docs"])
        for k, v in mfr.most_common(20):
            w.writerow([k, v])
    summary = {
        "snapshot": data["snapshot"], "queries": data["queries"],
        "rxclass_ingredients_enumerated": ingredients,
        "docs_fetched_union": len(rows) + len(unmapped),
        "docs_unmapped": len(unmapped),
        "unmapped_generic_names": [u["generic_name"] for u in unmapped],
        "stubs_excluded": sum(r["stub"] for r in rows),
        "primary": agg(primary),
        "primary_incl_stubs": agg(rows),
        "primary_original_packager": agg([r for r in primary if r["original_packager"] is True]),
        "primary_repackager_or_unflagged": agg([r for r in primary if r["original_packager"] is not True]),
        "up_to_10_anywhere_primary": sum(r["up_to_10_anywhere"] for r in primary),
        "pct10_anywhere_primary": sum(r["pct10_anywhere"] for r in primary),
        "category_changes_incl_pde": sum(r["category"] != r["category_incl_pde"] for r in primary),
        "subtypes_primary": dict(Counter(s for r in primary for s, n in r["subtypes"].items()
                                         for _ in range(n))),
        "figure_sections_primary": dict(Counter(s for r in primary for s in r["figure_sections"])),
        "ingredients_with_docs": sorted({i for r in primary for i in r["ingredients"]}),
        "ingredients_zero_docs": [i for i in ingredients
                                  if not any(i in r["ingredients"] for r in primary)],
        "multi_ingredient_docs": sum(len(r["ingredients"]) > 1 for r in primary),
        "dedup_ingredient_x_manufacturer": {
            "units": len({(r["ingredients"][0], r["manufacturer"]) for r in primary}),
            "units_any_numeric_10": len({(r["ingredients"][0], r["manufacturer"])
                                         for r in primary if r["category"] == "numeric_10"}),
            "units_all_numeric_10": None},
        "cephalexin_share_of_primary": round(
            sum("cephalexin" in r["ingredients"] for r in primary) / len(primary), 3),
    }
    units = defaultdict(list)
    for r in primary:
        units[(r["ingredients"][0], r["manufacturer"])].append(r["category"])
    summary["dedup_ingredient_x_manufacturer"]["units_all_numeric_10"] = sum(
        all(c == "numeric_10" for c in v) for v in units.values())
    json.dump(summary, open(os.path.join(RESULTS, "summary.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))

if __name__ == "__main__":
    {"fetch": fetch, "analyze": analyze}[sys.argv[1]]()
