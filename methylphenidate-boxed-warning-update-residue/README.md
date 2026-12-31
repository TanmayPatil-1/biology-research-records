# Some methylphenidate label documents still use the older boxed-warning wording (documents only)

**Status: Preliminary.** Research record /
working analysis, snapshot 2026-12-31. **Not peer-reviewed. Not
clinical guidance. Not medical advice.**

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[How the counting works](#how-the-counting-works) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite)

## In plain language

**What changed.** Methylphenidate is a prescription stimulant medicine.
In May 2023 the US Food and Drug Administration (FDA) required updated
boxed warnings — the strongest warning in a drug label, shown in a box —
for prescription stimulants. The new boxed-warning title is
"WARNING: ABUSE, MISUSE, AND ADDICTION". It replaced an older title
about the potential for abuse and dependence.

**What we counted.** On 2026-12-31 we looked at 74 methylphenidate
hydrochloride label documents that contain prescribing information
(the full instructions for prescribers; we call these "PI-bearing"
documents below). We searched the full text of each document for the
exact words "abuse, misuse, and addiction".

**What we found.** 10 of the 74 documents did not contain those exact
words anywhere. That does **not** mean those documents have no boxed
warning: 8 of the 10 retain a pre-2023 abuse-and-dependence boxed
warning section; the other 2 (Ascent ANDA207417, Bryant Ranch
ANDA210139) have no boxed-warning section in the SPL at all, though
abuse/dependence body text is present in all 10. This is a wording-update residue in documents — some label
documents still carry the older wording instead of the standardized
2023 wording. It is a finding about documents only, not about
patients, prescriptions, shipped product, or harm.

**Why it matters, in documents terms.** Two label documents for the
same medicine can describe the same risk in two different boxed-warning
wordings. Anyone reading labels — or building tools that read labels —
meets both versions.

**What this does not show.** It does not show that any company broke a
rule: no FDA implementation deadline was retrieved for this record,
and exemptions, pending label updates, and database listing quirks can
exist. "Listed as Prescription" in a directory is not proof a product
was shipped or dispensed (listed ≠ shipped). The full limits are under
[Limits](#limits--read-before-citing).

**Words used below:** *SPL document* — a Structured Product Label, the
machine-readable official label document. *PI-bearing* — the document
contains prescribing-information fields (indications or warnings), as
opposed to a packaging-only listing. *Original packager* — the company
that originally packaged the product, as opposed to a *repackager* that
relabels another company's product. *Latest per application* — counting
only the most recent document for each drug application, so old
superseded versions cannot inflate the count. *Effective date* — the
revision date stamped on the label document. *DailyMed rescue* — a
second check of the same document in DailyMed (the FDA's label
database) to make sure the words were not simply missing from the
first database's copy.

## Key numbers

Preliminary, 2026-12-31 snapshot (openFDA label data, last
updated 2026-12-29 in the source). Every number below counts
**documents or applications, never patients, prescriptions, or shipped
units**. Read each row in full, with its qualifiers, before quoting a
number. On a phone, this table may scroll sideways.

| Count (2026-12-31 snapshot, documents only) | Value |
|---|---|
| PI-bearing methylphenidate hydrochloride SPL documents with no full-text occurrence of "abuse, misuse, and addiction" | 10 of 74 (13.5%); 64 of 74 contain the phrase somewhere (hit ≠ updated boxed warning) |
| Of those 10 documents, how many are original-packager (not repackager relabels) | 9 of 10 |
| Applications whose latest document misses the phrase | 6 of 47 applications (12.8%); 41 of 47 hit |
| Documents effective in 2026 that miss the phrase | 2 of 27 (7.4%) |
| DailyMed second check ("rescue") of the 10 misses: documents where DailyMed's copy contained the phrase | 0 of 10 |
| Documents effective in 2024 or later that miss the phrase | 5 of 64 |
| Documents effective in 2025 or later that miss the phrase | 3 of 45 |

The same numbers are in machine-readable form in
[`results/table_key_numbers.csv`](results/table_key_numbers.csv) and
[`results/summary.json`](results/summary.json). The six applications
whose latest document misses the phrase are listed in
[`results/table_latest_per_application_misses.csv`](results/table_latest_per_application_misses.csv).

## Figure

![Bar chart with four bars showing the share of documents or applications missing the exact phrase abuse, misuse, and addiction: 10 of 74 PI-bearing documents, 13.5 percent; 6 of 47 applications counting only the latest document per application, 12.8 percent; 2 of 27 documents effective in 2026, 7.4 percent; and 0 of 10 misses rescued by the DailyMed second check, 0 percent. Full numbers are in the table above and in the text below the figure.](figures/fig1_miss_shares.svg)

**Figure in words and numbers:** A bar chart titled "Share missing the
exact phrase 'abuse, misuse, and addiction' (documents only,
2026-12-31)". Four horizontal bars, each labelled with its numerator,
denominator, and percentage: (1) PI-bearing documents, 10 of 74,
13.5%; (2) latest document per application, 6 of 47 applications,
12.8%; (3) documents effective in 2026, 2 of 27, 7.4%; (4) DailyMed
second check of the 10 misses, 0 of 10 rescued, 0%. The bars use
length and text labels only; no information is carried by colour
alone. The underlying numbers are in the Key numbers table above and
in `results/table_key_numbers.csv`, for anyone who cannot see the
image.

*Figure 1: The miss share under four counting rules. The first three
bars count documents or applications missing the phrase; the fourth
bar is a check on the 10 misses, not a miss rate. Generated from
`results/table_key_numbers.csv`.*

## Claim

> On 2026-12-31, **10 of 74 PI-bearing methylphenidate hydrochloride
> SPL documents** in openFDA contained no full-text occurrence of the
> FDA-required 2023 boxed-warning title "abuse, misuse, and addiction"
> anywhere in the document. **9 of the 10** were original-packager
> documents. Counting only the latest document per application,
> **6 of 47 applications** miss the phrase. Among documents effective
> in 2026, **2 of 27** miss it. A DailyMed SPL-XML second check found
> the phrase in **0 of the 10** misses. A pre-2023 abuse-and-dependence
> boxed warning section remains in 8 of the 10; 2 have no
> boxed-warning section in the SPL at all (abuse/dependence body
> text present in all 10). Never quote this as a uniform
> "no boxed warning" finding. Documents, not shipped
> product or patients; absence in a document is not by itself
> noncompliance, and no FDA implementation deadline was retrieved.

Background: on 2023-05-11 the FDA required boxed-warning and other
updates for all prescription stimulants (amphetamine and
methylphenidate products), standardizing abuse, misuse, addiction,
overdose, and never-share language; the former box title "POTENTIAL
FOR ABUSE AND DEPENDENCE" became "WARNING: ABUSE, MISUSE, AND
ADDICTION". Sources are listed in
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). All 9 original-packager
miss applications were listed "Prescription" in Drugs@FDA at the
snapshot — **listed ≠ shipped**; no dispensing or shipment claim is
made. Both immediate-release and extended-release forms appear among
the misses; no form-specific sub-rate is claimed. This record is about
methylphenidate hydrochloride documents only: it is not a class-wide
stimulant rate, and it does not cover dexmethylphenidate or
amphetamine products.

## How the counting works

1. **Census, not a sample.** Every openFDA label document with generic
   name "methylphenidate hydrochloride" was pulled on 2026-12-31
   (source data last updated 2026-12-29).
2. **PI-bearing filter.** Only documents containing prescribing-
   information fields (indications or warnings) were kept: 74
   documents. Packaging-only listings are excluded so they cannot
   inflate either side.
3. **Exact-phrase full-text search.** Each document's full text was
   searched for "abuse, misuse, and addiction" (case-insensitive).
   10 documents had zero occurrences; 64 had at least one. An alias
   check found the older "abuse and dependence" framing retained in
   the misses, so the gap is not an exact-phrase spelling trap.
4. **Repackager check.** 9 of the 10 misses are original-packager
   documents; the sole repackager miss was Bryant Ranch Prepack,
   effective 2024-01-10. The residue is not a repackager artifact.
5. **Latest-per-application check.** Keeping only the newest document
   per application (a document listing more than one application
   number counts for each application it lists), 6 of 47 applications
   still miss (Ascent
   ANDA207417; Ascend ANDA211647 and ANDA211779; Quagen ANDA213567;
   SpecGx ANDA075629; KVK-Tech ANDA207488). The residue is not
   superseded-version pooling.
6. **Vintage strata.** Misses by effective date: 5 of 64 documents
   effective in 2024 or later; 3 of 45 effective in 2025 or later;
   2 of 27 effective in 2026 (Golden State, effective 2026-08-11;
   KVK-Tech extended-release, effective 2026-11-12, also the latest
   document for its application). 5 of the 10 misses took effect
   after the 2023-05-11 FDA action (latest-per-application post-duty 3 of 6); miss effective dates range from
   2021-01-29 to 2026-11-12.
7. **DailyMed rescue.** Each of the 10 misses was re-checked in
   DailyMed's SPL-XML copy: the phrase occurred 0 times in all 10
   (rescue 0 of 10), so the absence is in the documents, not only in
   one database's copy.

## Limits — read before citing

- **Documents only.** Every count is label documents or applications.
  Nothing here measures patients, prescriptions, dispensing, shipped
  units, exposure, or harm, and no lives/patients framing is
  supported by this record.
- **Never a uniform "no boxed warning".** 8 of the 10 documents
  retain a pre-2023 abuse-and-dependence boxed warning section
  (former title varies by product); 2 have no boxed-warning section
  in the SPL at all, with abuse/dependence body text present in
  all 10. The finding is that the standardized 2023 wording is absent.
- **Absence ≠ noncompliance.** No FDA implementation deadline was
  retrieved in this work. Exemptions, pending supplements (label
  changes awaiting FDA action), enforcement discretion, and SPL
  listing artifacts may explain individual documents. This record
  measures what the public label corpus says, not why.
- **Listed ≠ shipped.** "Listed Prescription" in Drugs@FDA is a
  directory listing, not proof of shipment, dispensing, or sales.
- **Exact phrase.** The search is for the exact 2023 title phrase. A
  document could discuss misuse in other words; the alias check
  (older framing retained; "misuse" appearing only once per DailyMed
  XML in the misses) limits, but does not erase, this concern.
- **Search-defined frame.** The census is search-defined; 1 miss
  (KVK-Tech ANDA207488) has generic name ending "EXTENDED RELEASE".
  Exact-generic sensitivity: 9/73, latest 5/46, eff2026 1/26 — the
  residue does not depend on it. One eff2026 miss (Golden State) was
  superseded 7 days later within its application.
- **One generic name, one snapshot.** Methylphenidate hydrochloride
  only — not dexmethylphenidate, not amphetamines, not a stimulant
  class rate. Counts will move as labels revise; re-running later
  will not reproduce the 2026-12-31 snapshot exactly.
- **Novelty is narrow.** The FDA owns the 2023 action and its
  rationale. The contribution claimed here is only the dated residue
  census of documents; no priority claim is made.

## Reproduce

One command, from this folder:

```bash
bash reproduce.sh
```

This runs `code/reproduce.py` (Python 3 standard library only; needs
an internet connection for the public openFDA label API). It re-pulls
the methylphenidate hydrochloride label census, applies the PI-bearing
filter and exact-phrase search described above, and writes only
aggregate counts to `results/` — raw label text is held in memory and
never written into this package. It then prints the regenerated
counts next to the committed 2026-12-31 snapshot (10/74; 9/10
original-packager; 6/47 latest-per-application; 2/27 effective-2026).
Because labels revise, a later re-run may differ; drift is reported
as a note, not a failure. The DailyMed rescue (0 of 10) is an archived
aggregate from the snapshot check described in
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md); the script prints the
miss list so the DailyMed check can be repeated by hand.

