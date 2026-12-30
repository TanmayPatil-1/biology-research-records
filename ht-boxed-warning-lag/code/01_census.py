#!/usr/bin/env python3
"""Fresh census + splits + self-attacks for HT boxed-warning lag.
Source: openFDA drug/label (FDA SPL-derived), public API, no key.
Frame defined below; broader frame as sensitivity.
Label census incl. repackagers; NOT marketed share (marketed join is a
sensitivity), NOT prescription/patient exposure, NOT noncompliance:
FDA asked makers 2025-11-10 to submit revised labels; each label changes
when its revision is approved. Aggregates only are shipped; label rows stay in memory."""
import urllib.request, urllib.parse, urllib.error, json, os, csv, random, re, hashlib, datetime, statistics
from collections import Counter, defaultdict

GEN = ('(openfda.generic_name:"estradiol" OR openfda.generic_name:"conjugated estrogens" '
       'OR openfda.generic_name:"esterified estrogens" OR openfda.generic_name:"progesterone" '
       'OR openfda.generic_name:"medroxyprogesterone acetate" '
       'OR openfda.generic_name:"norethindrone acetate" OR openfda.generic_name:"drospirenone")')
IND = ('(indications_and_usage:"menopause" OR indications_and_usage:"vasomotor" '
       'OR indications_and_usage:"vulvar" OR indications_and_usage:"vaginal atrophy")')
BASE = f'{GEN} AND {IND} AND openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
# Broader: extra generic-name variants known to escape BASE (Premarin etc.)
GEN_B = ('(openfda.generic_name:"estradiol" OR openfda.generic_name:"conjugated estrogens" '
         'OR openfda.generic_name:"estrogens, conjugated" OR openfda.generic_name:"esterified estrogens" '
         'OR openfda.generic_name:"progesterone" OR openfda.generic_name:"medroxyprogesterone acetate" '
         'OR openfda.generic_name:"norethindrone acetate" OR openfda.generic_name:"drospirenone" '
         'OR openfda.generic_name:"estradiol valerate" OR openfda.generic_name:"estradiol cypionate" '
         'OR openfda.substance_name:"conjugated estrogens" OR openfda.substance_name:"esterified estrogens")')
BASE_B = f'{GEN_B} AND {IND} AND openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
OLD = 'boxed_warning:"probable dementia"'
HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE); RES = os.path.join(PKG, "results"); os.makedirs(RES, exist_ok=True)

def get(path, params):
    url = f"https://api.fda.gov/{path}.json?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.load(r)

def total(q):
    try: return get("drug/label", {"search": q, "limit": 1})["meta"]["results"]["total"]
    except urllib.error.HTTPError as e:
        if e.code == 404: return 0
        raise

def pair(base, extra=""):
    n = total(base + extra); o = total(base + f" AND {OLD}" + extra)
    return {"n": n, "old": o, "pct": round(100*o/n, 1) if n else None}

def download(base):
    # openFDA is slow per record; fetch 50-record pages, 4 concurrent.
    from concurrent.futures import ThreadPoolExecutor
    n = total(base); print(f"download n={n}", flush=True)
    def page(skip):
        d = get("drug/label", {"search": base, "limit": 50, "skip": skip})
        print(f"  page skip={skip} got={len(d['results'])}", flush=True)
        return d["results"]
    with ThreadPoolExecutor(max_workers=4) as ex:
        pages = list(ex.map(page, range(0, n, 50)))
    return [r for pg in pages for r in pg]

TEXTFIELDS = ["warnings_and_cautions","warnings","precautions","adverse_reactions",
              "information_for_patients","patient_medication_information",
              "clinical_studies","description","contraindications"]
