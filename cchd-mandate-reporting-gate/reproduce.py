#!/usr/bin/env python3
"""Recompute every derived number in README.md from printed aggregates.

Aggregates only; standard library only. Run from this directory:
    python3 reproduce.py
Exits non-zero if any check fails or aggregates.csv is missing rows.

Qualifier locks enforced by construction:
- ~120/yr (relative framing) and ~152/yr (absolute framing) are checked
  separately and never combined.
- The printed absolute CI (3.6-4.1/100k) is checked only to flag it as
  INCOHERENT with the relative CI.
- State percentages are documented/reported receipt, never unscreened rates.
- No present-tense lives figure is computed.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
checks = []


def chk(name, got, want, tol=0.06):
    ok = abs(got - want) <= tol
    checks.append(ok)
    print(f"{'MATCH' if ok else 'FLAG '} {name}: {got:.4f} vs {want}")


# --- aggregates.csv must carry every record the README quotes ---
with open(os.path.join(HERE, "aggregates.csv"), newline="") as f:
    rows = {r["record"]: r for r in csv.DictReader(f)}
expected = {
    "abouk_did_relative", "abouk_did_absolute", "abouk_lives_relative",
    "abouk_lives_absolute", "ca_reporting", "va_reporting",
    "va_comparators", "pa_reporting", "ut_reporting", "nv_reporting",
    "phis_its", "sakai_postlaunch", "newsteps_qi", "cost_peterson",
    "cost_grosse", "prenatal_detection", "chd_trend", "uk_uptake",
}
missing = expected - set(rows)
checks.append(not missing)
print(f"{'MATCH' if not missing else 'FLAG '} aggregates.csv records: "
      f"{len(rows)} rows, missing={sorted(missing)}")
# The incoherence flag must travel with the absolute-CI row itself.
flag_ok = "INCOHERENT" in rows["abouk_did_absolute"]["printed_value"]
checks.append(flag_ok)
print(f"{'MATCH' if flag_ok else 'FLAG '} absolute CI row flagged INCOHERENT in CSV")

# --- Abouk lives framings: checked separately, NEVER mixed ---
chk("relative lives low 33.4%*350 (historical ~120 framing)", 0.334 * 350, 116.9)
chk("relative lives high 33.4%*380 (historical ~120 framing)", 0.334 * 380, 126.9)
chk("absolute lives 3.9/100k*3.9M (~152 framing, never mix)", 3.9 * 39, 152.1)
chk("implied baseline 3.9/0.334 per100k", 3.9 / 0.334, 11.68, 0.01)
chk("implied abs CI low (printed 3.6-4.1 is INCOHERENT)", (3.9 / 0.334) * 0.106, 1.24, 0.01)
chk("implied abs CI high (printed 3.6-4.1 is INCOHERENT)", (3.9 / 0.334) * 0.503, 5.87, 0.01)

# --- Reporting panel: documented receipt, NOT unscreened rates ---
chk("CA births in screening data % (reporting gap)", 346854 / 490404 * 100, 70.7)
chk("VA reported screened % recomputed (63.4 printed)", 60968 / 95887 * 100, 63.6)
chk("VA no record % (reporting gap, not unscreened)", 30867 / 95887 * 100, 32.2)
chk("VA not screened w/ reasons %", 4112 / 95887 * 100, 4.3)
chk("VA components minus births (flag +60)", 60968 + 30867 + 4112 - 95887, 60, 0.1)
chk("VA hearing minus CCHD-reported pp (recomputed basis)", 93658/95887*100 - 60968/95887*100, 34.1)
chk("PA CCHD screened % recomputed (97 printed)", 122891 / 126578 * 100, 97.1)
chk("NV screens/births % (screens != newborns)", 27096 / 31514 * 100, 86.0)
chk("NV failed/screens %", 47 / 27096 * 100, 0.17, 0.01)
chk("reporting spread PA-VA pp", 122891 / 126578 * 100 - 60968 / 95887 * 100, 33.5)

# --- PHIS / detection / cost ---
chk("PHIS mortality pp (descriptive only)", 6.6 - 7.5, -0.9)
chk("prenatal detection pp 2014-21", 39.1 - 25.0, 14.1)
chk("late detection pp 2014-21", 16.4 - 22.7, -6.3)
chk("Peterson/Grosse cost ratio (assumption gap)", 40385 / 12000, 3.37, 0.01)

print(f"\n{sum(checks)}/{len(checks)} MATCH")
sys.exit(0 if all(checks) else 1)