**Public data:** openFDA label API
https://api.fda.gov/drug/label.json and DailyMed
https://dailymed.nlm.nih.gov/ (queries and snapshot details in
[`DATA_PROVENANCE.md`](DATA_PROVENANCE.md)).

## AI-use disclosure

This analysis was produced with substantial AI assistance (Muse
agents directed by Tanmay Patil, December 2026), including drafting
this record and adversarial review passes designed to kill the finding
before it was kept — the original-packager, latest-per-application,
vintage, and DailyMed checks above are the result of those passes.
All headline numbers are outputs of the census described here on the
cited public data. This record is Preliminary and has **not been peer-reviewed**; independent checking is
welcomed and should precede any citation or policy use.
Responsibility for the work is Tanmay Patil's.

Version history is recorded in [`CHANGELOG.md`](CHANGELOG.md); the
label remains Preliminary.

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and
the derived counts and aggregate results authored for this package:
CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). Application
numbers, company names, and label phrases reproduced in the tables are
FDA/openFDA/DailyMed source data, remain under their providers' terms,
and are not relicensed here.

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, with the documents-only
qualifiers, e.g.:

> Patil T. Some methylphenidate label documents still use the older
> boxed-warning wording (documents only). Preliminary research record
> (not peer-reviewed; produced with substantial AI assistance directed
> by Tanmay Patil), snapshot December 31, 2026: 10 of 74 PI-bearing
> methylphenidate hydrochloride SPL documents contained no full-text
> occurrence of "abuse, misuse, and addiction" (9 of 10
> original-packager; 6 of 47 applications latest-per-application;
> 2 of 27 documents effective in 2026; DailyMed rescue 0 of 10); a
> pre-2023 boxed warning section remains in 8 of the 10 (2 have no
> boxed-warning section in the SPL). Source data:
> openFDA and DailyMed public label data (FDA / National Library of
> Medicine).

Please also cite the source data above, and carry the preliminary
status and the limitations stated in this record with any reuse.

[Back to plain-language summary](#in-plain-language)
