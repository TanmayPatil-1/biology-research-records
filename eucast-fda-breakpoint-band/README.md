# EUCAST vs FDA breakpoint discordant band — share of collated EUCAST histogram observations in five selected cells

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance. Category-assignment arithmetic on
collated multi-decade EUCAST MIC histograms: not a US clinical isolate share,
not a resistance rate, and a category flip is not a treatment change.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record
makes no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**License:** code MIT; written notes and derived results CC BY 4.0 — see
[License](#license). **To reproduce the arithmetic:** run `./reproduce.sh`
(one command; see [Reproduction](#reproduction)).

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Words used below](#words-used-below) ·
[Methods](#methods) · [What this does not prove](#what-this-does-not-prove) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) · [Data and sources](#data-and-sources) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[Related records](#related-records)

## Plain-language summary

Two expert systems publish MIC breakpoints — the drug concentrations used to
label a bacterial isolate susceptible (S), intermediate (I), or resistant
(R): EUCAST in Europe, and the US Food and Drug Administration (FDA), which
recognizes or identifies interpretive criteria for antibacterial drugs. For
some drug–bug combinations the two systems assign different categories to
exactly the same MIC value. This record counts, for five such combinations
selected post hoc as an illustrative subset (not an exhaustive list of
EUCAST–FDA discordances; see [Methods](#methods)), how many observations in
the public EUCAST MIC distribution histograms sit exactly at that discordant
MIC value.

Across the five cells the discordant share ranges from **26/2,679 (0.97%)**
for *P. aeruginosa*/cefiderocol at MIC 2 mg/L to **1,046/21,147 (4.95%)**
for *K. pneumoniae*/piperacillin-tazobactam at MIC 16/4 mg/L. Worked
example: an *E. coli* observation with amikacin MIC 8 mg/L is wild-type
under EUCAST (susceptible for urinary-origin infections; the systemic
breakpoint is bracketed, see the table notes) and intermediate under FDA
criteria; 1,134 of 28,531 collated histogram observations sat at exactly
that value (3.97%).

These histograms collate many sources, geographies, and decades, so these
shares are **not US clinical isolate shares**. The breakpoint differences
are deliberate (for example, different dosing assumptions), not FDA lag or
error. A category flip is not a treatment change. This is a denominated
reclassification count, not a resistance rate and not a clinical-outcome
claim.

## Key numbers

Table: discordant-MIC observations / total observations in collated EUCAST
histograms (multiple sources, geographies, and decades; not a US clinical
sample), transcribed from the EUCAST MIC database (mic.eucast.org; source
pages dated 2026-12-31, retrieved 2026-12-30 EST and re-verified
2026-12-31 UTC). Shares describe category assignment only — not resistance
rates, treatment, or outcomes. Five post-hoc selected illustrative cells; see
[Methods](#methods). No pooled figure is given: the cells are not a
population and their denominators sum non-unique observations.

| Species / drug | Discordant MIC (mg/L) | EUCAST category (breakpoints) | FDA category (breakpoints) | Discordant / total observations | Share (Wilson 95% interval) |
|---|---|---|---|---|---|
| *E. coli* / amikacin | 8 | Wild-type; urinary-origin S (systemic (8)/(8) bracketed; urinary S at or below 8, R above 8) | I (S at or below 4, I 8, R at or above 16) | 1,134 / 28,531 | 3.97% (3.75–4.21%) |
| *E. coli* / gentamicin | 4 | R (systemic (2)/(2) bracketed; urinary S at or below 2, R above 2) | I (S at or below 2, I 4, R at or above 8) | 799 / 78,136 | 1.02% (0.95–1.10%) |
| *E. coli* / piperacillin-tazobactam | 16/4 | R, ATU 16 (S at or below 8, R above 8; tazobactam fixed at 4 mg/L) | I (S at or below 8/4, I 16/4, R at or above 32/4) | 1,224 / 51,559 | 2.37% (2.25–2.51%) |
| *K. pneumoniae* / piperacillin-tazobactam | 16/4 | R, ATU 16 (S at or below 8, R above 8; tazobactam fixed at 4 mg/L) | I (S at or below 8/4, I 16/4, R at or above 32/4) | 1,046 / 21,147 | 4.95% (4.66–5.25%) |
| *P. aeruginosa* / cefiderocol | 2 | S (S at or below 2, R above 2) | I (S at or below 1, I 2, R at or above 4) | 26 / 2,679 | 0.97% (0.66–1.42%) — small numerator, never quote without 26/2,679 |

Notes inseparable from the table:

- **ATU** (Area of Technical Uncertainty): EUCAST piperacillin-tazobactam
  MIC 16 mg/L is ATU 16 in both piperacillin-tazobactam cells, so the
  EUCAST "R" there carries a technical-uncertainty caveat — EUCAST calls
  categorisation at an ATU value doubtful and sanctions repeat or
  alternative testing, downgrading, reporting "uncertain", or omitting.
  Cefiderocol has no MIC ATU (its ATU is zone-diameter only).
- **Bracketed aminoglycoside breakpoints:** EUCAST systemic breakpoints for
  Enterobacterales aminoglycosides are bracketed and ECOFF-based
  (wild-type cut-offs that do not predict clinical susceptibility; EUCAST
  says reporting S or I systemically should be avoided, in a
  combination-therapy context). The unbracketed values apply to infections
  originating from the urinary tract. So amikacin MIC 8 is EUCAST
  wild-type/urinary-S, not an unqualified systemic S; gentamicin MIC 4 is
  R under both the bracketed systemic and urinary rows. Symmetrically, the
  FDA aminoglycoside "I" carries a urine-concentration designation (may be
  effective where the drug concentrates, i.e. urine). Both systems'
  aminoglycoside discordance is substantially a urinary/exposure construct.
- **FDA "I" is not EUCAST "I":** FDA intermediate means
  equivocal/buffer-zone, with possible efficacy where the drug concentrates
  or at higher dose. EUCAST "I" means "susceptible, increased exposure" and
  does not occur in these five cells. Every discordance here is EUCAST
  S-or-R (or wild-type) versus FDA-intermediate — a nominal category
  difference, not susceptible-versus-resistant.
- Wilson intervals are a descriptive precision guide only. The collated
  histograms are not a defined sample, so the intervals do not capture
  collation bias, and repeat or duplicate isolates across contributing
  sources cannot be excluded.

Internal consistency check: in every cell the transcribed MIC-bin counts sum
exactly to the stated observation total, and the discordant-MIC bin equals
the stated numerator (`reproduce.py` checks both). This checks transcription
consistency, not the accuracy of the source histograms. Bin counts and
breakpoint values were independently re-checked against the live EUCAST and
FDA pages before publication (2026-12-31 UTC).

## Words used below

- **MIC** — minimum inhibitory concentration: the lowest drug concentration
  (mg/L) that stops visible growth. Histogram bins are exact-MIC counts,
  not cumulative "at or below" counts.
- **Breakpoint** — the MIC threshold(s) a standard uses to assign S, I, or R.
- **S / I / R** — susceptible / intermediate / resistant. The letter "I"
  means different things in the two systems (see the table notes).
- **EUCAST** — European Committee on Antimicrobial Susceptibility Testing.
- **FDA-recognized / FDA-identified criteria (STIC)** — FDA's antibacterial
  susceptibility test interpretive criteria: breakpoints FDA recognizes from
  a standard (here CLSI) or identifies itself where no recognized standard
  applies.
- **CLSI** — Clinical and Laboratory Standards Institute (US standards body;
  its M100 document carries the breakpoints FDA mostly recognizes).
- **SDD** — susceptible-dose dependent, a CLSI category FDA declined to
  adopt for piperacillin-tazobactam MIC 16, choosing "intermediate" instead.
- **ATU** — Area of Technical Uncertainty (EUCAST): an MIC value where
  categorisation is technically doubtful.
- **ECOFF** — epidemiological cut-off value separating wild-type organisms
  from those with acquired resistance mechanisms; it does not by itself
  predict clinical susceptibility.
- **Enterobacterales** — the bacterial order containing *E. coli* and
  *K. pneumoniae*.
- **Observation** — one count in a collated EUCAST histogram. Denominators
  are aggregated, unweighted sums of 8 to 82 source distributions per cell,
  with no cross-source deduplication possible, so "observations" is used
  throughout, not "isolates".

## Methods

**Selection.** The five cells are a post-hoc illustrative subset, not the
output of an exhaustive rule and not a complete census of EUCAST–FDA
discordances. They were chosen because the EUCAST and FDA criteria cited
below assign different categories at one MIC value and the EUCAST histogram
for the combination is large (at least 2,000 observations). Other
combinations meeting that description exist and are not included — for
example, under the same FDA aminoglycoside recognition, *E. coli*/tobramycin
at MIC 4 and *K. pneumoniae*/gentamicin and /tobramycin at MIC 4 are also
EUCAST-R versus FDA-I. No all-combinations denominator was built, so the
0.97–4.95% range describes these five cells only and supports no
generalisation about how often the two systems disagree.

**Counting.** For each cell, the 19 exact-MIC bin counts (0.002 to 512 mg/L)
were transcribed from the EUCAST MIC distribution page for the species, and
the share is the count in the single discordant-MIC bin divided by the sum
of all bins, which equals the stated observation total in every cell. Each
cell has exactly one discordant doubling dilution; at every other MIC the
two systems agree. Piperacillin-tazobactam MICs are piperacillin
concentrations at a fixed tazobactam concentration of 4 mg/L in both
systems (written 16/4).

**Breakpoint versions and dates** (values checked unchanged for these five
cells in the current versions; retrieved 2026-12-30 EST, re-verified
2026-12-31 UTC):

- EUCAST Clinical Breakpoint Tables **v16.1** (valid from 2026-06-24):
  Enterobacterales amikacin systemic (8)/(8) bracketed, urinary-origin
  8/8; gentamicin systemic (2)/(2) bracketed, urinary-origin 2/2;
  piperacillin-tazobactam S at or below 8, R above 8, ATU 16, tazobactam
  fixed at 4 mg/L; *P. aeruginosa* cefiderocol S at or below 2, R above 2,
  no MIC ATU.
- FDA criteria as listed on the FDA STIC pages (FDA recognizes CLSI M100
  36th edition, 2026, unless an exception page applies; STIC index updated
  2026-06-17):
  - Aminoglycosides (Enterobacterales): FDA recognized the revised CLSI
    M100-Ed33 (March 2023) breakpoints as of 2025-10-22 (rationale page
    published 2025-10-23) — gentamicin S at or below 2, I 4, R at or
    above 8; amikacin S at or below 4, I 8, R at or above 16, on a
    15 mg/kg dosing basis.
  - Piperacillin-tazobactam (Enterobacterales): FDA rationale following
    CLSI MR14 (February 2022) — S at or below 8/4, I 16/4 (FDA declined
    CLSI's SDD label), R at or above 32/4.
  - Cefiderocol (*P. aeruginosa*): FDA-identified criteria (not a
    CLSI-recognition action) — S at or below 1, I 2, R at or above 4
    (FDA STIC page dated 2026-02-05).

## What this does not prove

- **Not a US clinical isolate share.** EUCAST distributions collate multiple
  sources, geographies, and time periods (the database overall spans human
  and animal sources over decades; per-cell provenance and dates are not
  stated on the histogram pages and differ by cell — cefiderocol
  distributions are necessarily recent). EUCAST states the collated
  distributions "can never be used to infer rates of resistance."
- **Not "FDA lag" or error.** The differences are deliberate. The amikacin
  gap reflects different dosing assumptions (EUCAST 25–30 mg/kg versus
  CLSI/FDA 15 mg/kg); FDA actively recognized the aminoglycoside values in
  October 2025 and deliberately chose "intermediate" over SDD for
  piperacillin-tazobactam MIC 16. No "FDA is stricter" narrative holds in
  general either — for cefiderocol in Enterobacterales the direction
  reverses.
- **Not a treatment or outcome difference.** Category flip is not therapy
  change: dose, infection site (including the urinary constructs in the
  aminoglycoside cells), combination therapy, the ATU caveat, and local
  antibiograms all mediate what a laboratory reports and a clinician does.
- **Not exhaustive.** Five illustrative cells, selected post hoc, with no
  all-combinations denominator (see [Methods](#methods)). The range
  0.97–4.95% is a property of this subset.
- **Not a resistance rate.** A share of histogram observations at one MIC
  value, in a collation whose composition is not a sample of any patient
  population.

## Limitations

- Denominators inherit the collation's composition: aggregated unweighted
  sums of source distributions with different MIC ranges (truncation),
  methods calibrated to reference broth microdilution varying by about one
  doubling dilution, and some sources with deliberately high or low
  resistance proportions. A single-dilution discordant band sits inside
  routine MIC assay variability, so band membership is
  measurement-noise-sensitive. Edge bins inherit source-study censoring;
  the discordant bins here are interior, so band counts are not truncation
  artefacts.
- Duplicate isolates across contributing sources cannot be excluded, and
  per-cell provenance is not stated on the histogram pages.
- The cefiderocol cell rests on a small numerator (26/2,679) and
  cefiderocol MIC testing is method-sensitive (iron-depleted broth); it is
  the weakest cell and should never be headlined.
- Transcription was checked by exact bin-sum and discordant-bin agreement
  and by independent re-reading of the live pages, but the source pages
  roll forward as distributions are added, so counts may change after the
  retrieval date.

## Prior work

Discordant-band quantification is established; novelty here is cell-specific,
not conceptual:

- Cefiderocol susceptibility under FDA (S at or below 1), EUCAST (S at or
  below 2), and CLSI (S at or below 4) breakpoints in 28,629 SIDERO-WT
  Gram-negative isolates — the same FDA-versus-EUCAST cefiderocol pair as
  this record's cefiderocol cell, already quantified in a clinical
  collection; only the EUCAST-histogram share (26/2,679) is new here.
  [SIDERO-WT abstract (PMC7776267)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7776267/)
- CLSI-versus-EUCAST category agreement in Laos isolates (428 *E. coli*,
  208 *K. pneumoniae*, 78 *P. aeruginosa*).
  [Laos 2019 (PMC6587648)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6587648/)
- Aminoglycoside reclassification under the CLSI-2023 values FDA later
  recognized, in 9,809 US Enterobacterales — band magnitude quantified at
  order level in 2023, not species-split for *E. coli*, not versus EUCAST,
  and not on EUCAST histograms. The same study's piperacillin-tazobactam
  percentages imply roughly 4.1% of Enterobacterales at MIC 16 in
  aggregate, the same order as this record's species splits (2.37% and
  4.95%); the band itself is not unquantified.
  [OFID 2023 (PMC9969732)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9969732/)
- EUCAST-versus-FDA/CLSI aminoglycoside susceptibility rates in 8,783
  SENTRY US Enterobacterales, under pre-2023 FDA values (the amikacin gap
  has since flipped direction: FDA is now the stricter side).
  [SENTRY / AAC 2020 (PMC7179652)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7179652/)
- A four-standard piperacillin-tazobactam breakpoint table (CLSI, FDA,
  EUCAST, USCAST) publishing this record's exact discordant MIC-16
  configuration, without isolate-share quantification.
  [CID 2024](https://academic.oup.com/cid/article/79/6/1363/7696797)

A search on 2026-12-30 (EUCAST/FDA discordance quantification, the named
studies above, and exact-string searches for the headline percentages) found
no prior quantification of these five species-split shares on the EUCAST
collated histograms under the breakpoint versions cited above. That is a
bounded search result, not proof of absence, and "exact cells" means
species-split plus EUCAST-histogram only, given the close equivalents above.

## Reproduction

Run one command from this directory (Python 3, standard library only, no
network):

```sh
./reproduce.sh
```

Expected output:

```text
E. coli / amikacin (MIC 8: EUCAST wild-type/urinary S, FDA I): 1134/28531 = 3.97% (Wilson 95% 3.75-4.21%)
E. coli / gentamicin (MIC 4: EUCAST R, FDA I): 799/78136 = 1.02% (Wilson 95% 0.95-1.10%)
E. coli / piperacillin-tazobactam (MIC 16/4: EUCAST R, ATU 16; FDA I): 1224/51559 = 2.37% (Wilson 95% 2.25-2.51%)
K. pneumoniae / piperacillin-tazobactam (MIC 16/4: EUCAST R, ATU 16; FDA I): 1046/21147 = 4.95% (Wilson 95% 4.66-5.25%)
P. aeruginosa / cefiderocol (MIC 2: EUCAST S, FDA I; small numerator): 26/2679 = 0.97% (Wilson 95% 0.66-1.42%)
All bin sums match stated denominators and every numerator equals its discordant-MIC bin.
```

The script embeds the transcribed aggregate bin counts, checks that each
cell's bins sum to its stated denominator and that the discordant-MIC bin
equals its stated numerator, and exits non-zero with a named failure if any
check disagrees. The same five cells ship as a spreadsheet twin in
[data/discordant-band-cells.csv](data/discordant-band-cells.csv).

## Data and sources

Aggregates only; no patient-level data. Source pages retrieved 2026-12-30
EST and re-verified 2026-12-31 UTC; EUCAST histogram pages carry a site
date stamp of 2026-12-31, which rolls daily.

- [EUCAST MIC distributions — *E. coli*](https://mic.eucast.org/search/?search%5Bmethod%5D=mic&search%5Bantibiotic%5D=-1&search%5Bspecies%5D=261&search%5Bdisk_content%5D=-1&search%5Blimit%5D=100)
  (amikacin, gentamicin, and piperacillin-tazobactam rows)
- [EUCAST MIC distributions — *K. pneumoniae*](https://mic.eucast.org/search/?search%5Bmethod%5D=mic&search%5Bantibiotic%5D=-1&search%5Bspecies%5D=288&search%5Bdisk_content%5D=-1&search%5Blimit%5D=50&page=2)
  (piperacillin-tazobactam row)
- [EUCAST MIC distributions — *P. aeruginosa*](https://mic.eucast.org/search/?search[method]=mic&search[antibiotic]=-1&search[species]=411&search[disk_content]=-1&search[limit]=50)
  (cefiderocol row)
- [EUCAST MIC distribution database home and limitations](https://mic.eucast.org/)
- [EUCAST Clinical Breakpoint Tables v16.1 (PDF, valid from 2026-06-24)](https://www.eucast.org/fileadmin/eucast/pdf/breakpoints/v_16.1_Breakpoint_Tables.pdf)
- [FDA antibacterial susceptibility test interpretive criteria (STIC index)](https://www.fda.gov/drugs/development-resources/antibacterial-susceptibility-test-interpretive-criteria)
- [FDA rationale for recognition: gentamicin, tobramycin, and amikacin (Enterobacterales and *P. aeruginosa*)](https://www.fda.gov/drugs/development-resources/fda-rationale-recognition-decision-gentamicin-tobramycin-and-amikacin-enterobacterales-and-p)
  (published 2025-10-23; recognition as of 2025-10-22)
- [FDA rationale: piperacillin-tazobactam breakpoints (Enterobacterales)](https://www.fda.gov/drugs/development-resources/fda-rationale-piperacillin-tazobactam-breakpoints-enterobacterales)
- [FDA STIC page: piperacillin-tazobactam injection products](https://www.fda.gov/drugs/development-resources/piperacillin-tazobactam-injection-products)
- [FDA STIC page: cefiderocol injection](https://www.fda.gov/drugs/development-resources/cefiderocol-injection)
  (page dated 2026-02-05)

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil) from public aggregate sources only; responsibility for the
work is Tanmay Patil's. No patient-level data, no outreach, no spend.
Breakpoint values and bin counts were re-verified against the live EUCAST
and FDA pages on 2026-12-31 UTC before publication. This record is
Preliminary, not peer-reviewed, and not clinical guidance.

## License

Code is licensed under the MIT License ([LICENSE-MIT](LICENSE-MIT)).
Written notes and derived results authored for this package are licensed
under CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). Transcribed
EUCAST bin counts are third-party public aggregates reproduced as facts
with attribution and links above, not relicensed here; FDA material is a
US federal publication and is not redistributed in this package.

## Repository layout

- `README.md` — this record.
- `CHANGELOG.md` — staging, verification, and correction entries.
- `ACCESSIBILITY.md` — accessibility audit of this package.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses (see above).
- `reproduce.sh` — one-command reproduction wrapper.
- `code/reproduce.py` — recomputes the five shares from transcribed bins.
- `data/discordant-band-cells.csv` — spreadsheet twin of the key-numbers
  table (no pooled row).

## How to cite

Patil, T. (2026). EUCAST vs FDA breakpoint discordant band — share of
collated EUCAST histogram observations in five selected cells. Biology
Research Records, Preliminary record `eucast-fda-breakpoint-band`. Cite
with the Preliminary status and the collated-histogram qualifier; the
shares are not US clinical isolate shares, resistance rates, or treatment
effects.

## Related records

- [stic-breakpoint-tables-retained](../stic-breakpoint-tables-retained/) —
  FDA label zone-diameter text retention in drug labels, a documents/labeling
  count. This record instead applies breakpoint values to MIC histograms.
  Adjacent topic, different numerator, denominator, and claim;
  cross-reference only, do not merge or pool.
