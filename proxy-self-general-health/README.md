# Who answers changes the answer: proxy vs self general-health discordance at ages 12–15 in NHANES 2001–2018

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

**Plain summary:** In the U.S. National Health and Nutrition Examination
Survey (NHANES) 2001–2018, teenagers aged 12–15 have their general
health reported by someone else (a proxy respondent) in the
household interview, but answer for themselves at the examination
centre. Those two answers disagree 61.73% of the time, versus 42.73%
at ages 16–19 where the same person answers both times — so which of
the two variables an analysis picks changes its headline numbers for
adolescents, and age comparisons crossing age 16 mix two different
respondents.

**Contents:** [In plain language](#in-plain-language) · [Claim](#claim) · [Headline results](#headline-results) · [Supporting checks](#supporting-checks) · [Figure data and supporting tables](#figure-data-and-supporting-tables) · [Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work) · [Reproduction](#reproduction) · [Files in this package](#files-in-this-package) · [AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES asks the same general-health item twice (wording adapts pronouns to the respondent):
once in the household interview (`HUQ010`) and once at the examination
centre (`HSD010`). For ages 12–15 the household answer comes from a
proxy respondent while the examination answer is the teenager's
own. From age 16 both answers are self-reported, which gives a built-in
control for ordinary occasion-to-occasion disagreement.

At ages 12–15 the two answers disagree **61.73%** of the time
(SE 0.75, n=6,857), versus **42.73%** at ages 16–19 (SE 0.86, n=6,668)
where the same person answers both times — an excess of about
**19.00 percentage points** higher than at ages 16–19 (SE 1.03), on top
of large baseline discordance. This is an age-group contrast, not a
randomised respondent effect: reading it as the respondent effect
assumes occasion, setting, and developmental discordance would
otherwise be the same at 12–15 as at 16–19. The disagreement is directional: at
12–15 the household (proxy) answer is better than the teenager's own
in 46.79% of pairs and worse in only 14.93%. Fair/poor health is
4.83% by proxy answer vs 8.04% by self answer at 12–15; excellent/very
good differs by 15.60pp between the two variables. Which variable an
adolescent-health analysis picks moves fair/poor prevalence by
3.21pp at 12–15.

![Preliminary line chart. Horizontal axis: age in years, 12 to 19. Vertical axis: percent, 10 to 70. A dashed vertical line between ages 15 and 16 marks where the household answer switches from a proxy respondent to the teenager answering for themselves. The blue discordant series falls from 65.39 percent at age 12 to 57.10 percent at age 15, then drops to 44.20 percent at age 16 and stays near 41 to 43 percent through age 19. The orange household-answer-better series falls from 49.61 percent at age 12 to 42.14 percent at age 15, then to about 25 to 31 percent at ages 16 to 19. The green examination-centre-answer-better series is roughly flat near 14 to 16 percent at every age. Error bars are shown at each age; single-year values with standard errors are in Table 2.](figures/fig1_discordance.png)

*Figure 1 (Preliminary). Paired general-health answers by single year
of age, NHANES 2001–2018: percentage discordant, percentage where the
household answer is better, and percentage where the examination-centre
(MEC, mobile examination centre) answer is better. The dashed line
marks the respondent-rule change at age 16. Error bars are plotted at
each age; the underlying estimates and standard errors (SEs) are in
Table 2 below and in
[`results/proxy_self_results.csv`](results/proxy_self_results.csv). The
error-bar definition is not stated in the source package and should be
confirmed before this record leaves Preliminary status.*

Neither answer is "the truth" — proxy respondents and teenagers may genuinely
see health differently. The point is measurement: the two NHANES
variables are not interchangeable for adolescents, and HUQ010-based age comparisons crossing 16, or analyses switching
variables, mix respondent rules; HSD010 is self-reported from 12
by protocol throughout.

## Claim

In NHANES 2001–2018, paired general-health answers at ages 12–15
(proxy household vs self examination) are discordant 61.73% of the
time, 19.00pp (SE 1.03) more than the self/self control at 16–19 — an
age-group contrast, not a randomised respondent effect. The excess
is one-directional: household-better 46.79% vs control 28.15%
(difference 18.64pp, SE 1.03), while MEC-better barely moves
(14.93% vs 14.57%; difference 0.36pp, SE 0.76).
Fair/poor prevalence at 12–15 differs by 3.21pp between the two
variables (4.83% proxy vs 8.04% self), versus 1.72pp at 16–19.

## Headline results

Survey-weighted (WTMEC2YR/9 pooled), Taylor-linearised standard
errors (SEs), strata = cycle × SDMVSTRA. "n" is the number of
participants with both answers; "MEC" is the mobile examination
centre, where the teenager answers for themselves from age 12;
"household" is the household-interview answer (proxy under age 16,
self at 16 and older). Full machine-readable table:
[proxy vs self results CSV](results/proxy_self_results.csv).

Table 1. Headline paired general-health discordance by age group.

| Group | n | Discordant (%) | Household better (%) | MEC better (%) | Fair/poor household (%) | Fair/poor MEC (%) |
|---|---|---|---|---|---|---|
| Ages 12–15 (proxy/self) | 6,857 | **61.73 (SE 0.75)** | 46.79 (SE 0.74) | 14.93 (SE 0.62) | 4.83 (SE 0.34) | 8.04 (SE 0.47) |
| Ages 16–19 (self/self) | 6,668 | 42.73 (SE 0.86) | 28.15 (SE 0.75) | 14.57 (SE 0.56) | 8.60 (SE 0.47) | 10.32 (SE 0.52) |
| Ages 20–39 (self/self) | 14,608 | 40.91 (SE 0.50) | 25.77 (SE 0.46) | 15.14 (SE 0.40) | 12.53 (SE 0.34) | 13.14 (SE 0.38) |

Excellent/very-good difference (household − MEC): +15.60pp (SE 0.96)
at 12–15 vs +6.27pp (SE 0.67) at 16–19. Note the household answer is
also somewhat rosier in the self/self control — occasion/mode effects
exist — so the excess is the difference
between age groups, not the whole 12–15 gap.

## Supporting checks

- **Same direction in all nine cycles:** 12–15 discordance
  58.51–65.65% across 2001–2018, always above that cycle's 16–19
  value (37.04–49.12%; per-cycle excess 12.06–23.19pp, descriptive). [by-cycle discordance CSV](results/proxy_self_by_cycle.csv); see also Table 3
- **Single-year cliff at 16:** discordance 65.39 / 63.17 / 61.37 /
  57.10% at ages 12–15, then 44.20% at 16 and 42.47% at 17 — the drop
  sits exactly at the respondent-rule boundary.
- **Pre-stated kill criteria** (scout, before testing): paired
  n<1,500; excess discordance <3pp; directional-asymmetry CI
  including 0 together with fair/poor difference <0.5pp; or a prior
  paired HUQ/HSD analysis found. The first three were not triggered
  (n=6,857; excess 19.00pp). The prior-analysis criterion is partly
  triggered by Johnson & Wang 2008 for a single cycle (see Prior
  work); this record survives on its distinct pooled/control
  estimand, not on absence of prior work.

## Figure data and supporting tables

Table 2. Figure 1 data: paired general-health answers (%) by single
year of age. Ages 12–15 are proxy household vs self examination;
ages 16–19 are self vs self. The drop between ages 15 and 16 sits at
the respondent-rule boundary.

| Age (years) | n | Discordant (%) | Household answer better (%) | MEC answer better (%) |
|---|---|---|---|---|
| 12 | 1724 | 65.39 (SE 1.49) | 49.61 (SE 1.63) | 15.78 (SE 1.12) |
| 13 | 1724 | 63.17 (SE 1.62) | 48.31 (SE 1.65) | 14.86 (SE 1.06) |
| 14 | 1782 | 61.37 (SE 1.64) | 47.18 (SE 1.53) | 14.20 (SE 1.06) |
| 15 | 1627 | 57.10 (SE 1.63) | 42.14 (SE 1.55) | 14.96 (SE 1.22) |
| 16 | 1790 | 44.20 (SE 1.68) | 30.74 (SE 1.51) | 13.45 (SE 1.12) |
| 17 | 1700 | 42.47 (SE 1.69) | 28.19 (SE 1.42) | 14.28 (SE 1.29) |
| 18 | 1611 | 43.08 (SE 1.40) | 28.08 (SE 1.30) | 15.00 (SE 1.27) |
| 19 | 1567 | 40.79 (SE 1.58) | 24.95 (SE 1.46) | 15.84 (SE 1.00) |

Table 3. Discordance (%) by NHANES cycle: ages 12–15 (proxy/self) vs
ages 16–19 (self/self). The 12–15 value is higher in every cycle.
Machine-readable version:
[by-cycle discordance CSV](results/proxy_self_by_cycle.csv).

| NHANES cycle | Ages 12–15 discordant (%) | Ages 16–19 discordant (%) |
|---|---|---|
| 2001–2002 (B) | 61.62 (SE 2.36), n=1157 | 45.54 (SE 2.46), n=1091 |
| 2003–2004 (C) | 59.98 (SE 1.59), n=1031 | 40.57 (SE 2.50), n=1082 |
| 2005–2006 (D) | 64.21 (SE 1.42), n=1015 | 41.02 (SE 2.36), n=1031 |
| 2007–2008 (E) | 61.18 (SE 2.43), n=562 | 49.12 (SE 1.79), n=545 |
| 2009–2010 (F) | 60.68 (SE 1.94), n=610 | 48.16 (SE 2.25), n=596 |
| 2011–2012 (G) | 65.65 (SE 2.03), n=606 | 43.08 (SE 2.96), n=582 |
| 2013–2014 (H) | 62.55 (SE 1.79), n=688 | 40.63 (SE 2.61), n=655 |
| 2015–2016 (I) | 58.51 (SE 2.68), n=641 | 37.04 (SE 3.24), n=559 |
| 2017–2018 (J) | 61.07 (SE 3.22), n=547 | 39.85 (SE 2.65), n=527 |

## Methods

NHANES 2001–2018 (nine cycles), public `DEMO`, `HUQ`, `HSQ` files.
`HUQ010` household general health (proxy respondent under 16, self
16+); `HSD010` MEC general health (self-report from age 12). Pairs
require both answers in 1–5 (excellent…poor); refused/don't-know
excluded. Pairs are 6,857 of 7,523 sampled 12–15-year-olds (HUQ
valid 7,521; HSD valid 6,859) — MEC-examined paired respondents,
not all adolescents. Respondent labels follow protocol, not verified
respondent for every pair: in 2003–2018 pairs, 51 of 5,700 household
interviews at 12–15 were self-reported and 36 MEC interviews used a
proxy; at 16–19, 48 household and 15 MEC interviews used a proxy.
Age is age at screening (RIDAGEYR). Proxy identity (parent vs
other) was not decomposed. Pooled MEC weights divided by 9; SEs Taylor-linearised
over cycle-nested strata/PSUs. No raw participant data redistributed;
reproduction downloads public files to scratch.

## Limitations

- Respondent is not randomised: the 16+ control removes occasion/mode
  discordance only insofar as it is age-constant. Developmental change
  in self-perception across 12–19 could contribute to the age pattern;
  the sharp drop exactly at 16 (57.10% → 44.20%) argues the rule
  change dominates, but this is not proof.
- Household proxy identity (parent vs other) and language/interpreter
  heterogeneity were not decomposed in this Preliminary record.
- Baseline self/self discordance is itself large (~41–43%): the
  general-health item is noisy occasion-to-occasion at every age.
  That is context, not the claim.
- Neither respondent is a gold standard; no claim about whose answer
  better predicts outcomes is made or tested here.

## Prior work

- Johnson SB, Wang C. Parent and youth ratings of general health in
  NHANES 2001–2002, ages 12–15 (n=1,157), found parents rated health
  better. *Pediatrics* 2008;121:e307–e313.
  [doi:10.1542/peds.2007-0881](https://doi.org/10.1542/peds.2007-0881)
  Searches on 2026-12-30 found no analysis pooling all nine cycles
  2001–2018 or benchmarking 12–15 discordance against the 16–19
  self/self control (search-bounded; no priority claim). The
  contribution here is that pooled quantification, the control
  contrast, and the prevalence consequences.
- CDC NHANES codebooks flag the duplicate item every cycle: "Many
  participants had different responses to this question in the
  household interview, compared to their responses during the MEC
  interview. Analysts should consider which of the two versions of
  this question is best to use…" e.g. HSQ_J:
  [CDC NHANES 2017–2018 current health status codebook, HSQ_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/HSQ_J.htm)
  and
  [CDC NHANES 2003–2004 hospital utilization and access to care codebook, HUQ_C](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/HUQ_C.htm).

## Reproduction

```bash
bash reproduce.sh
```

One command, run from this package's folder. Requires Python 3.12
(see `requirements.txt`), `bash`, and internet access. It creates a
temporary virtual environment, installs the pinned dependencies,
downloads the public CDC files for all nine cycles to a temporary
scratch folder (no raw participant data are stored in this package),
regenerates `results/proxy_self_results.csv` and
`results/proxy_self_by_cycle.csv` in place and asserts the 61.73%
headline (prints `MATCH` / `REPRODUCE_STATUS=FULL` for the tables;
the figure is a static preliminary rendering, not regenerated).
Note: `figures/fig1_discordance.png` is **not** regenerated by this
command; its data are regenerated (Table 2 / the results CSV), but
the image itself is a static file in this package.

## Files in this package

- `README.md` — this record (Preliminary).
- `CHANGELOG.md` — version history and status.
- `analysis/analysis.py` — analysis code (downloads public CDC files).
- `reproduce.sh` — one-command reproduction (see above).
- `requirements.txt` — pinned Python dependencies.
- `results/proxy_self_results.csv` — Table 1 and Table 2 values.
- `results/proxy_self_by_cycle.csv` — Table 3 values.
- `figures/fig1_discordance.png` — Figure 1 (static; see Reproduction).
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — license texts (see License).

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): candidate generation, prior-art search, analysis code,
and drafting were AI-assisted; responsibility for the work is
Tanmay Patil's. Independent fresh-download rerun (byte-identical CSVs) and claims
audit were recorded 2026-12-30 before publication; record-specific
gates (proxy-identity/language decomposition) remain open, so it
stays Preliminary.

## How to cite

Patil T. Who answers changes the answer: proxy vs self general-health
discordance at ages 12–15 in NHANES 2001–2018. Biology Research
Records, Preliminary record, 2026-12-30.
[Biology Research Records repository on GitHub](https://github.com/TanmayPatil-1/biology-research-records) — cite the
version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT ([MIT license text](LICENSE-MIT)). Notes, figures, and
aggregate results: CC BY 4.0 ([CC BY 4.0 notice](LICENSE-CC-BY-4.0);
[full legal text at creativecommons.org](https://creativecommons.org/licenses/by/4.0/legalcode)).
NHANES data are public CDC data, downloaded at reproduction time and
not redistributed here.