def rows_of(recs):
    rows = []
    for r in recs:
        o = r.get("openfda", {})
        boxed = " ".join(r.get("boxed_warning", []))
        prod = o.get("product_ndc", []); orig = o.get("original_packager_product_ndc", [])
        repack = bool(orig) and not any(p.startswith(orig[0]) or orig[0].startswith(p) for p in prod)
        outside = {f: " ".join(r.get(f, [])).lower() for f in TEXTFIELDS}
        norm_box = re.sub(r"\s+", " ", boxed.lower()).strip()
        rows.append({
            "set_id": r.get("set_id",""), "brand": ";".join(o.get("brand_name",[])),
            "generic": ";".join(o.get("generic_name",[])),
            "manufacturer": ";".join(o.get("manufacturer_name",[])),
            "application": ";".join(o.get("application_number",[])),
            "route": ";".join(o.get("route",[])), "product_ndc": ";".join(prod),
            "packager_class": "repackager" if repack else "original",
            "effective_time": r.get("effective_time",""),
            "version": r.get("version",""),
            "has_boxed": bool(boxed.strip()),
            "old_dementia_box": "probable dementia" in boxed.lower(),
            "boxed_breast_cancer": "breast cancer" in boxed.lower(),
            "boxed_cardiovascular": "cardiovascular" in boxed.lower(),
            "boxed_endometrial": "endometrial" in boxed.lower(),
            "boxed_chars": len(boxed), "n_sections": len(r),
            "indication_chars": len(" ".join(r.get("indications_and_usage",[]))),
            "boxed_hash": hashlib.sha256(norm_box.encode()).hexdigest()[:12] if norm_box else "",
            "dementia_outside_box": any("probable dementia" in v for v in outside.values()),
            "dementia_anywhere": ("probable dementia" in boxed.lower()) or any("probable dementia" in v for v in outside.values()),
            "cardiovascular_outside_box": any("cardiovascular" in v for v in outside.values()),
            "breast_cancer_outside_box": any("breast cancer" in v for v in outside.values()),
            "_ind": " ".join(r.get("indications_and_usage",[])), "_boxed": boxed,
        })
    return rows

def agg(sub):
    n=len(sub); o=sum(x["old_dementia_box"] for x in sub)
    return {"n":n,"old":o,"pct":round(100*o/n,1) if n else None}

def era(e):
    return "pre_2025-11-10" if e<"20251110" else ("2025-11-10_to_2026-02-11" if e<"20260212" else "ge_2026-02-12")

rows = rows_of(download(BASE))
rows_b = rows_of(download(BASE_B))
extra_b = [x for x in rows_b if x["set_id"] not in {y["set_id"] for y in rows}]

splits = {
  "all": agg(rows), "broader_frame_all": agg(rows_b),
  "broader_frame_extra_only": agg(extra_b),
  "broader_vaginal": agg([x for x in rows_b if "VAGINAL" in x["route"].split(";")]),
  "packager": {k: agg([x for x in rows if x["packager_class"]==k]) for k in ("original","repackager")},
  "route": {rt: agg([x for x in rows if rt in x["route"].split(";")])
            for rt in sorted({t for x in rows for t in x["route"].split(";") if t})},
  "packager_x_route": {f"{pc}|{rt}": agg([x for x in rows if x["packager_class"]==pc and rt in x["route"].split(";")])
                       for pc in ("original","repackager") for rt in ("VAGINAL","ORAL","TRANSDERMAL","TOPICAL")},
  "era": {k: agg([x for x in rows if era(x["effective_time"])==k])
          for k in ("pre_2025-11-10","2025-11-10_to_2026-02-11","ge_2026-02-12")},
  "era_x_packager": {f"{e}|{pc}": agg([x for x in rows if era(x["effective_time"])==e and x["packager_class"]==pc])
                     for e in ("pre_2025-11-10","2025-11-10_to_2026-02-11","ge_2026-02-12")
                     for pc in ("original","repackager")},
  "era_x_route": {f"{e}|{rt}": agg([x for x in rows if era(x["effective_time"])==e and rt in x["route"].split(";")])
                  for e in ("pre_2025-11-10","2025-11-10_to_2026-02-11","ge_2026-02-12")
                  for rt in ("VAGINAL","ORAL","TRANSDERMAL")},
  "year": {y: agg([x for x in rows if x["effective_time"][:4]==y])
           for y in sorted({x["effective_time"][:4] for x in rows})},
  "original_plus_application": agg([x for x in rows if x["packager_class"]=="original" and x["application"]]),
  "original_oral_plus_application": agg([x for x in rows if x["packager_class"]=="original" and x["application"] and "ORAL" in x["route"].split(";")]),
  "original_transdermal_topical": agg([x for x in rows if x["packager_class"]=="original" and set(x["route"].split(";"))&{"TRANSDERMAL","TOPICAL"}]),
  "with_application": agg([x for x in rows if x["application"]]),
  "no_application": agg([x for x in rows if not x["application"]]),
  "distinct_manufacturers": len({x["manufacturer"] for x in rows}),
  "distinct_set_ids": len({x["set_id"] for x in rows}),
}
# distinct applications
apps = defaultdict(list)
for x in rows:
    for a in filter(None, x["application"].split(";")): apps[a].append(x)
