# Changelog — evening hypokalemia session package

## 2026-12-30 — Promoted from Preliminary to Settled

Record: `evening-hypokalemia-session`

This entry records that an independent re-run and a claims audit have been done and recorded for this package. It is not peer-reviewed and is not clinical guidance. Promotion authorized by owner Tanmay Patil on 2026-12-30: "Send everything brotha publish everything u find worth publishing". The label recorded is Settled. Settled is this programme's own label — independent re-run by a separate team within the same AI-assisted programme, claims audit, record-specific gates cleared or scoped as recorded in this package, and this promotion logged — not peer review, not journal acceptance, and not clinical guidance. Qualifiers, limitations, scope statements, and denominators in the README remain in force exactly as written and must be quoted together with the status label. No result number changes in this promotion; only the status label and its logging change. Status does not transfer or inherit through citation, grouping, theming, paths, or linking to any other record. If an error is found later, a dated correction entry will be added here and the status revisited; Settled does not freeze the record against correction. Readers should cite the commit they read and carry this status with the record's qualifiers attached. The record was produced with substantial AI assistance directed by Tanmay Patil, who holds responsibility for it.

> **How to read codes like "Team R3":** each code (sometimes shortened
> to just "R3") names a different internal AI-assisted team in this same
> programme that checked, fixed, or recorded this record. These teams are
> not outside reviewers, people, or institutions, and nothing here is
> external peer review. A code does not by itself change or transfer
> this record's status label.

**Status: Settled** — research record / working analysis, not
peer-reviewed, not clinical guidance. Entries below record fixes,
reproduction evidence, and claims-audit evidence only; no entry here
changes the status label, and no promotion is logged. Dates are
2026-12-29 unless stated.

Two qualifiers apply to every entry below. "Independent" means a
separate team within the same AI-assisted programme re-ran and checked
the work; it does not mean external peer review. A future "Settled"
label, if one were ever applied to this record, would likewise mean
only that the programme's internal checks were recorded as passed —
it would not mean peer review, and it would not make this record
clinical guidance. This record is still **Preliminary**.

## 2026-12-29 — Transitive dependencies pinned; no numbers or status changed

The 10 transitive dependencies of this record's direct pins (numpy, pandas, scipy and matplotlib) are now pinned to exact versions in `requirements.txt`, below the direct pins. Previously only the direct packages were pinned and transitive versions were resolved at install time, so a fresh install could drift. The pinned transitive versions are the ones a fresh Python 3.12.3 environment resolves and that were verified by clean installation (installed set matching the pins exactly, package checks clean); they are not in every case the older system-package versions used when the record was first audited, some of which have no Python 3.12 wheels. In particular python-dateutil is pinned at 4.0.0 (audited version 2.8.2), where it sits under the pinned pandas 2.1.4. The identical pinned set shared with other records was verified by clean installation; this record itself was not rerun for this change.

The `requirements.txt` comments also now state explicitly that the committed figure(s) were made with matplotlib 3.6.3 while 3.8.4 is pinned (3.6.3 has no Python 3.12 wheel), so regenerated figures may differ in bytes while carrying the same values.

This was a reproducibility and documentation change only, made with AI assistance as part of the same programme that produced the record; it is not external peer review. No headline number changed and the record remains **Preliminary**.

## 2026-12-29 — Per-cycle axis label now says "attended"

- Wording only; no number, result, or status changed. The axis
  label inside the per-cycle figure now says the evening
  session was the one a person attended, not a session assigned
  to them, matching the figure title and caption. The short
  morning, afternoon, and evening category labels inside the
  prevalence figure are unchanged; they sit under a title that
  already says the session was attended. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Summary and caption wording now says "attended"

