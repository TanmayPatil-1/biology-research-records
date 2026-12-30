# NHANES arthritis type: the 1/2 code swap in 2011 — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

> **Status: Preliminary.** Research record / working analysis,
> 2026-12-30. **Not peer-reviewed. Not clinical guidance.**
> In a census of **32 codable papers** pooling arthritis type
> across the 2011 change, **15 stated a naive single-code
> definition and 1 stated an explicit era remap — 15 of 16
> classifiable papers (93.8%), i.e. 15 of 32 codable (46.9%),
> with 14 unstated and 2 acknowledged-only papers excluded
> from the classifiable denominator.** That 93.8% is a
> *stated-definition* share in a frame enriched for papers
> that name the survey variable — **not** a misuse rate for
> the literature, and unstated is not misuse. Do not quote
> it without those qualifiers.
>
> **Preliminary vs Settled:** in this collection, *Settled*
> means a record has passed an independent re-run from
> source data, an audit of its written claims against its
> results files, any record-specific gates, and a logged
> promotion. **Settled is not peer review**, and neither
> label is peer review. This record is Preliminary, not
> Settled. Status does not transfer or inherit through
> citation, grouping, or linking.
>
> **Signature audit (read with the census):** all 15
> naive-stated papers were checked against their reported
> RA/OA counts. **1 is a proven implemented swap** (exact
> retained-pool count match), 5 lean swap (one 3-paper
> duplicate cohort, so 1–4 of 13 cohorts proven-or-lean),
> 5 are strong/proven correct label-recodes, 2 lean
> correct, and 2 are indeterminate. The majority of
> checkable naive-stated papers implemented correctly
> despite the wording — implemented harm is a minority
> but real, and undetectable from methods text alone.
> Implemented-swap range: 1–6 of 15 papers, never 93.8%.
> Dual-coding of all 32 (32/32 agreement, blind imperfect,
> disclosed) and a fresh-download rerun (all headline
> cells MATCH) are done; remaining gates in
> [`GATES.md`](GATES.md).

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
See the [AI-use disclosure](#ai-use-disclosure).
This record makes no first, discovery, or priority claim.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) ·
[Claim](#claim) · [Literature census](#literature-census) ·
[Methods](#methods) · [Limitations](#limitations-read-before-citing) ·
[Glossary](#glossary) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES is a large U.S. health survey. Adults who said a
doctor had told them they had arthritis were asked:
"Which type of arthritis was it?" The answer options
include rheumatoid arthritis (RA) and osteoarthritis (OA).

In 2011 the **number codes for the two main answers
swapped**. Before 2011, code 1 meant rheumatoid and code 2
meant osteoarthritis. From 2011 on, code 1 means
osteoarthritis (now labelled "osteoarthritis or
degenerative arthritis") and code 2 means rheumatoid.
The order the options were read out flipped at the same
time, and the osteoarthritis label got longer. Those three
changes are bundled together and cannot be separated in
these data.

So any analysis that pools years from both sides of 2011
and applies one code map to all of them silently swaps
RA and OA in one era. Applied naively, the share of
adults coded "1" jumps from 3.85% in 2009–10 to 11.34%
in 2011–12 — a manufactured jump, not a disease trend.
Read by label instead (harmonised), rheumatoid arthritis
is flat: 3.85% → 3.62% of adults. Even the harmonised
osteoarthritis series steps up at 2011 (age-adjusted
9.26% → 12.03%) while "don't know" answers fall
(8.40% → 5.90%), so that step cannot be read as a clean
osteoarthritis trend either; the true change is only
bounded, +0.27 to +2.77 percentage points (see Key
numbers).

We also checked how published papers stated their
definitions. Of 32 codable papers pooling across 2011,
15 stated a naive single-code definition, 1 stated an
explicit era remap, 2 acknowledged a difference without
giving a map, and 14 did not state a code map at all —
naive in 15 of 16 classifiable papers (93.8%), i.e. 15
of 32 codable (46.9%), in a frame enriched for papers
that name the survey variable. A stated naive definition
is not proof the analysis itself swapped the labels
(recoding by label would auto-correct it), and papers
that state no map may have done it correctly. Checking
the 15 naive-stated papers' own counts confirms that:
1 proven implemented swap, 5 lean swap (including one
3-paper duplicate cohort), 5 strong correct, 2 lean
correct, 2 indeterminate — most checkable papers did it
right despite writing a single-code definition, but at
least one published analysis really did swap pre-2011
RA and OA. Barred
headlines: "93.8% of papers misused the codes",
"rheumatoid arthritis tripled in 2011", "osteoarthritis
rose 2.77 points in 2011" — all three drop qualifiers
that change the meaning.

Usable approach: remap by era (pre-2011: 1=RA, 2=OA;
2011+: 1=OA, 2=RA), or restrict to one era, and treat
any 2010→2011 step in OA or "don't know" as a
question-design discontinuity, not biology. CDC noted
the change once, cryptically, in the 2011–12 codebook
("Response categories have changed without changing the
question") without spelling out that codes 1 and 2
reversed. What this record adds is the quantified trap,
the flat harmonised RA series, the bounded OA step, and
the stated-definition census. No discovery or priority
claim is made.

## Key numbers

Adults age 20+, interview weights, Taylor-linearised
standard errors (SEs). Full aggregates:
[`results/aggregates.csv`](results/aggregates.csv);
machine-readable summary:
[`results/results.json`](results/results.json).
Never quote a number without its denominator.

Adult-population share (denominator: adults 20+ who
answered the arthritis question):

| Measure | 2009–10 % (SE) | 2011–12 % (SE) |
|---|---:|---:|
| Naive code 1, one map | 3.85 (0.27) | 11.34 (0.72) |
| Harmonised RA (by label) | 3.85 (0.27) | 3.62 (0.36) |
| Harmonised OA, age-adj. | 9.26 | 12.03 |
| Don't know, age-adj. | 8.40 | 5.90 |

Conditional share (denominator: adults who said they had
arthritis, including don't-know/refused; weighted):

| Measure | 2009–10 % | 2011–12 % |
|---|---:|---:|
| Naive code 1, one map | 16.11 | 49.38 |
| Harmonised RA (by label) | 16.11 | 15.77 |

- The naive jump (+7.50 points of adults) is the code
  swap. Harmonised RA does not jump.
- Harmonised OA age-adjusted rises +2.77 points in one
  cycle while don't-know falls −2.50 and "other" falls
  −1.45; the don't-know + other decline equals 143% of
  the OA rise. The OA change is therefore only bounded:
  **+0.27 to +2.77 percentage points**, not a point
  estimate. Code swap, option-order flip, and the longer
  OA label are bundled inseparably, so no part of the
  step is identified as biology — and placebo steps also
  bar claiming the whole step is artefact.
- Older unweighted conditional counts (18.9% → 42.2%)
  are superseded by the weighted row above; do not mix
  the two.

Literature census (32 codable: 30 full-text, 2 abstract;
see Methods for frame and coding):

| Stated definition | Papers | Share |
|---|---:|---|
| Naive single code | 15 | 46.9% of codable |
| Harmonised era remap | 1 | 3.1% of codable |
| Acknowledged-only | 2 | 6.3% of codable |
| Unstated (not misuse) | 14 | 43.8% of codable |
| **Total codable** | **32** | Classifiable = 16; naive = 15/16 = 93.8% stated-definition, frame-enriched |

## Figure

![Preliminary bar chart, not peer-reviewed. Adult-population share in NHANES 2009-10 versus 2011-12. Naive code 1 under one map: 3.85 percent then 11.34 percent, a manufactured jump from the 2011 code swap. Harmonised rheumatoid arthritis read by label: 3.85 percent then 3.62 percent, flat. Age-adjusted harmonised osteoarthritis: 9.26 then 12.03 percent, while age-adjusted don't-know falls 8.40 to 5.90 percent, so the osteoarthritis step is bounded, plus 0.27 to plus 2.77 percentage points, not a clean trend.](figures/fig1_arthritis-type-code-swap.svg)

*Figure 1 (Preliminary, not peer-reviewed).* Every value
is also in the tables above and in
`results/aggregates.csv`; the figure is never the only
source of a number. The same alt text is in
[`figures/fig1_alt-text.txt`](figures/fig1_alt-text.txt),
with a text-only version in
[`figures/README.md`](figures/README.md).
Regenerate with `python3 code/make_figure.py`.

## Claim

The NHANES arthritis-type item changed variable
(MCQ190 → MCQ191 → MCQ195) and reversed its RA/OA code
values in 2011–12 (pre-2011: 1=rheumatoid,
2=osteoarthritis; 2011+: 1=osteoarthritis/degenerative,
2=rheumatoid), with the option order flipping and the
OA label expanding at the same time. Pooling across
2011 under one code map swaps RA and OA in one era:
naive code-1 adult share 3.85% (2009–10) → 11.34%
(2011–12), while harmonised RA is flat, 3.85% → 3.62%.
Even harmonised OA steps at the splice (age-adjusted
9.26% → 12.03%) as don't-know falls (8.40% → 5.90%);
that change is bounded at +0.27 to +2.77 percentage
points, not point-identified. In a census of 32 codable
papers pooling across the splice, stated definitions
were naive in 15, harmonised in 1, acknowledged-only
in 2, and unstated in 14 — 15 of 16 classifiable
(93.8%) naive as stated, in a variable-naming-enriched
frame; this measures stated definitions, not
implemented misuse, and unstated is not misuse.

## Literature census

Frame: Europe PMC variable-naming union ("MCQ195" /
"MCQ191" / "MCQ190" AND NHANES, 47 screened; 26 codable:
14 naive / 0 harmonised / 2 acknowledged-only /
10 unstated) plus a legacy/question-text stratum
(6 codable: 1 / 1 / 0 / 4). Inclusion: pools both sides
of the 2011 splice and reports RA/OA by type. Full
per-paper table with URLs:
[`results/census.csv`](results/census.csv).

- Sensitivities (mirror-naive recoded unstated,
  duplicate-cohort collapse, abstract-only exclusion)
  keep naive at ≥91.7% of classifiable and ≥39.3% of
  codable — always as a stated-definition share in this
  enriched frame, never as misuse prevalence. Correct
  label-recoders, if any, hide inside the 43.8% unstated.
- Innocent explanations are strong and mostly true:
  recoding by label auto-corrects a naive-sounding
  methods sentence, and papers naming only MCQ195 may
  have dropped pre-2011 cycles (mislabelled years ≠
  identity swap). Only 2 of the 15 naive-stated papers
  state an explicit single numeric code across the
  splice; 13 name one variable plus label selection, so
  the 15:1 stated ratio partly measures writing style.
- **Signature audit of all 15 naive-stated papers**
  (reported RA/OA n, shares, RA:OA ratio and era splits
  vs harmonised and naive predictions): 1 proven swap —
  Li et al. 2026 RA–gout (doi:10.1186/s13075-026-03746-5),
  whose retained pool 27,402 equals no-arthritis 25,225
  + naive code-2 pool 2,177 exactly (harmonised predicts
  27,019), so its pre-2011 "RA" is true OA; 5 lean swap
  (a 3-paper duplicate OA cohort counted once, plus two
  RA papers); 5 strong/proven correct; 2 lean correct;
  2 indeterminate. Implemented range 1–6/15 papers,
  1–4/13 cohorts. Inconsistency is not fraud; no author
  misconduct is alleged.
- Dual-coding: independent second coding of all 32
  reproduced 15/1/2/14 exactly (32/32 agreement,
  κ=1.00); blindness was imperfect (aggregate margins
  were known before coding, disclosed), and 17/32 were
  source-verified at publisher/PMC/PubMed with zero
  flips, the rest excerpt-verified. This evidences
  scheme reproducibility, not fully blind replication.
- Prior art (12 searches, 2026-12-30): CDC codebooks
  show each era's codes and the MCQ_G footnote says
  "Response categories have changed…" without spelling
  out the 1/2 reversal or giving a crosswalk; Foster et
  al. 2025 (CDC) notes subtype items differed, no test;
  Fu et al. explicitly remapped (MCQ191=1 / MCQ195=2),
  proving prior knowledge. No prior quantification of
  the distortion, uptake census, or DK discontinuity
  was found in the literature searched — novelty is
  quantification/census only, never discovery.

## Methods

- **Recomputation:** public CDC/NCHS NHANES files,
  adults 20+, interview weights, Taylor-linearised SEs
  over strata/PSU. Two denominators, never mixed:
  adult-population share and conditional share among
  arthritis respondents including don't-know/refused.
  Aggregates only are packaged; no participant-level
  data are redistributed. An independent fresh-download
  rerun from CDC (2009–10, 2011–12, plus 2017–Mar 2020
  age standard) reproduced every headline cell exactly
  (naive 3.8451%→11.3448%, harmonised RA →3.6238%,
  age-adjusted OA 9.2592%→12.0320%, DK 8.4041%→5.9042%,
  conditional 16.1117%→49.3786%, OA bounds +0.27 to
  +2.77pp); unweighted counts match codebook frequencies
  exactly. Earlier cycles in the packaged series were
  not re-downloaded in that rerun.
- **Census:** stated-definition coding of papers pooling
  across the 2011 splice (frame and rules above).
  Unstated ≠ misuse and is excluded from the
  classifiable denominator.
- **Sources:** NHANES codebooks via CDC/NCHS:
  [MCQ_F 2009–10](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/MCQ_F.htm),
  [MCQ_G 2011–12](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MCQ_G.htm),
  [P_MCQ 2017–Mar 2020](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_MCQ.htm),
  [MCQ_L 2021–23](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/MCQ_L.htm).
  Census paper URLs are in `results/census.csv`;
  provenance in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md).

## Limitations (read before citing)

- **93.8% is stated-definition, frame-enriched.** It is
  not misuse prevalence, not implemented-swap prevalence,
  and not a literature-wide rate; the signature audit
  puts implemented swap at 1–6/15 naive-stated papers
  with a correct majority. Remaining gates (full source
  verification of all 32, fully blind coding, external
  review) are in [`GATES.md`](GATES.md).
- **OA step is bounded, not identified:** +0.27 to
  +2.77 points. Code swap, order flip, and label
  expansion are bundled; neither "OA jumped" nor "the
  whole step is artefact" is supported.
- Self-reported doctor diagnosis; RA/OA self-report is
  noisy in both eras. Psoriatic arthritis enters as
  code 3 in 2009–10 (other moves 3→4), a second
  collision under naive pooling before 2009.
- Inconsistency is not fraud. Nothing here accuses any
  paper's authors of misconduct.

## Glossary

- **NHANES** — National Health and Nutrition Examination
  Survey, a recurring U.S. population health survey run
  by NCHS/CDC.
- **RA / OA** — rheumatoid arthritis / osteoarthritis.
- **MCQ190 / MCQ191 / MCQ195** — the NHANES variable
  names for "which type of arthritis was it?" before
  2009, in 2009–10, and from 2011 on.
- **Code swap / splice** — the 2011 reversal of codes
  1 and 2; joining pre- and post-2011 numbers as if
  nothing changed.
- **Naive / harmonised** — applying one code map across
  the splice, vs remapping by era so labels match.
  **Acknowledged-only** — noting a difference without a
  map. **Unstated** — no map stated; not misuse.
- **Codable / classifiable** — codable papers meet the
  census eligibility rule; classifiable papers stated a
  naive or harmonised definition (16 of 32 here).
- **DK** — "don't know" answer. **pp** — percentage
  points. **SE** — standard error, sampling uncertainty.
- **Taylor linearisation** — the standard method for SEs
  in NHANES's clustered, weighted design.
- **Preliminary / Settled** — this collection's status
  labels (see banner). Neither means peer-reviewed.

## Reproduction

```bash
bash reproduce.sh
```

One command: downloads the public NHANES files to a
temporary scratch folder (deleted on exit; only
aggregates are retained), recomputes
`results/aggregates.csv`, regenerates Figure 1, and
runs headline asserts that fail loudly if the packaged
numbers do not match this README. Requires Python 3
with the packages in [`requirements.txt`](requirements.txt).
The census is manual coding (`results/census.csv`) and
is not regenerated by the script. To check the packaged
numbers without downloading anything:
`python3 code/check_headlines.py`.
An independent fresh-download rerun of the headline
cells has been done and matched exactly (see Methods);
running the command above re-downloads from CDC.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil): candidate generation, census
coding, analysis code, figure, and drafting were
AI-assisted; responsibility for the work is Tanmay
Patil's. Census dual-coding, the signature audit, and
the fresh-download rerun are described in Methods and
[`GATES.md`](GATES.md), with their disclosed limits.
Not peer-reviewed; not clinical guidance. Settled, if
reached, would still not be peer review. See also
[`AI-DISCLOSURE.md`](AI-DISCLOSURE.md).

## How to cite

Patil T. NHANES arthritis type: the 1/2 code swap in
2011 — Preliminary. Biology Research Records,
Preliminary record, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/arthritis-type-code-swap
— cite the version and commit you read. Not
peer-reviewed; AI-assisted.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures,
and aggregate results: CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data
are public CDC/NCHS data, downloaded at reproduction
time, subject to NCHS data-use terms, and not
redistributed here; cite NHANES. Census entries
summarise published papers; URLs link to the originals.