splits["distinct_applications"] = {
  "n": len(apps),
  "old_any": sum(any(x["old_dementia_box"] for x in v) for v in apps.values()),
  "old_all": sum(all(x["old_dementia_box"] for x in v) for v in apps.values()),
  "mixed": sum(any(x["old_dementia_box"] for x in v) and not all(x["old_dementia_box"] for x in v) for v in apps.values()),
}
for k in ("old_any","old_all"):
    splits["distinct_applications"][k+"_pct"] = round(100*splits["distinct_applications"][k]/len(apps),1) if apps else None

# A3 duplication: unique boxed texts / dedup keys (one vote per key, old if any)
def dedup(keyfn, label):
    g = defaultdict(list)
    for x in rows: g[keyfn(x)].append(x)
    n=len(g); o=sum(any(x["old_dementia_box"] for x in v) for v in g.values())
    oa=sum(all(x["old_dementia_box"] for x in v) for v in g.values())
    return {"keys":n,"old_any":o,"pct_any":round(100*o/n,1) if n else None,
            "old_all":oa,"pct_all":round(100*oa/n,1) if n else None}
splits["dedup"] = {
  "boxed_text_hash": dedup(lambda x: x["boxed_hash"] or x["set_id"], "hash"),
  "application_route": dedup(lambda x: (x["application"] or x["set_id"], x["route"]), "ar"),
  "generic_route_application": dedup(lambda x: (x["generic"],x["route"],x["application"] or x["set_id"]), "gra"),
  "brand_manufacturer": dedup(lambda x: (x["brand"].lower(),x["manufacturer"].lower()), "bm"),
  "manufacturer_route_generic": dedup(lambda x: (x["manufacturer"].lower(),x["route"],x["generic"]), "mrg"),
}
# Relocation check
clean = [x for x in rows if not x["old_dementia_box"]]
clean_app = [x for x in clean if x["application"]]
def frac(sub, k): return {"n":len(sub),"k":sum(x[k] for x in sub),
                          "pct":round(100*sum(x[k] for x in sub)/len(sub),1) if sub else None}
splits["relocation"] = {
  "clean_all_dementia_outside_box": frac(clean,"dementia_outside_box"),
  "clean_with_application_dementia_outside_box": frac(clean_app,"dementia_outside_box"),
  "clean_with_application_cardiovascular_outside": frac(clean_app,"cardiovascular_outside_box"),
  "clean_with_application_breast_cancer_outside": frac(clean_app,"breast_cancer_outside_box"),
  "old_dementia_outside_box_too": frac([x for x in rows if x["old_dementia_box"]],"dementia_outside_box"),
  "all_dementia_anywhere": frac(rows,"dementia_anywhere"),
}
# Stub-label check
def stubstats(sub):
    if not sub: return {}
    return {"n":len(sub),
      "median_boxed_chars": statistics.median(x["boxed_chars"] for x in sub),
      "median_sections": statistics.median(x["n_sections"] for x in sub),
      "median_indication_chars": statistics.median(x["indication_chars"] for x in sub),
      "boxed_lt200": sum(x["boxed_chars"]<200 for x in sub),
      "sections_lt8": sum(x["n_sections"]<8 for x in sub),
      "no_boxed": sum(not x["has_boxed"] for x in sub)}
