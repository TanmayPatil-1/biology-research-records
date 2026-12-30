# Two federal surveys put current long COVID at 7.1% and 3.6% (ratio 1.8–2.0 depending on denominator) — question format is consistent with the gap; do not average them

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory research record, not peer reviewed,
not clinical guidance. Prepared 2026-12-30.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record
makes no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Scope partition](#scope-partition--core-vs-exploratory-appendix-read-before-quoting) ·
[Claim (exact wording)](#claim-exact-wording) ·
[Key numbers](#key-numbers) · [Figures](#figures) ·
[Methods in brief](#methods-in-brief) · [Limits](#limits) ·
[Reproduce](#reproduce-one-command) ·
[Data provenance](#data-provenance--no-raw-data-in-this-record) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## Plain-language summary

Two big U.S. surveys asked about current long COVID in 2023 and got answers
that differ by a ratio of 1.98 on a valid-response denominator (1.80 all-adult):

1. **(Core) The harmonized gap is 7.12% vs 3.60%.** BRFSS (telephone,
   425,106 adults in 48 states + DC) asked directly, "Do you *currently
   have* symptoms lasting 3 months or longer…?" — **7.12%** of adults who
   answered said yes. NHIS (household interviews, 29,522 sample adults)
   asked in two steps — ever had symptoms lasting 3+ months, then "Do you
   have symptoms now?" — giving **3.60%**. Ratio **1.98**. Counting
   everyone surveyed (including people who never reached the question)
   instead gives 6.40% vs 3.55% (ratio 1.80); about 1 in 10 BRFSS
   respondents are missing that section, which is why the two BRFSS
   numbers differ.
2. **(Core) It is not who the surveys reached.** Adjusting BRFSS to the
   NHIS age/sex/race-ethnicity population makes the gap slightly *bigger*
   (7.20% vs 3.59%, ratio **2.01**), and the gap appears in every subgroup
   examined (exploratory appendix).
3. **(Core) It is not extra mild cases.** Among people with current long
   COVID, the share whose symptoms limit daily activities "a lot" is the
   same in both surveys: **20.0% (BRFSS) vs 20.8% (NHIS)**.
4. **(Core) The 2022 format switch is the tell.** In 2022 both surveys
   asked the "ever" version and agreed: BRFSS **7.24%** vs NHIS **6.91%**
   (ratio **1.05**), while NHIS current was already 3.36%. In 2023 BRFSS
   switched to the direct "currently" wording and its number did not fall
   (7.12%); NHIS kept the ever→now chain, in which 8.36% ever becomes
   3.60% current (43.2% of ever cases say "now"). Many people apparently
   answer the direct question as if it meant "ever had a long episode,"
   and/or telephone survey settings elicit more symptom reporting — these
   two mechanisms cannot be separated with these data (see Limits).

CDC has already decided to change BRFSS 2026 to the ever→now chain to match NHIS/HPS (OMB supporting statement, Nov 2025), which is consistent with — not proof of — the format explanation; format, mode, and salience remain confounded here.

**Bottom line:** do not average these numbers. Report each with its survey
and question format named, and do not treat BRFSS 2022→2023 as a trend.
Which number is closer to biological truth cannot be settled from these
surveys alone; a randomized split-ballot wording experiment within one
survey would settle the format effect.

**Words used below:** *BRFSS* — Behavioral Risk Factor Surveillance
System (state telephone survey). *NHIS* — National Health Interview
Survey (household interview survey). *valid-response denominator* —
percent among adults who answered the question. *all-adult denominator* —
percent among everyone surveyed, counting missing answers as not cases.
*weighted* — adjusted so the sample represents the adult population.
*standardized* — re-weighted to a common age/sex/race-ethnicity
population. *pp* — percentage points. *SE* — standard error
(design-based, Taylor linearization, throughout).

Also in this package: [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md) (source
files and public links), `code/`, `results/` (aggregates only),
`figures/`.

## Scope partition — core vs exploratory appendix (read before quoting)

**The whole record remains Preliminary.** This partition does not change
that label. **Core:** the 2023 harmonized BRFSS-vs-NHIS current-long-COVID
comparison (both denominators), direct standardization, the conditional
severity ("a lot") comparison, and the 2022 both-ever format contrast —
all recomputed from the public microdata by `reproduce.sh` and asserted
by `code/verify_claims.py`. **Exploratory appendix:** subgroup/month/
placebo-condition ratios, missingness profiles and bounds, nonresponse
bounds, gate×conditional decomposition, and the Household Pulse / MEPS
published comparators (transcribed from publications, **not** re-analyzed
from microdata). Anything unlisted is appendix. Appendix numbers must
never be headlined or cited without the exploratory-appendix tag.

## Claim (exact wording)

> In 2023, current long COVID among U.S. adults was **7.12% (SE 0.10)**
> by the BRFSS direct-current telephone item (48 states + DC, n = 388,155
> valid responses of 425,106 surveyed) and **3.60% (SE 0.14)** by the
> NHIS ever→now household-interview chain (n = 29,107 valid of 29,522),
> on a harmonized valid-response denominator — ratio **1.98**, difference
> 3.52 pp. On an all-adult denominator: 6.40% vs 3.55% (ratio 1.80).
> Standardizing BRFSS to the NHIS age×sex×race/ethnicity population gives
> 7.20% vs 3.59% (ratio **2.01**). Conditional on current long COVID,
> activity limitation "a lot" is **20.0% (SE 0.5)** in BRFSS vs **20.8%
> (SE 1.4)** in NHIS. In 2022, when both surveys asked *ever* long COVID,
> they agreed: BRFSS **7.24% (SE 0.09)** vs NHIS **6.91% (SE 0.19)**,
> ratio **1.05**. These are different measurements, not two estimates of
> one quantity: report them survey-specifically with question format
> named; do not average them, and do not read BRFSS 2022→2023 as a trend.

All SEs are design-based (Taylor linearization; NHIS `WTFA_A`/`PSTRAT`/
`PPSU`, BRFSS `_LLCPWT`/`_STSTR`/`_PSU`). Estimates are weighted.

## Key numbers

Every number below is in `results/results.json`,
`results/decomposition.json`, or `results/missingness.json`
(aggregates only; `results/tables.csv` is the flat version).

| Measure, 2023 unless noted (% of adults, valid-response denom) | BRFSS 48+DC | NHIS | Ratio |
|---|---:|---:|---:|
| Ever-COVID gate | 52.11 (SE 0.18) | 55.57 (0.39) | 0.94 |
| **Current long COVID (core)** | **7.12 (0.10)** | **3.60 (0.14)** | **1.98** |
| Current, all-adult denom (core) | 6.40 (0.09) | 3.55 (0.14) | 1.80 |
| Current, standardized to NHIS pop (core) | 7.20 (0.09) | 3.59 (0.14) | 2.01 |
| Current \| gate-positive | 13.76 (0.18) | 6.48 (0.26) | 2.12 |
| Ever long COVID | — (not asked) | 8.36 (0.21) | — |
| Current \| ever long COVID | — | 43.2 (1.3) | — |
| Activity "a lot" \| current (core) | 20.0 (0.5) | 20.8 (1.4) | diff −0.8 pp, z = −0.5 |
| Activity "a little" \| current | 39.4 (0.7) | 43.8 (1.7) | diff −4.4 pp |
| Activity "not at all" \| current | 40.6 (0.7) | 35.5 (1.7) | diff +5.2 pp |
| Unconditional "a lot" | 1.41 (0.04) | 0.74 (0.06) | 1.89 |
| **2022 ever long COVID (core)** | **7.24 (0.09)** | **6.91 (0.19)** | **1.05** |
| 2022 current (NHIS chain) | — | 3.36 (0.13) | — |

Exploratory appendix (tag required if quoted): placebo-condition
BRFSS/NHIS ratios 0.97–1.44 (asthma ever 1.00, obesity 0.97, depression
ever 1.07, arthritis ever 1.20, diabetes ever 1.22, fair/poor health
1.27, COPD ever 1.44) — far below the long-COVID ratio 1.98. Subgroup
ratios exceed 1.5 in every age/sex/race-ethnicity/education/region cell
(age gradient 2.52 at 18–29 to 1.56 at 70+). BRFSS outcome missingness
is 36,951/425,106 (weighted 10.1%) vs NHIS 415/29,522 (weighted 1.4%);
even assigning every missing NHIS adult long COVID gives 4.90%, below
BRFSS's all-adult 6.40%. Published comparators, not re-analyzed:
Household Pulse online chain 6.0% current / ~15.7% ever (June 2023);
MEPS household report 3.4% current (early 2024) / 6.9% ever (spring
2023) — household-interviewer surveys cluster near NHIS, remote surveys
read ~1.7–2.0× higher.

## Figures

![Two-panel bar chart with 95% confidence intervals (core). Panel A, 2023 current long COVID as percent of adults: NHIS ever-to-now chain 3.60% and BRFSS direct-current item 7.12% on the valid-response denominator, and 3.55% vs 6.40% on the all-adult denominator. Panel B, question-format contrast: 2022 ever long COVID 6.91% NHIS vs 7.24% BRFSS (agreement, ratio 1.05); 2023 NHIS ever 8.36%, NHIS current by chain 3.60%, BRFSS current by direct item 7.12% — BRFSS did not fall when its wording switched from ever to currently.](figures/fig1_harmonization.png)

*Figure 1 (core).* Harmonized current long COVID, BRFSS vs NHIS, and the
2022→2023 format contrast. Weighted estimates, design-based 95% CIs.
Plotted values: `results/figure_data.csv`. PDF:
`figures/fig1_harmonization.pdf`.

## Methods in brief

Open CDC/NCHS public-use microdata only (see `DATA_PROVENANCE.md`):
NHIS 2022/2023 Sample Adult and BRFSS 2022/2023 combined landline/cell
files. BRFSS 2023 public file covers 48 states + DC + Guam/Puerto
Rico/USVI (Kentucky and Pennsylvania absent); headline BRFSS estimates
restrict to 48 states + DC (all-jurisdiction current: 7.14% valid /
6.42% all-adult — the latter reproduces the published 6.4%).
Domain-ratio estimates with Taylor-linearized SEs under each survey's
design variables. Constructs: BRFSS 2023 gate `COVIDPO1` (tested
positive or doctor-told) then direct-current `COVIDSM1`; NHIS 2023 gate
`EVERCOVD_A` (broader: includes close contact + symptoms) then ever
`LONGCOVD1_A` → now `SYMPNOW1_A`; activity limitation `COVIDACT` /
`LCVDACT_A` (note reversed option order). 2022: BRFSS ever item
`COVIDSMP`; NHIS ever `LONGCVD_A` → now `SYMPNOW_A`. Direct
standardization over age (6 groups) × sex × race/ethnicity (4 groups);
2022 standardization is age-sex only (2022 BRFSS extract lacks the race
variable). Full audit detail, including construct table, decomposition,
missing-data and nonresponse bounds, is summarized in the Key numbers
and Limits; every number is regenerated by `reproduce.sh`.

## Limits

- **Format vs mode/selection are confounded across surveys.** The 2022
  both-ever agreement (ratio 1.05) points to question format as the
  larger term for BRFSS specifically; Household Pulse (exploratory
  appendix, published estimates) shows online mode/selection can inflate
  even the chain format. No split-ballot experiment exists in these
  data; that experiment is what would change/confirm the mechanism.
- **This record does not estimate true biological prevalence.** No
  clinical validation exists in any of these surveys; it compares
  measurements.
- BRFSS section-missingness (~10% weighted) mechanism (breakoff vs
  questionnaire version) is not identified in the public file; the
  valid-response estimate likely overstates BRFSS slightly and the
  all-adult estimate understates it more — the 6.4–7.1% range still
  sits ~1.8–2.0× NHIS. Missing Kentucky + Pennsylvania cannot close
  the gap (even at 0% prevalence there, BRFSS ≈ 6.8% valid-denominator).
- 2022 NHIS gate universe is reconstructed from `LONGCVD_A`
  nonmissingness. Activity-limitation option order is reversed between
  surveys, a plausible contributor to the "a little"/"not at all" shift
  (not to the "a lot" identity).
- Novelty is narrow and search-based, not a systematic review: prior
  literature already notes 2022 ever alignment and high Household Pulse
  figures; no published audit of the 2023 current divergence with
  harmonized denominators, standardization, severity conditionals, and
  the format switch was found as of 2026-12-30. No first/discovery/
  priority claim is made.
- Response rates are similar (BRFSS median 44.6% AAPOR RR4; NHIS 47.0%
  RR2; different formulas). Pure unit-nonresponse selection in one
  survey would require implausible respondent/nonrespondent gradients
  (exploratory appendix bounds in `results/decomposition.json`).

## Reproduce (one command)

```bash
bash reproduce.sh
```

Downloads the four open CDC/NCHS files (~180 MB, no account) to scratch
**outside** this package (`OPENBIOLOGY_SCRATCH`, default a fresh temp
directory deleted on exit; set it to a path with room to keep/reuse
downloads), extracts BRFSS columns there, and regenerates only aggregate
`results/` + `figures/` in-tree, then asserts the core claims
(`code/verify_claims.py`). Exit 0 = FULL reproduction with all asserts
passed (`REPRODUCE_STATUS=FULL`); any download, analysis, or assert
failure exits non-zero — there is no partial mode. Figure PDFs embed a
creation date and are not byte-identical between runs; result JSON/CSV
and the figure PNG are deterministic given identical source files.
Python 3.12.3 verified; dependencies pinned in `requirements.txt`
(installed into a scratch `.venv` if the exact pins are not present).

## Data provenance — no raw data in this record

See [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). This package contains
aggregates and scripts only: **no participant-level data, no raw
microdata archives** (`data/` holds only a note). The ~205 MB of source
zips/extracts used in the original audit were deliberately excluded;
`reproduce.sh` re-downloads them from the public CDC/NCHS URLs into
scratch outside the tree. Third-party source data remain under their
own terms and are not relicensed here.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil, 2026-12-30): the original harmonization audit, this
packaging, the code, and this text were produced by AI agents under
human direction. An independent fresh-download rerun and core-claims
assert pass were performed on 2026-12-30 (see `CHANGELOG.md` for scope
and result); that is internal checking within the same AI-assisted
programme, not external peer review. Preliminary, not peer-reviewed;
independent checking is welcomed and should precede citation or any
clinical/policy use. Responsibility for the work is Tanmay Patil's.

## License

Code: MIT (`LICENSE-MIT`). Written notes, figures, and derived aggregate
results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Third-party source data are
not covered by either license and remain under their own terms.

## How to cite

Patil, T. (2026). *Two federal surveys put current long COVID at 7.1%
and 3.6% — the question format, not the population, is the difference;
do not average them* (Preliminary research record, Biology Research
Records). Status: Preliminary, not peer reviewed — cite with the
Preliminary label, the survey, and the question format named.
