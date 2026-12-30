#!/usr/bin/env bash
# One-command check, from this folder:  bash reproduce.sh
#
# This is a summary-only bundle: it ships no analysis code of its own, so
# there is nothing to install (Python 3 standard library only -- PEP 668
# safe by construction, no pip, no .venv) and no data to download here.
# Each label reproduces from its sibling record; see "Reproduce it" in
# README.md for the per-sibling one commands.
#
# What this script does, offline: it verifies that a SUBSET of the
# headline numbers transcribed into results/headline-labels.csv (see
# "Checker subset scope" in README.md -- MATCH is not a full audit;
# this script does not read README.md) still matches the committed
# results/ files of the sibling records in this repository
# (../afternoon-tsh-nhanes, ../iron-tsat-session, ../wbc-session-labels,
# ../htn-session-screening, ../evening-hypokalemia-session,
# ../session-falsification-nulls), and exits nonzero on any mismatch or
# missing sibling. It does not rerun the sibling analyses and does not
# modify any file. REPRODUCE_STATUS=FULL here means every checker
# step above ran and matched -- still a subset check, not a full audit.
#
# No Python version is verified for this bundle checker in this
# package (it has no CHANGELOG.md yet); it uses the Python 3
# standard library only, with nothing to install.
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "ERROR: python3 not found on PATH; install Python 3 first, then re-run: bash reproduce.sh" >&2
  exit 1
fi
export PYTHONDONTWRITEBYTECODE=1

python3 - <<'PYEOF'
import csv
import os
import sys

fails = []

def check(name, got, want, tol=0.005):
    ok = got is not None and abs(float(got) - want) <= tol
    print(f"  {'ok  ' if ok else 'FAIL'} {name}: {got} (bundle: {want})")
    if not ok:
        fails.append(name)

def rows(path):
    if not os.path.exists(path):
        print(f"  FAIL missing sibling file: {path}")
        fails.append(path)
        return []
    return list(csv.DictReader(open(path)))

bundle = {r["label"]: r for r in rows("results/headline-labels.csv")}

def bundle_pcts(label):
    r = bundle[label]
    return (float(r["morning_pct"]), float(r["afternoon_pct"]),
            float(r["evening_pct"]))

print("Thyroid (TSH) vs ../afternoon-tsh-nhanes/results/by_session.csv:")
by = {r["session"]: r for r in
      rows("../afternoon-tsh-nhanes/results/by_session.csv")}
want = bundle_pcts("Subclinical hypothyroidism")
for sess, w in zip(["morning", "afternoon", "evening"], want):
    if sess in by:
        check(f"SCH {sess} %", round(float(by[sess]["sch45_pct"]), 2), w)
    else:
        check(f"SCH {sess} % source row", None, 0)

print("Iron (TSAT) vs ../iron-tsat-session/results/session_contrasts.csv:")
iron = [r for r in rows("../iron-tsat-session/results/session_contrasts.csv")
        if r["domain"] == "A_adults1999_2002" and r["outcome"] == "tsat20"]
want = bundle_pcts("TSAT below 20%")
if iron:
    r = iron[0]
    for col, w in zip(["morn_pct", "aft_pct", "eve_pct"], want):
        check(f"TSAT<20% {col}", round(float(r[col]), 1), w, tol=0.05)
    check("TSAT<20% adjusted evening pp", round(float(r["adj_eve"]), 2), 21.73)
else:
    check("TSAT<20% source row", None, 0)

print("WBC vs ../wbc-session-labels/results/per_cycle.csv:")
wbc = {(r["cycle"], r["outcome"]): r for r in
       rows("../wbc-session-labels/results/per_cycle.csv")}
for label, r in bundle.items():
    if not label.startswith(("Leukocytosis", "Leukopenia")):
        continue
    cycle = label.split("(")[1].split()[0].replace("-12", "-12")
    outcome = "leukocytosis" if label.startswith("Leukocytosis") else "leukopenia"
    src = wbc.get((cycle, outcome))
    if src is None:
        check(f"{label} source row", None, 0)
        continue
    for col, w in zip(["morn", "aft", "eve"], bundle_pcts(label)):
        check(f"{outcome} {cycle} {col} %", round(float(src[col]), 2), w)
    check(f"{outcome} {cycle} adjusted evening pp",
          round(float(src["adj_eve"]), 2), float(r["adjusted_estimate"]))

print("Blood pressure vs ../htn-session-screening/results/"
      "htn_session_results.csv:")
htn = [r for r in rows("../htn-session-screening/results/htn_session_results.csv")
       if r["block"] == "mercury1118_untreated" and r["outcome"] == "htn130"]
want = bundle_pcts("Blood pressure screening label (untreated adults; gate PASS)")
if htn:
    r = htn[0]
    for col, w in zip(["sess0_est", "sess1_est", "sess2_est"], want):
        check(f"BP>=130/80 untreated {col} %", round(float(r[col]), 2), w)
    check("BP adjusted evening pp", round(float(r["sess2"]), 2), 6.49)
    print("  note: bundle n=15,308 attended a session; sibling analytic "
          f"complete-case n={int(float(r['n'])):,} -- percentages/contrast "
          "are the checked quantities.")
else:
    check("BP>=130/80 untreated source row", None, 0)

print("Potassium vs ../evening-hypokalemia-session/results/:")
disc = {r["outcome"]: r for r in
        rows("../evening-hypokalemia-session/results/discovery_2011_2018.csv")}
want = bundle_pcts("Hypokalemia")
if "K_lt_3.5" in disc:
    r = disc["K_lt_3.5"]
    for col, w in zip(["morn", "aft", "eve"], want):
        check(f"hypokalemia {col} %", round(float(r[col]), 2), w)
    check("hypokalemia adjusted evening pp", round(float(r["adj_eve"]), 2), 3.64)
else:
    check("hypokalemia source row", None, 0)
rep = {r["era"]: r for r in
       rows("../evening-hypokalemia-session/results/replication_primary.csv")}
if "1999-2010" in rep:
    check("hypokalemia replication 1999-2010 evening pp",
          round(float(rep["1999-2010"]["eve"]), 2), 2.90)
else:
    check("hypokalemia replication source row", None, 0)

print("Nulls panel vs ../session-falsification-nulls/results/nulls_panel.csv:")
nulls = rows("../session-falsification-nulls/results/nulls_panel.csv")
tpo = [r for r in nulls if r["control"] == "Anti-TPO >9 IU/mL"]
bundle_nulls = open("results/nulls-panel.csv").read()
ok = bool(tpo) and "-2.28" in tpo[0]["result"] and "-2.28" in bundle_nulls
print(f"  {'ok  ' if ok else 'FAIL'} anti-TPO exception -2.28 pp present "
      "verbatim in both sibling and bundle nulls panels")
if not ok:
    fails.append("anti-TPO verbatim")

print()
if fails:
    print(f"MISMATCH: {len(fails)} check(s) failed -- bundle transcription "
          "does not match sibling records; see README before citing.")
    sys.exit(1)
print("MATCH (subset only -- not a full audit; see README 'Checker "
      "subset scope'): every checked bundle headline number matches its "
      "sibling record's committed results. To rerun a label from public NHANES "
      "data, use that sibling's one command in README.md ('Reproduce it').")
PYEOF
echo "REPRODUCE_STATUS=FULL"
