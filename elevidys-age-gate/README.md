# Elevidys payer age-gate sample — age thresholds in 29 retrieved public U.S. payer policy documents vs the FDA label (document-descriptive only)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
Not peer-reviewed. Not clinical guidance and not coverage guidance.
Document counts only: not covered lives, not denial rates, and not an
access, time-to-treatment, or patient-outcome estimate.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This record
makes no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**License:** code MIT; written notes and derived results CC BY 4.0 — see
[License](#license). **To reproduce the counts:** run `./reproduce.sh`
(one command; see [Reproduction](#reproduction)).

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Words used below](#words-used-below) ·
[Methods](#methods) · [What this does not prove](#what-this-does-not-prove) ·
[Limitations](#limitations) · [Reproduction](#reproduction) ·
[Data and sources](#data-and-sources) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[Related records](#related-records)

## Plain-language summary

Elevidys (delandistrogene moxeparvovec-rokl) is a one-time gene therapy
for Duchenne muscular dystrophy. Its current FDA label (after the
November 14, 2025 restriction) covers **ambulatory patients 4 years of
age and older** with a confirmed *DMD* mutation — a floor of 4 and **no
upper age ceiling**. This record codes a 29-document convenience sample of public U.S. payer, pharmacy
benefit manager (PBM), and state policy documents whose full text was
retrieved (access date 2026-12-30; no exhaustive search protocol or payer universe was pre-registered, so this is not a census of U.S. payer policies and known omissions are listed in Limitations) and asks how their age thresholds compare with that label. The FDA label is not a coverage mandate: a threshold differing from the label is a textual difference, not noncompliance, wrongful denial, or proof of harm, and payers may apply evidence/trial criteria.

Age thresholds differ from the label in both directions: in the full retrieved sample **7 of 29 documents cap below age 6, 2 cap below age 8 (2 documents, 1 Evernorth template family), 12 set no upper ceiling as written (floor at least 4, one strictly above 4; age-only concordance, not whole-document label concordance), 1 split document (Excellus) sets Medicaid criteria at 4-or-older with no ceiling alongside a commercial no-coverage line, and 7 take a no-coverage stance** — a mutually exclusive partition summing to 29 (7+2+12+1+7), with split-line positions (Excellus commercial, Jefferson ACA) additional and non-additive, never added to the 29. **Sensitivity counts travel with the headline:** excluding 4 flagged documents (Aetna undated-in-extraction, BCBS Tennessee upcoming, BCBS Massachusetts and Minnesota stale) leaves 25 documents with **<6 = 3** (Anthem, UHC Community, Trillium), <8 = 2, no-ceiling = 12, split = 1, no-coverage = 7; additionally excluding 2 pre-November-2025 Prime documents (NHPRI, VIVA) leaves 23 with <6 = 3, <8 = 2, no-ceiling = 10, split = 1, no-coverage = 7. The discordance survives sensitivity; the unqualified '7' does not. Ambulatory definitions vary, but the label does not define 'ambulatory', so those are operationalizations of an undefined term with indeterminate direction vs the label — catalogued as variation, not scored as discordance. Extra-label gates (male sex — in an X-linked disease with male trial populations, so no large excluded female population is implied — and narrower mutation windows) also vary.
These are counts of documents, not of covered lives: a small plan's
document and a national payer's document each count once, and nothing
here estimates requests, denials, or what any individual patient would
receive.

## Key numbers

Table: retrieved public policy documents by age-ceiling category (access
date 2026-12-30; full coding in [data/census.csv](data/census.csv); partition 7+2+12+1+7 = 29; sensitivity 25-document set <6 = 3 and 23-document set <6 = 3, no-ceiling = 10 — see notes).
Comparator: current FDA label, ambulatory patients 4 years and older, no
upper ceiling (November 14, 2025 restriction). Document counts only —
no enrollment weighting.

| Age/stance category | Documents | Documents in category |
|---|---|---|
| Age ceiling <6 years | 7/29 | Anthem, Aetna, UnitedHealthcare Community, BCBS Tennessee (upcoming, effective 2027-01-30), Centene/Trillium, BCBS Massachusetts, Minnesota |
| Age ceiling <8 years | 2/29 | Cigna, Express Scripts (near-verbatim Evernorth template; both also require male sex) |
| No upper ceiling, floor ≥4 (one >4) | 12/29 | Centene NH Healthy Families, Iowa Medicaid, Jefferson Health Plans (split-criteria), CareSource Georgia, Premera, FEP Blue, BCBS Mississippi State/School Employees (floor ">4"), Mass General Brigham, Aspirus, Western Health Advantage, Neighborhood Health Plan of Rhode Island, VIVA Health |
| Split document, Medicaid ≥4/no ceiling | 1/29 | Excellus BCBS (commercial no-coverage; Medicaid criteria), counted once |
| No-coverage stance | 7/29 | Centene QualChoice commercial, Independence Blue Cross, Blue Cross NC, Wellmark, Health Advantage HMO, Providence, BCBS Mississippi commercial |

Notes inseparable from the table:

- **Flagged documents are inside the headline count.** Aetna is
  access-dated only (no date in the extracted text), BCBS Tennessee is
  upcoming (not effective at access), and BCBS Massachusetts and
  Minnesota are stale relative to the label changes. Excluding those
  four leaves 25 documents; additionally excluding the two Prime
  documents last reviewed before the November 2025 restriction
  (Neighborhood Health Plan of Rhode Island, VIVA Health) leaves 23.
  Both sensitivity sets remain at or above 20 documents and age-threshold discordance survives, but the distribution changes materially (<6 falls 7 to 3; no-ceiling falls 12 to 10 in the 23 set) — conclusions are not unchanged. CareSource Georgia (reviewed 2025-06-19, pre-restriction, no operative ambulatory criterion as written) is retained in the 23 set on its 2026-05-01 effective date while NHPRI/VIVA are removed as pre-November-2025 Prime template versions (a January 2026 Prime IC-0713 version elsewhere requires age 4 through 5); that distinguishing rule is stated here rather than hidden, and removing CareSource too would give 22 documents, no-ceiling 9.
- **PBM documents are documents, not independent payer decisions.**
  Express Scripts is counted and assigned to its template family. The
  largest template families are 3/29 documents each (the 4-through-5
  verbatim family, the UHC-assistive-device family, and Centene — whose
  three documents take materially different stances), so no single template dominates this sample — but roughly one adopter per template was selected, so 3/29 is partly a selection artifact, not a dominance test; family grouping mixes verbatim text (A-4to5), provenance (Centene, Evernorth, Prime), and shared phrase (UHC-assistive), with no similarity metric. Documents are not independent payer decisions: <8 is 2 documents / 1 Evernorth family.
- **Split lines add positions the table does not double-count.**
  Excellus commercial and Jefferson ACA lines are no-coverage positions
  inside documents counted once above.
- **Silence is not denial and not absence of a gate.** Payers with no public Elevidys criteria found in these searches (for example Molina, Kaiser) are not coded and not counted; prior literature reported Molina covering Elevidys in 2024 and Kaiser WA lists Elevidys as prior-authorization-required with non-public criteria, so silence here is a search result, not a stance.
- **Operative-list omissions are coded "as written."** A criterion
  missing from a document's operative list (for example no ambulatory
  criterion in CareSource Georgia, no ambulatory/antibody criterion in
  BCBS Mississippi State) does not prove what an individual request
  would require or receive.

## Words used below

- **Elevidys** — brand name for delandistrogene moxeparvovec-rokl, a
  one-time AAV gene therapy for Duchenne muscular dystrophy.
- **FDA label** — the FDA-approved prescribing information: the
  indication, contraindications, and limitations payers cite as their
  comparator.
- **Ambulatory** — able to walk; payer documents define it differently
  (unspecified, without assistive devices, with or without a device, a
  North Star Ambulatory Assessment score, or a 6-minute walk distance).
- **Anti-AAVrh74 titer** — pre-existing antibody level against the
  therapy's viral vector; the label selects patients below 1:400.
- **PBM** — pharmacy benefit manager; its policy document may administer
  criteria for many plans and is not one payer's independent decision.
- **Template family** — documents judged to share operative-criteria
  text; judged on text similarity, not provenance.
- **Discordance** — a payer threshold that differs from the current FDA
  label in either direction (narrower, broader/stale, or no-coverage);
  it is a text comparison, not a finding that any patient was denied.

## Methods

**Question.** Do public U.S. payer policies for Elevidys impose
age/ambulatory thresholds discordant with the FDA label, and how are
those thresholds distributed across documents?

**FDA label timeline (comparator).**

- June 2023: accelerated approval, ambulatory pediatric patients aged
  4 through 5 years, confirmed *DMD* mutation.
- June 20, 2024: expanded to patients at least 4 years old (traditional
  approval ambulatory; accelerated non-ambulatory); no upper ceiling.
- November 14, 2025: boxed warning (acute serious liver injury / acute
  liver failure); indication limited to ambulatory patients 4 years of
  age and older with confirmed *DMD* mutation; non-ambulatory
  indication removed.
- Current label: contraindicated with any deletion in exon 8 and/or 9;
  select patients with anti-AAVrh74 total binding antibody titers
  <1:400 as measured by an FDA-authorized test (do not administer at ≥1:400); limitations for preexisting liver impairment / active hepatic
  viral infection, recent vaccination within 4 weeks, and active or
  recent infection within 4 weeks.

**Inclusion and coding.** Only documents whose full policy text (PDF or
HTML) was retrieved and coded are counted: payer/plan, line of business,
policy ID, effective/review dates as written, stance, age floor/ceiling
and exact wording, ambulatory requirement/definition, anti-AAVrh74
threshold, genetic/sex restrictions, other prior-authorization gates,
discordance vs label, template family, URL, and caveats — one row per
document in [data/census.csv](data/census.csv) (29 rows). Split-line
documents are counted once with the split coded (Excellus; Jefferson ACA
exclusion). Upcoming, stale, and access-dated-only documents are
included in the headline sample, flagged, and removed in the
sensitivity counts above. Dates are as written in the documents (some
in MM.YY shorthand, preserved in the CSV).

**Pre-stated kill criteria** (set before coding): fewer than 20 coded
documents would kill the record (29 counted; 28 with an explicit
effective/review/revision date in the document, 1 access-dated only);
more than half verbatim copies of one template would kill it (largest
families 3/29 each); no threshold discordance vs the label would kill
it (discordance is pervasive, per the table). All three passed.

**Ambulatory, antibody, and other gates.** Ambulatory definitions vary:
unspecified "ambulatory"; walk **without** assistive devices (6 documents under 5 named groups: UHC, Centene Trillium and NH, BCBS Massachusetts, Aspirus, Western Health); walk **with or
without** device (Iowa); NSAA ≥1 (Minnesota, Excellus Medicaid);
6-minute walk ≥200 m (Mass General Brigham) or ≥250 m (Premera, plus no
wheelchair/ventilator); and no operative ambulatory criterion as
written (CareSource Georgia, Neighborhood Health Plan of Rhode Island,
BCBS Mississippi State) — the first two are pre-/non-updated relative to
the November 2025 ambulatory-only label and are coded as written, not
as evidence of approvals. Anti-AAVrh74 <1:400 is stated in 21 of 22 criteria/split documents (sole operative-list omission as written: BCBS Mississippi State); this is label-concordant selection (label: <1:400 as measured by an FDA-authorized test, do not administer at ≥1:400), not an extra-label gate. Extra-label gates include male sex (Cigna, Express
Scripts, CareSource, Premera, FEP), mutation restricted to exons 18–58
(Minnesota, CareSource, Excellus Medicaid, NHPRI) or at/after exon 18
(VIVA), exon 1–17 (Premera) or 1–17/59–71 (FEP) deletion exclusions
beyond the label's exon 8/9 contraindication, LVEF ≥40%, HIV/HBV/HCV
screening (Evernorth), corticosteroid dose/duration rules,
specialist/qualified-center and shared-decision-making requirements,
and exon-skipping prohibitions with varying washout windows.
Line-of-business / risk-bearer variation examples (not one payer contradicting itself; e.g. BCBS Mississippi State is a self-insured state plan administered by BCBSMS, and Centene/Excellus splits track Medicaid-vs-commercial obligations): Centene Medicaid Trillium <6 vs NH
Healthy Families ≥4/no ceiling vs QualChoice commercial no-coverage;
BCBS Mississippi commercial not-medically-necessary vs State/School
Employees criteria-based; Excellus commercial no vs Medicaid criteria
in one document. Anthem (reviewed 2026-08-13) states its <6 ceiling
explicitly as an evidence judgment, not label copying; the Cigna / Express Scripts <8 ceiling coincides with the EMBARK trial age range (4 to <8, all male; EMBARK missed its primary NSAA endpoint, p=0.244, and traditional approval was granted over FDA review-team objections; fatal acute liver failure cases in non-ambulatory patients preceded the 2025 shipment pause and label narrowing — context for why payers state evidence judgments, not proof any threshold is correct).

**Double-code check (same coder, 6 of 29 documents; a consistency check, not independent coding, no kappa).** Same-coder second-pass re-extraction of 6 documents spanning
each stance/age category and the flagged anomalies (Anthem, Cigna,
Centene NH, BCBS Mississippi State, Excellus, CareSource Georgia),
checking stance, age floor/ceiling, ambulatory, and antibody fields
against full text: 6/6 agreed with first-pass coding, no
disagreements. Re-confirmed anomalies: the NH appendix ("evidence does
not support… outside 4 to 5") contradicting its operative ≥4 criteria;
CareSource's operative list with no ambulatory criterion; BCBS
Mississippi State ">4" with no operative ambulatory/antibody criterion;
the Excellus split stance.

## What this does not prove

- **Not a denial or access rate.** Policy text alone does not show how
  many requests were made, approved, denied, appealed, or delayed, or
  what any individual patient received. No denial-rate, access, or
  patient-harm claim is made.
- **Not covered lives.** Counts are document counts with no enrollment
  weighting; 7/29 documents is not 7/29 of insured patients.
- **Not a payer-market census.** This is a convenience sample with no pre-registered search protocol; known omitted in-scope documents include UHC Commercial (<6, effective 2026-03-01), Horizon BCBS NJ, Capital Blue Cross and Gateway Prime variants, NY Medicaid (male 4–5, February 2026), Johns Hopkins Health Plans (4–5), and Humana Illinois Medicaid upcoming — so counts are sample counts, never market shares or percentages of payers. Unpublished, delegated, state-mandated, and contract-specific criteria are not captured; payers with no public criteria found are absent, not coded as denying. Ceilings sit at several national-scale payers while many no-ceiling documents are small regionals/state Medicaid, so document shares likely do not reflect covered-life shares in either direction without enrollment weighting, which was not done.
- **Not proof of intent or error.** A retained 4-through-5 window may
  be an explicit evidence judgment (Anthem says so), a stale document,
  or template inheritance; the sample codes the text and dates, not
  the reason, except where the document states one.

## Limitations

Public-document convenience sample only (see above). Prior literature partially owns the genre: ISPOR 2024 (10 largest commercial plans) and ISPOR 2025 updates/landscape already documented Elevidys/DMD payer variation, trial-aligned restriction, ambulatory-definition variation, and non-coverage (https://www.ispor.org/docs/default-source/intl2024/ispor24brookshpr95poster138112-pdf.pdf?sfvrsn=daa6743a_0 ; https://www.ispor.org/heor-resources/presentations-database/presentation-cti/ispor-2025/poster-session-5/2025-review-of-gene-therapy-access-landscape). The increment claimed here is only the post-November-14-2025-label age-ceiling distribution across these 29 mixed-line retrieved documents with line-of-business splits; no prior post-November-2025 age-ceiling sample was found in the named searches for this record — that is 'none found in named searches', never 'first'. This is the third sibling payer-gate document sample in this programme; the plagiocephaly (binding attacker 19/30) and tongue-tie (17/30) siblings aborted below the publish floor and were not staged, this is the sole staged one, and sibling counts are never pooled or cited as corroboration. Document dates are as written
and some are shorthand or access-dated only; policies change after the
2026-12-30 access date and at least one counted document was not yet
effective. Template families are judged on operative-criteria text
similarity, not provenance. Nothing here estimates covered lives,
requests, denials, time-to-treatment, or outcomes.

## Reproduction

Run one command from this directory (Python 3, standard library only, no
network):

```sh
./reproduce.sh
```

Expected output:

```text
counted policy documents: 29
age ceiling <6 years (documents): 7
age ceiling <8 years (documents): 2
no upper ceiling, floor >=4 or >4 (documents): 12
split document with Medicaid >=4/no-ceiling criteria (Excellus, counted once): 1
no-coverage stance (documents): 7
categories sum to sample total: 29
largest template family size (documents): 3
template families at size 3: A-4to5-verbatim, Centene, UHC-assistive
sensitivity set excluding ids 2,4,6,7 (documents): 25
sensitivity set also excluding ids 25,26 (documents): 23
All headline document counts match the README. Document counts only: not covered lives, denials, or access estimates.
```

The script recomputes every headline count from
[data/census.csv](data/census.csv) and exits non-zero with a named
failure if any count disagrees. It checks the shipped coding's internal
arithmetic, not the accuracy of the coding against the source documents.

## Data and sources

Aggregates and coded policy facts only; no patient-level data. Access
date 2026-12-30 (America/New_York) for every counted document.

- [data/census.csv](data/census.csv) — one row per counted document
  (29 rows): payer, line of business, policy ID, dates as written,
  stance, age floor/ceiling and wording, ambulatory requirement,
  anti-AAVrh74 threshold, genetic/sex restrictions, other gates,
  discordance vs label, template family, source URL, and caveats. The
  per-document source URL in each row is the citation for that row's
  coding.
- FDA November 14, 2025 press announcement: https://www.fda.gov/news-events/press-announcements/fda-approves-new-safety-warning-and-revised-indication-limits-use-elevidys-following-reports-fatal and safety communication: https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/fda-takes-action-new-boxed-warning-acute-serious-liver-injury-and-acute-liver-failure-following ; June 20, 2024 expansion: https://www.fda.gov/news-events/press-announcements/fda-expands-approval-gene-therapy-patients-duchenne-muscular-dystrophy ; prescribing information (DailyMed, revised 8/2026, indication unchanged from November 2025): https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=3525abcd-fbd2-46c5-9706-cffdf2e8a361&type=display — comparator label timeline in Methods. Access date 2026-12-30.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil) from public policy documents only; responsibility for the
work is Tanmay Patil's. No patient-level data, no outreach, no spend.
This record is Preliminary, not peer-reviewed, and not clinical or
coverage guidance.

## License

Code is licensed under the MIT License ([LICENSE-MIT](LICENSE-MIT)).
Written notes and derived results authored for this package are licensed
under CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). The payer,
PBM, and state policy documents and FDA label material are third-party
public documents cited as coded facts with attribution and links above,
not redistributed or relicensed here.

## Repository layout

- `README.md` — this record.
- `CHANGELOG.md` — staging, verification, and correction entries.
- `ACCESSIBILITY.md` — accessibility audit of this package.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses (see above).
- `reproduce.sh` — one-command reproduction wrapper.
- `code/reproduce.py` — recomputes the headline document counts.
- `data/census.csv` — coded sample, one row per counted document.

## How to cite

Patil, T. (2026). Elevidys payer age-gate sample — age thresholds in 29 retrieved public U.S. payer policy documents vs the FDA label (sensitivity <6 = 3 of 25/23). Biology Research Records, Preliminary record
`elevidys-age-gate`. Cite with the Preliminary status and the
document-count qualifier; the counts are not covered lives, denial
rates, or access estimates.

## Related records

- [bariatric-payer-discordance](../bariatric-payer-discordance/) — a
  person-level NHANES census crossing measured BMI with payer templates.
  This record instead counts policy documents for one gene therapy;
  different numerator, denominator, and claim. Cross-reference only, do
  not merge or pool.
