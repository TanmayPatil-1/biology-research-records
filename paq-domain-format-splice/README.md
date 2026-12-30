# NHANES changed its physical-activity question in 2021 — splicing across the change flips the trend sign, and 43.8% of classifiable papers pooling across it do so naively (NHANES 2017–2023, adults ≥18)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary), then read the
caveats in full before quoting any number.

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not
peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

<a id="contents"></a>

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Claim](#claim) ·
[Results in full](#results-in-full) · [Why it matters](#why-it-matters) ·
[Methods](#methods) · [Caveats](#caveats--read-first) ·
[Prior work](#prior-work) · [Reproduce](#reproduce) ·
[How to cite](#how-to-cite) ·
[Data provenance](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [Repository layout](#repository-layout)

## Plain-language summary

NHANES (the National Health and Nutrition Examination Survey, a large U.S.
health survey) asks adults how much physical activity they do. Until
2017–18 (and the combined 2017–March 2020 file) it asked about three
kinds of activity — **work** (including house and yard work),
**transport** (walking or cycling to get places), and **leisure**
(exercise, sports, active hobbies) — in a typical week, counting only
bouts of at least 10 minutes. From August 2021–August 2023 it asks only
about **leisure** activity, in a different format: how often (per day,
week, month, or year) and for how many minutes each time, with no
10-minute bout rule and no "typical week" frame.

That means the before and after numbers measure different things. If you
compare "all activity" before with "leisure only" after, activity looks
like it **fell**: **67.39%** of adults met the ≥150 moderate-equivalent
minutes/week threshold in 2017–18 counting all domains, versus
**54.75%** in 2021–23 counting leisure only — a naive **−12.64
percentage points**. If instead you count leisure only in both eras,
activity looks like it **rose**: **38.11%** (2017–18) to **54.75%**
(2021–23), **+16.64 percentage points** — but that comparison is still
contaminated, because the question format changed too, and the new
format appears to elicit more reported leisure activity (any leisure
activity: 53.69% → 82.61%; note post-2021 "any" counts even once-a-year activity, so it is definitionally inflated). Neither trend is a clean measure of how
behaviour changed; the sign of the trend is chosen by which construct
you splice.

We also checked how published papers that pool data across this change
handle it. In a search-derived census of 21 codable papers, 16 could be
classified; **7 of those 16 (43.8%; 33.3% of all 21 codable)** splice
naively — for example claiming work/transport domains that no longer
exist in 2021–23, or reporting a trend across the break with no mention
that the instrument changed. Seven harmonised to leisure-only in both
eras, two acknowledged the change but still pooled an incompatible
construct, and five did not state their derivation (unstated is not
misuse). The original 16 were independently second-coded (agreement
15/16; see [Methods](#methods)); see [Caveats](#caveats--read-first).

**Words used below:** *domain* = a kind of activity (work, transport,
leisure); *construct* = what a number actually measures, given the
domains and question format behind it; *splice* = joining numbers from
before and after the 2021 change as if they measured the same thing;
*moderate-equivalent minutes* = moderate minutes + 2 × vigorous minutes;
*pp* = percentage points (the arithmetic difference of two percentages);
*survey-weighted* = adjusted so the sample represents the U.S.
population, not just the people surveyed; *GPAQ* = the Global Physical
Activity Questionnaire format NHANES used before 2021; *codable /
classifiable* = papers in the census whose handling could be assessed /
whose handling could be determined (see [Methods](#methods)).

## Key numbers

Adults aged ≥18, interview-weighted. Machine-readable:
[`results/results.csv`](results/results.csv).

On a phone, this table may scroll sideways; read each row in full, with
its labels, before quoting a number.

| Cycle | What was counted | n | Meeting ≥150 mod-eq min/week |
|---|---|---|---|
| 2017–18 | All domains (work+transport+leisure) | 5,804 | **67.39%** |
| 2017–18 | Leisure only | 5,846 | **38.11%** |
| 2017–Mar 2020 | All domains | 9,615 | 67.87% |
| 2017–Mar 2020 | Leisure only | 9,675 | 39.39% |
| Aug 2021–Aug 2023 | Leisure only, new format | 8,031 | **54.75%** |

Trends across the 2021 break (2017–18 base): naive all-domain →
leisure-only **−12.64 pp**; leisure-only both eras **+16.64 pp**
(format-contaminated). Against the 2017–March 2020 base: −13.12 pp and
+15.36 pp. Within 2017–18 alone, all-domain minus leisure-only is
29.28 pp — the construct gap in a single cycle, with no time passing.

![Bar chart, share of NHANES adults aged 18 and over meeting at least 150 moderate-equivalent minutes of physical activity per week, interview-weighted. Three bars. Orange hatched bar, 2017-18 counting all domains (work plus transport plus leisure): 67.39%. Blue bar, 2017-18 counting leisure only: 38.11%. Green dotted bar, August 2021 to August 2023 counting leisure only in the new question format: 54.75%. Annotations: comparing the first bar to the third (the naive splice) gives minus 12.64 percentage points; comparing the second bar to the third (leisure only in both eras, but the format changed too) gives plus 16.64 percentage points. The sign of the trend depends on which construct is spliced.](figures/figure1_paq_splice.png)

*Figure 1: Meeting ≥150 moderate-equivalent min/week under three
constructs, NHANES adults ≥18, interview-weighted. The 2021–23 bar is
leisure-only in a new format; it is not comparable as-is to either
2017–18 bar. Values are printed on every bar and in the table above, so
the figure is not needed to read the numbers
([PDF of Figure 1](figures/figure1_paq_splice.pdf); data:
[`results/results.csv`](results/results.csv)).*

> **Do not quote this record as** evidence that U.S. physical activity
> rose or fell across 2021, or as a prevalence estimate for any single
> construct without its domain/format label. It is about a
> questionnaire change and how papers handle it (see
> [Caveats](#caveats--read-first)).

## Claim

> NHANES adult physical activity changed construct at August
> 2021–August 2023: from GPAQ work+transport+leisure (typical week,
> ≥10-minute bouts, days × minutes/day) to leisure-only
> (frequency-unit × minutes/occasion, no bout rule). Meeting ≥150
> moderate-equivalent min/week, adults ≥18, interview-weighted:
> all-domain 2017–18 67.39% (n=5,804) → leisure-only new-format
> 2021–23 54.75% (n=8,031) is a naive −12.64 pp trend, while
> leisure-only in both eras, 38.11% (n=5,846) → 54.75%, is +16.64 pp
> and format-contaminated. The trend sign is construct-chosen. In a
> search-derived census of papers pooling across the break (21 codable,
> 16 classifiable; original 16 second-coded, agreement 15/16), naive
> splicing accounts for 7/16 = 43.8% of classifiable papers (33.3% of
> codable); 7 harmonised to leisure-only, 2 acknowledged-only, and 5
> were unstated (unstated ≠ misuse). Neither contrast estimates true
> behaviour change.

Three qualifiers are load-bearing and should never be dropped when citing
this work:

1. **Neither trend is a behaviour trend.** The −12.64 pp splice mixes
   domains; the +16.64 pp leisure-only trend mixes question formats
   (recall frame, bout rule, screener, context/order all changed).
2. **The census is preliminary.** It is a search-derived convenience
   frame, not a reproducible database frame; the original 16 papers
   were independently second-coded (15/16 agreement, one access-driven
   flip harmonised→unstated), five buffer papers were added in the
   publish lane, and two codings remain provisional pending
   supplement/full-text checks. The naive share stays ≥1/3 under all
   stated sensitivities (worst case 35.7%; see
   [Results in full](#results-in-full)).
3. **Novelty is narrow and search-bounded.** That domains differ and
   that the questionnaire changed were already known/documented; the
   claim is only the quantified sign-flip contrast plus the uptake
   census across the 2021 splice, as found in searches dated
   2026-12-30 — not a priority claim (see [Prior work](#prior-work)).

## Results in full

Every aggregate in [`results/results.csv`](results/results.csv), written
out so it can be read on a phone or by a screen reader without sideways
scrolling. Adults ≥18 unless stated; interview weights (WTINT) unless
stated. "Any" = any activity >0 min/week; "mean" = mean
moderate-equivalent min/week.

- **2017–18, all-domain GPAQ (WTINT2YR):** meet ≥150 67.39%; any 78.49%; mean 1,139.0; n=5,804.
- **2017–18, leisure-only GPAQ (WTINT2YR):** meet 38.11%; any 53.69%; mean 236.7; n=5,846.
- **2017–18, work-only GPAQ (WTINT2YR):** meet 43.90%; any 52.02%; mean 842.7; n=5,817.
- **2017–18, transport GPAQ (WTINT2YR):** meet 10.75%; any 21.32%; mean 58.6; n=5,843.
- **2017–18, all-domain (WTMEC2YR sensitivity):** meet 67.66%; any 78.82%; mean 1,150.7; n=5,804.
- **2017–18, leisure-only (WTMEC2YR sensitivity):** meet 38.18%; any 54.03%; mean 236.3; n=5,846.
- **2017–Mar 2020, all-domain GPAQ (WTINTPRP):** meet 67.87%; any 79.22%; mean 1,171.3; n=9,615.
- **2017–Mar 2020, leisure-only GPAQ (WTINTPRP):** meet 39.39%; any 54.61%; mean 245.1; n=9,675.
- **2021–23, leisure-only new format (WTINT2YR):** meet 54.75%; any 82.61%; mean 388.1; n=8,031.
- **2021–23, leisure-only new format (WTMEC2YR sensitivity):** meet 54.52%; any 83.07%; mean 384.8; n=8,031.
- **2021–23, leisure-only new format, age ≥20 (WTINT2YR):** meet 54.13%; n=7,697.
- **Trend, naive** (all-domain 2017–18 → leisure 2021–23): −12.64 pp.
- **Trend, leisure-restricted (format-inconsistent)** (leisure 2017–18 → leisure 2021–23): +16.64 pp, format-contaminated.
- **Trend, naive vs 2017–Mar 2020 base:** −13.12 pp.
- **Trend, leisure-restricted (format-inconsistent) vs 2017–Mar 2020 base:** +15.36 pp, format-contaminated.
- **Census:** 21 codable papers; 16 classifiable; naive 7 (43.8% of
  classifiable, 33.3% of codable); harmonised 7; acknowledged-only 2;
  unstated 5 (not misuse).

Census sensitivities (see Methods): the original 16 were second-coded
(agreement 15/16; second-coded naive 6/11 = 54.5% of classifiable on
that subset, the one flip being access-driven). With the five buffer
papers added, naive is 7/16 = 43.8% of classifiable (Wilson 95% CI
roughly 23–67% — a small convenience census, quoted with its
denominator). Recoding both provisional naive papers to unstated gives
5/14 = 35.7%, still ≥1/3. Strict format coding (pooled leisure without
format acknowledgment counted naive) pushes the share higher. Of three
full papers making an explicit era trend claim, two were naive and one
harmonised/format-risk — a count, not a rate. One naive receipt
(Hepatology Communications) reports activity "decreased significantly"
across the break with no derivation; its reported means match neither
the all-domain nor the leisure-only construct under standard
construction, so the coding rests on the trend claim plus absent
derivation, not on magnitude matching.

Sedentary time (PAD680) is a bundle note only: mean 352.0 min/day
(2017–18, n=5,811) → 363.5 min/day (2021–23, n=8,065); its probes
changed over time, so this trend is confounded and no claim rests on it.

## Why it matters

Any NHANES physical-activity analysis pooling pre-2021 cycles with
2021–23 inherits this break. If it keeps all-domain variables or
descriptions after 2021, claims domains that were not asked, or reads a
trend across the break as behaviour change, its headline can be an
artefact of the questionnaire — in the census above, that was 43.8% of
classifiable papers. The check for readers and reviewers is simple: if
a pooled NHANES activity analysis spanning 2021 mentions work or
transport activity, GPAQ, or pre-2021 variable names (e.g. PAQ605,
PAQ650) for the 2021–23 cycle, or reports a pre/post trend with no
instrument acknowledgment, the construct is spliced. Harmonising to
leisure-only in both eras fixes the domain but not the format; that
residual format risk should be stated, not silently absorbed.

## Methods

- **Data.** NHANES public-use files PAQ_J/DEMO_J (2017–18),
  P_PAQ/P_DEMO (2017–March 2020 pre-pandemic combined file), and
  PAQ_L/DEMO_L (August 2021–August 2023), CDC/NCHS. Raw data are **not**
  redistributed here; see [Reproduce](#reproduce).
- **Instrument change (primary documentation).** 2007–08 → 2017–18:
  GPAQ-based PAQ — work (PAQ605/610/PAD615 vigorous; PAQ620/625/PAD630
  moderate), transport (PAQ635/640/PAD645), leisure (PAQ650/655/PAD660
  vigorous; PAQ665/670/PAD675 moderate), sedentary PAD680; typical
  week, yes/no screener requiring ≥10 min continuously, days/week ×
  min/typical day, leisure asked after work/transport explicitly
  excluding them. 2017–March 2020: same items in the combined
  pre-pandemic file (WTINTPRP). August 2021–August 2023: leisure only
  ("exercise, sports, or physically active hobbies… in your leisure
  time"); no work, no transport, no screener, no typical-week frame, no
  ≥10-min bout rule; moderate-intensity cue wording also changed
  ("small" → "moderate" increases in breathing/heart rate), activity
  examples were removed, and the instruction to exclude work/transport
  was dropped; frequency count (including 0) × unit
  (day/week/month/year) × min/occasion (PAD790Q/U + PAD800 moderate;
  PAD810Q/U + PAD820 vigorous; PAD680 sedentary). Codebooks:
  [PAQ_J 2017–18](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/PAQ_J.htm) ·
  [P_PAQ 2017–Mar 2020](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_PAQ.htm) ·
  [PAQ_L 2021–23](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/PAQ_L.htm) ·
  [PAQ_I 2015–16](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/PAQ_I.htm) ·
  [PAQ_E 2007–08](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/PAQ_E.htm).
  The 2023–24 PAQ codebook was not verified in this pass; no claim is
  made about it.
- **Estimands.** Adults ≥18; meeting ≥150 moderate-equivalent min/week
  (moderate + 2×vigorous) primary; any activity >0 and mean
  moderate-equivalent min/week secondary. Interview weights primary,
  MEC weights sensitivity. Pre-2021: screener-no = 0; screener-yes
  requires days 1–7 and minutes 1–1440, else missing. Post-2021:
  frequency converted day×7, week×1, month×12/52.1775, year×1/52.1775
  (alternative month/year conversions identical to 2 decimal places);
  frequency 0 = 0. Refused/don't-know/missing excluded per-estimand
  (including 22 adults with missing 2021–23 frequency; treating them
  as zero instead gives 54.65% rather than 54.75% — the excluded
  handling is used here). Estimand qualifiers: civilian
  noninstitutionalized adults ≥18, interview weights, aerobic activity
  only, vigorous counted double, transport counted as moderate, work
  includes occupational plus household/yard work. No design-based
  standard errors are reported in this preliminary record; percentages
  are point estimates and contrasts are descriptive, not tested
  differences — read 2-decimal values as reproduction checks, not
  precision claims.
- **Census.** Search-derived convenience census, 2026-12-30 (not a
  reproducible database frame — stated plainly). Inclusion: peer-reviewed
  full papers pooling ≥1 pre-2021 cycle with August 2021–August 2023
  (or 2017–March 2020 + 2021–23) and deriving/using adult physical
  activity (meet-guideline / active / MVPA / MET-min / activity
  covariate). Abstracts/preprints excluded from primary, sensitivity
  only. Coding (conservative; original 16 independently second-coded, agreement 15/16, one access-driven flip; five buffer papers added single-coded in the publish lane): *naive* = demonstrable
  construct splice (unavailable domains/instrument claimed post-2021,
  pre-2021 variables spanning post, or era trend across the break
  presented as real change with no instrument acknowledgment);
  *harmonised* = restricts to leisure/recreational in both eras;
  *acknowledged-only* = mentions heterogeneity but pools an incompatible
  construct without harmonisation; *unstated* = derivation insufficient
  to determine (≠ misuse; excluded from the classifiable denominator,
  kept in codable). The 21 coded papers, by category (buffer additions marked †):
  - Naive (7): [PA + PHR & anxiety, 2015–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC12558485/);
    [fasting glucose/HbA1c & BP, 1999–2023](https://www.mdpi.com/1999-4893/19/5/369);
    [METS-IR & mortality in osteoporosis/osteopenia, 2007–2023](https://www.nature.com/articles/s41598-025-86361-9);
    [body roundness index & OA/RA, 2015–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC11926337/) (provisional);
    [steatotic liver disease landscape, 2017–2020 vs 2021–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC12412732/);
    [Life's Essential 8, 2017–2023 (Li & Wei)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12365178/) (provisional; supplement not inspected);
    †[monocyte-to-HDL ratio, 1999–2018 + 2021–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC12551338/).
  - Harmonised (7): [sedentary behaviour/PA & sleep disorders in OA, 2015–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC12930159/);
    [depressive symptoms & cardiometabolic risk, 2017–Mar 2020 + 2021–23](https://www.mdpi.com/2076-328X/16/12/2351);
    [PA, CKD & depressive symptoms, 2011–2023](https://www.kidneymedicinejournal.org/article/S2590-0595(26)00351-1/fulltext);
    [COVID-19 & liver health, 2017–Mar 2020 + 2021–2023](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1725338/full);
    [generational LTPA, 1971–2023 (Kranjac et al.)](https://link.springer.com/article/10.1186/s12889-026-30528-0) (abstract-level verification only; second coder: unstated);
    †[work-to-sleep/NAFLD, 2017–2023](https://link.springer.com/article/10.1186/s12986-026-01162-9) (explicit leisure-only, format-risk);
    †[MASLD elastography, 2017–Mar 2020 + 2021–23](https://pmc.ncbi.nlm.nih.gov/articles/PMC12185777/) (explicit leisure-only, format-risk).
  - Acknowledged-only (2): [STIs & reproductive lifespan, 1999–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374277/);
    †[dysglycaemia prediction, 2017–Mar 2020 → 2021–23](https://www.mdpi.com/2227-9032/14/22/3903) (activity excluded from main model on instrument grounds).
  - Unstated (5, not misuse): [plant-forward dietary patterns, 2009–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742022/);
    [cumulative social risk & LE8, 2013–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC13325737/);
    [smoking & GOLD biological age, 1999–2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC13595439/);
    [high systolic BP & stroke, 1999–2023](https://www.ebm-journal.org/journals/experimental-biology-and-medicine/articles/10.3389/ebm.2026.10868/full);
    †[dietary fibre & depression, 2017–Mar 2020 vs 2021–23](https://www.clinicalnutritionespen.com/action/showPdf?pii=S2405-4577%2826%2900368-2).

<a id="caveats--read-first"></a>

## Caveats — read first

1. **Preliminary; gates still owed.** Independent rerun from fresh CDC
   downloads matched every pre-2021 cell exactly and the 2021–23
   headline under the stated missing-excluded handling (54.75%,
   n=8,031); `reproduce.sh` was verified end-to-end (FULL) in the
   publish lane after fixing a zero-denormal/missing-frequency bug.
   Still owed before any promotion: Li & Wei supplement and Kranjac
   full-text checks, design-based standard errors, and a reproducible
   census search frame. Attacker score 20/30 (conditional, at gate).
2. **Leisure harmonisation fixes domain only.** Format, recall frame,
   bout threshold, screener, and question context/order also changed;
   the +16.64 pp leisure-restricted (format-inconsistent) trend is
   format-contaminated and the any-activity jump (53.69% → 82.61%,
   where post-2021 "any" includes once-a-year activity) is not
   plausibly pure behaviour. Neither contrast estimates true change:
   real behaviour, survey design, nonresponse, and mode confound both.
3. **Census limits.** Search-derived convenience frame (21 codable);
   original 16 second-coded (15/16 agreement), buffer five
   single-coded; two provisional codings; format-risk ambiguity inside
   the harmonised set. Shares should be quoted with their denominators
   and the sensitivity range; unstated ≠ misuse, and a "naive" coding
   describes the stated derivation, not author intent.
4. **No uncertainty estimates.** Percentages are survey-weighted point
   estimates without standard errors in this preliminary record; small
   differences (e.g. weight sensitivities) should not be over-read.
5. **Scope.** Adults ≥18; cycles through August 2021–August 2023 only.
   2023–24 instrument status unverified here. Sedentary (PAD680) trend
   confounded by probe changes; bundle note only.

## Prior work

The post-2021 wording is near-verbatim NHIS leisure-time activity
items (Healthy People 2030 quotes the 2020 NHIS items matching PAQ_L),
so this is a modified-GPAQ → NHIS-style LTPA switch, and NHANES-leisure
vs NHIS-leisure gaps were documented pre-2021 (Whitfield et al.:
38.6% vs 54.2%). The domain effect before 2021 was already quantified: Whitfield et al.,
multi-domain trends 2007/08–2017/18 (all-domain 64.1→68.1%, leisure
35.3→38.6%, age-adjusted; their 2017/18 values are consistent with the
67.39%/38.11% here), https://pmc.ncbi.nlm.nih.gov/articles/PMC10911582/;
and a combining-domains analysis, NHANES 2011–2016 (leisure 38.6%,
+occupational 58.5%, all 63.7%),
https://pmc.ncbi.nlm.nih.gov/articles/PMC7553230/. A Kaggle NHANES
2017–2023 dataset already warns the PAQ was restructured and constructs
differ (https://www.kaggle.com/datasets/vanthieu/diabetes-health-indicators-nhanes-2017-2023),
and correct leisure harmonisation already exists in the literature (two
harmonised census papers above state the change explicitly). CDC
codebooks document the items; no quantified comparability bridge was
found in the PAQ_L analytic notes read. What is reported here is the
quantified sign-flip contrast across the 2021 splice plus an uptake
census, as found in searches dated 2026-12-30 — absence in a bounded
search, not proof of absence, and no first, discovery, or priority claim.

## Reproduce

```bash
bash reproduce.sh
```

That downloads the public CDC PAQ/DEMO XPT files (2017–18, 2017–March
2020, 2021–23) to scratch outside this package
(`OPENBIOLOGY_SCRATCH`/`PAQ_SCRATCH`), recomputes the aggregate
estimates, checks the three headline values (67.39%, 38.11%, 54.75%)
against `results/results.csv` within 0.05 pp, and regenerates Figure 1.
Pinned dependencies in `requirements.txt`. No raw participant-level data
are included; only aggregate results are committed. The census counts
are hand-coded (see [Methods](#methods)) and are not recomputed by the
script. **Status:** verified end-to-end from fresh CDC downloads in the
publish lane (2026-12-30), exit 0 printing `REPRODUCE_STATUS=FULL`;
headline check values 67.39% / 38.11% / 54.75%.

## How to cite

Cite as a preliminary, unreviewed research record, with its qualifiers —
for example: Patil T. *NHANES changed its physical-activity question in
2021 — splicing across the change flips the trend sign.* Preliminary
research record (not peer-reviewed; produced with substantial AI
assistance directed by Tanmay Patil), 2026-12-30. NHANES 2017–2023
public-use data (CDC/NCHS). Quote the pair together — naive splice
−12.64 pp (67.39% all-domain 2017–18 → 54.75% leisure-only 2021–23) vs
leisure-only both eras +16.64 pp (38.11% → 54.75%, format-contaminated)
— and the census share with its denominator (naive 7/16 classifiable,
33.3% of 21 codable), never as a behaviour trend.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## Data provenance and redistribution

Source: National Center for Health Statistics (NCHS), National Health
and Nutrition Examination Survey (NHANES) 2017–2018, 2017–March 2020
pre-pandemic, and August 2021–August 2023 public-use data files (PAQ,
DEMO), CDC. Codebooks:
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/PAQ_J.htm ·
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/PAQ_L.htm

**No raw NHANES data are redistributed in this package** — no
participant-level rows, only aggregate percentages, means, and counts.
`reproduce.py` fetches the public files from CDC/NCHS under its terms;
cite NHANES/NCHS in any reuse.

## AI-use disclosure

This analysis — candidate screening, literature census coding, code,
figure, and this write-up — was produced with substantial AI assistance
(Muse agents directed by Tanmay Patil, December 30, 2026). The census was AI-coded with independent second coding of the
original 16 (15/16 agreement); two codings are provisional. Estimates
were independently rerun from fresh CDC downloads (exact pre-2021;
2021–23 headline under stated missing-excluded handling). This
record is Preliminary and has not been peer-reviewed; independent
checking should precede any citation or clinical use.
Responsibility for the work is Tanmay Patil's.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and
derived aggregate results: CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). NHANES public-use data remain
under their own terms and are not relicensed here.

## Repository layout

```
README.md                  this file
LICENSE-MIT / LICENSE-CC-BY-4.0
reproduce.sh               one-command reproduction
code/reproduce.py          downloads NHANES PAQ/DEMO, recomputes aggregates
code/make_figure.py        regenerates Figure 1 from results/
requirements.txt           pinned dependencies
CHANGELOG.md               checks and fixes log
figures/                   figure1_paq_splice.png/.pdf
results/                   results.csv (aggregate only)
```

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
