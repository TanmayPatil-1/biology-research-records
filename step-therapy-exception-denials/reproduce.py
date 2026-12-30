#!/usr/bin/env python3
"""Recompute headline numbers with stated inputs from README.md.

Inputs are regulator-reported aggregates only (VA HD10 executive summary;
MA DOI Commission DRAFT Oct 2026). No participant-level data.
Qualifiers travel with numbers: MA draft non-final + non-uniform definition;
VA exact denominator unstated; requests != patients; fully-insured only.
"""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent

def pct(a, b):
    return 100.0 * a / b

# --- Virginia HD10 (2023-2025 pooled, comprehensive carriers) ---
va_denied, va_appealed, va_reversed = 33722, 1473, 750
print(f"VA appealed/denied = {pct(va_appealed, va_denied):.2f}%  (reported counts)")
print(f"VA reversed/appealed = {pct(va_reversed, va_appealed):.1f}%")
print("VA exact denominator NOT stated in executive summary; no back-calculation printed or quotable.")
assert abs(pct(va_appealed, va_denied) - 4.37) < 0.01
assert abs(pct(va_reversed, va_appealed) - 50.9) < 0.1

# --- Massachusetts DRAFT Oct 2026, 14 carriers ---
ma = {
    2024: dict(req=64972, notauth=22240, appeals=1271, ext=2),
    2025: dict(req=111148, notauth=39586, appeals=4369, ext=28),
}
for yr, d in ma.items():
    print(f"MA {yr} not-authorized = {d['notauth']:,}/{d['req']:,} = {pct(d['notauth'], d['req']):.1f}%"
          f"  appeals/notauth = {pct(d['appeals'], d['notauth']):.1f}%  external = {d['ext']}")
assert abs(pct(22240, 64972) - 34.2) < 0.05
assert abs(pct(39586, 111148) - 35.6) < 0.05
# arithmetic-slip checks documented in report
assert 39972 + 21301 == 61273 != 61266
assert 713 + 417 == 1130 != 1241
print("MA 2024 integrity slips confirmed: med/surg auth+notauth exceeds stated requests by 7;"
      " appeal outcomes short by 111")

total_req_lower = 100000 + sum(d["req"] for d in ma.values())
total_denied = va_denied + sum(d["notauth"] for d in ma.values())
print(f"Combined requests > {total_req_lower:,} (VA 2023-2025 pooled >100,000 + MA 2024 + MA 2025); denied/not-authorized = {total_denied:,} = VA 33,722 + MA2024 22,240 + MA2025 39,586 (count only, periods differ)")
print("No pooled denial rate computed: MA definition non-uniform, VA denominator unstated.")

# --- Census partitions ---
rows = list(csv.DictReader(open(HERE / "census.csv")))
print(f"\nCensus states coded: {len(rows)}")
from collections import Counter
print("Template families:", dict(Counter(r["template_family"] for r in rows)))
print("Deemed-granted: yes", sum(r["deemed_granted_on_silence"] == "1" for r in rows),
      "| no", sum(r["deemed_granted_on_silence"] == "0" for r in rows),
      "| unknown", sum(r["deemed_granted_on_silence"] == "unknown" for r in rows))
print("Annual exception reporting:", [r["state"] for r in rows if r["annual_exception_reporting"].startswith("yes")])
assert len(rows) == 21
assert all(None not in r and all(v is not None for v in r.values()) for r in rows), "census row field-count defect"
assert len(set(r["template_family"] for r in rows)) == 11

# --- Covered-lives bounds (swing-robust, order-of-magnitude only) ---
# National commercial fully-insured universe: fully-insured group ~47-50M
# (KFF: MA 33M = ~70% of fully-insured group -> ~47M; MFA 49.9M incl FEHBP)
# + individual market 20.5-25.2M (KFF Jun 2026 / Jun 2025).
group_lo, group_hi = 47.0, 49.9
ind_lo, ind_hi = 20.5, 25.2
comm_lo, comm_hi = group_lo + ind_lo, group_hi + ind_hi
us_pop = 340.0  # approx resident population, millions; sanity anchor only
print(f"\nNational commercial fully-insured+individual: {comm_lo:.1f}-{comm_hi:.1f}M")
print(f"As share of ~{us_pop:.0f}M residents even if 100% sat in shall-grant states:"
      f" {pct(comm_lo, us_pop):.1f}-{pct(comm_hi, us_pop):.1f}%  -> >=80% reach claim KILLED in all swings")
# Self-funded share of employer-covered workers 63-67% (KFF 2024/2025)
for sf in (63, 67):
    print(f"Self-funded {sf}% of employer-covered workers -> state mandates reach only"
          f" {100-sf}% of that segment via insurer regulation")
# Materiality direction: even low bound is tens of millions; receipts ~95k denials
assert comm_lo > 50
print(f"Materiality: low bound {comm_lo:.1f}M lives nationally; VA+MA receipts alone"
      f" {total_denied:,} denied/not-authorized requests -> not trivial, but requests != patients")
print("\nAll checks passed.")
