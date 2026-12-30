"""Offline headline asserts: packaged aggregates + census vs README.

No downloads. Exits nonzero on any mismatch.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []

expected = {
    '2005-06': (59.29, 3.49, 5.99, 0.55),
    '2007-08': (15.71, 0.82, 15.61, 0.82),
    '2009-10': (14.44, 0.69, 14.39, 0.69),
    '2011-12': (16.80, 0.83, 16.75, 0.82),
    '2013-14': (32.68, 1.87, 3.06, 0.17),
    '2015-16': (30.76, 2.61, 2.83, 0.26),
    '2017-18': (24.50, 1.78, 2.16, 0.20),
    '2021-23': (17.98, 0.64, 17.97, 0.64),
}
with open(ROOT / 'results' / 'aggregates.csv', newline='') as f:
    rows = {r['cycle']: r for r in csv.DictReader(f)}
if set(rows) != set(expected):
    errors.append(f"cycles {sorted(rows)} != {sorted(expected)}")
for cycle, (a, b, c, d) in expected.items():
    if cycle not in rows:
        continue
    got = tuple(float(rows[cycle][k]) for k in
                ('nonmissing_pct', 'nonmissing_se',
                 'missing_as_no_pct', 'missing_as_no_se'))
    if got != (a, b, c, d):
        errors.append(f"{cycle}: {got} != {(a, b, c, d)}")

with open(ROOT / 'results' / 'census.csv', newline='') as f:
    census = list(csv.DictReader(f))
counts = Counter(r['code'] for r in census)
if len(census) != 15:
    errors.append(f"census codable {len(census)} != 15")
if counts != Counter({'naive': 9, 'unstated': 6}):
    errors.append(f"census counts {dict(counts)} != naive 9/unstated 6 (harmonised 0, acknowledged 0)")
classifiable = counts['naive'] + counts['harmonised'] + counts['acknowledged-only']
if classifiable != 9 or counts['naive'] != 9:
    errors.append("naive share of classifiable != 9/9")
for r in census:
    if not r['url'].startswith('https://'):
        errors.append(f"census id {r['id']}: url not https")

if errors:
    print("MISMATCH")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("MATCH: aggregates 8 cycles; census 15 codable, naive 9/9 classifiable, 6 unstated")
