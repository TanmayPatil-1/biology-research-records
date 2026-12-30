#!/usr/bin/env python3
"""Supplement: exact-SPL marketed sensitivity, corrected NDC product-level
(atorvastatin salt forms), C3 name-normalization audit. Reads /tmp rows +
NDC/OB text files; writes ../results/supplement.json (aggregates only)."""
import json, csv, collections, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TMP = os.environ.get("STATIN_TMP", "/tmp/statin-pregnancy"); TODAY = os.environ.get("SNAPSHOT_DATE", "20261230")
docs = json.load(open(os.path.join(TMP, "rows_joined.json")))
SUBST = {"ATORVASTATIN CALCIUM": "atorvastatin", "ATORVASTATIN": "atorvastatin",
         "ATORVASTATIN CALCIUM TRIHYDRATE": "atorvastatin",
         "ATORVASTATIN CALCIUM PROPYLENE GLYCOL SOLVATE": "atorvastatin",
         "FLUVASTATIN SODIUM": "fluvastatin", "FLUVASTATIN": "fluvastatin",
         "LOVASTATIN": "lovastatin", "PITAVASTATIN CALCIUM": "pitavastatin",
         "PITAVASTATIN MAGNESIUM": "pitavastatin", "PITAVASTATIN SODIUM": "pitavastatin",
         "PITAVASTATIN": "pitavastatin", "PRAVASTATIN SODIUM": "pravastatin",
         "PRAVASTATIN": "pravastatin", "ROSUVASTATIN CALCIUM": "rosuvastatin",
         "ROSUVASTATIN": "rosuvastatin", "SIMVASTATIN": "simvastatin"}
products = list(csv.DictReader(open(os.path.join(TMP, "product.txt"),
                                    encoding="utf-8", errors="replace"), delimiter="\t"))
packages = list(csv.DictReader(open(os.path.join(TMP, "package.txt"),
                                    encoding="utf-8", errors="replace"), delimiter="\t"))
def mkt(r, certified=False):
    if r["NDC_EXCLUDE_FLAG"] == "Y": return False
    if r["STARTMARKETINGDATE"] and r["STARTMARKETINGDATE"] > TODAY: return False
    if r["ENDMARKETINGDATE"] and r["ENDMARKETINGDATE"] <= TODAY: return False
    if certified and (r.get("LISTING_RECORD_CERTIFIED_THROUGH") or "") < "20261231":
        return False
    return True
by_doc, by_pndc = collections.defaultdict(list), collections.defaultdict(list)
for r in products:
    by_doc[r["PRODUCTID"].rsplit("_", 1)[-1]].append(r)
    by_pndc[r["PRODUCTNDC"]].append(r)

S = {}
for label, sel in [("ALL", docs), ("residue", [d for d in docs if d["residue"]]),
                   ("updated", [d for d in docs if d["updated"]]),
                   ("lovastatin", [d for d in docs if d["substance"] == "lovastatin"]),
                   ("fluvastatin_ir", [d for d in docs if d["substance"] == "fluvastatin"
                                       and d["residue"]])]:
    S[label] = {
        "n": len(sel),
        "m1_any_product_ndc": sum(d["m1"] for d in sel),
        "exact_spl_doc_in_ndc_marketed": sum(
            1 for d in sel if any(mkt(r) for r in by_doc.get(d["doc_id"], []))),
        "exact_spl_doc_certified": sum(
            1 for d in sel if any(mkt(r, True) for r in by_doc.get(d["doc_id"], []))),
        "all_product_ndcs_marketed": sum(
            1 for d in sel if d["product_ndcs"] and all(
                any(mkt(r) for r in by_pndc.get(p, [])) for p in d["product_ndcs"])),
        "exact_miss": [{"substance": d["substance"], "manufacturer": d["manufacturer"],
                        "effective": d["effective"], "residue": d["residue"]}
                       for d in sel
                       if not any(mkt(r) for r in by_doc.get(d["doc_id"], []))]}
S["is_original_packager"] = {
    "true": sum(1 for d in docs if d["is_original_packager"] == [True]),
    "absent": sum(1 for d in docs if not d["is_original_packager"]),
    "concordant_with_c2": sum(1 for d in docs
                              if (d["c2"] == "O") == (d["is_original_packager"] == [True]))}

