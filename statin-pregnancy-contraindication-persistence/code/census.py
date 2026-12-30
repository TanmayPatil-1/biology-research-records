#!/usr/bin/env python3
"""Statin pregnancy contraindication persistence: label census +
marketed-status join (FDA NDC Directory daily text file
+ Orange Book EOBZIP) + NDC-labeler classification sensitivity
(C1 name proxy / C2 source-NDC structural / C3 labeler-vs-applicant).

Inputs (downloaded to /tmp only, never workspace):
  /tmp/statin-pregnancy (or $STATIN_TMP)/product.txt, package.txt   (ndctext.zip, FDA daily)
  /tmp/statin-pregnancy (or $STATIN_TMP)/products.txt               (Orange Book EOBZIP_2026_11)
Row-level output: /tmp/statin-pregnancy (or $STATIN_TMP)/rows.json (not workspace).
Aggregates: ../results/aggregates.json + CSVs.
"""
import json, urllib.parse, urllib.request, urllib.error, time, os, re, hashlib
import collections, csv, datetime
from concurrent.futures import ThreadPoolExecutor

BASE = "https://api.fda.gov/drug/label.json"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TMP = os.environ.get("STATIN_TMP", "/tmp/statin-pregnancy")
TODAY = os.environ.get("SNAPSHOT_DATE", "20261230")
STATINS = ["atorvastatin", "fluvastatin", "lovastatin", "pitavastatin",
           "pravastatin", "rosuvastatin", "simvastatin"]
ACTIVES = STATINS + ["ezetimibe", "amlodipine", "niacin", "fenofibrate",
                     "aspirin", "sitagliptin", "bempedoic", "choline"]
PREG = "(contraindications:pregnancy OR contraindications:pregnant)"
WHOLE_UPD = '"when pregnancy is recognized"'

# C1: name-marker tiers (comparator)
REPACK = ["a-s medication", "aphena", "bryant ranch", "proficient rx", "nucare",
          "direct rx", "direct_rx", "directrx", "remedyrepack", "unit dose",
          "unit-dose", "h.j. harkins", "lake erie", "blu pharmaceuticals",
          "medical packaging", "neil medical", "dispensing solutions",
          "physicians total care", "central admixture", "golden state",
          "preferred pharmaceuticals", "southwind", "contract pharmacy",
          "quality care products", "legacy pharmaceutical packaging", "pd-rx",
          "northwind", "stat rx", "rxchange", "tagi", "vaxserve",
          "fff enterprises", "avpak", "repack", "prepack", "packaging",
          "ncs healthcare", "vangard", "boswell", "bps wholesale"]
DISTRIB = ["cardinal", "northstar", "quallent", "coupler", "amerisource",
           "mckesson", "cencora", "optum", "cvs", "walgreens", "rite aid",
           "kroger", "publix", "walmart"]
def tier_c1(m):
    ml = (m or "").lower()
    if any(r in ml for r in REPACK): return "R"
    if any(d in ml for d in DISTRIB): return "D"
    return "O"

