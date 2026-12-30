# Appendix: who kept reporting? 2024 NHSN voluntary-period retention varied by jurisdiction; reporter size barely changed

[Back to host record](../README.md) · Appendix to `nhsn-reporting-regimes`

New here? Start with the plain-language summary, then read the caveats before quoting any number.
(per-100,000 denominator, voluntary median reporting 34.3%, rescale
+191.6% as a sensitivity scenario — **not repeated or re-claimed here**).

**Status: Preliminary** — appendix / working analysis, 2026-12-30; the host record is also Preliminary. Neither is Settled, and status does not transfer through citation, grouping, or linking. Not
peer-reviewed. Not clinical or public-health guidance. Reporting regime
≠ disease burden: every number below describes *who reported*, not how
much illness there was. **No corrected rate is estimated; the host
record's rescale remains a scenario, not a corrected rate.**

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility is Tanmay Patil's. CDC disclosed the voluntary
reporting drop and warns voluntary data "might not be complete or
representative of all hospitals"; that caveat is credited first and
travels with every number below.

## Plain-language summary

In 2024, US hospitals were temporarily not required to report respiratory
data to CDC's NHSN system (May–October), then reporting was required again.
This appendix asks a simple question about that voluntary period: *which*
hospitals kept reporting? The answer: it depended heavily on where the
hospital was, and barely at all on how big it was. In a typical jurisdiction
only about a third as many hospitals reported during the voluntary period as
before it (median retention 0.36), but that ranged from none at all in
Minnesota (0.00) to almost all in Washington (0.97). Meanwhile the average
size of a reporting hospital hardly changed (inpatient beds per reporting
hospital +3.8%). So applying a single nationwide adjustment factor to an individual
jurisdiction's series would misstate it in opposite directions at the
extremes: near-meaningless where almost nobody reported, and
near-unnecessary where almost everybody did. This is about *reporting*, not about how much illness there was, and
no corrected admission rate is estimated here.

**Words used below.** *NHSN*: CDC's National Healthcare Safety Network.
*Jurisdiction*: a state, territory, or national reporting area.
*Retention*: ratio of era-median reporting-hospital counts
(voluntary ÷ Jan–Apr 2024 mandated; 1.00 = no drop). Retention here
is that ratio of era-median counts; public aggregates cannot show
whether the same individual hospitals persisted.
*Rescale*: the host record's what-if adjustment dividing a headline rate by
the reporting share — a sensitivity scenario, not a corrected rate.
*Placebo step*: the same before/after comparison at the same calendar dates
in years when reporting stayed mandatory, where no jump is expected.

| Retention extreme (52 jurisdictions) | Jurisdictions |
|---|---|
| Lowest | MN 0.00, MA 0.01, NC 0.02, NV 0.06, TX 0.08 (15 of 52 below 0.25) |
| Median | 0.36 (IQR 0.24–0.54) |
| Highest | WA 0.97, NJ 0.95, CT 0.91, WV 0.86, WY 0.81, DC 0.78 (6 of 52 above 0.75) |

Full per-jurisdiction table: `results/state_retention.csv`.

## Why this appendix exists

The host record shows the headline per-100k rate mechanically tracks
reporting share. Its rescale scenario implicitly assumes hospitals that
kept reporting resemble those that stopped. This appendix tests that
assumption on the same public aggregates — and finds it fails across
jurisdictions while holding, approximately, for hospital size.

## What was counted

CDC NHSN weekly aggregates (`ua7e-t2fy`, fresh pull 2026-12-30, SHA-256
in `results/summary.json`): hospitals reporting inpatient beds (and
COVID/flu/RSV admissions, capacity), beds per reporting hospital, and
jurisdiction retention = voluntary-era median reporting hospitals ÷
Jan–Apr 2024 mandated-era median. Clean era windows by week-ending date
(pre 2024-01-06–04-27, 17 wks; voluntary 2024-05-11–10-26, 25 wks;
post 2024-11-09–2025-02-22, 16 wks; straddle weeks excluded). Census of
reporting aggregates; no sampling SE. Aggregates only.

## Findings (qualifiers inseparable)

