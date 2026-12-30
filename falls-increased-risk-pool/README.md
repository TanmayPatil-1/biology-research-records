# Falls “increased risk” in BRFSS: adding mobility difficulty to fall history raises the ≥65 pool 1.53× (2023; 1.51× in 2020) — Preliminary

**Status: Preliminary.** Digital research record, 2026-12-30. Not
peer-reviewed. Not clinical guidance. Produced with substantial AI
assistance (Muse agents directed by Tanmay Patil); responsibility for
the work is Tanmay Patil's. No first, discovery, or priority claim.
Status does not transfer through citation, grouping, or linking.

**Contents:** [Plain language](#in-plain-language) ·
[Claim](#claim-and-what-is-not-claimed) · [Results](#results) ·
[Prior work](#prior-work-and-novelty-stated-narrowly) ·
[Methods](#methods) · [Limitations](#limitations) ·
[Reproduction](#reproduction) · [AI use](#ai-use-disclosure) ·
[Citation](#how-to-cite) · [License](#license)

## In plain language

USPSTF 2024 recommends exercise interventions (grade B) for
community-dwelling adults aged ≥65 “at increased risk for falls”, and
individualised decisions on multifactorial interventions (grade C:
small net benefit of routinely offering). It gives no single cut-off
for “increased risk”; its pragmatic identification route is a history
of falls **or** problems in physical functioning and limited mobility.

This record sizes those two readings in CDC's Behavioral Risk Factor
Surveillance System (BRFSS), on one common complete-case denominator:

- **History-only** (≥1 fall in the past 12 months): **27.49%** of
  complete-case respondents aged ≥65 in BRFSS 2023.
- **History-or-mobility** (any fall, or current *serious* difficulty
  walking or climbing stairs): **42.05%** — **1.53×** the history-only
  share (95% CI 1.51–1.55), an increment of 14.55 percentage points
  made up entirely of non-fallers reporting serious walking/climbing
  difficulty.

BRFSS 2020, the previous year the falls items were fielded, gives
26.86% → 40.60%, ratio **1.51×** (95% CI 1.49–1.54 — the interval
crosses the 1.5× line used as this candidate's pre-stated kill
threshold; see [`PRESTATE.md`](PRESTATE.md) for the honest accounting,
including why the originally proposed 2022/2024 check is impossible:
the falls items were not fielded in those years).

Narrower severity strata are smaller — injurious fall 10.73%,
recurrent falls 13.78%, recurrent-or-injurious 18.47% in 2023 — but
they are **not** USPSTF eligibility definitions, and ratios against
them (up to 3.92×) mix a broad identification pool with severity
subsets. They are shown for scale only, never as an “eligibility
span”. An earlier draft of this record headlined that span; the
adversarial audit falsified that framing and it was removed before
publication (see [`CHANGELOG.md`](CHANGELOG.md)).

Geography, inseparable from every number: the 2023 public file covers
**48 states + DC + Guam, Puerto Rico and the US Virgin Islands;
Kentucky and Pennsylvania are absent**. Weighted counts below are
participating-area complete-case counts, **not US totals**. The 2020
file covers 50 states + DC + Guam and Puerto Rico.

![Horizontal bar chart of five falls pools among complete-case BRFSS
2023 respondents aged 65 and older in 48 states, DC and territories
(Kentucky and Pennsylvania absent), with 95% confidence interval
whiskers. Severity strata in grey: injurious fall 10.73 percent,
6.01 million weighted complete-case count; recurrent falls 13.78
percent, 7.72 million; recurrent or injurious 18.47 percent, 10.35
million. USPSTF-route readings in blue: any fall 27.49 percent,
15.41 million; any fall or serious difficulty walking or climbing
stairs 42.05 percent, 23.57 million.](figures/fig1_falls_increased_risk_pool.png)

*Figure 1. BRFSS 2023, age ≥65, common complete-case denominator
(n=156,112; weighted 56.06M). Grey = severity strata (not eligibility
definitions); blue = the two USPSTF-route readings. Identical numbers
in the table.*

| Pool (age ≥65, complete case) | 2023 % (95% CI) | 2023 weighted count | 2020 % (95% CI) | 2020 weighted count |
|---|---:|---:|---:|---:|
| Injurious fall ≥1 — severity stratum | 10.73 (10.36–11.10) | 6.01M | 10.00 (9.61–10.39) | 5.24M |
| Recurrent falls ≥2 — severity stratum | 13.78 (13.38–14.18) | 7.72M | 13.54 (13.09–13.98) | 7.10M |
| Recurrent or injurious — partial World-high proxy | 18.47 (18.02–18.92) | 10.35M | 18.02 (17.51–18.52) | 9.45M |
| **Any fall ≥1 — history-only** | **27.49 (26.97–28.01)** | **15.41M** | **26.86 (26.27–27.46)** | **14.09M** |
| **Any fall or serious difficulty walking/climbing — history-or-mobility (partial)** | **42.05 (41.46–42.64)** | **23.57M** | **40.60 (39.92–41.28)** | **21.29M** |

*Survey-weighted (`_LLCPWT`); Taylor-linearised SEs (`_STSTR` strata;
respondent is the PSU within stratum in these files). Denominators:
2023 n=156,112 complete cases of 164,955 respondents aged ≥65
(weighted complete-case 56.06M); 2020 n=130,054 of 139,831
(52.43M). Weighted counts are complete-case counts in participating
areas, not rescaled and not US totals. Every number is in
[`results/`](results/) and regenerated by `reproduce.sh`.*

**Public data:** CDC BRFSS 2023 and 2020 public-use files (URLs in
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md)); raw participant-level
data are not redistributed. **Licenses:** code MIT
([`LICENSE-MIT`](LICENSE-MIT)); text, figure and derived aggregates
CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data
under their own terms. **Reproduce:** `bash reproduce.sh` (downloads
to scratch outside the package, rebuilds `results/` + figure,
self-checks MATCH).

**Words used below:** *complete case* = valid answers to the fall,
injury (if a faller) and walking-difficulty items; *severity stratum*
= a narrower faller subgroup, not an eligibility rule; *partial
proxy* = the BRFSS-measurable subset of a guideline tier whose other
components (frailty, syncope, gait testing…) BRFSS does not measure;
pp = percentage points.

## Claim and what is not claimed

**Claim.** In BRFSS 2023 complete-case respondents aged ≥65 in
participating areas (48 states + DC + territories; KY/PA absent),
adding current serious difficulty walking/climbing stairs to past-year
fall history — the two halves of USPSTF 2024's pragmatic
identification route, as far as BRFSS measures them — raises the pool
from 27.49% to 42.05% (ratio 1.53×, 95% CI 1.51–1.55; increment
14.55pp, all of it non-fallers with serious walking/climbing
difficulty). BRFSS 2020 replicates the contrast at 1.51×
(1.49–1.54). The female:male ratio is definition-dependent in the
same data: age-standardised 1.48 (1.38–1.59) for injurious falls vs
0.99 (0.93–1.04) for recurrent falls in 2023, attenuated in 2020
(1.36 vs 1.05).

**Not claimed:** that guidelines contradict themselves; that either
reading is the correct eligibility rule; that anyone in any pool
should or should not receive exercise or multifactorial intervention;
any benefit, harm, over- or under-treatment claim; a US total (KY/PA
absent in 2023, item-missing respondents excluded); that the
history-or-mobility pool bounds CDC STEADI screen-positives (serious
walking difficulty is not STEADI's unsteadiness item and worry is
unmeasured — it is a two-item proxy, not a bound); any novelty or
priority claim (see prior work).

## Results

Headline table and figure above; machine-readable in
[`results/falls_increased_risk_pool_results.csv`](results/falls_increased_risk_pool_results.csv),
[`results/summary.json`](results/summary.json) and
[`results/meta.json`](results/meta.json), columns defined in
[`results/DATA-DICTIONARY.md`](results/DATA-DICTIONARY.md).

Discordant cells (2023, complete case): non-fallers with serious
walking/climbing difficulty — the entire history-or-mobility
increment — are 14.55pp of ≥65 (8.16M weighted complete-case count).
Single non-injurious fallers are 9.02% (5.06M). Excluding territories,
the 2023 ratio is 1.52× (27.55% → 41.94%); the 2020 50-states+DC
ratio is 1.50×.

Sex (2023, complete case, age-standardised to pooled ≥65 bands):
female:male 1.48 (1.38–1.59) injurious, 0.99 (0.93–1.04) recurrent,
1.09 (1.05–1.14) any fall, 1.12 (1.06–1.17) recurrent-or-injurious,
1.17 (1.14–1.20) history-or-mobility. Crude values and both years are
in the CSV/`meta.json`. The injurious item includes “saw a doctor”,
so sex-differential care-seeking can contribute; CDC's series has
shown an injurious-fall female excess since 2006 — the juxtaposition
with recurrent-fall parity is the only residue, and it attenuates in
2020.

Age bands are descriptive only (CSV `age_band` section): injurious
prevalence at 60–64 vs 65–69 was 10.51% vs 10.07% in 2023 and 8.85%
vs 9.36% in 2020 — similar, sign-unstable, and the age-scope argument
is already published (Peeters 2018; NICE NG249 covers 50–64 at higher
risk). No discontinuity claim is made.

Cross-construct ratios, for scale only and never as eligibility
uncertainty: history-or-mobility vs recurrent-or-injurious 2.28×
(2023) / 2.25× (2020); vs injurious 3.92× / 4.06×; any-fall vs
recurrent-or-injurious 1.49× in both years.

## Prior work and novelty, stated narrowly

Every component is prior art. USPSTF 2024 itself quotes 27.5% any-fall
and 10.2% fall injury (2018 BRFSS). CDC MMWR series publish any-fall
and injurious-fall prevalence by sex (2014, 2018, 2020 BRFSS; sex
pattern back to 2006). A 2026 BMC Geriatrics analysis already
publishes 2023-BRFSS falls prevalence (age ≥60) with walking/climbing
difficulty as a correlate. STEADI screen-positive burden and
specificity are published (3-key-question specificity 47.4%, Dobash &
Kakara 2025; NHATS STEADI strata ≈52/38/10). Faller-type definitions
are standardised (Jehu & Skelton 2023). World Falls Guidelines 2022
define the high tier this record only partially proxies. Middle-age
falls burden is owned by Peeters et al. 2018 and NICE NG249 (2025).

Search-bounded residue only: in web searches dated 2026-12-30, no
source was found sizing the USPSTF-route pool under both
history-only and history-or-mobility readings in current BRFSS, in
one record with paired ratio CIs, a 2020 replication, and the
sex-ratio definition-dependence alongside. That is a record-shape
residue, not a discovery. Full citations below.

## Methods

Data: BRFSS 2023 (`LLCP2023`) and 2020 (`LLCP2020`) public-use
files, downloaded fresh from CDC by
[`download_data.py`](download_data.py) into scratch outside the
package; aggregates only here. Falls items are rotating-core: present
in 2023 and 2020, absent from the 2021, 2022, 2024 and 2025 public
files (header-checked 2026-12-30).

Items (asked age ≥45): `FALL12MN` — “In the past 12 months, how many
times have you fallen?” (a fall is unintentionally coming to rest on
the ground or another lower level; 1–76 count, 88 none, 77 don't
know, 99 refused). Injury item (`FALLINJ5` 2023, `FALLINJ4` 2020,
fallers only) — falls causing the respondent to limit regular
activities for at least a day or to see a doctor. `DIFFWALK` — “Do
you have serious difficulty walking or climbing stairs?” (current, no
recall window). Age is `_AGE80` (imputed, top-coded at 80); sex is
`SEXVAR`. Weight `_LLCPWT`, strata `_STSTR`.

One common complete-case denominator per year (valid fall item, valid
injury item if a faller, valid `DIFFWALK`, age ≥65) so all pools and
ratios are paired on the same respondents. Missingness at ≥65 in
2023: `FALL12MN` 5.42% weighted (mostly blank), `DIFFWALK` 4.28%
weighted, injury item ~1% of fallers; 2020: 7.50% and 4.73%.
Territories are included in headline numbers and excluded in a
stated sensitivity. SEs are Taylor-linearised; ratio CIs use paired
linearisation on the log scale. Independent rerun (separate code,
fresh download) reproduced the pools; adversarial audit forced the
reframing, geography labels, common denominator and 2020 replication
logged in [`GATES.md`](GATES.md) and [`CHANGELOG.md`](CHANGELOG.md).

## Limitations

- **Geography/frame:** noninstitutionalised telephone respondents in
  participating areas only (2023 KY/PA absent; territories included).
  Institutionalised older adults are excluded; people unable to
  complete a phone interview are under-represented. Percents
  transport to the full US only under an unstated assumption;
  weighted counts are not US totals. BRFSS frame ≠ USPSTF
  community-dwelling population exactly.
- **Partial operationalisation:** serious walking/climbing difficulty
  is narrower than USPSTF's “problems in physical functioning and
  limited mobility”; gait/balance performance, cognition, sensory
  deficits, medications and hazards are unmeasured. The broad arm
  under-captures the pragmatic route; the history arm misses
  mobility-only risk by construction.
- **Recall:** 12-month self-report undercounts falls vs prospective
  calendars; injurious and recurrent falls are recalled
  differentially, so severity-stratum ratios are plausibly inflated
  and the headline ratio's net recall direction is not guaranteed.
  Telescoping pushes the other way. Pools are not labelled “floors”
  without the geography/missingness qualifiers in the same sentence.
- **Missingness:** complete-case exclusion (5.42% weighted fall-item
  missing at ≥65 in 2023, mostly blank, plausibly age-related via
  imputed `_AGE80`) can bias percents either way.
- **Construct:** severity strata and the partial World-high proxy map
  to different interventions (multifactorial assessment) than the
  USPSTF exercise recommendation; cross-tier ratios are arithmetic,
  not eligibility uncertainty. STEADI comparison is a proxy, not a
  bound.
- **Stability:** the headline ratio sits barely above 1.5× and its
  2020 CI crosses 1.5; sex-ratio contrast attenuates in 2020. Treat
  magnitudes as Preliminary.

## Reproduction

```bash
bash reproduce.sh
```

Downloads BRFSS 2023 + 2020 from CDC into scratch outside the package
(override with `FALLS_SCRATCH`, must be outside the package), rebuilds
aggregate `results/` and the figure, self-checks the headline values
for both years, prints MATCH/MISMATCH and exits non-zero on mismatch.
Scratch (including raw microdata) is removed on exit. Dependencies
pinned in [`requirements.txt`](requirements.txt).

## AI-use disclosure

Produced with substantial AI assistance: candidate generation,
analysis code, independent rerun, claims/novelty/accessibility
audits, adversarial falsification, drafting and packaging were
performed by Muse agents directed by Tanmay Patil, who takes
responsibility for the work. No human verification step beyond that
direction is claimed. Preliminary status reflects that gates in
[`GATES.md`](GATES.md) remain open (external review; next
falls-fielded BRFSS year).

## Repository layout

- `README.md` — this record. `PRESTATE.md` — pre-stated kill
  criteria and honest outcomes. `GATES.md`, `CHANGELOG.md`,
  `ACCESSIBILITY.md`, `DATA_PROVENANCE.md`, `INDEX-LINE.md`,
  `STAGING-ALLOWLIST.md`, `LICENSES.md`.
- `download_data.py`, `reproduce.sh`, `requirements.txt`,
  
- `code/analysis.py`, `code/make_figure.py`, `code/self_check.py`.
- `results/` — CSV + `summary.json` + `meta.json` +
  `DATA-DICTIONARY.md`. `figures/` — Figure 1 PNG.

## How to cite

Patil, T. (2026). Falls “increased risk” in BRFSS: adding mobility
difficulty to fall history raises the ≥65 pool 1.53× (2023; 1.51× in
2020) [Preliminary, not peer-reviewed; AI-assisted]
(`falls-increased-risk-pool/`). Biology Research Records, GitHub
repository https://github.com/TanmayPatil-1/biology-research-records
(cite the commit you read).

## Sources

- USPSTF 2024 falls prevention recommendation (JAMA 2024;332:51–57):
  https://www.uspreventiveservicestaskforce.org/home/getfilebytoken/gW6MHsqzJ7Nn4a7S6S_9UN
  and clinician summary:
  https://www.uspreventiveservicestaskforce.org/home/getfilebytoken/Xm5_jgUrXXGAJe8WJh_9KK
- CDC BRFSS 2023 overview (participation; KY/PA absent):
  https://www.cdc.gov/brfss/annual_data/2023/pdf/Overview_2023-508.pdf
- CDC BRFSS 2023 variable layout:
  https://www.cdc.gov/brfss/annual_data/2023/llcp_varlayout_23_onecolumn.html
- CDC MMWR falls 2020 BRFSS: https://www.cdc.gov/mmwr/volumes/72/wr/mm7235a1.htm
- CDC MMWR falls 2018 BRFSS: https://www.cdc.gov/mmwr/volumes/69/wr/mm6927a5.htm
- America's Health Rankings falls measure (2023 BRFSS 27.8%):
  https://www.americashealthrankings.org/explore/measures/Falls_sr
- CDC STEADI pocket guide: https://www.cdc.gov/steadi/pdf/STEADI-PocketGuide-508.pdf
- World Falls Guidelines 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC9523684/
- Jehu & Skelton 2023 faller-type definitions:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10690127/
- Peeters et al. 2018: https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0201989
- NICE NG249 (2025): https://www.nice.org.uk/guidance/ng249/chapter/Recommendations
- BMC Geriatrics 2026, 2023 BRFSS falls (age ≥60):
  https://link.springer.com/article/10.1186/s12877-026-08091-5

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); text, figure and derived
aggregates CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data under their own terms; guideline text quoted briefly
for audit, full text at source links. See
[`LICENSES.md`](LICENSES.md).
