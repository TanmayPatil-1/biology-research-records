#!/usr/bin/env python3
"""Reproduce the minoxidil SPL citation-mismatch aggregates.

One command:  python3 reproduce.py
Uses only the Python standard library and the public openFDA APIs
(drug/label + drug/ndc). Prints aggregate counts only -- no product,
brand, or labeler names -- and checks them against the frozen
2026-12-30 snapshot in aggregates.csv. Exit 0 = PASS (exact match);
exit 1 = DRIFT (live openFDA data has changed since the snapshot;
the printed table shows what changed). Documents are label documents,
not products, cartons, or patients.
"""
import json, re, sys, urllib.parse, urllib.request

EFF = "effective_time:[20240101 TO 20261231]"
EXPECTED = {
    "all_otc_minoxidil_chest_pain": (193, 231),
    "hair_regrowth_class_all": (193, 200),
    "hair_regrowth_anda_nda": (142, 143),
    "hair_regrowth_monograph_claimed": (28, 34),
    "hair_regrowth_unapproved_other": (23, 23),
    "active_listed_all": (191, 217),
    "active_anda": (137, 144),
    "active_nda": (4, 4),
    "active_M032_cited": (8, 8),
    "active_505G_a3_cited": (17, 23),
    "active_M016_cited": (2, 11),
    "active_no_application_number": (23, 27),
    "residue_active_listed": (26, 38),
    "active_residue_5pct_strength": (25, 26),
    "eff_2024": (33, 33), "eff_2025": (47, 60), "eff_2026": (113, 138),
}
CLUSTER = ["chest pain", "rapid heartbeat", "faintness", "dizziness"]

def fetch(endpoint, query, limit=1000):
    url = (f"https://api.fda.gov/drug/{endpoint}.json?limit={limit}&search="
           + urllib.parse.quote(query))
    req = urllib.request.Request(url, headers={"User-Agent": "openbiology-minoxidil/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["results"]

def label_text(r):
    return "\n".join(x for k, v in r.items() if k != "openfda"
                     and isinstance(v, list) for x in v if isinstance(x, str)).lower()

def strength_pct(ndc):
    for ai in ndc.get("active_ingredients") or []:
        if "minoxidil" in (ai.get("name") or "").lower():
            s = (ai.get("strength") or "").replace(" ", "")
            m = re.match(r"^([\d.]+)(mg|g)/([\d.]+)(mL|g|mg)$", s)
            if not m:
                return None
            a, au, b, bu = float(m.group(1)), m.group(2), float(m.group(3)), m.group(4)
            return round(100 * (a / 1000 if au == "mg" else a)
                         / (b / 1000 if bu == "mg" else b), 4)
    return None

def main():
    rows = fetch("label", '(openfda.substance_name:"MINOXIDIL" AND '
                          f'openfda.product_type:"HUMAN OTC DRUG") AND {EFF}')
    ndcs = fetch("ndc", 'product_type:"HUMAN OTC DRUG" AND '
                        'active_ingredients.name:"MINOXIDIL"')
    by_ndc = {n["product_ndc"]: n for n in ndcs if n.get("product_ndc")}
    for r in rows:
        r["_t"] = label_text(r)
        r["_present"] = "chest pain" in r["_t"]
        hits = [by_ndc[n] for n in (r.get("openfda", {}).get("product_ndc") or [])
                if n in by_ndc]
        r["_ndc"] = hits[0] if hits else {}
        pkgs = [p for x in hits for p in (x.get("packaging") or [])]
        r["_active"] = (any(not p.get("marketing_end_date") for p in pkgs)
                        and (r["_ndc"].get("listing_expiration_date") or "") >= "20261231")
        app = (r["_ndc"].get("application_number") or "none").upper()
        r["_app"] = (app if app in ("M032", "M016", "505G(A)(3)", "NONE")
                     else "ANDA" if app.startswith("ANDA")
                     else "NDA" if app.startswith("NDA") else app[:4])
        purpose = " ".join(r.get("purpose") or []).lower()
        indic = " ".join(r.get("indications_and_usage") or []).lower()
        r["_hr"] = "hair regrowth" in purpose + " " + indic or "regrow" in purpose + " " + indic

    def frac(sub):
        return (sum(r["_present"] for r in sub), len(sub))

    hr = [r for r in rows if r["_hr"]]
    act = [r for r in rows if r["_active"]]
    residue = [r for r in rows if not r["_present"]]
    act_res = [r for r in residue if r["_active"]]
    got = {
        "all_otc_minoxidil_chest_pain": frac(rows),
        "hair_regrowth_class_all": frac(hr),
        "hair_regrowth_anda_nda": frac([r for r in hr if r["_app"] in ("ANDA", "NDA")]),
        "hair_regrowth_monograph_claimed": frac(
            [r for r in hr if r["_app"] in ("M032", "M016", "505G(A)(3)")]),
        "hair_regrowth_unapproved_other": frac(
            [r for r in hr if r["_app"] not in ("ANDA", "NDA", "M032", "M016", "505G(A)(3)")]),
        "active_listed_all": frac(act),
        "active_anda": frac([r for r in act if r["_app"] == "ANDA"]),
        "active_nda": frac([r for r in act if r["_app"] == "NDA"]),
        "active_M032_cited": frac([r for r in act if r["_app"] == "M032"]),
        "active_505G_a3_cited": frac([r for r in act if r["_app"] == "505G(A)(3)"]),
        "active_M016_cited": frac([r for r in act if r["_app"] == "M016"]),
        "active_no_application_number": frac([r for r in act if r["_app"] == "NONE"]),
        "residue_active_listed": (len(act_res), len(residue)),
        "active_residue_5pct_strength": (
            sum(strength_pct(r["_ndc"]) == 5.0 for r in act_res), len(act_res)),
    }
    for y in ("2024", "2025", "2026"):
        got[f"eff_{y}"] = frac([r for r in rows
                                if str(r.get("effective_time", ""))[:4] == y])
    cluster_residue = {p: sum(p in r["_t"] for r in residue) for p in CLUSTER}

    ok = True
    for k, exp in EXPECTED.items():
        mark = "ok " if got[k] == exp else "DIFF"
        if got[k] != exp:
            ok = False
        print(f"{mark} {k}: got {got[k][0]}/{got[k][1]}  snapshot {exp[0]}/{exp[1]}")
    print("residue cluster-phrase counts (snapshot: 0 each):", cluster_residue)
    if any(cluster_residue.values()):
        ok = False
    print("PASS" if ok else "DRIFT: live openFDA differs from the 2026-12-30 snapshot")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