1. **Retention varied enormously by jurisdiction.** Median retention
   0.36 (IQR 0.24–0.54; 52 jurisdictions with ≥5 pre-period reporters;
   USA and the 10 HHS regions excluded as aggregates, and AS/GU/MP/VI
   excluded with <5 pre-period reporters); 15 jurisdictions retained <25% (MN 0.00, MA 0.01,
   NC 0.02, NV 0.06, TX 0.08) and 6 retained >75% (WA 0.97, NJ 0.95,
   CT 0.91, WV 0.86, WY 0.81, DC 0.78). Median rebound on re-mandate
   2.82× (n=51 jurisdictions with voluntary median >0; MN excluded,
   voluntary median 0). Applying the host record's single national
   rescale factor to an individual jurisdiction's series would
   misstate it in opposite directions at the extremes
   (near-meaningless where retention ≈0, near-unnecessary where
   ≈1); this appendix estimates no corrected rate, national or
   jurisdiction-level. Aggregates cannot separate
   state policy from health-system/reporting-pipeline causes; no
   state-policy causal claim is made.
2. **Size selection is ≈null (informative null).** Inpatient beds per
   reporting hospital 128.4 → 133.3 (+3.8% nationally, pre→voluntary);
   median jurisdiction ratio 0.99 (IQR 0.81–1.09, n=51 with voluntary
   reporters; 45% >1). Bed-count retention (38.8%) ≈ hospital-count
   retention (37.2%). Beds/hospital is an ecological size proxy;
   within-jurisdiction size/type selection is not identifiable from
   public aggregates. Post-mandate beds/hospital (140.1) is **not**
   size-comparable (Oct–Nov 2024 form/panel change; pediatric bed
   share 5.4%→10.8%).
