# AGQ030 hay fever: four routing eras, three denominators, one wording change — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

> **Status: Preliminary.** Research record / working analysis,
> 2026-12-30. **Not peer-reviewed. Not clinical guidance.**
> The literature census below found **15 codable papers (the pre-set
> floor, met exactly)**: naive handling in **9 of 9 classifiable papers
> (100%; Wilson 95% CI 70.1–100%), i.e. 9 of 15 codable papers (60.0%),
> with 6 unstated papers excluded from the classifiable denominator —
> unstated is not misuse.** No naive prevalence-trend paper was found;
> the naive receipts are pooled cohort/covariate/exposure composition.
> Do not quote the census share without those qualifiers.
>
> **Preliminary vs Settled:** in this collection, *Settled* means a record
> has passed an independent re-run from source data, an audit of its written
> claims against its results files, any record-specific gates, and a logged
> promotion. **Settled is not peer review**, and neither label is peer
> review. This record is Preliminary, not Settled. Status does not transfer
> or inherit through citation, grouping, or linking.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
See the [AI-use disclosure](#ai-use-disclosure).
This record makes no first, discovery, or priority claim.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Literature census](#literature-census) · [Methods](#methods) ·
[Limitations](#limitations-read-before-citing) · [Glossary](#glossary) ·
[Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES is a large U.S. health survey. One of its variables, **AGQ030**,
is labelled "episode of hay fever in the past 12 months". The label
stayed the same, but one NHANES variable, AGQ030, was routed to three
different denominators across four eras under the same name: only
people ever told they had hay fever (2005–06), all participants age 1+
(2007–12), only people with current asthma — ever told they had asthma
and still have it (2013–18) — and all participants age 1+ again
(2019–20 and 2021–23).

In the 2019–20 questionnaire the item itself changed from "had an
episode of hay fever" in the past 12 months to "been told by a doctor
or other health professional that you had hay fever or seasonal
allergies" in the past 12 months, while the P_MCQ and MCQ_L codebooks
and the 2021–23 variable list still print the old "episode" wording.

So a chart that follows AGQ030 across these years is dominated by
*who was asked* and how the question was worded; it is not
interpretable as a hay-fever trend. Depending on how missing answers
are handled, the same variable reads 59.29% in 2005–06 or 5.99% in
2005–06, and 24.50% in 2017–18 or 2.16% in 2017–18 (see Key numbers).
Barred headlines: "hay fever fell 59%→16%", "rose eight-fold after
2018" — both compare different denominators (and, after 2018,
different wording).

We also checked how published papers handled this. In a purposive,
search-bounded census of **15 codable papers** that pooled or trended
AGQ030 (or a hay-fever item/composite including it) across one of
these changes, **9 were naive, 0 harmonised, 0 acknowledged-only, and
6 could not be classified** from the accessible text — naive handling
in 9 of 9 classifiable papers (100%; Wilson 95% CI 70.1–100%), i.e.
9 of 15 codable papers (60.0%), with 6 unstated papers excluded from
the classifiable denominator; unstated is not misuse. No naive
prevalence-trend paper was found; the naive receipts are pooled
cohort/covariate/exposure composition. Cross-boundary pooling was
uncommon in the papers retrieved by this search; within the 15 codable
cross-boundary papers, naive handling was the modal — in fact the only
— classifiable code. This census describes this small purposive
sample, not the whole literature.

Usable approaches: report each routing/wording era separately with
its denominator named; restrict trend claims to a single era (2007–12
episode wording, or 2019+ told-diagnosis wording, not both); or
estimate a gate-conditional quantity (e.g. episode share among people
with current asthma) in every era by restricting all eras to that
group. Labelling alone does not make pooled cross-era estimates
comparable. Note that restricting to an *ever*-asthma cohort does not
harmonise 2011–18: former asthmatics were asked in 2011–12 and
skipped in 2013–18; only a current-asthma restriction is
denominator-consistent.

The routing gates and the 2019 wording are documented in NCHS
questionnaires/codebooks (links below); what this record adds is the
quantified sawtooth under both naive codings, the explicit
codebook-vs-questionnaire wording discrepancy, and the uptake census.
No discovery or priority claim is made. The gate is recoverable from
the AGQ010/MCQ010/MCQ035 skip columns in the codebooks; NCHS documents
the routing but, in the documents checked, does not warn that AGQ030
denominators or wording change across eras.

## Key numbers

Age 1+, interview weights, Taylor-linearised standard errors (SEs).
Full aggregates: [`results/aggregates.csv`](results/aggregates.csv);
machine-readable summary: [`results/results.json`](results/results.json).

| Cycle | Who was asked | Yes % among yes/no respondents (SE) | Yes % of all age-1+ participants, counting skipped/refused/don't-know as not-yes (SE) |
|---|---|---:|---:|
| 2005–06 | Ever hay fever only | 59.29 (3.49) | 5.99 (0.55) |
| 2007–08 | All age 1+ | 15.71 (0.82) | 15.61 (0.82) |
| 2009–10 | All age 1+ | 14.44 (0.69) | 14.39 (0.69) |
| 2011–12 | All age 1+ | 16.80 (0.83) | 16.75 (0.82) |
| 2013–14 | Current asthma only (MCQ010=Yes and MCQ035=Yes) | 32.68 (1.87) | 3.06 (0.17) |
| 2015–16 | Current asthma only (MCQ010=Yes and MCQ035=Yes) | 30.76 (2.61) | 2.83 (0.26) |
| 2017–18 | Current asthma only (MCQ010=Yes and MCQ035=Yes) | 24.50 (1.78) | 2.16 (0.20) |
| 2021–23 | All age 1+; wording = told hay fever / seasonal allergies | 17.98 (0.64) | 17.97 (0.64) |

Both columns jump at exactly the years the group asked changed. That
jump is the survey design, not evidence hay fever rose or fell.
Population past-year hay-fever episode prevalence is not identified
(cannot be estimated) in the gated eras from public files; the
not-yes coding in gated eras estimates the joint share P(in gate and
yes), not population prevalence.

Consistency checks: among people with current asthma in 2021–23 the
told-diagnosis yes share was 41.28% (SE 1.90, n=1,218), and among
people who had never been told they had asthma it was 14.42%
(SE 0.74, n=9,774) — so in gated eras, skipped respondents cannot be
assumed to be "no". No trend across eras is claimed; the 2021–23
wording differs from the gated-era episode wording. The 2017–Mar 2020
pre-pandemic file also mixes gated 2017–18 with ungated 2019–20
respondents, and the two wordings, under one label.

Literature census (15 codable, floor met exactly; see Methods for
coding and second-coding status):

| Handling of the change | Papers | Meaning |
|---|---:|---|
| Naive | 9 | Pooled/trended across a change with no handling found |
| Harmonised | 0 | Handled cleanly — none found in this census |
| Acknowledged-only | 0 | Mentioned the change but pooled anyway — none found |
| Unstated | 6 | Handling not determinable — **not counted as misuse** |
| **Total codable** | **15** | Classifiable (unstated excluded) = 9; naive = 9/9 = 100% (Wilson 95% CI 70.1–100%); 60.0% of codable |

## Figure

![Preliminary line chart, not peer-reviewed. AGQ030 yes share by NHANES cycle under two naive codings. Among those asked (nonmissing-only): 59.29 percent in 2005-06 when only people ever told they had hay fever were asked, 15.71 in 2007-08, 14.44 in 2009-10 and 16.80 in 2011-12 when all participants age 1+ were asked, 32.68 in 2013-14, 30.76 in 2015-16 and 24.50 in 2017-18 when only people with current asthma (ever told they had asthma and still have it) were asked, and 17.98 in 2021-23 when all participants age 1+ were asked with told-diagnosis wording. Counting not-asked as no (missing-as-no): 5.99, 15.61, 14.39, 16.75, 3.06, 2.83, 2.16 and 17.97 percent in the same cycles. The two lines jump in opposite directions at each change in who was asked; neither line is a hay-fever trend.](figures/fig1_agq030-hay-fever-splice-uptake.svg)

*Figure 1 (Preliminary, not peer-reviewed).* Every value is also in the
table above and in `results/aggregates.csv`; the figure is never the
only source of a number. The same alt text is in
[`figures/fig1_alt-text.txt`](figures/fig1_alt-text.txt), with a
text-only version in [`figures/README.md`](figures/README.md).
Regenerate with `python3 code/make_figure.py`.

## Claim

One NHANES variable, AGQ030, was routed to three different
denominators across four eras under the same name (ever hay fever
only 2005–06; all age 1+ 2007–12; current asthma only 2013–18; all
age 1+ again 2019+), and in 2019 the question changed from having an
episode to having been told by a doctor you had hay fever or seasonal
allergies, while the codebooks still print the old "episode" wording.
Any trend or pooled cohort that follows AGQ030 across these eras
without handling the gate is dominated by who was asked. In a
purposive, search-bounded census of 15 codable cross-boundary papers
(pre-set floor met exactly), naive handling was found in 9 of 9
classifiable papers (100%; Wilson 95% CI 70.1–100%), i.e. 9 of 15
codable papers (60.0%), with 6 unstated papers excluded from the
classifiable denominator — unstated is not misuse. No naive
prevalence-trend paper was found; the naive receipts are pooled
cohort/covariate/exposure composition. The point estimate and its CI
lower bound sit above the pre-stated ≥1/3 promotion threshold, but
the census is purposive and small, and blind second coding of the
final 15 is owed before any Settled promotion.

## Literature census

Purposive, search-bounded census; eligibility and codes were
pre-stated (see [`PRESTATE.md`](PRESTATE.md)). Full table with a URL
and coding evidence per paper:
[`results/census.csv`](results/census.csv).

- Naive receipts are pooled cohort/covariate composition changes,
  including three papers whose "unknown" hay-fever category is large
  (~42% in two; 94.33% in one, where unknown is 100% of non-asthma
  participants and 47.75% of asthma participants), consistent with
  gated-era skipping (skipped = never- or former-asthma in 2013–18)
  entering the pooled data as "unknown". An "unknown" category is not
  harmonisation.
- Two papers initially coded harmonised-by-restriction were recoded
  naive on definition verification: both restricted to an
  *ever*-asthma cohort, which does not reproduce the 2013–18
  current-asthma gate (former asthmatics asked in 2011–12, skipped in
  2013–18), and neither stated any gate handling. If they are instead
  coded unstated, naive is 7/7 classifiable; if coded harmonised as
  originally, naive is 7/9 = 77.8%. The ≥1/3 conclusion does not
  depend on this adjudication.
- No paper was coded acknowledged-only in this census; this is a
  search-bounded statement, not a priority claim, and
  restriction/unknown-category handling may reflect implicit
  awareness.
- Sensitivities (all still at or above one-third naive of
  classifiable): recoding the three unknown-category papers as
  acknowledged-only gives 6/9 = 66.7%; excluding the composite paper
  gives 8/8; if all 6 unstated papers resolved harmonised or
  acknowledged, naive would be 9/15 = 60.0%. The census floor is
  fragile: excluding the descriptive-only paper (id 14) or the
  definition-unverified unstated paper (id 15) drops the census to
  14 codable, below the floor, without changing the naive share
  materially.

## Methods

- **Recomputation:** public CDC/NCHS NHANES files, age 1+, interview
  weights (`WTINT2YR`), Taylor-linearised SEs over strata/PSU
  (`SDMVSTRA` × `SDMVPSU`). "Among yes/no respondents" = yes share
  among nonmissing AGQ030 answers; "counting skipped/refused/
  don't-know as not-yes" = yes share among everyone age 1+.
  Aggregates only are packaged; no participant-level data are
  redistributed. An independent fresh-download re-run matched every
  aggregate cell exactly.
- **Census:** codable = a paper pooling/trending AGQ030 (or a
  hay-fever episode item/composite including it) across a
  denominator/wording boundary. Codes: naive / harmonised /
  acknowledged-only / unstated. Unstated ≠ misuse and is excluded
  from the classifiable denominator; acknowledged-but-pooled would be
  excluded from the promotion numerator (none found). Searches were
  run on 2026-12-30 in PubMed Central and web indexes for NHANES
  papers pooling hay-fever items across cycles, actively seeking
  harmonised/acknowledged examples; single-era papers, NHIS papers,
  and papers with no hay-fever variable were excluded. This was a
  purposive, full-text-available-biased census, not a systematic
  review, and query-by-query yield was not retained — a stated
  limitation. An independent second coder, blind to the original
  per-paper codes, agreed 13/13 on the original census; coordinator
  adjudication then recoded ids 7–8 (above) and verified additions
  14–15 from primary/abstract text. Blind second coding of the final
  15 is owed before Settled (see [`GATES.md`](GATES.md)).
- **Sources:** NHANES codebooks/questionnaires via CDC/NCHS, e.g.
  [AGQ_D 2005](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AGQ_D.htm),
  [MCQ_H 2013](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MCQ_H.htm),
  [P_MCQ 2017–Mar 2020](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_MCQ.htm),
  [MCQ_L 2021–23](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/MCQ_L.htm),
  [MCQ_K questionnaire 2019–20](https://wwwn.cdc.gov/nchs/data/nhanes/public/2019/questionnaires/MCQ_K.pdf),
  [MCQ-L questionnaire 2021–23](https://wwwn.cdc.gov/nchs/data/nhanes/public/2021/questionnaires/MCQ-L-508.pdf).
  Census paper URLs are in `results/census.csv`; provenance in
  [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md).

## Limitations (read before citing)

- **Small purposive census; floor met exactly.** 15 codable meets the
  pre-set ≥15 floor with no margin, coding is purposive with
  full-text-available bias, and the search frame is not fully
  reproducible. Blind second coding of the final 15 and resolution of
  unstated papers are owed before any Settled promotion. Counts may
  change.
- **No naive trend receipt.** Receipts are pooled covariate/cohort
  composition, not a published naive prevalence trend. Do not cite
  this record as showing published hay-fever trends are wrong.
- **Composition/definition effect only** — no biological trend claim.
  Denominator and wording changes are confounded with era, including
  the COVID period for 2021–23.
- Self/proxy report; age 1+ includes proxy child reports. Codebook
  target "1–150 years" does not state the gate; the gate is
  recoverable from the AGQ010/MCQ010/MCQ035 skip columns.
- Inconsistency is not fraud. Nothing here accuses any paper's
  authors of misconduct.

## Glossary

- **NHANES** — National Health and Nutrition Examination Survey, a
  recurring U.S. population health survey run by NCHS/CDC.
- **AGQ030** — the NHANES variable labelled "episode of hay fever in
  the past 12 months" (wording changed in 2019; see above).
- **Gate / denominator** — the subgroup actually asked a question.
  Changing the gate changes the denominator even if the variable name
  stays the same.
- **Splice** — joining numbers from before and after a question/gate
  change into one series, as if nothing changed.
- **Nonmissing-only** — yes share among people who were asked and
  answered yes/no. **Missing-as-no** — yes share counting everyone
  not asked (or refused/don't-know) as not-yes.
- **Codable / classifiable** — codable papers meet the census
  eligibility rule; classifiable papers are those whose handling could
  be coded (naive + harmonised + acknowledged-only). Unstated papers
  are codable but not classifiable, and are never counted as misuse.
- **Naive / harmonised / acknowledged-only / unstated** — the census
  codes defined in Methods and Key numbers.
- **Standard error (SE)** — sampling uncertainty around an estimate;
  larger means less precise. **Taylor linearisation** is the standard
  method for SEs in NHANES's clustered, weighted design.
- **Interview weights** — survey weights scaling respondents up to
  represent the U.S. population.
- **Preliminary / Settled** — this collection's status labels (see
  banner). Neither means peer-reviewed.

## Reproduction

```bash
bash reproduce.sh
```

One command: downloads the public NHANES files to a temporary scratch
folder (deleted on exit; only aggregates are retained), recomputes
[`results/aggregates.csv`](results/aggregates.csv), regenerates
Figure 1, and runs headline asserts that fail loudly if the packaged
numbers do not match this README. Requires Python 3 with the packages
in [`requirements.txt`](requirements.txt). The census is manual coding
(`results/census.csv`) and is not regenerated by the script. To check
the packaged numbers without downloading anything:
`python3 code/check_headlines.py`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): candidate generation, census coding, analysis code,
figure, and drafting were AI-assisted; responsibility for the work is
Tanmay Patil's. Census coding was second-coded as described in
Methods, with blind second coding of the final 15 owed before
Settled. Not peer-reviewed; not clinical guidance. Settled, if
reached, would still not be peer review. See also
[`AI-DISCLOSURE.md`](AI-DISCLOSURE.md).

## How to cite

Patil T. AGQ030 hay fever: four routing eras, three denominators, one
wording change — Preliminary. Biology Research Records, Preliminary
record, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/agq030-hay-fever-splice-uptake
— cite the version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and aggregate
results: CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)).
NHANES data are public CDC/NCHS data, downloaded at reproduction time,
subject to NCHS data-use terms, and not redistributed here; cite NHANES.
Census entries summarise published papers; URLs link to the originals.
