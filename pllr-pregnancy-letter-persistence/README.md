# The retired phrase "Pregnancy Category" still appears in recently revised US prescription labels

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 29, 2026.
Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[How the dedupe works (the point of this record)](#how-the-dedupe-works-the-point-of-this-record) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite) ·
[Related record](#related-record)

## In plain language

**What changed.** US prescription-drug labels (the official prescribing
information for a drug) used to grade pregnancy risk with a single letter:
A, B, C, D, or X. A single letter says little about what is actually known,
so the US Food and Drug Administration (FDA) replaced the letters with
written summaries under its Pregnancy and Lactation Labeling Rule (PLLR).
The rule took effect on June 30, 2015. Older labels had to drop the letter
by June 29, 2018, and the last group of labels had to comply by June 30,
2020. Every deadline has passed.

**What we counted.** On December 29, 2026, we searched current US
prescription labels for the words "Pregnancy Category" in the pregnancy
section, keeping only labels revised in 2024 or later — that is, labels
someone updated years after the letters were supposed to be gone. We then
removed duplicates: many labels are near-identical copies, including
"repackager" relabels (the same product repackaged and relabelled by
another company), so we counted each generic drug name (the non-brand name
of a drug, such as amoxicillin) once, and only for products listed as
marketed by their original packager.

**What we found.** The old phrase is still there. Of 3,481 generic drug
names with a marketed prescription product, 492 (14.1% rounded, a phrase-based floor, about 1 in 7) still
had at least one label revised in 2024 or later saying "Pregnancy Category"
in the pregnancy section. For example, a Sandoz amoxicillin label revised
effective November 24, 2026 still reads "Pregnancy Category B" — more than
eight years after the 2018 removal deadline.

**Why it matters.** Clinicians and patients reading these labels still meet
a retired shorthand that the FDA replaced precisely because it was too
simple, sitting alongside (or instead of) the written summary that was
meant to replace it. Two labels for similar drugs can now describe pregnancy
risk in two different systems.

**What this does not show.** Finding the phrase does not by itself prove a
company broke the rules: exemptions, pending label updates, and database
listing quirks exist. "Marketed" here means listed as marketed in the FDA
directory, not proof that units were sold. And because the total we divide
by includes generic names whose labels were not revised recently, 14.1% (rounded) is
a phrase-based floor (a minimum), not the rate among recently revised labels. The full
limits are listed under [Limits](#limits--read-before-citing) below.

**Words used below:** *Labeler* — the company listed as responsible
for a label. *Dedupe* — removing duplicate/near-identical labels so
each unit (generic name, product, company) is counted once.
*Active-ingredient set* — the combination of active ingredients in a
product, counted as one unit. *Floor* — a minimum: the true share
can only be this high or higher, for the denominator reason above.

## Key numbers

Preliminary (see status line above), 2026-12-29 snapshot. The shares
below are phrase-based conservative floors (minimums, based on
finding the exact phrase "Pregnancy Category"), not rates among recently
revised labels: each denominator is all currently marketed
non-repackager products/generics (any label revision date), while each
numerator requires a label revised in 2024 or later. Finding the phrase
does not by itself prove noncompliance (see Limits). Percentages in this record are rounded to one decimal; canonical shares (headline 492/3,481 = 14.13%) are in `results/summary.json`.

On a phone, this table may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number.

| Headline count (2026-12-29 snapshot) | Value |
|---|---|
| Generic names with a label revised in 2024 or later still carrying "Pregnancy Category" | 492 of 3,481 (14.1% rounded, phrase-based floor) |
| Marketed original-packager products affected | 2,098 of 33,330 (6.3%) |
| Companies (labelers) affected | 366 of 1,949 (18.8%) |
| Distinct labels matched to a marketed original-packager product | 1,325 of 1,380 non-repackager labels carrying the phrase (96.0%) |
| Non-repackager labels revised in 2024 or later carrying the phrase in the pregnancy section | 1,380 of 14,327 (9.6%) |
| Spot-check: labels with an actual letter assignment in pregnancy context (internal check; sample not archived — see note below) | 20 of 20 sampled (100%) |

## Figure

![Two bar charts. Panel A: the count narrows from 7,696 of 37,696 labels containing Pregnancy Category to 492 unique generic names of 3,481 (the resulting share is a phrase-based floor). Panel B: the same finding counted five ways, from 6.3 percent of products to 18.8 percent of companies. Full numbers below.](figures/fig1_funnel_and_dedupe_shares.png)

**Figure in words and numbers:** Two bar charts. Panel A, "From a raw text search to the headline count": 7,696 of 37,696 prescription labels contain "Pregnancy Category" anywhere; 4,244 labels have the phrase in the pregnancy section and were revised in 2024 or later; 1,380 of those are not repackager relabels (9.6 percent of 14,327 non-repackager labels revised in 2024 or later); 1,325 labels match a product listed as marketed by its original packager; and these collapse to 492 unique generic drug names out of 3,481 (the last step counts generic names, the steps above count labels; this share is a phrase-based floor). Panel B, "Same finding, counted five ways": the share still carrying "Pregnancy Category" in a label revised in 2024 or later is 2,098 of 33,330 products (6.3 percent), 1,104 of 14,155 generic-name-by-company pairs (7.8 percent), 492 of 3,481 generic names (14.1 percent rounded, the headline phrase-based floor), 394 of 2,491 active-ingredient sets (15.8 percent), and 366 of 1,949 companies or labelers (18.8 percent).

*Figure 1: Panel A shows how the count narrows once duplicate and
repackager labels are removed (the last bar changes unit, from labels to
generic names, and is labelled as such). Panel B shows the same finding
counted five ways; every bar is labelled with its numerator and
denominator; the Panel B shares are phrase-based floors. Generated by `code/make_figures.py` from
`results/api_counts.json`, `results/summary.json`, and
`results/table_dedupe_levels.csv` only — the same numbers are in the table
above and in `results/table_dedupe_levels.csv` for anyone who cannot see
the image.*

## Claim

> The FDA Pregnancy and Lactation Labeling Rule (PLLR, effective June 30, 2015)
> replaced the A/B/C/D/X pregnancy letter categories with narrative summaries.
> Every implementation deadline has passed: pre-2001 labels had to remove the
> letter by June 29, 2018, and the last phase-in cohort by June 30, 2020.
> Yet in a December 29, 2026 snapshot of FDA Structured Product Labels
> (SPLs, the machine-readable official labels, accessed via the openFDA
> service, which republishes labels from the DailyMed database) joined to
> the FDA National Drug Code (NDC) Directory (the FDA's list of marketed
> drug products), **492 of 3,481 unique generic names (14.1% rounded, a phrase-based floor)** with at
> least one marketed, original-packager (non-repackager) prescription
> product had at least one such product whose label — revised effective
> 2024 or later — still contains "Pregnancy Category" in its pregnancy /
> specific-populations section. That is **2,098 of 33,330 marketed
> non-repackager products (6.3% rounded)**, across 366 of 1,949 labelers (the
> companies responsible for the labels; 18.8% rounded) and 1,325 distinct labels,
> of which 581 of 1,325 (43.8%) were effective in 2026 alone (355 of 1,325,
> 26.8%, in 2024 and 389 of 1,325, 29.4%, in 2025; these are counts of
> affected labels by revision year, not rates, because the package does
> not contain a per-year denominator).

The denominator (the total divided by) is *all* currently marketed
non-repackager products/generics (any label revision date), while the
numerator (the count of affected ones) requires a revision in 2024 or
later, so the shares above are **phrase-based conservative floors** (minimums), not
rates among recently revised labels. At label-document level, where the
recent-revision denominator is directly countable, 1,380 of 14,327
non-repackager prescription labels effective in 2024 or later carry the
phrase in the pregnancy section (**9.6% rounded**).

Example (non-repackager, marketed): a Sandoz amoxicillin label effective
2026-11-24 reads "8.1 Pregnancy Teratogenic Effects: Pregnancy Category B…"
("teratogenic" means capable of harming a developing baby) — more than
eight years after the 2018 letter-removal deadline. Amoxicillin accounts
for 38 of the 2,098 affected products (1.8%); the largest contributors are
listed in `results/table_top_generics.csv`, and all 492 generics in
`results/table_generics.csv`. Note on that top-25 table: it is truncated
at 25 rows, and the cutoff falls inside a tie — 26 generics have 15 or
more affected products, and three generics are tied at exactly 15
(CEFPROZIL, FELODIPINE, and PROMETHAZINE HYDROCHLORIDE). The table lists
PROMETHAZINE HYDROCHLORIDE and CEFPROZIL and omits FELODIPINE purely
because of tie order in the counting code, not because it is smaller;
`results/table_generics.csv` has the full list.

Letters at generic level (a generic can carry more than one letter across
its labels, so these counts overlap and do not add up to 492): C in 310 of
492 generics (63.0%), B in 105 of 492 (21.3%), D in 47 of 492 (9.6%), X in
17 of 492 (3.5%), A in 7 of 492 (1.4%); 13 of 492 generics (2.6%) had the
phrase without a letter the parser could read. Only 15 of 492 generics
(3.0%) also show PLLR-style "Risk Summary" language (the written summary
that replaced the letters), so this is mostly old-format labeling
persisting, not letters embedded in new-format text. An internal
spot-check of 20 affected labels, done during the analysis against the
pre-stated kill criterion in `PRESTATE.md` (fewer than 18 of 20 would have
killed the claim), found an actual letter assignment in pregnancy context
in 20 of 20 (100%). Provenance note: the sampled label list and sampling
rule were not archived with this package, so that 20-of-20 result is
reported here but cannot be re-run from the committed files alone; treat
it as a supporting internal check, not as a reproducible result. The
headline counts above do not depend on it.

## How the dedupe works (the point of this record)

"Dedupe" means counting each thing once instead of counting every copy.
Raw label-document counts overstate persistence: one generic can have
hundreds of near-identical labels, most of them repackager relabels. The
screening count was 7,696 of 37,696 prescription label documents (20.4%)
containing the phrase anywhere. This record dedupes in steps, each defined
in `PRESTATE.md` before the pulls (Figure 1A shows the same steps):

1. Phrase restricted to the `pregnancy` / `use_in_specific_populations`
   section and label effective 2024 or later: 4,244 labels, of which 2,864
   of 4,244 (67.5%) carry a repackager marker
   (`original_packager_product_ndc`, a field flagging that the label is a
   repackaged copy).
2. Join by SPL set ID (the label's identifier) to the NDC Directory; keep
   finished prescription products that are **marketed** on 2026-12-29
   (marketing start on or before the snapshot, no past marketing end,
   listing not expired) and **original packager**
   (`is_original_packager=true`): 1,325 of the 1,380 marker-free labels
   (96.0%) matched, 0 of 1,325 carried a repackager marker (a concordance
   check — two independent flags agreeing), and 55 of 1,380 marker-free
   labels (4.0%) matched no marketed original-packager product and drop
   out.
3. Dedupe to product (product NDC, the code for a specific packaged
   product), generic×labeler pair, generic name, and active-ingredient set
   (the set of active ingredients, ignoring salt form and name ordering) —
   see `results/table_dedupe_levels.csv` and Figure 1B.

Restricting to approved marketing categories — ANDA (Abbreviated New Drug
Application, the usual generic-drug approval), NDA (New Drug Application),
BLA (Biologics License Application, for biological products), and
authorized generics — barely moves it: 427 of 3,106 generics (13.7%),
1,867 of 31,886 products (5.9%); only 65 of 492 affected generics (13.2%)
are reachable solely through unapproved categories. Including products
excluded only for a missing listing-expiration date gives 502 of 3,522
generics (14.3%). Pre-stated kill criteria (fewer than 100 generics, under
2% share, fewer than 500 products, spot-check under 18 of 20, or a majority
unapproved-only) were all passed by wide margins.

## Limits — read before citing

- **Persistence ≠ proven noncompliance, and inconsistency ≠ fraud.** Some
  labels may sit under exemptions, pending supplements (label-change
  applications awaiting FDA action), enforcement discretion, or SPL listing
  artifacts (quirks of how labels are filed in the database). This record
  measures what the public label corpus says, not why.
- **"Marketed" means listed as marketed** in the NDC Directory on the
  snapshot date. It does not prove units were sold, and directory data are
  labeler-submitted.
- **Generic name is the NDC `generic_name` string.** Salt forms and
  combination orderings count separately (ingredient-set dedupe: 394 of 2,491,
  15.8%, is the stricter unit). Brand-only products appear under their
  generic name.
- **Effective date is the SPL revision date**, not approval date; a 2026
  revision may have touched an unrelated section while the pregnancy text
  rode along — which is precisely the persistence being measured.
- Phrase search can miss letters stated without the words "Pregnancy
  Category," so counts are a floor in that direction too.
- Prior work: Byrne et al., JAMA Network Open 2020 audited the PLLR
  transition among 290 new molecular entities (newly approved drugs)
  approved 2010–2019. This record is a different unit (all marketed
  generics, labels revised 2024–26); no priority claim is made.

## Reproduce

One command chain, from this folder:

```bash
bash reproduce.sh
```

Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

Where each step writes (the pull/analysis scripts write to scratch
outside this package; the committed copies live in `results/` under
different names, and `03_package_results.py` is the rename/convert step
between them — run it before `make_figures.py`, which reads `results/`,
or the figure will be drawn from the previous snapshot. Run by hand
without `OPENBIOLOGY_SCRATCH` set, the scripts share a
`pllr-pregnancy-letter-persistence-scratch` folder in your system temp
directory):

Read each entry in full, with its labels and qualifiers, before quoting a number.

- **`code/01_pull_openfda.py`**
  - Writes: `<scratch>/counts.json`, `<scratch>/numerator_labels.jsonl`, `<scratch>/ndc_products.jsonl` (raw pulls, not committed)
  - Committed copy: `<scratch>/counts.json` → `results/api_counts.json`
- **`code/02_analyze.py`**
  - Writes: `<scratch>/results.json`, `<scratch>/generics_table.json`
  - Committed copy: `<scratch>/results.json` → `results/summary.json`; `<scratch>/generics_table.json` → `results/table_generics.csv`; `results/table_dedupe_levels.csv` and `results/table_top_generics.csv` are derived from `<scratch>/results.json`
- **`code/03_package_results.py`**
  - Writes: the five `results/` files above
  - Committed copy: —
- **`code/make_figures.py`**
  - Writes: `figures/fig1_funnel_and_dedupe_shares.png` (reads only `results/`)
  - Committed copy: —

**Public data:** openFDA label API https://api.fda.gov/drug/label.json
and openFDA NDC directory API https://api.fda.gov/drug/ndc.json
(queries and snapshot details in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md)).

The pull, analysis, and packaging steps use the Python standard library only;
`make_figures.py` additionally needs matplotlib (see `requirements.txt`)
and reads only the committed files in `results/`, so the figure can be
regenerated without re-pulling data. The pull streams 4,244 label
documents (full text discarded except a short snippet for spot-checking)
and 34,659 NDC product records from the public openFDA API (the
programming interface openFDA provides for querying its data); raw pulls
are not redistributed here (see `data/README.txt`). Snapshot-dependent:
re-running later will move the numbers as labels revise.

## AI-use disclosure

This analysis was produced with substantial AI assistance (Muse agents directed
by Tanmay Patil, December 29, 2026), including packaging this record and review
passes designed to kill the finding before it was kept — the repackager/marketed
dedupe above is the result of one such pass, and it cut the headline generic
count from a screening-stage 824 to 492. Provenance note: 824 was the count of
unique generic names carrying the phrase in a label revised in 2024 or later at
the screening stage, before the marketed/original-packager dedupe; no artifact
for that intermediate count is committed in this package, so it is reported for
transparency about how the headline shrank under checking, not as a reproducible
result. All headline numbers are outputs of the committed scripts on the cited
public data. This record is Preliminary and has not been peer-reviewed;
independent checking is welcomed and should precede any citation or policy use.
Responsibility for the work is Tanmay Patil's.

Version history and verification logging are recorded in [`CHANGELOG.md`](CHANGELOG.md); the label remains Preliminary.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and the
derived counts and aggregate results authored for this package:
CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). Generic names and
pregnancy-category letters reproduced in the row-level tables are
FDA/openFDA source data, remain under their providers' terms, and are
not relicensed here.

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. The retired phrase "Pregnancy Category" still appears in recently revised US prescription labels. Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: openFDA public label/NDC data (FDA).

Please also cite the source data above, and carry the preliminary
status and the limitations stated in this record with any reuse.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## Related record

The companion record, [Pregnancy is recorded as a reason for leaving trials, but a live-birth adverse-event term appears in 0 of 1,549 contamination-adjusted trials' safety tables (adverse-event-term search only)](../pregnancy-registry-silence/README.md), looks upstream at the public trial evidence behind pregnancy-risk communication. Among ClinicalTrials.gov trials recording pregnancy as a reason a participant left, contamination-adjusted it found adverse fetal-outcome adverse-event terms in the safety tables of 409 of 1,549 trials (26.4%; unadjusted 419/1,571 = 26.7%) but a live-birth adverse-event (AE) term in 0 of 1,549 adjusted (unadjusted 0/1,571; adverse-event-term search only — other registry fields were not searched cohort-wide for normal outcomes, so normal outcomes recorded elsewhere would not appear), with an audited pregnancy-withdrawal rate of 7.20 per 1,000 women enrolled (4,700/652,907; sensitivity 7.0–7.4; cohort-mix average). Read together, the two records describe two separate visibility gaps — this record shows the retired "Pregnancy Category" phrase still present for 492 of 3,481 generic names (14.1% rounded, a phrase-based floor) in labels revised in 2024 or later, while the companion record shows adverse-only AE-term visibility in the public trial registry (live-birth AE term 0/1,549 adjusted, 0/1,571 unadjusted; adverse-event-term search only). They use different denominators and populations (marketed generic names and their labels versus trials and women enrolled), so their numbers must not be combined into a single rate, and neither record by itself proves the other, causation, label noncompliance, or that no pregnancy follow-up happened outside the public record.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
