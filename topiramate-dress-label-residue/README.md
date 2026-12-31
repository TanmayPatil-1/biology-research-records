# Topiramate labels and a 2025–26 hypersensitivity warning: most original-packager labels carry it, four generic applications did not in a December 2026 snapshot

**Status: Preliminary.** Research record / working
analysis, drafted 2026-12-31 from a snapshot dated 2026-12-31.
Not peer-reviewed. Not clinical guidance. See "Verification status" — every count was independently re-pulled 2026-12-31 from openFDA and DailyMed.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record
makes no first, discovery, or priority claim. Status does not transfer
or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Methods](#methods) · [Limits — read before citing](#limits--read-before-citing) ·
[Verification status](#verification-status) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

**What changed.** Topiramate is a prescription medicine used for seizures
and migraine prevention. In October 2025 the US Food and Drug
Administration (FDA) told topiramate brand-name holders to add stronger
warnings about serious allergic-type reactions: DRESS (drug reaction
with eosinophilia and systemic symptoms — a severe reaction that can
affect skin and internal organs), anaphylaxis (a life-threatening
allergic reaction), and angioedema (rapid swelling, sometimes of the
airway). The brand labels carrying the new wording were approved on
6 March 2026.

**What we counted.** We looked at US prescription label documents for
topiramate dated on or after the FDA's October 2025 notification, and
checked whether each document contains the new warning wording. We kept
different kinds of labels separate: single-ingredient topiramate from
the original packager (the company that first packaged the product),
single-ingredient topiramate from repackagers (companies that repackage
and relabel another company's product), and the combination product
phentermine/topiramate. These groups are never added together into one
headline rate, because they answer different questions.

**What we found.** Most labels already carry the warning. Among
single-ingredient, original-packager label documents, 35 of 40 (87.5%)
contained the new wording. Counting each drug application (an FDA
approval file, roughly one product line per company) once, using its
most recent label, 29 of 33 applications (87.9%) carried it — and
4 applications did not: two labelled by Ascend, one labelled by Upsher-Smith, and one
labelled by Dr. Reddy's (manufacturer_name in openFDA, not verified ANDA sponsor). We double-checked those four applications' five label
documents in DailyMed (the official US label library); the warning
wording, and even the word "angioedema", was absent from all five.
Repackager labels lagged further behind (38 of 68 documents, 55.9%),
and the combination product's labels all carried it (4 of 4).

**Why it matters.** A prescriber or patient reading one of the labels
without the new wording would not see the strengthened warning about
these reactions, even though the FDA asked for it in 2025 and the brand
labels adopted it in March 2026. Two labels for the same medicine can
currently describe this risk differently.

**What this does not show.** This is a count of label documents, not of
patients, prescriptions, or products actually sold — a listed label may
belong to a product nobody is currently dispensing. And a missing
warning in this snapshot does **not** prove a company broke the rules:
we did not retrieve a deadline that applies to these generic
applications, so the finding is described as lag or discordance between
labels, not noncompliance. Labels may also have been updated since the
snapshot. The full limits are under
[Limits](#limits--read-before-citing).

**Words used below:** *Label document* — one version of a product's
official prescribing information in the database. *Application* — an
FDA approval file (NDA for a brand-name drug, ANDA for a generic).
*Original packager* — the company that first packaged the product, as
opposed to a *repackager* that relabels it. *Effective date* — the date
a label version takes effect in the database, not necessarily the date
anyone started using it. *Marker phrase* — the exact warning wording we
searched for. *Snapshot* — the state of the database on one date;
labels change after it.

## Key numbers

Preliminary, snapshot 2026-12-31. **Every cell below was independently re-pulled 2026-12-31** from openFDA and DailyMed (see Verification status). Percentages are rounded to one
decimal and are recomputed from the fractions by
`code/reproduce_counts.py`; always quote the fraction with the
percentage. Partitions are separate rows and must not be pooled.

On a phone, this table may scroll sideways; read each row in full, with
its labels and qualifiers, before quoting a number.

| Partition (prescription labels, effective on/after 2025-10-24 unless stated) | Carrying the new warning wording | Not carrying it |
|---|---|---|
| Single-ingredient topiramate, original-packager documents | 35 of 40 (87.5%) | 5 of 40 (12.5%) |
| Single-ingredient topiramate, latest label per application | 29 of 33 applications (87.9%) | 4 of 33 applications (12.1%) |
| Single-ingredient topiramate, repackager documents (context only — not the headline denominator) | 38 of 68 (55.9%) | 30 of 68 (44.1%) |
| Phentermine/topiramate combination, original-packager documents (separate partition) | 4 of 4 (100%) | 0 of 4 |
| Single-ingredient, original-packager documents effective on/after brand approval 2026-03-06 | 34 of 37 (91.9%) | 3 of 37 (8.1%) |
| DailyMed double-check of the 5 documents without the wording | 0 of 5 rescued (wording still absent) | 5 of 5 confirmed absent |

The four applications whose latest label lacked the wording, as named in
the hunt report: ANDA217795 (Ascend, two documents effective
2026-03-13), ANDA218482 (Ascend, effective 2025-12-18), ANDA217694
(Upsher-Smith, effective 2026-06-18), and ANDA217231 (Dr. Reddy's,
effective 2026-02-01). Two of the five documents predate the
6 March 2026 brand approval; three postdate it. The hunt report states
none of the four applications had any label in the frame carrying the
wording ("ever-hit 0 of 4") — independently re-pulled 2026-12-31.

## Figure

![Bar chart with five separate rows, one per label group, showing the share of labels carrying the new topiramate hypersensitivity warning wording in the 31 December 2026 snapshot. Single-ingredient original-packager documents: 35 of 40, 87.5 percent. Latest label per application: 29 of 33, 87.9 percent. Repackager documents, context only: 38 of 68, 55.9 percent. Phentermine/topiramate combination documents: 4 of 4, 100 percent. Documents effective on or after 6 March 2026: 34 of 37, 91.9 percent. Rows are separate groups and must not be added together. All counts are independently re-pulled 2026-12-31 (openFDA + DailyMed); see Verification status. Full numbers are in the Key numbers table and in results/table_partitions.csv.](figures/fig1_partitions.svg)

**Figure in words and numbers:** Five horizontal bars, one per group,
each labelled with its fraction and percentage. The share carrying the
warning wording is 35 of 40 (87.5%) for single-ingredient
original-packager documents; 29 of 33 (87.9%) for the latest label per
application; 38 of 68 (55.9%) for repackager documents (shown for
context, not as the headline); 4 of 4 (100%) for the
phentermine/topiramate combination; and 34 of 37 (91.9%) for
original-packager documents effective on or after the brand approval
date of 6 March 2026. The groups overlap and use different units
(documents versus applications), so they must not be combined into a
single rate. The same numbers are in the table above and in
`results/table_partitions.csv` for anyone who cannot see the image.
Alt text is also kept in `results/figure_alt_text.txt` and
`ACCESSIBILITY.md`.

*Figure 1: Share of topiramate label documents (or, in row 2,
applications) carrying the 2025–26 hypersensitivity warning wording, by
partition, snapshot 2026-12-31. Documents only; absence of the
wording is lag/discordance, not proven noncompliance. All cells
independently re-pulled 2026-12-31.*

## Claim

> On 2025-10-24 the FDA issued a safety-labeling notification under
> section 505(o)(4) for topiramate products covering DRESS,
> anaphylaxis, angioedema, and hypersensitivity. Brand supplements
> carrying the new wording — Topamax (NDA020505/S-068 and
> NDA020844/S-059), Trokendi XR (NDA201635/S-039), and the combination
> Qsymia (NDA022580/S-031) — were approved on 2026-03-06, with brand
> holders asked to submit updated label files (Structured Product
> Labels, SPLs) within 14 days. In a 2026-12-31 snapshot of
> prescription label documents effective on or after 2025-10-24,
> **35 of 40 single-ingredient topiramate original-packager documents
> (87.5%)** contained the marker wording "anaphylaxis and angioedema
> have occurred", and the latest label per application carried it for
> **29 of 33 applications (87.9%)**. The 4 applications without it
> (labelled by Ascend ×2, Upsher-Smith, Dr. Reddy's; manufacturer_name, not verified sponsor) had no label in the frame
> carrying it, and a DailyMed check of their 5 documents rescued 0 of 5.
> Repackager documents carried it in 38 of 68 cases (55.9%, context
> partition) and phentermine/topiramate combination documents in 4 of 4.
> No generic-application deadline was retrieved, so this is label
> lag/discordance in documents only — **not** a finding of
> noncompliance, and not a measure of patient exposure.

Sources for the duty dates are the FDA approval letters and the FDA
Safety Labeling Changes entry listed in `DATA_PROVENANCE.md`. Those links were re-opened and checked 2026-12-31.

## Methods

Full detail is in `METHODS_AND_LIMITATIONS.md`. In brief:

- **Source:** openFDA drug/label data (which republishes DailyMed
  labels), hunt vintage 2026-12-31; prescription (Rx) frame; label
  effective date on or after 2025-10-24, the FDA notification date.
- **Marker:** the normalized phrase "anaphylaxis and angioedema have
  occurred" (spacing/punctuation normalized). The hunt also tested four
  wording variants — "angioedema have occurred", "drug reaction with
  eosinophilia and systemic symptoms", "multiorgan hypersensitivity has
  been reported", and "hypersensitivity reactions including anaphylaxis
  and angioedema" — and reports identical cells (35 of 40 in the
  headline frame) for each. That variant-identity claim was independently re-pulled 2026-12-31
  in the independent re-pull.
- **Partitions:** original-packager versus repackager by the openFDA
  `original_packager_product_ndc` field; single-ingredient versus
  phentermine/topiramate combination kept separate; latest label per
  application derived from application counts and miss metadata in the
  frame (original-packager universe, independently re-derived 2026-12-31).
- **Rescue check:** each of the 5 documents without the marker was
  checked against its DailyMed SPL full text; the hunt reports the
  marker and the word "angioedema" entirely absent in all 5, with
  effective dates agreeing (0 of 5 rescued — independently re-pulled 2026-12-31).
- **Aggregates only:** no raw label files are included in this package.

## Limits — read before citing

- **Documents only.** Counts are label documents and applications, not
  patients, prescriptions, dispensing, or sales. No exposure denominator
  was retrieved; a listed label does not prove a product is shipped or
  dispensed.
- **Absence is not noncompliance.** No deadline applying to the generic
  (ANDA) applications was retrieved. Pending supplements, enforcement
  discretion, exemptions, and database listing quirks are all possible
  explanations this record cannot rule out. Do not describe any named
  company as noncompliant on the basis of this record.
- **Recent duty.** The notification is from October 2025 and brand
  approval from March 2026; some lag is expected while generic labels
  cycle through updates. Two of the five documents without the wording
  predate brand approval.
- **Small miss count.** The headline rests on 4 applications. If their
  labels update before any publication decision, the finding may shrink
  or vanish — labels may update after the snapshot.
- **Field-based partition.** Original-packager versus repackager status
  comes from a database field that can misclassify labelers; it was not
  hand-verified against Drugs@FDA sponsors in the independent re-pull.
- **Phrase search.** A label could warn about these reactions in
  different words the marker and its four variants do not catch; the
  DailyMed check mitigates this only for the 5 miss documents.
- **Snapshot.** Labels revise continuously; numbers describe
  2026-12-31 and will move.
- **Novelty.** The hunt's 2026-12-31 search found only FDA Safety
  Labeling Changes entries and label mirrors, and no prior census of
  generic-label adoption for this change. That search was repeated in the claims lane; no priority claim is made regardless.

## Verification status

Independent lanes re-pulled openFDA (vintage 2026-12-31) and DailyMed
SPL XML on 2026-12-31 and reproduced every cell in the Key numbers
table exactly, including the five marker variants (identical at 35 of
40 in the headline frame) and DailyMed rescue 0 of 5. FDA approval
letters were re-opened: section 505(o)(4) notification 2025-10-24 and
brand supplement approvals 2026-03-06 (Topamax, Trokendi XR, Qsymia,
and Eprontia NDA214679/S-012). No ANDA conformance deadline was
retrieved. The 9 distinct product NDCs on the miss documents were all
active listings (finished, ANDA category, no marketing end date);
listed is not shipped or dispensed, and no exposure denominator was
retrieved. Latest-per-application uses the original-packager universe
(29 of 33); partitions are never pooled. Company names are
manufacturer_name as labelled in openFDA, not verified ANDA sponsors.

## Reproduce

From this folder:

```bash
bash reproduce.sh
```

This runs `code/reproduce_counts.py`, which (a) recomputes every
percentage in this record from the fractions in
`results/table_partitions.csv` and fails loudly on any mismatch, and
(b) prints the openFDA queries a verification lane should use to re-pull
the underlying cells. It does **not** by itself reproduce the hunt
counts from source data — that re-pull is the owed verification step
above, and the script says so when it runs. Python 3 standard library
only; no network access is used by the shipped script.

## AI-use disclosure

This record was produced with substantial AI assistance (Muse agents
directed by Tanmay Patil, December 2026): an AI hunt lane generated and
attack-tested the counts, and a separate AI draft lane assembled this
package from that hunt report, including plain-language rewriting,
tables, figure, and accessibility text. Separate lanes independently re-pulled source data and attack-tested the claim. This record is Preliminary, has not been peer-reviewed, and
independent checking should precede any citation or policy use.
Responsibility for the work is Tanmay Patil's.

Version history is recorded in [`CHANGELOG.md`](CHANGELOG.md); the label
remains Preliminary.

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figure, and the
derived counts and aggregate results authored for this package:
CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). Application numbers,
company names, and label wording reproduced from FDA/openFDA/DailyMed
source data remain under their providers' terms and are not relicensed
here.

## How to cite

This is a Preliminary, non-peer-reviewed research record. If you use its results, cite the record
and its status, e.g.:

> Patil T. Topiramate labels and a 2025–26 hypersensitivity warning:
> most original-packager labels carry it, four generic applications did
> not in a December 2026 snapshot. Preliminary research record (not
> peer-reviewed; produced with substantial AI assistance directed by
> Tanmay Patil), December 2026. Analysis code and aggregate results in
> this repository; source data: FDA approval letters, openFDA, and
> DailyMed.

Please also cite the source data, and carry the preliminary status, the
documents-only scope, and the "absence is not noncompliance" limit with
any reuse.
