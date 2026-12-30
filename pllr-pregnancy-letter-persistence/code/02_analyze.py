#!/usr/bin/env python3
import json, collections, re, os, tempfile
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
labs = [json.loads(l) for l in open(os.path.join(SCRATCH, "numerator_labels.jsonl"))]
ndc = [json.loads(l) for l in open(os.path.join(SCRATCH, "ndc_products.jsonl"))]
counts = json.load(open(os.path.join(SCRATCH, "counts.json")))

def norm(s): return re.sub(r"\s+", " ", (s or "").strip().upper())

# marketed filter (pre-stated)
def marketed(r):
    return (r["finished"] and r["is_original_packager"] is True
            and (r["marketing_start_date"] or "99999999") <= SNAP
            and (r["marketing_end_date"] is None or r["marketing_end_date"] > SNAP)
            and (r["listing_expiration_date"] or "00000000") >= SNAP)
den_rows = [r for r in ndc if marketed(r)]
print("ndc rows", len(ndc), "marketed rows", len(den_rows),
      "excluded", len(ndc) - len(den_rows))

lab_by_set = {l["set_id"]: l for l in labs}
# product_ndc level: numerator if any row for that product_ndc links to numerator label
prod = {}
for r in den_rows:
    p = prod.setdefault(r["product_ndc"], {"rows": [], "num_labels": []})
    p["rows"].append(r)
    if r["spl_set_id"] in lab_by_set:
        p["num_labels"].append(lab_by_set[r["spl_set_id"]])
num_prod = {k: v for k, v in prod.items() if v["num_labels"]}

def generic_of(p): return norm(p["rows"][0]["generic_name"])
def labeler_of(p): return norm(p["rows"][0]["labeler_name"])
def ingred_of(p): return tuple(sorted({norm(a) for r in p["rows"] for a in r["active_ingredients"]}))
def cats_of(p): return {r["marketing_category"] for r in p["rows"]}

APPROVED = {"ANDA", "NDA", "BLA", "NDA AUTHORIZED GENERIC"}
res = {}
res["denominator"] = {
    "products_product_ndc": len(prod),
    "generic_labeler_pairs": len({(generic_of(p), labeler_of(p)) for p in prod.values()}),
    "unique_generics": len({generic_of(p) for p in prod.values()}),
    "unique_ingredient_sets": len({ingred_of(p) for p in prod.values()}),
    "labelers": len({labeler_of(p) for p in prod.values()}),
}
res["numerator_eff24_section_phrase"] = {
    "products_product_ndc": len(num_prod),
    "generic_labeler_pairs": len({(generic_of(p), labeler_of(p)) for p in num_prod.values()}),
    "unique_generics": len({generic_of(p) for p in num_prod.values()}),
    "unique_ingredient_sets": len({ingred_of(p) for p in num_prod.values()}),
    "labelers": len({labeler_of(p) for p in num_prod.values()}),
    "distinct_labels_matched": len({l["set_id"] for p in num_prod.values() for l in p["num_labels"]}),
}
for k in res["denominator"]:
    if k in res["numerator_eff24_section_phrase"]:
        res.setdefault("floor_share_pct", {})[k] = round(
            100 * res["numerator_eff24_section_phrase"][k] / res["denominator"][k], 2)

# approved-only sensitivity
den_appr = {k: p for k, p in prod.items() if cats_of(p) & APPROVED}
num_appr = {k: p for k, p in num_prod.items() if cats_of(p) & APPROVED}
res["approved_only"] = {
    "den_products": len(den_appr), "num_products": len(num_appr),
    "den_generics": len({generic_of(p) for p in den_appr.values()}),
    "num_generics": len({generic_of(p) for p in num_appr.values()}),
}
res["approved_only"]["generic_floor_share_pct"] = round(
    100 * res["approved_only"]["num_generics"] / res["approved_only"]["den_generics"], 2)
res["approved_only"]["product_floor_share_pct"] = round(
    100 * res["approved_only"]["num_products"] / res["approved_only"]["den_products"], 2)
# generics reachable only via unapproved categories
num_gens = {generic_of(p) for p in num_prod.values()}
appr_gens = {generic_of(p) for p in num_appr.values()}
res["numerator_generics_only_unapproved"] = len(num_gens - appr_gens)

# strata
res["num_products_by_marketing_category"] = dict(collections.Counter(
    sorted(cats_of(p))[0] for p in num_prod.values()))
res["den_products_by_marketing_category"] = dict(collections.Counter(
    sorted(cats_of(p))[0] for p in prod.values()))
res["num_labels_by_eff_year"] = dict(collections.Counter(
    l["effective_time"][:4] for l in {x["set_id"]: x for p in num_prod.values() for x in p["num_labels"]}.values()))
# letters at generic level (a generic may carry >1 letter across labels)
gen_letters = collections.defaultdict(set)
for p in num_prod.values():
    for l in p["num_labels"]:
        gen_letters[generic_of(p)].update(l["letters"])