def q(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    for a in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 research"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            if a == 5: raise
            time.sleep(3 * (a + 1))
        except Exception:
            if a == 5: raise
            time.sleep(3 * (a + 1))

def total(s):
    d = q({"search": s, "limit": 1})
    return (d["meta"]["results"]["total"], d["meta"]) if d else (0, None)

def terms(s, f):
    d = q({"search": s, "count": f, "limit": 1000})
    return {r["term"]: r["count"] for r in d["results"]} if d else {}

# ---------- 1. count-query census (independent) ----------
out = {"fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
       "count_census": {}, "meta": None}
bases = {}
for s in STATINS:
    v = terms(f'openfda.generic_name:"{s}"', "openfda.generic_name.exact")
    single = [g for g in v if not any(a in g.lower() for a in ACTIVES if a != s)
              and " and " not in g.lower()]
    combo = [g for g in v if g not in single]
    base = "(" + " OR ".join(f'openfda.generic_name.exact:"{g}"' for g in single) + ")"
    bases[s] = base
    n, meta = total(base); out["meta"] = meta
    r = {"variants": v, "single": single, "combo": combo, "n": n,
         "residue": total(f"{base} AND {PREG}")[0],
         "whole_updated": total(f"{base} AND {WHOLE_UPD}")[0],
         "both": total(f"{base} AND {PREG} AND {WHOLE_UPD}")[0],
         "catX": total(f'{base} AND "pregnancy category x"')[0],
         "origpack_exists": total(f"{base} AND _exists_:openfda.original_packager_product_ndc")[0],
         "residue_origpack": total(f"{base} AND {PREG} AND _exists_:openfda.original_packager_product_ndc")[0],
         "dedup_setids": len(terms(base, "openfda.spl_set_id.exact"))}
    r["neither"] = n - r["residue"] - r["whole_updated"] + r["both"]
    if combo:
        cs = "(" + " OR ".join(f'openfda.generic_name.exact:"{g}"' for g in combo) + ")"
        r["combo_n"] = total(cs)[0]; r["combo_residue"] = total(f"{cs} AND {PREG}")[0]
    out["count_census"][s] = r
    print("count", s, n, "res", r["residue"], "upd", r["whole_updated"],
          "neither", r["neither"], "origpack", r["origpack_exists"], flush=True)

# ---------- 2. document-level fetch, all docs ----------
def fetch_page(job):
    s, skip = job
    d = q({"search": bases[s], "limit": 25, "skip": skip})
    rows = []
    for doc in (d["results"] if d else []):
        of = doc.get("openfda", {})
        def txt(f): return " ".join(doc.get(f, []) or [])
        contra = txt("contraindications")
        whole = " ".join(txt(f) for f in doc if isinstance(doc.get(f), list)).lower()
        def norm(t):
            t = re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", t.lower()))
            for w in STATINS + ["tablets", "tablet", "capsules", "capsule",
                                "extended", "release", "sodium", "calcium", "magnesium"]:
                t = t.replace(w, "<X>")
            return t.strip()
        rows.append({
            "substance": s, "set_id": doc.get("set_id", ""), "doc_id": doc.get("id", ""),
            "effective": doc.get("effective_time", ""), "version": doc.get("version", ""),
            "generic": of.get("generic_name") or [], "brand": of.get("brand_name") or [],
            "manufacturer": (of.get("manufacturer_name") or [""])[0],
            "apps": of.get("application_number") or [],
            "product_ndcs": of.get("product_ndc") or [],
            "package_ndcs": of.get("package_ndc") or [],
            "orig_packager_ndcs": of.get("original_packager_product_ndc") or [],
            "is_original_packager": of.get("is_original_packager") or [],
            "residue": bool(re.search(r"pregnan", contra, re.I)),
            "contra_lact": bool(re.search(r"lactation|breastfeeding|nursing", contra, re.I)),
            "updated": "when pregnancy is recognized" in whole,
            "catX": "pregnancy category x" in whole,
            "contra_hash": hashlib.sha1(norm(contra).encode()).hexdigest()[:12],
            "contra_snippet": re.sub(r"\s+", " ", contra)[:400],
        })
    return rows

jobs = [(s, skip) for s in STATINS
        for skip in range(0, out["count_census"][s]["n"], 25)]
with ThreadPoolExecutor(max_workers=8) as ex:
    docs = [r for rows in ex.map(fetch_page, jobs) for r in rows]
# dedup by set_id (rosuvastatin dual-generic doc appears once per base query;
# guard anyway)
seen, uniq = set(), []
for d in docs:
    if d["set_id"] in seen: continue
    seen.add(d["set_id"]); uniq.append(d)
docs = uniq
print("docs fetched", len(docs), flush=True)
json.dump(docs, open(os.path.join(TMP, "rows.json"), "w"))

# ---------- 3. NDC Directory (daily text) ----------
label_product_ndcs = {p for d in docs for p in d["product_ndcs"]}
label_package_ndcs = {p for d in docs for p in d["package_ndcs"]}
STATIN_SUBST = {  # substance name -> ingredient
    "ATORVASTATIN CALCIUM": "atorvastatin", "ATORVASTATIN": "atorvastatin",
    "ATORVASTATIN CALCIUM TRIHYDRATE": "atorvastatin",
    "ATORVASTATIN CALCIUM PROPYLENE GLYCOL SOLVATE": "atorvastatin",
    "FLUVASTATIN SODIUM": "fluvastatin", "FLUVASTATIN": "fluvastatin",
    "LOVASTATIN": "lovastatin",
    "PITAVASTATIN CALCIUM": "pitavastatin", "PITAVASTATIN MAGNESIUM": "pitavastatin",
    "PITAVASTATIN SODIUM": "pitavastatin", "PITAVASTATIN": "pitavastatin",
    "PRAVASTATIN SODIUM": "pravastatin", "PRAVASTATIN": "pravastatin",
    "ROSUVASTATIN CALCIUM": "rosuvastatin", "ROSUVASTATIN": "rosuvastatin",
    "SIMVASTATIN": "simvastatin"}
ndc_products = []          # single-statin products + any label-joined product
with open(os.path.join(TMP, "product.txt"), encoding="utf-8", errors="replace") as fh:
    for row in csv.DictReader(fh, delimiter="\t"):
        substs = [x.strip().upper() for x in (row["SUBSTANCENAME"] or "").split(";") if x.strip()]
        single_ing = STATIN_SUBST.get(substs[0]) if len(substs) == 1 else None
        if single_ing or row["PRODUCTNDC"] in label_product_ndcs:
            row["_single_ing"] = single_ing
            row["_spl_doc"] = row["PRODUCTID"].rsplit("_", 1)[-1]
            ndc_products.append(row)
prod_ids = {r["PRODUCTID"] for r in ndc_products}
ndc_packages = []
with open(os.path.join(TMP, "package.txt"), encoding="utf-8", errors="replace") as fh:
    for row in csv.DictReader(fh, delimiter="\t"):
        if row["PRODUCTID"] in prod_ids or row["NDCPACKAGECODE"] in label_package_ndcs:
            ndc_packages.append(row)
print("ndc products captured", len(ndc_products), "packages", len(ndc_packages), flush=True)

def marketed_prod(r, certified=False):
    if r["NDC_EXCLUDE_FLAG"] == "Y": return False
    if r["STARTMARKETINGDATE"] and r["STARTMARKETINGDATE"] > TODAY: return False
    if r["ENDMARKETINGDATE"] and r["ENDMARKETINGDATE"] <= TODAY: return False
    if certified and (r["LISTING_RECORD_CERTIFIED_THROUGH"] or "") < "20261231":
        return False
    return True

by_product_ndc = collections.defaultdict(list)
for r in ndc_products: by_product_ndc[r["PRODUCTNDC"]].append(r)
by_package_ndc = {r["NDCPACKAGECODE"]: r for r in ndc_packages}

# ---------- 4. Orange Book ----------
ob_rows = []
with open(os.path.join(TMP, "products.txt"), encoding="utf-8", errors="replace") as fh:
    for row in csv.DictReader(fh, delimiter="~"):
        ob_rows.append(row)
def app_key(a):  # ANDA075991 -> ('A','075991'); NDA020702 -> ('N','020702')
    m = re.match(r"(ANDA|NDA|BLA)(\d+)", a or "")
    return ({"ANDA": "A", "NDA": "N", "BLA": "B"}[m.group(1)], m.group(2).zfill(6)) if m else None
ob_by_app = collections.defaultdict(list)
for r in ob_rows:
    ob_by_app[(r["Appl_Type"], r["Appl_No"].zfill(6))].append(r)
OB_ING = {v.upper(): k for k, v in
          [("atorvastatin", "ATORVASTATIN CALCIUM"), ("fluvastatin", "FLUVASTATIN SODIUM"),
           ("lovastatin", "LOVASTATIN"), ("pitavastatin", "PITAVASTATIN CALCIUM"),
           ("pravastatin", "PRAVASTATIN SODIUM"), ("rosuvastatin", "ROSUVASTATIN CALCIUM"),
           ("simvastatin", "SIMVASTATIN")]}
# pitavastatin salts extra
OB_ING["PITAVASTATIN MAGNESIUM"] = "pitavastatin"
OB_ING["PITAVASTATIN SODIUM"] = "pitavastatin"

# ---------- 5. per-doc classification + joins ----------
STOP = {"inc", "llc", "ltd", "limited", "corp", "corporation", "company", "co",
        "lp", "llp", "plc", "gmbh", "sa", "bv", "nv", "ag", "pharmaceuticals",
        "pharmaceutical", "pharma", "laboratories", "laboratory", "labs",
        "healthcare", "health", "therapeutics", "biosciences", "sciences",
        "international", "usa", "us", "america", "north", "the", "and", "of",
        "dba", "sub", "division", "div", "group", "holdings", "solutions",
        "specialty", "generics", "generic", "manufacturing", "unlimited",
        "unltd", "private", "pvt", "kk", "srl", "spa", "as", "ab", "oy"}
ALIAS = [  # subsidiary / successor groups (core words)
    {"mylan", "viatris"}, {"cadila", "zydus"}, {"novartis", "sandoz"},
    {"merck", "organon", "schering"}, {"pfizer", "upjohn", "parke", "davis",
     "warner", "lambert", "pharmacia", "viatris"},
    {"accord", "intas"}, {"camber", "hetero"}, {"ascend", "alkem"},
    {"amneal", "impax"}, {"lupin", "bluepoint"}, {"sun", "ranbaxy"},
    {"teva", "actavis", "watson"}, {"aurobindo", "aurolife"},
    {"glenmark", "glenmark"}, {"kowa"}, {"medicure"}, {"carlsbad"},
    {"rising", "aceto"}, {"westminster"}, {"cranbury"}, {"aiping"},
    {"laurus"}, {"lepu"}, {"kesin"}, {"nivagen"}, {"biocon"},
    {"changzhou"}, {"shandong"}, {"zhejiang", "yongtai"}, {"puracap", "blu"},
    {"xlcare"}, {"avkare"}, {"major"}, {"amici"}, {"redpharm"},
    {"sciegen"}, {"torrent"}, {"macleods"}, {"cipla"}, {"reddy"},
    {"lannett"}, {"upsher", "smith"}, {"astrazeneca"}, {"azurity"},
    {"bristol", "myers", "squibb"}, {"salerno"}, {"cmp"}, {"althera"},
    {"synthon"}, {"strides"}, {"chartwell"}, {"padagis"}, {"perrigo"},
]
def core_words(name):
    toks = re.sub(r"[^a-z0-9 ]", " ", (name or "").lower()).split()
    return {t for t in toks if t not in STOP and len(t) >= 3}
def alias_expand(toks):
    out = set(toks)
    for g in ALIAS:
        if toks & g: out |= g
    return out

for d in docs:
    d["c1"] = tier_c1(d["manufacturer"])
    orig = [o for o in d["orig_packager_ndcs"] if o not in d["product_ndcs"]]
    d["c2"] = "R" if orig else "O"     # R=repackager/relabeler, O=original packager
    d["c2_orig_eq_own"] = bool(d["orig_packager_ndcs"]) and not orig
    # NDC join
    prods = [r for p in d["product_ndcs"] for r in by_product_ndc.get(p, [])]
    d["ndc_joined"] = len(prods)
    d["m1"] = any(marketed_prod(r) for r in prods)
    d["m2"] = any(marketed_prod(r, certified=True) for r in prods)
    d["ndc_forms"] = sorted({r["DOSAGEFORMNAME"] for r in prods if marketed_prod(r)})
    d["ndc_forms_all"] = sorted({r["DOSAGEFORMNAME"] for r in prods})
    d["ndc_labelers"] = sorted({r["LABELERNAME"] for r in prods})
    d["ndc_labeler_codes"] = sorted({p.split("-")[0] for p in d["product_ndcs"]})
    d["ndc_categories"] = sorted({r["MARKETINGCATEGORYNAME"] for r in prods})
    d["pkg_marketed"] = sum(1 for p in d["package_ndcs"]
                            if p in by_package_ndc
                            and not (by_package_ndc[p]["ENDMARKETINGDATE"]
                                     and by_package_ndc[p]["ENDMARKETINGDATE"] <= TODAY)
                            and by_package_ndc[p]["NDC_EXCLUDE_FLAG"] != "Y")
    d["pkg_joined"] = sum(1 for p in d["package_ndcs"] if p in by_package_ndc)
    # Orange Book join
    ob = [r for a in d["apps"] for r in ob_by_app.get(app_key(a), [])]
    d["ob_joined"] = len(ob)
    d["m3_app_marketed"] = any(r["Type"] != "DISCN" for r in ob)
    d["ob_applicants"] = sorted({r["Applicant_Full_Name"] for r in ob})
    d["ob_types"] = sorted({r["Type"] for r in ob})
    # C3 labeler vs applicant
    lt = core_words(d["manufacturer"]) | set().union(
        *[core_words(x) for x in d["ndc_labelers"]]) if d["ndc_labelers"] else core_words(d["manufacturer"])
    at = set().union(*[core_words(x) for x in d["ob_applicants"]]) if d["ob_applicants"] else set()
    d["c3_exact"] = bool(lt & at)
    d["c3_alias"] = bool(alias_expand(lt) & alias_expand(at))
    d["m4"] = d["effective"] >= "20240101"

json.dump(docs, open(os.path.join(TMP, "rows_joined.json"), "w"))

# ---------- 6. aggregates ----------
def agg(rows):
    n = len(rows); res = [d for d in rows if d["residue"]]
    return {"n": n, "residue": len(res),
            "updated": sum(d["updated"] for d in rows),
            "neither": sum(1 for d in rows if not d["residue"] and not d["updated"]),
            "both": sum(1 for d in rows if d["residue"] and d["updated"]),
            "catX": sum(d["catX"] for d in rows),
            "residue_m1": sum(d["m1"] for d in res),
            "residue_m2": sum(d["m2"] for d in res),
            "residue_m3": sum(d["m3_app_marketed"] for d in res),
            "residue_m4": sum(d["m4"] for d in res),
            "n_m1": sum(d["m1"] for d in rows),
            "residue_labelers_m1": len({d["manufacturer"] for d in res if d["m1"]}),
            "residue_labeler_codes_m1": len({c for d in res if d["m1"]
                                             for c in d["ndc_labeler_codes"]})}

A = {"fetched_utc": out["fetched_utc"], "openfda_meta": out["meta"],
     "count_census": out["count_census"], "doc_total": agg(docs), "by_substance": {}}
for s in STATINS:
    A["by_substance"][s] = agg([d for d in docs if d["substance"] == s])

# classification sensitivity
def class_table(keyfn, labels):
    t = {}
    for lab in labels:
        rows = [d for d in docs if keyfn(d) == lab]
        t[lab] = agg(rows)
    return t
A["c1_name_proxy"] = class_table(lambda d: d["c1"], ["R", "D", "O"])
A["c2_source_ndc"] = class_table(lambda d: d["c2"], ["R", "O"])
A["c3_exact"] = class_table(lambda d: "holder" if d["c3_exact"] else "nonholder",
                            ["holder", "nonholder"])
A["c3_alias"] = class_table(lambda d: "holder" if d["c3_alias"] else "nonholder",
                            ["holder", "nonholder"])
A["crosstab_c1_c2"] = {f"{a}/{b}": agg([d for d in docs if d["c1"] == a and d["c2"] == b])
                       for a in "RDO" for b in "RO"}
A["crosstab_c2_c3alias"] = {
    f"{a}/{b}": agg([d for d in docs if d["c2"] == a and
                     ("holder" if d["c3_alias"] else "nonholder") == b])
    for a in "RO" for b in ["holder", "nonholder"]}
# discordant manufacturer names (aggregate counts by name)
def name_counts(rows):
    return dict(collections.Counter(d["manufacturer"] for d in rows).most_common())
A["discord_c1O_c2R"] = name_counts([d for d in docs if d["c1"] == "O" and d["c2"] == "R"])
A["discord_c1R_c2O"] = name_counts([d for d in docs if d["c1"] == "R" and d["c2"] == "O"])
A["discord_c1D_c2"] = {b: name_counts([d for d in docs if d["c1"] == "D" and d["c2"] == b])
                       for b in "RO"}
A["c2O_c3nonholder_names"] = name_counts(
    [d for d in docs if d["c2"] == "O" and not d["c3_alias"]])
A["c2R_c3holder_names"] = name_counts(
    [d for d in docs if d["c2"] == "R" and d["c3_alias"]])
A["residue_c2O_docs"] = [
    {k: d[k] for k in ("substance", "manufacturer", "apps", "effective", "generic",
                       "m1", "m2", "m3_app_marketed", "ndc_forms", "c1", "c3_alias")}
    for d in docs if d["residue"] and d["c2"] == "O"]
A["residue_c1O_docs"] = [
    {k: d[k] for k in ("substance", "manufacturer", "apps", "effective", "m1", "c2")}
    for d in docs if d["residue"] and d["c1"] == "O"]
A["neither_docs"] = [
    {k: d[k] for k in ("substance", "manufacturer", "apps", "effective", "generic",
                       "m1", "c2")}
    for d in docs if not d["residue"] and not d["updated"]]

# marketed cross-tabs
for s in STATINS + ["ALL"]:
    rows = docs if s == "ALL" else [d for d in docs if d["substance"] == s]
    res = [d for d in rows if d["residue"]]
    A.setdefault("marketed", {})[s] = {
        "n": len(rows), "residue": len(res),
        "n_m1": sum(d["m1"] for d in rows), "residue_m1": sum(d["m1"] for d in res),
        "residue_not_m1": sum(not d["m1"] for d in res),
        "residue_m1_c2R": sum(1 for d in res if d["m1"] and d["c2"] == "R"),
        "residue_m1_c2O": sum(1 for d in res if d["m1"] and d["c2"] == "O"),
        "residue_notm1_c2R": sum(1 for d in res if not d["m1"] and d["c2"] == "R"),
        "residue_notm1_c2O": sum(1 for d in res if not d["m1"] and d["c2"] == "O"),
        "residue_m2": sum(d["m2"] for d in res),
        "residue_m3": sum(d["m3_app_marketed"] for d in res),
        "residue_m4": sum(d["m4"] for d in res),
        "residue_m1_labelers": len({d["manufacturer"] for d in res if d["m1"]}),
        "residue_m1_labeler_codes": len({c for d in res if d["m1"]
                                         for c in d["ndc_labeler_codes"]}),
        "residue_pkg_marketed": sum(d["pkg_marketed"] for d in res),
        "residue_pkg_joined": sum(d["pkg_joined"] for d in res),
        "residue_pkg_total": sum(len(d["package_ndcs"]) for d in res),
        "ndc_unjoined_docs": sum(1 for d in rows if d["ndc_joined"] == 0),
        "residue_ndc_unjoined": sum(1 for d in res if d["ndc_joined"] == 0),
        "ob_unjoined_docs": sum(1 for d in rows if d["ob_joined"] == 0),
    }
# residue applications: OB marketed vs wholly DISCN
res_apps = collections.Counter(a for d in docs if d["residue"] for a in d["apps"])
A["residue_applications"] = {}
for a, cnt in sorted(res_apps.items()):
    ob = ob_by_app.get(app_key(a), [])
    A["residue_applications"][a] = {
        "residue_docs": cnt, "ob_rows": len(ob),
        "ob_types": dict(collections.Counter(r["Type"] for r in ob)),
        "applicants": sorted({r["Applicant_Full_Name"] for r in ob}),
        "forms": sorted({r["DF;Route"] for r in ob}),
        "ingredients": sorted({r["Ingredient"] for r in ob})}
A["residue_distinct_apps"] = len(res_apps)
A["residue_templates"] = len({d["contra_hash"] for d in docs if d["residue"]})
A["anda_nda"] = {
    "residue_docs_with_anda": sum(1 for d in docs if d["residue"]
                                  and any(a.startswith("ANDA") for a in d["apps"])),
    "residue_docs_with_nda": sum(1 for d in docs if d["residue"]
                                 and any(a.startswith("NDA") for a in d["apps"])),
    "nda_docs": sum(1 for d in docs if any(a.startswith("NDA") for a in d["apps"])),
    "nda_residue": sum(1 for d in docs if d["residue"]
                       and any(a.startswith("NDA") for a in d["apps"]))}

# formulation table (doc-level, NDC form; multi-form flagged separately)
form_rows = []
for s in STATINS:
    rows = [d for d in docs if d["substance"] == s]
    forms = sorted({f for d in rows for f in (d["ndc_forms_all"] or ["(no NDC join)"])})
    for f in forms:
        fr = [d for d in rows if f in (d["ndc_forms_all"] or ["(no NDC join)"])]
        form_rows.append({"substance": s, "ndc_dosage_form": f, **agg(fr),
                          "multi_form_docs": sum(1 for d in fr
                                                 if len(d["ndc_forms_all"]) > 1)})
    for g in sorted({g for d in rows for g in d["generic"]}):
        gr = [d for d in rows if g in d["generic"]]
        form_rows.append({"substance": s, "generic_variant": g, **agg(gr)})
A["formulation"] = form_rows

# Orange Book ingredient x form x type x RLD
ob_agg = {}
for r in ob_rows:
    ing = OB_ING.get(r["Ingredient"].strip().upper())
    if not ing: continue
    k = (ing, r["DF;Route"])
    e = ob_agg.setdefault(k, {"substance": ing, "df_route": r["DF;Route"],
                              "RX": 0, "DISCN": 0, "OTC": 0, "rld_rx": 0,
                              "rld_discn": 0, "rs_rx": 0, "apps_rx": set(),
                              "apps_discn": set(), "rld_trades": set()})
    e[r["Type"]] = e.get(r["Type"], 0) + 1
    e["apps_rx" if r["Type"] != "DISCN" else "apps_discn"].add(
        r["Appl_Type"] + r["Appl_No"].zfill(6))
    if r["RLD"] == "Yes":
        e["rld_rx" if r["Type"] != "DISCN" else "rld_discn"] += 1
        e["rld_trades"].add(f"{r['Trade_Name']} ({r['Appl_Type']}{r['Appl_No'].zfill(6)}, {r['Type']})")
    if r["RS"] == "Yes" and r["Type"] != "DISCN": e["rs_rx"] += 1
A["orange_book_forms"] = [
    {**e, "apps_rx": len(e["apps_rx"]), "apps_discn": len(e["apps_discn"]),
     "rld_trades": sorted(e["rld_trades"])}
    for e in sorted(ob_agg.values(), key=lambda x: (x["substance"], x["df_route"]))]

# marketed NDC product-level (single-statin, finished Rx, M1 dates)
doc_by_id = {d["doc_id"]: d for d in docs}
prod_agg = {}
for r in ndc_products:
    if not r["_single_ing"]: continue
    if r["PRODUCTTYPENAME"] != "HUMAN PRESCRIPTION DRUG": continue
    key = (r["_single_ing"], r["DOSAGEFORMNAME"])
    e = prod_agg.setdefault(key, {"substance": key[0], "form": key[1],
                                  "products_m1": 0, "residue": 0, "updated": 0,
                                  "neither": 0, "not_in_census": 0,
                                  "residue_labelers": set(), "products_all": 0,
                                  "end_dated": 0, "exclude_flag": collections.Counter(),
                                  "categories": collections.Counter()})
    e["products_all"] += 1
    e["exclude_flag"][r["NDC_EXCLUDE_FLAG"]] += 1
    e["categories"][r["MARKETINGCATEGORYNAME"]] += 1
    if r["ENDMARKETINGDATE"] and r["ENDMARKETINGDATE"] <= TODAY: e["end_dated"] += 1
    if not marketed_prod(r): continue
    e["products_m1"] += 1
    d = doc_by_id.get(r["_spl_doc"])
    if d is None: e["not_in_census"] += 1
    elif d["residue"]:
        e["residue"] += 1; e["residue_labelers"].add(r["LABELERNAME"])
    elif d["updated"]: e["updated"] += 1
    else: e["neither"] += 1
A["ndc_product_level"] = [
    {**e, "residue_labelers": len(e["residue_labelers"]),
     "exclude_flag": dict(e["exclude_flag"]), "categories": dict(e["categories"])}
    for e in sorted(prod_agg.values(), key=lambda x: (x["substance"], x["form"]))]
# packages marketed by residue status
pkg_by_prod = collections.defaultdict(list)
for r in ndc_packages: pkg_by_prod[r["PRODUCTID"]].append(r)
pkg_agg = collections.Counter()
for r in ndc_products:
    if not r["_single_ing"] or r["PRODUCTTYPENAME"] != "HUMAN PRESCRIPTION DRUG": continue
    if not marketed_prod(r): continue
    d = doc_by_id.get(r["_spl_doc"])
    cls = ("not_in_census" if d is None else
           "residue" if d["residue"] else "updated" if d["updated"] else "neither")
    for p in pkg_by_prod.get(r["PRODUCTID"], []):
        if p["NDC_EXCLUDE_FLAG"] == "Y": continue
        if p["ENDMARKETINGDATE"] and p["ENDMARKETINGDATE"] <= TODAY: continue
        if p["STARTMARKETINGDATE"] and p["STARTMARKETINGDATE"] > TODAY: continue
        pkg_agg[(r["_single_ing"], cls)] += 1
A["ndc_package_level"] = {f"{k[0]}|{k[1]}": v for k, v in sorted(pkg_agg.items())}
A["join_quality"] = {
    "docs": len(docs),
    "docs_ndc_joined": sum(1 for d in docs if d["ndc_joined"]),
    "docs_ob_joined": sum(1 for d in docs if d["ob_joined"]),
    "c2_orig_eq_own": sum(d["c2_orig_eq_own"] for d in docs),
    "is_original_packager_present": sum(1 for d in docs if d["is_original_packager"]),
    "ndc_products_captured": len(ndc_products),
    "ndc_packages_captured": len(ndc_packages)}

os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
json.dump(A, open(os.path.join(ROOT, "results", "aggregates.json"), "w"), indent=1)
with open(os.path.join(ROOT, "results", "formulation.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["substance", "form_or_variant", "n", "residue", "updated", "neither",
                "residue_m1_marketed", "n_m1"])
    for r in form_rows:
        w.writerow([r["substance"], r.get("ndc_dosage_form") or r.get("generic_variant"),
                    r["n"], r["residue"], r["updated"], r["neither"],
                    r["residue_m1"], r["n_m1"]])
with open(os.path.join(ROOT, "results", "marketed.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["substance", "n", "residue", "residue_m1", "residue_not_m1",
                "residue_m1_c2_repack", "residue_m1_c2_original",
                "residue_m1_labelers", "residue_m2_certified", "residue_m3_ob_app_rx",
                "residue_m4_eff2024plus"])
    for s in STATINS + ["ALL"]:
        m = A["marketed"][s]
        w.writerow([s, m["n"], m["residue"], m["residue_m1"], m["residue_not_m1"],
                    m["residue_m1_c2R"], m["residue_m1_c2O"], m["residue_m1_labelers"],
                    m["residue_m2"], m["residue_m3"], m["residue_m4"]])
print(json.dumps({"doc_total": A["doc_total"], "by_substance": A["by_substance"],
                  "c1": A["c1_name_proxy"], "c2": A["c2_source_ndc"],
                  "marketed_ALL": A["marketed"]["ALL"],
                  "marketed_lovastatin": A["marketed"]["lovastatin"],
                  "join_quality": A["join_quality"]}, indent=1))
