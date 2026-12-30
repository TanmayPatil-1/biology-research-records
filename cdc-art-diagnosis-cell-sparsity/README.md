# CDC ART diagnosis-stratified success-rate cells are mostly not percentages — and the 2023 file changed how "no cycles" is encoded — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. Not clinical guidance. Preliminary means internal checks
are incomplete; even this repository's "Settled" label means internal
re-run/audit gates only — neither status is peer review.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record
makes no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**Scope.** This record is about the published CDC dataset (the Socrata
API files named below) and downstream use of those files, plus a
historically documented consumer interface. It makes **no claim about
what the current CDC web app shows**: whether that app exposes
diagnosis-filtered rates was not verified here, and no present-tense
interface claim should be read into this record.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Words used](#words-used) · [Limits — read before citing](#limits--read-before-citing) ·
[Prior work](#prior-work) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

CDC publishes fertility-clinic success rates. ART (assisted reproductive
technology) here means treatments such as IVF. For the headline question
— live births per intended egg retrieval, for patients using their own
eggs — the table split only by age band is mostly plain percentages:
76.9% of its cells in 2023, and 84.0% for patients under 35.

The picture changes when the same published dataset is split by
diagnosis (for example endometriosis or male factor). Those
diagnosis-specific cells — 8 diagnoses × 4 age bands × 462 clinic
rowsets including one National row, 14,784 cells in 2023 — are a plain
percentage in only 18.8% of cells. Most of the rest are small fractions
or have a hidden (suppressed) count. That sparseness is **by design**:
CDC suppresses counts of 1–4 for privacy and shows a fraction instead
of a percentage when the denominator (the number of cycles the rate is
based on) is under 20. This record measures how sparse the cells are;
it does not allege concealment, and it says nothing about clinic
quality.

Two practical consequences follow. First, ranking clinics on those
diagnosis cells without reliability adjustment would largely rank
small-sample variation (prior work on unadjusted ART rankings:
Fertility & Sterility 2017, cited below); no such ranking or
misranking was traced here. Note 60.2% of reported diagnosis cells
do carry an exact numeric rate (plain percentage, exact fraction,
or a 0/* cell whose rate is exactly 0) — the problem is that every
fraction cell has denominator under 20, so small-sample variation,
not missingness, is the mechanism. Cells are also not cycles: most
cycles sit in larger clinics, so this is a clinic-ranking and
small-stratum sparsity result, not a claim that most patients'
rates are unpublished. Diagnosis pages
checked on 2026-12-30 on one downstream site instead ranked clinics by
estimated diagnosis volume, stating that CDC does not publish
per-diagnosis clinic success rates — while the Socrata Success Rates
file does publish them, mostly as fractions or suppressed cells.
Second, the 2023 file changed how "no cycles reported" is written, so
anyone combining years naively gets a jump that is an artifact of the
encoding, not of outcomes. No traced case of anyone actually being
misled by that encoding change was found; the risk described here is a
pipeline risk, not a documented harm.

## Key numbers

Headline question, patients using their own eggs, 2023 unless stated.
"Plain %" means the cell is shown as a percentage rather than a
fraction, a suppressed count, "N/A", or blank.

| Cut | Cells | Plain % |
|---|---:|---:|
| No diagnosis filter, all ages | 1,848 | 76.9% |
| Diagnosis-filtered (8 diagnoses) | 14,784 | 18.8% |
| Diagnosis-filtered, open clinics only | 13,696 | 19.1% |
| Diagnosis-filtered, excluding National row | 14,752 | 18.6% |
| All filters × ages | 16,632 | 25.2% |

| Diagnosis-filtered cells, 2023 | Share of 14,784 |
|---|---:|
| Plain percentage | 18.8% (24.5% of cells with any reported value) |
| Fraction with denominator under 20 | 57.9% |
| Fraction with a suppressed component | 46.0% |
| — of which suppressed numerator | 30.5% |
| No cycles ("N/A") | 18.5% |
| Blank | 4.8% |

Suppressed-component cells are a subset of fraction-form cells;
plain %, fraction-form, N/A, and blank are mutually exclusive.
"Reported" cells exclude no-cycle cells (N/A + blank; blank cells
carry the no-cycle footnote). Diagnosis filters overlap: a cycle
can carry more than one diagnosis. Fraction/suppressed forms are
classified by string form; denominator under 20 is CDC's stated
rule for printing fractions.

Plain-% share by diagnosis, 2023 (1,848 cells each):

| Diagnosis | Plain % | Plain % of reported |
|---|---:|---:|
| Uterine factor | 6.0% | 9.2% |
| Endometriosis | 8.4% | 11.5% |
| Recurrent pregnancy loss | 8.4% | 11.7% |
| Tubal factor | 14.8% | 18.1% |
| Unexplained factor | 16.5% | 24.6% |
| Ovulatory dysfunction | 17.2% | 22.0% |
| Diminished ovarian reserve | 38.3% | 43.9% |
| Male factor | 40.5% | 45.7% |
| No diagnosis filter (reference) | 76.9% | 81.3% |

The same gradient held in every year 2020–2023 (plain share of reported
cells: uterine factor 7.9% / 6.3% / 8.7% / 9.2% versus male factor
38.6% / 38.0% / 43.6% / 45.7%), in every age band (2023
plain-of-reported: uterine factor 8.4–9.8% across the four bands
versus male factor 29.4–62.6%), and at every clinic size. The
gradient is mechanical: diagnosis prevalence (nationally, uterine
factor intended retrievals are about one fifth of male factor's)
interacting with clinic size and the denominator-at-least-20 rule
for printing a percentage. Even at the 39 largest clinics (at
least 1,000 intended retrievals in 2022, the lagged size measure;
excluding the National row and rowsets without a 2022 size),
uterine-factor cells in 2023 were plain percentages in only 40.0%
of reported cells, versus 94.1% for male factor.

Encoding change in the 2023 file (released 2026-11-19):

| Quantity | 2022 | 2023 |
|---|---:|---:|
| "No cycles" written as | `0.0` | `"N/A"` / blank |
| All-filter headline-question cells with `data_value_num` = 0 | 76.3% | 0.6% |
| `cycle_count` column | present | absent |
| Age-band label example | `35-37` | `35–37` (en dash) |
| Naive mean of parseable cells | 19.4% | 29.5% |
| Mean corrected for no-cycle cells | 31.0% | 29.5% |

So a naive pooled average of parseable cells jumps +10.1 percentage
points (pp) in 2023 purely from the encoding. That mean is
unweighted, over parseable cells only (plain percentages plus
unsuppressed fractions), pooled across overlapping diagnosis
filters, ages, and rowsets including National — splice arithmetic,
not a population success rate; the no-cycle-corrected change
(31.0% to 29.5%) is a parseable-set composition change, not
evidence that success rates declined. The encoding change is
broader than no-cycle cells: in 2022 `data_value_num` is 0 for
every fraction-form cell as well as no-cycle cells (76.3% of
all-filter headline-question cells), while in 2023 it is null for
non-plain cells (0.6% zeros), so a naive `AVG(data_value_num)`
jumps 7.53 to 29.96 (+22.4 pp). The `cycle_count` absence and the
missing diagnosis filter in the companion Summary file (Socrata
`9tjt-seye` for 2023) were checked in both the Success Rates and
Summary files; the reproduction script regenerates the Success
Rates numbers.

## Figure

![Preliminary figure, not peer-reviewed. Panel A, share of 2023 cells shown as a plain percentage, by diagnosis filter, 1,848 cells each: uterine factor 6.0 percent, endometriosis 8.4 percent, recurrent pregnancy loss 8.4 percent, tubal factor 14.8 percent, unexplained factor 16.5 percent, ovulatory dysfunction 17.2 percent, diminished ovarian reserve 38.3 percent, male factor 40.5 percent, and the no-diagnosis-filter reference table 76.9 percent. Panel B, mean of parseable headline cells by year: the naive mean is 19.6 percent in 2020, 18.0 in 2021, 19.4 in 2022, and 29.5 in 2023; corrected for no-cycle cells it is 32.6 in 2020, 31.8 in 2021, 31.0 in 2022, and 29.5 in 2023. The naive series jumps in 2023 because no-cycle cells stopped being written as 0.0; the corrected series declines.](figures/fig1_cdc-art-diagnosis-cell-sparsity.png)

*Figure 1 (Preliminary, not peer-reviewed).* Every value in the figure
is also in the tables above and in
[`results/aggregates.csv`](results/aggregates.csv) /
[`results/aggregates.json`](results/aggregates.json); the figure is
never the only source of a number. Regenerate with
`python3 code/figure.py` (matplotlib), or as part of
`bash reproduce.sh`.

## Claim

> **Preliminary.** In CDC's published Socrata Success Rates files
> (reporting years 2020–2023), for the headline question "intended egg
> retrievals resulting in live-birth deliveries" among patients using
> their own eggs, diagnosis-filtered cells (8 diagnoses × 4 age bands ×
> clinic rowsets including one National row) were plain percentages in
> only 18.8% of 14,784 cells in 2023 (24.5% of cells with any reported
> value; 18.6% excluding the National row), versus 76.9% for the
> no-diagnosis-filter age table. 57.9% of diagnosis-filtered cells were
> fractions with denominators under 20 and 46.0% were fractions
> with a suppressed component (30.5% a suppressed numerator) —
> CDC's stated privacy/reliability rules, so the sparsity
> is by design and is quantified here, not alleged as concealment.
> Separately, the 2023 file changed the encoding of "no cycles
> reported" cells (from `0.0` in 2020–22 to `"N/A"`/blank in 2023),
> dropped the `cycle_count` column, and changed age-band labels to en
> dashes, so a naive pooled mean of parseable cells jumps +10.1 pp in
> 2023 (19.4% → 29.5%) while the no-cycle-corrected mean declines
> (31.0% → 29.5%). No traced victim of that encoding splice was found.

Downstream context, as accessed 2026-12-30: seven diagnosis pages
on fertilitymetrics.com (listed under Prior work; on 2022 data,
editorially reviewed 2026-04-30) ranked clinics by estimated
diagnosis volume while stating CDC does not publish per-diagnosis
clinic success rates; the Socrata Success Rates file does publish
them, in the sparse form above (the statement may reflect the
Summary file or app interface that site used). This is a
proxy-ranking vacuum, not traced harm or misranking. Downstream
drafts also use exactly the columns that changed: a 2025
AI-generated draft (not peer-reviewed) computed live births as
`Data_Value_num × Cycle_Count` on 2020–22 NASS data
(<https://papers.parallelscience.org/pdf/2508.00050>), a formula
already invalid before 2023 for other reasons, and a companion
draft extracts metrics from `Data_Value_num`
(<https://papers.parallelscience.org/pdf/2508.00051>); only the
first depends on the dropped `cycle_count`, and neither is a
traced splice victim. The 2023 adopters checked publish correct
national own-egg age rates (FertilityList,
<https://fertilitylist.com/guides/ivf-data-2023-what-changed/>;
The Fertility Record,
<https://fertilityrecord.com/research/ivf-in-2023/>; accessed
2026-12-30). The companion Summary file has no diagnosis filter.

Historical interface note only: CDC's 2020 report documented a
diagnosis filter in the consumer application of that time ("view
success rates for patients with a specific diagnosis by using the
filter function on the left"); the landing page as accessed
2026-12-30 does not mention one, and the app itself has not been
checked. That is the extent of the interface evidence here — check
the live app before making any present-day interface claim.

## Words used

- **ART:** assisted reproductive technology, such as IVF.
- **NASS:** CDC's National ART Surveillance System, the source system
  behind these files.
- **Socrata / API:** the public data platform (data.cdc.gov) and its
  programmatic query interface; the files here are queried server-side,
  grouped, so no clinic-level rows are downloaded.
- **Cell:** one combination of clinic rowset × diagnosis filter (or no
  filter) × age band, for the one headline question.
- **Plain percentage:** a cell shown as a percentage, as opposed to a
  small fraction, a suppressed count, "N/A", or blank.
- **Suppression:** CDC hides counts of 1–4 (shown as `*`) for privacy,
  and shows a fraction instead of a percentage when the denominator is
  under 20, for reliability. Both are stated CDC rules.
- **Denominator / numerator:** the cycles a rate is based on / the
  live-birth deliveries counted in it.
- **Splice:** joining data from before and after an encoding change as
  if nothing changed.
- **pp:** percentage points, the arithmetic difference of two
  percentages.
- **Preliminary / Settled:** this repository's status labels.
  Preliminary = not yet through all checking gates. Settled is not peer
  review, and this record is not Settled.

## Limits — read before citing

These limits are inseparable from the headline; quote them with it.

- **Preliminary.** Numbers may change as checking gates complete.
  Verify against the reproduction script before citing.
- **By design, not concealment.** Suppression (counts 1–4) and
  fractions (denominator under 20) are CDC's stated privacy/reliability
  rules. This record quantifies the resulting sparsity; it does not
  allege hiding, and it is not evidence about any clinic's quality.
- **Dataset and downstream scope only.** No claim is made about what
  the current CDC web app shows. The only interface evidence is
  historical (2020 report) plus a landing page, as accessed
  2026-12-30, that does not mention a diagnosis filter; the app
  itself was not checked.
- **No documented harm.** Nobody was shown to have been harmed or
  misranked on diagnosis cells, and no traced victim of the encoding
  splice was found. The downstream examples show exposure to the risk,
  not a realised error.
- **The main age table is readable.** It is 76.9% plain percentages;
  the sparsity claim is about diagnosis-filtered cells.
- **Sparsity is not worsening on this measure.** The fraction-form
  share of all-filter headline-question cells slightly improves,
  56.0% (2020) to 53.5% (2023); diagnosis-filtered cells are
  59.8% to 57.9% fraction-form over the same span (matched cut:
  57.9% fraction-form versus 18.8% plain in 2023).
- **One question, own eggs.** Only the headline intended-retrieval
  question for patients using their own eggs was counted. Other
  questions, donor-egg tables, and other years may differ.
- **Counts include one National rowset** in the 462 rowsets;
  excluding it changes the 2023 diagnosis plain-% share from 18.8% to
  18.6%. Clinic-size bins use 2022 `cycle_count` (the column is absent
  in 2023), applied contemporaneously for 2022 and lagged for 2023.
- **`data_value_num` was not dropped in 2023**; its zero-share
  collapsed (76.3% of all-filter headline-question cells in 2022,
  0.6% in 2023; the 2022 zeros are mostly fraction-form and
  no-cycle cells).
  `cycle_count` was dropped from the 2023 Success Rates and Summary
  files.
- **Manual checks are not regenerated.** The downstream-site, Summary
  file, and historical-interface observations were checked by hand on
  2026-12-30 and are dated as such; `reproduce.sh` regenerates the
  Success Rates aggregates and the figure only.

## Prior work

- CDC ART success rates and technical notes:
  <https://www.cdc.gov/art/success-rates/index.html> ·
  <https://www.cdc.gov/art/php/nass/technical-notes.html> ·
  <https://stacks.cdc.gov/view/cdc/148215/cdc_148215_DS1.pdf>
- Public datasets queried (data.cdc.gov Socrata):
  2020 `3x54-3thk` (<https://data.cdc.gov/resource/3x54-3thk.json>),
  2021 `ey8b-ejrf` (<https://data.cdc.gov/resource/ey8b-ejrf.json>),
  2022 `6b72-bttu` (<https://data.cdc.gov/resource/6b72-bttu.json>),
  2023 `cchw-gdwa` (<https://data.cdc.gov/resource/cchw-gdwa.json>).
- Downstream diagnosis pages accessed 2026-12-30 (2022 data,
  reviewed 2026-04-30):
  <https://fertilitymetrics.com/diagnosis/endometriosis/> ·
  <https://fertilitymetrics.com/diagnosis/unexplained-infertility/> ·
  <https://fertilitymetrics.com/diagnosis/male-factor-infertility/> ·
  <https://fertilitymetrics.com/diagnosis/uterine-factor-infertility/> ·
  <https://fertilitymetrics.com/diagnosis/tubal-factor-infertility/> ·
  <https://fertilitymetrics.com/diagnosis/ovulatory-dysfunction/> ·
  <https://fertilitymetrics.com/diagnosis/diminished-ovarian-reserve/>
- Downstream AI-generated drafts using the changed columns
  (not peer-reviewed): <https://papers.parallelscience.org/pdf/2508.00050> ·
  <https://papers.parallelscience.org/pdf/2508.00051>
- Prior work on clinic-ranking instability and reliability adjustment:
  Fertility & Sterility 2017,
  <https://www.fertstert.org/article/S0015-0282(17)30562-9/fulltext>

No claim of being first, a discovery, or priority is made; CDC
publishes the suppression and fraction rules this record counts the
consequences of.

## Reproduction

```bash
bash reproduce.sh
```

One command. It runs server-side grouped queries against the public
CDC Socrata datasets listed above, rewrites
[`results/aggregates.json`](results/aggregates.json) and
[`results/aggregates.csv`](results/aggregates.csv), and rebuilds
Figure 1. Requires python3 (standard library) plus matplotlib for the
figure step. Grouped counts are downloaded and held in memory; only
aggregates are written or redistributed (clinic-size bins are
computed in memory from grouped counts and only bin aggregates are
written). Re-pull date for this record: 2026-12-30.

Parsing note: `"N/A"` contains a slash and must not be counted as a
fraction; the script classifies it as a no-cycles cell before testing
for fractions. Pre-2023 no-cycle cells are encoded `0.0` with a
footnote and are removed from the corrected plain count and mean.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): counting code, figure, and drafting were AI-assisted;
responsibility for the work is Tanmay Patil's. Independent re-pulls on
2026-12-30 replicated the aggregates exactly across two rounds.
Earlier errors were found and corrected before this record: a
fraction-share figure that counted `"N/A"` as a fraction (corrected
share 53.5% for all-filter headline-question cells in 2023;
the matched diagnosis-filtered fraction share is 57.9%), a claim that
`data_value_num` was dropped in 2023 (it was not; its zero-share
collapsed), and clinic counts that did not flag the included National
rowset. This record remains Preliminary; checking gates are not all
complete.

## How to cite

Patil T. CDC ART diagnosis-stratified success-rate cells are mostly not
percentages — and the 2023 file changed how "no cycles" is encoded —
Preliminary. Biology Research Records, Preliminary record, 2026-12-30.
<https://github.com/TanmayPatil-1/biology-research-records> — cite the
version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT (`LICENSE-MIT`). Notes, figures, and aggregate results:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). CDC ART/NASS data are U.S. federal
public-domain data, queried at reproduction time and not redistributed
here.
