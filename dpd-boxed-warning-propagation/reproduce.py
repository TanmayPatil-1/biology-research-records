#!/usr/bin/env python3
"""Reproduce the DPD boxed-warning propagation record (Preliminary).

Default (offline): read aggregates.csv beside this script and check the
frozen 2026-12-30 snapshot counts; print PASS/FAIL. No network needed.

--live: re-pull public openFDA (label/drugsfda/ndc) and DailyMed SPL XML
and recompute aggregate counts from source documents. Live listings may
have drifted since the snapshot.

Marker: boxed_warning contains 'DPD' AND the exact phrase
'Test patients for genetic variants of DPYD'.
Strata are NEVER pooled: capecitabine (oral, prompt same-as-reference
duty, no dated per-holder deadline found) vs fluorouracil IV (dated
505(o)(4) duty). Documents are not patients; a listed SPL is not a
shipped carton; absence is not noncompliance. Hardened capecitabine
cell = Prescription status + listed SPL + >=1 active NDC listing:
3 all-miss of 9 (Accord mechanism unresolved; MSN, Teyro strongest).
Broader capecitabine cells must never be quoted bare (Shilpa
marketed-uncertain; Rising unlisted).
Expected snapshot (2026-12-29 vintage): capecitabine docs 10/17 hit,
hardened cell 3 all-miss of 9; IV docs 23/29 hit, 0 all-miss of 14
applications; DailyMed rescue 0/18.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def offline():
    path = os.path.join(HERE, "aggregates.csv")
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    def find(stratum, unit_part):
        hits = [r for r in rows if r["stratum"] == stratum
                and unit_part in r["unit"]]
        assert len(hits) == 1, (stratum, unit_part, len(hits))
        return hits[0]

    checks = []
    hard = find("capecitabine", "active NDC")
    checks.append(("hardened capecitabine denominator", hard["denominator"], "9"))
    checks.append(("hardened capecitabine all-miss", hard["all_miss"], "3"))
    checks.append(("hardened capecitabine applicant-hit",
                   hard["boxed_dpd_test_hit"], "6 applicant-hit"))
    strong = find("capecitabine", "stale-listed")
    checks.append(("stale-listed sub-cell all-miss", strong["all_miss"], "2"))
    cape_docs = find("capecitabine", "openFDA docs")
    checks.append(("capecitabine docs hit",
                   (cape_docs["boxed_dpd_test_hit"], cape_docs["denominator"]),
                   ("10", "17")))
    iv_apps = find("fluorouracil-IV", "applications in census")
    checks.append(("IV applications all-miss", iv_apps["all_miss"], "0"))
    checks.append(("IV applications denominator", iv_apps["denominator"], "14"))
    iv_docs = find("fluorouracil-IV", "openFDA docs")
    checks.append(("IV docs hit",
                   (iv_docs["boxed_dpd_test_hit"], iv_docs["denominator"]),
                   ("23", "29")))
    rescue = find("both-separately", "rescue")
    checks.append(("DailyMed rescue hit",
                   (rescue["boxed_dpd_test_hit"], rescue["denominator"]),
                   ("0", "18")))
    # Internal partition: hardened cell closes (6 hit + 3 all-miss = 9);
    # IV applications close (9 all-hit + 5 mixed + 0 all-miss = 14).
    checks.append(("hardened partition closes",
                   int(hard["boxed_dpd_test_hit"].split()[0])
                   + int(hard["all_miss"]), 9))
    checks.append(("IV partition closes",
                   int(iv_apps["boxed_dpd_test_hit"].split()[0])
                   + int(iv_apps["mixed"]) + int(iv_apps["all_miss"]), 14))

    ok = True
    for name, got, want in checks:
        status = "ok" if got == want else "MISMATCH"
        if got != want:
            ok = False
        print(f"{status}: {name}: got {got!r}, expected {want!r}")
    print("Qualifiers: strata never pooled; documents are not patients; "
          "listed is not shipped; absence is not noncompliance; "
          "Accord mechanism unresolved.")
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


def live():
    import collections
    import json
    import re
    import urllib.parse
    import urllib.request

    def get(url, raw=False):
        req = urllib.request.Request(
            url, headers={"Accept": "application/json",
                          "User-Agent": "research-census"})
        with urllib.request.urlopen(req, timeout=60) as r:
            b = r.read()
            return b.decode("utf-8", "ignore") if raw else json.loads(b)

    miss_setids = []
    # Strata printed separately; never pooled into one fraction.
    for name, q, route in [
            ("capecitabine", 'openfda.generic_name:"CAPECITABINE"', "ORAL"),
            ("fluorouracil-IV", 'openfda.generic_name:"FLUOROURACIL"',
             "INTRAVENOUS")]:
        d = get("https://api.fda.gov/drug/label.json?search="
                + urllib.parse.quote(q) + "&limit=100")
        print(name, "label last_updated", d["meta"]["last_updated"])
        docs = [x for x in d["results"]
                if route in x.get("openfda", {}).get("route", [])]
        apps = collections.defaultdict(list)
        for x in docs:
            bw = " ".join(x.get("boxed_warning", []))
            hit = ("DPD" in bw) and (
                "Test patients for genetic variants of DPYD" in bw)
            apps[x["openfda"]["application_number"][0]].append(hit)
            if not hit:
                miss_setids.append(
                    (name, x["openfda"]["application_number"][0],
                     x["set_id"]))
        print(name, "docs", len(docs),
              "hit", sum(sum(v) for v in apps.values()),
              "apps", len(apps),
              "all-hit", sum(all(v) for v in apps.values()),
              "all-miss", sum(not any(v) for v in apps.values()),
              "mixed", sum(any(v) and not all(v) for v in apps.values()))

    # Drugs@FDA marketing status + post-duty (2025-10-03) labeling
    # approvals, capecitabine (hardened-denominator inputs).
    d = get("https://api.fda.gov/drug/drugsfda.json?search="
            + urllib.parse.quote(
                'products.active_ingredients.name:"CAPECITABINE"')
            + "&limit=100")
    for x in sorted(d["results"], key=lambda x: x["application_number"]):
        post = [(s["submission_number"], s["submission_status_date"])
                for s in x.get("submissions", [])
                if s.get("submission_class_code") == "LABELING"
                and s.get("submission_status_date", "") > "20251003"]
        print(x["application_number"], x.get("sponsor_name"),
              sorted(set(p["marketing_status"] for p in x["products"])),
              "post-duty labeling approvals", post)

    # Active NDC listings for capecitabine (marketed verification).
    d = get("https://api.fda.gov/drug/ndc.json?search="
            + urllib.parse.quote('generic_name:"CAPECITABINE"')
            + "&limit=100")
    for x in d["results"]:
        if x.get("marketing_category") == "ANDA":
            print("NDC", x.get("product_ndc"), x.get("labeler_name"),
                  "start", x.get("marketing_start_date"),
                  "end", x.get("marketing_end_date"),
                  "listing_exp", x.get("listing_expiration_date"))

    # DailyMed rescue: every miss setid + DailyMed-only capecitabine docs.
    extra = [
        ("capecitabine", "ANDA207456",
         "9ec7f840-e746-ded8-e053-2995a90ab3a2"),   # Areva (Shilpa)
        ("capecitabine", "ANDA207456",
         "8b1fb519-9210-4f12-b364-159073b5b454"),   # Pilnova (Shilpa)
        ("capecitabine", "none",
         "87173e7c-6e29-2e85-e053-2a91aa0ae4ae"),   # Prodigy 2019
        ("capecitabine", "NDA020896",
         "6b76b5bb-1d69-43f9-99c6-f39a0b6d8a26"),   # Physicians Total Care
        ("capecitabine", "NDA020896",
         "a732b303-9bbd-42ba-a7c5-61c21629ba93"),   # Florida DOH
    ]
    rescued = 0
    for name, app, setid in miss_setids + extra:
        xml = get("https://dailymed.nlm.nih.gov/dailymed/services/v2/"
                  f"spls/{setid}.xml", raw=True)
        phrase = "Test patients for genetic variants of DPYD" in xml
        rescued += phrase
        print("rescue-check", name, app, setid,
              "phrase_anywhere", phrase,
              "boxed_section_present", "34066-1" in xml,
              "xml_apps", sorted(set(re.findall(r"ANDA\d{6}|NDA\d{6}", xml))))
    print("DailyMed rescue", rescued, "/", len(miss_setids) + len(extra))
    print("Live pull done. Compare with the frozen snapshot in "
          "aggregates.csv; drift is expected as listings update. "
          "Strata never pooled; absence is not noncompliance.")
    return 0


if __name__ == "__main__":
    sys.exit(live() if "--live" in sys.argv[1:] else offline())
