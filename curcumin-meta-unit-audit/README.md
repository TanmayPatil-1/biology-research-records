# A published curcumin–depression meta-analysis pool counts some patients several times: a unit-of-analysis audit of Musazadeh et al. 2026

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed.
Not clinical guidance. This is a methods record about how one published
pool was assembled; it makes **no claim about whether curcumin does or
does not help depression**.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

<a id="contents"></a>

**Contents:** [In plain language](#in-plain-language) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[What was counted more than once](#what-was-counted-more-than-once) ·
[Re-pooled scenarios](#re-pooled-scenarios) · [Methods](#methods) ·
[Scope](#scope) · [Limitations](#limitations) ·
[Prior work](#prior-work) · [Correction route](#correction-route) ·
[Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

A meta-analysis combines several trials into one summary number. That
only works if each trial's patients are counted once. In the
"depression" pool of Musazadeh et al. (2026, *Annals of General
Psychiatry* 25:78), the published summary is a standardized mean
difference (SMD) of **−0.76** (95% CI −1.22 to −0.30, p = 0.001),
described as 8 randomized trials and 1,658 patients. Rebuilding the
pool from the paper's own table and forest plot shows that **7 trials
actually contribute rows, entered as 13 rows**: one trial appears four
times with the identical result, two trials appear twice each under two
different depression scales measured on the same patients, and one trial
appears twice for two dose arms compared against the same control group.
The rows count **1,623** patients, but only **695** unique participants as tabled were
pooled (468 excluding the type-2-diabetes PHQ-9 trial) — counted/unique
= 1,623/695 = **2.34×** — and the headline 1,658 also includes 35
patients from a trial the forest plot marks as excluded.

Counting each trial once under one pre-stated rule (first-listed row per
trial), the pool becomes SMD **−0.596** (95% CI −1.197 to +0.006,
p = 0.052) — but that is not a unique corrected result: all 8 scale/dose
row choices span p = 0.047–0.081 (2 of 8 significant), within-trial
composites span p = 0.058–0.092, and the same first-listed rows under
REML/Paule–Mandel estimators give p = 0.036/0.034. Defensible handlings
with Yu as printed span roughly p = 0.003–0.09. There is a second,
opposite-direction problem: one trial (Yu 2015) enters with a positive
sign even though its original report found a greater reduction in
depression scores with curcumin, which is **consistent with** change-score
coding being mixed with endpoint coding. One-row-per-trial (first-listed) with the single retained Yu (HDRS) row
sign-reversed to match its original direction gives SMD **−0.843**
(95% CI −1.149 to −0.537; Hartung–Knapp CI −1.235 to −0.451), significant
under every row-choice variant. So the published p = 0.001 is fragile
either way: significance is an artefact of row, estimator, and sign-coding
choices, and the two problems partially cancel. **Neither "curcumin works" nor
"curcumin doesn't work" follows from this audit.**

## Claim

Methods claim only, no efficacy claim: the depression pool in Musazadeh
et al. 2026 contains unit-of-analysis duplication (13 rows from 7 trials;
counted N 1,623 vs 695 unique patients, 2.34×) and a sign-coding
inconsistency for Yu 2015 that partially cancels it. Under one-row-per-trial rules the pooled
estimate is estimator- and row-choice-dependent (first-listed SMD −0.596,
p = 0.052 under DerSimonian–Laird, p = 0.036 under REML; all 8 choices
p = 0.047–0.081, 2 of 8 significant — a sensitivity range, not a unique
correction and not a null finding). One-row-per-trial with the single
retained Yu (HDRS) sign reversed gives SMD −0.843 (Hartung–Knapp CI
−1.235 to −0.451; I² 92.2% → 69.3% like-for-like B→E, consistent with,
not proof of, mixed coding). The headline result is therefore not a
stable property of the underlying trials as extracted.

Duplicated rows and mixed sign conventions are common spreadsheet and
meta-analysis-software failure modes; inconsistency is not fraud and
nothing here imputes intent. The audited authors disclosed the repeated
Table 1 rows and 13 comparisons, describe their result as fragile, and
grade the evidence low — this is a transparent-but-invalid unit handling,
not concealment. Their leave-one-row-out sensitivity cannot detect the
duplication (removing one of four identical rows changes little), so that
check is itself an artefact of the row structure.

## Headline results

| Quantity | Published | Reconstructed |
|---|---|---|
| Trials in depression pool | 8 RCTs | 7 trials contribute rows (Sanmukhani 2014 marked "(Excluded)", weight 0.00) |
| Rows pooled | — | 13 |
| Patients | 1,658 (GRADE table) | 1,623 counted in pooled rows; 695 unique; 1,658 = 1,623 + 35 excluded Sanmukhani patients |
| Pooled SMD (95% CI), p | −0.76 (−1.22 to −0.30), p = 0.001 | −0.756 (−1.218 to −0.295), p = 0.0013, I² = 94.5% (exact reproduction) |
| One row per trial (first-listed; sensitivity, not unique correction) | — | −0.596 (−1.197 to +0.006), p = 0.052 DL / 0.036 REML; all 8 choices p = 0.047–0.081 |
| One row per trial + single retained Yu (HDRS) sign reversed | — | −0.843 (−1.149 to −0.537; Hartung–Knapp −1.235 to −0.451), I² = 69.3% |

Negative SMD means lower depression scores in the curcumin arm as coded
in the published pool.

## What was counted more than once

| Trial | How it enters the pool | Why it double-counts |
|---|---|---|
| Yaikwawong 2024 (obese type 2 diabetes, PHQ-9) | 4 identical rows (a)–(d), each SMD −1.22 (−1.50, −0.93), 8.01% weight each = **32.04%** of the pool | Table 1 lists 12/24/36/48 weeks, but the source trial's PHQ-9 means differ at every visit (placebo 11.81→12.23→12.48→12.84; curcumin 9.97→8.91→8.26→7.66), so four identical SMDs/CIs cannot be four timepoints. Which visit the duplicated −1.22 corresponds to is unidentifiable from the paper. |
| Yu 2015 | 2 rows: HDRS-17 +0.76, MADRS +0.91 | Same 50/50 patients measured on two scales. The positive sign is also opposite to the original report's greater reduction with curcumin — consistent with change-score (reduction-positive) coding mixed with endpoint (negative-benefit) coding elsewhere. |
| Panahi 2015 | 2 rows: BDI −1.17, HADS −2.55 | Same 61/50 patients measured on two scales. |
| Lopresti 2017 | 2 rows: 500 mg −0.39, 1000 mg −0.34 | Two dose arms compared against the same 36-person cellulose control group, so the control patients are counted twice. Combining the arms (mean SMD −0.365; SE 0.175–0.235 for shared-control ρ = 0–0.8) sits between the two printed rows and does not change the conclusions. |

Unique participants as tabled pooled: 695 (227 + 111 + 100 + 97 + 65 + 56
+ 39; 468 excluding the type-2-diabetes PHQ-9 trial). Counted/unique =
1,623/695 = 2.34× (not 1,658/695; the GRADE 1,658 additionally includes
35 from the excluded Sanmukhani contrast, whose exclusion itself is
defensible — only its inclusion in the GRADE N is not). Yaikwawong is
32.04% of pool weight and 32.7% of unique participants as tabled.

Smaller internal inconsistencies, for completeness: the text says
"eight RCTs with 14 arms" while the forest plot pools 13 rows plus 1
excluded; the subgroup table totals 13 comparisons but its
outcome-measure subgroups sum to 13 only if Panahi-HADS is omitted;
Yaikwawong's dose is listed as "250 mg" in Table 1 vs 1500 mg/day
(3×250 mg twice daily) in the source trial; some subgroup CIs differ
between text and table (e.g. dose <1000 mg/day −1.07 (−1.29, −0.84) in
text, (−0.82, 0.13) in table).

## Re-pooled scenarios

All scenarios are DerSimonian–Laird random-effects re-pools of the
printed SMDs/CIs (standard error = CI width / 3.92). Full output,
including per-row weights, is in
[`results/repool_output.txt`](results/repool_output.txt) and
[`results/scenarios.csv`](results/scenarios.csv).

| Scenario | k rows | SMD | 95% CI | p | I² |
|---|---|---|---|---|---|
| A. As published (13 rows) | 13 | −0.756 | −1.218 to −0.295 | 0.0013 | 94.5% |
| B. One row per trial, first-listed (Yaikwawong ×1, Lopresti 2017 500 mg, Yu HDRS, Panahi BDI) | 7 | −0.596 | −1.197 to +0.006 | 0.052 | 92.2% |
| B2. One row per trial, alternate choices (Lopresti 2017 1000 mg, Yu MADRS, Panahi HADS) | 7 | −0.760 | −1.571 to +0.050 | 0.066 | 95.5% |
| C. B minus Yaikwawong (non-MDD type 2 diabetes, PHQ-9 screen, in a "depression" pool) | 6 | −0.484 | −1.160 to +0.191 | 0.16 | 91.3% |
| D. Published rows minus all Yaikwawong rows | 9 | −0.541 | −1.266 to +0.184 | 0.1435 | 95.2% |
| E. B with Yu sign flipped to match the original report's direction | 7 | −0.843 | −1.149 to −0.537 | 6.8e-8 | 69.3% |
| F. E minus Yaikwawong | 6 | −0.761 | −1.093 to −0.429 | 6.9e-6 | 63.4% |

Reading: significance in A is carried by quadruplicating the single most
precise, strongly negative row (Yaikwawong, 32.04% weight). B/B2 are
sensitivities, not the correction: all 8 one-row choices span
p = 0.047–0.081 (2 of 8 significant, both using Panahi-HADS, whose
total-vs-subscale extraction is unknown), composites span p = 0.058–0.092,
B under REML/PM gives p = 0.036/0.034, and a crude SE-inflation bound
keeping 13 rows gives p ≈ 0.003–0.004 (sensitivity bound, not a proper
dependent-effects fit). Full sensitivity output:
[`results/sensitivity_output.txt`](results/sensitivity_output.txt)
([`code/sensitivity.py`](code/sensitivity.py)). Prediction intervals cross
0 for both B ([−2.63, +1.44]) and E ([−1.75, +0.07]). E/F show the Yu sign
inconsistency partially cancels the duplication — hence "fragile either
way," not "null" and not an efficacy verdict. Heterogeneity falls
(I² 92.2% → 69.3%, B→E) when Yu's sign is aligned, consistent with, not
proof of, mixed coding.

This package contains no figures. The audited article is CC BY-NC-ND, so
its forest plot is not redistributed or adapted here; every value above
is in the tables and CSVs, which carry the full result without images.

## Methods

The 13 forest-plot rows (SMD, 95% CI, weight) were extracted from
Musazadeh et al. 2026 (Fig. 2, Table 1) into
[`data/extracted_rows.csv`](data/extracted_rows.csv). Standard errors
were recovered as CI width / 3.92 and the pool was recomputed with a
DerSimonian–Laird random-effects model in
[`code/repool.py`](code/repool.py) (Python standard library only).
Scenario A reproduces the published pool to rounding
(−0.756 vs −0.76; I² 94.5% vs 94.5%), which validates the extraction
before any correction is applied. Kill criteria were stated before
re-pooling: the finding would have been withdrawn if the duplicate rows
proved to be genuinely independent cohorts/timepoints with distinct data,
if a one-row-per-trial correction left the estimate and CI materially
unchanged, if a prior published correction already documented this, if
the printed numbers could not be reproduced, or if imputing unreported
means/SDs had been required. None triggered. A novelty search
(exact title/DOI, plus duplicate-row terms) found no correction,
comment, or retraction notice as of December 30, 2026; secondary
summaries repeat SMD −0.76 without noting the duplication.

## Scope

This record audits the **depression pool only**. The same paper's
depressive-symptoms pool (Fig. 4 / Table 4) totals 11 comparisons from
11 trials — that rules out row-count duplication only; it is not otherwise
audited here and is not called clean. A second 2026 curcumin pool
(Alsanie et al.) is out of scope; nothing here extends to it.

## Limitations

- Re-pooling uses the printed SMDs/CIs (2 decimal places), not
  re-extracted means/SDs; reproduction matches to rounding, so this is
  immaterial to the conclusions.
- Which Yaikwawong visit the duplicated −1.22 corresponds to cannot be
  determined from the paper (the source reports means and min–max, not
  SDs, for PHQ-9); it is unidentifiable and is stated as such.
- The Yu sign diagnosis is an inference from the original report's
  direction plus the heterogeneity collapse, not from the authors'
  extraction sheet; it is labelled "consistent with" pending author
  data.
- One-row-per-trial rules involve a choice of which scale/dose row to
  keep; all 8 choices are reported in the sensitivity output and span
  both sides of p = 0.05. Panahi-HADS total-vs-subscale extraction is
  unknown, so B2 is not a headline either way. DerSimonian–Laird p-values
  at k = 7 are over-precise; CIs and Hartung–Knapp intervals headline.

## Prior work

- Audited article: Musazadeh et al. 2026, *Annals of General
  Psychiatry* 25:78. https://pmc.ncbi.nlm.nih.gov/articles/PMC13670733/
  (CC BY-NC-ND; numbers re-extracted and cited, figure not
  redistributed.)
- Source-trial checks: Yaikwawong 2024 PHQ-9 by visit
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11314607/ ; Yu 2015 direction
  of effect https://pubmed.ncbi.nlm.nih.gov/26066335/ ; Panahi 2015
  (same 111 patients, BDI-II + HADS)
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8868558/
- Search-bounded novelty (December 30, 2026, web searches listed in
  packaging audit): no correction, comment, or prior audit of this pool
  was found; that is absence in searched sources, not proof none exists.
- Method precedent: Cochrane Handbook Ch. 6 (repeated observations /
  multiple timepoints cannot enter one standard meta-analysis without
  unit-of-analysis error)
  https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06
  and Ch. 23 (entering several comparisons sharing a comparator
  double-counts participants)
  https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-23 ;
  Axon et al. tutorial https://pmc.ncbi.nlm.nih.gov/articles/PMC11795958/

## Correction route

Inconsistency is not fraud. The authors are invited to correct or
rebut this record via this repository's issues, and the natural next
step is author-first: a journal comment and/or a request to the authors
for the extraction sheet, so the duplicated rows and Yu sign coding can
be confirmed and a corrected pool published by the people who own the
analysis. No contact or outreach has been made as part of this record
(not contacted), and this package is not a substitute for that correction.

## Reproduction

One command, from this folder:

```bash
bash reproduce.sh
```

Needs Python 3 only (standard library; no downloads, no installs). It
re-runs `code/repool.py` and checks the output is identical to the
committed `results/repool_output.txt`, printing `MATCH` and
`REPRODUCE_STATUS=FULL` on success.

## AI-use disclosure

This analysis — candidate screening, extraction, re-pooling, adversarial
checks against pre-stated kill criteria, this write-up, and packaging —
was produced with substantial AI assistance (Muse agents directed by
Tanmay Patil, December 30, 2026). All numbers above are outputs of the
committed script on the cited published values and can be reproduced
end-to-end with the one command above. This record is Preliminary and
has not been peer-reviewed; independent checking is welcomed and should
precede any citation. Responsibility for the work is Tanmay Patil's.

## Repository layout

```text
README.md                    this record
CHANGELOG.md                 packaging history; status stays Preliminary
LICENSE-MIT                  code license
LICENSE-CC-BY-4.0            notes/results license
reproduce.sh                 one-command reproduction (see above)
code/repool.py               DerSimonian-Laird re-pool, all scenarios
data/extracted_rows.csv      the 13 extracted forest-plot rows
results/scenarios.csv        scenario table as data
results/repool_output.txt    full script output incl. per-row weights
code/sensitivity.py          row-choice/estimator sensitivity checks
results/sensitivity_output.txt  sensitivity output (p spans, HK, PI)
```

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. A published curcumin–depression meta-analysis pool counts
> some patients several times: a unit-of-analysis audit of Musazadeh
> et al. 2026. Preliminary research record (not peer-reviewed; produced
> with substantial AI assistance directed by Tanmay Patil),
> December 30, 2026. Analysis code, extracted rows, and aggregate
> results in this repository (`curcumin-meta-unit-audit`).

Please also cite the audited article (Musazadeh et al. 2026) and the
method precedent in [Prior work](#prior-work), and do not cite this
record as evidence about curcumin's efficacy in either direction.

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes and derived aggregate
results/data authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). The audited article and its source
trials are not covered by either license, remain under their own terms
(the audited article is CC BY-NC-ND), and are not relicensed here; no
figure or text from them is redistributed in this package.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
