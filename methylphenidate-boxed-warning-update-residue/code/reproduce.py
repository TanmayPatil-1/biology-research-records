#!/usr/bin/env python3
"""Reproduce the methylphenidate boxed-warning wording census.

Preliminary record; see ../README.md. Documents only.

Pulls every openFDA label document with generic name
"methylphenidate hydrochloride", keeps PI-bearing documents (an
indications or warnings field present), and searches the full text
for the exact phrase "abuse, misuse, and addiction"
(case-insensitive). Writes only aggregate counts to ../results/;
raw label text is held in memory and never written to disk.

The DailyMed rescue (0 of 10 at the 2026-12-31 snapshot) is an
archived aggregate: this script prints the current miss list so each
miss can be re-checked by hand in DailyMed's SPL-XML copy
(https://dailymed.nlm.nih.gov/). It does not overwrite the archived
DailyMed result.

Python 3 standard library only. Needs internet access to
https://api.fda.gov/drug/label.json
"""
import json
import pathlib
import urllib.parse
import urllib.request

PHRASE = "abuse, misuse, and addiction"
GENERIC = "methylphenidate hydrochloride"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAPSHOT = {
    "miss": 10, "total": 74, "original_packager_misses": 9,
    "latest_miss_apps": 6, "latest_total_apps": 47,
    "eff2026_miss": 2, "eff2026_total": 27,
}


def pull_all():
    docs, skip = [], 0
    while True:
        q = urllib.parse.urlencode({
            "search": f'openfda.generic_name:"{GENERIC}"',
            "limit": 100, "skip": skip,
        })
        url = f"https://api.fda.gov/drug/label.json?{q}"
        with urllib.request.urlopen(url, timeout=60) as r:
            payload = json.load(r)
        batch = payload.get("results", [])
        docs.extend(batch)
        total = payload["meta"]["results"]["total"]
        skip += len(batch)
        if skip >= total or not batch:
            return docs, payload["meta"].get("last_updated")


def full_text(doc):
    parts = []
    for value in doc.values():
        if isinstance(value, list):
            parts.extend(str(v) for v in value)
        elif isinstance(value, str):
            parts.append(value)
    return " ".join(parts).lower()


def is_pi_bearing(doc):
    return bool(doc.get("indications_and_usage") or doc.get("warnings")
                or doc.get("warnings_and_cautions"))


def is_repackager(doc):
    return bool((doc.get("openfda") or {}).get("original_packager_product_ndc"))


def app_number(doc):
    apps = (doc.get("openfda") or {}).get("application_number") or []
    return apps[0] if apps else None


def main():
    docs, last_updated = pull_all()
    pi = [d for d in docs if is_pi_bearing(d)]
    misses = [d for d in pi if PHRASE not in full_text(d)]
    orig_misses = [d for d in misses if not is_repackager(d)]

    # A document can carry more than one application number; it counts
    # toward the latest-document check for each application it lists.
    latest = {}
    for d in pi:
        for app in (d.get("openfda") or {}).get("application_number") or []:
            if (app not in latest
                    or d.get("effective_time", "") > latest[app].get("effective_time", "")):
                latest[app] = d
    latest_miss = [a for a, d in latest.items() if PHRASE not in full_text(d)]

    def vintage(year):
        sub = [d for d in pi if d.get("effective_time", "")[:4] == str(year)]
        return sum(PHRASE not in full_text(d) for d in sub), len(sub)

    def vintage_from(year):
        sub = [d for d in pi if d.get("effective_time", "")[:4] >= str(year)]
        return sum(PHRASE not in full_text(d) for d in sub), len(sub)

    e26 = vintage(2026)
    summary = {
        "status": "Preliminary, not peer-reviewed, documents only",
        "source_last_updated": last_updated,
        "generic_name": GENERIC,
        "phrase_searched": PHRASE,
        "pi_bearing_documents": {"miss": len(misses), "total": len(pi),
                                 "hit": len(pi) - len(misses)},
        "misses_original_packager": {"original_packager": len(orig_misses),
                                     "misses": len(misses)},
        "latest_per_application": {"miss_applications": len(latest_miss),
                                   "total_applications": len(latest),
                                   "hit_applications": len(latest) - len(latest_miss)},
        "effective_2026_documents": {"miss": e26[0], "total": e26[1]},
        "effective_2024_or_later_documents": dict(
            zip(("miss", "total"), vintage_from(2024))),
        "effective_2025_or_later_documents": dict(
            zip(("miss", "total"), vintage_from(2025))),
        "dailymed_rescue_archived_2026_12_31": {"phrase_found": 0,
                                                "misses_checked": 10},
        "qualifiers": [
            "pre-2023 abuse/dependence boxed warning retained in misses; "
            "never no boxed warning",
            "documents/applications only; not patients, prescriptions, "
            "shipped units, or harm",
            "listed Prescription in Drugs@FDA is not shipped or dispensed",
            "absence in a document is not by itself noncompliance; "
            "no FDA implementation deadline retrieved",
        ],
    }
    out = ROOT / "results" / "summary_regenerated.json"
    out.write_text(json.dumps(summary, indent=2) + "\n")

    print(f"openFDA last_updated: {last_updated}")
    print(f"PI-bearing documents missing phrase: {len(misses)}/{len(pi)} "
          f"(committed 2026-12-31 snapshot: {SNAPSHOT['miss']}/{SNAPSHOT['total']})")
    print(f"  original-packager among misses: {len(orig_misses)}/{len(misses)} "
          f"(snapshot: {SNAPSHOT['original_packager_misses']}/10)")
    print(f"Latest-per-application misses: {len(latest_miss)}/{len(latest)} applications "
          f"(snapshot: {SNAPSHOT['latest_miss_apps']}/{SNAPSHOT['latest_total_apps']})")
    print(f"Effective-2026 misses: {e26[0]}/{e26[1]} "
          f"(snapshot: {SNAPSHOT['eff2026_miss']}/{SNAPSHOT['eff2026_total']})")
    print("DailyMed rescue: archived snapshot result 0/10; re-check the "
          "misses below by hand in DailyMed SPL-XML.")
    for d in sorted(misses, key=lambda x: x.get("effective_time", "")):
        print(f"  miss: app={app_number(d)} eff={d.get('effective_time')} "
              f"repackager={is_repackager(d)} set_id={d.get('set_id')}")
    if len(misses) != SNAPSHOT["miss"] or len(pi) != SNAPSHOT["total"]:
        print("NOTE: differs from the committed snapshot. Expected if FDA "
              "labels have revised since 2026-12-31; see README before "
              "citing either number.")
    else:
        print("MATCH with committed snapshot.")
    print(f"Wrote {out} (aggregate counts only; no raw label text saved).")


if __name__ == "__main__":
    main()
