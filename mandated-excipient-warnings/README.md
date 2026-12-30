# Preliminary: Mandated excipient warnings in original-packager US prescription label documents — tartrazine vs sulfite, with a phenylalanine contrast

**Status: Preliminary. AI-assisted research record; not peer reviewed, not
clinical or regulatory guidance.** Snapshot 2026-12-29, prepared 2026-12-30.
Preliminary means the counts were independently re-run from a fresh
[openFDA](https://open.fda.gov/apis/drug/label/) pull and passed claims,
accessibility, and adversarial audits within this programme, but there has
been no external peer review and the Settled gates at the end remain open.
Back to the [repository index](../README.md).

## In short

US regulations require specific allergy warnings for two inactive ingredients
(excipients): tartrazine (FD&C Yellow No. 5,
[21 CFR 201.20](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-201/subpart-A/section-201.20))
and sulfites
([21 CFR 201.22](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-201/subpart-A/section-201.22)).
We counted, in original-packager human prescription label *documents* listing
these excipients in their composition, how often allergic-type-reaction
warning language appears in the structured label (SPL). A third mandated
statement, phenylalanine for aspartame-containing drugs
([21 CFR 201.21](https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol4/xhtml/CFR-2025-title21-vol4-sec201-21.html)),
was counted as a contrast arm.

**Qualifiers inseparable from every number:** these are label *documents*,
not drugs or products; absence of language in the SPL is **not proof of
regulatory error** — the approved prescribing-information PDF may differ from
the SPL transcription, and carton/container labeling is not fully visible to
this census (see spot-check below). Denominators are composition-captured,
original-packager documents only, not all products containing the excipient
(including repackagers, the tartrazine composition-captured pool would be
405 documents).

## Key numbers

Universe: openFDA drug/label, human prescription, original-packager,
effective 2024-01-01 to 2026-12-30, snapshot 2026-12-29. Presence = excipient
stem within 400 characters of allergic/asthma/hypersensitivity/sensitivity
language in boxed warning / warnings and cautions / warnings / precautions
(safety-section-anywhere, not only the mandated section). SPL-genuine absence
= absent there **and** in every other section (relocation check) **and** not
a stub SPL. Kill criteria were pre-stated ([PRESTATE.md](PRESTATE.md));
provenance in [DATA_PROVENANCE.md](DATA_PROVENANCE.md).

| Measure | Count |
|---|---|
| Tartrazine denominator (in-scope routes, docs / substance-sets) | 110 / 73 |
| Tartrazine warning present | 89/110 (80.9%) |
| Tartrazine tier-absent decomposition | 21 = 1 relocated + 3 stub + 17 genuine |
| **Tartrazine SPL-genuine absence** | **17/110 (15.5%), 13 sets**, max 2 docs/set |
| Sulfite denominator (docs / substance-sets) | 258 / 73 |
| Sulfite warning present | 240/258 (93.0%) |
| Sulfite tier-absent decomposition | 18 = 3 relocated + 5 stub + 10 genuine |
| Sulfite SPL-genuine absence, all documents | 10/258 (3.9%), 8 sets |
| **Sulfite SPL-genuine absence, route-present** | **6/245 (2.4%), 6 sets** |
| Phenylalanine denominator (docs / substance-sets) | 171 / 50 |
| Phenylalanine statement in warning fields | 133/171 (77.8%), all 133 with mg amount |
| Phenylalanine statement anywhere in SPL | 166/171 (97.1%) |
| **Phenylalanine absent anywhere in SPL** | **2/171 (1.2%), 1 set** |

The sulfite route-present rate excludes 13 route-missing documents
(258 − 13 = 245); 4 of the 10 genuine-absence documents are
scope-contestable cosmetic/SPF kits, reported only in the inclusive 10/258
sensitivity. Tartrazine genuine-absence sets include amlodipine/benazepril,
glyburide/metformin, topiramate, celecoxib (×2 each) and benztropine,
pregabalin, etrasimod, levofloxacin, viloxazine, methadone, nifedipine,
fenofibric acid, indomethacin (×1 each). One nifedipine label carries the
201.20(a) declaration "Contains FD&C Yellow No. 5 (tartrazine) as a color
additive" with no allergic-type warning — declaration ≠ warning.

![Bar chart of mandated-warning presence among composition-captured original-packager label documents: tartrazine 80.9% (89/110) and sulfite 93.0% (240/258). Documents, not drugs; SPL absence is not proof of regulatory error.](figures/warning-presence.svg)

*Figure: warning presence by arm, snapshot 2026-12-29. Regenerate with
`python3 code/figure.py`. Denominators are composition-captured
original-packager documents; documents, not drugs.*

## Phenylalanine contrast arm (placement, not absence)

A near-null contrast reported as a decomposition, not a bare presence bar.
Of 171 documents, 38 lack the statement in warning fields: 28 relocated
(patient information / Medication Guide / §8 / principal display panel), 5
with the verbatim statement in the Description field only, 3 stub, and 2
absent anywhere in the SPL (1.2%, one set, one manufacturer). Under the
original relocation definition the 5 Description-field documents would score
as genuine absence (7/171, 4.1%) — a field-mapping artifact. That this
exclusion does not inflate tartrazine/sulfite was checked by an
expanded-lexicon rescan of all 27 genuine-absence documents across all
fields (including "Yellow #5" variants): zero relocated/variant warnings.
The arm fails pre-stated survive criteria standalone (residue 1.2%, one set)
and is included only as contrast. Counts:
[results/phenylalanine.json](results/phenylalanine.json); code:
[code/counts_phenylalanine.py](code/counts_phenylalanine.py).

## Controls, validation, and undercapture

- Positive control: epinephrine documents 87/90 (96.7%) carry sulfite
  warning language. It overlaps the sulfite denominator; excluding it,
  sulfite presence is 153/168 (91.1%). No tartrazine positive control run.
- Hand-validation: 17/17 tartrazine genuine-absence documents
  composition-confirmed, artifact 0/17. All 38 phenylalanine warning-absent
  documents field-inventoried and read; present sample 10/10 with mg amount.
- Negation filter: 5 "contains no sodium bisulfite" tobramycin documents
  hand-caught and excluded from the sulfite denominator (263 API hits → 258).
- Undercapture, computed in [code/counts.py](code/counts.py) and stored in
  [results/summary.json](results/summary.json): 99 documents carry
  tartrazine warning language = 89 in-denominator + 7 out-of-scope-route +
  3 composition escapes; even if all 3 contain and warn, genuine absence is
  17/113 (15.0%). Sulfite: 292 documents carry "sulfite" in warning fields
  (290 warning-present = 240 in-denominator + 50 escapes), so the contrast
  is conservative.
- Era/concentration: genuine tartrazine absence concentrates in
  2026-effective labels (10/17), across 15 labelers for 17 documents,
  including brand labels — not a stale-label artifact.
- Specificity context: "sulfite" in warning fields of 292 of 14,327
  base-universe documents. The pre-stated specificity control was not run
  in original form; this API-count substitute is disclosed, not presented
  as that control. The sulfite arm fails its pre-stated SURVIVE gate and is
  a wounded contrast, not a second headline.

## Carton/container spot-check and sulfite kit scope

All 17 tartrazine exemplars spot-checked against publicly transcribed
principal display panels (DailyMed/mirrors): warning found 0, not found 9,
panel unavailable/image-only 8. No full multi-panel carton was publicly
retrievable, so this does not prove physical cartons lack the warning on
side/back panels; 17/110 is unchanged. 201.20(b) mandates Precautions
placement in professional labeling, so carton-only presence would not by
itself cure SPL absence; the residual caveat is SPL-vs-approved-PI
transcription. The nifedipine declaration is in Description only, not on
its transcribed principal panel.

The 4 contestable sulfite documents are composite cosmetic + OTC-SPF +
hydroquinone kits with no Warnings section and no route, while a component's
labeling publicly carries the sodium metabisulfite warning. Excluded from
the route-present headline, reported as a separate stratum (inclusive
10/258). A census scope decision, not a legal exemption claim: 201.22(a)
reaches "any prescription drug product."

## Novelty (search-bounded, no priority claim)

No prior 201.20/201.22 mandated-warning compliance census was found in
bounded searches at publish time; only the CFR mandate texts. Adjacent prior
art not duplicated here: Duke et al. 2013 (generic adverse-reaction labeling
discordance, 9,105 SPLs), Cheng et al. 2014 (boxed-warning SPL census),
Staiger et al., Cureus 2026 (excipient declaration census, 50,005 oral
listings — declaration-side, closest), Reker et al. 2019 (excipient
prevalence). Bounded-search statement, not a claim of being first.

## Words used here

- **Substance-set:** active substances plus route; documents sharing a set
  are near-duplicates, so set counts guard against one family dominating.
- **Stub SPL:** no indications section; excluded from genuine absence.
- **Relocated:** warning language outside the safety sections.
- **Route-present:** document lists a route; route-missing (mostly kits)
  excluded from that rate.
- **Tier-absent:** absent from safety sections before decomposition.
- **Composition-captured:** excipient detected in composition fields;
  escapes bounded under undercapture.
- **Original-packager:** not a repackager; repackagers are outside universe.

## Limitations / gates owed before Settled

Independent re-run from fresh openFDA reproduced every headline exactly, and
claims/accessibility/adversarial audits were applied at publish. Owed:

1. Approved-PI PDF spot-check on exemplars (SPL-transcription caveat).
2. Full multi-panel carton check if panels become retrievable.
3. Tartrazine positive control; specificity control in pre-stated form.
4. External review. Nothing supports a noncompliance framing without 1–2.

## Reproduce

Prerequisites: Python 3, standard library only, network to api.fda.gov.

```bash
bash reproduce.sh
```

Queries live openFDA, rewrites [results/summary.json](results/summary.json)
and [results/phenylalanine.json](results/phenylalanine.json), asserts
headlines. Live counts may drift; 2026-12-29 snapshot values are the record.
Raw label text is processed in memory and never written; shipped results are
aggregate counts plus per-document identifiers (set_id, brand, substance-set,
effective date) for genuine-absence documents — no raw label excerpts.

## Licenses

Code MIT ([LICENSE-MIT](LICENSE-MIT)); text/figures CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). Source data: openFDA/FDA label
data (public domain US government data); regulation text via eCFR/govinfo.

## AI disclosure

Produced by an AI-assisted research programme directed by Tanmay Patil
(agent workers: generation, counting, hand-validation, independent re-run,
claims/accessibility audits, adversarial review). "Independent" checks are
separate audit workers within the same programme, not external peer review.
Responsibility rests with the named author.