3. **Falsification context (host record's cliff, not re-claimed).**
   The drop was form-wide, and placebos are flat. Hospitals
   reporting beds 5,386 → 2,006 (−62.8%) → 5,323 (+165.3%); COVID
   reporters −63.8%/+175.7%, flu −63.9%/+176.6%, beds-occupied
   reporters −62.7%/+164.9% (RSV excepted by design: voluntary until
   Nov 2024, 464 → 327 → 5,377). Mandated-era placebo steps at the
   same calendar dates are ≤0.62% in magnitude (May/Nov 2023, May/Nov
   2025; 4-week medians) vs −59.3%/+177.2% at the real 2024
   boundaries. Within-reporter % beds occupied barely moves
   (76.7% → 74.1% → 74.9% era medians, season-confounded Jan–Apr vs
   May–Oct): rates inside the reporting panel do not cliff; totals
   and per-population rates do. This
   paragraph is falsification/context for findings 1–2, not a second
   cliff headline — the cliff itself is the host record's.

## Claim

> Appendix to `nhsn-reporting-regimes`: in CDC NHSN weekly aggregates,
> 2024 voluntary-period reporting retention varied from 0.00 to 0.97
> across 52 jurisdictions (median 0.36, IQR 0.24–0.54) while reporter
> size barely changed (beds/reporting hospital +3.8%; median
> jurisdiction ratio 0.99) — retention varied enormously by
> jurisdiction while the national reporter-size proxy barely changed,
> so applying the host record's single national rescale factor to an
> individual jurisdiction's series would misstate it in opposite
> directions at the extremes. Mandated-era
> placebo steps ≤0.62%. Preliminary, AI-assisted, not peer-reviewed;
> reporting regime ≠ disease burden; rescale is a scenario, not a
> corrected rate; no corrected rate is estimated here.

**Do not quote as:** hospitalizations collapsing/rebounding in 2024,
hospitals hiding data (voluntary was policy), a state-policy effect,
true admissions, or a corrected rate.

## Key numbers

| Series (USA, era medians) | Mandated Jan–Apr 2024 | Voluntary May–Oct 2024 | Re-mandated Nov 2024–Feb 2025 | Change pre→vol | Change vol→post |
|---|---:|---:|---:|---:|---:|
| Hospitals reporting beds | 5,386 | 2,006 | 5,323 | −62.8% | +165.3% |
| Hospitals reporting COVID admissions | 5,387 | 1,950 | 5,377 | −63.8% | +175.7% |
| Hospitals reporting flu admissions | 5,387 | 1,944 | 5,377 | −63.9% | +176.6% |
| Inpatient beds / reporting hospital | 128.4 | 133.3 | 140.1* | +3.8% | +5.1%* |
| % inpatient beds occupied | 76.7 | 74.1 | 74.9 | −2.6pp | +0.9pp |

*Not size-comparable across the Oct–Nov 2024 form/panel change.
Jurisdiction retention: median 0.36, IQR 0.24–0.54, range 0.00 (MN)–0.97
(WA), 15/52 <0.25, 6/52 >0.75 (`results/state_retention.csv`).
Placebos: −0.12%, +0.01%, −0.62%, −0.32% vs real −59.3%/+177.2%
(`results/placebo_steps.csv`). Size: `results/selection_summary.csv`.

## Figure

![Two-panel line chart, USA weeks ending Jan 2024–Mar 2025. Top: hospitals reporting inpatient beds near 5,400 until May 2024, falling to about 2,000 during the shaded voluntary period (one-week dip to 971 in mid-October 2024), returning above 5,200 in November. Bottom: inpatient beds per reporting hospital roughly flat at 128–133 through the voluntary period, stepping to about 140 after the October–November form change — reporter size barely changes while reporter count collapses.](figures/fig1-cliff-selection.svg)

*Figure A1. Reporter count (host record's cliff, shown for context)
vs reporter size (this appendix). Denominator: reporting hospitals (USA). The same data as a table: `results/fig1-data.csv` (weekly counts), `results/key_table.csv` (era medians).*

## Overlap with host record (what is / is not new)

Already in host (not re-claimed): per-100k full-population denominator;
34.3% voluntary median reporting; +191.6% rescale scenario; both
boundary per-100k vs per-hospital divergences; pathogen regimes incl.
RSV 5.7%; elasticity 0.68; 2026 state-week <80% exposure; two-file
vintage gap. New here: 2024 jurisdiction retention distribution;
size-selection ≈null; mandated-era placebo steps; form-wide capacity
series; within-panel occupancy stability. Pathogen divergence was
excluded from novelty (already published).

## Prior work / sources

- CDC dataset `ua7e-t2fy` (regime dates, voluntary warning):
  https://data.cdc.gov/Public-Health-Surveillance/Weekly-Hospital-Respiratory-Data-HRD-Metrics-by-Ju/ua7e-t2fy
- CDC rate/reporting definitions: https://www.cdc.gov/respiratory-viruses/data/illness-severity.html
- CMU Delphi NHSN docs (regime caveat; RSV undercount):
  https://cmu-delphi.github.io/delphi-epidata/api/covidcast-signals/nhsn.html
- California AJE Advances 2026 (burden-share upscaling of voluntary
  period — superior to equal-per-hospital scenario):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13727093/
- Frutos et al., Am J Public Health 2026;116(2):251–255,
  doi:10.2105/AJPH.2025.308282 (Sep 2021–Apr 2024; the ~77% voluntary
  figure is the pre-Feb-2022 era, not May–Oct 2024):
  https://pubmed.ncbi.nlm.nih.gov/41343734/
- Host record `nhsn-reporting-regimes` (this repo).

Search-bounded residue (2026-12-30): no source found publishing the
2024 jurisdiction retention distribution or the size-selection null;
the reporting drop itself and its representativeness warning are
CDC-disclosed and credited above.

## Limits

- Quantifies selection/heterogeneity only; CDC disclosed the drop.
- Aggregates only: individual-hospital dropout (size/type within
  jurisdiction) unidentifiable; beds/hospital is ecological.
- Retention denominators are Jan–Apr 2024 medians, not a hospital
  roster; jurisdictions with <5 pre-period reporters excluded (n=52).
- Oct 12, 2024 one-week dip (971 reporters) retained; era medians robust.
- Admissions-per-hospital era medians are season-confounded; not claimed.

## Gates

Preliminary appendix. Independent fresh-download rerun MATCH exact
(headline asserts PASS, REPRODUCE_STATUS=FULL); claims/novelty audit
applied (AJPH citation verified and era-scoped); accessibility audit
applied; attacker rescore 20/30 as appendix only (standalone killed
for duplication vs host). No status change for host; status does not
transfer between appendix and host.

## Reproduce

```bash
bash reproduce.sh
```

Stdlib-only Python; downloads public CDC data fresh, asserts headline
numbers (retention median/range/counts, size null, placebos), rewrites
`results/` aggregates and figure, prints `HEADLINE_ASSERTS=PASS` and
`REPRODUCE_STATUS=FULL`. Runtime <2 min (network-bound).

## Data provenance

Source: CDC NHSN Hospital Respiratory Data (`ua7e-t2fy`); use does
not imply CDC endorsement. Fresh pull 2026-12-30; SHA-256 and row count in
`results/summary.json`. Aggregates only; no raw bulk data redistributed.
CDC backfill may revise values slightly (assert tolerances allow).

## AI-use disclosure / License / Cite

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil, 2026-12-30); Preliminary, not peer-reviewed; responsibility is
Tanmay Patil's. Code MIT (`LICENSE-MIT`); notes/figures/derived
aggregates CC BY 4.0 (`LICENSE-CC-BY-4.0`); source data under CDC terms.
Cite as appendix to Patil (2026), `nhsn-reporting-regimes`, Biology
Research Records (Preliminary), with repository URL and commit.
Citation metadata is inherited from the host record / repository
CITATION.cff; this appendix has no separate CITATION.cff.
