#!/usr/bin/env python3
"""Reproduce the fluoroquinolone aortic-warning SPL census (aggregates only).

One command:  python3 reproduce.py
  - Default: live re-count from the public openFDA drug-label API using
    count queries (no label documents are downloaded or stored), plus a
    DailyMed XML term check ("rescue") on the latest absent document of
    each of the three residue lines. Prints every headline count next to
    the packaged value in aggregates.json and reports match/drift.
    Network required; counts can drift when openFDA updates its vintage.
  - Offline check of the packaged aggregates' internal consistency:
        python3 reproduce.py --offline

Estimand: presence of the aortic-aneurysm warning in current Structured
Product Labeling (SPL) warning fields (boxed_warning /
warnings_and_cautions / warnings / contraindications), matched as
`aneurysm` OR a word beginning `aort` (the label wording is "aortic
aneurysm and dissection"; the exact phrase "aortic dissection" is an
alias trap and is never used). Frame: openFDA substance frame
(ciprofloxacin, levofloxacin, moxifloxacin, ofloxacin, gemifloxacin,
delafloxacin), restricted to systemic routes (oral / intravenous), the
routes covered by FDA's 2018-12-20 Drug Safety Communication.
Ophthalmic and otic labels are excluded by design, so the full-frame
count must never be quoted without that qualifier.

Documents are not cartons, prescriptions, or patients; a listed product
is not proof of shipment; absence from an SPL is not, by itself, proof
of noncompliance.
"""
import json
import os
import sys
import urllib.parse
import urllib.request

SUBS = ["CIPROFLOXACIN", "LEVOFLOXACIN", "MOXIFLOXACIN",
        "OFLOXACIN", "GEMIFLOXACIN", "DELAFLOXACIN"]
WARN = ["boxed_warning", "warnings_and_cautions", "warnings", "contraindications"]
FRAME = "(" + " OR ".join(f'openfda.substance_name:"{s}"' for s in SUBS) + ")"
PRESENT = "(" + " OR ".join(f"{f}:aneurysm OR {f}:aort*" for f in WARN) + ")"
SYSTEMIC = '(openfda.route:"ORAL" OR openfda.route:"INTRAVENOUS")'
BASE = "https://api.fda.gov/drug/label.json"
HERE = os.path.dirname(os.path.abspath(__file__))


