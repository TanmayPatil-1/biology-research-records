#!/usr/bin/env python3
"""Recompute derived percentages from published numerators/denominators.

Checks only the arithmetic below (derived shares/differences quoted in
README.md / aggregates.csv). It does NOT check effect estimates (HRs,
ARDs, AMEs, ATETs) or extraction accuracy — read the primaries in
DATA_PROVENANCE.md. Public aggregates only; no raw participant data.
Run: python3 reproduce.py
"""
checks = [
    ("SAMHSA SOTA first-week adoption 37/46", 37 / 46 * 100, 80.4),
    ("SAMHSA OTP updated criteria 199/241", 199 / 241 * 100, 82.6),
    ("SAMHSA SOTA all-13 adopted 17/46", 17 / 46 * 100, 37.0),
    ("SAMHSA OTP all-13 implemented 6/241", 6 / 241 * 100, 2.5),
    ("VOICES >=3d share of all 54/428", 54 / 428 * 100, 12.6),
    ("VOICES flexibility-state share 285/428", 285 / 428 * 100, 66.6),
    ("DPA stricter take-home 12/52", 12 / 52 * 100, 23.1),
    ("Figgatt self-reported selling 4/87", 4 / 87 * 100, 4.6),
    ("Borquez never any flexibility 162/376", 162 / 376 * 100, 43.1),
    ("Borquez ever >7 consecutive days 17/376", 17 / 376 * 100, 4.5),
    ("Borquez flexibility pp change 13.8-3.5", 13.8 - 3.5, 10.3),
    ("Borquez total unsupervised post 13.8+4.8", 13.8 + 4.8, 18.6),
    ("US retention delta 60.0-60.1", 60.0 - 60.1, -0.1),
]
for name, got, want in checks:
    ok = abs(got - want) < 0.06
    print(f"{'MATCH' if ok else 'MISMATCH'} {name}: {got:.2f} (record {want})")
    assert ok, name
print("All derived aggregates match (qualifiers in README/aggregates.csv are inseparable).")