# corrected product/package level
doc_by_id = {d["doc_id"]: d for d in docs}
prod, pkg = {}, collections.Counter()
pkg_by_prod = collections.defaultdict(list)
for r in packages: pkg_by_prod[r["PRODUCTID"]].append(r)
for r in products:
    substs = [x.strip().upper() for x in (r["SUBSTANCENAME"] or "").split(";") if x.strip()]
    ing = SUBST.get(substs[0]) if len(substs) == 1 else None
    if not ing or r["PRODUCTTYPENAME"] != "HUMAN PRESCRIPTION DRUG": continue
    e = prod.setdefault(ing, {"substance": ing, "products_m1": 0, "residue": 0,
                              "updated": 0, "neither": 0, "not_in_census": 0,
                              "residue_labelers": set(), "forms": collections.Counter(),
                              "residue_forms": collections.Counter()})
    if not mkt(r): continue
    e["products_m1"] += 1; e["forms"][r["DOSAGEFORMNAME"]] += 1
    d = doc_by_id.get(r["PRODUCTID"].rsplit("_", 1)[-1])
    cls = ("not_in_census" if d is None else "residue" if d["residue"]
           else "updated" if d["updated"] else "neither")
    e[cls] += 1
    if cls == "residue":
        e["residue_labelers"].add(r["LABELERNAME"])
        e["residue_forms"][r["DOSAGEFORMNAME"]] += 1
    for p in pkg_by_prod.get(r["PRODUCTID"], []):
        if p["NDC_EXCLUDE_FLAG"] != "Y" and not (
                p["ENDMARKETINGDATE"] and p["ENDMARKETINGDATE"] <= TODAY) and not (
                p["STARTMARKETINGDATE"] and p["STARTMARKETINGDATE"] > TODAY):
            pkg[(ing, cls)] += 1
S["ndc_product_level_corrected"] = [
    {**e, "residue_labelers": len(e["residue_labelers"]),
     "forms": dict(e["forms"]), "residue_forms": dict(e["residue_forms"])}
    for e in sorted(prod.values(), key=lambda x: x["substance"])]
S["ndc_package_level_corrected"] = {f"{k[0]}|{k[1]}": v for k, v in sorted(pkg.items())}
tot = collections.Counter()
for e in prod.values():
    for k in ("products_m1", "residue", "updated", "neither", "not_in_census"):
        tot[k] += e[k]
S["ndc_product_totals"] = dict(tot)

# C3 audit: why original-packager docs are labeler!=applicant
S["c2O_applicant_audit"] = [
    {"manufacturer": d["manufacturer"], "apps": d["apps"],
     "ob_applicants": d["ob_applicants"], "residue": d["residue"],
     "substance": d["substance"]}
    for d in docs if d["c2"] == "O" and not d["c3_alias"]]
json.dump(S, open(os.path.join(ROOT, "results", "supplement.json"), "w"), indent=1)
print(json.dumps(S, indent=1)[:6000])


# derived CSVs (tables.csv, product_level.csv) from the two aggregate JSONs
A = json.load(open(os.path.join(ROOT, "results", "aggregates.json")))
prod = {e["substance"]: e for e in S["ndc_product_level_corrected"]}
rows = []
for s, e in A["by_substance"].items():
    q = prod[s]
    rows.append([s, e["n"], e["residue"], round(100*e["residue"]/e["n"], 1),
                 e["updated"], e["neither"], e["catX"], e["residue_m1"],
                 q["products_m1"], q["residue"],
                 round(100*q["residue"]/q["products_m1"], 1) if q["products_m1"] else ""])
t_, pt = A["doc_total"], S["ndc_product_totals"]
rows.append(["ALL", t_["n"], t_["residue"], round(100*t_["residue"]/t_["n"], 1),
             t_["updated"], t_["neither"], t_["catX"], t_["residue_m1"],
             pt["products_m1"], pt["residue"],
             round(100*pt["residue"]/pt["products_m1"], 1)])
with open(os.path.join(ROOT, "results", "tables.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["substance","label_documents","pregnancy_contraindication_docs",
                "residue_pct_docs","updated_docs","neither_docs","category_x_docs",
                "residue_docs_marketed_listed","listed_products","residue_products",
                "residue_pct_products"]); w.writerows(rows)
with open(os.path.join(ROOT, "results", "product_level.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["substance","listed_products","residue_products","updated_products",
                "neither_products","not_in_label_census","residue_labelers"])
    for s, e in prod.items():
        w.writerow([s, e["products_m1"], e["residue"], e["updated"], e["neither"],
                    e["not_in_census"], e["residue_labelers"]])
