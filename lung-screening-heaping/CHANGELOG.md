# Changelog — lung-screening-heaping package

**Status: Preliminary** — digital research record, not peer-reviewed,
not clinical guidance. Entries record reproduction evidence,
claims-audit evidence, and corrections only; no entry changes the
status label, and **no promotion is logged** unless an entry below
explicitly logs one. "Independent" means a separate team within the
same AI-assisted programme; it does not mean external peer review.
A future "Settled" label would likewise not mean peer review or
clinical guidance.

## 2026-12-30 — Package created (Preliminary); independent rerun recorded

- Initial package built by publish-lane worker 2/7 from hunt F7
  worker reports (lung pooled, lung ACS, attacker 17/30), modern-era
  framing: NHANES 2013–18 + BRFSS 2022 headline, pooled 1999–2018
  stability appendix. Generic ACS-vs-USPSTF count killed as scooped
  (Landy et al. 2024, Liu 2025, Manful 2026); residue is heap-on-cliff with
  excess-15 ≈4.0% of USPSTF-eligible as an upper bound.
- Independent rerun: yes — own code (`code/01_analysis.py`), fresh
  public download of all 20 NHANES files + BRFSS 2022 LLCP2022 from
  CDC into scratch outside the package, `bash reproduce.sh`
  self-check MATCH on eleven headline values (see README
  Reproduction). Claims audit: pending (parent lane).
- Status remains **Preliminary**; no promotion is logged.

## 2026-12-30 — Accessibility audit (wording only, worker 4/7)

- Landy et al. 2024 attribution corrected (Katki senior author);
  CT/EHR/NHIS spelled out. Missing committed artifacts
  (`results/lung_heaping_results.csv`, `results/meta.json`,
  `figures/fig1_heap_on_cliff.png`) generated via `bash
  reproduce.sh`; headline values match the README. No number
  changed. Status remains **Preliminary**; no promotion is logged.
