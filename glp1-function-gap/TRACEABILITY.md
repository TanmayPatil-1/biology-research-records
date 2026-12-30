# Traceability — every number in this record

Frozen source: ClinicalTrials.gov API v2 pull 2026-12-29T22:26Z. The raw
gzipped responses and the all-pulled input tables (all 891 deduped
records) are **not shipped**; what ships is derived data for the 56
included trials (plus the 6 BMI-broad sensitivity trials) — row-level
derived tables, the 1,211 outcome measure+description rows (Pass A text),
flattened baseline age measures, and aggregate summary tables.
`data/README.txt` lists the removed files,
their sizes and SHA-256 hashes, and the public re-download route
(`code/01_rebuild_funnel.py`). `bash reproduce.sh` reruns scripts 02
(shipped mode)–03 and the figure offline from the shipped derived
inputs, regenerating every `results/` table and the figure
byte-identically and asserting the frozen headlines exactly (verified
2026-12-29); the figure is byte-identical under matplotlib 3.6.3,
the version that produced it, and redraws the same numbers with
different file bytes under the pinned matplotlib 3.8.4. Exact boundary: the 891-record funnel and the selection of
the 56 included and 6 BMI-broad trials are **not** rerunnable offline
from raw payloads; they require the withheld all-pulled tables or a
live re-pull (`bash reproduce.sh --live`), which will differ as the
registry changes. Per-step NCT lists with exclusion reasons ship in
`results/funnel_records.csv` / `results/funnel_step_survivors.csv`, so
selection is auditable record-by-record and spot-checkable against the
live registry (sampled audit 54/54 excluded + 4/4 included controls,
`results/funnel_exclusion_audit_sample.csv`; see `FUNNEL.md`). Record
is Settled; the rerun and audit evidence is recorded in
`CHANGELOG.md`, the promotion is logged there, and the freeze
mechanics formerly owed were completed before promotion.
Headline counts were additionally
recomputed independently from `results/included56_list.csv` and
`results/age_extraction.csv` during packaging; all matched.

Read each entry in full, with its labels and qualifiers, before quoting a number.

- **Flagship denominator**
  - Value: n=56 (56 unique NCTs)
  - Traced to: `results/funnel.csv`, `results/included56_list.csv`, `FUNNEL.md`
- **Funnel steps**
  - Value: 891 → 757 → 722 → 363 → 315 → 153 → 121 → 121 → 56
  - Traced to: `results/funnel.csv`, `results/pull_metadata.json`, `results/funnel_records.csv`, `results/funnel_step_survivors.csv`, `results/funnel_exclusion_counts.csv` (sampled audit: `results/funnel_exclusion_audit_sample.csv`, 54/54 + 4/4)
- **Named grip/chair/SPPB/gait/TUG/stair/strength/sarcopenia/frailty**
  - Value: 0/56 each; Wilson 95% upper 6.4%
  - Traced to: `results/headline_and_sensitivities.csv` (PRIMARY rows); independent recount of `included56_list.csv` flags
- **SPPB-equivalent composite**
  - Value: 1/56 (SLIMM-2 LEP-CS, other outcome, CKD)
  - Traced to: headline CSV `lep_cs`; `results/outcome_hits_all.csv`
- **Any objective performance**
  - Value: 5/56 (8.9% [3.9, 19.3]), all among the 6 HF/CKD trials; post-hoc subset 0/50 excl. all 6 HF+CKD
  - Traced to: headline CSV `objective_any` + excl-HF+CKD denominator; recount with `hf_flag`/`ckd_flag`
- **Lean-mass / body-composition-any / PRO function / activity**
  - Value: 5/56 (8.9%) / 15/56 (26.8%) / 26/56 (46.4%) / 2/56 (3.6%)
  - Traced to: headline CSV; recount of trial flags
- **PRO excl. KCCQ-only HF trials**
  - Value: 22/56 (39.3%)
  - Traced to: headline CSV `pro_pf_excl_kccq`
- **Enrollment-weighted objective / PRO share**
  - Value: 4.0% / 72.0%
  - Traced to: recomputed from `included56_list.csv` enrollment × flags
- **Primary-outcome trials**
  - Value: objective 1/56, lean 1/56, PRO 4/56
  - Traced to: `code/03_summary_tables.py` output over `results/outcomes_dual_extract.csv`
- **Era trend**
  - Value: objective 4/16, 0/14, 1/26
  - Traced to: `results/era_trend.csv`
- **Outcomes dual-extracted**
  - Value: 1,211 rows (83 primary, 1,069 secondary, 59 other); agreement 96.4–100%
  - Traced to: `results/outcomes_dual_extract.csv`, `results/dual_extract_agreement.csv`
- **Cohort**
  - Value: median enrollment 459.5, total 53,275; 47 PHASE3 / 7 PHASE2 / 2 PHASE2;PHASE3; 46 industry; 33 semaglutide / 21 tirzepatide / 2 both
  - Traced to: `included56_list.csv` (industry count from `results/trials_adjudicated.csv` sponsor class via script 03)