res["generics_by_letter_any"] = dict(collections.Counter(
    x for s in gen_letters.values() for x in s))
res["generics_no_letter_parsed"] = sum(1 for s in gen_letters.values() if not s)
res["generics_multiple_letters"] = sum(1 for s in gen_letters.values() if len(s) > 1)
res["num_generics_risk_summary_coexists"] = len({
    generic_of(p) for p in num_prod.values() if any(l["has_risk_summary"] for l in p["num_labels"])})

# top generics by numerator products
top = collections.Counter(generic_of(p) for p in num_prod.values()).most_common(25)
res["top_generics_by_num_products"] = top
# labeler concentration
res["top_labelers_by_num_products"] = collections.Counter(
    labeler_of(p) for p in num_prod.values()).most_common(15)

# concordance: label repackager marker vs NDC original-packager match
origpack_sets = {r["spl_set_id"] for r in den_rows}
res["concordance_numerator_labels"] = {
    "labels_total": len(labs),
    "with_repack_marker": sum(bool(l["original_packager_product_ndc"]) for l in labs),
    "without_marker": sum(not l["original_packager_product_ndc"] for l in labs),
    "matched_to_marketed_origpack_product": sum(l["set_id"] in origpack_sets for l in labs),
    "matched_and_with_marker_discordant": sum(
        l["set_id"] in origpack_sets and bool(l["original_packager_product_ndc"]) for l in labs),
    "without_marker_but_unmatched": sum(
        not l["original_packager_product_ndc"] and l["set_id"] not in origpack_sets for l in labs),
}
# doc-level secondary rate
res["doc_level_eff24"] = {
    "rx_labels_eff24": counts["label_rx_eff24"],
    "nonrepack_marker_labels_eff24": counts["label_rx_eff24"] - counts["label_rx_eff24_repack_marker"],
    "phrase_section_nonrepack_labels_eff24": counts["label_rx_phrase_section_eff24"] - counts["label_rx_phrase_section_eff24_repack_marker"],
}
d = res["doc_level_eff24"]
d["rate_pct"] = round(100 * d["phrase_section_nonrepack_labels_eff24"] / d["nonrepack_marker_labels_eff24"], 2)

# amoxicillin exemplar (non-repackager, marketed, latest eff)
amox = [(l["effective_time"], k, generic_of(p), labeler_of(p), l["letters"], l["snippet"])
        for k, p in num_prod.items() if generic_of(p) == "AMOXICILLIN" for l in p["num_labels"]]
amox.sort(reverse=True)
res["amoxicillin_num_products"] = len({a[1] for a in amox})
res["amoxicillin_latest"] = amox[0] if amox else None
# latest eff numerator label overall among matched
latest = sorted(((l["effective_time"], generic_of(p), labeler_of(p))
                 for p in num_prod.values() for l in p["num_labels"]), reverse=True)[:10]
res["latest_matched_labels"] = latest

# sensitivity: include rows excluded only for missing listing_expiration_date
def marketed_sens(r):
    return (r["finished"] and r["is_original_packager"] is True
            and (r["marketing_start_date"] or "99999999") <= SNAP
            and (r["marketing_end_date"] is None or r["marketing_end_date"] > SNAP)
            and (r["listing_expiration_date"] is None or r["listing_expiration_date"] >= SNAP))
sens_rows=[r for r in ndc if marketed_sens(r)]
sens_prod={}
for r in sens_rows:
    p=sens_prod.setdefault(r["product_ndc"],{"rows":[],"num_labels":[]})
    p["rows"].append(r)
    if r["spl_set_id"] in lab_by_set: p["num_labels"].append(lab_by_set[r["spl_set_id"]])
sens_num={k:v for k,v in sens_prod.items() if v["num_labels"]}
res["sensitivity_include_missing_listing_expiration"]={
 "den_products":len(sens_prod),"num_products":len(sens_num),
 "den_generics":len({generic_of(p) for p in sens_prod.values()}),
 "num_generics":len({generic_of(p) for p in sens_num.values()})}

# generic table for package (aggregate only)
gen_rows = []
den_gen_prod = collections.Counter(generic_of(p) for p in prod.values())
num_gen_prod = collections.Counter(generic_of(p) for p in num_prod.values())
for g in sorted(num_gen_prod):
    gen_rows.append({
        "generic_name": g, "numerator_products": num_gen_prod[g],
        "denominator_products": den_gen_prod[g],
        "letters_any": "".join(sorted(gen_letters[g])) or "unparsed",
        "approved_category_present": g in appr_gens,
    })
json.dump(gen_rows, open(os.path.join(SCRATCH, "generics_table.json"), "w"), indent=1)
json.dump(res, open(os.path.join(SCRATCH, "results.json"), "w"), indent=2, default=str)
print(json.dumps(res, indent=2, default=str))