splits["stubs"] = {"old": stubstats([x for x in rows if x["old_dementia_box"]]),
                   "clean": stubstats(clean),
                   "old_excluding_stubs_boxed200_sections8":
                     agg([x for x in rows if x["boxed_chars"]>=200 and x["n_sections"]>=8])}

# Marketed-NDC join (openFDA drug/ndc): label counts as marketed-listed if
# any product_ndc has listing_expiration_date >= today and no past marketing_end.
today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d")
ndcs = sorted({p for x in rows for p in x["product_ndc"].split(";") if p})
ndc_info = {}
for i in range(0, len(ndcs), 25):
    chunk = ndcs[i:i+25]
    q = " OR ".join(f'product_ndc:"{c}"' for c in chunk)
    try:
        d = get("drug/ndc", {"search": q, "limit": 1000})
        for r in d["results"]:
            ndc_info[r.get("product_ndc","")] = {
                "listing_expiration_date": r.get("listing_expiration_date",""),
                "marketing_start_date": r.get("marketing_start_date",""),
                "marketing_end_date": r.get("marketing_end_date",""),
                "finished": r.get("finished"), "product_type": r.get("product_type","")}
    except urllib.error.HTTPError as e:
        if e.code != 404: raise
def marketed(x):
    hits = [ndc_info[p] for p in x["product_ndc"].split(";") if p in ndc_info]
    if not hits: return None
    return any((not h["listing_expiration_date"] or h["listing_expiration_date"]>=today)
               and (not h["marketing_end_date"] or h["marketing_end_date"]>=today) for h in hits)
for x in rows: x["marketed_listed"] = marketed(x)
splits["marketed_join"] = {
  "today": today, "ndcs_queried": len(ndcs), "ndcs_found": len(ndc_info),
  "labels_marketed_listed": agg([x for x in rows if x["marketed_listed"] is True]),
  "labels_not_marketed_listed": agg([x for x in rows if x["marketed_listed"] is False]),
  "labels_no_ndc_match": agg([x for x in rows if x["marketed_listed"] is None]),
  "marketed_original": agg([x for x in rows if x["marketed_listed"] is True and x["packager_class"]=="original"]),
  "marketed_vaginal": agg([x for x in rows if x["marketed_listed"] is True and "VAGINAL" in x["route"].split(";")]),
  "caveat": "NDC listing currency is a proxy for marketed status, not sales/prescriptions; repackager NDCs list independently."}

census_counts = {"all": pair(BASE), "vaginal": pair(BASE,' AND openfda.route:"VAGINAL"'),
                 "oral": pair(BASE,' AND openfda.route:"ORAL"'),
                 "transdermal": pair(BASE,' AND openfda.route:"TRANSDERMAL"'),
                 "eff_ge_20260212": pair(BASE," AND effective_time:[20260212 TO 20271231]"),
                 "broader_all": pair(BASE_B),
                 "broader_vaginal": pair(BASE_B,' AND openfda.route:"VAGINAL"')}
res = {"retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
       "frame_query": BASE, "broader_frame_query": BASE_B, "old_marker": OLD,
       "count_endpoint": census_counts, "splits": splits}
with open(os.path.join(RES,"results.json"),"w") as f: json.dump(res,f,indent=1)