- Wording only; no number, result, or status changed. In the
  plain-language summary, headline wording, and figure captions,
  session contrasts now say the session was the one a person
  attended (for example, an adjusted attended-evening contrast),
  not a session assigned to them, matching the wording already
  used in this record's title and figure descriptions. Repeated
  shorthand later in the record still relies on that definition,
  stated where the record defines its terms. Status remains
  **Preliminary**; no promotion is logged.

## 2026-12-29 — Python-version wording scoped to evidenced version (Team X14)

- Wording only; no number, status, or gate logic changed. The
  clean install evidenced in this record is Python **3.12.3
  only** (see `requirements.txt` and the rerun record below);
  other Python versions are untested for this record.
  `reproduce.sh` comments and error messages now say so and
  direct users to Python 3.12.3. Its fresh-install gate still
  accepts Python 3.9–3.12 and refuses 3.13+ — that range is wheel
  availability, not a verified-version claim.
  Status remains **Preliminary**; no promotion is logged.

## 2026-12-29 — Rerun and claims audit recorded in-package (audit Team R9, recording Team R10)

- This `CHANGELOG.md` added (previously missing), so the rerun and
  claims-audit evidence summarised below ships inside the package
  instead of living only in internal audit notes. The evidence itself
  is from Team R9 (2026-12-29); Team R10 recorded it here and rewrote
  two README wording spots (see below). No headline number changed,
  and the status remains **Preliminary**.
- README "Reproduce it": the previous unattributed sentence claiming
  the chain had reproduced every headline number, with no scope or
  tolerance stated, was replaced with an attributed, scoped statement
  of the Team R9 rerun (fresh download, fresh venv, figures leg included, numeric-exact
  within the stated tolerance — not byte-identical), keeping the
  attended-session qualifier (attended session, not assigned session).
- README "AI-use disclosure": the previous wording implying that
  checking still had to happen before any citation was replaced with
  plain wording that says what checking has and has not happened: a separate
  team in the same AI-assisted programme re-ran and audited the record
  (Team R9, recorded here), that is not external peer review, further
  independent checking is welcomed, anyone citing the record should
  retain its Preliminary status and its attended-session and
  label-not-diagnosis framing, and it is not clinical guidance.
- No first, discovery, or priority claim is made anywhere in these
  edits; the prior-work ceiling in the README (Pocock et al. 1989 and
  Solomon et al. 1991 credited, among others) is unchanged.

## 2026-12-29 — Claims-audit pass recorded in-package (Team R9)

- **Claims audit completed 2026-12-29 (Team R9, a separate audit team
  within the same AI-assisted programme — not external peer review).**
  Every headline and supporting number in the README was traced to the
  shipped `results/` outputs and matched at the stated rounding,
  including: the 2011–2018 low-potassium label rates by attended
  session (K < 3.5 mmol/L: 3.49% morning, 4.95% afternoon, 6.90%
  evening), the adjusted evening − morning difference of +3.64 pp
  [95% CI 2.17, 5.12], p = 1.3×10⁻⁶, mean potassium 4.04 / 4.00 /
  3.90 mmol/L (adjusted −0.132), the non-significant high-potassium
  tails (K > 5.0 and K > 5.5 mmol/L), the afternoon − morning
  (+1.32 pp), evening − afternoon (+2.32 pp), and fasting-adjusted
  (+2.33 pp) contrasts, and the four discovery-cycle values
  (+4.52 / +2.30 / +6.56 / +1.21 pp).
- Held-out replication traced the same way: 1999–2010 adjusted
  evening − morning +2.90 pp [2.01, 3.78], p = 6.9×10⁻⁹ (prevalence
  2.56% / 3.63% / 5.21% morning / afternoon / evening), positive in
  all six replication cycles and in **10/10 cycles** overall; and
  Aug 2021–Aug 2023 afternoon/evening − morning +0.27 pp
  [−0.32, 0.86], p = .38, stated in the README as weak/attenuated,
  not as confirmation. The root index row was checked and matches,
  labelled Preliminary.
