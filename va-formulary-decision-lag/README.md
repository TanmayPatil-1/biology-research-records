# By October 2026, VA formulary newsletters had decided 28 of 46 FDA novel drugs approved in 2025 — 24 Not Added, 4 Added with prior authorization, 0 Added without, and 18 with no decision in the complete January 2025–October 2026 archive

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance. A census of published formulary
decisions by a stated date, not a measure of whether any veteran could get
any drug.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record
makes no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**Second-coding status: exact replication.** A second coder, blind to the
first extraction, independently re-extracted all 21 newsletters against the
frozen 46-drug denominator and reproduced every total exactly, drug by drug
with zero mismatches: 28 decided, 24 Not Added, 4 Added with prior
authorization, 0 Added without, 18 with no decision as of October 2026,
decided-only median lag 8.5 months. This is two-coder agreement within one
AI-assisted programme, not external peer review.

**License:** code MIT; written notes and derived results CC BY 4.0 — see
[License](#license). **To reproduce the arithmetic:** run `./reproduce.sh`
(one command; see [Reproduction](#reproduction)).

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Words used below](#words-used-below) ·
[Per-drug table](#per-drug-table-all-46-drugs) · [Methods](#methods) ·
[What this does not prove](#what-this-does-not-prove) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) · [Data and sources](#data-and-sources) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[Related records](#related-records)

## Plain-language summary

### What we looked at

When the U.S. Food and Drug Administration (FDA) approves a brand-new drug,
the Department of Veterans Affairs (VA) still decides separately whether to
put it on the VA National Formulary, the VA's list of preferred drugs. The
VA Pharmacy Benefits Management service (PBM) publishes those decisions in
monthly newsletters. We took every novel drug the FDA's Center for Drug
Evaluation and Research (CDER) approved in calendar year 2025 — 46 drugs —
and read every PBM decision newsletter in the VA archive from January 2025
through October 2026 — 21 newsletters. For each drug we recorded whether a
newsletter decision had appeared by October 2026, what it said, and how
many whole months passed between the approval month and the newsletter
month. The quantity measured (the estimand) is the **first disposition
published in the VA PBM newsletter (Ez-Minutes) archive, January
2025–October 2026, as of October 2026**. It is never a measure of internal
decision lag, rejection, dispensing, or patient access.

### What the newsletters show

By October 2026, a decision had appeared for **28 of the 46 drugs
(60.9%)**. Of all 46: **24 were Not Added** to the formulary, **4 were
Added with prior authorization** (an extra approval step before
prescribing), **0 were Added without prior authorization**, and **18 had
no decision in any archived newsletter as of October 2026**. The zero is
substantially by-design for this cohort: novel branded and specialty
drugs are exactly the class VA adds, if at all, with prior authorization
or criteria, while Added-without-prior-authorization entries are
typically older generics, biosimilars, and supplies, which a novel-drug
denominator excludes by construction. It is reported for completeness,
not as a surprising finding.

Among only the 28 drugs that had a decision, 24 of 28 (85.7%) were Not
Added and the median wait from approval month to newsletter month was
8.5 months. Those two numbers describe the decided group only. They are
not rates for all 46 drugs, because the 18 undecided drugs may be decided
later, in either direction, after a longer wait.

Drugs approved earlier had more time to be decided. Among the 34 drugs
approved by October 2025 — so each had at least 12 months of follow-up in
the archive — **23 of 34 (67.6%) had a decision by October 2026**. Among
the 12 drugs approved in November–December 2025, only 5 of 12 (41.7%) had
a decision, which is expected: they had only 10–11 months of follow-up.
This is why every number here is stated as "decided by October 2026,"
never as a final outcome.

### What "Not Added" and "no decision" do not mean

A formulary listing is not the same as a patient receiving a drug, and
"Not Added" does not mean a veteran can never get the drug: VA clinicians
can request non-formulary drugs for individual patients, and some Not
Added drugs have published criteria for such requests. "No decision in the
archive" does not mean VA never looked at the drug, and it does not mean
the drug was refused. It means only that no decision for it appears in the
21 archived newsletters through October 2026. This record therefore says
nothing about dispensing, patient access, or patient harm.

## Key numbers

As of October 2026, all counts below are first dispositions appearing in the complete VA PBM newsletter (Ez-Minutes)
archive, January 2025–October 2026 (21 newsletters; no September 2025
issue is listed and issue numbering is continuous across that month —
see [Limitations](#limitations)), for the 46 FDA CDER
novel drugs approved in 2025.

| Measure | Count | Share |
|---|---|---|
| Novel drugs approved by FDA CDER in 2025 (denominator) | 46 | 100% |
| Decision in archive by October 2026 | 28/46 | 60.9% |
| Not Added | 24/46 | 52.2% of all 46; 85.7% of the 28 decided only |
| Added with prior authorization | 4/46 | 8.7% of all 46; 14.3% of the 28 decided only |
| Added without prior authorization | 0/46 | 0.0% |
| Removed | 0/46 | 0.0% |
| No decision in archive through October 2026 | 18/46 | 39.1% |
| Median approval-to-newsletter lag, decided drugs only (n = 28) | 8.5 months | range 3–17 months; not a population lag |
| Decided by October 2026, approvals with at least 12 months of follow-up (approved by October 2025) | 23/34 | 67.6% |
| Decided within 12 months of approval, same 34-drug group | between 16/34 and 26/34 | 47.1%–76.5%; bounds, not a rate (see Methods) |
| Decided by October 2026, January–June 2025 approvals | 12/16 | 75.0% |
| Decided by October 2026, November–December 2025 approvals | 5/12 | 41.7% |

Lag bands among the 28 decided drugs: 10 of 28 decided within 6 months,
11 of 28 in 7–12 months, and 7 of 28 after more than 12 months.

Never quote 85.7% or the 8.5-month median without the words "among the
28 of 46 drugs decided in the January 2025–October 2026 newsletter
archive." They are decided-only figures, never population rates for VA
decision-making.

## Words used below

- **Formulary** — a health system's list of preferred drugs. The VA
  National Formulary (VANF) is the VA's national list. Listing is a
  prescribing-preference decision, not proof a drug was dispensed.
- **PBM** — VA Pharmacy Benefits Management, the VA service that publishes
  the monthly formulary-decision newsletters used here.
- **Novel drug** — in the FDA CDER list used here, a drug never before
  approved or marketed in the United States. Cell and gene therapies,
  vaccines, and diagnostics approved through other FDA centers are not in
  the 46.
- **Not Added** — the newsletter decision heading meaning the drug was not
  added to the VANF. A clinician may still request it as a non-formulary
  drug for an individual patient.
- **Added with prior authorization (PA)** — added to the VANF, but a
  prescriber must get an extra approval, usually against published
  criteria, before it is dispensed.
- **Added without prior authorization** — added to the VANF with no extra
  approval step. No drug in this cohort received this decision by
  October 2026.
- **Lag** — the calendar-month index difference from the FDA approval
  month to the newsletter month. It is a month-level measure (about plus
  or minus one month against any day-level interval), not an exact day
  count, and the newsletter month may follow the internal decision date.
  It dates the first published disposition, not VA's internal review.
- **Decided-only** — computed over the 28 drugs with a decision in the
  archive, excluding the 18 without one. Decided-only figures must never
  be read as figures for all 46.
- **Follow-up / censoring** — a drug approved in December 2025 could only
  be observed for 10 months before the archive ends in October 2026, so
  "no decision yet" is partly a calendar fact. Grouping by how much
  follow-up each drug had (for example, at least 12 months) keeps that
  visible instead of pooling all 46 as if observed equally long.
- **CFU (Criteria for Use)** — published VA criteria governing when a drug
  may be used, including some non-formulary drugs. A CFU or monograph date
  is not a formulary decision date and is never used as one here.

## Per-drug table (all 46 drugs)

One row per drug, in FDA approval-date order. "No decision in archive"
means no decision for that drug appears in any of the 21 archived
newsletters, January 2025–October 2026. The same table is in
`data/va_formulary_decisions_2025_cohort.csv`.

| Drug | FDA approval date | VA newsletter decision | Newsletter month | Lag (months) |
|---|---|---|---|---|
| Datroway (datopotamab deruxtecan-dlnk) | 2025-01-17 | Not Added | [May 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202605_PBM_Internet_Formulary_Decisions.pdf) | 16 |
| Grafapex (treosulfan) | 2025-01-21 | Not Added | [June 2026 newsletter (PDF)](https://pbm.va.gov/PBM/nationalformulary/Decision_Document/202606_PBM_Internet_Formulary_Decisions.pdf) | 17 |
| Journavx (suzetrigine) | 2025-01-30 | Not Added | [May 2025 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202505VANationalFormularyDecisions.pdf) | 4 |
| Gomekli (mirdametinib) | 2025-02-11 | No decision in archive | — (none as of October 2026) | — |
| Romvimza (vimseltinib) | 2025-02-14 | Not Added | [June 2026 newsletter (PDF)](https://pbm.va.gov/PBM/nationalformulary/Decision_Document/202606_PBM_Internet_Formulary_Decisions.pdf) | 16 |
| Blujepa (gepotidacin) | 2025-03-25 | Not Added | [May 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202605_PBM_Internet_Formulary_Decisions.pdf) | 14 |
| Qfitlia (fitusiran) | 2025-03-28 | No decision in archive | — (none as of October 2026) | — |
| Vanrafia (atrasentan) | 2025-04-02 | Not Added | [November 2025 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2025-11_PBMInternetFormularyDecisions.pdf) | 7 |
| penpulimab-kcqx (no brand) | 2025-04-23 | No decision in archive | — (none as of October 2026) | — |
| Imaavy (nipocalimab-aahu) | 2025-04-29 | Not Added | [January 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2026-01_PBMInternetFormularyDecisions.pdf) | 9 |
| Avmapki Fakzynja Co-Pack (avutometinib/defactinib) | 2025-05-08 | Added with prior authorization | [July 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202607_PBM_Internet_Formulary_Decisions.pdf) | 14 |
| Emrelis (telisotuzumab vedotin-tllv) | 2025-05-14 | Not Added | [November 2025 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2025-11_PBMInternetFormularyDecisions.pdf) | 6 |
| Tryptyr (acoltremon) | 2025-05-28 | Not Added | [August 2025 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202508VANationalFormularyDecisions.pdf) | 3 |
| Enflonsia (clesrovimab-cfor) | 2025-06-09 | No decision in archive | — (none as of October 2026) | — |
| Ibtrozi (taletrectinib) | 2025-06-11 | Added with prior authorization | [August 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202608_PBM_Internet_Formulary_Decisions.pdf) | 14 |
| Andembry (garadacimab-gxii) | 2025-06-16 | Not Added | [August 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202608_PBM_Internet_Formulary_Decisions.pdf) | 14 |
| Lynozyfic (linvoseltamab-gcpt) | 2025-07-02 | Not Added | [July 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202607_PBM_Internet_Formulary_Decisions.pdf) | 12 |
| Zegfrovy (sunvozertinib) | 2025-07-02 | No decision in archive | — (none as of October 2026) | — |
| Ekterly (sebetralstat) | 2025-07-03 | No decision in archive | — (none as of October 2026) | — |
| Anzupgo (delgocitinib) | 2025-07-23 | Not Added | [December 2025 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2025-12_PBMInternetFormularyDecisions.pdf) | 5 |
| Sephience (sepiapterin) | 2025-07-28 | No decision in archive | — (none as of October 2026) | — |
| Vizz (aceclidine) | 2025-07-31 | Not Added | [October 2025 newsletter (PDF)](https://pbm.va.gov/PBM/nationalformulary/Decision_Document/202510VANationalFormularyDecisions.pdf) | 3 |
| Modeyso (dordaviprone) | 2025-08-06 | No decision in archive | — (none as of October 2026) | — |
| Hernexeos (zongertinib) | 2025-08-08 | No decision in archive | — (none as of October 2026) | — |
| Brinsupri (brensocatib) | 2025-08-12 | Not Added | [December 2025 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2025-12_PBMInternetFormularyDecisions.pdf) | 4 |
| Dawnzera (donidalorsen) | 2025-08-21 | Not Added | [August 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202608_PBM_Internet_Formulary_Decisions.pdf) | 12 |
| Wayrilz (rilzabrutinib) | 2025-08-29 | No decision in archive | — (none as of October 2026) | — |
| Keytruda Qlex (pembrolizumab/berahyaluronidase alfa-pmph) | 2025-09-19 | Added with prior authorization | [May 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202605_PBM_Internet_Formulary_Decisions.pdf) | 8 |
| Forzinity (elamipretide) | 2025-09-19 | No decision in archive | — (none as of October 2026) | — |
| Inluriyo (imlunestrant) | 2025-09-25 | Added with prior authorization | [August 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202608_PBM_Internet_Formulary_Decisions.pdf) | 11 |
| Palsonify (paltusotine) | 2025-09-25 | Not Added | [July 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202607_PBM_Internet_Formulary_Decisions.pdf) | 10 |
| Rhapsido (remibrutinib) | 2025-09-30 | Not Added | [January 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2026-01_PBMInternetFormularyDecisions.pdf) | 4 |
| Jascayd (nerandomilast) | 2025-10-07 | Not Added | [April 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202604_PBM_Internet_Formulary_Decisions.pdf) | 6 |
| Lynkuet (elinzanetant) | 2025-10-24 | Not Added | [September 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202609_PBM_Internet_Formulary_Decisions.pdf) | 11 |
| Kygevvi (doxecitine/doxribtimine) | 2025-11-03 | No decision in archive | — (none as of October 2026) | — |
| Komzifti (ziftomenib) | 2025-11-13 | No decision in archive | — (none as of October 2026) | — |
| Redemplo (plozasiran) | 2025-11-18 | Not Added | [March 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202603_PBM_Internet_Formulary_Decisions.pdf) | 4 |
| Hyrnuo (sevabertinib) | 2025-11-19 | No decision in archive | — (none as of October 2026) | — |
| Voyxact (sibeprenlimab-szsi) | 2025-11-25 | Not Added | [October 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202610_PBM_Internet_Formulary_Decisions.pdf) | 11 |
| Lerochol (lerodalcibep-liga) | 2025-12-12 | Not Added | [May 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202605_PBM_Internet_Formulary_Decisions.pdf) | 5 |
| Nuzolvence (zoliflodacin) | 2025-12-12 | No decision in archive | — (none as of October 2026) | — |
| Cardamyst (etripamil) | 2025-12-12 | No decision in archive | — (none as of October 2026) | — |
| Exdensur (depemokimab-ulaa) | 2025-12-16 | Not Added | [August 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202608_PBM_Internet_Formulary_Decisions.pdf) | 8 |
| Myqorzo (aficamten) | 2025-12-19 | No decision in archive | — (none as of October 2026) | — |
| Yartemlea (narsoplimab-wuug) | 2025-12-23 | No decision in archive | — (none as of October 2026) | — |
| Nereus (tradipitant) | 2025-12-30 | Not Added | [July 2026 newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202607_PBM_Internet_Formulary_Decisions.pdf) | 7 |
## Methods

**Denominator.** The FDA page "Novel Drug Approvals for 2025" lists 46
drugs CDER approved in 2025 that had never before been approved or
marketed in the United States. All 46 are kept in the denominator,
including drugs for rare, pediatric, or infant conditions that VA may
review slowly or never queue; dropping them would inflate every share.
One near-miss was excluded on purpose: Aqvesme (mitapivat, December 23,
2025) is a new brand and indication for a molecule already approved as
Pyrukynd, and it is not in FDA's 46.

**Decision source.** The VA PBM National Formulary archive page lists
monthly formulary-decision newsletters. All 21 newsletters it lists for
January 2025–October 2026 were read in full, and each of the 46 drugs was
matched against the verbatim decision headings in those newsletters:
Added without prior authorization, Added with prior authorization, Not
Added, or Removed. No cohort drug was decided twice in the archive, and
no earlier decision contradicted the one recorded. Formulation or
indication re-reviews of older molecules (for example, new forms of
previously approved drugs) were not counted as decisions for this cohort;
Keytruda Qlex is counted because it is itself one of the 2025 novel
approvals.

**Lag.** Calendar-month index difference from approval month to
newsletter month (about plus or minus one month against any day-level
interval). This dates the first published disposition in the archive;
internal VA review start dates are not published in the newsletters and
are not estimated here, so this record never claims an internal
decision-lag.

**Bounds for "decided within 12 months."** Among the 34 drugs approved by
October 2025, 16 are known from the archive to have been decided within
12 months of approval, and 11 had no decision in the archive as of
October 2026. At most 10 of those 11 could have a hidden decision within
12 months: the 10 approved by August 2025 could in principle appear in a
hypothetical off-archive September 2025 issue, while the eleventh,
Forzinity (approved September 19, 2025), would require a same-month
lag-0 decision there, and any decision published after the archive ends
(November 2026 or later) for a drug approved by October 2025 has a lag of
at least 13 months by construction. The honest statement is therefore
the bound 16/34 to 26/34 (47.1%–76.5%), not a single rate. The lower
bound, 16/34, is proven by the archive itself.

**Two-coder status.** Two coders extracted all 21 newsletters
independently; the second coder was blind to the first extraction and to
the earlier hunt reports. They agreed exactly, drug by drug, on the
decided set, decision types, and newsletter months (hence on every lag
and total). One staging-table error was caught and fixed in packaging:
Avmapki Fakzynja Co-Pack is Added with prior authorization, July 2026
newsletter, lag 14 months, as both coders recorded; an intermediate
coding file had left that row as "No decision."

**Sensitivities (as of October 2026).** Keytruda Qlex is a new
combination product (pembrolizumab with berahyaluronidase alfa) built on
an already-marketed antibody, and it is in FDA's 46 as a novel approval;
it is retained in the headline counts and disclosed here. Excluding it,
the decided group is 27 drugs: 24 of 27 Not Added, 3 Added with prior
authorization, decided-only median lag 9.0 months. Separately, 3 of the
24 Not Added entries are indication-qualified (Brinsupri, Imaavy,
Rhapsido), each for the indication of the novel approval, and they count
as decisions in the headline coding. Excluding those 3, matched falls to
25 of 46 and the decided-only median lag rises to 10 months. Neither
sensitivity changes the decision-by-date framing.

## What this does not prove

- It does not prove any veteran was denied, delayed, or harmed. Formulary
  status is not dispensing, and dispensing is not access: non-formulary
  requests and Criteria for Use pathways exist, including for some Not
  Added drugs in this cohort.
- It does not prove the 18 undecided drugs will be Not Added, or that they
  were never reviewed. Monographs or Criteria for Use exist for some of
  them, and decisions after October 2026 are outside this archive.
- It does not prove VA is slower or faster than any other payer, or than
  VA in an earlier era. No comparison group was measured; the older
  Government Accountability Office (GAO) figures in
  [Prior work](#prior-work) used a different denominator and are not
  pooled with these.
- It does not prove the decisions were wrong. A Not Added decision can
  reflect comparative-effectiveness, safety, or cost judgments this
  record does not evaluate.
- It is not a "rejection rate." It is a federal committee
  decision-by-date census. It must not be pooled with the related records
  on commercial branded-formulary rejections or state step-therapy
  exception denials, which count different populations in different units.

## Limitations

- **September 2025 gap.** No September 2025 issue is listed in the
  archive, and issue numbering is continuous across that month (August
  2025 is Volume 4, Issue 8; October 2025 is Issue 9), which is
  consistent with no issue having been published. An off-archive issue
  remains a logical possibility only; if one existed, at most the 10
  undecided drugs approved by August 2025 could have a decision hidden
  there (see the bounds in [Methods](#methods)).
- **Archive end date.** The archive page was last updated December 1,
  2026, and lists October 2026 as the latest newsletter. November and
  December 2026 decisions, if taken, were not yet posted and are not
  counted. Every figure is "by October 2026."
- **Month-level timing.** Lag is measured in whole months to the
  newsletter month, not days to an internal decision date.
- **Coder agreement is not correctness.** Two blind coders agreed
  exactly, which removes single-coder transcription risk, but both read
  the same archive under the same coding rules; a shared misreading of a
  heading convention would survive. Small counts (for example, Added
  with prior authorization, 4/46 as of October 2026) move by a visibly
  large share if even one row is wrong.
- **Eligibility mix.** The denominator includes rare, pediatric, and
  infant-indication drugs VA may never queue, alongside adult oncology
  and hematology drugs undecided 11–15 months after approval. The census
  reports both facts; it does not adjust the denominator.
- **Dosage-form specificity.** VANF status can differ by dosage form. A
  decision recorded here is the newsletter decision for the approved
  product; it does not describe every form of the molecule.

## Prior work

The latest prior quantification of VA formulary decision timing found in
searches on December 30, 2026 is GAO-10-776 (2010), which reviewed drugs
VA considered in 2008–2009 and found most reviews completed within a year
of FDA approval. Its denominator was drugs VA chose to consider, not all
FDA novel approvals, so its figures are not comparable head-to-head with
this census and no slowdown or speedup claim is made. No 2020–2026 VA
decision-lag quantification was found; that is a search result, not a
priority claim.

- [GAO-10-776, "VA Health Care: VA Uses a Formulary System to Manage Cost
  and Quality" (product page)](https://www.gao.gov/products/gao-10-776)

## Reproduction

One command, from this directory:

```bash
./reproduce.sh
```

This runs `code/reproduce.py` with the system Python 3 (standard library
only, no network). It reads
`data/va_formulary_decisions_2025_cohort.csv`, recomputes every count,
share, lag median, follow-up group, and bound in
[Key numbers](#key-numbers), prints them, writes
`results/aggregate_results.csv`, and exits non-zero if any recomputed
value disagrees with the value printed in this README. Exit code 0 means
the arithmetic reproduces from the shipped per-drug table.

Reproducing the extraction itself — the step that checks the table
against the source documents — is manual by design: open the
[VA PBM National Formulary archive page](https://www.pbm.va.gov/NationalFormulary.asp),
open each of the 21 newsletters from January 2025 through October 2026,
and check each drug's decision heading and newsletter month against the
per-drug table, including the newsletter PDF linked from each decided
row. That is how the blind second coder verified this record; the script
does not fetch the newsletters and does not claim to verify the
extraction.

## Data and sources

Public facts only; no patient-level data, no raw newsletter PDFs are
redistributed in this package.

- Cohort: [FDA, "Novel Drug Approvals for 2025" (46 CDER novel
  approvals)](https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2025)
- Decisions: [VA Pharmacy Benefits Management, National Formulary archive
  page (newsletter list, last updated December 1,
  2026)](https://www.pbm.va.gov/NationalFormulary.asp)
- All 21 newsletter PDFs read for this record, verbatim URLs (no
  September 2025 issue is listed; numbering is continuous across that
  month). Filename patterns changed over time, so these are copied, not
  guessed:
  - [January 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202501VANationalFormularyDecisions.pdf)
  - [February 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202502VANationalFormularyDecisions.pdf)
  - [March 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202503VANationalFormularyDecisions.pdf)
  - [April 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202504VANationalFormularyDecisions.pdf)
  - [May 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202505VANationalFormularyDecisions.pdf)
  - [June 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202506VANationalFormularyDecisions.pdf)
  - [July 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202507VANationalFormularyDecisions.pdf)
  - [August 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202508VANationalFormularyDecisions.pdf)
  - [October 2025 VA formulary decisions newsletter (PDF)](https://pbm.va.gov/PBM/nationalformulary/Decision_Document/202510VANationalFormularyDecisions.pdf)
  - [November 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2025-11_PBMInternetFormularyDecisions.pdf)
  - [December 2025 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2025-12_PBMInternetFormularyDecisions.pdf)
  - [January 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/2026-01_PBMInternetFormularyDecisions.pdf)
  - [February 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202602_PBM_Internet_Formulary_Decisions.pdf)
  - [March 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202603_PBM_Internet_Formulary_Decisions.pdf)
  - [April 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202604_PBM_Internet_Formulary_Decisions.pdf)
  - [May 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202605_PBM_Internet_Formulary_Decisions.pdf)
  - [June 2026 VA formulary decisions newsletter (PDF)](https://pbm.va.gov/PBM/nationalformulary/Decision_Document/202606_PBM_Internet_Formulary_Decisions.pdf)
  - [July 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202607_PBM_Internet_Formulary_Decisions.pdf)
  - [August 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202608_PBM_Internet_Formulary_Decisions.pdf)
  - [September 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202609_PBM_Internet_Formulary_Decisions.pdf)
  - [October 2026 VA formulary decisions newsletter (PDF)](https://www.pbm.va.gov/PBM/nationalformulary/Decision_Document/202610_PBM_Internet_Formulary_Decisions.pdf)
- Shipped data: `data/va_formulary_decisions_2025_cohort.csv` (46 rows:
  drug with generic name, FDA approval date, first VA newsletter
  disposition as of October 2026, newsletter month, lag in whole months,
  and the newsletter PDF URL for decided rows) and
  `results/aggregate_results.csv` (written by the reproduction script).
  Each decided row in the per-drug table also links its own newsletter.

Formulary Advisor effective dates and Criteria for Use or monograph dates
are not decision dates and were not used as such anywhere in this record.

## AI-use disclosure

This record was produced with substantial AI assistance: Muse agents
directed by Tanmay Patil extracted the newsletters, computed the counts,
and drafted this text. The extraction was done twice, by two coders
working independently within the programme, with exact agreement.
Responsibility for the work is Tanmay Patil's. It is not peer-reviewed
and is not clinical, prescribing, or benefits guidance.

## License

Code (`code/`, `reproduce.sh`) is MIT-licensed; written notes and derived
results are licensed CC BY 4.0. See `LICENSE-MIT` and
`LICENSE-CC-BY-4.0` in this directory. The underlying FDA and VA source
documents are U.S. federal publications reached through the links above;
they are not redistributed here and are not relicensed by this record.

## Repository layout

- `README.md` — this record.
- `CHANGELOG.md` — dated entries; status stays Preliminary.
- `ACCESSIBILITY.md` — accessibility audit of this package.
- `data/va_formulary_decisions_2025_cohort.csv` — per-drug table, 46 rows.
- `code/reproduce.py` — recomputes all headline numbers from the CSV.
- `reproduce.sh` — one-command reproduction entry point.
- `results/aggregate_results.csv` — aggregate output written by the
  reproduction script.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — license texts and scope notes.

There are no figures in this record; every result is stated in text and
tables, so no image alternative text is needed.

## How to cite

Tanmay Patil. "By October 2026, VA formulary newsletters had decided 28
of 46 FDA novel drugs approved in 2025" (va-formulary-decision-lag),
Biology Research Records, Preliminary research record, December 30, 2026.
Cite with the Preliminary status, the October 2026 archive end date, and
the decided-only qualifier on the 85.7% and 8.5-month figures.

## Related records

- [Branded formulary rejections — commercial counter fill attempts
  (different population and unit; do not pool)](../branded-formulary-rejections/README.md)
- [Step-therapy exception denials — state exception requests (different
  population and unit; do not pool)](../step-therapy-exception-denials/README.md)