# Row-level label rows are not written out: aggregates only.
# key-numbers table
kn = [("All labels in frame",splits["all"]),("Vaginal",splits["route"].get("VAGINAL")),
      ("Oral",splits["route"].get("ORAL")),("Transdermal",splits["route"].get("TRANSDERMAL")),
      ("Original-packager",splits["packager"]["original"]),
      ("Repackager",splits["packager"]["repackager"]),
      ("Original + application",splits["original_plus_application"]),
      ("Original oral + application",splits["original_oral_plus_application"]),
      ("Original transdermal/topical",splits["original_transdermal_topical"]),
      ("Era pre-2025-11-10",splits["era"]["pre_2025-11-10"]),
      ("Era 2025-11-10 to 2026-02-11",splits["era"]["2025-11-10_to_2026-02-11"]),
      ("Era >=2026-02-12",splits["era"]["ge_2026-02-12"]),
      ("Era >=2026-02-12 original",splits["era_x_packager"]["ge_2026-02-12|original"]),
      ("Era >=2026-02-12 repackager",splits["era_x_packager"]["ge_2026-02-12|repackager"]),
      ("Broader frame all",splits["broader_frame_all"]),
      ("Broader frame vaginal",splits["broader_vaginal"]),
      ("Marketed-listed labels (NDC proxy)",splits["marketed_join"]["labels_marketed_listed"]),
      ("Marketed-listed original",splits["marketed_join"]["marketed_original"]),
      ("Marketed-listed vaginal",splits["marketed_join"]["marketed_vaginal"])]
with open(os.path.join(RES,"key_numbers.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["subset","old_box","n","pct_old"])
    for name,v in kn:
        if v: w.writerow([name,v["old"],v["n"],v["pct"]])

# Fresh hand sample, fixed seed. The shipped 2026-12-30 sample also
# excluded set_ids from an earlier same-day sample (not shipped); a
# public re-run therefore draws from the full pool and its sample rows
# will differ, while the agreement check in 02 is the same procedure.
prior_ids=set()
rng=random.Random(20261231)
def rgrp(x):
    for rt in ("VAGINAL","ORAL","TRANSDERMAL"):
        if rt in x["route"].split(";"): return rt
    return "OTHER"
sample=[]
for marker,want in ((True,16),(False,16)):
    pool=[x for x in rows if x["old_dementia_box"]==marker]
    fresh=[x for x in pool if x["set_id"] not in prior_ids]
    by=defaultdict(list)
    for x in fresh: by[rgrp(x)].append(x)
    for v in by.values(): rng.shuffle(v)
    picked=[]
    while len(picked)<min(want,len(fresh)):
        for g in ("VAGINAL","ORAL","TRANSDERMAL","OTHER"):
            if by[g] and len(picked)<want: picked.append(by[g].pop())
    if len(picked)<want:  # top up from the full pool, flagged
        rest=[x for x in pool if x not in picked]; rng.shuffle(rest)
        picked+=rest[:want-len(picked)]
    sample+=picked
rng.shuffle(sample)
_sample_path=os.path.join(RES,"validation_sample.csv")
with open(_sample_path,"w",newline="") as f:
    w=csv.writer(f); w.writerow(["idx","set_id","brand","generic","manufacturer","application",
        "route","packager_class","effective_time","marker_old_box","in_prior_sample"])
    for i,x in enumerate(sample,1):
        w.writerow([i,x["set_id"],x["brand"],x["generic"],x["manufacturer"],x["application"],
                    x["route"],x["packager_class"],x["effective_time"],x["old_dementia_box"],
                    x["set_id"] in prior_ids])
print(json.dumps({"counts":census_counts,"all":splits["all"],"packager":splits["packager"],
  "era":splits["era"],"apps":splits["distinct_applications"],"dedup":splits["dedup"],
  "relocation":splits["relocation"],
  "stubs":splits["stubs"],"marketed":splits["marketed_join"],
  "broader":splits["broader_frame_all"],"broader_extra":splits["broader_frame_extra_only"],
  "sample_n":len(sample),"sample_prior_overlap":sum(x["set_id"] in prior_ids for x in sample)},indent=1))