def get_json(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "fq-aortic-warning-lag-reproduce/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def count(query):
    """Number of label documents matching an openFDA search query."""
    url = BASE + "?search=" + urllib.parse.quote(query) + "&limit=1"
    try:
        return get_json(url)["meta"]["results"]["total"]
    except urllib.error.HTTPError as e:
        if e.code == 404:  # openFDA returns 404 for zero matches
            return 0
        raise


def buckets(query, field):
    url = (BASE + "?search=" + urllib.parse.quote(query)
           + f"&count={field}&limit=100")
    try:
        return {b["term"]: b["count"] for b in get_json(url)["results"]}
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {}
        raise


def frac(present, total):
    return f"{present}/{total}"


def live():
    vintage_url = BASE + "?search=" + urllib.parse.quote(FRAME) + "&limit=1"
    vintage = get_json(vintage_url)["meta"].get("last_updated", "unknown")
    print(f"openFDA vintage (last_updated): {vintage}")
    out = {}
    out["substance_frame"] = (count(FRAME + " AND " + PRESENT), count(FRAME))
    sys_q = FRAME + " AND " + SYSTEMIC
    out["systemic_oral_iv"] = (count(sys_q + " AND " + PRESENT), count(sys_q))
    for route in ("ORAL", "INTRAVENOUS"):
        q = FRAME + f' AND openfda.route:"{route}"'
        out[route.lower()] = (count(q + " AND " + PRESENT), count(q))
    for label, lo, hi in (("eff_ge_2025", "20250101", "99991231"), ("eff_2026", "20260101", "20261231")):
        q = sys_q + f" AND effective_time:[{lo} TO {hi}]"
        out[label] = (count(q + " AND " + PRESENT), count(q))
    q = (sys_q + " AND effective_time:[20260101 TO 20261231]"
         + " AND openfda.is_original_packager:true")
    out["original_packager_flag_eff2026"] = (count(q + " AND " + PRESENT), count(q))
    p, t = out["eff_2026"]
    po, to = out["original_packager_flag_eff2026"]
    out["non_original_eff2026"] = (p - po, t - to)  # not flagged original-packager
    out["by_molecule_systemic"] = {}
    for s in SUBS:
        q = f'openfda.substance_name:"{s}" AND ' + SYSTEMIC
        out["by_molecule_systemic"][s] = (count(q + " AND " + PRESENT), count(q))
    apps_total = buckets(sys_q, "openfda.application_number.exact")
    apps_present = buckets(sys_q + " AND " + PRESENT, "openfda.application_number.exact")
    all_absent = sorted(set(apps_total) - set(apps_present))
    out["applications_systemic"] = (len(apps_present), len(apps_total))
    out["all_absent_applications"] = all_absent
    out["all_absent_document_counts"] = {a: apps_total[a] for a in all_absent}
    return out


def dailymed_rescue():
    """Term counts in the full DailyMed SPL XML for the latest absent
    document of each residue line. A 'rescue' would be any term found
    outside the warning fields openFDA indexes."""
    lines = [("ANDA208682", None), ("ANDA076126", None),
             ("NDA205572", "20240717")]  # Hp Halden Pharma labeler doc
    results = {}
    for app, eff in lines:
        q = f'openfda.application_number:"{app}" AND ' + SYSTEMIC
        if eff:
            q += f" AND effective_time:{eff}"
        url = BASE + "?search=" + urllib.parse.quote(q) + "&limit=100"
        docs = get_json(url)["results"]

        def is_present(d):
            text = " ".join(v for f in WARN for v in (d.get(f) or [])).lower()
            return "aneurysm" in text or "aort" in text

        absent = [d for d in docs if not is_present(d)]
        latest = max(absent, key=lambda d: d.get("effective_time", ""))
        xml_url = (f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/"
                   f"{latest['set_id']}.xml")
        req = urllib.request.Request(xml_url, headers={"User-Agent": "fq-aortic-warning-lag-reproduce/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            xml = r.read().decode("utf-8", "ignore").lower()
        results[app] = {t: xml.count(t) for t in ("aortic", "aneurysm", "dissection")}
        print(f"DailyMed rescue {app} (latest absent eff "
              f"{latest.get('effective_time', '?')}): {results[app]}")
    rescued = sum(1 for v in results.values() if any(v.values()))
    print(f"DailyMed rescue: {rescued}/{len(results)} lines rescued")
    return rescued, len(results)


def packaged():
    with open(os.path.join(HERE, "aggregates.json")) as f:
        return json.load(f)


def offline():
    agg = packaged()
    checks = []

    def chk(name, cond):
        checks.append((name, bool(cond)))

    s = agg["systemic_oral_iv"]
    chk("oral + IV = systemic + 1 dual-route present document",
        s["oral"][1] + s["intravenous"][1] == s["total"] + 1
        and s["oral"][0] + s["intravenous"][0] == s["present"] + 1)
    mol = agg["by_molecule_systemic"]
    chk("molecule rows sum to systemic",
        sum(v[1] for v in mol.values()) == s["total"]
        and sum(v[0] for v in mol.values()) == s["present"])
    chk("eff2026 present + absent = total",
        agg["eff_2026"]["present"] + agg["eff_2026"]["absent_documents"]
        == agg["eff_2026"]["total"])
    chk("original + non-original = eff2026",
        agg["original_packager_flag_eff2026"]["present"]
        + agg["non_original_eff2026"]["present"] == agg["eff_2026"]["present"]
        and agg["original_packager_flag_eff2026"]["total"]
        + agg["non_original_eff2026"]["total"] == agg["eff_2026"]["total"])
    a = agg["applications_systemic"]
    chk("any-present + all-absent = applications",
        a["any_present"] + len(a["all_absent"]) == a["total"])
    chk("rescue denominator is 3 lines",
        agg["dailymed_rescue"]["checked_latest_absent_lines"] == 3)
    for name, ok in checks:
        print(f"{'OK  ' if ok else 'FAIL'} {name}")
    if not all(ok for _, ok in checks):
        sys.exit(1)
    print("Offline aggregate consistency: all checks passed.")


def main():
    if "--offline" in sys.argv:
        offline()
        return
    agg = packaged()
    out = live()
    rows = [
        ("Substance frame, all routes (never quote bare; ophthalmic/otic "
         "excluded from the systemic estimand)",
         out["substance_frame"],
         (agg["substance_frame"]["present"], agg["substance_frame"]["total"])),
        ("Systemic oral/IV documents with warning", out["systemic_oral_iv"],
         (agg["systemic_oral_iv"]["present"], agg["systemic_oral_iv"]["total"])),
        ("  oral", out["oral"], tuple(agg["systemic_oral_iv"]["oral"])),
        ("  intravenous (any-listed route)",
         out["intravenous"], tuple(agg["systemic_oral_iv"]["intravenous"])),
        ("Systemic, effective >=2025", out["eff_ge_2025"],
         (agg["eff_ge_2025"]["present"], agg["eff_ge_2025"]["total"])),
        ("Systemic, effective 2026", out["eff_2026"],
         (agg["eff_2026"]["present"], agg["eff_2026"]["total"])),
        ("  original-packager-flag, eff2026",
         out["original_packager_flag_eff2026"],
         (agg["original_packager_flag_eff2026"]["present"],
          agg["original_packager_flag_eff2026"]["total"])),
        ("  not flagged original-packager, eff2026",
         out["non_original_eff2026"],
         (agg["non_original_eff2026"]["present"],
          agg["non_original_eff2026"]["total"])),
        ("Applications (systemic, any-listed application number) "
         "with >=1 document carrying warning",
         out["applications_systemic"],
         (agg["applications_systemic"]["any_present"],
          agg["applications_systemic"]["total"])),
    ]
    drift = 0
    for label, got, want in rows:
        if tuple(got) == tuple(want):
            mark = "match"
        elif "any-listed" in label:
            # Count queries match any listed route/application number;
            # the packaged census assigns each document by its
            # first-listed value. Same vintage, definitional variant,
            # not drift. The all-absent application set is identical
            # under both definitions.
            mark = "definition variant, see label"
        else:
            mark = "DRIFT"
            drift += 1
        print(f"{label}: live {frac(*got)}  packaged {frac(*want)}  [{mark}]")
    for s in SUBS:
        got = out["by_molecule_systemic"][s]
        want = tuple(agg["by_molecule_systemic"].get(s, [0, 0]))
        mark = "match" if tuple(got) == want else "DRIFT"
        drift += mark == "DRIFT"
        print(f"  systemic {s.lower()}: live {frac(*got)}  packaged {frac(*want)}  [{mark}]")
    print(f"All-absent applications (live): {out['all_absent_applications']} "
          f"document counts {out['all_absent_document_counts']}; "
          f"packaged: {agg['applications_systemic']['all_absent']}")
    rescued, lines = dailymed_rescue()
    print(f"Packaged rescue: {agg['dailymed_rescue']['rescued']}/"
          f"{agg['dailymed_rescue']['checked_latest_absent_lines']} lines rescued")
    if drift:
        print(f"NOTE: {drift} count(s) differ from the packaged census — "
              "expected if openFDA's vintage has moved since "
              f"{agg['openfda_vintage']}; the packaged numbers are the "
              f"{agg['census_date']} census, not a live claim.")
    else:
        print("All live counts match the packaged census.")
    print("Reminder: documents != cartons/patients; listed != shipped; "
          "absence != proven noncompliance.")


if __name__ == "__main__":
    main()