- **%≥65 extractable**
  - Value: 0/20 results-posted (19 mean/SD + 1 <50/≥50); Wilson upper 16.1%
  - Traced to: `results/age_extraction.csv` recount
- **Normal-approximation ≥65 sensitivity**
  - Value: median 10.2% across 19 mean/SD trials (model-based, sensitivity only)
  - Traced to: `age_extraction.csv` `pct_ge65_normal_approx`
- **Representation context**
  - Value: STEP pooled 7.9% (358/4,523); labels ~9–10% of treated patients; SURMOUNT+SUMMIT 14.4% (926/6,410); ~22% benchmark; ratio ≈0.36–0.45 (0.66 incl. HF SUMMIT)
  - Traced to: External context, **not** frozen-dataset outputs; sources verified 2026-12-29, full citations in README References. STEP pool: Busetto et al., ECO 2026 pooled post-hoc STEP 1/3/4/5/8/9, via secondary reports (358/4,523=7.92%). Labels: Wegovy USPI §8.5 (233 treated aged 65–<75, 9%; 23 aged ≥75, 1%); Zepbound USPI §8.5 (226 treated aged ≥65, 9%; 13 aged ≥75, 0.5%). SURMOUNT+SUMMIT: Alfaris et al., Diabetes Obes Metab 2026;28(9):8072–8083 (926/6,410=14.45%). Benchmark ≈22% derived: Census Vintage 2024 (≥65 = 61.2M of ≈267M adults ≥18, ≈22.9% of adults) × NHANES Aug 2021–Aug 2023 obesity prevalence ratio (38.9% at ages ≥60 vs 40.3% overall, NCHS Data Brief 508) ≈ 22.9% × 38.9/40.3 ≈ 22.1%; age-band mismatch (≥60 prevalence applied to ≥65 share) is why it is labelled approximate. Ratios: 7.92/22=0.36; 9–10/22=0.41–0.45; 14.45/22=0.66.
- **Never-measured counterexamples**
  - Value: STEP UP sit-to-stand, STEP 9 6-minute walk, PLATEAU stair-climb
  - Traced to: Verified 2026-12-29: Hjelmesæth et al., Diabetes Obes Metab 2026;28(12):11653–11663 (STEP UP substudy 30-s sit-to-stand, NCT05646706); STEP 9 (NCT05064735) 6-minute walk in EU Clinical Trials Register results via secondary report; PLATEAU NCT07446998 eligibility text in the frozen registry record ("able to complete the physical function (stair climb) assessment"). None is a prespecified outcome in the frozen extract (consistent with 0/56 named battery).
- **Prior art**
  - Value: Batsis et al., Ann Intern Med 2026;179(7):996–1013, doi:10.7326/ANNALS-25-00478 (no study reported objective physical function); Stüdemann et al., Front Pharmacol 2026;17:1786211, doi:10.3389/fphar.2026.1786211 (≥65 data for 46% of 106 pivotal-trial populations in European public assessment reports)
  - Traced to: Bibliographic details and findings verified 2026-12-29 against PubMed/journal pages; see README References.
- **Age-reporting mechanism**
  - Value: Continuous-only age satisfies the registry template
  - Traced to: ClinicalTrials.gov Baseline Characteristics Template: Age — "use at least one" of categorical (≤18 / 18–65 / ≥65), continuous, or customized (README References).
- **SLIMM-2 LEP-CS composition**
  - Value: 4-m walk + chair stand + balance
  - Traced to: Christensen et al., Contemp Clin Trials 2025;149:107766, doi:10.1016/j.cct.2024.107766 (protocol paper).

## Known discrepancy (documented, immaterial)

The `n_outcomes` column in `results/included56_list.csv` sums to 1,219,
while `results/outcomes_dual_extract.csv` contains 1,211 rows. The 8-row
difference is duplicate-measure outcome rows present in the raw registry
record but absent from the extract: 1 in REDEFINE 1 (NCT05567796, secondary
body-weight) and 7 in COURAGE (NCT06299098, Part C fat-mass/lean-mass/
body-weight/waist rows duplicating measures already extracted). Verified
against the frozen raw pull during packaging, before that pull was
removed from `data/` (hashes in `data/README.txt`). None is a
grip/chair/SPPB/gait/TUG/stair/strength/sarcopenia/frailty outcome, COURAGE
lean-mass is already counted, and no numerator in this record changes.

## Superseded figures — do not use

Earlier draft versions reported n=52 and n=55 denominators (e.g. objective
function 4/52, %≥65 extractable 0/18). Those predate the funnel corrections
in `FUNNEL.md` and are superseded by the frozen n=56 set above. The n=55
sensitivity set (excluding NCT07743983) is shipped for comparison and is
identical in every numerator.
