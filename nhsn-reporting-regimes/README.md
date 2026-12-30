# NHSN per-100,000 admission rates are not comparable across the 2024 reporting regimes: quantifying a CDC-flagged caveat

[Back to Biology Research Records](../README.md)

New here? Start with the plain-language summary, then read the caveats before quoting any number.

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical or public-health guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. No first/discovery/priority claim. Status does not transfer through citation, grouping, or linking.

## Contents

- [Plain-language summary](#plain-language-summary)
- [Claim](#claim)
- [Results](#results)
- [Estimands and methods](#estimands-and-methods)
- [Limitations](#limitations-inseparable-from-the-claims-above)
- [Prior work](#prior-work--sources)
- [Pending gates](#pending-gates)
- [Reproduction](#reproduction)
- [How to cite](#how-to-cite)
- [Data provenance and redistribution](#data-provenance-and-redistribution)
- [AI-use disclosure](#ai-use-disclosure)
- [License](#license)
- [Repository layout](#repository-layout)
- [Appendix: who kept reporting?](appendix-who-kept-reporting/README.md)

## Plain-language summary

CDC's headline NHSN respiratory hospitalization rate divides admissions **reported by whichever hospitals reported that week** by the **entire jurisdiction population** (Census 2023), per 100,000. The denominator is not adjusted for how many hospitals reported. So when reporting collapsed during the voluntary period (1 May–31 Oct 2024), the headline rate mechanically collapsed with it, and when the CMS mandate resumed (1 Nov 2024) it mechanically jumped — regardless of what admissions per reporting hospital did.

**This quantifies a caveat CDC itself flags; it is not a discovery and not a claim that CDC hid anything.** CDC marks weeks with <80% of hospitals reporting and warns voluntary-period data "might not be complete or representative of all hospitals." What this record adds is the size of the mechanical component, measured three ways, so a reader comparing rates across the regime boundary can see how much of the change is reporting arithmetic rather than admissions. Any "rescaled" rate below is a sensitivity scenario (it assumes non-reporting hospitals resemble reporting ones, per hospital); it can over- or under-correct and bounds nothing — it is **not a corrected truth**.

Headline numbers (USA, COVID-19; weeks assigned to regimes by week-ending date):

- Voluntary period (26 weeks ending 2024-05-04 to 2024-10-26): median **34.3%** of hospitals reporting ("% hospitals reporting" = % of hospitals that have reported to NHSN Hospital Respiratory Data since November 2024, ≈5,758 nationally, reporting complete data that week — a hospital-count share, not population or bed coverage), vs 92.8% in the earlier mandated period and 90.7% after the mandate resumed. Dividing the headline rate by the reporting share (the rescale) raises it by a median of **+191.6%** in the voluntary period, vs +7.7% / +10.2% in the mandated periods.
- At the November 2024 mandate boundary (4-week medians either side), the headline COVID-19 rate went **0.77 → 2.35 per 100,000 (×3.1)** while admissions per reporting hospital **fell, 1.64 → 1.48**. The rescaled rate moved with admissions per hospital (2.79 → 2.53), not with the headline. Window sensitivity: dropping the transition week, the per-100k jump is ×2.5 rather than ×3.1 (8-vs-8-week windows ×1.7), and admissions per reporting hospital is window-dependent (it rises in 1–2-week windows amid a declining COVID wave and October disruption) — headline the divergence and its window, not a bare ×3.1. The May 2024 boundary is part-mechanical, part-seasonal (the rescaled rate also fell), so it is not symmetric evidence.

**Words used below.** *NHSN*: CDC's National Healthcare Safety Network. *Jurisdiction*: state/territory/national reporting area. *Voluntary vs mandated*: whether hospitals were required to report that week (COVID-19 mandated from 2020-09-02, influenza from Feb 2022, RSV voluntary until 2024-11-01; all voluntary 1 May–31 Oct 2024, CMS mandate resumed 1 Nov 2024). *Reporting share*: % hospitals reporting, defined above. *Rescale/uplift*: headline rate divided by reporting share; uplift is the % increase that division produces (medians are over weeks). *Sensitivity scenario*: an illustrative what-if calculation, not an estimate or bound.

## Claim

> CDC's headline NHSN per-100,000 respiratory admission rate divides admissions reported by reporting hospitals only by the full jurisdiction population, so it mechanically collapses and jumps across the 2024 reporting regimes: USA COVID-19 voluntary-period median reporting was 34.3% of hospitals (median rescale uplift +191.6%, a sensitivity scenario) vs 92.8%/90.7% mandated, and at the Nov 2024 mandate boundary (4-week medians) the headline went 0.77 → 2.35 per 100,000 while admissions per reporting hospital fell 1.64 → 1.48. This quantifies a caveat CDC itself flags; it is not a discovery. Preliminary, AI-assisted, not peer-reviewed.

**Do not quote this record as** showing true incidence/prevalence, a corrected rate (the rescale is a scenario), a CDC error/concealment/discovery, or a real November 2024 surge.

## Results

### Reporting share and rescale uplift by regime (USA)

| Pathogen | Regime (by week-ending date) | Weeks | Median % hospitals reporting (min–max) | Median hospitals reporting | Median rescale uplift |
|---|---|---:|---:|---:|---:|
| COVID-19 | Mandated, ending ≤2024-04-27 | 195 | 92.8% (76.8–94.2) | 5,346 | +7.7% |
| COVID-19 | **Voluntary, 2024-05-04–2024-10-26** | 26 | **34.3% (17.0–90.3)** | 1,975 | **+191.6%** |
| COVID-19 | Mandated, ending ≥2024-11-02 | 112 | 90.7% (63.7–94.1) | 5,224 | +10.2% |
| Influenza | Voluntary, 2024-05-04–2024-10-26 | 26 | 34.1% (17.0–90.3) | 1,964 | +193.3% |
| RSV | Voluntary May–Sep 2024 (22 wks) | 22 | 5.7% | ~326 | — (headline rate ≈0.00 at 2dp) |

Notes on the table: the voluntary maximum (90.3%) is the first week (ending 2024-05-04), which straddles the 1 May boundary; excluding it, the voluntary median is 33.9% and median uplift +195.3%. The mandated-post minimum (63.7%) is likewise the straddling week ending 2024-11-02. RSV was voluntary throughout until 1 Nov 2024 (there was no earlier RSV mandate), and RSV reporting ramped up during October 2024 (42.1% by week ending 2024-10-26) as hospitals onboarded. Influenza reporting in the pre-2024 mandated period includes a 2020 collection ramp (median 90.8%, min 0.1%), so COVID-19 is the clean headline pathogen. Full per-pathogen table: `results/regime_summary.csv`.

### Boundary discontinuities (4-week medians either side, USA)

| Boundary | Pathogen | % reporting | Headline per-100k | Admissions / reporting hospital | Rescaled per-100k |
|---|---|---:|---:|---:|---:|
| 1 May 2024 (mandate ends), before | COVID-19 | 93.1 | 2.03 | 1.28 | 2.18 |
| 1 May 2024, after | COVID-19 | 43.0 | 0.70 (−66%) | 0.94 | 1.60 |
| **1 Nov 2024 (mandate resumes), before** | **COVID-19** | **32.0** | **0.77** | **1.64** | **2.79** |
| **1 Nov 2024, after** | **COVID-19** | **92.1** | **2.35 (×3.1)** | **1.48 (falls)** | **2.53** |
| 1 Nov 2024, before → after | Influenza | 31.9 → 92.1 | 0.13 → 0.71 (×5.6) | 0.30 → 0.45 | 0.51 → 0.76 |
| 1 Nov 2024, before → after | RSV | 24.8 → 92.1 | 0.07 → 0.90 (×12.8) | 0.16 → 0.57 | 0.28 → 0.97 |

RSV weekly values at the boundary: headline rate 0.14 (week ending 2024-10-26, 42.1% reporting) → 0.29 (2024-11-02, 63.7%) → 0.77 (2024-11-09, 92.5%). Influenza and RSV admissions per hospital were also rising seasonally in November, so their headline jumps mix seasonality with reporting arithmetic; COVID-19 is the case where the two move in opposite directions. Full windows: `results/boundary_windows.csv`.

![Two-panel line chart, weeks ending January 2024 to March 2025, USA. Top panel: percent of hospitals reporting COVID-19 admissions, near 93% until May 2024, dropping to roughly 32–43% during the voluntary period, then jumping back above 90% in November 2024. Bottom panel: headline COVID-19 admissions per 100,000 (blue) falls when reporting falls and triples at the November mandate boundary, while the rescaled rate (grey, headline divided by reporting share) shows no such collapse or jump and instead tracks admissions per reporting hospital.](figures/fig1-reporting-and-rate.svg)

### Supporting checks

- **Denominator really is the full population.** Admissions ÷ headline rate × 100,000 implies a population of ~337.5M (median over 301 weeks with rate ≥1; range 335.9–339.0M, consistent with 2-decimal rate rounding) in mandated and voluntary weeks alike. If the denominator were scaled by reporting share, the implied population would have collapsed to ~1/3 in the voluntary period. It does not.
- **"% reporting" denominator** is hospitals that have ever reported since NHSN Hospital Respiratory Data implementation in November 2024 (CDC definition), an implied roster of ~5,758 for the USA (constant across all 333 weeks) — not all US hospitals and not a contemporaneous eligible-hospital count.
- **Week-to-week elasticity** in the voluntary period: slope of Δlog(headline rate) on Δlog(% reporting) is 0.68 for COVID-19 (r=0.73, 25 week-pairs) and 0.68 for influenza (r=0.64) — headline moves track reporting moves week to week, not only at the boundaries. (In mandated periods reporting barely moves, so this slope is unstable there and is not headlined.)
- **State-level exposure (2026 file):** in `vdzy-6i9v` (weeks ending 2026-04-18–2026-12-19), of 1,848 non-USA jurisdiction-weeks with a reported % reporting, the median is 79.8%, **50.5% are below CDC's 80% flag threshold** and 5.1% below 50%. (168 further jurisdiction-weeks — the first three weeks for every jurisdiction — carry no % reporting at all and are excluded from those shares.)
- **Two official files, two vintages.** Over the 33 USA weeks where both files carry % reporting (2026-05-09–2026-12-19), median % reporting is 79.6% in `vdzy-6i9v` vs 88.4% in `ua7e-t2fy`, with the same implied roster (~5,758) in both. `vdzy-6i9v` states it is not revised or backfilled; `ua7e-t2fy` is revised as late reports arrive. The gap is reporting vintage (hospitals counted by publication cutoff), not a different denominator definition — do not mix the two % series.


### Appendix: who kept reporting (selection audit)

[Appendix](appendix-who-kept-reporting/README.md) — Preliminary appendix, 2026-12-30. 2024 voluntary-period retention varied 0.00-0.97 across 52 jurisdictions (median 0.36, IQR 0.24-0.54; era-median count ratio, aggregates cannot show individual hospitals persisted) while reporter size barely changed (beds/reporting hospital +3.8%; median jurisdiction ratio 0.99). Applying the host record's single national rescale factor to an individual jurisdiction's series would misstate it in opposite directions at the extremes; rescale is a scenario, not a corrected rate; no corrected rate estimated; reporting regime is not disease burden. Mandated-era placebo steps <=0.62%. Status does not transfer between appendix and host.

## Estimands and methods

- **Headline rate:** CDC's published `totalConf{pathogen}NewAdmPer100k` = new laboratory-confirmed admissions reported to NHSN for the Sunday–Saturday week, divided by total jurisdiction population (Census 2023), per 100,000. Numerator: reporting acute-care/critical-access hospitals only (psychiatric/rehabilitation/religious non-medical excluded). Denominator: full population, unscaled by reporting.
- **% reporting:** CDC's `totalConf{pathogen}NewAdmPercHospRep` = hospitals reporting complete admissions for the week ÷ hospitals that have ever reported since November 2024 implementation.
- **Rescaled rate / uplift:** headline ÷ (% reporting/100); uplift = rescaled/headline − 1. Sensitivity scenario only; it bounds nothing.
- **Admissions per reporting hospital:** reported admissions ÷ hospitals reporting; unadjusted for hospital size mix, which changes across regimes.
- **Data:** CDC Socrata `ua7e-t2fy` (USA rows, 333 weeks ending 2020-08-08–2026-12-19) and `vdzy-6i9v` (all jurisdictions, weeks ending 2026-04-18–2026-12-19), downloaded fresh 2026-12-30. Analysis window frozen at week ending 2026-12-19 so later weeks do not drift the medians; CDC backfill can still revise values slightly (assert tolerances in code allow for this). Aggregates only in `results/`; no raw bulk data redistributed.

## Limitations (inseparable from the claims above)

1. **CDC already flags this.** <80% reporting is marked on CDC displays, voluntary-period incompleteness is warned about in the dataset description, and the rate formula is published. The contribution here is quantification (regime medians, boundary decomposition, elasticity, state-week exposure, two-file vintage gap), not discovery of the caveat. Do not cite this record as showing CDC concealed or misstated the method.
2. **The rescale is not a corrected rate.** It assumes non-reporting hospitals have the same admissions per hospital as reporting ones. Voluntary reporters plausibly differ (size, region, system), and % reporting counts hospitals, not beds or catchment population — a large hospital and a critical-access hospital weight equally. True voluntary-period rates could be above or below the rescaled scenario.
3. **Boundary windows are 4-week medians** and include one straddling week on each side (weeks ending 2024-05-04 and 2024-11-02, still partly under the old regime: 90.3% and 63.7% reporting). Excluding straddle weeks strengthens, not weakens, the contrast. Seasonal trends confound the influenza/RSV November jumps; the COVID-19 sign reversal (headline up ×3.1, per-hospital down) is the cleanest evidence.
4. **Admissions per reporting hospital** is unadjusted for the changing size mix of reporters.
5. Rates are published rounded to 2 decimals; small RSV/influenza voluntary-period rates (≈0.00) cannot be rescaled meaningfully at that precision.
6. **Panel and completeness drift:** reporting ramped over ~4 weeks around the mandate (with an Oct 12, 2024 panel discontinuity as the RSV panel merged), so the boundary is not a clean 1 Nov step; mandated completeness also decays over time (≈93.7% in 2025Q1 to ≈87.3% in 2026Q4), so mandated years should not be pooled as one regime without noting drift. RSV's November rise is partly real seasonal onset (admissions per hospital 0.16 → 0.57), and 2-decimal rounding cannot support voluntary-period RSV ratios.
7. Descriptive audit only: no causal claim about the mandate's effect on true admissions, and no clinical or policy recommendation.

## Prior work / sources

- CDC data notes (rate formula, % reporting definition, <80% flag): https://www.cdc.gov/respiratory-viruses/data/illness-severity.html
- Dataset `ua7e-t2fy` (regime dates, voluntary-period warning): https://data.cdc.gov/resource/ua7e-t2fy.json — metadata: https://data.cdc.gov/api/views/ua7e-t2fy
- Dataset `vdzy-6i9v` (admission levels/rates; not revised/backfilled): https://data.cdc.gov/resource/vdzy-6i9v.json — metadata: https://data.cdc.gov/api/views/vdzy-6i9v
- CMS Condition of Participation reporting requirement (mandate from 2024-11-01), linked from the `ua7e-t2fy` description.
- CMU Delphi Epidata NHSN documentation (regime caveat; RSV undercount "perhaps 100×" pre-Nov-2024 — RSV here is illustration, credited to Delphi): https://cmu-delphi.github.io/delphi-epidata/api/covidcast-signals/nhsn.html
- California influenza surveillance comparison, AJE Advances 2026 (already upscales voluntary-period NHSN by historical burden share — methodologically superior to the equal-per-hospital scenario here): https://pmc.ncbi.nlm.nih.gov/articles/PMC13727093/
- FluSight forecast-hub documentation (already gates/cautions NHSN by reporting %): https://raw.githubusercontent.com/cdcepi/FluSight-forecast-hub/04e5f5230014b5092ea065df234a8250c82bcc96/target-data/README.md
- A public Kaggle notebook already counted national weeks below the 80% flag; that counting angle is not novel.

Contribution is quantification and consolidation of a documented caveat, not discovery of the caveat. Search-bounded residue (searches December 30, 2026): a single reproducible national decomposition — regime medians with rescale scenario, both 2024 boundary windows, voluntary-period elasticity ≈0.68, and the first-published-vs-final vintage gap — in one record.

## Pending gates

Preliminary until a logged promotion. Done for this release: independent fresh-download rerun, claims/novelty audit, accessibility checklist, attacker falsification pass (headline survived; vintage, window-sensitivity, and scenario-language fixes applied). Still owed before Settled: state exposure recomputed from the final all-jurisdiction file, elasticity uncertainty intervals or removal, a burden-share upscaling sensitivity alongside the equal-per-hospital scenario, and external review.

## Reproduction

```bash
bash reproduce.sh
```

Stdlib-only Python; downloads both CDC datasets fresh, asserts the headline numbers (voluntary median 34.3% reporting, +191.6% median uplift, November boundary 0.77 → 2.35 per-100k with admissions per hospital falling), rewrites `results/summary.json`, `results/regime_summary.csv`, `results/boundary_windows.csv`, and the figure. Prints `HEADLINE_ASSERTS=PASS` and `REPRODUCE_STATUS=FULL` on success.

## How to cite

Cite as a Preliminary, AI-assisted research record: Tanmay Patil, "NHSN per-100,000 admission rates are not comparable across the 2024 reporting regimes," Biology Research Records, December 30, 2026, with the repository URL and commit. No DOI is assigned to this record. Cite CDC NHSN for the source data.

## Data provenance and redistribution

Source: CDC NHSN Hospital Respiratory Data via Socrata `ua7e-t2fy` and `vdzy-6i9v`, downloaded fresh December 30, 2026; analysis window frozen at week ending 2026-12-19. Aggregates only in `results/`; no raw bulk data redistributed. Source data remain under CDC terms and are not relicensed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil), including literature search, analysis code, and drafting. Numbers were computed from the public files above and are asserted by `reproduce.sh`. This record is Preliminary and not peer-reviewed.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes/figures/derived aggregates CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under CDC terms and are not relicensed here.

## Repository layout

- `README.md` — this record. `CHANGELOG.md` — status and checks log.
- `code/01_primary_analysis.py` — stdlib analysis; `reproduce.sh` — one-command rerun; `requirements.txt` — stdlib only.
- `results/summary.json`, `results/regime_summary.csv`, `results/boundary_windows.csv` — aggregate results.
- `figures/fig1-reporting-and-rate.svg` — figure. `data/README.txt` — provenance pointer; no raw data shipped.
