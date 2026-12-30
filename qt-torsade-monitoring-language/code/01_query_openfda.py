#!/usr/bin/env python3
"""Query openFDA drug/label counts for the QT torsade monitoring-language audit.

Universe: harmonized human prescription-drug SPLs whose
warnings_and_cautions OR warnings section contains "torsade" or
"torsades" (both spellings; older-format warnings included). ECG strings
= ECG/ECGs/EKG/electrocardiogram(s)/electrocardiographic (and separately
electrolyte/electrolytes) in any of six sections:
warnings_and_cautions, dosage_and_administration, warnings, precautions,
boxed_warning, clinical_pharmacology.

Writes results/summary.json and results/tables.csv next to the package root.
Counts are label documents (SPLs), not drugs; see README limits.
"""
import csv
import json
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://api.fda.gov/drug/label.json"
RX = 'openfda.product_type:"HUMAN PRESCRIPTION DRUG"'
FIELDS = ["warnings_and_cautions", "dosage_and_administration", "warnings",
          "precautions", "boxed_warning", "clinical_pharmacology"]
ECG_TERMS = ["ECG", "ECGs", "EKG", "electrocardiogram", "electrocardiograms", "electrocardiographic"]
ECG = " OR ".join("(" + " OR ".join(f'{f}:"{w}"' for w in ECG_TERMS) + ")" for f in FIELDS)
ELY = " OR ".join(f'({f}:"electrolyte" OR {f}:"electrolytes")' for f in FIELDS)
TORS = (f'{RX} AND (warnings_and_cautions:"torsade" OR warnings_and_cautions:"torsades"'
        f' OR warnings:"torsade" OR warnings:"torsades")')


def get(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "biology-research-records audit"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:  # openFDA: no matches
            return {"meta": {"results": {"total": 0}}, "results": []}
        raise
    time.sleep(0.7)  # rate-polite
    return data


def total(search):
    return get({"search": search, "limit": 1})["meta"]["results"]["total"]


def counts(search):
    d = get({"search": search, "count": "openfda.substance_name.exact", "limit": 1000})
    return {r["term"]: r["count"] for r in d.get("results", [])}


def main():
    neither = f"{TORS} AND NOT ({ECG}) AND NOT ({ELY})"
    km = " OR ".join(f'({f}:"hypokalemia" OR {f}:"hypomagnesemia")' for f in FIELDS)
    rows = [
        ("all_torsade_warning_labels", total(TORS)),
        ("no_ecg_language", total(f"{TORS} AND NOT ({ECG})")),
        ("neither_ecg_nor_electrolyte", total(neither)),
        ("neither_but_hypokalemia_or_hypomagnesemia", total(f"{neither} AND ({km})")),
        ("original_packager_total", total(f"{TORS} AND openfda.is_original_packager:true")),
        ("original_packager_no_ecg", total(f"{TORS} AND openfda.is_original_packager:true AND NOT ({ECG})")),
        ("original_packager_neither", total(f"{neither} AND openfda.is_original_packager:true")),
        ("recent_2024plus_total", total(f"{TORS} AND effective_time:[20240101 TO 20261231]")),
        ("recent_2024plus_no_ecg", total(f"{TORS} AND effective_time:[20240101 TO 20261231] AND NOT ({ECG})")),
        ("recent_2024plus_neither", total(f"{neither} AND effective_time:[20240101 TO 20261231]")),
        ("boxed_warning_total", total(f"{TORS} AND _exists_:boxed_warning")),
        ("boxed_warning_no_ecg", total(f"{TORS} AND _exists_:boxed_warning AND NOT ({ECG})")),
        ("boxed_warning_neither", total(f"{neither} AND _exists_:boxed_warning")),
        ("sotalol_total", total(f'{TORS} AND openfda.substance_name:"SOTALOL HYDROCHLORIDE"')),
        ("sotalol_with_ecg", total(f'{TORS} AND openfda.substance_name:"SOTALOL HYDROCHLORIDE" AND ({ECG})')),
        ("citalopram_total", total(f'{TORS} AND openfda.substance_name:"CITALOPRAM HYDROBROMIDE"')),
        ("citalopram_with_ecg", total(f'{TORS} AND openfda.substance_name:"CITALOPRAM HYDROBROMIDE" AND ({ECG})')),
    ]
    c_tors = counts(TORS)
    c_ecg = counts(f"{TORS} AND ({ECG})")
    zero_ecg = {k: v for k, v in c_tors.items() if c_ecg.get(k, 0) == 0}
    summary = {
        "source": "openFDA drug/label.json",
        "universe": "harmonized human prescription SPLs, warnings_and_cautions or warnings contains torsade/torsades",
        "ecg_strings": ECG_TERMS,
        "electrolyte_strings": ["electrolyte", "electrolytes"],
        "monitoring_sections": FIELDS,
        "counts": dict(rows),
        "substance_names_torsade": len(c_tors),
        "substance_names_zero_ecg_labels": zero_ecg,
        "neither_by_substance_name": counts(neither),
        "note": "SPL documents, not drugs; combination products count under each substance name.",
    }
    (ROOT / "results" / "summary.json").write_text(json.dumps(summary, indent=2))
    with open(ROOT / "results" / "tables.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["measure", "labels"])
        w.writerows(rows)
    print(json.dumps(summary["counts"], indent=2))
    print(f"substance names: {len(c_tors)}; zero-ECG substance names: {len(zero_ecg)}")


if __name__ == "__main__":
    main()
