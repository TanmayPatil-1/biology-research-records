# Sex-steroid labels in NHANES change without biology changing

[← All records](../README.md)

> **Status: Preliminary — not peer reviewed, not clinical guidance.**
> Made with substantial AI assistance (see
> [AI disclosure](#ai-disclosure)). Numbers may change as checking
> continues. Quote a number only with its qualifiers (group, cycle,
> cutoff, and Preliminary status). Status does not transfer or inherit
> through citation, grouping, or linking: a Settled record linking here
> would not make this record Settled, and Settled itself is not peer
> review. What Settled would require is listed under
> [Status and gates owed](#status-and-gates-owed).

## Plain-language summary

NHANES (the National Health and Nutrition Examination Survey, a U.S.
health survey) measures testosterone, estradiol (a form of estrogen),
and SHBG (a blood protein that carries sex hormones — see
[Words used](#words-used)) in survey participants. This record is
**not** a table of normal ranges — those already exist. It documents
three ways the same person's hormone *label* (above or below a cutoff
people actually use) can flip because of measurement bookkeeping, not
biology. All numbers below are Preliminary, survey-weighted, with
Taylor-linearized standard errors from an independent fresh-download
rerun (see [Data and methods](#data-and-methods-as-run)).

1. **A calibration equation that breaks at female concentrations.**
   To pool 2011–12 testosterone with later cycles, CDC documents a
   bridging equation (a formula for putting two measurement eras on one
   scale), from n=139 samples: `1.021 × T + 18.2 ng/dL`, with the
   documented instruction that it "should be used" when combining
   cycles and no sex, age, or concentration restriction stated. CDC
   reports new-method values averaged 3.9% higher in that bridging
   sample; the equation itself adds 8.2% at T=300 ng/dL — and the
   +18.2 intercept is 78% of the young-women median. Applied literally
   to non-pregnant women aged 20–44 in 2011–12 (n=1,020), the median
   jumps 23.4 → 42.1 ng/dL and the share below 30 ng/dL collapses
   69.8% → 8.7%. (Below 20 ng/dL falls 35.9% → 0.0%, but that is
   near-definitional given the intercept and <20 is not a guideline
   cutoff in women, so it is not headlined.) Without the equation,
   2011–12 female medians match 2013–16 closely (23.4 vs 23.3/23.7
   ng/dL; geomean ratios 0.998 and 0.992) — the raw series is already
   continuous at female range, and the "correction" manufactures the
   jump. Either silent choice determines a pooled paper's female/child
   headline. A bounded uptake check found at least one 2026 pooled
   women's paper using <20/<30 labels with no calibration mention
   (existence proof only, not a census; representative audit owed).
2. **An SHBG step at the 2017 panel boundary with no flagged method
   change.** Adjusted SHBG levels fall 9–17% in 2017–Mar 2020 versus
   2013–14 in adults (men 20+ ratio 0.909 [0.867, 0.953]; women 20–44
   0.832 [0.778, 0.889]; women 55+ 0.865 [0.811, 0.923]), stay down in
   2021–23, and fall in all 16 sex-by-age cells (crude ratios
   0.81–0.94) — including children aged 6–11 (adjusted 0.846
   [0.801, 0.894]; 0.811 in 2021–23), where contraception, obesity, or
   diabetes cannot plausibly produce an abrupt uniform step.
   Documentation, stated precisely: the 2017–18 codebook change list
   flags only estradiol as method-changed and the lab manuals show the
   same Roche cobas e411 / Elecsys SHBG platform, **but** the documented
   SHBG detection limit changed 0.800 → 0.35 nmol/L at the same
   boundary. That change cannot arithmetically produce the step (0% of
   values are anywhere near either limit; the shift is proportional
   across quantiles), and no SHBG bridging equation or split-sample
   comparison across 2016/2017 is published in the codebooks. Labels
   follow as consequences of this one denominator step, not as
   independent findings: women 20–44 with SHBG above 140 nmol/L fall
   13.9% (2015–16) → 6.3% (2017–Mar 2020), and free-androgen-index
   labels amplify it (women 20–44 FAI above 5: 4.1% in 2013–14 and
   2.3% in 2015–16 → 7.2% in 2021–23 — 1.8× vs the first baseline,
   3.1× vs the 2015–16 trough; both baselines matter). Any pooled
   2013–2023 SHBG/FAI trend that ignores the boundary inherits a
   spurious "SHBG decline / free-androgen rise" until the step is
   adjudicated. This is an era discontinuity requiring a bridging
   audit, **not** proven assay error — no public split-sample data
   exist.
3. **Recorded-session label differences in men** (supporting point;
   mechanism is diurnal decline plus non-fasting suppression, not
   separable in public NHANES). Among men 20–59, testosterone below
   300 ng/dL was 15.0–20.1% in morning exam sessions versus
   29.3–35.1% in afternoon/evening sessions across 2011–16 (pooled
   difference +13.6 pp, SE 1.5), and 16.8% versus 27.6% in 2021–23
   (+10.8 pp [1.3, 20.3]). Attended session is not assigned session,
   and fasting is almost collinear with session (median fast ~11 h
   morning vs ~2 h later), so no "appointment time alone" claim is
   made; adjustment for age/BMI/cycle leaves +14.4 pp, and androgen
   medication exclusion moves the estimate by 0.1 pp. SHBG shows no
   session pattern in men (ratio 0.986 [0.946, 1.028]), the
   falsification check (women 2017–Mar 2020 are an exception, ratio
   1.106, disclosed in Results). Daily hormone rhythm is known
   physiology and grey/commercial quantifications exist; the claimed
   contribution is only the design-based quantification at used
   cutoffs in a national survey, search-bounded, no priority claim.

Estradiol is a fourth, supporting observation: in low-range groups
(postmenopausal women, children), log-scale estradiol "trends" are
largely detection-limit fill-value artefacts (women 55+ below the
limit: 23.8%/26.4% in 2013–16 → 14.1%/15.2% after the limit dropped
2.994 → 1.72 pg/mL), while the estradiol-below-20 label barely moves
(92.9% → 94.2%). Report the below-limit share; use censored methods.

## Contents

- [Plain-language summary](#plain-language-summary) ·
  [Words used](#words-used) · [Figure](#figure) ·
  [Results](#results) · [Data and methods](#data-and-methods-as-run) ·
  [Caveats](#caveats) · [Status and gates owed](#status-and-gates-owed) ·
  [Reproduce](#reproduce) · [How to cite](#how-to-cite) ·
  [AI disclosure](#ai-disclosure) · [License](#license)
- Files: [`code/`](code/) (analysis scripts) ·
  [`results/`](results/) (result tables) ·
  [`figures/`](figures/) · [`CHANGELOG.md`](CHANGELOG.md) ·
  [`reproduce.sh`](reproduce.sh) ·
  [`requirements.txt`](requirements.txt)

## Words used

- **SHBG** — sex hormone-binding globulin, a blood protein that binds
  testosterone and estradiol. Measured here in nmol/L.
- **FAI (free androgen index)** — a calculated ratio, not a direct
  measurement: `FAI = (testosterone in ng/dL × 0.0347) / SHBG in
  nmol/L × 100`. Because SHBG is in the denominator, an SHBG step
  moves FAI labels even if testosterone is unchanged. FAI is
  undefined in 2017–Mar 2020 here because that cycle's panel has no
  testosterone, so FAI cannot locate a 2017 step by itself.
- **Bridging / calibration equation** — a formula published to put
  measurements from two assay eras on a common scale so cycles can be
  pooled.
- **Label** — crossing a fixed cutoff on one measurement (for example
  testosterone below 300 ng/dL). A label is not a diagnosis.
- **Session** — the examination session a person actually attended
  (morning, afternoon, or evening). Attended session is not assigned
  session, and morning attendance is bundled with a 9-hour fast
  request, so session differences mix clock time and fasting.
- **LLOD** — lower limit of detection: below this, the assay cannot
  reliably measure, and NHANES fills in a placeholder value.
- **Geometric mean / ratio** — an average on the log scale, suited to
  skewed hormone levels. A ratio of 0.83 means about 17% lower.
- **Age-standardised** — reweighted to a common age distribution
  (pooled 2013–16) so cycles with different age mixes can be compared.
- **pp** — percentage points.
- **Taylor SEs** — standard errors accounting for NHANES's complex
  survey design (strata and clusters), by ultimate-cluster
  linearization in the independent rerun.
- **Preliminary / Settled** — neither word means peer reviewed.

## Figure

![Two-panel bar and line chart. Panel A: among non-pregnant women aged 20 to 44 in NHANES 2011-12 (n=1,020, Preliminary), the share below testosterone cutoffs of 20, 30, and 70 ng/dL before and after applying CDC's bridging equation: below 20 falls from 35.9% to 0.0%, below 30 from 69.8% to 8.7%, and below 70 from 97.8% to 94.0%. Panel B: age-standardised label shares by cycle for women 20-44: SHBG above 140 nmol/L falls from about 12-14% in 2013-16 to about 6% in 2017-Mar 2020 and 2021-23, while free androgen index above 5 is 4.1% in 2013-14, 2.3% in 2015-16, and 7.2% in 2021-23, with no 2017-Mar 2020 point because that cycle has no testosterone. All values are Preliminary and are also given in Tables 1 and 2 below.](figures/label-instability.png)

*Figure 1 (Preliminary).* Left: what the bridging equation does at
female testosterone levels. Right: SHBG and FAI label shares by
cycle. Tables 1 and 2 carry the same numbers in text.

## Results

All results are survey-weighted and Preliminary. Full tables are in
[`results/`](results/); headline tables are reproduced here.

**Table 1 — Bridging equation applied to 2011–12 testosterone,
pregnant participants excluded**
(source: [`results/t_calibration_2011.csv`](results/t_calibration_2011.csv)).
Medians: women 20–44 (n=1,020) 23.4 → 42.1 ng/dL; women 55+ (n=923)
16.6 → 35.2; men 20+ (n=2,409) 384.0 → 410.2 ng/dL.

| Group and cutoff | % below, raw | % below, after equation |
|---|---|---|
| Women 20–44, T <20 ng/dL | 35.9 (SE 2.4) | 0.0 |
| Women 20–44, T <30 ng/dL | 69.8 | 8.7 |
| Women 20–44, T <70 ng/dL | 97.8 | 94.0 |
| Women 55+, T <20 ng/dL | 64.4 (SE 1.9) | 0.3 |
| Men 20+, T <300 ng/dL | 29.1 | 24.0 |
| Men 20+, T <264 ng/dL | 20.7 | 15.4 |

**Table 2 — SHBG and FAI label shares, age-standardised %**
(source: [`results/hormone_labels.csv`](results/hormone_labels.csv);
pregnant participants excluded from adult female labels; FAI has no
2017–Mar 2020 value because that panel has no testosterone).

| Label | 2013–14 | 2015–16 | 2017–Mar 2020 | 2021–23 |
|---|---|---|---|---|
| Women 20–44, SHBG >140 | 12.2 | 13.9 | 6.1 | 6.4 |
| Women 20–44, FAI >5 | 4.1 | 2.3 | — | 7.2 |
| Men 20+, FAI <30 | 31.2 | 39.0 | — | 17.8 |
| Men 20+, T <300 ng/dL | 26.3 | 25.8 | — | 22.6 |

Crude (not age-standardised) women 20–44 SHBG >140: 12.1% (SE 1.4),
13.9% (2.0), 6.3% (0.8), 6.4% (0.8). Men FAI <30 crude: 31.1%,
39.1%, 19.2% — use one convention; do not mix crude and standardised
in one contrast. FAI decomposition (attacker check): rescaling
2021–23 SHBG and testosterone back by their era shifts moves FAI >5
from 7.2% to ~4.3%, near the 2013–14 level — the FAI label change is
the product of the two era shifts through a tail cutoff, i.e. label
consequences of one step, not independent corroboration.

**Table 3 — Adjusted SHBG geometric-mean ratios vs 2013–14**
(age-band + race + BMI adjusted, Taylor SEs; independent rerun).

| Group | 2017–Mar 2020 | 2021–23 |
|---|---|---|
| Men 20+ | 0.909 [0.867, 0.953] | 0.906 [0.872, 0.941] |
| Women 20–44 | 0.832 [0.778, 0.889] | 0.829 [0.769, 0.893] |
| Women 55+ | 0.865 [0.811, 0.923] | 0.828 [0.778, 0.883] |
| Children 6–11 (pooled, adj.) | 0.846 [0.801, 0.894] | 0.811 [0.754, 0.873] |

**Table 4 — Recorded session, men 20–59, T <300 ng/dL %**
(complete-case denominators; Taylor SEs; attended session).

| Cycle | Morning (SE) | Afternoon | Evening | Aft+eve (SE) | Diff pp [95% CI] |
|---|---|---|---|---|---|
| 2011–12 | 20.1 (2.0) | 33.1 | 38.6 | 35.1 (2.7) | +15.1 [+9.2, +21.0] |
| 2013–14 | 15.0 (2.1) | 31.1 | 32.6 | 31.7 (2.2) | +16.7 [+10.8, +22.6] |
| 2015–16 | 20.1 (2.7) | 26.8 | 34.1 | 29.3 (2.1) | +9.2 [+4.7, +13.7] |
| 2021–23 | 16.8 (2.4) | 27.6 combined | — | 27.6 (2.9) | +10.8 [+1.3, +20.3] |
| Pooled 2011–16 | 18.4 (1.3) | 30.2 | 35.0 | 31.9 (1.3) | +13.6 [+10.6, +16.5] |

Fasting overlap is poor (median ~11 h morning vs ~2 h later);
fasting-adjusted gaps shrink (+6.5/+9.4 pp with a fasted-≥8 h
indicator in attacker tests) and extrapolate. SHBG session ratio
(aft+eve/morning): men pooled 2013–16 0.986 [0.946, 1.028]; women
pooled 1.014, but women 2017–Mar 2020 1.106 [1.008, 1.214] — the
falsification claim is scoped to men/pooled women with that cycle
disclosed.

Other result files: [`era_geomean_ratios.csv`](results/era_geomean_ratios.csv),
[`hormone_distributions.csv`](results/hormone_distributions.csv)
(both recomputed excluding pregnant participants),
[`hormone_era_contrasts.csv`](results/hormone_era_contrasts.csv)
(cluster-robust approximation; Table 3 Taylor values supersede),
[`probe_atlas.csv`](results/probe_atlas.csv) (probe medians; session
percentages corrected for the missing-testosterone denominator bug).
The 2021–23 testosterone rebound itself is already published
(Glover et al. 2026, men) and is **not** claimed here.

## Data and methods (as run)

NHANES public data files (XPT) from CDC/NCHS at
`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/`.
Files: demographics (DEMO) and sex-steroid panel (TST) for 2011–12
(testosterone only), 2013–14, 2015–16, 2017–Mar 2020 pre-pandemic
panel (P_TST, expanded panel with **no testosterone** — never
double-count 2017–18, a subset of the pre-pandemic file), and Aug
2021–Aug 2023 (TST_L); body measures (BMX); fasting/session (FASTQX,
`PHDSESN` / 2021–23 `PHDSESNZ`); reproductive health (RHQ);
prescription medication (RXQ_RX) for the medication sensitivity.
Weights: WTMEC2YR (2011–16), WTTSTPP (2017–Mar 2020 subsample),
WTPH2YR (2021–23 phlebotomy); swapping in MEC weights moves headline
label shares by ≤0.03 pp. Pooled-cycle weights divided by number of
pooled cycles (equal-cycle estimand). Pregnant participants
(RIDEXPRG=1) excluded from female domains throughout; RIDEXPRG=3
(cannot ascertain) kept as non-pregnant. Taylor linearization:
ultimate-cluster, strata SDMVSTRA / PSU SDMVPSU, domain estimation,
joint linearization for paired/session contrasts. An independent
worker reran all headlines from fresh CDC downloads with separately
written code and corrected the defects logged in
[`CHANGELOG.md`](CHANGELOG.md); that is internal checking within one
AI-assisted programme, not peer review. Primary sources: CDC TST_H
codebook (bridging equation, n=139), SSTST_J change list (only
estradiol flagged), P_TST/TST_L LLOD tables (SHBG 0.35 nmol/L),
2015–16 TST_I (SHBG LLOD 0.800) — all at wwwn.cdc.gov.

## Caveats

- Cross-sectional survey data; an era step is not proof of assay
  error. Surplus-serum storage (2017–Mar 2020) and sampling changes
  could contribute, though the step persists in freshly collected
  2021–23 and storage effects reported elsewhere have the opposite
  sign. Pre-stated kill criteria: child step <5% after adjustment
  (not triggered: adjusted −15%) or uptake audit finding pooled
  analyses already split by era (representative audit still owed).
- No menstrual-cycle-day variable in public NHANES: premenopausal
  estradiol centiles mix cycle phases. Cutoffs are operational, not
  CDC reference ranges; labels are not diagnoses. Per-cutoff uptake
  varies: FAI >5 is a used hyperandrogenism cutoff; SHBG >140 and men
  FAI <30 have thinner documented uptake — do not claim all cutoffs
  are equally used.
- Novelty is search-bounded (2026-12-30, real searches with URLs in
  publish-lane reports): reference atlases (Vesper 2015, Travison
  2017, Glover 2026, Goulian 2026) saturate centile tables; no hit
  jointly quantifying the calibration-intercept trap in women, the
  SHBG boundary step, and session label differences with design SEs.
  Session quantification exists in grey/commercial form and clinic
  label-flipping (Brambilla 2009) — cited, not claimed. No priority
  claim.
- The session point must not re-claim the existing session-label
  records in this collection, and its attended-session/fasting
  qualifiers must travel with any quoted number.

## Status and gates owed

**Preliminary.** Done before publication: independent fresh-download
rerun with Taylor SEs, claims audit (defects corrected, see
CHANGELOG), novelty recheck, bounded uptake check (7-paper
convenience sample, non-representative), session/medication
adjustment, weight sensitivity, adversarial documentation attack.
Settled would require, at minimum: a representative uptake audit of
pooled SHBG/FAI/female-testosterone papers with second coding,
exact-pinned requirements with verified clean install, and a logged
promotion. Passing any one check alone does not make this record
Settled, and Settled would still not be peer review.

## Reproduce

One command, from inside this folder (bash, Python 3, internet for
CDC public files):

```bash
./reproduce.sh
```

Downloads CDC files to `data/` inside the folder (git-ignored; raw
participant-level files are not redistributed), reruns the analysis,
redraws the figure, and asserts headline numbers against regenerated
CSVs (`code/check_headlines.py`), ending with
`REPRODUCE_STATUS=FULL`. Known limit, stated plainly:
`requirements.txt` is not yet exact-pinned and no virtual
environment is created, so a fresh install may resolve newer package
versions; exact pinning is owed before Settled. On Windows, use WSL.

## How to cite

Patil, T. (2026). Sex-steroid labels in NHANES change without biology
changing [Preliminary, not peer-reviewed; AI-assisted]. Biology
Research Records, https://github.com/TanmayPatil-1/biology-research-records
(`sex-steroid-label-instability/`), version and commit as read. No
DOI assigned. Cite this record — not a synthesis, theme, or guide
page — for any specific number, and carry its qualifiers.

## AI disclosure

Generated and analysed with substantial AI assistance (multi-agent
hunt and publish lanes, 2026-12-30: scout, attacker, runner, ledger,
accessibility, independent rerun, claims and mechanics workers;
human-directed, no external contact, nothing submitted). All numbers
come from the scripts in `code/` run on public CDC/NHANES data;
verify before citing. Independent-worker convergence is checking
within the same AI-assisted programme, not peer review.

## License

Code MIT ([LICENSE](LICENSE)); text, tables, and figure CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). NHANES data are public
(CDC/NCHS) and are not relicensed or redistributed here.

[← All records](../README.md)
