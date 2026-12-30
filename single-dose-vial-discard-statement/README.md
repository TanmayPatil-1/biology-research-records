
# Single-dose vial discard statements in current US prescription label documents (Preliminary)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. **Not clinical guidance** — do not use this record to
decide how any vial should be handled, reused, or discarded.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. This record makes
no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

> **Verification:** headline numbers were reproduced exactly by an
> independent fresh-download re-run (own code) and attacked separately
> (23/30, fix-then-publish); corrections from both are applied below.
> Preliminary = not peer-reviewed, open gates in Limits.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Why this statement exists](#why-this-statement-exists) ·
[Methods](#methods) · [Limits — read before citing](#limits--read-before-citing) ·
[Words used](#words-used) · [Reproduce](#reproduce) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## In plain language

Some injectable medicines come in a vial meant for one dose for one
patient — a "single-dose vial." FDA guidance from October 2018 says the
labeling for such a vial should typically tell the user to discard any
leftover medicine, usually with words like "Discard unused portion."
That guidance is a recommendation, not a binding rule.

We counted how often current US prescription label *documents* that
present a single-dose vial actually carry a discard or single-use
instruction somewhere in their core sections or in the transcription of
the printed package label. About 1 in 10 do not: 191 of 1,923 documents
(9.9%; whole-label floor 9.0%), spread across 91 generic terms, so this is
not one product or one company. Including repackager documents does not
explain it away (12.0%).

Missing words on a label document are **not** proof that a vial is
unsafe, that anyone broke a rule, or that leftover medicine is being
reused. The instruction might be printed on the carton in a form the
machine-readable label transcription drops — checking that is an open
gate for this record (see Limits). This is a census of label text, not
a study of vials, clinicians, or patients.

## Key numbers

Snapshot 2026-12-30 (openFDA snapshot 2026-12-29); human
prescription, original-packager label documents effective 2024–2026
presenting "single-dose vial" in core fields (field list in
Methods — quote it with every number). Documents, not drugs, vials,
prescriptions, or patients. Machine-readable copies: `results/key_numbers.csv`,
`results/aggregates.csv`, `results/figure-data.csv`,
`results/summary.json`. Qualifiers in each row are inseparable from
the number in that row.

| Stratum (qualifier inseparable) | Documents with no discard/single-use instruction |
|---|---:|
| Headline: Rx original-packager, eff. 2024–2026, core fields + MedGuide + PDP transcription, repaired lexicon | 191/1,923 (9.9%), 91 generic terms, top generic share 4.2% (pantoprazole sodium 8/191) |
| Same, discard/dispose instruction present (reconciled in re-run; an earlier 1,729 count was wrong) | 1,732/1,923 (90.1%) |
| Effective 2024 cohort (submission-date composition caveat, not a trend) | 59/360 (16.4%) |
| Effective 2025 cohort (same caveat) | 56/533 (10.5%) |
| Effective 2026 cohort (same caveat) | 76/1,030 (7.4%) |
| Repackager-inclusive (no repackager inflation; headline is the conservative stratum; repackager-only derived 79/324, 24.4%) | 270/2,247 (12.0%) |
| PDP relocation rescue, corrected frame (whole-label-20-field residue 158/1,474; PDP text rescues 37, leaving 121; an earlier 72/256 count was a query artifact — never quote it) | 37/158 rescued (23.4%, < 50% relocation-kill threshold) |
| Whole-label floor: discard language in non-core fields rescues 18/191 (14 in `spl_unclassified_section`) | 173/1,923 (9.0%) whole-label floor; headline 9.9% is the core-field figure — quote both or the field set |
| SDV-only presentations vs mixed (MDV/SPU also presented) | SDV-only 156/1,720 (9.1%); mixed 35/203 (17.2%) — mixed presentation does not explain the residue |
| PDP-only vs PI-core denominator stratum | PDP-only mention 67/455 (14.7%); PI-core 124/1,468 (8.4%) — stratify, do not pool silently |
| Manufacturer concentration | Fresenius/Hikma/Hospira = 32% of residue at 17–22% rates; rest-of-field 8.1%; 85 manufacturers, 159 applications, 84 substances in residue |
| Hand validation, fresh sample n=40 (20 flagged + 20 unflagged) | flagged precision 19/20 (95%; sole clear false flag: hyphenated "re-use"); unflagged 20/20; weighted true residue ≈9.4%. Lexicon v1 failed 20/30, one documented repair, fresh 30/30 in discovery lane |
| DailyMed full-SPL spot-check of 12 flagged docs | 0/12 rescued anywhere in SPL text; carton/vial images not inspected (open gate) |

Era shares decline across effective-date cohorts; effective
time is SPL submission date, not content-revision date, so this is a
composition observation, **not** a trend claim.

## Figure

![Bar chart: share of US prescription original-packager label documents presenting a single-dose vial that carry no discard or single-use instruction in core sections or PDP transcription, effective 2024 to 2026. Overall 191 of 1,923 documents, 9.9 percent, across 91 generic terms. By effective-date cohort: 2024, 59 of 360, 16.4 percent; 2025, 56 of 533, 10.5 percent; 2026, 76 of 1,030, 7.4 percent. Repackager-inclusive share 270 of 2,247, 12.0 percent. Documents, not drugs, vials, or patients. Effective date is submission date, so cohort differences are not a trend. Absence of the statement is guidance-discordance only, not noncompliance, and carton or printed-label spot-checks are still owed.](figures/fig1-sdv-discard-absence.png)

Figure 1. Source `results/figure-data.csv` (independent re-run aggregates).
Scope and caveats above are inseparable from the bars. Bar scale: full
width = 100%. Alt text also in `figures/fig1-alt.txt`.

## Claim

> In a census of 1,923 current US prescription original-packager
> label documents (effective 2024–2026, openFDA snapshot 2026-12-29)
> that present a single-dose vial in core label fields, 191 (9.9%)
> carry no discard/single-use instruction in those core fields, the
> Medication Guide, or the PDP transcription (whole-label floor
> 173/1,923, 9.0%, counting non-core fields), across 91 generic terms
> with no single generic dominating (top share 4.2%). SDV-only
> presentations: 156/1,720 (9.1%). This is discordance with FDA's
> October 2018 *nonbinding* guidance — "when appropriate" the
> prescribing information should include a discard statement,
> container/carton "when space permits", single-dose labeling
> "typically" stating 'Discard unused portion' — it is not
> noncompliance, not a violation, and not evidence about vial
> handling in practice. Counts are of label documents, not drugs,
> vials, or patients; carton/PDP-image spot-checks are still owed.
> Not clinical guidance.

Prior work and novelty: in four documented searches on 2026-12-30
(SPL/DailyMed census, prevalence/audit, survey-percent, and
DailyMed-analysis phrasings) we found the 2018 guidance, individual
labels, individual FDA DMEPA reviews, and an ASHP comment on the draft
guidance, but no prior SPL-wide census of discard-statement presence.
Novelty is claimed only for that quantification, search-bounded, with
the usual absence-of-evidence caveat; no "first" claim is made.

## Why this statement exists

Context only, attributed to its sources; not instructions for care.

- FDA Guidance for Industry, *Selection of the Appropriate Package
  Type Terms and Recommendations for Labeling Injectable Medical
  Products Packaged in Multiple-Dose, Single-Dose, and
  Single-Patient-Use Containers for Human Use* (October 2018),
  nonbinding: single-dose labeling should typically include "Discard
  unused portion" in the prescribing information and on the
  container/carton when space permits
  (https://akaprod-www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/UCM468228.pdf).
- FDA medication-error (DMEPA) reviewers recommend the statement in
  individual application reviews (e.g. Grafapex 2024–25,
  https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/214759Orig1s000OtherR.pdf;
  Trodelvy 2020); their stated rationale includes preventing the
  entire vial contents being given as a single dose. The 2018
  guidance's own rationale is contamination/outbreak risk from
  multi-patient use — the two rationales are distinct and neither is
  an outcome finding of this census.
- Contrast case (not part of this census): multiple-dose vials do not
  normally carry a discard statement because a 28-day beyond-use date
  is assumed — silence there is by design, which is why this record
  is restricted to single-dose presentations and why the
  mixed-presentation split in Limits matters.

## Methods

Pre-stated attacker rubric and hard-kill gates were frozen before
sibling output (see `PRESTATE.md`); discovery scored 24/30 and an
independent publish-lane attacker scored 23/30 fix-then-publish, all
floors met, no hard kill. Headline numbers were reproduced exactly
by an independent fresh-download re-run with its own code.

- Universe: openFDA drug/label, human prescription, original packager,
  effective 2024–2026; denominator = documents with
  "single-dose vial" in core fields (exact queries in `code/`).
- Field set (quote exactly): dosage, how-supplied, storage,
  description, warnings fields (3 eras), boxed warning, Medication
  Guide, and PDP (`package_label_principal_display_panel`)
  transcription. The full 19-field NOT-union query failed
  at openFDA, so the census field set is this trimmed core set;
  hand-validation read all fields including patient sections.
- Lexicon (repaired, frozen after one documented repair): discard /
  discarded / dispose / "single-dose only" / "single dose only".
  openFDA phrase search does not stem, so "discarded" must
  be listed explicitly. Known residual miss: hyphenated "re-use"
  (1 false flag in fresh hand sample).
- Validation: lexicon v1 ("discard" only) scored 20/30,
  below the ≥90% gate, because of unstemmed "discarded" and unlisted
  substitutes ("dispose of any unused", "single-dose only"). One
  documented repair, recount, fresh sample: 30/30. Publish-lane fresh
  hand sample n=40: flagged precision 19/20, unflagged 20/20,
  weighted true residue ≈9.4%. The failed first pass is reported,
  not hidden. Generic cytotoxic "handling and disposal procedures"
  wording (3/20 flagged) is NOT counted as a discard instruction;
  a pharmacist adjudication of that call is still owed.
- Relocation/substitute/repackager checks: in the corrected
  whole-label frame PDP text rescued 37/158 (23.4%) and is included
  in the final field set; non-core fields rescue a further 18/191
  (whole-label floor 9.0%); repackager-inclusive share is
  270/2,247 (12.0%) vs 9.9% original-only, so repackager inflation
  does not explain the residue. Hyphen-form stratum: hyphenated SDV
  129/1,653 (7.8%) vs space-form only 62/270 (23.0%) — a template-form
  effect inside the pooled figure.
- Aggregates only; no raw label text redistributed
  (`data/README.txt`).

## Limits — read before citing

- **Not clinical guidance.** Nothing here says how any vial should be
  handled. Follow current approved labeling and institutional policy.
- **Guidance is nonbinding.** Absence of the statement is
  guidance-discordance only — never "noncompliance", "violation", or
  "FDA requires". Presence is not proof of safer practice.
- **Carton/PDP-image spot-check owed.** The PDP transcription in
  openFDA can drop printed text; residue exemplars must be checked
  against carton/container images before any Settled promotion, and
  the residue share could fall.
- **Presentation mix.** SDV-only residue is 156/1,720 (9.1%) vs
  mixed-presentation 35/203 (17.2%); the discard expectation attaches
  to the single-dose presentation, so quote the SDV-only stratum
  alongside the pooled headline.
- Do not quote any count without "documents, not drugs/vials", the
  effective-date window and snapshot, the field set, and the
  nonbinding-guidance qualifier. "10% of single-dose vials lack
  discard instructions" is a barred paraphrase.
- Era shares are submission-cohort composition, not a trend.
  Effective time is SPL submission date, not when text was written.
- No utilization/exposure weighting; document volume is not vial
  volume. No causal claim about reuse, contamination, or harm is
  made from these data.
- Open gates before Settled: carton/container-image spot-check,
  pharmacist adjudication of cytotoxic-disposal substitute wording
  and time-limit-discard coding, lexicon "re-use" repair + recount,
  human second coder.

## Words used

- **Single-dose vial (SDV):** vial intended for one dose for one
  patient. **Multiple-dose vial (MDV):** vial from which multiple
  doses may be withdrawn; normally no discard statement (28-day
  beyond-use assumption).
- **SPL:** structured product label, the machine-readable US label
  document. **openFDA:** FDA's public API over label documents.
- **PDP:** principal display panel, the printed package label;
  here its text transcription inside the SPL.
- **Original-packager:** manufacturer/packager of record, not a
  repackager (openFDA harmonization flag).
- **Residue:** documents in the denominator with no
  discard/single-use instruction found in the searched field set.
- **Effective time:** SPL submission date in openFDA, not when the
  text was written or revised.

## Reproduce

Python 3; census code standard library only, figure uses matplotlib
(see `requirements.txt`). Internet access to api.fda.gov (no key).
`bash reproduce.sh` is **PARTIAL**: it rebuilds Figure 1 from committed
aggregates and asserts headline arithmetic; the independent re-run
census code is vendored in `code/` (`sdv_rerun.py`,
`sdv_rerun2_audit.py`, `sdv_rerun3_pdp.py`) for manual re-fetch into
scratch outside the package (raw label text never redistributed).
Counts will drift as openFDA updates.

```bash
bash reproduce.sh
```

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), including candidate generation, prior-art searching,
census querying, validation context reading, and drafting. Separate
AI-agent audits (attacker rubric 23/30 publish-lane, hand validation, independent re-run)
were applied and are not external peer review. Responsibility for the
work is Tanmay Patil's. Preliminary status reflects
non-peer-reviewed status and open gates in Limits. See also
`AI_DISCLOSURE.md`.

## License

Code: MIT (`LICENSE-MIT`). Text, figures and derived aggregates:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data are FDA label documents
via openFDA; they are not relicensed here. Attribute openFDA/FDA as
source.

## How to cite

Patil, T. Single-dose vial discard statements in current US
prescription label documents
(`single-dose-vial-discard-statement/`). Biology Research Records,
Preliminary record, 2026-12-30. Cite the repository URL, version, and
commit you read; no DOI assigned. Quote the claim with its
qualifiers: documents not drugs/vials, window/snapshot, field set,
nonbinding guidance (discordance ≠ noncompliance), carton spot-check
owed, not clinical guidance.
