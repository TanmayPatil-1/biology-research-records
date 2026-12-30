#!/usr/bin/env python3
"""Amendment-1 rescan: PDP-stratified TML census + ISMP-only contrast + denominator check."""
import json, random, re, collections
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from census import FDA_TML, BASE, fetch, classify_token, doc_meta
import urllib.parse, urllib.request, urllib.error

OUT = Path(__file__).resolve().parent.parent / "results"
ISMP_ONLY = {"cefazolin":"ceFAZolin","clonazepam":"clonazePAM","alprazolam":"ALPRAZolam",
 "amlodipine":"amLODIPine","aripiprazole":"ARIPiprazole","docetaxel":"DOCEtaxel",
 "paclitaxel":"PACLitaxel","valacyclovir":"valACYclovir","valganciclovir":"valGANciclovir",
 "oxycodone":"oxyCODONE"}
PDP = "package_label_principal_display_panel"

def count_only(q):
    url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode({"search": q, "limit": 1})
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.loads(r.read())["meta"]["results"]["total"]
    except urllib.error.HTTPError as e:
        if e.code == 404: return 0
        raise

def scan2(doc, name, tml):
    pat = re.compile(r'\b' + re.escape(name) + r'\b', re.I)
    out = dict(has_pdp=PDP in doc, pdp_len=0, name_in_pdp=False, tml_pdp=False,
               tml_pi=False, tml_spde=False, occurs=False, present=False,
               pdp_token_cases=collections.Counter(), pi_token_cases=collections.Counter(),
               pdp_ctx=None, present_ctx=None)
    for k, v in doc.items():
        if not isinstance(v, list) or k == "openfda": continue
        text = " ".join(str(x) for x in v)
        if k == PDP: out["pdp_len"] = len(text)
        for m in pat.finditer(text):
            cls = classify_token(m.group(0), tml)
            out["occurs"] = True
            is_tml = cls in ("t1_exact", "t2_variant")
            out["present"] |= is_tml
            if k == PDP:
                out["name_in_pdp"] = True; out["pdp_token_cases"][cls] += 1
                out["tml_pdp"] |= is_tml
                if out["pdp_ctx"] is None:
                    out["pdp_ctx"] = re.sub(r'\s+', ' ', text[max(0,m.start()-110):m.end()+110])
            elif k == "spl_product_data_elements":
                out["tml_spde"] |= is_tml
            else:
                out["pi_token_cases"][cls] += 1; out["tml_pi"] |= is_tml
            if is_tml and out["present_ctx"] is None:
                out["present_ctx"] = {"field": k, "rendering": m.group(0),
                    "ctx": re.sub(r'\s+', ' ', text[max(0,m.start()-110):m.end()+110])}
    out["pdp_token_cases"] = dict(out["pdp_token_cases"])
    out["pi_token_cases"] = dict(out["pi_token_cases"])
    return out

def run(names, label):
    per_name, rows = {}, []
    for name, tml in sorted(names.items()):
        docs, total = fetch(f'{BASE} AND openfda.substance_name:"{name}"')
        agg = collections.Counter()
        for doc in docs:
            s = scan2(doc, name, tml); meta = doc_meta(doc, name)
            agg["docs"] += 1; agg["has_pdp"] += s["has_pdp"]
            agg["name_in_pdp"] += s["name_in_pdp"]; agg["tml_pdp"] += s["tml_pdp"]
            agg["tml_pi"] += s["tml_pi"]; agg["tml_spde"] += s["tml_spde"]
            agg["present_any"] += s["present"]
            agg["present_pdp_only"] += s["tml_pdp"] and not s["tml_pi"] and not s["tml_spde"]
            agg["present_pi_only"] += s["tml_pi"] and not s["tml_pdp"]
            agg["absent_any"] += s["occurs"] and not s["present"]
            # primary genuine residue per Amendment 1
            genuine = s["name_in_pdp"] and not s["present"] and not meta["stub"]
            agg["genuine_absent_pdp"] += genuine
            agg["genuine_absent_generic"] += genuine and meta["generic_product"]
            agg["genuine_absent_brand"] += genuine and not meta["generic_product"]
            agg["genuine_absent_combo"] += genuine and meta["combo"]
            agg["genuine_absent_single_generic"] += genuine and meta["generic_product"] and not meta["combo"]
            rows.append(dict(name=name, tml=tml, genuine=genuine,
                **{k: s[k] for k in ("has_pdp","pdp_len","name_in_pdp","tml_pdp","tml_pi",
                   "tml_spde","occurs","present","pdp_token_cases","pi_token_cases",
                   "pdp_ctx","present_ctx")},
                **{k: meta[k] for k in ("set_id","effective","year","brand","generic",
                   "combo","generic_product","stub")}))
        per_name[name] = dict(tml=tml, api_total=total, **dict(agg))
        print(label, name, dict(agg), flush=True)
    return per_name, rows

def main():
    fda_names, fda_rows = run(FDA_TML, "FDA")
    ismp_names, ismp_rows = run(ISMP_ONLY, "ISMP")
    denom_check = {}
    for name in sorted(FDA_TML):
        denom_check[name] = dict(
            substance=count_only(f'{BASE} AND openfda.substance_name:"{name}"'),
            generic=count_only(f'{BASE} AND openfda.generic_name:"{name}"'))
    rng = random.Random(20261230)
    genuine = [r for r in fda_rows if r["genuine"]]
    present = [r for r in fda_rows if r["present"]]
    validation = dict(genuine_sample=rng.sample(genuine, min(30, len(genuine))),
                      present_sample=rng.sample(present, min(30, len(present))))
    out = dict(fda_per_name=fda_names, ismp_per_name=ismp_names, denom_check=denom_check)
    (OUT / "summary_pdp.json").write_text(json.dumps(out, indent=1))
    (OUT / "rows_pdp.json").write_text(json.dumps(fda_rows, indent=1))
    (OUT / "rows_ismp.json").write_text(json.dumps(ismp_rows, indent=1))
    (OUT / "validation_pdp.json").write_text(json.dumps(validation, indent=1))
    for label, pn in (("FDA", fda_names), ("ISMP", ismp_names)):
        agg = collections.Counter()
        for d in pn.values():
            for k, v in d.items():
                if isinstance(v, int): agg[k] += v
        print(label, "AGG", dict(agg))
    print("DENOM diffs", {k: v for k, v in denom_check.items() if v["substance"] != v["generic"]})

if __name__ == "__main__":
    main()
