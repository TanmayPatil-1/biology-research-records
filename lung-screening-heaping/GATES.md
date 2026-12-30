# Gates — lung-screening-heaping

## Pre-stated kill criteria (written before pooled results; F6 modern numbers known)

| # | Criterion (numeric, falsifiable) | Triggered? | Evidence |
|---|---|---|---|
| K1 | Pooled fragile 15–25py ≥20% (upgrade bar) | **Failed: 17.3% (16.1–18.5)** — no upgrade; modern-era framing instead | results: nhanes_pooled_1999_2018_APPENDIX fragile_15_25py |
| K2 | Kill if pooled fragile <15% or flip-either <10% or heap contrasts <2× or era diff ≥10pp | No (17.3%; 28.0%; int20 29.1% vs 19/day 0.06%; quit15 3.8× neighbours; era diffs 2.3/5.0pp) | results file |
| K3 | Flip-either ≥25%, exact-15 ≥3% of eligible, era stability <7pp | Passed (28.0% pooled, 31.3% modern, 36.6% BRFSS; exact-15 5.5% pooled / 5.8% modern) | results file |
| K4 | Generic ACS-vs-USPSTF count claimable | **Killed as scooped** (Landy et al. 2024, Liu 2025, Manful 2026); residue = heap-on-cliff + excess-15 upper bound ≈4.0% of USPSTF-eligible, ACS invariant | README Prior work |
| K5 | BRFSS 2022 replication of fragile/flip/intensity heap | Passed (21.9% / 36.6% / 29.8% vs 19/day 0.04%); quit heap weaker by instrument (1.5×, age-difference) — disclosed, not pooled | results: brfss_2022_MODERN |
| K6 | Independent rerun from fresh public download reproduces headlines | Passed 2026-12-30 (separate worker, own code; reproduce.sh self-check MATCH) | CHANGELOG |

## Owed before publish lane

- [x] Design-based CIs on every headline number; modern-era primary, pooled appendix
- [x] Fresh-download data only; row counts recorded in results/meta.json
- [x] Independent rerun (own code) recorded in CHANGELOG; claims audit by parent lane still owed
- [x] Prior-art / scoop table; novelty stated narrowly, search-bounded
- [x] Qualifier-inseparable headline in title/summary/claim/figure/citation
- [x] Figure + value-bearing alt text; same numbers in tables
- [x] reproduce.sh exits 0 from fresh download, headline self-check MATCH
- [ ] Exclusion screen at staging: allowlist-built payload, no held material (parent lane)
- [ ] Duplication check vs live repo index (no lung/heaping record in local index; live re-check owed)

## Owed before Settled (beyond Preliminary publish)

- [ ] (1) independent re-run ✓, (2) claims audit, (3) record-specific
      gates above, (4) promotion logged in CHANGELOG — all four;
      passing (1)+(2) alone does not make a record Settled.
      Attacker score 17/30 and failed pooled fragile bar cap this at
      Preliminary unless new evidence is pre-stated and passes.
