# PRESTATE — levothyroxine-biotin-lag (definitions frozen at staging, 2026-12-30)

Screen-stage counts were already known when this prestate was written
(source package, 2026-12-30); what is frozen here, before any push, is
the estimand, lexicon, qualifiers, and gates below. Numbers must not
change in staging: oral 6/17 present, 11/17 absent; Synthroid 1/1;
ANDA generics 5/7; NDA authorized-generic/unbranded 0/4 (supersedes hunt-stage generic-named 5/11); other oral brands 0/5; intravenous 2/12.
No publish/outreach/contact/spend in-lane. Held material untouched.
Aggregates only; no raw label text in the package.

## Estimand / universe / classifier (frozen)

Unit: label documents (SPLs), not drugs, prescriptions, or patients.
Frame: openFDA drug/label, generic name "levothyroxine sodium",
effective 2024–2026, original packager, snapshot
`meta.last_updated` 2026-12-29. Numerator lexicon: "biotin" anywhere
in the whole label text (all SPL fields, not a single warning field).
Headline stratum: oral route. Intravenous is a secondary stratum,
never pooled into the headline. Oral split: Synthroid / generics /
other brands (Levoxyl, Thyquidity, Tirosint, Tirosint-SOL).
Relocation/substitute check: "laboratory test",
thyroxine-binding-globulin, and TSH-monitoring language among absent
oral documents.

## Expectation tier (pre-stated)

Anchor: Synthroid SrLC supplement 2024-02-20 (SUPPL-38) adding the
biotin instruction. No FDA class-wide deadline or §505(o)(4) letter
for levothyroxine generics was retrieved. Ceiling: descriptive
label-lag record after an RLD supplement. Absence is never framed as
noncompliance, error, or unsafe labeling. Listed NDCs are never
framed as dispensing volume. The 2-day stop interval is the label's
figure and is never presented as validated.

## Gates owed before Settled

1. DailyMed full-text verification of all 11 absent oral documents
   (carton/PPI relocation) + hand validation.
2. RLD/ANDA mapping and formulation split frozen.
3. Deadline/sameness verification (FDA SrLC/505(o)(4) class letters).
4. Marketed-status join (NDC Directory) at document level.
5. Dedup sensitivity (labeler-level), claims audit, independent
   rerun of `code/reproduce.py`.
6. Attacker rescore binding; partition check vs published
   PLLR/monitoring records (different estimand).

## Novelty bound

Quantification of specific-instruction propagation only; no first,
discovery, or priority claim. FDA's 2017/2019 biotin safety
communication and the 2024 Synthroid supplement are prior public
anchors, not findings of this record.
