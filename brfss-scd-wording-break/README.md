# BRFSS subjective cognitive decline: do not trend across the 2023 wording break — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory research record, not peer reviewed,
not clinical guidance. Prepared 2026-12-30.
Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
This record makes no first, discovery, or priority claim: the wording
effect was predicted by a randomized split-sample experiment before the
revision fielded, and the 2023 level was already published (see Prior
art). It is a **harmonization replication** — a within-state, design-based
quantification of the level break so that other analysts do not pool or
trend across it unknowingly. Status does not transfer or inherit through
citation, grouping, or linking. "Settled" in this record series, if ever
applied, means internal replication gates passed; it is **not** peer review.

**Contents:** [Plain language](#plain-language-summary) · [Key numbers](#key-numbers-age-45-yesno-valid-taylor-linearized-ses) · [Wording](#wording-verbatim) · [Harmonization rules](#harmonization-rules) · [Prior art](#prior-art-who-already-documented-what) · [Uptake](#uptake-census-convenience-sample-stated-limits) · [Methods](#methods-in-brief) · [Limits](#limits) · [Reproduce](#reproduce)

## Plain-language summary

The US Behavioral Risk Factor Surveillance System (BRFSS) asks adults aged
45+ an optional "cognitive decline" module. In 2023 the module was revised:
the introduction was shortened and the screening question changed from
"confusion or memory loss" to "difficulties with thinking or memory"
(verbatim text below). Measured subjective cognitive decline (SCD) jumped
by roughly 6–7 percentage points at the revision in states that asked the
module in both 2022 and 2023, while nine unchanged core health questions
in the same respondents barely moved, and the new screen is consistent with capturing milder
cases (people screening positive are much less likely to also report
serious difficulty concentrating/remembering/deciding). **This is a
measurement break, not a 2023 surge in cognitive decline. Do not draw a
trend line, pool years, or compare prevalences across 2022→2023 without
an explicit break flag / era indicator.**

## Key numbers (age ≥45, yes/no valid, Taylor-linearized SEs)

Design: strata = year × file × `_STSTR`, PSU = `_PSU`, weights `_LLCPWT`
(main) / `_LCPWTV1–3` (split-sample version files, 2019–2023 included;
2024–2025 main-file only — see Limits). Full aggregates:
`results/aggregates.csv`, `results/results.json`,
`results/state_year_cells.csv`, `results/state_jumps_2022_2023.csv`.

| Contrast | Old wording | New wording | Change (pp) [95% CI] | Ratio [95% CI] |
|---|---|---|---|---|
| Adjacent balanced 2022→2023, 8 jurisdictions (CT, FL, IN, NV, OR, RI, VA, WI) | 11.00% (SE 0.34, n=37,662) | 17.67% (0.46, n=41,058) | **+6.68 (0.57) [5.55, 7.80]** | 1.61 [1.48, 1.74] |
| Pooled era 2019–22 vs 2023–24, 39 jurisdictions in both eras | 10.86% (0.13, n=267,524) | 16.65% (0.18, n=209,389) | **+5.79 (0.22) [5.35, 6.23]** | 1.53 [1.49, 1.58] |
| 2021→2023 balanced, 9 jurisdictions (replication contrast) | 13.34% | 17.58% | +4.24 (0.58) [3.10, 5.39] | 1.32 [1.22, 1.42] |

- **Placebo battery (difference-in-differences, common sample, within-year
  covariance):** nine unchanged core items — DECIDE, DEAF, BLIND,
  DIFFWALK, DIFFDRES, DIFFALON, fair/poor general health, depression ever,
  frequent mental distress. Adjacent 2022→2023 DiDs **+5.88 to +7.48pp**
  (all z ≥ 7.8; DECIDE +6.74 [5.70, 7.79], DECIDE itself 10.97%→10.90%).
  Era DiDs **+4.95 to +6.17pp** (all z ≥ 15.6; DECIDE +5.54 [5.10, 5.98]).
- **Dilution:** DECIDE-positive among SCD-positive fell era-pooled
  51.67% → 43.16%, **−8.51pp [−10.23, −6.80]**; discussed-with-provider
  among SCD-positive 45.77% → 43.94% (−1.83 [−3.52, −0.14], item also
  moved/reworded). Joint SCD+&DECIDE prevalence rose only +1.59pp and
  SCD+&discussed +2.38pp, vs +5.79pp for SCD alone — severity-anchored
  series are more stable but are different estimands, not "corrected SCD".
- **Subgroups (adjacent balanced):** 45–64 +7.06 (0.77), 65+ +6.19 (0.86);
  male +5.38 (0.78), female +7.78 (0.83). Not localized to one group.
- **States (adjacent balanced):** all 8 up, jumps +3.50 (WI) to +8.61
  (NV) pp, median ≈ +6.5. **No universal bridge factor**: a single
  multiplier/additive shift will misstate individual states/subgroups.
  Era ratio 1.53 / adjacent ratio 1.61 are sensitivity quantities only,
  not CDC-endorsed bridges; era-stratified reporting is preferred.
- **Same-wording adjacent pairs (balanced panels, supporting evidence):**
  2019→2020 −2.55 (0.54, 7 jurisd.), 2020→2021 +3.52 (0.56, 6),
  2021→2022 −1.58 (0.57, 4), 2023→2024 −1.67 (0.61, 10),
  2024→2025 +3.20 (0.78, 6, main-file only). Same-wording moves up to
  ~3.5pp occur in these small rotating panels (2020 COVID-era dip/rebound;
  2024→2025 unresolved, see Limits), so identification rests on the
  era + placebo + dilution pattern and the randomized prediction, not on
  the adjacent pair alone. The break pair (+6.68) is still about twice
  the largest same-wording move.
- **Validation:** 2023 version-inclusive level here 17.21% (0.24) over
  33 jurisdictions vs published 16.9% [16.5, 17.3] over 35 jurisdictions
  (Eugene et al. 2026; CDC's module listing assigns the module to 36
  jurisdictions — the mirror version files lack OH/OK/NY rows, hence 33
  here); worried|SCD+ 58.8% vs 59.3% published;
  discussed|SCD+ 42.5% vs 42.8%. The mirror version files used here lack
  OH/OK (V2) and NY (V3) rows that CDC's module listing assigns to those
  files, hence 33 vs 36 jurisdictions in CDC's listing — see Limits.
- Item nonresponse: don't-know 0.66% (2022) → 0.95% (2023) of asked;
  refused 0.45% → 0.22%. Denominator choice does not drive the break.

![Forest plot, Preliminary, not peer-reviewed: balanced-panel changes in BRFSS subjective cognitive decline prevalence (age 45+) in percentage points with 95% CIs. Same-wording pairs: 2019–2020 −2.55 [−3.61, −1.48]; 2020–2021 +3.52 [2.42, 4.63]; 2021–2022 −1.58 [−2.70, −0.46]; 2023–2024 −1.67 [−2.86, −0.48]; 2024–2025 +3.20 [1.67, 4.73] (do not trend). Rows crossing the 2023 wording break: 2022–2023 +6.68 [5.55, 7.80]; era 2019–22 vs 2023–24 +5.79 [5.35, 6.23]. Do not trend across the wording break.](figures/balanced_panel_changes.png)

*Figure:* balanced-panel changes with 95% CIs; labelled WORDING BREAK
rows cross the 2023 revision. Preliminary, not peer-reviewed; the
figure is never the only source of a number (see table above and
`results/fig1-data.csv`). Alt text also in `figures/fig1_alt-text.txt`.

## Words used

pp = percentage points. Balanced panel = the same jurisdictions in both
years. Era = old-wording years (2019–22) vs new-wording years (2023–24)
pooled. DECIDE = serious difficulty concentrating, remembering, or
making decisions (an unchanged core question). DiD =
difference-in-differences: the SCD change minus an unchanged question's
change in the same respondents. Dilution = screen-positive respondents
under the new wording are less likely to also report serious difficulty,
consistent with milder cases being captured. Taylor-linearized SE =
design-based standard error accounting for BRFSS strata/PSU/weights.
Estimand = the quantity being estimated (here, a within-jurisdiction-set
prevalence change, not a national trend).

**Core vs exploratory:** core = adjacent/era break, placebo DiDs,
dilution. Exploratory = subgroups, state jumps, same-wording pairs,
uptake census.

## Wording, verbatim

Old module (2015–2022; screener variable `CIMEMLOS`), introduction and Q1
(CDC Statistical Brief: Cognitive Decline Optional Module,
https://www.cdc.gov/healthy-aging-data/media/pdfs/2024/08/BRFSS-statistical-brief-cognitive-decline-5081.pdf;
2022 codebook USCODE22_LLCP, Module 13 Q1):

> "The next few questions ask about difficulties in thinking or
> remembering that can make a big difference in everyday activities. This
> does not refer to occasionally forgetting your keys or the name of
> someone you recently met, which is normal. This refers to confusion or
> memory loss that is happening more often or getting worse, such as
> forgetting how to do things you've always done or forgetting things
> that you would normally know. We want to know how these difficulties
> impact you."
>
> "During the past 12 months, have you experienced confusion or memory
> loss that is happening more often or is getting worse?"

Downstream (SCD+ only): frequency scales for giving up household
activities (`CDHOUSE`), needing assistance (`CDASSIST`), getting help
(`CDHELP`), interference with work/volunteer/social activities
(`CDSOCIAL`), and discussed with a health care professional (`CDDISCUS`,
last item).

New module (2023 onward; screener `CIMEMLO1`), introduction and Q1
(2023-onward module text,
https://www.alz.org/getmedia/4cfbf5b7-157c-4b5f-bfa5-012e1d3cbcd3/cognitive-decline-module-2023-onward.pdf;
2023 codebook USCODE23_LLCP, Module 13 Q1; state questionnaire example
https://dhhs.ne.gov/Documents/2023%20Nebraska%20BRFSS%20Questionnaire.pdf):

> "The next few questions ask about difficulties in thinking or memory
> that can make a big difference in everyday activities. We want to know
> how these difficulties have impacted you."
>
> "During the past 12 months, have you experienced difficulties with
> thinking or memory that are happening more often or are getting worse?"

Downstream (SCD+ only): new worry item (`CDWORRY`), discussed with a
health care provider (`CDDISCU1`, moved to third), yes/no interference
with day-to-day activities (`CDHOUS1`) and with work/volunteer
(`CDSOCIA1`). The revision is a bundle — shorter introduction, screener
rephrasing, downstream replacement/reorder — so the break cannot be
attributed to the screener phrase alone. Downstream functional items are
not comparable across the break at all; discussed-with-provider is only
approximately comparable (order/wording changed).

CDC's Healthy Aging module page still displays the pre-2023 wording
(https://www.cdc.gov/healthy-aging-data/brfss/cognitive-decline.html,
accessed 2026-12-30) — a live harmonization hazard for anyone copying
the question text from there.

## Harmonization rules

1. Break the series between 2022 and 2023; flag `CIMEMLOS` (≤2022) ≠
   `CIMEMLO1` (≥2023). Never pool/trend across without an era indicator.
2. Report era-stratified estimates. If a bridge is unavoidable, use the
   era ratio 1.53 [1.49, 1.58] (or adjacent 1.61 [1.48, 1.74]) as a
   sensitivity range with state/subgroup heterogeneity (+3.5…+8.6pp)
   stated; never apply one factor silently.
3. Always report the jurisdiction set per year (optional module rotates)
   and use balanced panels for change. Include version files with
   `_LCPWTV1/2/3` weights per CDC module-weight guidance
   (https://www.cdc.gov/brfss/annual_data/2023/pdf/Complex-Sampling-Weights-and-Preparing-Module-Data-for-Analysis-2023-508.pdf);
   where the main file already contains the module for a state, do not
   also add that state's version-file rows (duplicate respondents).
4. Denominator yes/no valid (don't-know 7 / refused 9 excluded), both eras.

## Prior art (who already documented what)

- **Randomized prediction:** Olivari et al. 2023, 2022 FallStyles split
  (n=3,526): age ≥45 SCD 9.3% old vs 17.6% revised phrasing (ratio 1.89,
  +8.3pp). https://pmc.ncbi.nlm.nih.gov/articles/PMC10738002/
  Realized here: ratio 1.53–1.61, +5.8–6.7pp — same direction, roughly
  three-quarters of the predicted pp jump (different mode/baseline).
- **2023 level published:** Eugene et al., J Public Health Manag Pract
  2026: 16.9% [16.5, 17.3], worried 59.3%, discussed 42.8%.
  https://pubmed.ncbi.nlm.nih.gov/41650298/
- **2023–24 level published:** Alzheimer's Association fact sheet
  (47 states): 16.6%.
  https://www.alz.org/getmedia/52202f53-fede-4f7d-86ec-27a60d037642/subjective-cognitive-decline-in-us.pdf
- **Revision rationale:** OMB documentation (removing "confusion",
  phrasing suggested by people living with early-stage dementia, new
  worry item): https://omb.report/icr/202301-0920-011/doc/original/133125201.docx
- **Rename noted in pooled work:** ML benchmark pooling 2015–2024 notes
  `CIMEMLOS`→`CIMEMLO1` and 16.9%/17.2% in 2023/24 without estimating
  the break/placebos: https://reader.openrxivlabs.org/content/10.64898/2026.08.18.26360709v1
- Not found (search 2026-12-30): a within-state adjacent-year break
  estimate with design SEs, multi-placebo DiD battery, and
  conditional-severity dilution quantification for the 2023 revision.
  That package is this record's contribution.

## Uptake census (convenience sample, stated limits)

Question: are analysts already pooling across 2022–2023 without a break
note? Convenience sample from Europe PMC / web search 2026-12-30 for
BRFSS SCD papers whose accessible abstract/methods span the break
(not a systematic census; full-text absence of a note verified only where
stated):

| Paper | Years pooled | Break note found? |
|---|---|---|
| Lam-Hine et al., Alzheimer's & Dementia 2025 (Multiracial prevalence) https://pmc.ncbi.nlm.nih.gov/articles/PMC12726654/ | 2019–2023 | None in abstract (full text not fully accessible) |
| Loneliness & cognitive decline, PLOS ONE 2026 https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0339554 | 2016–2023 | None in full HTML; old wording quoted only |
| ML benchmark (medRxiv 2026) https://reader.openrxivlabs.org/content/10.64898/2026.08.18.26360709v1 | 2015–2024 | Rename + year levels noted; no break estimate; chronological split partly separates eras |
| Cancer survivors SCD, J Neurol Sci 2026 (doi:10.1016/j.jns.2026.126073) | 2017–2024 | None in abstract |
| Pain/mental health in cancer history, PMC 2026 https://pmc.ncbi.nlm.nih.gov/articles/PMC13826791/ | 2022–2024 | None in accessible text; new wording quoted |

Cross-break pooling without a visible break note is already happening;
that is the practical reason this record exists.

## Methods in brief

Public BRFSS files 2019–2025 (provenance: `DATA_PROVENANCE.md`,
hashes in `results/provenance.json`). Main files via a checksum-manifest
parquet mirror of the CDC XPTs; 2019–2023 split-sample version files
(`LLCP{yy}V1/V2/V3.XPT`) via a university mirror of the CDC annual-data
tree, because CDC direct downloads returned HTTP 403 from the analysis
VM. Harmonization in code: a jurisdiction counts as fielding the module in
a year at ≥200 valid SCD responses; where the main file already
contains the module for a state (>200 asked in the main file), that
state's version-file rows are dropped to avoid duplicate respondents.
Era pooling divides each respondent's weight by the number of years
their jurisdiction contributes within the era — a jurisdiction-average
estimand, not a population-year average. An independent fresh-download
rerun (2026-12-30) reproduced every point estimate exactly and caught
a float32 `_PSU` cast that had distorted the originally packaged SEs;
the code now keeps `_PSU`/`_STSTR` at float64 and all SEs/CIs in this
record are the corrected values (headline conclusions unchanged). Singleton strata
contribute zero to Taylor variance (counts in `results.json`).

## Limits

- Mirror version files are incomplete for 2023: OH/OK (assigned by CDC
  to LLCP23V2) and NY (LLCP23V3) rows are absent, so 2023 covers 33
  jurisdictions vs CDC's 36. Levels validate within 0.31pp of published,
  and the headline contrast is within-state, but a rerun from canonical
  CDC files (including OH/OK/NY and 2024–2025 version files) is owed
  before any "Settled" label.
- 2024–2025 are main-file only. The 2024→2025 balanced jump (+3.20pp, SE 0.78) is unexplained here — 2025 collection started late
  after delayed OMB approval (CDC Comparability document,
  https://www.cdc.gov/brfss/annual_data/2025/pdf/Compare_2025-508.pdf) —
  and should not be trended either without further checking. It does not
  affect the 2022→2023 identification, which rests on era/placebo/dilution
  plus the randomized prediction.
- Optional-module state rotation: year levels are composition-varying
  and must never be quoted as a trend; only balanced/era contrasts above
  are estimands.
- SCD is self-report, not a diagnosis; BRFSS excludes institutionalized
  adults and people unable to respond.

## Reproduce

```bash
bash reproduce.sh
```

Downloads the 22 public files (~1.6 GB; main files from a parquet
mirror, version files from a university mirror — canonical CDC URLs in
`DATA_PROVENANCE.md`), verifies SHA-256 against
`results/provenance.json`, installs pinned `requirements.txt` into a
temporary scratch directory outside the package tree (raw microdata
deleted on exit), reruns `code/analysis.py` into `results/`, and
regenerates the figure. Prints `REPRODUCE_STATUS=FULL` on success
(observed 2026-12-30). Expected runtime roughly 10–30 minutes.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), including data download, analysis code, and drafting. Independent
rerun, claims/novelty audit, accessibility audit, falsification, and
adversarial scoring (20/30, Preliminary-conditional) were done before
publication; a canonical CDC-file rerun is still owed before any
Settled label. Responsibility for the work is Tanmay Patil's.

## License

Code: MIT (`LICENSE-MIT`). Text, figure, and aggregate results:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). BRFSS data: public-use, CDC.

## How to cite

Patil, T. (2026). BRFSS subjective cognitive decline: do not trend across
the 2023 wording break (`brfss-scd-wording-break/`). Preliminary
research record, Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records/tree/main/brfss-scd-wording-break
(cite the version and commit you read; no DOI). Status: Preliminary,
not peer reviewed.
