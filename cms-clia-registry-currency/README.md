# Preliminary: CLIA registry currency as published — active-coded labs past certificate expiration (CMS, Q4 2025–Q3 2026)

[Back to Biology Research Records](../README.md) — index of all records
and their status labels.

**Status: Preliminary** — research record / working analysis,
December 30, 2026. Not peer-reviewed. Not clinical guidance.
Preliminary means internal checks are incomplete; even this
repository's "Settled" label means internal re-run/audit gates only —
neither status is peer review, and Settled is not peer review.

Produced with substantial AI assistance directed by Tanmay Patil
(see [AI-use disclosure](#ai-use-disclosure)); responsibility for the
work is Tanmay Patil's. No claim of being first, a discovery, or
priority is made. Status does not transfer or inherit through
citation, grouping, or linking.

> **Registry currency as published is not evidence of illegal
> testing or patient harm, and active-coded is not operating:** an
> active-coded record is a row whose termination codes read active
> in the quarterly file — it does not establish that the
> laboratory is open, testing, or accepting specimens, and a past
> expiration date in this file does not establish that any test
> was performed without a current certificate. That qualifier is inseparable from
> every number below: renewal-in-process and snapshot lag are benign
> explanations, especially for recent expirations, and CMS's QCOR
> lookup (weekly, active labs only) is the authoritative check of
> any individual laboratory's current status. No laboratory is
> named; aggregates only.

**Contents:** In plain language · Key numbers · Figure · Claim ·
Limits — read before citing · Definitions and methods · Boring
explanations, attacked with numbers · Prior work · Reproduce ·
AI-use disclosure · License · How to cite

## In plain language

**In short:** in the federal laboratory registry file as published
for Q3 2026, 918 of 299,345 records coded "active" (0.31%)
already had a certificate expiration date in the past — but most
were only days past, the bucket a quarterly file's lag predicts.
The part lag does not explain is a small tail: 134
active-coded records more than 90 days past their published
expiration date (Q3 2026 file as published; not a count of
laboratories currently operating expired — see QCOR check below). That is a
data-currency finding about the published file, not evidence any
laboratory tested illegally.

**What we counted.** CMS (the Centers for Medicare & Medicaid
Services) publishes a quarterly file of CLIA laboratory records,
including terminated history, CLIA-exempt-state records (15,457
of the Q3 2026 active-coded denominator) and VA records (1,111),
under CLIA (the Clinical Laboratory Improvement Amendments, the
federal rules for testing human specimens). Each record carries a
status code and a certificate expiration date. We asked a narrow
question: in the file as published, how many laboratories coded
"active" already had an expiration date in the past at the
quarter's end, how far past, and does it vary by certificate type?
We also checked how many published certificate terms (expiration
minus effective date) exceed the two-year maximum validity of a
CLIA certificate.

**What the count showed.** In Q3 2026, 722 of the 918 expired
records (78.6%) were ≤30 days past. The residue is the tail:
**134 active-coded records (0.045% of active-coded) were >90 days
past their published expiration date, 47 were >365 days past, and
22 were >730 days past.** That tail declined slowly across four
quarters (170, 150, 136, 134; 0.056% to 0.045% of active-coded)
while the expired total swung between 318 and 1,415. By
certificate type in Q3 2026 the >90-day rate was highest for
temporary Registration records (8/2,023 = 0.40%) and Certificate
of Compliance records (56/15,237 = 0.37%) — the Compliance rate
is about 15× the Certificate of Waiver rate (59/244,230 =
0.024%). The Certificate of Accreditation rate rests on 2 records
(2/15,821 = 0.013%), so any ratio against it is unstable and is
not quoted as a headline. Separately, **16,144 active-coded
records (5.4%)
have a published term longer than 2 years + 31 days**, although
every CLIA certificate type is valid for no more than two years — a
field-semantics finding (the effective date appears not to roll on
some renewals), not evidence of invalid certificates.

**Words used here.** **CLIA** is the federal laboratory
certification program. A **certificate** is a lab's CLIA
authorization, valid at most two years; its **term** here means
expiration date minus effective (start) date as published.
**Active-coded** means both status fields in the file say "active"
(definition below) — it describes the file, not a verified current
status. **Snapshot lag** is the delay between a real-world change
(a renewal) and its appearance in a quarterly file. **QCOR** is
CMS's weekly laboratory lookup, the authoritative current-status
check. **PPM** is provider-performed microscopy (a certificate type
for certain microscope tests done by the treating provider). **VA**
is the Department of Veterans Affairs. **Form 116** is the CLIA
application form that also collects self-reported test volumes.

## Key numbers

Four quarters; full tables in
[`results/table-quarters.csv`](results/table-quarters.csv) and
[`results/table-by-certificate-type.csv`](results/table-by-certificate-type.csv),
all numbers in [`results/results.json`](results/results.json) and
[`results/results-extra.json`](results/results-extra.json).
Denominator throughout: active-coded laboratories (see Definitions).
Currency as published only — not evidence of illegal testing.

| Quarter | Active-coded | Expired | >90 days | Term >2y+31d |
|---|---:|---:|---:|---:|
| Q4 2025 | 305,125 | 1,239 (0.41%) | 170 (0.056%) | 16,791 (5.5%) |
| Q1 2026 | 302,293 | 318 (0.11%) | 150 (0.050%) | 16,789 (5.6%) |
| Q2 2026 | 301,760 | 1,415 (0.47%) | 136 (0.045%) | 16,286 (5.4%) |
| Q3 2026 | 299,345 | 918 (0.31%) | 134 (0.045%) | 16,144 (5.4%) |

Expired >365 days, by quarter: Q4 2025: 45; Q1 2026: 54;
Q2 2026: 36; Q3 2026: 47. Q3 2026 also has 22 expired >730 days.
The expired *total* is volatile quarter to quarter (batch and
seasonal effects — see below); the >90-day tail declined only slowly. Q3 2026
days-past buckets: 1–30d: 722; 31–90d: 62; 91–180d: 59;
181–365d: 28; 366–730d: 25; >730d: 22.

By certificate type, Q3 2026:

| Type | Active-coded | Expired | >90 days | Term >2y+31d |
|---|---:|---:|---:|---:|
| Compliance | 15,237 | 159 (1.04%) | 56 (0.37%) | 1,953 (12.8%) |
| Registration | 2,023 | 15 (0.74%) | 8 (0.40%) | 52 (2.6%) |
| PPM | 22,034 | 68 (0.31%) | 9 (0.041%) | 872 (4.0%) |
| Waiver | 244,230 | 666 (0.27%) | 59 (0.024%) | 11,988 (4.9%) |
| Accreditation | 15,821 | 10 (0.06%) | 2 (0.013%) | 1,279 (8.1%) |

Cross-quarter persistence (identifiers hashed in memory only,
aggregates reported): of the 136 laboratories >90 days past
expiration in Q2 2026, by Q3 2026 **47 were still active-coded and
>90 days past, 47 were active with a current expiration date, 40
were terminated, and 2 were ≤90 days past**. The two earlier
transitions look the same (roughly a third persist, a third renew,
a third terminate). A pure snapshot-lag artifact would clear in one
quarter; this tail churns but does not clear.

## Figure

![Bar chart of expired share by CLIA certificate type in CMS Q3 2026. Compliance 1.04% expired (159 of 15,237), of which >90 days 0.37% (56); Registration 0.74% (15 of 2,023), >90 days 0.40% (8); PPM 0.31% (68 of 22,034), >90 days 0.041% (9); Waiver 0.27% (666 of 244,230), >90 days 0.024% (59); Accreditation 0.06% (10 of 15,821), >90 days 0.013% (2). Below, the >90-day tail by quarter: Q4 2025 170 of 305,125 (0.056%); Q1 2026 150 of 302,293 (0.050%); Q2 2026 136 of 301,760 (0.045%); Q3 2026 134 of 299,345 (0.045%). Registry currency as published only — not evidence of illegal testing or patient harm.](figures/figure.svg)

Figure 1. Source: [`results/results.json`](results/results.json)
(CMS Q3 2026 file; four quarters Q4 2025–Q3 2026). Preliminary.
Regenerate with `python3 code/03_make_figure.py` (standard library
only).

## Claim

> **Preliminary.** In the CMS Provider of Services File – Clinical
> Laboratories as published for Q3 2026 (quarter-end 2026-09-30),
> **918 of 299,345 active-coded laboratories (0.31%) had
> expiration dates before quarter-end**, of which 722 were ≤30
> days past — the lag-compatible majority. The residue: **134
> (0.045%) were >90 days past, 47 >365 days, 22 >730 days**; the
> >90-day tail declined slowly across Q4 2025–Q3 2026 (170, 150, 136,
> 134) while the expired total swings (1,239; 318; 1,415; 918),
> and it is concentrated by certificate type (Compliance >90-day
> rate 0.37% vs Waiver 0.024%, about 15×). Separately, 16,144
> active-coded laboratories (5.4%) have a published term longer
> than 2 years + 31 days. Registry currency as published is not
> evidence of illegal testing or patient harm; QCOR is the
> authoritative check of any individual laboratory.

Stratification of the Q3 >90-day tail (134): by state, California
contributes 40 (40/22,905 active-coded = 0.17%, vs 0.045%
nationally), Maryland 9/5,088 (0.18%), New York 11/12,310
(0.089%), Colorado 7/4,774 (0.15%); no other state exceeds 6. By
facility type (`GNRL_FAC_TYPE_CD`): physician office
69/115,548 (0.060%), independent 16/7,816 (0.20%), other
12/39,486 (0.030%), home-health agency 7/12,917 (0.054%),
hospital 3/9,386 (0.032%). State and facility shares describe
where stale records sit in the file, not where testing is unsafe. By lab class: 916 of the 918 expired are ordinary CLIA
labs; CLIA-exempt labs contribute 1 of 15,457 and VA labs 1 of
1,111. Among expired Compliance labs, 20 of 159 carry compliance
status code B (not in compliance at survey) vs 139 code A. Among
the 10 expired Accreditation labs, 8 still show a current
accreditor match flag. 75 expired records have a certificate
mailed date *after* the published expiration date, suggesting a
renewed/revised certificate was generated without the expiration
field rolling — one concrete benign mechanism inside the expired
count. The file contains no specialty fields, so specialty
stratification is not possible.

Long published terms: the modal term is 729 days (188,690 labs)
and 730 days (92,974) — together 94% of active-coded labs, as
expected for two-year certificates expiring the day before the
anniversary. The long-term 5.4% (16,144) is a distinct
subpopulation: for 12,101 of them (75%) the effective date equals
the laboratory's original participation date, and 14,269 (88%) have
no certificate mailed date at all (vs 16,105 missing mailed dates
among all 299,345 active-coded). Effective-date decades span the
1990s (1,251) to the 2020s (8,705); the single most common long
term is 12,999 days (226 labs). Interpretation: for a legacy subset
of records the effective date was never rolled forward on renewal.
One identifiable batch: all 1,110 VA Accreditation records share
expiration date 2032-05-22 in Q3 2026 (a six-year published term);
in Q2 2026, 1,109 VA Accreditation records shared 2026-05-22 and
VA records were 1,110 of Q2's 1,415 expired — the batch explains
Q2's expired-total spike, and the >90-day tail was unaffected.
The VA Accreditation count (1,110) equals most of the 1,279
long-term Accreditation records; the packaged aggregates do not
separately tabulate that intersection.


## Limits — read before citing

- **Currency ≠ illegal testing.** Do not quote 918 without the
  ≤30-day majority (722) and the lag explanation; the defensible
  residue is the >90-day tail (134), its stability, and the
  certificate-type gradient. No laboratory is named, and QCOR
  (weekly, active-only) — not this quarterly file — is the
  authoritative current-status check.
- **Active-coded is a file status, not a verified status.** The
  denominator is records coded active in the published file;
  terminated history is excluded by design (see Definitions for
  the alternate-denominator sensitivity).
- **Single-quarter expired totals are fragile.** Batch/field
  artifacts are demonstrated, not hypothetical: the VA batch moved
  the Q2 expired total by >1,100 with zero tail effect, and 75 Q3
  expired records were mailed a certificate after their published
  expiration. The tail and gradient are the robust objects.
- **The gradient is process currency, not laboratory quality.**
  Compliance renewal is gated on a State Agency survey plus
  deficiency correction; Accreditation renewal is payment-gated.
  Survey scheduling/correction queues plausibly produce the
  Compliance tail.
- **Long published terms are a field-semantics finding**, not
  evidence of invalid certificates: the effective date appears not
  to roll on some renewals.
- **QCOR composition (2026-12-30):** a stratified hand-validation
  of 34 sampled Q3 >90-day-tail records against QCOR (weekly,
  authoritative) found 12/34 still active-coded expired there
  (identical past dates), 8/34 already renewed (every renewal
  effective on/before Q3 quarter-end — POS staleness deeper than
  snapshot lag), and 14/34 no longer in QCOR's active list. So
  roughly a third of the tail was still expired in QCOR three
  months later, a quarter had already renewed, and two-fifths were
  gone. Do not describe 134 as currently expired. Q4 2026 repeat
  remains owed; this record stays Preliminary until gates below
  are met.

## Definitions and methods

- **Rows**: all records in the quarterly file, including terminated
  history back to the 1990s (Q3 2026: 686,058).
- **Active-coded**: `PGM_TRMNTN_CD = 00` **and**
  `CLIA_TRMNTN_CD = 00` (CMS data dictionary: 00 = "ACTIVE
  PROVIDER" for both fields). Q3 2026 denominator: 299,345.
  Alternate denominator sensitivity: as a share of all 686,058
  rows, the expired count is 0.13% and the >90-day tail is 0.020%
  — the active-coded denominator is the meaningful one, because
  terminated records are expected to have past dates. Excluding
  CLIA-exempt and VA records, Q3 2026 expired is 916/282,777
  (0.32%); the headline denominator retains them because the file
  codes them active.
- **Expired**: active-coded and `TRMNTN_EXPRTN_DT` before the
  calendar quarter-end date. For active labs the dictionary
  defines that field as "the expiration date of the current CLIA
  certificate." Days past = quarter-end minus expiration date.
- **Term**: expiration date minus `CRTFCT_EFCTV_DT` ("start date of
  the certificate"). Long-term flag: term > 761 days (2 years + 31
  days).
- **Certificate types** (`CRTFCT_TYPE_CD`): 1 = Compliance
  (nonwaived testing, surveyed by the State Agency), 2 = Waiver
  (waived tests only), 3 = Accreditation (nonwaived, accredited by
  a CMS-approved organization), 4 = PPM (provider-performed
  microscopy), 9 = Registration (temporary, pending first
  survey/accreditation).
- **Lab class** (`CURRENT_CLIA_LAB_CLSFCTN_CD`): 00 = CLIA lab,
  05 = CLIA-exempt lab (Washington full exemption, New York
  partial), 10 = VA lab.

Snapshot-date check: the quarter-end assumption was verified
empirically, not just assumed from the label. In all four quarters,
zero active-coded records have a certificate mailed date after
quarter-end, and the maximum mailed date is quarter-end or the day
before — consistent with an extract as of quarter-end. (7,149 Q3
records have effective dates after quarter-end; 7,148 of them have
term exactly 730 days — renewals issued early, effective the day
after the old certificate expires. That is normal renewal
mechanics.)

Sources: CMS Provider of Services File – Clinical Laboratories,
Q4 2025–Q3 2026 (data.cms.gov; dataset landing page
https://data.cms.gov/provider-characteristics/hospitals-and-other-facilities/provider-of-services-file-clinical-laboratories);
CMS POS CLIA data dictionary (record layout, 2023-04-02) and
methodology note linked from the dataset page; 42 CFR Part 493
(the CLIA regulations); CMS CLIA program and paperless-transition
pages; CMS State Operations Manual Ch. 6. Q3 2026 is the latest
quarter published at analysis time (file created 2026-10-14, page
modified 2026-10-16); analysis date 2026-12-30. CMS data are U.S.
government works; this package redistributes no row-level CMS
data, aggregates only.

Validation performed: independent re-run 2026-12-30 (fresh
download, independent code) replicated every headline in all four
quarters exactly; QCOR hand-validation n=34 (composition above).
Active and by-type counts match secondary tabulations of the same
file exactly (299,345; Waiver 244,230; PPM 22,034; Accreditation
15,821; Compliance 15,237; Registration 2,023 — e.g.
https://licenserecord.com/guides/clia-lookup and
https://clianumber.com/); CMS December 2026 statistics report
296,849 registered and 281,312 non-exempt laboratories, 2,496 and
(against this record's exempt/VA-excluded 282,777) 1,465 below the
Q3 file counts respectively, across a two-to-three-month gap — a
consistency check, not a validation of the expired tail.
Certificate duration: 42 U.S.C. 263a(c)(2); 42 CFR 493.37,
493.45, 493.49, 493.57, 493.61. Paperless transition: CMS MLN
Connects, 2026-01-15,
https://www.cms.gov/training-education/medicare-learning-network/newsletter/mln-connects-newsletter-january-15-2026 .
Grace-period search summary:
https://www.thedeadlinedesk.com/answers/what-happens-if-clia-certificate-expires/
(secondary; statute/regulation govern).

## Boring explanations, attacked with numbers

- **Renewal-in-process / grace period.** No general grace period
  was found in CMS documentation: a certificate must be in effect
  to accept specimens (42 U.S.C. 263a(b); 42 CFR 493.3(a)), and the
  certificate is not issued until fees are paid (42 CFR
  493.655(a)). Renewal starts long before expiry: Waiver/PPM/
  Accreditation fee coupons arrive ~6 months ahead, Compliance
  survey fees ~12 months ahead with the recertification survey
  inside the last 6 months, and the renewed certificate follows
  compliance + payment. Accreditation certificates renew on
  payment unless the accreditation organization reports loss of
  accreditation; the only continuation windows found are narrow
  (45 days after accreditation withdrawal, 60 days if CMS withdraws
  approval of the accrediting body). So "expired but active-coded"
  is not a documented grace status — but renewal-in-process remains
  the likely explanation for the ≤30-day bucket (722 of 918),
  which is why the headline residue is the >90-day tail, not 918.
- **Data-refresh lag.** The quarterly file lags QCOR (weekly) by
  design. Lag predicts recent expirations clearing next quarter.
  The >90-day tail instead persists at roughly a third per
  quarter (53/170, 47/150, then 47/136), 84 of the 136 Q2 tail
  records carried the same expiration date into Q3 whatever their
  destination, and its size declined only slowly across four
  quarters.
- **Certificate-type gradient as survey-cycle artifact.**
  Compliance renewal is gated on a State Agency survey plus
  deficiency correction, so survey scheduling/correction queues
  plausibly produce its higher tail; Accreditation renewal is
  payment-gated with an accreditor keeping its own cycle, plausibly
  producing the lowest. The gradient is therefore interpretable as
  *process* currency, not laboratory quality — and that is the
  claim made here. Registration's high rate (0.40%) fits its
  temporary, survey-pending nature.
- **Paperless transition.** CMS ended paper fee
  coupons/certificates and paper checks on 2026-03-01 and warned
  missed email could lapse certification. If that drove the tail,
  it should grow after March 2026; instead the >90-day count fell
  (170 → 150 → 136 → 134). No paperless spike is visible in this
  window.
- **Batch/field artifacts.** Demonstrated, not hypothetical: the
  VA batch above moved the Q2 expired total by >1,100 with zero
  tail effect, and 75 Q3 expired records were mailed a certificate
  after their published expiration. Any single-quarter expired
  *total* is fragile; the tail and gradient are the robust
  objects.

## Prior work

Searched 2026-12-30. Commercial CLIA lookup/audit sites publish
active counts and type distributions from the same Q3 2026 file and
explain expired-vs-terminated, but none found quantifies the
expired-but-active-coded denominator, the >90-day tail, its
persistence, or the certificate-type gradient: data.co dataset page
(https://data.co/datasets/cms-clia-laboratories), LicenseRecord
guide (https://licenserecord.com/guides/clia-lookup), Sound Lab
Consultants lookup (https://soundlabconsult.com/clia-lookup),
CLIANumber (https://clianumber.com/), Deadline Desk expiry answers
(https://www.thedeadlinedesk.com/answers/what-happens-if-clia-certificate-expires/).
CMS's own December 2026 CLIA statistics publish registered counts
by type and state but no currency audit
(https://www.cms.gov/files/document/laboratory-statistics.pdf);
its QCOR lookup is weekly and active-only
(https://qcor.cms.gov/clia_lab_lookup). GAO's CLIA oversight report
(GAO-06-416, 2006, https://www.gao.gov/assets/gao-06-416.pdf)
addresses survey quality and data comparability, not registry
currency; the annual Laboratory Registry required by 42 CFR
493.1850 lists sanctions, not expirations; a 2003 HHS OIG audit
found five Puerto Rico labs paid after CLIA/license expiry in a
claims sample
(https://oig.hhs.gov/documents/audit/3676/A-02-02-01014-Complete%20Report.pdf),
a different question (billing after expiry) with no registry
denominator. **Residue statement (search-bounded, 2026-12-30):** commercial
sites already publish the active-coded denominator and by-type
counts from this file, flag individual records whose expiration
dates have passed (Sound Lab Consultants,
https://soundlabconsult.com/clia-lookup), and define active as
holding a current certificate (data.co,
https://data.co/datasets/cms-clia-laboratories). In the dated
search above we found no published aggregate
expired-but-active-coded count, >90-day tail, cross-quarter
persistence, certificate-type gradient, or long-published-term
census. That absence is a search result, not a priority claim;
commercial sites update frequently and may publish equivalent
counts.

## Status gates (Preliminary → Settled)

Settled requires all of: (1) independent re-run from source data,
(2) claims audit of this README against `results/`, (3)
record-specific gates below, (4) promotion logged in
`CHANGELOG.md`. Passing (1)+(2) alone does not make this record
Settled, and Settled is not peer review.

- [x] Independent re-run 2026-12-30 by a second agent (fresh
  download, independent code, every headline exact, all quarters).
- [x] Claims audit 2026-12-30 (fixes applied).
- [x] Stratified hand-validation against QCOR 2026-12-30, n=34
  (12 still expired / 8 renewed / 14 gone; see Limits).
- [ ] Repeat on the Q4 2026 file when published.
- [ ] Novelty re-check at publish time.

## Reproduce

Prerequisites: Python 3 with pandas (see `requirements.txt`; no
version pin was recorded for the shipped run), internet access to
data.cms.gov. From this directory:

```sh
bash reproduce.sh
```

This streams the four quarterly CMS CSVs (URLs in
`code/01_census.py`; needed columns only, aggregates only, no
row-level data saved; laboratory identifiers are held only as
salted hashes in memory for cross-quarter transitions, then
discarded), range-downloads Q2/Q3 2026 again for the extra
aggregates (`code/02_extra_pull.py`; raw files go to a temporary
directory outside this package and are deleted), regenerates the
figure (`code/03_make_figure.py`), and compares rebuilt aggregates
against the shipped ones, printing `REPRODUCE_STATUS=MATCH` or
`REPRODUCE_STATUS=DRIFT` (exit 2 on drift).

REPRODUCE_STATUS, honestly: run end-to-end 2026-12-30, output
`results/results.json` as packaged. CMS bandwidth is slow
(~0.35 MB/s per connection observed 2026-12-30); four quarters in
parallel took ~15 minutes, plus the extra pull. The quarterly files
are fixed historical extracts, so an exact match is expected unless
CMS replaces a file — in which case DRIFT is the signal to
re-audit, not a silent update.

## AI-use disclosure

Produced with substantial AI assistance (analysis, code, and
drafting) directed and reviewed by Tanmay Patil; responsibility for
the work is Tanmay Patil's. All counts were computed by the
packaged scripts from the cited CMS files; independent re-run,
claims audit, attacker review (20/30, FIX-then-publish, fixes
applied) and QCOR hand-validation (n=34) were completed
2026-12-30 by separate agents. Prior-work statements are limited
to the dated search described above. Not done: Q4 2026 repeat,
external peer review. Status labels
(Preliminary/Settled) follow the repository definitions; status
does not transfer through citation or linking.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Written notes, figure,
and derived aggregates: CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Source data (CMS) remain
under their own terms and are not relicensed here.

## How to cite

Cite this component record, not a synthesis/theme/guide page, for
any specific number: Tanmay Patil, "CLIA registry currency as
published: active-coded labs past certificate expiration (CMS,
Q4 2025–Q3 2026)," Biology Research Records,
https://github.com/TanmayPatil-1/biology-research-records —
Preliminary record, December 30, 2026. Cite the version and commit
you read; no DOI is assigned. Quote any number with its qualifiers:
active-coded denominator, quarter-end date, ≤30-day lag majority,
and currency as published is not evidence of illegal testing or
patient harm.

## Files in this package

- `README.md` — this file. `CHANGELOG.md` — corrections and
  changes, dated. `ALLOWLIST.txt` — the explicit file allowlist
  this package was assembled from.
- `code/01_census.py` — four-quarter census (aggregates only).
- `code/02_extra_pull.py` — VA-batch, volume,
  original-participation, and state×type details.
- `code/03_make_figure.py` — figure from `results/results.json`.
- `results/` — `results.json`, `results-extra.json`,
  `table-quarters.csv`, `table-by-certificate-type.csv`
  (aggregates only).
- `figures/figure.svg` — Figure 1 (alt text above).
- `reproduce.sh`, `requirements.txt`, `LICENSE-MIT`,
  `LICENSE-CC-BY-4.0`.