- Claim discipline and novelty wording were audited: no first,
  discovery, or priority claim (search-bounded wording only, with the
  bounded-search caveat stated); predecessors credited — Pocock et
  al. (1989) and Solomon et al. (1991) for time-of-day potassium
  variation and hypokalemia frequency by measurement time, plus
  Sennels et al. (2012), Schmidt et al. (2015), Sun & Weaver (2021),
  and Overwyk et al. (2021); "discovery era" defined as a sample
  label only. Limits were checked as stated, not strengthened:
  attended session is not assigned session, a single low value is a
  label not a diagnosis, fasting is bundled with session, absolute
  percentage-point sizes are platform-dependent, and "no material
  selection detected" is never stated as selection excluded.
- Accessibility was audited: plain-language summary first, glossary
  (session / adjusted / pp / label), contents anchors, clean heading
  hierarchy, figure alt text and captions carrying the values, all
  relative links resolving, AI-assistance disclosure, and a cite
  block that asks for the Preliminary status to be retained.
- The R9 verdict was CONDITIONAL on recording only: this changelog,
  the two README wording rewrites recorded above, and a freeze-time
  re-check against concurrent edits. There were no numeric, novelty,
  or gate blockers. **Status remains Preliminary**; no promotion is
  logged, and the README caveats and AI-assistance disclosure are
  retained in substance.

## 2026-12-29 — Independent rerun, figures leg included: numeric-exact (Team R9)

- An independent fresh run of `reproduce.sh` as written, on a scratch
  copy outside the package tree (Team R9, 2026-12-29 — a separate
  team within the same AI-assisted programme, not external peer
  review). The system matplotlib (3.6.3) did not match the pin, so
  the script built a fresh `.venv` in scratch and installed the exact
  pins from `requirements.txt`: numpy 1.26.4, pandas 2.1.4,
  scipy 1.11.4, matplotlib 3.8.4 (Python 3.12.3). 51 fresh CDC/NCHS
  `.xpt` files were downloaded anew, and all three analysis scripts
  ran — `01_discovery_2011_2018.py`,
  `02_replication_1999_2010_2021_2023.py`, and the figures leg
  `03_figures.py` — the headline self-check reported MATCH, and the
  run exited 0.
- Headline values reproduced at the stated rounding: K < 3.5 mmol/L
  label 3.49% / 4.95% / 6.90% by attended morning / afternoon /
  evening session (attended session, not assigned session) in
  2011–2018, adjusted evening − morning +3.64 pp, held-out
  1999–2010 replication +2.90 pp, 2021–2023 afternoon/evening
  +0.27 pp, and 10/10 cycles positive.
- All 8 `results/` files were numerically identical to the committed
  copies within float-representation tolerance: maximum absolute
  difference 2.1×10⁻¹¹ (`replication_results.json`); CSVs
  ≤ 5.9×10⁻¹². This is recorded as **numeric-exact, not
  byte-identical**: file bytes differ in the last float digits, which
  is not a discrepancy.
- Figures were regenerated in the same run under matplotlib 3.8.4
  with the same values and labels (Figure 2 checked visually: 10/10
  cycles positive, about +1.21 to +6.56 pp). Figure bytes differ from
  the shipped renders, which were made under matplotlib 3.6.3, as
  `requirements.txt` discloses; the shipped figures are kept. One
  cosmetic note from the rerun: the 3.8.4-regenerated Figure 2 clips
  its x-axis label at the right edge, while the shipped 3.6.3 render
  does not — if regenerated figures are ever adopted, shorten that
  label first.
- Raw `.xpt` downloads and the scratch venv were deleted after the
  run; no raw participant-level data is in this package. The audit
  verdict was CONDITIONAL (in-package recording owed), not a status
  change; the record stays **Preliminary**.

## 2026-12-29 — Initial preliminary record

- Package prepared as a preliminary research record (see README for
  claim, methods, limitations, and reproduction).
