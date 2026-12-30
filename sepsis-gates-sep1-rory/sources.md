# Sources

Verification status checked 2026-12-30 by HTTP HEAD from the staging run.
`200` = page responded. `403` = bot-block on HEAD request — URL is as
transcribed in the source package, content was **not** re-verified this run;
do not treat a 403 as verified. Citation-only entries have no URL in the
source package and none was invented.

## Primary / program sources

- SEP-1 specification (P4QM measure 00678-01-C-HIQR) — denominator,
  exclusions, all-or-none numerator, Oct 2015 reporting:
  https://p4qm.org/msr-measures/00678-01-c-hiqr — HEAD 200
- CMS QualityNet, Hospital VBP performance (FY2027–29 thresholds/benchmarks):
  https://qualitynet.cms.gov/inpatient/hvbp/performance — HEAD 200
- CMS QualityNet, Hospital VBP measures (Safety domain, 6 measures):
  https://qualitynet.cms.gov/inpatient/hvbp/measures — HEAD 200
- CMS QualityNet, VBP participation:
  https://qualitynet.cms.gov/publicgateway/public/inpatient/hvbp/participation — HEAD 200
- CMS QualityNet, VBP payment (2% withhold mechanics):
  https://qualitynet.cms.gov/inpatient/hvbp/payment — HEAD 200
- CMS QualityNet, HAC measures (SEP-1 not in HAC — zero HAC dollars):
  https://qualitynet.cms.gov/inpatient/hac/measures — HEAD 200
- CMS Provider Data, linking quality to payment (FY2026 pool, secondary):
  https://data.cms.gov/provider-data/topics/hospitals/linking-quality-to-payment — HEAD 403 (bot-block, not re-verified)

## Studies

- Kahn et al., *JAMA* 2019 — NY Rory's Regulations, 1,012,410 admissions,
  509 hospitals; crude −1.4pp AND adjusted −3.2pp at Q10 only;
  C. difficile significant decrease, CVC use significant increase:
  https://medstaff.chsbuffalo.org/wp-content/uploads/2019/07/Association-Between-State-Mandated-Protocolized-Sepsis-Care-and-In-hospital-Mortality-Among-Adults-With-Sepsis.pdf
- Gigli et al. 2020 — pediatric NY primary analysis null (P=.06):
  https://pubmed.ncbi.nlm.nih.gov/32605994/
- Kempker et al. — 2017 SEP-1 state table (NY CMS universe 170, 82.4%
  reporting, mean 47.1% among reporters):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6421646/
- Roadmap for Successful State Sepsis Regulations (2021) — prior-art
  NY-vs-federal contrast: https://pmc.ncbi.nlm.nih.gov/articles/PMC8423398/
- End Sepsis (2023) — prior-art Rory's-vs-SEP-1 differences:
  https://www.endsepsis.org/2023/08/17/end-sepsis-sep-1-response/
- Ford et al., *Crit Care* 2026;30:396 — national compliance 50%→64%
  (2017–24), population mortality 52.5→52.4/100k (2015–24), ecological:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13422303/ — HEAD 200
- Ford et al., *Ann Emerg Med* 2026 (online 23 Nov 2026) — 50-state panel,
  Bonferroni survivors ME/NY/VA:
  https://www.annemergmed.com/article/S0196-0644(26)01504-0/fulltext — HEAD 403 (bot-block, not re-verified)
- Ford et al., *Ann Intern Med* 2025 — AIM systematic review, 17 observational
  studies, none low bias, **no meta-analysis / no pooled effect**:
  https://pubmed.ncbi.nlm.nih.gov/39961104/ · full text https://pmc.ncbi.nlm.nih.gov/articles/PMC12015987/
- Rhee et al. 2021 — 114 hospitals, 117,510; mortality level OR 0.94
  [0.68–1.29], trend OR 1.00 [0.97–1.04]:
  https://pubmed.ncbi.nlm.nih.gov/34928358/
- Barbash et al. 2021 — 11 hospitals, 51,810; mortality
  difference 0.1pp [−0.9, 1.1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8844885/
- Townsend et al., *Chest* 2022 — patient-level 5.67pp → 4.06pp stringent,
  shock null, never bare:
  https://journal.chestnet.org/article/S0012-3692(21)03623-0/fulltext
- Pakyz/Stevens et al., *Clin Infect Dis* 2021 — antibiotic harm side,
  111 hospitals: https://pubmed.ncbi.nlm.nih.gov/32827032/ — HEAD 203
- Levy et al., *AJRCCM* 2018 — within-NY supporting only, straddles SEP-1 launch:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6290949/ — HEAD 200
- Rhee et al., *JAMA* 2017 — coding drift (+10.3%/yr explicit vs +0.6%/yr
  clinical, 409 hospitals):
  https://hsrd.research.va.gov/research/citations/abstract.cfm?Identifier=120207
- CDC NCHS Data Brief 422 — death-certificate sepsis mortality context:
  https://www.cdc.gov/nchs/products/databriefs/db422.htm — HEAD 403 (bot-block, not re-verified)

## Flags carried from the source package

- FY2026 VBP threshold/benchmark (0.597482/0.843620) is secondary-only,
  not re-verified on QualityNet primary this run.
- Ford supplement death-certificate code list not retrieved; multiple-cause
  reading is labelled inference in README, never asserted.
- FY2026 pool ≈$1.79B and net-moved ≈$217M are secondary estimates.
- Derived VBP dollars are arithmetic allocations, not observed payment variation.
