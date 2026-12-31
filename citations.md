# Citation bundle

[Back to Biology Research Records — index of all 163 records (16 Settled, 147 Preliminary)](README.md)

> **Status — not peer-reviewed, not clinical guidance.** Of the 163 records, 16 are Settled — including `single-reading-abi`, Settled (core); exploratory appendix Preliminary — and 147 are Preliminary. Settled is this programme's own label (independent re-run, claims audit, record-specific gates cleared or scoped as recorded, promotion logged 2026-12-30); it is not peer review, and no record here — Settled or Preliminary — is peer-reviewed or clinical guidance.
> Every record was produced with substantial AI
> assistance (Muse agents directed by Tanmay Patil). No first, discovery,
> or priority claim is made for any record. Status does not transfer or
> inherit through citation, grouping, or linking: citing the collection or
> a bundle promotes no component record, and no record inherits another
> record's checking or status.

Repository: https://github.com/TanmayPatil-1/biology-research-records
(version v0.109.0, 2026-12-30; first released as v0.1.0-preliminary,
2026-12-29, all Preliminary). Citation entries below carry each record's
status as of v0.109.0; cite the commit you actually read. No DOI
exists and none is implied.

**Contents:** [The one rule that matters](#1-the-one-rule-that-matters) ·
[Which citation do I use? (plain language)](#2-which-citation-do-i-use-plain-language) ·
[Whole-collection citation](#3-whole-collection-citation) ·
[Canonical citation for each record](#4-canonical-citation-for-each-record)

## 1. The one rule that matters

Every record carries its own status — **Settled** or **Preliminary**
(16 Settled, 147 Preliminary; `single-reading-abi` Settled (core);
exploratory appendix Preliminary) — and every record is
**not peer-reviewed** (Settled is not peer review) and **not
clinical guidance**, and every record was produced with **substantial
AI assistance (Muse agents directed by Tanmay Patil)**. No first,
discovery, or priority claim is made for any record, and no citation
form below may be used to imply one. That disclosure is part of the citation, not a footnote you
may drop. A citation that makes a record look like a journal article, or
that omits the record's own status / not-peer-reviewed / AI assistance, or calls a Preliminary record Settled (or ABI Settled without its core qualifier), is a miscitation
of this collection. Numbers may change as checking continues, which is why
each citation carries the commit: it pins down exactly
which version you read. Add the date you accessed the record when
you cite it.

Canonical disclosure lines (status form used verbatim in every citation below):

> Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. / Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's.

Canonical license summary (used verbatim below):

> Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms.

In plain terms: reuse the code under MIT; reuse the writing, figures, and
derived aggregate results with credit under CC BY 4.0; the underlying
datasets (NHANES, PTB-XL, ClinicalTrials.gov, FDA sources, linked mortality)
are not ours to license — credit the original provider as the record says,
and any frozen extract of public trial- or label-level records stays under
its provider's terms, outside the CC BY 4.0 grant.

**Why the bracketed suffix travels:** BibTeX styles and GitHub's generated citation
routinely drop `note`/`howpublished`/`abstract` fields, so every copyable
form below ALSO carries this bracketed suffix immediately after the exact
record title (the title itself is unchanged, verbatim from the package H1;
the suffix is not part of the title and must not be stripped when copying):

> [Settled (or Preliminary, or for single-reading-abi: Settled (core); exploratory appendix Preliminary), not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] — carry the record's own status first in the suffix; do not strip or upgrade it.

The full disclosure + license sentences remain in the body of every plain
citation, BibTeX `note`, and CITATION.cff `abstract` as well - the suffix is
the part that survives even a title-only rendering.

**Status does not transfer through citation.** Citing the collection
or the `draw-time-labels` bundle does not promote any component
record, citing a component does not promote the bundle, and no record
inherits another record's checking or status by being cited alongside
it. Seven of the eight session-family members are Settled; the
`draw-time-labels` bundle remains Preliminary (7 Settled + 1
Preliminary of 8). `afternoon-tsh-nhanes` is Settled on its own
promotion and lends no status to the bundle or any other record. Session figures are by
attended session, not assigned session, and that qualifier must
travel with any session number you quote.

## 2. Which citation do I use? (plain language)

Think of the collection as a box of 30 labelled folders. Cite the folder
you actually took the number or claim from — not the whole box, and not a
summary of the folder.

- **One specific number or claim → cite that one record.** Example: the
  thyroid figures by attended session (4.15% morning, 2.07% afternoon,
  4.21% evening) come from the Settled record
  `afternoon-tsh-nhanes`, so cite that record (§4), with its
  attended-session qualifier — not the bundle, and not as a
  morning-vs-afternoon contrast with the evening rebound dropped.
- **The pattern across several labels → cite the synthesis
  `draw-time-labels`, plus the component record for each number you quote.**
  `draw-time-labels` is a plain-language synthesis of the exam-session
  records (thyroid, iron, white blood cells, blood-pressure screening,
  potassium, plus a nulls panel). It has no analysis code or pooled number
  of its own; its numbers come from its components. The bundle is
  itself Preliminary: it neither inherits its components' status or
  checking nor confers its own on them, and it promotes last — a
  bundle citation never substitutes for the component citation.
- **No double-counting.** The synthesis and its components are the *same
  evidence at two zoom levels*, not independent confirmations of each
  other. Do not cite `draw-time-labels` *and* `afternoon-tsh-nhanes` as if
  two separate studies found the thyroid result, and do not add up
  label counts across components as if they were one pooled effect (eras
  and analytes differ; the synthesis itself says counterfactual counts are
  not summable). One finding, one primary citation; add the synthesis only
  when you are making the cross-label point.
- **Selection worries about the session records → also cite
  `session-falsification-nulls`.** It is the controls battery behind the
  whole session family; cite it alongside any session record when whether
  evening attendees are simply different people is at issue, keeping its
  exact wording (“no material selection detected in-cohort”, never
  “selection excluded”) and its one flagged anti-TPO exception.
- **The collection as a whole → cite the bundle (§3), once.** Use this when
  you are referring to the set of 163 records itself (e.g. “a collection of
  research records (16 Settled, 147 Preliminary) on measurement and labelling”), not for any single
  finding. Do not list all 163 records to support one number.
- **Panels cite the same way as records.** `wbc-session-labels` and
  `pulse-session-panel` are supporting/methods panels within the session
  family, but they are Settled records (promotion logged 2026-12-30) and are cited with the
  same format; “panel” describes their role, not a lower status,
  and panel membership transfers no status to or from the family.
- **GitHub's “Cite this repository” button** (from `CITATION.cff`)
  always cites the whole collection, even if you arrived via a
  subfolder. For a single record, copy that record's plain-text or BibTeX
  citation from §4 instead.

## 3. Whole-collection citation

Plain text:

> Patil, T. (2026). Biology Research Records: 163 records (16 Settled, 147 Preliminary) (162 analyses and one synthesis, `draw-time-labels`) on how clinical and population-health labels differ across measurement and reporting choices [16 Settled, 147 Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]. GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.108.0 (cite the commit you read). Digital research records (16 Settled, 147 Preliminary; not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Source datasets (NHANES, PTB-XL, ClinicalTrials.gov, FDA label sources, linked mortality files) remain under their providers' terms; cite the original provider as the relevant record specifies. Also: cite the component record for any single number or claim; this collection citation is for the set of 163 records itself, carries no pooled number, and no record inherits another record's status.

BibTeX:

```bibtex
@misc{patil2026_biology_research_records,
  author       = {Patil, Tanmay},
  title        = {Biology Research Records: 163 records (16 Settled, 147 Preliminary) on how clinical and population-health labels differ across measurement and reporting choices [16 Settled, 147 Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {GitHub repository, version v0.78.0 (cite the commit you read)},
  note         = {162 analyses and one synthesis (draw-time-labels). Digital research records (16 Settled, 147 Preliminary; not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Source datasets remain under their providers' terms. Also: cite the component record for any single number or claim; this collection citation is for the set of 163 records itself, carries no pooled number, and no record inherits another record's status.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records}
}
```

Also: cite the component record for any single number or claim; this collection citation is for the set of 163 records itself, carries no pooled number, and no record inherits another record's status.

## 4. Canonical citation for each record

Titles below are copied from each package README's first heading, so a
citation can be matched back to its folder without guessing. Where a
package requires extra credit or qualifier-carrying, that instruction is
kept under “Also” — it is part of citing that record correctly, and
the same Also text is embedded at the end of the plain-text citation, the
BibTeX `note`, and the CITATION.cff reference `abstract`, so copying any
one form carries the qualifier. Each canonical citation below carries an Also note.

### `draw-time-labels`

Plain text:

> Patil, T. (2026). Several labels are more or less common by attended exam session [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`draw-time-labels/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES public-use files (CDC/NCHS), cycles as stated for each member record. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Synthesis record: cite this only for the cross-label pattern; for any single label's number cite the component record instead (see section 2), never both as independent confirmations and never as a pooled/summable count. Sessions were attended, not assigned; session is not clock/draw time for every measure (blood pressure and pulse are exam-session measures).

BibTeX:

```bibtex
@misc{patil2026_draw_time_labels,
  author       = {Patil, Tanmay},
  title        = {Several labels are more or less common by attended exam session [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (draw-time-labels/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES public-use files (CDC/NCHS), cycles as stated for each member record. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Synthesis record: cite this only for the cross-label pattern; for any single label's number cite the component record instead (see section 2), never both as independent confirmations and never as a pooled/summable count. Sessions were attended, not assigned; session is not clock/draw time for every measure (blood pressure and pulse are exam-session measures).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/draw-time-labels}
}
```

Also: Synthesis record: cite this only for the cross-label pattern; for any single label's number cite the component record instead (see section 2), never both as independent confirmations and never as a pooled/summable count. Sessions were attended, not assigned; session is not clock/draw time for every measure (blood pressure and pulse are exam-session measures).

### `afternoon-tsh-nhanes`

Plain text:

> Patil, T. (2026). Subclinical hypothyroidism labels differ by attended exam session: near-threshold TSH classification in NHANES 2007–2012 [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`afternoon-tsh-nhanes/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2007–2012 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended examination session, not assigned: quote 4.15% morning, 2.07% afternoon and the 4.21% evening rebound together -- never the afternoon-vs-morning pair alone without the evening rebound. Also cite the NHANES source data and the predecessor work named in the package (Razvi et al. 2020; Andersen et al. 2015; Zhang et al. 2021; Pearce et al. 2013 ETA guideline); do not present the timing gradient itself as new.

BibTeX:

```bibtex
@misc{patil2026_afternoon_tsh_nhanes,
  author       = {Patil, Tanmay},
  title        = {Subclinical hypothyroidism labels differ by attended exam session: near-threshold TSH classification in NHANES 2007–2012 [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (afternoon-tsh-nhanes/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2007–2012 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended examination session, not assigned: quote 4.15\% morning, 2.07\% afternoon and the 4.21\% evening rebound together -- never the afternoon-vs-morning pair alone without the evening rebound. Also cite the NHANES source data and the predecessor work named in the package (Razvi et al. 2020; Andersen et al. 2015; Zhang et al. 2021; Pearce et al. 2013 ETA guideline); do not present the timing gradient itself as new.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/afternoon-tsh-nhanes}
}
```

Also: Attended examination session, not assigned: quote 4.15% morning, 2.07% afternoon and the 4.21% evening rebound together -- never the afternoon-vs-morning pair alone without the evening rebound. Also cite the NHANES source data and the predecessor work named in the package (Razvi et al. 2020; Andersen et al. 2015; Zhang et al. 2021; Pearce et al. 2013 ETA guideline); do not present the timing gradient itself as new.

### `iron-tsat-session`

Plain text:

> Patil, T. (2026). Iron-deficiency label (TSAT) differs by attended exam session, 1999–2002 and 2017–2020: ferritin stays flat, the anemia label barely moves [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`iron-tsat-session/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES public-use files (CDC/NCHS): 1999–2006 (primary adults 1999–2002; confirmatory women 20–49 pooled 1999–2006), 2017–March 2020 (modern replication), and 2021–23 iron-only (no TSAT file). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended session, not assigned; era-split (1999-2002 and 2017-2020): the iron-deficiency label (TSAT) moves by session while ferritin stays flat in both eras and the anemia label barely moves -- label instability, not iron-deficiency anemia. Also cite the NHANES source data and the predecessor work named in the package (e.g. Looker et al. 1995; JAMA 2025 review / Tawfik et al. 2024 for the label definition); do not present daily iron variation itself as new.

BibTeX:

```bibtex
@misc{patil2026_iron_tsat_session,
  author       = {Patil, Tanmay},
  title        = {Iron-deficiency label (TSAT) differs by attended exam session, 1999–2002 and 2017–2020: ferritin stays flat, the anemia label barely moves [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (iron-tsat-session/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES public-use files (CDC/NCHS): 1999–2006 (primary adults 1999–2002; confirmatory women 20–49 pooled 1999–2006), 2017–March 2020 (modern replication), and 2021–23 iron-only (no TSAT file). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended session, not assigned; era-split (1999-2002 and 2017-2020): the iron-deficiency label (TSAT) moves by session while ferritin stays flat in both eras and the anemia label barely moves -- label instability, not iron-deficiency anemia. Also cite the NHANES source data and the predecessor work named in the package (e.g. Looker et al. 1995; JAMA 2025 review / Tawfik et al. 2024 for the label definition); do not present daily iron variation itself as new.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/iron-tsat-session}
}
```

Also: Attended session, not assigned; era-split (1999-2002 and 2017-2020): the iron-deficiency label (TSAT) moves by session while ferritin stays flat in both eras and the anemia label barely moves -- label instability, not iron-deficiency anemia. Also cite the NHANES source data and the predecessor work named in the package (e.g. Looker et al. 1995; JAMA 2025 review / Tawfik et al. 2024 for the label definition); do not present daily iron variation itself as new.

### `wbc-session-labels`

Plain text:

> Patil, T. (2026). White-blood-cell labels at both tails differ by attended exam session (NHANES 2011–2018) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`wbc-session-labels/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended session, not assigned; era-split because the analyzer changed after 2011-12, and quote both tails (too-high more common in evening attendees, too-low less common) rather than one tail alone. Also cite the NHANES source data and the prior diurnal-WBC / reference-interval literature named in the package; do not present the time-of-day gradient itself as new.

BibTeX:

```bibtex
@misc{patil2026_wbc_session_labels,
  author       = {Patil, Tanmay},
  title        = {White-blood-cell labels at both tails differ by attended exam session (NHANES 2011–2018) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (wbc-session-labels/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended session, not assigned; era-split because the analyzer changed after 2011-12, and quote both tails (too-high more common in evening attendees, too-low less common) rather than one tail alone. Also cite the NHANES source data and the prior diurnal-WBC / reference-interval literature named in the package; do not present the time-of-day gradient itself as new.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/wbc-session-labels}
}
```

Also: Attended session, not assigned; era-split because the analyzer changed after 2011-12, and quote both tails (too-high more common in evening attendees, too-low less common) rather than one tail alone. Also cite the NHANES source data and the prior diurnal-WBC / reference-interval literature named in the package; do not present the time-of-day gradient itself as new.

### `htn-session-screening`

Plain text:

> Patil, T. (2026). Measured hypertension screening prevalence differs by attended exam session (NHANES) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`htn-session-screening/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018 and August 2021–August 2023 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended exam session (blood pressure is an exam-time measure, not a draw-time measure), not assigned. Also cite Thomas et al. (2008) for the prior primary-care time-of-day result; do not present time-of-day blood-pressure variation itself as new. Carry the qualifiers: screening prevalence only, not diagnosis; untreated headline; 2021-23 attenuation; selection not excluded.

BibTeX:

```bibtex
@misc{patil2026_htn_session_screening,
  author       = {Patil, Tanmay},
  title        = {Measured hypertension screening prevalence differs by attended exam session (NHANES) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (htn-session-screening/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018 and August 2021–August 2023 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended exam session (blood pressure is an exam-time measure, not a draw-time measure), not assigned. Also cite Thomas et al. (2008) for the prior primary-care time-of-day result; do not present time-of-day blood-pressure variation itself as new. Carry the qualifiers: screening prevalence only, not diagnosis; untreated headline; 2021-23 attenuation; selection not excluded.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/htn-session-screening}
}
```

Also: Attended exam session (blood pressure is an exam-time measure, not a draw-time measure), not assigned. Also cite Thomas et al. (2008) for the prior primary-care time-of-day result; do not present time-of-day blood-pressure variation itself as new. Carry the qualifiers: screening prevalence only, not diagnosis; untreated headline; 2021-23 attenuation; selection not excluded.

### `evening-hypokalemia-session`

Plain text:

> Patil, T. (2026). A low-potassium label is about twice as common in attended evening exams (NHANES) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`evening-hypokalemia-session/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018, with held-out 1999–2010, public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended session, not assigned; retain the label-not-diagnosis framing: K below 3.5 in 3.49% of morning vs 6.90% of evening attendees (2011-2018), adjusted evening +3.64 pp, replicated at +2.90 pp in held-out 1999-2010.

BibTeX:

```bibtex
@misc{patil2026_evening_hypokalemia_session,
  author       = {Patil, Tanmay},
  title        = {A low-potassium label is about twice as common in attended evening exams (NHANES) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (evening-hypokalemia-session/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018, with held-out 1999–2010, public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Attended session, not assigned; retain the label-not-diagnosis framing: K below 3.5 in 3.49\% of morning vs 6.90\% of evening attendees (2011-2018), adjusted evening +3.64 pp, replicated at +2.90 pp in held-out 1999-2010.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/evening-hypokalemia-session}
}
```

Also: Attended session, not assigned; retain the label-not-diagnosis framing: K below 3.5 in 3.49% of morning vs 6.90% of evening attendees (2011-2018), adjusted evening +3.64 pp, replicated at +2.90 pp in held-out 1999-2010.

### `pulse-session-panel`

Plain text:

> Patil, T. (2026). Pulse is higher in attended afternoon/evening exam sessions — a methods panel (NHANES 2011–2018) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`pulse-session-panel/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Methods panel, not a standalone diagnosis claim and not new biology: attended exam session, not assigned, and pulse is an exam-time measure, not a draw-time measure. Quote about 1.9 bpm higher adjusted pulse in afternoon/evening attendees with the round-number cutoff label (at least 90 bpm: 7.0% morning to 10.9% evening) and the null that weight/BMI show no detectable session difference; a single-visit threshold crossing is a label, not a diagnosis.

BibTeX:

```bibtex
@misc{patil2026_pulse_session_panel,
  author       = {Patil, Tanmay},
  title        = {Pulse is higher in attended afternoon/evening exam sessions — a methods panel (NHANES 2011–2018) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (pulse-session-panel/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2018 public-use files (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Methods panel, not a standalone diagnosis claim and not new biology: attended exam session, not assigned, and pulse is an exam-time measure, not a draw-time measure. Quote about 1.9 bpm higher adjusted pulse in afternoon/evening attendees with the round-number cutoff label (at least 90 bpm: 7.0\% morning to 10.9\% evening) and the null that weight/BMI show no detectable session difference; a single-visit threshold crossing is a label, not a diagnosis.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/pulse-session-panel}
}
```

Also: Methods panel, not a standalone diagnosis claim and not new biology: attended exam session, not assigned, and pulse is an exam-time measure, not a draw-time measure. Quote about 1.9 bpm higher adjusted pulse in afternoon/evening attendees with the round-number cutoff label (at least 90 bpm: 7.0% morning to 10.9% evening) and the null that weight/BMI show no detectable session difference; a single-visit threshold crossing is a label, not a diagnosis.

### `session-falsification-nulls`

Plain text:

> Patil, T. (2026). What did not move: falsification and nulls for the attended exam-session records (NHANES) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`session-falsification-nulls/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES public-use files (CDC/NCHS), 2011–2018 and 2007–2012 (anti-TPO) [cycles made explicit here from the root index; package citation says only “cycles as stated above”]. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Retain the anti-TPO cell (-2.28 pp against its +/-2.0 pp bound) with its decomposition and the exact wording 'no material selection detected in-cohort' (never 'selection excluded'); labels reported as inconclusive did not pass their bounds. Cite alongside a session record when selection is at issue. Retain the attended-session qualifier (attended, not assigned) with any figure quoted from this record.

BibTeX:

```bibtex
@misc{patil2026_session_falsification_nulls,
  author       = {Patil, Tanmay},
  title        = {What did not move: falsification and nulls for the attended exam-session records (NHANES) [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (session-falsification-nulls/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES public-use files (CDC/NCHS), 2011–2018 and 2007–2012 (anti-TPO) [cycles made explicit here from the root index; package citation says only “cycles as stated above”]. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Retain the anti-TPO cell (-2.28 pp against its +/-2.0 pp bound) with its decomposition and the exact wording 'no material selection detected in-cohort' (never 'selection excluded'); labels reported as inconclusive did not pass their bounds. Cite alongside a session record when selection is at issue. Retain the attended-session qualifier (attended, not assigned) with any figure quoted from this record.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/session-falsification-nulls}
}
```

Also: Retain the anti-TPO cell (-2.28 pp against its +/-2.0 pp bound) with its decomposition and the exact wording 'no material selection detected in-cohort' (never 'selection excluded'); labels reported as inconclusive did not pass their bounds. Cite alongside a session record when selection is at issue. Retain the attended-session qualifier (attended, not assigned) with any figure quoted from this record.

### `anaemia-cutoff-over65`

Plain text:

> Patil, T. (2026). Anaemia haemoglobin cutoffs above age 65 — NHANES healthy-reference check [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`anaemia-cutoff-over65/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2015–2023 public-use data (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Age-graded only, conditional on unverified exclusion codings: quote the 76-80 figures with their intervals (men 116.5 g/L vs the 130 cutoff; women 118.4 g/L, interval includes 120, so the cutoff is not excluded in women) and the Braat-inspired / mmc1-unverified labels as the package instructs; do not quote the withdrawn pooled headline.

BibTeX:

```bibtex
@misc{patil2026_anaemia_cutoff_over65,
  author       = {Patil, Tanmay},
  title        = {Anaemia haemoglobin cutoffs above age 65 — NHANES healthy-reference check [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (anaemia-cutoff-over65/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2015–2023 public-use data (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Age-graded only, conditional on unverified exclusion codings: quote the 76-80 figures with their intervals (men 116.5 g/L vs the 130 cutoff; women 118.4 g/L, interval includes 120, so the cutoff is not excluded in women) and the Braat-inspired / mmc1-unverified labels as the package instructs; do not quote the withdrawn pooled headline.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/anaemia-cutoff-over65}
}
```

Also: Age-graded only, conditional on unverified exclusion codings: quote the 76-80 figures with their intervals (men 116.5 g/L vs the 130 cutoff; women 118.4 g/L, interval includes 120, so the cutoff is not excluded in women) and the Braat-inspired / mmc1-unverified labels as the package instructs; do not quote the withdrawn pooled headline.

### `fib4-prediabetes`

Plain text:

> Patil, T. (2026). Does the ADA FIB-4 pathway sort fibrosis risk in prediabetes? A referral-burden analysis in NHANES elastography data [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`fib4-prediabetes/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2017–March 2020 public-use elastography data (CDC/NCHS) [cycle made explicit here from the root index; package citation omits it]. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote with the surrogate and the gates: AUC 0.522 (0.50 = no discrimination) for LSM at least 8 kPa, an elastography surrogate, not biopsy; LSM at least 8 kPa in 9.9% / 10.0% / 30.2% across the low / intermediate / high FIB-4 bands. Stays Preliminary: Semmler/Liang supplements not yet directly retrieved, independent clinical/methods review and the codebook checklist still open; passing recorded checks alone is not promotion.

BibTeX:

```bibtex
@misc{patil2026_fib4_prediabetes,
  author       = {Patil, Tanmay},
  title        = {Does the ADA FIB-4 pathway sort fibrosis risk in prediabetes? A referral-burden analysis in NHANES elastography data [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (fib4-prediabetes/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2017–March 2020 public-use elastography data (CDC/NCHS) [cycle made explicit here from the root index; package citation omits it]. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote with the surrogate and the gates: AUC 0.522 (0.50 = no discrimination) for LSM at least 8 kPa, an elastography surrogate, not biopsy; LSM at least 8 kPa in 9.9\% / 10.0\% / 30.2\% across the low / intermediate / high FIB-4 bands. Stays Preliminary: Semmler/Liang supplements not yet directly retrieved, independent clinical/methods review and the codebook checklist still open; passing recorded checks alone is not promotion.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/fib4-prediabetes}
}
```

Also: Quote with the surrogate and the gates: AUC 0.522 (0.50 = no discrimination) for LSM at least 8 kPa, an elastography surrogate, not biopsy; LSM at least 8 kPa in 9.9% / 10.0% / 30.2% across the low / intermediate / high FIB-4 bands. Stays Preliminary: Semmler/Liang supplements not yet directly retrieved, independent clinical/methods review and the codebook checklist still open; passing recorded checks alone is not promotion.

### `single-reading-abi`

Plain text:

> Patil, T. (2026). Single-reading ABI inflates PAD flags, consistent with first-reading brachial elevation [Settled (core); exploratory appendix Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`single-reading-abi/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled (core); exploratory appendix Preliminary digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 1999–2004 public-use data (CDC/NCHS), with linked mortality as stated in the record. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Ages 40-59: quote the 42.9% category-change and 32.2% exit-PAD/borderline figures together (the rest move between PAD and borderline), the brachial-averaging figure with its weighting label, and the hazard ratio as the labelled 0.92-1.00 range, as the package instructs.

BibTeX:

```bibtex
@misc{patil2026_single_reading_abi,
  author       = {Patil, Tanmay},
  title        = {Single-reading ABI inflates PAD flags, consistent with first-reading brachial elevation [Settled (core); exploratory appendix Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (single-reading-abi/), version v0.36.0 (cite the commit you read)},
  note         = {Settled (core); exploratory appendix Preliminary digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 1999–2004 public-use data (CDC/NCHS), with linked mortality as stated in the record. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Ages 40-59: quote the 42.9\% category-change and 32.2\% exit-PAD/borderline figures together (the rest move between PAD and borderline), the brachial-averaging figure with its weighting label, and the hazard ratio as the labelled 0.92-1.00 range, as the package instructs.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/single-reading-abi}
}
```

Also: Ages 40-59: quote the 42.9% category-change and 32.2% exit-PAD/borderline figures together (the rest move between PAD and borderline), the brachial-averaging figure with its weighting label, and the hazard ratio as the labelled 0.92-1.00 range, as the package instructs.

### `spirometry-age11-cliff`

Plain text:

> Patil, T. (2026). At age 11 NHANES doubles the minimum exhalation time — FEV1/FVC is lower just after the birthday in most windows, but near zero in quality-A/B tests at ±24 months [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`spirometry-age11-cliff/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2007–2010 public-use data (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote exhalation +1.37 s and classification +6.2 pp (p = 0.097, not statistically significant) together, with bandwidth-sensitivity, the near-zero quality-A/B result at +/-24 months and no FEV1 jump; never as an asthma-control claim.

BibTeX:

```bibtex
@misc{patil2026_spirometry_age11_cliff,
  author       = {Patil, Tanmay},
  title        = {At age 11 NHANES doubles the minimum exhalation time — FEV1/FVC is lower just after the birthday in most windows, but near zero in quality-A/B tests at ±24 months [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (spirometry-age11-cliff/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2007–2010 public-use data (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote exhalation +1.37 s and classification +6.2 pp (p = 0.097, not statistically significant) together, with bandwidth-sensitivity, the near-zero quality-A/B result at +/-24 months and no FEV1 jump; never as an asthma-control claim.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/spirometry-age11-cliff}
}
```

Also: Quote exhalation +1.37 s and classification +6.2 pp (p = 0.097, not statistically significant) together, with bandwidth-sensitivity, the near-zero quality-A/B result at +/-24 months and no FEV1 jump; never as an asthma-control claim.

### `ptbxl-label-source-audit`

Plain text:

> Patil, T. (2026). One in four PTB-XL records is not certainly human-validated — and that quarter is essentially one site, one device, and absent from the official test fold [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ptbxl-label-source-audit/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: PTB-XL v1.0.3 public metadata (PhysioNet). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: 26.3% (5,743/21,799) are not certainly human-validated -- that is not 'certainly machine-only' and not proof the labels are wrong; that group is essentially one site and one device (confounded, effects not separable) and is 0% of the validation/test folds. Metadata audit only: no waveforms analysed, no model trained.

BibTeX:

```bibtex
@misc{patil2026_ptbxl_label_source_audit,
  author       = {Patil, Tanmay},
  title        = {One in four PTB-XL records is not certainly human-validated — and that quarter is essentially one site, one device, and absent from the official test fold [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ptbxl-label-source-audit/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: PTB-XL v1.0.3 public metadata (PhysioNet). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: 26.3\% (5,743/21,799) are not certainly human-validated -- that is not 'certainly machine-only' and not proof the labels are wrong; that group is essentially one site and one device (confounded, effects not separable) and is 0\% of the validation/test folds. Metadata audit only: no waveforms analysed, no model trained.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ptbxl-label-source-audit}
}
```

Also: 26.3% (5,743/21,799) are not certainly human-validated -- that is not 'certainly machine-only' and not proof the labels are wrong; that group is essentially one site and one device (confounded, effects not separable) and is 0% of the validation/test folds. Metadata audit only: no waveforms analysed, no model trained.

### `pregnancy-registry-silence`

Plain text:

> Patil, T. (2026). Pregnancy is recorded as a reason for leaving trials, but a live-birth adverse-event term appears in 0 of 1,549 contamination-adjusted trials' safety tables (adverse-event-term search only) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`pregnancy-registry-silence/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Adverse-event-term search only: a live-birth adverse-event term appears in 0/1,549 contamination-adjusted trials (0/1,571 unadjusted) while refined adverse fetal-outcome adverse-event terms appear in 409/1,549 = 26.4% -- never 'normal outcomes are absent' from the registry. The 7.20 per 1,000 women enrolled rate (4,700/652,907; sensitivity 7.0-7.4) is a cohort-mix average, not a per-trial rate. Accounted-outcome bound ≤726/4,731 (≤15.35%): at most 726 of 4,731 maximum-period pregnancy-withdrawal events can be accounted for by a refined adverse-outcome AE count (an accounted upper bound, not an estimate), so at least 84.65% (≥4,005/4,731) are not accounted for by an adverse outcome in AE tables. In the 24 sampled located primary publications, 9/24 reported a pregnancy count, 0/24 any fetal outcome, and 0/24 a live-birth count, on material searched as of 2026-12-29 (supplement rows checked 9/13, unsearched not silent).

BibTeX:

```bibtex
@misc{patil2026_pregnancy_registry_silence,
  author       = {Patil, Tanmay},
  title        = {Pregnancy is recorded as a reason for leaving trials, but a live-birth adverse-event term appears in 0 of 1,549 contamination-adjusted trials' safety tables (adverse-event-term search only) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (pregnancy-registry-silence/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Adverse-event-term search only: a live-birth adverse-event term appears in 0/1,549 contamination-adjusted trials (0/1,571 unadjusted) while refined adverse fetal-outcome adverse-event terms appear in 409/1,549 = 26.4\% -- never 'normal outcomes are absent' from the registry. The 7.20 per 1,000 women enrolled rate (4,700/652,907; sensitivity 7.0-7.4) is a cohort-mix average, not a per-trial rate. Accounted-outcome bound ≤726/4,731 (≤15.35\%): at most 726 of 4,731 maximum-period pregnancy-withdrawal events can be accounted for by a refined adverse-outcome AE count (an accounted upper bound, not an estimate), so at least 84.65\% (≥4,005/4,731) are not accounted for by an adverse outcome in AE tables. In the 24 sampled located primary publications, 9/24 reported a pregnancy count, 0/24 any fetal outcome, and 0/24 a live-birth count, on material searched as of 2026-12-29 (supplement rows checked 9/13, unsearched not silent).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/pregnancy-registry-silence}
}
```

Also: Adverse-event-term search only: a live-birth adverse-event term appears in 0/1,549 contamination-adjusted trials (0/1,571 unadjusted) while refined adverse fetal-outcome adverse-event terms appear in 409/1,549 = 26.4% -- never 'normal outcomes are absent' from the registry. The 7.20 per 1,000 women enrolled rate (4,700/652,907; sensitivity 7.0-7.4) is a cohort-mix average, not a per-trial rate. Accounted-outcome bound ≤726/4,731 (≤15.35%): at most 726 of 4,731 maximum-period pregnancy-withdrawal events can be accounted for by a refined adverse-outcome AE count (an accounted upper bound, not an estimate), so at least 84.65% (≥4,005/4,731) are not accounted for by an adverse outcome in AE tables. In the 24 sampled located primary publications, 9/24 reported a pregnancy count, 0/24 any fetal outcome, and 0/24 a live-birth count, on material searched as of 2026-12-29 (supplement rows checked 9/13, unsearched not silent).

### `deadline-bunching-on-time-invisible`

Plain text:

> Patil, T. (2026). On time but invisible: industry trial results bunch at the FDAAA deadline, so legal compliance and public availability diverge [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`deadline-bunching-on-time-invisible/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote the attenuation with the bunching: 2024 held-out cohort +11.42 pp in days 331-365 (40.6% industry vs 29.2% other sponsors; posted by day 365, 25.0% vs 39.9%, -14.88 pp), attenuating to +1.23 pp in the descriptive 2025H1 cohort (157/467 vs 126/389, n=889). Submission is not posting; no rule-breaking claim, and convergence vs recent-cohort censoring is unresolved.

BibTeX:

```bibtex
@misc{patil2026_deadline_bunching_on_time_invisible,
  author       = {Patil, Tanmay},
  title        = {On time but invisible: industry trial results bunch at the FDAAA deadline, so legal compliance and public availability diverge [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (deadline-bunching-on-time-invisible/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote the attenuation with the bunching: 2024 held-out cohort +11.42 pp in days 331-365 (40.6\% industry vs 29.2\% other sponsors; posted by day 365, 25.0\% vs 39.9\%, -14.88 pp), attenuating to +1.23 pp in the descriptive 2025H1 cohort (157/467 vs 126/389, n=889). Submission is not posting; no rule-breaking claim, and convergence vs recent-cohort censoring is unresolved.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/deadline-bunching-on-time-invisible}
}
```

Also: Quote the attenuation with the bunching: 2024 held-out cohort +11.42 pp in days 331-365 (40.6% industry vs 29.2% other sponsors; posted by day 365, 25.0% vs 39.9%, -14.88 pp), attenuating to +1.23 pp in the descriptive 2025H1 cohort (157/467 vs 126/389, n=889). Submission is not posting; no rule-breaking claim, and convergence vs recent-cohort censoring is unresolved.

### `ctgov-posted-but-uninterpretable`

Plain text:

> Patil, T. (2026). ClinicalTrials.gov results are posted, but often not interpretable from the registry alone [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-posted-but-uninterpretable/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Carry every denominator: 28.4% (99/349) is phase 3 randomized trials with a multi-group primary outcome posting zero statistical analyses; limitations field empty in 89.6% of the pooled sample (n=1,200); subgroup proxy hits 0.7% (8/1,200), hand-checking to true demographic breakouts in 0.3% of the validation sample (2/600, among proxy hits -- not a census true rate, as the proxy can miss breakouts in outcome titles). Visibility in the public record only, never noncompliance; the limitations field is optional.

BibTeX:

```bibtex
@misc{patil2026_ctgov_posted_but_uninterpretable,
  author       = {Patil, Tanmay},
  title        = {ClinicalTrials.gov results are posted, but often not interpretable from the registry alone [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-posted-but-uninterpretable/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Carry every denominator: 28.4\% (99/349) is phase 3 randomized trials with a multi-group primary outcome posting zero statistical analyses; limitations field empty in 89.6\% of the pooled sample (n=1,200); subgroup proxy hits 0.7\% (8/1,200), hand-checking to true demographic breakouts in 0.3\% of the validation sample (2/600, among proxy hits -- not a census true rate, as the proxy can miss breakouts in outcome titles). Visibility in the public record only, never noncompliance; the limitations field is optional.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-posted-but-uninterpretable}
}
```

Also: Carry every denominator: 28.4% (99/349) is phase 3 randomized trials with a multi-group primary outcome posting zero statistical analyses; limitations field empty in 89.6% of the pooled sample (n=1,200); subgroup proxy hits 0.7% (8/1,200), hand-checking to true demographic breakouts in 0.3% of the validation sample (2/600, among proxy hits -- not a census true rate, as the proxy can miss breakouts in outcome titles). Visibility in the public record only, never noncompliance; the limitations field is optional.

### `ctgov-design-field-census`

Plain text:

> Patil, T. (2026). Three quarters of trials coded both "randomized" and "single group" list two or more arms [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-design-field-census/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Keep census and sample apart: 75.3% of 8,281 'randomized' + 'single group' records listing two or more arms is an exact census; do not cite the sampled about-10.1% / about-12,855 figure as a registry-wide rate -- it is a non-random sample (n=1,000), not a census of all 127,495 single-group records.

BibTeX:

```bibtex
@misc{patil2026_ctgov_design_field_census,
  author       = {Patil, Tanmay},
  title        = {Three quarters of trials coded both "randomized" and "single group" list two or more arms [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-design-field-census/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Keep census and sample apart: 75.3\% of 8,281 'randomized' + 'single group' records listing two or more arms is an exact census; do not cite the sampled about-10.1\% / about-12,855 figure as a registry-wide rate -- it is a non-random sample (n=1,000), not a census of all 127,495 single-group records.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-design-field-census}
}
```

Also: Keep census and sample apart: 75.3% of 8,281 'randomized' + 'single group' records listing two or more arms is an exact census; do not cite the sampled about-10.1% / about-12,855 figure as a registry-wide rate -- it is a non-random sample (n=1,000), not a census of all 127,495 single-group records.

### `pllr-pregnancy-letter-persistence`

Plain text:

> Patil, T. (2026). The retired phrase "Pregnancy Category" still appears in recently revised US prescription labels [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`pllr-pregnancy-letter-persistence/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: openFDA public label/NDC data (FDA). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: The number attaches to the phrase, not to a letter: 492/3,481 = 14.1% is a phrase-based conservative floor counting labels revised in 2024 or later that still carry the words 'Pregnancy Category' in the pregnancy section (2024-or-later numerator, all marketed generic names in the denominator), not a count of labels with a letter the parser could read (13 of the 492 generics had the phrase without a parser-readable letter). Phrase presence alone is not proof of noncompliance. The citation title reproduces the package heading verbatim; this note is part of citing the record.

BibTeX:

```bibtex
@misc{patil2026_pllr_pregnancy_letter_persistence,
  author       = {Patil, Tanmay},
  title        = {The retired phrase "Pregnancy Category" still appears in recently revised US prescription labels [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (pllr-pregnancy-letter-persistence/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: openFDA public label/NDC data (FDA). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: The number attaches to the phrase, not to a letter: 492/3,481 = 14.1\% is a phrase-based conservative floor counting labels revised in 2024 or later that still carry the words 'Pregnancy Category' in the pregnancy section (2024-or-later numerator, all marketed generic names in the denominator), not a count of labels with a letter the parser could read (13 of the 492 generics had the phrase without a parser-readable letter). Phrase presence alone is not proof of noncompliance. The citation title reproduces the package heading verbatim; this note is part of citing the record.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/pllr-pregnancy-letter-persistence}
}
```

Also: The number attaches to the phrase, not to a letter: 492/3,481 = 14.1% is a phrase-based conservative floor counting labels revised in 2024 or later that still carry the words 'Pregnancy Category' in the pregnancy section (2024-or-later numerator, all marketed generic names in the denominator), not a count of labels with a letter the parser could read (13 of the 492 generics had the phrase without a parser-readable letter). Phrase presence alone is not proof of noncompliance. The citation title reproduces the package heading verbatim; this note is part of citing the record.

### `geriatric-label-insufficiency`

Plain text:

> Patil, T. (2026). Geriatric insufficiency statements in FDA labels show no detected improvement [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`geriatric-label-insufficiency/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: FDA Drugs@FDA approvals and Structured Product Labels via openFDA, snapshot December 29, 2026. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Carry the qualifiers: current-label text by approval cohort, December 29, 2026 snapshot; 216/535 = 40.4% say studies did not include enough patients aged 65+; an insufficiency statement is not a safety finding; era difference +4.6 pp, 95% CI -4.2 to +13.4, includes no change (no detected improvement, not proof of no change).

BibTeX:

```bibtex
@misc{patil2026_geriatric_label_insufficiency,
  author       = {Patil, Tanmay},
  title        = {Geriatric insufficiency statements in FDA labels show no detected improvement [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (geriatric-label-insufficiency/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: FDA Drugs@FDA approvals and Structured Product Labels via openFDA, snapshot December 29, 2026. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Carry the qualifiers: current-label text by approval cohort, December 29, 2026 snapshot; 216/535 = 40.4\% say studies did not include enough patients aged 65+; an insufficiency statement is not a safety finding; era difference +4.6 pp, 95\% CI -4.2 to +13.4, includes no change (no detected improvement, not proof of no change).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/geriatric-label-insufficiency}
}
```

Also: Carry the qualifiers: current-label text by approval cohort, December 29, 2026 snapshot; 216/535 = 40.4% say studies did not include enough patients aged 65+; an insufficiency statement is not a safety finding; era difference +4.6 pp, 95% CI -4.2 to +13.4, includes no change (no detected improvement, not proof of no change).

### `glp1-function-gap`

Plain text:

> Patil, T. (2026). Objective strength and physical performance are rarely prespecified in flagship incretin obesity trials, and older enrollment cannot be audited from the registry [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`glp1-function-gap/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Headline denominator is 56, not 50: named grip, chair-stand, walking-speed and strength outcomes prespecified in 0/56 large, long semaglutide/tirzepatide obesity trials, any objective performance test in 5/56; 0/50 after excluding all 6 heart-failure/kidney trials is a post-hoc descriptive subset (headline 0/56), not the headline. In 0/20 with posted results could the share aged 65+ be derived from the registry. Registry prespecification/visibility only -- not proof strength was never measured.

BibTeX:

```bibtex
@misc{patil2026_glp1_function_gap,
  author       = {Patil, Tanmay},
  title        = {Objective strength and physical performance are rarely prespecified in flagship incretin obesity trials, and older enrollment cannot be audited from the registry [Settled, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (glp1-function-gap/), version v0.36.0 (cite the commit you read)},
  note         = {Settled digital research record (not peer-reviewed; Settled is not peer review), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Headline denominator is 56, not 50: named grip, chair-stand, walking-speed and strength outcomes prespecified in 0/56 large, long semaglutide/tirzepatide obesity trials, any objective performance test in 5/56; 0/50 after excluding all 6 heart-failure/kidney trials is a post-hoc descriptive subset (headline 0/56), not the headline. In 0/20 with posted results could the share aged 65+ be derived from the registry. Registry prespecification/visibility only -- not proof strength was never measured.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/glp1-function-gap}
}
```

Also: Headline denominator is 56, not 50: named grip, chair-stand, walking-speed and strength outcomes prespecified in 0/56 large, long semaglutide/tirzepatide obesity trials, any objective performance test in 5/56; 0/50 after excluding all 6 heart-failure/kidney trials is a post-hoc descriptive subset (headline 0/56), not the headline. In 0/20 with posted results could the share aged 65+ be derived from the registry. Registry prespecification/visibility only -- not proof strength was never measured.

### `grip-combined-cutoff`

Plain text:

> Patil, T. (2026). Applying a single-hand grip cutoff to NHANES combined grip strength suppresses low-strength prevalence ~40-fold (NHANES 2011–2014, age ≥60) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`grip-combined-cutoff/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011–2014 public-use data (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote the pair together: age ≥60, 0.14% (SE 0.07) applying EWGSOP2 single-hand low-strength cutoffs (<27 kg men, <16 kg women) to NHANES combined grip strength `MGDCGSZ` (the sum of the best reading from each hand) vs 5.61% (SE 0.57) applying the same cutoffs to the maximum single-hand trial, NHANES 2011–2014, n = 3,020, survey-weighted (ratio ~39× at age ≥60; ~44–45× at ages ≥50/65/70). Variable–cutoff mismatch only: not a sarcopenia prevalence estimate, not a claim about which cutoff is clinically correct, and no health outcomes assessed; dominant-hand-only 7.35% at age ≥60 (max-single-hand headline conservative); first-trial-per-hand max gives 8.70% at age ≥60, mechanism unisolated. Preliminary: independent re-run and claims audit logged 2026-12-30, no promotion logged; the no-prior-correction statement is bounded to searches dated 2026-12-30 and is not a priority claim.

BibTeX:

```bibtex
@misc{patil2026_grip_combined_cutoff,
  author       = {Patil, Tanmay},
  title        = {Applying a single-hand grip cutoff to NHANES combined grip strength suppresses low-strength prevalence ~40-fold (NHANES 2011–2014, age ≥60) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (grip-combined-cutoff/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: NHANES 2011--2014 public-use data (CDC/NCHS). Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote the pair together: age ≥60, 0.14\% (SE 0.07) applying EWGSOP2 single-hand low-strength cutoffs (<27 kg men, <16 kg women) to NHANES combined grip strength `MGDCGSZ` (the sum of the best reading from each hand) vs 5.61\% (SE 0.57) applying the same cutoffs to the maximum single-hand trial, NHANES 2011–2014, n = 3,020, survey-weighted (ratio ~39× at age ≥60; ~44–45× at ages ≥50/65/70). Variable–cutoff mismatch only: not a sarcopenia prevalence estimate, not a claim about which cutoff is clinically correct, and no health outcomes assessed; dominant-hand-only 7.35\% at age ≥60; first-trial-per-hand max gives 8.70\% at age ≥60, mechanism unisolated. Preliminary: independent re-run and claims audit logged 2026-12-30, no promotion logged; the no-prior-correction statement is bounded to searches dated 2026-12-30 and is not a priority claim.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/grip-combined-cutoff}
}
```

Also: Quote the pair together: age ≥60, 0.14% (SE 0.07) applying EWGSOP2 single-hand low-strength cutoffs (<27 kg men, <16 kg women) to NHANES combined grip strength `MGDCGSZ` (the sum of the best reading from each hand) vs 5.61% (SE 0.57) applying the same cutoffs to the maximum single-hand trial, NHANES 2011–2014, n = 3,020, survey-weighted (ratio ~39× at age ≥60; ~44–45× at ages ≥50/65/70). Variable–cutoff mismatch only: not a sarcopenia prevalence estimate, not a claim about which cutoff is clinically correct, and no health outcomes assessed; dominant-hand-only 7.35% at age ≥60 (max-single-hand headline conservative); first-trial-per-hand max gives 8.70% at age ≥60, mechanism unisolated. Preliminary: independent re-run and claims audit logged 2026-12-30, no promotion logged; the no-prior-correction statement is bounded to searches dated 2026-12-30 and is not a priority claim.

### `certain-agreements`

Plain text:

> Patil, T. (2026). Sponsor restrictions on PI publication rights in results-posted trials (2018–2024) are common — and mostly filed as "Other" [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`certain-agreements/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2, snapshot 2026-12-30), attributed to ClinicalTrials.gov and not relicensed. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote the pair together: among interventional ClinicalTrials.gov records with results first posted 2018–2024 with at least one PI who was not a sponsor employee, 13,711/25,880 (53.0%) reported a sponsor agreement restricting PI discussion/publication, and 9,231/13,711 (67.3%) of those restrictions were classified only as "OTHER" (snapshot 2026-12-30; all-employee-PI records excluded; restriction type missing 13.2% of restrictions). Restrictive share by lead-sponsor class: INDUSTRY 79.7%, NETWORK 60.5%, NIH 52.8%, OTHER (heterogeneous) 7.4%, FED 2.8%. Do not quote this as suppression, censorship, or proof any publication was delayed: bounded LTE60/GT60 are 19.5% of restrictions, registry summary is not contract text, and denominator is results-posters only. OTHER free-text shares are keyword mentions, not hand-coded truth. No priority claim: 2009 poster, Stretton et al. 2016, and Chen, Wang & Zhang 2026 precede it; no all-sponsor-class 2018–2024 OTHER-share census found in searches 2026-12-30 — search-bounded, not firstness. Preliminary: independent re-run exact, hand-coding validation and claims/novelty audit done at publish; human second coder/external review owed before Settled.

BibTeX:

```bibtex
@misc{patil2026_certain_agreements,
  author       = {Patil, Tanmay},
  title        = {Sponsor restrictions on PI publication rights in results-posted trials (2018–2024) are common — and mostly filed as "Other" [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (certain-agreements/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record (not peer-reviewed), December 30, 2026. Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Source data: ClinicalTrials.gov public registry data (API v2, snapshot 2026-12-30), attributed to ClinicalTrials.gov and not relicensed. Licenses: code MIT; written notes, figures, and derived aggregate results/data CC BY 4.0; third-party source data are not relicensed and remain under their providers' terms. Also: Quote the pair together: among interventional ClinicalTrials.gov records with results first posted 2018–2024 with at least one PI who was not a sponsor employee, 13,711/25,880 (53.0\%) reported a sponsor agreement restricting PI discussion/publication, and 9,231/13,711 (67.3\%) of those restrictions were classified only as "OTHER" (snapshot 2026-12-30; all-employee-PI records excluded; restriction type missing 13.2% of restrictions). Restrictive share by lead-sponsor class: INDUSTRY 79.7\%, NETWORK 60.5\%, NIH 52.8\%, OTHER (heterogeneous) 7.4\%, FED 2.8\%. Do not quote this as suppression, censorship, or proof any publication was delayed: bounded LTE60/GT60 are 19.5% of restrictions, registry summary is not contract text, and denominator is results-posters only. OTHER free-text shares are keyword mentions, not hand-coded truth. No priority claim: 2009 poster, Stretton et al. 2016, and Chen, Wang & Zhang 2026 precede it; no all-sponsor-class 2018–2024 OTHER-share census found in searches 2026-12-30 — search-bounded, not firstness. Preliminary: independent re-run exact, hand-coding validation and claims/novelty audit done at publish; human second coder/external review owed before Settled.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/certain-agreements}
}
```

Also: Quote the pair together: among interventional ClinicalTrials.gov records with results first posted 2018–2024 with at least one PI who was not a sponsor employee, 13,711/25,880 (53.0%) reported a sponsor agreement restricting PI discussion/publication, and 9,231/13,711 (67.3%) of those restrictions were classified only as "OTHER" (snapshot 2026-12-30; all-employee-PI records excluded; restriction type missing 13.2% of restrictions). Restrictive share by lead-sponsor class: INDUSTRY 79.7%, NETWORK 60.5%, NIH 52.8%, OTHER (heterogeneous) 7.4%, FED 2.8%. Do not quote this as suppression, censorship, or proof any publication was delayed: bounded LTE60/GT60 are 19.5% of restrictions, registry summary is not contract text, and denominator is results-posters only. OTHER free-text shares are keyword mentions, not hand-coded truth. No priority claim: 2009 poster, Stretton et al. 2016, and Chen, Wang & Zhang 2026 precede it; no all-sponsor-class 2018–2024 OTHER-share census found in searches 2026-12-30 — search-bounded, not firstness. Preliminary: independent re-run exact, hand-coding validation and claims/novelty audit done at publish; human second coder/external review owed before Settled.

### curcumin-meta-unit-audit — Preliminary

> Patil T. A published curcumin–depression meta-analysis pool counts some patients several times: a unit-of-analysis audit of Musazadeh et al. 2026. Preliminary research record (not peer-reviewed; AI-assisted), December 30, 2026. https://github.com/TanmayPatil-1/biology-research-records/tree/main/curcumin-meta-unit-audit

```bibtex
@misc{patil2026_curcumin_meta_unit_audit,
  author = {Patil, Tanmay},
  title = {A published curcumin--depression meta-analysis pool counts some patients several times: a unit-of-analysis audit of Musazadeh et al. 2026},
  year = {2026},
  note = {Preliminary research record, not peer-reviewed, AI-assisted},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/curcumin-meta-unit-audit}
}
```


### youth-acr-confirmation

Patil, T. (2026). Single random-spot albuminuria in youth rarely confirms on a morning second void (NHANES 2009-2010) [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records/tree/main/youth-acr-confirmation (no DOI assigned).


### urine-creatinine-correction-uptake

Patil, T. (2026). Few sampled NHANES albuminuria papers state the 2007 urine-creatinine correction; skipping it changes 2005-06 estimates [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records/tree/main/urine-creatinine-correction-uptake (no DOI assigned).


### nhanes-weight-identifiability

Patil, T. (2026). In most sampled NHANES subsample-domain papers, readers cannot tell which survey weight was used [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records/tree/main/nhanes-weight-identifiability (no DOI assigned).

### `namcs-visit-time` — Preliminary

> Patil, T. (2026). NAMCS 2019 visit time mixes two measurement regimes: heaped reports and smoothed imputations [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`namcs-visit-time/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Reported n=5,487 vs imputed n=2,646, PATWT-weighted, 117 zero-time visits excluded; measurement audit, not true visit length.

```bibtex
@misc{patil2026_namcs_visit_time,
  author = {Patil, Tanmay},
  title = {NAMCS 2019 visit time mixes two measurement regimes: heaped reports and smoothed imputations [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (namcs-visit-time/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Reported n=5,487 vs imputed n=2,646, PATWT-weighted, 117 zero-time visits excluded; measurement audit, not true visit length.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/namcs-visit-time}
}
```

> Patil, T. (2026). Preliminary: ECG strings are absent from six sections in 859 of 2,474 US label documents whose warnings mention torsade/torsades [Preliminary, not peer-reviewed; AI-assisted] (`qt-torsade-monitoring-language/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Quote with qualifiers: documents, not drugs; string absence, not proof monitoring is required.


### `ckd-screening-frontier`

> Patil, T. (2026). CKD screening eligibility frontier [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ckd-screening-frontier/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Source data: NHANES 2011-Aug 2023 public-use files (CDC/NCHS). Also: single-visit eGFR/UACR is not confirmed CKD; quote diagnosed-only capture (84.5%) with exam-rule capture (88.7%); 165 flags per extra case pooled, never the unstable 458; E3 is lab-criteria-like, not SGLT2 eligibility; no screening recommendation.

Also: cite NHANES/CDC-NCHS and prior underdetection work (Chu 2023; Tio et al. JASN 2024); no priority claim.

### `smartwatch-ecg` — Preliminary

> Patil, T. (2026). Garmin Venu 3 ECG inconclusive rate rises after exercise in 32 healthy young adults [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`smartwatch-ecg/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: 32 healthy volunteers, 647 windows; yield only, no AFib accuracy or recovery-time claim.

```bibtex
@misc{patil2026_smartwatch_ecg,
  author = {Patil, Tanmay},
  title = {Garmin Venu 3 ECG inconclusive rate rises after exercise in 32 healthy young adults [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (smartwatch-ecg/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: 32 healthy volunteers, 647 windows; yield only, no AFib accuracy or recovery-time claim.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/smartwatch-ecg}
}
```

### cotinine-pool-composition

Patil, T. (2026). cotinine-pool-composition [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (`cotinine-pool-composition/`), version and commit as read. No DOI assigned. Current cigarette smokers fell from 75.5% to 57.1% of the cotinine ≥10 ng/mL pool while nonsmokers rose 20.2% → 42.4% (unclassified 4.3% → 0.5%); source of most nonsmoker membership not identified. SMDANY derivation changed 2021–23 despite stale codebook text.

### `tianeptine-faers` — Preliminary

> Patil, T. (2026). Few US tianeptine reports in FAERS under a generic-name suspect query, with CAERS routing shown alongside [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`tianeptine-faers/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Snapshot 2026-10-28; 2021 batch 26/54 flagged; no capture ratio, not incidence/causality.

```bibtex
@misc{patil2026_tianeptine_faers,
  author = {Patil, Tanmay},
  title = {Few US tianeptine reports in FAERS under a generic-name suspect query, with CAERS routing shown alongside [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (tianeptine-faers/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Snapshot 2026-10-28; 2021 batch 26/54 flagged; no capture ratio, not incidence/causality.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/tianeptine-faers}
}
```

### proxy-self-general-health

Patil, T. (2026). Who answers changes the answer: proxy vs self general-health discordance at ages 12–15 in NHANES 2001–2018 [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records/tree/main/proxy-self-general-health (no DOI assigned). Also: excess over self/self control is an age-group contrast, not randomised; cite Johnson & Wang 2008.

### ige-panel-size-cliff

Patil, T. (2026). "Sensitized to at least one allergen" depends on how many allergens were tested: the age-6 IgE panel-size effect in NHANES 2005–2006 [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records/tree/main/ige-panel-size-cliff (no DOI assigned). Also: pooled inflation is the claim; boundary discontinuity neither established nor ruled out; cite Salo et al. 2014.


### `nonsystematic-ae` — Preliminary

> Patil, T. (2026). A quarter of typed ClinicalTrials.gov interventional trials with results posted 2018–2024 label every typed AE row non-systematic [Preliminary, not peer-reviewed; AI-assisted] (`nonsystematic-ae/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Quote with denominator: 24.3% of typed trials (6,533/26,897), 17.7% of all 36,847; sponsor-reported labels; descriptive contrast only, no undercount magnitude; hand-validation corrected share near 21.9%.

```bibtex
@misc{patil2026_nonsystematic_ae,
  author = {Patil, Tanmay},
  title = {A quarter of typed ClinicalTrials.gov interventional trials with results posted 2018--2024 label every typed AE row non-systematic [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (nonsystematic-ae/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. 24.3 percent of typed trials; descriptive only, no undercount magnitude.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/nonsystematic-ae}
}
```

### `pfas-nasem-tiers` — Preliminary

> Patil, T. (2026). The high-PFAS tier shrank about 3.5-fold in one NHANES cycle: NASEM summed-PFAS tiers in US adults, 2017–2018 vs 2021–2023 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`pfas-nasem-tiers/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. NASEM summed-PFAS tiers, adults ≥20: ≥20 ng/mL 9.3%→2.6%, <2 2.1%→9.2%, middle ~88% both cycles; median 8.67→5.57 ng/mL. Fill-dependent low tier; no causal claim.

### `rdw-cutoff-transport` — Preliminary

> Patil, T. (2026). A published RDW cutoff does not transport: RDW >12.7% for early kidney injury in NHANES, origin vs modern cycles [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`rdw-cutoff-transport/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Claimed RDW>12.7% AUC 0.86 fails: origin AUC 0.633 sens 56.4% spec 64.7%; modern AUC 0.600 sens 91.8% spec 12.8% flagged 87.8%.

### `ada-2027-sglt2-at-risk` — Preliminary

> Patil, T. (2026). ADA 2027 "at risk for ASCVD" — how the SGLT2 denominator moves across readings [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ada-2027-sglt2-at-risk/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: ADA 2027 Rec. 11.5 "at risk for ASCVD" has no operational threshold; ADA-anchored readings capture 47.0% (ADA/EASD age ≥55 + ≥2 risk factors) vs 78.6% ("multiple risk factors", any age; 64.6–90.8% by factor list) of the no-CKD, no-established-ASCVD denominator (NHANES 2017–Mar 2020, n=512, 10.67M complete-case; replicated 2021–2023). Implementation ambiguity only; most of the larger group was already Rec. 10.42-recommended; no benefit/overtreatment claim.

```bibtex
@misc{patil2026_ada_2027_sglt2_at_risk,
  author       = {Patil, Tanmay},
  title        = {ADA 2027 "at risk for ASCVD" — how the SGLT2 denominator moves across readings [Preliminary, not peer-reviewed; AI-assisted]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ada-2027-sglt2-at-risk/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Also: ADA 2027 Rec. 11.5 "at risk for ASCVD" has no operational threshold; ADA-anchored readings capture 47.0% (ADA/EASD age ≥55 + ≥2 risk factors) vs 78.6% ("multiple risk factors", any age; 64.6–90.8% by factor list) of the no-CKD, no-established-ASCVD denominator (NHANES 2017–Mar 2020, n=512, 10.67M complete-case; replicated 2021–2023). Implementation ambiguity only; most of the larger group was already Rec. 10.42-recommended; no benefit/overtreatment claim.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ada-2027-sglt2-at-risk}
}
```

### `ipd-unresolved` — Preliminary

> Patil, T. (2026). After completion and posted results, many trials still have no resolved IPD-sharing statement on record [Preliminary, not peer-reviewed; AI-assisted] (`ipd-unresolved/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Quote ABSENT 5,711/26,506 (21.5%) and UNDECIDED 1,219/26,506 (4.6%) separately; YES all-3 57.9% with 75.9% all-3-or-URL sensitivity; not non-compliance, refusal, or actual sharing.

```bibtex
@misc{patil2026_ipd_unresolved,
  author = {Patil, Tanmay},
  title = {After completion and posted results, many trials still have no resolved IPD-sharing statement on record [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ipd-unresolved/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Quote ABSENT 5,711/26,506 (21.5 percent) and UNDECIDED 1,219/26,506 (4.6 percent) separately; YES all-3 57.9 percent with 75.9 percent all-3-or-URL sensitivity; not non-compliance, refusal, or actual sharing.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ipd-unresolved}
}
```

### `dmc-field-validity` — Preliminary

> Patil, T. (2026). The ClinicalTrials.gov DMC field encodes sponsor-account conventions and selective non-entry [Preliminary, not peer-reviewed; AI-assisted] (`dmc-field-validity/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Quote Yes/No/Missing separately: NCI-lead Phase 3 No 71/74 (95.9%) vs other-NIH 0/29 (10/39 missing); DMC missing 16.0% vs design ≤0.23%; audited documented DSMBs ≥15/95 residual No, ≥20/60 missing. Not DSMB absence in care or non-compliance.

```bibtex
@misc{patil2026_dmc_field_validity,
  author = {Patil, Tanmay},
  title = {The ClinicalTrials.gov DMC field encodes sponsor-account conventions and selective non-entry [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (dmc-field-validity/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Quote Yes/No/Missing separately: NCI-lead Phase 3 No 71/74 (95.9 percent) vs other-NIH 0/29 (10/39 missing); DMC missing 16.0 percent vs design ≤0.23 percent; audited documented DSMBs ≥15/95 residual No, ≥20/60 missing. Not DSMB absence in care or non-compliance.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/dmc-field-validity}
}
```

### `boxed-warning-discordance-decomposition` — Preliminary

> Patil, T. (2026). Boxed-warning discordance in US labels mostly decomposes into artifacts — with a small real residue [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`boxed-warning-discordance-decomposition/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Source data: FDA label/NDC documents via openFDA (snapshot 2026-12-29), not relicensed. Also: quote the decomposition, never raw 121/758 alone; 8 real units of 68 hand-validated, format-era definition attached (format-blind ≈34); label documents and units, not drugs; discordance is not proof of noncompliance, fraud, or misconduct; inconsistency itself is prior art (Duke et al. 2013; Cheng et al. 2013 poster / 2014) — no priority claim.

```bibtex
@misc{patil2026_boxed_warning_discordance_decomposition,
  author = {Patil, Tanmay},
  title = {Boxed-warning discordance in US labels mostly decomposes into artifacts — with a small real residue [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (boxed-warning-discordance-decomposition/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. 121/758 raw field discordance decomposes to 8 real of 68 hand-validated; documents/units not drugs; not proof of noncompliance.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/boxed-warning-discordance-decomposition}
}
```

### `total-arsenic-reflex-speciation` — Preliminary

> Patil, T. (2026). At the ≥10 µg/L speciation reflex, 97.7% end toxic <35 µg/L; even at total ≥35, 91.7% do (NHANES adults, no seafood abstinence) [Preliminary, not peer-reviewed; AI-assisted] (`total-arsenic-reflex-speciation/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). NHANES adults n=4,765: reflex ≥10 triggers 31.34%, 97.7% toxic <35; total ≥35 n=508, 91.7% toxic <35 but 23.4% ≥20. No abstinence; analytic stratum not lab flag.

### `stic-breakpoint-tables-retained` — Preliminary

> Patil, T. (2026). Old zone-diameter susceptibility-methods text persists in 179 systemic antimicrobial labels eight years after FDA's 2018 STIC-removal deadline [Preliminary, not peer-reviewed; AI-assisted] (`stic-breakpoint-tables-retained/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). 179/2,664 (6.7%) marker-defined labels retain zone-diameter text; any-field sensitivity 184/2,810=6.5%. Not population noncompliance.

### `chapman-shaoxing-qtc-bazett-provenance` — Preliminary

> Patil, T. (2026). Chapman–Shaoxing shipped QTc matches undisclosed Bazett correction — 21.7% of adults labelled prolonged vs 8.7% by Fridericia [Preliminary, not peer-reviewed; AI-assisted] (`chapman-shaoxing-qtc-bazett-provenance/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Bazett within 2ms 100%; adults prolonged 21.7% vs 8.7% Fridericia, restricted 12.7% vs 6.0%. Cohort prevalence not generalisable.

### `whtr-vs-waist-measure-choice` — Preliminary

Plain text:

> Patil, T. (2026). ADA Obesity 2026 sanctioned two non-equivalent alternatives: waist-to-height vs waist circumference would classify 58% of deciding-band men and 15% of deciding-band women differently [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`whtr-vs-waist-measure-choice/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Band WHtR+ 94.2% vs waist+ 55.5%; flip shares hypothetical single-measure implementation; intermediate metabolic burden, no equivalence claim.

```bibtex
@misc{patil2026_whtr_vs_waist_measure_choice,
  author = {Patil, Tanmay},
  title = {ADA Obesity 2026 sanctioned two non-equivalent alternatives: waist-to-height vs waist circumference would classify 58% of deciding-band men and 15% of deciding-band women differently [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (whtr-vs-waist-measure-choice/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Band WHtR+ 94.2% vs waist+ 55.5%; flip shares hypothetical single-measure implementation; intermediate metabolic burden, no equivalence claim.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/whtr-vs-waist-measure-choice}
}
```

### `ckm-gates` — Preliminary

Plain text:

> Patil, T. (2026). CKM gates: at the guideline NT-proBNP criterion the PREVENT-HF gate sorts like a flag-matched age rule; at higher cutoffs it does not [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`ckm-gates/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Both-halves threshold table, corrected cohort, ADA-2027 narrowing with diagnosed count; biomarker sorting is not incident-HF validation.

```bibtex
@misc{patil2026_ckm_gates,
  author = {Patil, Tanmay},
  title = {CKM gates: at the guideline NT-proBNP criterion the PREVENT-HF gate sorts like a flag-matched age rule; at higher cutoffs it does not [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ckm-gates/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Both-halves threshold table, corrected cohort, ADA-2027 narrowing with diagnosed count; biomarker sorting is not incident-HF validation.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ckm-gates}
}
```

### `beers-2019-2023-reclassification` — Preliminary

> Patil, T. (2026). Beers Criteria 2019 to 2023 reclassification: strictest delta zero, initiation-aware 2.54-2.79pp, naive 3.80pp (MEPS 2021-2023) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`beers-2019-2023-reclassification/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Definition ladder inseparable: 0.00pp unconditional; 2.54-2.79pp initiation-aware; 3.80pp naive (glipizide 1.79/warfarin 1.00/rivaroxaban 1.01). Not a prescribing-quality finding.

```bibtex
@misc{patil2026_beers_2019_2023_reclassification,
  author = {Patil, Tanmay},
  title = {Beers Criteria 2019 to 2023 reclassification: strictest delta zero, initiation-aware 2.54-2.79pp, naive 3.80pp (MEPS 2021-2023) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (beers-2019-2023-reclassification/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Definition ladder inseparable: 0.00pp unconditional; 2.54-2.79pp initiation-aware; 3.80pp naive (glipizide 1.79/warfarin 1.00/rivaroxaban 1.01). Not a prescribing-quality finding.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/beers-2019-2023-reclassification}
}
```


### `ra-dmard-concordance` — Preliminary

Plain text:

> Patil, T. (2026). Self-reported rheumatoid arthritis in NHANES is a 4% label with a 0.4% DMARD-concordant core (1999–2018) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`ra-dmard-concordance/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. RA label 4.13%, DMARD concordance 10.31% vs OA 1.12%, concordant core 0.43%; concordant ≠ confirmed, non-use ≠ false RA; 2011 code-flip trap quantified.

```bibtex
@misc{patil2026_ra_dmard_concordance,
  author = {Patil, Tanmay},
  title = {Self-reported rheumatoid arthritis in NHANES is a 4% label with a 0.4% DMARD-concordant core (1999–2018) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ra-dmard-concordance/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. RA label 4.13%, DMARD concordance 10.31% vs OA 1.12%, concordant core 0.43%; concordant ≠ confirmed, non-use ≠ false RA; 2011 code-flip trap quantified.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ra-dmard-concordance}
}
```


### `pir-missingness-drift` — Preliminary

Plain text:

> Patil, T. (2026). NHANES PIR missingness: 12.4% (1999–00) → 3.9% trough (2005–06) → 17.9% (2021–23), the series high [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`pir-missingness-drift/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. PIR missing 12.40%→3.93% trough→17.87% (MEC 13.78%), selected; IPW modest MAR-conditional, worst-case gradient bounds 41.1pp not sign-identified; public decomposition lost in P_DEMO/DEMO_L.

```bibtex
@misc{patil2026_pir_missingness_drift,
  author = {Patil, Tanmay},
  title = {NHANES PIR missingness: 12.4% (1999–00) → 3.9% trough (2005–06) → 17.9% (2021–23), the series high [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (pir-missingness-drift/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. PIR missing 12.40%→3.93% trough→17.87% (MEC 13.78%), selected; IPW modest MAR-conditional, worst-case gradient bounds 41.1pp not sign-identified; public decomposition lost in P_DEMO/DEMO_L.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/pir-missingness-drift}
}
```

        ### `sex-steroid-label-instability` — Preliminary

        > Patil, T. (2026). Sex-steroid labels in NHANES change without biology changing [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`sex-steroid-label-instability/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Non-pregnant denominators; FAI vs both baselines; LLOD change disclosed; session diurnal+fasting inseparable.

        ```bibtex
        @misc{patil2026_sex_steroid_label_instability,
          author = {Patil, Tanmay},
          title = {Sex-steroid labels in NHANES change without biology changing [Preliminary, not peer-reviewed; AI-assisted]},
          year = {2026},
          howpublished = {Biology Research Records, GitHub repository (sex-steroid-label-instability/), version v0.36.0 (cite the commit you read)},
          note = {Preliminary digital research record, not peer-reviewed. Also: Non-pregnant denominators; FAI vs both baselines; LLOD change disclosed; session diurnal+fasting inseparable.},
          url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/sex-steroid-label-instability}
        }
        ```

### `brugada-label-revision` — Preliminary

> Patil, T. (2026). Brugada-HUCA label revision: 86/287 (30.0%) v1 controls are v2 cases, on recordings verified byte-identical across versions [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`brugada-label-revision/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Source data: Brugada-HUCA, PhysioNet v1.0.0 (DOI 10.13026/0m2w-dy83) and v2.0.0 (DOI 10.13026/9gvk-m592), not relicensed. Also: Quote 86/287 with record unit (363 records, 359 unique waveforms; deduplicated 85/284) and byte-identical verification; revision is not misdiagnosis, v2 is not asserted ground truth, depositors announced the revision — joined quantification only, no priority claim.

```bibtex
@misc{patil2026_brugada_label_revision,
  author = {Patil, Tanmay},
  title = {Brugada-HUCA label revision: 86/287 (30.0%) v1 controls are v2 cases, on recordings verified byte-identical across versions [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (brugada-label-revision/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Quote 86/287 with record unit (363 records, 359 unique waveforms; deduplicated 85/284) and byte-identical verification; revision is not misdiagnosis, v2 is not asserted ground truth, depositors announced the revision — joined quantification only, no priority claim.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/brugada-label-revision}
}
```

### `nhsn-reporting-regimes` — Preliminary

> Patil, T. (2026). NHSN per-100,000 admission rates are not comparable across the 2024 reporting regimes: quantifying a CDC-flagged caveat [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`nhsn-reporting-regimes/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Source data: CDC NHSN Hospital Respiratory Data via Socrata ua7e-t2fy and vdzy-6i9v, not relicensed. Also: Quote with windows and scenario language: voluntary median reporting 34.3%, uplift +191.6% is a sensitivity scenario not a corrected rate; Nov boundary ×3.1 is 4-week medians (×2.5 dropping transition week); CDC flagged the caveat — not discovery or CDC error.

```bibtex
@misc{patil2026_nhsn_reporting_regimes,
  author = {Patil, Tanmay},
  title = {NHSN per-100,000 admission rates are not comparable across the 2024 reporting regimes: quantifying a CDC-flagged caveat [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (nhsn-reporting-regimes/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Quote with windows and scenario language: voluntary median reporting 34.3%, uplift +191.6% is a sensitivity scenario not a corrected rate; Nov boundary ×3.1 is 4-week medians (×2.5 dropping transition week); CDC flagged the caveat — not discovery or CDC error.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/nhsn-reporting-regimes}
}
```

        ### `fibroscan-wand-mix` — Preliminary

        > Patil, T. (2026). FibroScan wand mix in NHANES: CAP runs higher with the XL wand; LSM labels cross by threshold [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`fibroscan-wand-mix/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Overlap band only; pooled log-LSM -0.057 borderline; 274 provenance and sex heterogeneity shown.

        ```bibtex
        @misc{patil2026_fibroscan_wand_mix,
          author = {Patil, Tanmay},
          title = {FibroScan wand mix in NHANES: CAP runs higher with the XL wand; LSM labels cross by threshold [Preliminary, not peer-reviewed; AI-assisted]},
          year = {2026},
          howpublished = {Biology Research Records, GitHub repository (fibroscan-wand-mix/), version v0.36.0 (cite the commit you read)},
          note = {Preliminary digital research record, not peer-reviewed. Also: Overlap band only; pooled log-LSM -0.057 borderline; 274 provenance and sex heterogeneity shown.},
          url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/fibroscan-wand-mix}
        }
        ```
        
### `aldosteronism-screening-discordance` — Preliminary

Plain text:

> Patil, T. (2026). Primary aldosteronism screening discordance is a bounded range: 13-51% of diagnosed hypertensives fall between Endocrine Society 2025 screen-all and AHA/ACC 2025 targeted gates depending on the stage-2 reading (NHANES 2017-Mar 2020) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`aldosteronism-screening-discordance/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Diagnosed-only range 13.3% [10.4-16.1] to 51.1% [48.6-53.5] after OSA symptom proxy; 71.6% outside Class 1 alone; upper bounds (adrenal/family-history unobservable); gate flag is not a screening recommendation.

```bibtex
@misc{patil2026_aldosteronism_screening_discordance,
  author = {Patil, Tanmay},
  title = {Primary aldosteronism screening discordance is a bounded range: 13-51% of diagnosed hypertensives fall between Endocrine Society 2025 screen-all and AHA/ACC 2025 targeted gates depending on the stage-2 reading (NHANES 2017-Mar 2020) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (aldosteronism-screening-discordance/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Diagnosed-only range 13.3% [10.4-16.1] to 51.1% [48.6-53.5] after OSA symptom proxy; 71.6% outside Class 1 alone; upper bounds (adrenal/family-history unobservable); gate flag is not a screening recommendation.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/aldosteronism-screening-discordance}
}
```

### `lung-screening-heaping` — Preliminary

Plain text:

> Patil, T. (2026). Lung-screening heaping: smoking reports heap exactly on the USPSTF cliffs - 20 cigarettes/day and quit 15 years ago (NHANES 2013-18 and BRFSS 2022) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`lung-screening-heaping/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Exactly 20/day 28.0% NHANES 2013-18 / 29.8% BRFSS vs ~0% neighbours; exact-15 quitters 5.8% of eligible; fragile band 18.8%/21.9%/17.3% pooled (bar failure disclosed); flips are perturbation sensitivity; ACS count already published.

```bibtex
@misc{patil2026_lung_screening_heaping,
  author = {Patil, Tanmay},
  title = {Lung-screening heaping: smoking reports heap exactly on the USPSTF cliffs - 20 cigarettes/day and quit 15 years ago (NHANES 2013-18 and BRFSS 2022) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (lung-screening-heaping/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Exactly 20/day 28.0% NHANES 2013-18 / 29.8% BRFSS vs ~0% neighbours; exact-15 quitters 5.8% of eligible; fragile band 18.8%/21.9%/17.3% pooled (bar failure disclosed); flips are perturbation sensitivity; ACS count already published.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/lung-screening-heaping}
}
```

### `mandated-excipient-warnings` — Preliminary

> Patil, T. (2026). Mandated excipient warnings in original-packager US prescription label documents — tartrazine vs sulfite, with a phenylalanine contrast [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`mandated-excipient-warnings/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Source data: FDA label documents via openFDA (snapshot 2026-12-29), not relicensed. Also: label documents, not drugs; SPL absence is not proof of regulatory error (approved-PI/carton caveats); tartrazine denominator composition-captured original-packager only; sulfite kits separate stratum; phenylalanine is a placement contrast, not a headline; no priority claim.

```bibtex
@misc{patil2026_mandated_excipient_warnings,
  author = {Patil, Tanmay},
  title = {Mandated excipient warnings in original-packager US prescription label documents — tartrazine vs sulfite, with a phenylalanine contrast [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (mandated-excipient-warnings/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Tartrazine SPL-genuine absence 17/110 (15.5%); sulfite route-present 6/245 (2.4%); phenylalanine absent anywhere 2/171 (1.2%). Documents not drugs; not proof of regulatory error.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/mandated-excipient-warnings}
}
```

### `supplement-assigned-labels` — Preliminary

Plain text:

> Patil, T. (2026). About 1 in 6 supplement reports in NHANES 2021-23 rests on a reasonable, default, or no-match label: 16.9% of supplement reports, 31.2% of supplement users [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`supplement-assigned-labels/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Supplement-only denominator; reasonable/default 28.9% of users, no-match 4.1%; nutrient shares and UL dependence with qualifiers; report share replicates NCHS whitepaper.

```bibtex
@misc{patil2026_supplement_assigned_labels,
  author = {Patil, Tanmay},
  title = {About 1 in 6 supplement reports in NHANES 2021-23 rests on a reasonable, default, or no-match label: 16.9% of supplement reports, 31.2% of supplement users [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (supplement-assigned-labels/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Supplement-only denominator; reasonable/default 28.9% of users, no-match 4.1%; nutrient shares and UL dependence with qualifiers; report share replicates NCHS whitepaper.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/supplement-assigned-labels}
}
```

### `bariatric-payer-discordance` — Preliminary

Plain text:

> Patil, T. (2026). Bariatric surgery guideline-vs-payer-template discordance by payer among insured US adults, NHANES 2021-23 (Preliminary): 33.3M insured adults met ASMBS 2022 criteria but not their payer-template rule - 20.6M in the ASMBS recommend tier and 12.6M in the consider tier, medium comorbidity definition; discordant-with-template is not a denial and not a recommendation for surgery [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`bariatric-payer-discordance/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record, not peer-reviewed. Insured known-payer discordant 33.26M [28.98-37.55] = recommend 20.64M + consider 12.63M (medium definition); Medicare 12.15M/58.2% vs template-eligible 8.73M, only one of three large payers where discordant exceeds template-eligible; uninsured/unknown separate; tier flip, plan-mix bounds; plain expansion scooped (STEPS 2026); discordant is not denial/demand/recommendation.

```bibtex
@misc{patil2026_bariatric_payer_discordance,
  author = {Patil, Tanmay},
  title = {Bariatric surgery guideline-vs-payer-template discordance by payer among insured US adults, NHANES 2021-23 (Preliminary): 33.3M insured adults met ASMBS 2022 criteria but not their payer-template rule - 20.6M in the ASMBS recommend tier and 12.6M in the consider tier, medium comorbidity definition; discordant-with-template is not a denial and not a recommendation for surgery [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (bariatric-payer-discordance/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Insured known-payer discordant 33.26M [28.98-37.55] = recommend 20.64M + consider 12.63M (medium definition); Medicare 12.15M/58.2% vs template-eligible 8.73M, only one of three large payers where discordant exceeds template-eligible; uninsured/unknown separate; tier flip, plan-mix bounds; plain expansion scooped (STEPS 2026); discordant is not denial/demand/recommendation.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/bariatric-payer-discordance}
}
```

### `hrsa-presence-capacity` — Preliminary

Plain text:

> Patil, T. (2026). Presence is not capacity: only 56.5% of 18,491 listed HRSA health-center sites are permanent, freestanding, and open at least 40 hours a week [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`hrsa-presence-capacity/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Full-tier definition used for both site share and 135 thin CHR counties; UDS 2024 volume disclosed with UDS 2025 now public; no disparity claim.

```bibtex
@misc{patil2026_hrsa_presence_capacity,
  author = {Patil, Tanmay},
  title = {Presence is not capacity: only 56.5% of 18,491 listed HRSA health-center sites are permanent, freestanding, and open at least 40 hours a week [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (hrsa-presence-capacity/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Full-tier definition used for both site share and 135 thin CHR counties; UDS 2024 volume disclosed with UDS 2025 now public; no disparity claim.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/hrsa-presence-capacity}
}
```


### `isp-ecg-renumbering` — Preliminary

Plain text:

> Patil, T. (2026). ISP ECG delineation dataset: record renumbering between Zenodo v1 and v2, undocumented in the version descriptions [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`isp-ecg-renumbering/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. 432/475 (90.9%) renumbered under same split+file_name, 475/475 exact v1 match; undocumented in version descriptions, latest-version currency unresolved; CC BY-ND aggregates only.

```bibtex
@misc{patil2026_isp_ecg_renumbering,
  author = {Patil, Tanmay},
  title = {ISP ECG delineation dataset: record renumbering between Zenodo v1 and v2, undocumented in the version descriptions [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (isp-ecg-renumbering/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. 432/475 (90.9%) renumbered under same split+file_name, 475/475 exact v1 match; undocumented in version descriptions, latest-version currency unresolved; CC BY-ND aggregates only.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/isp-ecg-renumbering}
}
```


### `birthing-friendly-descriptive` — Preliminary

Plain text:

> Patil, T. (2026). CMS Birthing-Friendly designation in CY2025: a near-universal attestation that does not sort hospitals out of the Bottom Performer quartile (descriptive audit) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`birthing-friendly-descriptive/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. 97.7% Yes (2,242/53); designated Bottom share 26.3% vs 25.3% base; descriptive only, no safety claim either direction; Bonheur 2025 credited.

```bibtex
@misc{patil2026_birthing_friendly_descriptive,
  author = {Patil, Tanmay},
  title = {CMS Birthing-Friendly designation in CY2025: a near-universal attestation that does not sort hospitals out of the Bottom Performer quartile (descriptive audit) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (birthing-friendly-descriptive/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. 97.7% Yes (2,242/53); designated Bottom share 26.3% vs 25.3% base; descriptive only, no safety claim either direction; Bonheur 2025 credited.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/birthing-friendly-descriptive}
}
```

### `hev-igm-audit` — Preliminary

> Patil, T. (2026). Hepatitis E IgM in NHANES is not trend-comparable: 2021-2023 figure is a reflex-assumed floor [Preliminary, not peer-reviewed; AI-assisted] (`hev-igm-audit/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0. Also: Aggregates only; independent rerun exact; Zhao 2026 trend crosses break.

### `cms-star-label-transport` — Preliminary

> Patil, T. (2026). CMS star labels October 2026: dialysis carryover census and opposite era drift by program [Preliminary, not peer-reviewed; AI-assisted] (`cms-star-label-transport/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0. Also: 33/33 rerun checks exact; prior Dec 2026 reporting credited.

### `benchmark-prior` — Preliminary

> Patil, T. (2026). Always answering C scores 37.7% on Gu et al. deposited JAMA subset; NEJM balanced; no deposit file identifiable as model output [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`benchmark-prior/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Aggregate counts only; field C range corrected 25.4-47.9% in n>=47 strata.

### `long-covid-harmonization` — Preliminary

> Patil, T. (2026). BRFSS and NHIS current long COVID differ by ratio 1.8-2.0 by denominator; do not average [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`long-covid-harmonization/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Aggregates only, raw microdata excluded; format-vs-mode confounded.

### `rural-gap` — Preliminary

> Patil, T. (2026). Both groups worse in rural counties, Black-White ratio smaller there: leveling-down replication [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`rural-gap/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: n=1,433 YPLL counties, 45.8% counties report Black YPLL covering 97.7% Black pop.

### `gwas-ancestry-multiplicity` — Preliminary

> Patil, T. (2026). GWAS ancestry multiplicity update audit: 91.37% of summed row-N 21.263B (not people), UKB 71.7-79.0% [Preliminary, not peer-reviewed; AI-assisted] (`gwas-ancestry-multiplicity/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0. Also: Independent rerun exact on md5-matched 2026-12-08 release.

### `lactation-evidence-ladder` — Preliminary

> Patil, T. (2026). Most substance sets in lactation-mentioning harmonized US Rx labels state no human-milk data [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`lactation-evidence-ladder/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Snapshot 2026-12-29; conditional on lactation-mentioning harmonized Rx labels; sole AI blinded coder; not safety/compliance/exposure-weighted.

```bibtex
@misc{patil2026_lactation_evidence_ladder,
  author = {Patil, Tanmay},
  title = {Most substance sets in lactation-mentioning harmonized US Rx labels state no human-milk data [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (lactation-evidence-ladder/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Snapshot 2026-12-29; conditional on lactation-mentioning harmonized Rx labels; sole AI blinded coder; not safety/compliance/exposure-weighted.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/lactation-evidence-ladder}
}
```

### `retracted-rct-citation-coding` — Preliminary

Plain text:

> Patil, T. (2026). Retracted-in-2023 RCTs in later systematic reviews: 29 of 66 codable pairs included the trial, 13 with search after retraction and no text acknowledgement [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`retracted-rct-citation-coding/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Second-coded pooled set; knowability split 13 after / 14 before / 2 unknown among 29 pooled; bounds 11.4-53.5% over 114 pairs; no corrected estimates or intent claim.

```bibtex
@misc{patil2026_retracted_rct_citation_coding,
  author = {Patil, Tanmay},
  title = {Retracted-in-2023 RCTs in later systematic reviews: 29 of 66 codable pairs included the trial, 13 with search after retraction and no text acknowledgement [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (retracted-rct-citation-coding/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Second-coded pooled set; knowability split 13 after / 14 before / 2 unknown among 29 pooled; bounds 11.4-53.5% over 114 pairs; no corrected estimates or intent claim.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/retracted-rct-citation-coding}
}
```

### `ctgov-denominator-exceeds-started` — Preliminary

Plain text:

> Patil, T. (2026). When a trial participants analyzed is larger than the number who started: 2.67% of eligible ClinicalTrials.gov parallel trials exceed started by over 5 percent [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`ctgov-denominator-exceeds-started/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Census 38,080 eligible; 801 (2.10%) after overlap-title exclusion; taxonomy n=80 second-coded; excess is not error or non-compliance.

```bibtex
@misc{patil2026_ctgov_denominator_exceeds_started,
  author = {Patil, Tanmay},
  title = {When a trial participants analyzed is larger than the number who started: 2.67% of eligible ClinicalTrials.gov parallel trials exceed started by over 5 percent [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-denominator-exceeds-started/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Census 38,080 eligible; 801 (2.10%) after overlap-title exclusion; taxonomy n=80 second-coded; excess is not error or non-compliance.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-denominator-exceeds-started}
}
```

### `monofilament-one-site-share` — Preliminary

Plain text:

> Patil, T. (2026). About half of NHANES monofilament positives are positive at exactly one site — definition choice doubles the label (1999–2004) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`monofilament-one-site-share/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). NHANES 1999–2004 age ≥40: ≥1-site insensate 13.15% vs ≥2 sites 6.20% (2.12×); exactly-1-site is 52.89% (SE 1.80; 95% CI 49.4–56.4%, includes 50%) of positives — about half, not a proven majority. Census: 30/34 plain stated ≥1 primary (32/34 incl. bilateral/implied), ≥2 sensitivity 1/34, one coder, second coder owed. No gold standard; exactly-1 is intermediate, not noise.

```bibtex
@misc{patil2026_monofilament_one_site_share,
  author = {Patil, Tanmay},
  title = {About half of NHANES monofilament positives are positive at exactly one site — definition choice doubles the label (1999–2004) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (monofilament-one-site-share/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. NHANES 1999–2004 age ≥40: ≥1-site insensate 13.15% vs ≥2 sites 6.20% (2.12×); exactly-1-site is 52.89% (SE 1.80; 95% CI 49.4–56.4%, includes 50%) of positives — about half, not a proven majority. Census: 30/34 plain stated ≥1 primary (32/34 incl. bilateral/implied), ≥2 sensitivity 1/34, one coder, second coder owed. No gold standard; exactly-1 is intermediate, not noise.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/monofilament-one-site-share}
}
```

### `ogtt-draw-timing` — Preliminary

Plain text:

> Patil, T. (2026). NHANES ‘2-hour’ OGTT glucose is drawn at ~111 minutes — model-standardising to 120 minutes lowers ≥140/≥200 mg/dL prevalence (2007–2016) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ogtt-draw-timing/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). NHANES 2007–2016: mean draw 111.38 min, 88.49% before 120 min (n=9,331); adjusted slope −3.30 mg/dL per +10 min (SE 0.59, n=9,265), adjustment-dependent (unadjusted −1.41); model-standardised ≥140 ≈18.8–19.7% / ≥200 ≈4.7–5.0%, ranges not single points. Observational, not re-measurement, not clinical guidance.

```bibtex
@misc{patil2026_ogtt_draw_timing,
  author = {Patil, Tanmay},
  title = {NHANES ‘2-hour’ OGTT glucose is drawn at ~111 minutes — model-standardising to 120 minutes lowers ≥140/≥200 mg/dL prevalence (2007–2016) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ogtt-draw-timing/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. NHANES 2007–2016: mean draw 111.38 min, 88.49% before 120 min (n=9,331); adjusted slope −3.30 mg/dL per +10 min (SE 0.59, n=9,265), adjustment-dependent (unadjusted −1.41); model-standardised ≥140 ≈18.8–19.7% / ≥200 ≈4.7–5.0%, ranges not single points. Observational, not re-measurement, not clinical guidance.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ogtt-draw-timing}
}
```

### `taste-order-label` — Preliminary

> Patil, T. (2026). Weak-salt taste failure depends on solution order: 19.7% last vs 3.5% first (NHANES 2013–2014, adults 40+) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`taste-order-label/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Weak-salt failure 19.7% last vs 3.5% first (+16.2 pp); any-of-3 label 33.5% vs 21.8%, quinine-only label invariant. Completers, single cycle.

### `finasteride-query-artifact` — Preliminary

> Patil, T. (2026). Counting topical finasteride reports in openFDA the obvious way overstates them 12-fold (query-precision audit) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`finasteride-query-artifact/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Snapshot 2026-10-28; 2026 Jan-Sep partial; reports not cases/incidence; 12.3x is query-vs-record-check, not vs FDA adjudicated 32.

```bibtex
@misc{patil2026_finasteride_query_artifact,
  author = {Patil, Tanmay},
  title = {Counting topical finasteride reports in openFDA the obvious way overstates them 12-fold (query-precision audit) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (finasteride-query-artifact/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Snapshot 2026-10-28; 2026 Jan-Sep partial; reports not cases/incidence; 12.3x is query-vs-record-check, not vs FDA adjudicated 32.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/finasteride-query-artifact}
}
```

### `cgm-identity-fragmentation` — Preliminary

> Patil, T. (2026). Searching MAUDE for continuous glucose monitors by one generic name misses 28% of reports (identity-fragmentation audit, QBJ) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`cgm-identity-fragmentation/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Snapshot 2026-12-09; 2026 Jan-Nov partial/backfilled; not incidence, no denominator, brand counts are string fragmentation only.

```bibtex
@misc{patil2026_cgm_identity_fragmentation,
  author = {Patil, Tanmay},
  title = {Searching MAUDE for continuous glucose monitors by one generic name misses 28% of reports (identity-fragmentation audit, QBJ) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (cgm-identity-fragmentation/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Snapshot 2026-12-09; 2026 Jan-Nov partial/backfilled; not incidence, no denominator, brand counts are string fragmentation only.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/cgm-identity-fragmentation}
}
```

        ### `dietary-respondent-rd` — Preliminary

        > Patil, T. (2026). Reported foods drop at the 12th birthday when the NHANES dietary-recall helper disappears [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`dietary-respondent-rd/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Screening-age primary; foods-led headline, energy as range; telephone-era outcome underpowered.

        ```bibtex
        @misc{patil2026_dietary_respondent_rd,
          author = {Patil, Tanmay},
          title = {Reported foods drop at the 12th birthday when the NHANES dietary-recall helper disappears [Preliminary, not peer-reviewed; AI-assisted]},
          year = {2026},
          howpublished = {Biology Research Records, GitHub repository (dietary-respondent-rd/), version v0.36.0 (cite the commit you read)},
          note = {Preliminary digital research record, not peer-reviewed. Also: Screening-age primary; foods-led headline, energy as range; telephone-era outcome underpowered.},
          url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/dietary-respondent-rd}
        }
        ```
        

### `ctgov-actual-start-date-heaping` — Preliminary

Plain text:

> Patil, T. (2026). How often is a recorded ACTUAL interventional ClinicalTrials.gov start date on the 1st of the month? [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`ctgov-actual-start-date-heaping/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Full ClinicalTrials.gov census (618,020 records, snapshot 2026-12-30): 21.14% of interventional ACTUAL day-precision start dates fall on day 1 (55,099/260,630), 6.43x the month-length-adjusted uniform benchmark (3.29%); excess is baseline-dependent (14.1-18.5pp) and is not a placeholder count. Month-only ACTUAL entry collapses for start years >=2018 coincident with the day-required rule (timing only, no causal claim). Crude sponsor-class rates differ (OTHER 25.64%, INDUSTRY 7.01%, NIH 4.12%; era-standardized similar) with phase/status standardization pending - no sponsor ranking. Flip-risk zone 2.01% (first-posted clock) is a zone of possible ordering flips, not observed misclassification. Heaping is a property of the recorded distribution; no individual date is called erroneous.

```bibtex
@misc{patil2026_ctgov_actual_start_date_heaping,
  author = {Patil, Tanmay},
  title = {How often is a recorded ACTUAL interventional ClinicalTrials.gov start date on the 1st of the month? [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-actual-start-date-heaping/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Full ClinicalTrials.gov census (618,020 records, snapshot 2026-12-30): 21.14% of interventional ACTUAL day-precision start dates fall on day 1 (55,099/260,630), 6.43x the month-length-adjusted uniform benchmark (3.29%); excess is baseline-dependent (14.1-18.5pp) and is not a placeholder count. Month-only ACTUAL entry collapses for start years >=2018 coincident with the day-required rule (timing only, no causal claim). Crude sponsor-class rates differ (OTHER 25.64%, INDUSTRY 7.01%, NIH 4.12%; era-standardized similar) with phase/status standardization pending - no sponsor ranking. Flip-risk zone 2.01% (first-posted clock) is a zone of possible ordering flips, not observed misclassification. Heaping is a property of the recorded distribution; no individual date is called erroneous.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-actual-start-date-heaping}
}
```

### `sexual-identity-spanish-break` — Preliminary

Plain text:

> Patil, T. (2026). Spanish-ACASI nonspecific sexual-identity answers rose 6.19% (pooled 2009-14) to 30.39% (2015-16) after NHANES changed the question wording, while English-ACASI stayed flat (1.62% to 2.14%) - age 18-59 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`sexual-identity-spanish-break/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). NHANES age 18-59 identity respondents: Spanish-ACASI nonspecific 6.19% (pooled 2009-14, n=1,255) to 30.39% (2015-16, n=441), +24.20pp, driven by I-dont-know-the-answer; English-ACASI flat 1.62% to 2.14%; Asian-language uncertain also jumped. Pattern consistent with would-be-straight respondents not mapping onto revised wording (bundle change, mechanism not identified; qualitative problem credited to Miller & Ryan 2011, Michaels 2017, NORC 2016, NSFG experiment). Pooling census: 2/8 substantive acknowledgement, 0/8 language handling (codable sample). Preliminary, AI-assisted, not peer-reviewed.

```bibtex
@misc{patil2026_sexual_identity_spanish_break,
  author = {Patil, Tanmay},
  title = {Spanish-ACASI nonspecific sexual-identity answers rose 6.19% (pooled 2009-14) to 30.39% (2015-16) after NHANES changed the question wording, while English-ACASI stayed flat (1.62% to 2.14%) - age 18-59 [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (sexual-identity-spanish-break/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. NHANES age 18-59 identity respondents: Spanish-ACASI nonspecific 6.19% (pooled 2009-14, n=1,255) to 30.39% (2015-16, n=441), +24.20pp, driven by I-dont-know-the-answer; English-ACASI flat 1.62% to 2.14%; Asian-language uncertain also jumped. Pattern consistent with would-be-straight respondents not mapping onto revised wording (bundle change, mechanism not identified; qualitative problem credited to Miller & Ryan 2011, Michaels 2017, NORC 2016, NSFG experiment). Pooling census: 2/8 substantive acknowledgement, 0/8 language handling (codable sample). Preliminary, AI-assisted, not peer-reviewed.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/sexual-identity-spanish-break}
}
```

### `recumbent-standing-gap` — Preliminary

> Patil, T. (2026). Recumbent-vs-standing length gap stepped up around 2015 in NHANES toddlers: ~0.9 cm through 2013–14, ~1.35 cm in 2015–18, 1.64 cm in 2021–23 (ages 2–3) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`recumbent-standing-gap/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Paired gap ~0.9 cm through 2013–14, ~1.35 cm 2015–18, 1.64 cm 2021–23 (n=197) vs WHO 0.7 cm; BMI label sensitivity era-dependent. Mechanism inseparable.

### `audiometry-retest-capture` — Preliminary

> Patil, T. (2026). Crossover retest capture in NHANES audiometry: only 55.7% of reconstructed triggers have a released retest — and substituting them moves prevalence by ≤0.14 pp (Preliminary, wounded) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`audiometry-retest-capture/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 55.7% of 3,456 reconstructed crossover triggers captured (61.1% complete exams); substitution impact ≤0.14 pp. Completeness, not prevalence error.

### `lasa-tall-man-pdp` — Preliminary

> Patil, T. (2026). Tall-man lettering presence in principal-display-panel text: FDA-list label documents, ISMP-only contrast [Preliminary, not peer-reviewed; AI-assisted] (`lasa-tall-man-pdp/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite commit read). Also: Scoped universe only; exact/variant split; genuine 203 prestate, 197 after repairs; PDP transcription caveat.

```bibtex
@misc{patil2026_lasa_tall_man_pdp,
  author = {Patil, Tanmay},
  title = {Tall-man lettering presence in principal-display-panel text: FDA-list label documents, ISMP-only contrast [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (lasa-tall-man-pdp/), version v0.36.0},
  note = {Preliminary, not peer-reviewed. Also: Scoped universe only; exact/variant split; genuine 203 prestate, 197 after repairs; PDP transcription caveat.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/lasa-tall-man-pdp}
}
```

### `ctgov-removed-countries` — Preliminary

> Patil, T. (2026). A whole country is removed from the record in 23.35% of ever-multicountry trials (7.97% of trial-countries) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-removed-countries/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Both grains inseparable; ever-multicountry denominator; net-at-snapshot; 2017-22 and currently-multicountry sensitivities; history hand-validation owed, no mechanism language.

```bibtex
@misc{patil2026_ctgov_removed_countries,
  author = {Patil, Tanmay},
  title = {A whole country is removed from the record in 23.35% of ever-multicountry trials (7.97% of trial-countries) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-removed-countries/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Both grains inseparable; ever-multicountry denominator; net-at-snapshot; 2017-22 and currently-multicountry sensitivities; history hand-validation owed, no mechanism language.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-removed-countries}
}
```

### `ctgov-major-qc-first-posting` — Preliminary

> Patil, T. (2026). How often are ClinicalTrials.gov results first posted with major QC comments? [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-major-qc-first-posting/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 5,820/7,881 = 73.85% of MCP-procedure-eligible ACT-like results submissions (ACT-like reconstructed from public fields, not an NLM determination; study start on or after 2017-01-18; first results submitted 2020-2023; QC-concluded) were first posted publicly with major QC comments before QC review concluded; 74.87% including still-pending submissions (proxy-based lower bound); median public-with-comments duration 49 days among QC-concluded records. Major comments concern the submitted results record, not trial quality, validity, or legal compliance; sponsor-class shares are descriptive and composition-unadjusted, not a ranking; the submission-year rise (65.85% in 2020 to 78.26% in 2023) is descriptive only, cause unidentified.

```bibtex
@misc{patil2026_ctgov_major_qc_first_posting,
  author       = {Patil, Tanmay},
  title        = {How often are ClinicalTrials.gov results first posted with major QC comments? [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-major-qc-first-posting/), version v0.36.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 5,820/7,881 = 73.85% of MCP-procedure-eligible ACT-like results submissions (ACT-like reconstructed from public fields, not an NLM determination; study start on or after 2017-01-18; first results submitted 2020-2023; QC-concluded) were first posted publicly with major QC comments before QC review concluded; 74.87% including still-pending submissions (proxy-based lower bound); median public-with-comments duration 49 days among QC-concluded records. Major comments concern the submitted results record, not trial quality, validity, or legal compliance; sponsor-class shares are descriptive and composition-unadjusted, not a ranking; the submission-year rise (65.85% in 2020 to 78.26% in 2023) is descriptive only, cause unidentified.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-major-qc-first-posting}
}
```

        ### `copd-prompt-ladder` — Preliminary

        > Patil, T. (2026). NHANES self-reported COPD label depends on how many prompts were asked, adults 20+, 2013-18 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`copd-prompt-ladder/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Ladder is headline; era contrast period-confounded; census bounded search-selected sample.

        ```bibtex
        @misc{patil2026_copd_prompt_ladder,
          author = {Patil, Tanmay},
          title = {NHANES self-reported COPD label depends on how many prompts were asked, adults 20+, 2013-18 [Preliminary, not peer-reviewed; AI-assisted]},
          year = {2026},
          howpublished = {Biology Research Records, GitHub repository (copd-prompt-ladder/), version v0.36.0 (cite the commit you read)},
          note = {Preliminary digital research record, not peer-reviewed. Also: Ladder is headline; era contrast period-confounded; census bounded search-selected sample.},
          url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/copd-prompt-ladder}
        }
        ```
        

### `cervical-hpv-interval` — Preliminary

> Patil, T. (2026). Cervical screening: self-collected HPV test, repeat in 3 years or 5? (US interval pool) [Preliminary, not peer-reviewed; AI-assisted; code MIT, text/figures/aggregates CC BY 4.0] (`cervical-hpv-interval/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Self-collected hrHPV repeat interval q3y (ACS 2025, Enduring Consensus 2025, ACOG 2026 conditional) vs q5y (USPSTF Dec 2024 draft, not final; HRSA/WPSI by framework placement, effective plan years 2027, with a not-more-than-once-every-3-years floor so q3y is within covered frequency) implies 1.67x steady-state annual test volume. Hysterectomy-excluded pool women 30-65 = 63.8M (SE 4.3M, NHANES Aug 2021-Aug 2023); 100%-uptake ceiling 12.8M/yr q5y vs 21.3M/yr q3y, difference +8.5M/yr (+67%, ceiling only, not a forecast); realistic-share scenarios +0.6/+1.6/+2.4M/yr at 10/25/37.4% self-collection share (illustrative, mixed denominators stated). Payer criteria found are q5y or silent (documents, not covered lives). Not a safety claim; neither interval recommended here.

### `colchicine-label-pool` — Preliminary

Plain text:

> Patil, T. (2026). Even reading Lodoco's undefined multiple risk factors as at least 3 of 5, the potential pool is 53.1M US adults, 58.5% primary-prevention label-only at that rung [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`colchicine-label-pool/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Potential pools only, not eligible/prescribed/covered/benefit; >=2/101.0M maximum sensitivity only; payer census documents not covered lives.

```bibtex
@misc{patil2026_colchicine_label_pool,
  author = {Patil, Tanmay},
  title = {Even reading Lodoco's undefined multiple risk factors as at least 3 of 5, the potential pool is 53.1M US adults, 58.5% primary-prevention label-only at that rung [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (colchicine-label-pool/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Potential pools only, not eligible/prescribed/covered/benefit; >=2/101.0M maximum sensitivity only; payer census documents not covered lives.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/colchicine-label-pool}
}
```

### `chemistry-analyzer-splice` — Preliminary

> Patil, T. (2026). NHANES chemistry-analyzer splice: stated bridging-adjustment uptake in a convenience census of 2017-spanning papers [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`chemistry-analyzer-splice/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.36.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Source data: public NHANES DEMO/BIOPRO files and CDC bridging documentation, not relicensed; census papers cited by URL. Also: convenience census, not a systematic-review denominator; no stated handling found in searched full text (supplements not searched); per-paper conclusions untested; not corrected prevalence; no priority claim.

```bibtex
@misc{patil2026_chemistry_analyzer_splice,
  author = {Patil, Tanmay},
  title = {NHANES chemistry-analyzer splice: stated bridging-adjustment uptake in a convenience census of 2017-spanning papers [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (chemistry-analyzer-splice/), version v0.36.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Stated CDC bridging adjustment 1/20 codable papers; no stated handling 15/20 (second coder 17/20 analyte-specific). Convenience census; per-paper conclusions untested; not corrected prevalence.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/chemistry-analyzer-splice}
}
```

### `dpq-mode-break-uptake` — Preliminary

> Patil, T. (2026). 9 of 16 codable papers/reports trending NHANES depression across the 2021 interview-mode change never mention the mode change (9 of 12 classifiable), and none adjust for it; screen-positive prevalence (PHQ-9 >= 10, age 18+) was 8.54% in 2017-Mar 2020 and 12.64% in Aug 2021-Aug 2023 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`dpq-mode-break-uptake/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.37.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 9/16 codable items naive-unstated (56.3% floor; 9/12 = 75.0% classifiable), 3 acknowledged-only (top outlets bury it in Methods/supplement), 0 harmonised, 4 abstract-only not counted as misuse; PHQ-9 >=10 age 18+ 8.54% (2017-Mar 2020) -> 12.64% (Aug 2021-Aug 2023). Non-identification inseparable: mode, pandemic period, response collapse and eligibility changed together; no causal mode or pandemic effect claimed. Targeted census, not field-wide rate.

```bibtex
@misc{patil2026_dpq_mode_break_uptake,
  author       = {Patil, Tanmay},
  title        = {9 of 16 codable papers/reports trending NHANES depression across the 2021 interview-mode change never mention the mode change (9 of 12 classifiable), and none adjust for it; screen-positive prevalence (PHQ-9 >= 10, age 18+) was 8.54% in 2017-Mar 2020 and 12.64% in Aug 2021-Aug 2023 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (dpq-mode-break-uptake/), version v0.37.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 9/16 codable items naive-unstated (56.3% floor; 9/12 = 75.0% classifiable), 3 acknowledged-only (top outlets bury it in Methods/supplement), 0 harmonised, 4 abstract-only not counted as misuse; PHQ-9 >=10 age 18+ 8.54% (2017-Mar 2020) -> 12.64% (Aug 2021-Aug 2023). Non-identification inseparable: mode, pandemic period, response collapse and eligibility changed together; no causal mode or pandemic effect claimed. Targeted census, not field-wide rate.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/dpq-mode-break-uptake}
}
```

### `cephalosporin-10pct-persistence` — Preliminary

> Patil, T. (2026). Persistence of the 'up to 10%' penicillin cross-hypersensitivity figure in US cephalosporin label documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`cephalosporin-10pct-persistence/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.40.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 312/388 US prescription cephalosporin label documents (SPLs effective 2024-01-01 to 2026-12-30, openFDA snapshot 2026-12-30) carry the 'up to 10%' penicillin cross-hypersensitivity sentence, but the split is by ingredient template: 9/19 ingredients at 100% of documents, 2 partial, 8 at 0% with hypersensitivity caution retained and no number; no document states an alternative figure and none is silent. Dissimilar/unique-R1 carriers 119/121 documents (original-packager 54/56); identical-R1 aminocephalosporins 190/190, where the critique is the undifferentiated 'history of' framing, not the number alone. Documents, not drugs, prescriptions, or patients (cephalexin alone 140/388 documents); presence is not proof of regulatory error or noncompliance, absence of the number with caution retained is not a safety gap; zeros are 2024-floor-bound (older cefuroxime/ceftriaxone documents carry the figure). Not clinical guidance.

```bibtex
@misc{patil2026_cephalosporin_10pct_persistence,
  author       = {Patil, Tanmay},
  title        = {Persistence of the 'up to 10%' penicillin cross-hypersensitivity figure in US cephalosporin label documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (cephalosporin-10pct-persistence/), version v0.40.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 312/388 US prescription cephalosporin label documents (SPLs effective 2024-01-01 to 2026-12-30, openFDA snapshot 2026-12-30) carry the 'up to 10%' penicillin cross-hypersensitivity sentence, but the split is by ingredient template: 9/19 ingredients at 100% of documents, 2 partial, 8 at 0% with hypersensitivity caution retained and no number; no document states an alternative figure and none is silent. Dissimilar/unique-R1 carriers 119/121 documents (original-packager 54/56); identical-R1 aminocephalosporins 190/190, where the critique is the undifferentiated 'history of' framing, not the number alone. Documents, not drugs, prescriptions, or patients (cephalexin alone 140/388 documents); presence is not proof of regulatory error or noncompliance, absence of the number with caution retained is not a safety gap; zeros are 2024-floor-bound (older cefuroxime/ceftriaxone documents carry the figure). Not clinical guidance.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/cephalosporin-10pct-persistence}
}
```

### `brfss-missing-state-pooled-trend-artifact` — Preliminary

Plain text:

> Patil, T. (2026). When a large state is missing, pooled BRFSS national trends shift: median 0.21 percentage point artifact in 2024 to 2025 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`brfss-missing-state-pooled-trend-artifact/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. Median artifact 0.209 pp, max 2.890 pp, 4/25 sign flips at >0.05 pp both; episodic/California-driven, pooled crude only, state-median insulated; DNPAO match numeric only. Independent rerun exact.

```bibtex
@misc{patil2026_brfss_missing_state_pooled_trend_artifact,
  author = {Patil, Tanmay},
  title = {When a large state is missing, pooled BRFSS national trends shift: median 0.21 percentage point artifact in 2024 to 2025 [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (brfss-missing-state-pooled-trend-artifact/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. Median artifact 0.209 pp, max 2.890 pp, 4/25 sign flips at >0.05 pp both; episodic/California-driven, pooled crude only, state-median insulated; DNPAO match numeric only. Independent rerun exact.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/brfss-missing-state-pooled-trend-artifact}
}
```

### `circor-age-group-version-revision` — Preliminary

Plain text:

> Patil, T. (2026). A heart-sound dataset changed 73 patients age groups between versions, unmentioned in the release notes [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`circor-age-group-version-revision/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. 73/942 age groups changed, Young Adult 7 to 0 in training set, other columns identical; released in Challenge hiatus, age unitemised in notes; not error/concealment. Independent rerun exact.

```bibtex
@misc{patil2026_circor_age_group_version_revision,
  author = {Patil, Tanmay},
  title = {A heart-sound dataset changed 73 patients age groups between versions, unmentioned in the release notes [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (circor-age-group-version-revision/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. 73/942 age groups changed, Young Adult 7 to 0 in training set, other columns identical; released in Challenge hiatus, age unitemised in notes; not error/concealment. Independent rerun exact.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/circor-age-group-version-revision}
}
```

### `falls-increased-risk-pool` — Preliminary

> Patil, T. (2026). Falls increased risk in BRFSS: adding mobility difficulty to fall history raises the age 65+ pool 1.53x (2023; 1.51x in 2020) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`falls-increased-risk-pool/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.40.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Common complete-case denominator; 2023 KY/PA absent, counts not US totals; STEADI two-item proxy not a bound; 2020 CI crosses 1.5.

```bibtex
@misc{patil2026_falls_increased_risk_pool,
  author = {Patil, Tanmay},
  title = {Falls increased risk in BRFSS: adding mobility difficulty to fall history raises the age 65+ pool 1.53x (2023; 1.51x in 2020) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (falls-increased-risk-pool/), version v0.40.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Common complete-case denominator; 2023 KY/PA absent, counts not US totals; STEADI two-item proxy not a bound; 2020 CI crosses 1.5.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/falls-increased-risk-pool}
}
```

### `alzheimer-bbm-gate` — Preliminary

Plain text:

> Patil, T. (2026). Alzheimer blood-biomarker coverage gate: confirmatory mandate 0/20, broad-conditional 1/20, narrow single-assay 10/20, investigational incl. 2 partial-named 9/20 era-current payer documents accessed 2026-12-30 (documents and 7 template families are not covered lives; investigational is not a denial rate) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`alzheimer-bbm-gate/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary dated census quantifying payer-document divergence; documents/families not covered lives, investigational not a denial rate, enrollment-proxy sensitivity only. AI-assisted, not peer reviewed.

```bibtex
@misc{patil2026_alzheimer_bbm_gate,
  author = {Patil, Tanmay},
  title = {Alzheimer blood-biomarker coverage gate: confirmatory mandate 0/20, broad-conditional 1/20, narrow single-assay 10/20, investigational incl. 2 partial-named 9/20 era-current payer documents accessed 2026-12-30 (documents and 7 template families are not covered lives; investigational is not a denial rate) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (alzheimer-bbm-gate/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary dated census quantifying payer-document divergence; documents/families not covered lives, investigational not a denial rate, enrollment-proxy sensitivity only. AI-assisted, not peer reviewed.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/alzheimer-bbm-gate}
}
```

### `ht-boxed-warning-lag` — Preliminary

> Patil, T. (2026). Most menopausal hormone-therapy labels in a defined openFDA frame still carried the old 'probable dementia' boxed warning on 2026-12-30, over a year after FDA asked for its removal (lag is not noncompliance) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ht-boxed-warning-lag/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.41.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 153/179 labels in a defined openFDA frame (85.5%, retrieved 2026-12-30) still contain 'probable dementia' in boxed_warning; vaginal 34/35, original-packager 63/86 (73.3%) vs repackager 90/93 (96.8%), original oral with application 21/21 (frame-selected: frame contains none of FDA's four clean oral named products, no progesterone-alone labels, no oral Premarin — do not quote oral figures as oral HT generally). MenoCost's daily denominator census already publishes the lag (60/82 excl. repackagers, 198/229 incl.); residue here is reproducible code/aggregates, packager/era/application/dedup splits, relocation anatomy, and DailyMed hand-validation. Lag is not noncompliance; labels, not products/prescriptions/patients; not clinical guidance.

```bibtex
@misc{patil2026_ht_boxed_warning_lag,
  author       = {Patil, Tanmay},
  title        = {Most menopausal hormone-therapy labels in a defined openFDA frame still carried the old 'probable dementia' boxed warning on 2026-12-30, over a year after FDA asked for its removal (lag is not noncompliance) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ht-boxed-warning-lag/), version v0.41.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 153/179 labels in a defined openFDA frame (85.5%, retrieved 2026-12-30) still contain 'probable dementia' in boxed_warning; vaginal 34/35, original-packager 63/86 (73.3%) vs repackager 90/93 (96.8%), original oral with application 21/21 (frame-selected: frame contains none of FDA's four clean oral named products, no progesterone-alone labels, no oral Premarin — do not quote oral figures as oral HT generally). MenoCost's daily denominator census already publishes the lag (60/82 excl. repackagers, 198/229 incl.); residue here is reproducible code/aggregates, packager/era/application/dedup splits, relocation anatomy, and DailyMed hand-validation. Lag is not noncompliance; labels, not products/prescriptions/patients; not clinical guidance.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ht-boxed-warning-lag}
}
```

### `cms-clia-registry-currency` — Preliminary

> Patil, T. (2026). CLIA registry currency as published: active-coded records past certificate expiration (CMS, Q4 2025-Q3 2026) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`cms-clia-registry-currency/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.42.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. In the CMS Q3 2026 file as published (quarter-end 2026-09-30), 918/299,345 active-coded records (0.31%) had expiration dates before quarter-end, 722 of them <=30 days past (lag-compatible majority; never quote 918 bare). Residue: 134 (0.045%) >90 days past, 47 >365, 22 >730; tail declined slowly 170/150/136/134 across four quarters; Compliance >90-day rate 56/15,237 (0.37%) about 15x Waiver 59/244,230 (0.024%), Registration highest 8/2,023 (0.40%); 16,144 (5.4%) published term >2y+31d (field semantics). QCOR hand-validation n=34 on 2026-12-30: 12 still expired, 8 already renewed, 14 gone — do not describe 134 as currently expired. Currency as published is not evidence of illegal testing or patient harm, and active-coded is not operating; QCOR is authoritative per laboratory.

```bibtex
@misc{patil2026_cms_clia_registry_currency,
  author       = {Patil, Tanmay},
  title        = {CLIA registry currency as published: active-coded records past certificate expiration (CMS, Q4 2025-Q3 2026) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (cms-clia-registry-currency/), version v0.42.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. In the CMS Q3 2026 file as published (quarter-end 2026-09-30), 918/299,345 active-coded records (0.31%) had expiration dates before quarter-end, 722 of them <=30 days past (lag-compatible majority; never quote 918 bare). Residue: 134 (0.045%) >90 days past, 47 >365, 22 >730; tail declined slowly 170/150/136/134 across four quarters; Compliance >90-day rate 56/15,237 (0.37%) about 15x Waiver 59/244,230 (0.024%), Registration highest 8/2,023 (0.40%); 16,144 (5.4%) published term >2y+31d (field semantics). QCOR hand-validation n=34 on 2026-12-30: 12 still expired, 8 already renewed, 14 gone — do not describe 134 as currently expired. Currency as published is not evidence of illegal testing or patient harm, and active-coded is not operating; QCOR is authoritative per laboratory.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/cms-clia-registry-currency}
}
```

### `ctgov-p-only-analyses` — Preliminary

> Patil, T. (2026). How often does a ClinicalTrials.gov analysis row report a p-value with no effect estimate and no confidence interval — a permitted reporting route? [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-p-only-analyses/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.43.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 50,001/145,564 (34.35%) of p-bearing analysis rows report neither an effect estimate nor a CI in the row (clean-broad 28.25%; 13.81% of trials have at least one such row; rows cluster within trials). P-only is expressly permitted for applicable clinical trials' primary/secondary required analyses under 42 CFR 11.48, in a broader census universe — a completeness/reader-burden gap, not evidence of non-compliance and not a sponsor quality ranking (standardized OTHER 49.21% vs INDUSTRY 23.52%, descriptive only, NA-phase parity). Most missing estimates are approximately reconstructible from arm data; exact rebuilds are a minority.

```bibtex
@misc{patil2026_ctgov_p_only_analyses,
  author       = {Patil, Tanmay},
  title        = {How often does a ClinicalTrials.gov analysis row report a p-value with no effect estimate and no confidence interval — a permitted reporting route? [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-p-only-analyses/), version v0.43.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 50,001/145,564 (34.35%) of p-bearing analysis rows report neither an effect estimate nor a CI in the row (clean-broad 28.25%; 13.81% of trials have at least one such row; rows cluster within trials). P-only is expressly permitted for applicable clinical trials' primary/secondary required analyses under 42 CFR 11.48, in a broader census universe — a completeness/reader-burden gap, not evidence of non-compliance and not a sponsor quality ranking (standardized OTHER 49.21% vs INDUSTRY 23.52%, descriptive only, NA-phase parity). Most missing estimates are approximately reconstructible from arm data; exact rebuilds are a minority.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-p-only-analyses}
}
```

### `nwss-wval` — Preliminary

Plain text:

> Patil, T. (2026). Do not average raw NWSS site WVAL: a point mass at exactly 1.0 and an astronomical tail in CDC's open wastewater file [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`nwss-wval/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.44.0 (cite the commit you read). CDC NWSS open site-level file (atcp-73re, 603,133 site-weeks, 2022-2026, vintage 2026-12-29): influenza A / RSV WVAL is exactly 1.0 in 57.2% / 59.1% of pooled site-weeks (2026: 62.5% / 65.3%; not a hard floor), pinning the all-sites weekly median (not CDC's jurisdictional median) at 1.0 in ~2/3 of weeks since 2024, while the tail reaches 2.66e21 (RSV; 1.66e12 in the most recent week), so arithmetic/population-weighted means are unreadable as activity levels in tail weeks (weekly mean/median p90 61.1x flu / 32.4x RSV / 1.8x SARS-CoV-2 since 2024; state-week mean-vs-median category discordance 19.0%/32.6%/34.3%, of which >=2 categories 4.7%/12.3%/2.1% with SARS-CoV-2 as skew control). CDC's own median/category levels are not distorted (thresholds reproduce 603,133/603,133) - downstream re-use hazard only; live dashboards already guard the floor (FluFollower) and one state publishes a weighted average (Rhode Island, no distortion claimed); quantification, not discovery. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: nhsn-reporting-regimes (Preliminary; status does not transfer).

```bibtex
@misc{patil2026_nwss_wval,
  author = {Patil, Tanmay},
  title = {Do not average raw NWSS site WVAL: a point mass at exactly 1.0 and an astronomical tail in CDC's open wastewater file [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (nwss-wval/), version v0.45.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. CDC NWSS open site-level file (atcp-73re, 603,133 site-weeks, 2022-2026, vintage 2026-12-29): influenza A / RSV WVAL is exactly 1.0 in 57.2% / 59.1% of pooled site-weeks (2026: 62.5% / 65.3%; not a hard floor), pinning the all-sites weekly median (not CDC's jurisdictional median) at 1.0 in ~2/3 of weeks since 2024, while the tail reaches 2.66e21 (RSV; 1.66e12 in the most recent week), so arithmetic/population-weighted means are unreadable as activity levels in tail weeks (weekly mean/median p90 61.1x flu / 32.4x RSV / 1.8x SARS-CoV-2 since 2024; state-week mean-vs-median category discordance 19.0%/32.6%/34.3%, of which >=2 categories 4.7%/12.3%/2.1% with SARS-CoV-2 as skew control). CDC's own median/category levels are not distorted (thresholds reproduce 603,133/603,133) - downstream re-use hazard only; live dashboards already guard the floor (FluFollower) and one state publishes a weighted average (Rhode Island, no distortion claimed); quantification, not discovery. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: nhsn-reporting-regimes (Preliminary; status does not transfer).},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/nwss-wval}
}
```

### `lsss-monitor-first-band` — Preliminary

> Patil, T. (2026). The monitor-first band: 31.97M US adults with hypertension pass narrow salt-substitute exclusions but take an ACE inhibitor/ARB (NHANES 2017-Mar 2020; monitor is not exclude) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`lsss-monitor-first-band/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.45.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: 31.97M monitor-first band, 1.493x combined / 2.123x diagnosed-only / 1.028x exam-only quoted together; monitor is not exclude.

```bibtex
@misc{patil2026_lsss_monitor_first_band,
  author = {Patil, Tanmay},
  title = {The monitor-first band: 31.97M US adults with hypertension pass narrow salt-substitute exclusions but take an ACE inhibitor/ARB (NHANES 2017-Mar 2020; monitor is not exclude) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (lsss-monitor-first-band/), version v0.45.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: 31.97M monitor-first band, 1.493x combined / 2.123x diagnosed-only / 1.028x exam-only quoted together; monitor is not exclude.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/lsss-monitor-first-band}
}
```

### `brfss-fmd-threshold` — Preliminary

Plain text:

> Patil, T. (2026). Frequent mental distress is mostly three answers - 15, 20, or 30 days - and the cutoff can double, shrink, or barely move a disparity ratio [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`brfss-fmd-threshold/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.46.0 (cite the commit you read). BRFSS pooled 2022-2024 (n=1,286,331 valid MENTHLTH; replication 2011-2024, n=6,127,447; design-weighted, Taylor SEs): frequent mental distress (>=14 mentally unhealthy days/30) is mostly three answers - {15, 20, 30} = 83.10% of survey-weighted FMD (SE 0.19pp), exactly 30 = 43.26% (SE 0.25); the 14-day cutoff sits in a valley (p14 0.81% vs p15 3.78%), so 14-vs-15 stability is largely mechanical (5.2% relative). Disparity headlines swing with threshold, direction flipping by grouping (crude ratios): education 1.37 (>=6d) to 2.48 (=30d), swing 1.80; income 2.50 to 5.53, swing 2.21 [2.03-2.40] conditional on reporting income (~1 in 5 no valid income group); age swing 0.61x opposite; sex 0.95x near-flat; swing partly algebra, sign flip is the finding. Heaping and the >=6 cutoff are prior art, credited; exactly-30 may be a real ceiling, no cutoff is the true one - report >=6/>=14/=30 side by side. Survey indicator, not a diagnosis. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: lung-screening-heaping, long-covid-harmonization (Preliminary; status does not transfer).

```bibtex
@misc{patil2026_brfss_fmd_threshold,
  author = {Patil, Tanmay},
  title = {Frequent mental distress is mostly three answers - 15, 20, or 30 days - and the cutoff can double, shrink, or barely move a disparity ratio [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (brfss-fmd-threshold/), version v0.47.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. BRFSS pooled 2022-2024 (n=1,286,331 valid MENTHLTH; replication 2011-2024, n=6,127,447; design-weighted, Taylor SEs): frequent mental distress (>=14 mentally unhealthy days/30) is mostly three answers - {15, 20, 30} = 83.10% of survey-weighted FMD (SE 0.19pp), exactly 30 = 43.26% (SE 0.25); the 14-day cutoff sits in a valley (p14 0.81% vs p15 3.78%), so 14-vs-15 stability is largely mechanical (5.2% relative). Disparity headlines swing with threshold, direction flipping by grouping (crude ratios): education 1.37 (>=6d) to 2.48 (=30d), swing 1.80; income 2.50 to 5.53, swing 2.21 [2.03-2.40] conditional on reporting income (~1 in 5 no valid income group); age swing 0.61x opposite; sex 0.95x near-flat; swing partly algebra, sign flip is the finding. Heaping and the >=6 cutoff are prior art, credited; exactly-30 may be a real ceiling, no cutoff is the true one - report >=6/>=14/=30 side by side. Survey indicator, not a diagnosis. Preliminary, AI-assisted, not peer-reviewed, no priority claim. Adjacent: lung-screening-heaping, long-covid-harmonization (Preliminary; status does not transfer).},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/brfss-fmd-threshold}
}
```

### `diet-activity-documented-measured` — Preliminary

> Patil, T. (2026). Diet/activity counselling risk-factor pool, documented vs measured: 48.5% documented vs 83.2% measured among 221.27M complete-case adults (NHANES 2021-23), crossed with a 26-document payer census [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`diet-activity-documented-measured/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.47.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Complete-case denominator on every millions figure; documents are not covered lives; brief counselling not claimed gated.

```bibtex
@misc{patil2026_diet_activity_documented_measured,
  author = {Patil, Tanmay},
  title = {Diet/activity counselling risk-factor pool, documented vs measured: 48.5% documented vs 83.2% measured among 221.27M complete-case adults (NHANES 2021-23), crossed with a 26-document payer census [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (diet-activity-documented-measured/), version v0.47.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Complete-case denominator on every millions figure; documents are not covered lives; brief counselling not claimed gated.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/diet-activity-documented-measured}
}
```

### `leipzig-chd-ecg-concentration` — Preliminary

> Patil, T. (2026). Leipzig Heart Center CHD ECG (PhysioNet v1.0.0) use-gate audit: five children are 61% of the beats, most major beat labels are child-only, and the one codable early classification benchmark splits by window [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`leipzig-chd-ecg-concentration/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.48.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. In Leipzig Heart Center ECG-Database v1.0.0 (39 patients, 113,924 annotated beats), the top 5 patients — all children — contribute 61.5% of beats and 61.2% of recording time (effective patient count 12.0/39 by beats; top 5 are 72.8% of child beats); child/adult cohort is perfectly confounded with diagnosis family (SVT vs TOF), 9 of 13 beat labels with >=500 beats are child-only, and 95.3% of child beats sit in child-only labels (80.5% of all beats; 17 of 25 labels). In a structured census of early citing/using works (9 listed, 2 split-codable, no prevalence claim), the one codable classification study split by 2-second window and now states explicitly this was not subject-independent and may be optimistic (Chen et al. v1 already warned qualitatively about category concentration); one preprint split by patient in its cross-patient arm. Header durations total 1,107.02 min vs 1,075.85 claimed; child channel counts 18/19/20, not uniformly 19. Concentration/confounding is not dataset-invalid and nothing here is clinical guidance; unstated split is not misuse.

```bibtex
@misc{patil2026_leipzig_chd_ecg_concentration,
  author       = {Patil, Tanmay},
  title        = {Leipzig Heart Center CHD ECG (PhysioNet v1.0.0) use-gate audit: five children are 61% of the beats, most major beat labels are child-only, and the one codable early classification benchmark splits by window [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (leipzig-chd-ecg-concentration/), version v0.48.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. In Leipzig Heart Center ECG-Database v1.0.0 (39 patients, 113,924 annotated beats), the top 5 patients — all children — contribute 61.5% of beats and 61.2% of recording time (effective patient count 12.0/39 by beats; top 5 are 72.8% of child beats); child/adult cohort is perfectly confounded with diagnosis family (SVT vs TOF), 9 of 13 beat labels with >=500 beats are child-only, and 95.3% of child beats sit in child-only labels (80.5% of all beats; 17 of 25 labels). In a structured census of early citing/using works (9 listed, 2 split-codable, no prevalence claim), the one codable classification study split by 2-second window and now states explicitly this was not subject-independent and may be optimistic (Chen et al. v1 already warned qualitatively about category concentration); one preprint split by patient in its cross-patient arm. Header durations total 1,107.02 min vs 1,075.85 claimed; child channel counts 18/19/20, not uniformly 19. Concentration/confounding is not dataset-invalid and nothing here is clinical guidance; unstated split is not misuse.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/leipzig-chd-ecg-concentration}
}
```

### `maude-jan1-event-date-heap` — Preliminary

> Patil, T. (2026). MAUDE event dates heap on Jan 1 / first-of-month: death-coded composition differs, long lag (openFDA device/event, 2015-2025) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`maude-jan1-event-date-heap/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.49.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. In openFDA device/event (MAUDE, snapshot last_updated 2026-12-09), date_of_event heaps on Jan 1 every year 2015-2025: 0.80-1.69% of dated records, 2.56-5.63x the median day (pooled 189,661/17,378,935 = 1.09%); only date_of_event heaps on Jan 1 (received/report/manufacturer fields 0.01-0.60x). The Jan-1 slice is disproportionately death-coded (1.732% vs 0.595% pooled) and long-lag (median lag 259d vs 28d for Jun 15), but product-code standardization shows the death-coded enrichment is compositional at the Jan-1 mix (expected 3,280 vs 3,284 observed, ratio 1.00; MH OR 1.03) — within product code Jan-1 records are not generally more death-coded, and this is not a device/manufacturer safety ranking. Heap is not fabrication; MAUDE cannot support incidence or causality. Full-text census: 0/3 stated event-date users in a convenience census mention heap handling.

```bibtex
@misc{patil2026_maude_jan1_event_date_heap,
  author       = {Patil, Tanmay},
  title        = {MAUDE event dates heap on Jan 1 / first-of-month: death-coded composition differs, long lag (openFDA device/event, 2015-2025) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (maude-jan1-event-date-heap/), version v0.50.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. In openFDA device/event (MAUDE, snapshot last_updated 2026-12-09), date_of_event heaps on Jan 1 every year 2015-2025: 0.80-1.69% of dated records, 2.56-5.63x the median day (pooled 189,661/17,378,935 = 1.09%); only date_of_event heaps on Jan 1 (received/report/manufacturer fields 0.01-0.60x). The Jan-1 slice is disproportionately death-coded (1.732% vs 0.595% pooled) and long-lag (median lag 259d vs 28d for Jun 15), but product-code standardization shows the death-coded enrichment is compositional at the Jan-1 mix (expected 3,280 vs 3,284 observed, ratio 1.00; MH OR 1.03) — within product code Jan-1 records are not generally more death-coded, and this is not a device/manufacturer safety ranking. Heap is not fabrication; MAUDE cannot support incidence or causality. Full-text census: 0/3 stated event-date users in a convenience census mention heap handling.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/maude-jan1-event-date-heap}
}
```

### `agq030-hay-fever-splice-uptake` — Preliminary

> Patil, T. (2026). AGQ030 hay fever: four routing eras, three denominators, one wording change [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`agq030-hay-fever-splice-uptake/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.50.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: AGQ030 asked of ever-hay-fever only 2005-06 (59.29% among yes/no respondents / 5.99% counting not-asked as not-yes), all age 1+ 2007-12 (14.44-16.80%), current-asthma only 2013-18 (24.50-32.68% / 2.16-3.06%), all age 1+ with told-diagnosis wording 2021-23 (17.98%); purposive census 15 codable (floor met exactly), naive 9/9 classifiable (Wilson 95% CI 70.1-100%; 60.0% of codable), 0 harmonised, 0 acknowledged-only, 6 unstated not counted as misuse, no naive trend receipt; neither coding is a hay-fever trend.

```bibtex
@misc{patil2026_agq030_hay_fever_splice_uptake,
  author = {Patil, Tanmay},
  title = {AGQ030 hay fever: four routing eras, three denominators, one wording change [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (agq030-hay-fever-splice-uptake/), version v0.50.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: AGQ030 asked of ever-hay-fever only 2005-06 (59.29% among yes/no respondents / 5.99% counting not-asked as not-yes), all age 1+ 2007-12 (14.44-16.80%), current-asthma only 2013-18 (24.50-32.68% / 2.16-3.06%), all age 1+ with told-diagnosis wording 2021-23 (17.98%); purposive census 15 codable (floor met exactly), naive 9/9 classifiable (Wilson 95% CI 70.1-100%; 60.0% of codable), 0 harmonised, 0 acknowledged-only, 6 unstated not counted as misuse, no naive trend receipt; neither coding is a hay-fever trend.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/agq030-hay-fever-splice-uptake}
}
```

### `single-dose-vial-discard-statement` — Preliminary

> Patil, T. (2026). Single-dose vial discard statements in current US prescription label documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`single-dose-vial-discard-statement/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.51.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 191/1,923 (9.9%) Rx original-packager label documents eff. 2024-2026 presenting a single-dose vial carry no discard/single-use instruction in core fields, MedGuide, or PDP transcription (whole-label floor 9.0%; SDV-only 9.1%). Discordance with FDA Oct 2018 nonbinding guidance only, not noncompliance. Documents, not drugs/vials/patients; carton-image spot-check owed. Not clinical guidance.

```bibtex
@misc{patil2026_single_dose_vial_discard_statement,
  author       = {Patil, Tanmay},
  title        = {Single-dose vial discard statements in current US prescription label documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (single-dose-vial-discard-statement/), version v0.51.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 191/1,923 (9.9%) Rx original-packager label documents eff. 2024-2026 presenting a single-dose vial carry no discard/single-use instruction in core fields, MedGuide, or PDP transcription (whole-label floor 9.0%; SDV-only 9.1%). Discordance with FDA Oct 2018 nonbinding guidance only, not noncompliance. Documents, not drugs/vials/patients; carton-image spot-check owed. Not clinical guidance.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/single-dose-vial-discard-statement}
}
```

### `sulfonamide-cross-allergy-discordance` — Preliminary

> Patil, T. (2026). Non-antibiotic sulfonamide cross-allergy warnings in US label documents: persistence and within-class discordance [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`sulfonamide-cross-allergy-discordance/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.53.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Deduped census eff. 2024-2026, original-packager stratum: loop diuretics furosemide 24/33 and bumetanide 22/23 warn while torsemide 0/5 is silent; celecoxib 31/31 and acetazolamide 33/33 contraindication-grade vs sumatriptan 0/29 silent. Updates Ghimire 2013, not a discovery claim. Documents, not drugs/patients; thin denominators flagged; SCAR carve-out, allergist adjudication owed. Not clinical guidance, no rechallenge advice.

```bibtex
@misc{patil2026_sulfonamide_cross_allergy_discordance,
  author       = {Patil, Tanmay},
  title        = {Non-antibiotic sulfonamide cross-allergy warnings in US label documents: persistence and within-class discordance [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (sulfonamide-cross-allergy-discordance/), version v0.53.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Deduped census eff. 2024-2026, original-packager stratum: loop diuretics furosemide 24/33 and bumetanide 22/23 warn while torsemide 0/5 is silent; celecoxib 31/31 and acetazolamide 33/33 contraindication-grade vs sumatriptan 0/29 silent. Updates Ghimire 2013, not a discovery claim. Documents, not drugs/patients; thin denominators flagged; SCAR carve-out, allergist adjudication owed. Not clinical guidance, no rechallenge advice.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/sulfonamide-cross-allergy-discordance}
}
```

### `ira-did-fragility` — Preliminary

> Patil, T. (2026). IRA cost-related nonadherence: fragility audit and 2025 NHIS extension in declared reconstructions [Preliminary, not peer-reviewed; AI-assisted] (`ira-did-fragility/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records, version v0.53.0. Also: Independent rerun exact all 37 specs; claims/attacker audits applied; supplement retrieval open gate.

### `ctgov-multicenter-title-locations` — Preliminary

> Patil, T. (2026). "Multicenter" in the official title, ≤1 listed location (ClinicalTrials.gov) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-multicenter-title-locations/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.54.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 1,289/4,511 (28.57%) of completed interventional trials starting 2020-2025 with a multicenter title (four captured spellings) list ≤1 location at the 2026-12-30 snapshot; multicenter-titled trials are 6.05% of the completed population and the flagged 1,289 are 1.73% of it, so the conditional denominator must travel with the headline. Discordance between two record fields only — it does not show which field is wrong (title overclaim vs location-list under-listing unresolved; two independent hand codings n=150 each found explicit multiple-site text in 15.07% weighted / 16.00% of sampled flagged records, a floor not a bound). Concentrated without posted results (37.29% vs 6.94% with results; association, confounded). Never false multicenter claims, non-compliance, or sponsor misconduct. Independent rerun exact; attacker 20.5/30.

```bibtex
@misc{patil2026_ctgov_multicenter_title_locations,
  author       = {Patil, Tanmay},
  title        = {"Multicenter" in the official title, ≤1 listed location (ClinicalTrials.gov) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-multicenter-title-locations/), version v0.54.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 1,289/4,511 (28.57%) of completed interventional trials starting 2020-2025 with a multicenter title (four captured spellings) list ≤1 location at the 2026-12-30 snapshot; multicenter-titled trials are 6.05% of the completed population and the flagged 1,289 are 1.73% of it, so the conditional denominator must travel with the headline. Discordance between two record fields only — it does not show which field is wrong (title overclaim vs location-list under-listing unresolved; two independent hand codings n=150 each found explicit multiple-site text in 15.07% weighted / 16.00% of sampled flagged records, a floor not a bound). Concentrated without posted results (37.29% vs 6.94% with results; association, confounded). Never false multicenter claims, non-compliance, or sponsor misconduct. Independent rerun exact; attacker 20.5/30.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-multicenter-title-locations}
}
```

### `lactose-galactose-warning` — Preliminary

> Patil, T. (2026). Galactose-intolerance warning language in US oral drug labels listing lactose: a label-document census [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`lactose-galactose-warning/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.55.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. Among 2,864 modern (effective 2024-2026) original-packager US prescription oral label documents whose description lists lactose (lactulose-active excluded; documents, not drugs or patients), 38 (1.3%) mention galactose in warnings/contraindications/precautions and 18 (0.6%, hand-adjudicated) state a lactose amount. For the rare hereditary conditions the EU annex names at zero threshold (galactose intolerance, total lactase deficiency, glucose-galactose malabsorption; not common lactose intolerance), US labeling usually neither warns nor states the dose. No US mandate found (search-bounded; >5 g/day antacid milk-allergy statement excepted), so absence is not noncompliance. No metabolic adjudication has been done; clinical significance at real doses is unjudged.

```bibtex
@misc{patil2026_lactose_galactose_warning,
  author       = {Patil, Tanmay},
  title        = {Galactose-intolerance warning language in US oral drug labels listing lactose: a label-document census [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (lactose-galactose-warning/), version v0.55.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Among 2,864 modern (effective 2024-2026) original-packager US prescription oral label documents whose description lists lactose (lactulose-active excluded; documents, not drugs or patients), 38 (1.3%) mention galactose in warnings/contraindications/precautions and 18 (0.6%, hand-adjudicated) state a lactose amount. For the rare hereditary conditions the EU annex names at zero threshold (galactose intolerance, total lactase deficiency, glucose-galactose malabsorption; not common lactose intolerance), US labeling usually neither warns nor states the dose. No US mandate found (search-bounded; >5 g/day antacid milk-allergy statement excepted), so absence is not noncompliance. No metabolic adjudication has been done; clinical significance at real doses is unjudged.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/lactose-galactose-warning}
}
```

### `aqi-breakpoint-restatement` — Preliminary

Plain text:

> Patil, T. (2026). Labels, not air: PM2.5 AQI breakpoint restatement in EPA AirData history [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`aqi-breakpoint-restatement/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.56.0 (cite the commit you read). 15.08% of 177,542 monitored PM2.5 county-days in 2019 (15.97% of 200,832 in 2023) change AQI category under EPA's documented 2024 breakpoints applied to history; 18.66%/18.74% of population-weighted person-days. Documented mechanism, labels not concentrations, orange USG boundary unmoved, monitored counties only; four-pollutant variant 12.79%/13.39% on PM county-days. Not an EPA-error or air-quality-trend claim.

```bibtex
@misc{patil2026_aqi_breakpoint_restatement,
  author = {Patil, Tanmay},
  title = {Labels, not air: PM2.5 AQI breakpoint restatement in EPA AirData history [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (aqi-breakpoint-restatement/), version v0.56.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. 15.08% of 177,542 monitored PM2.5 county-days in 2019 (15.97% of 200,832 in 2023) change AQI category under EPA's documented 2024 breakpoints applied to history; 18.66%/18.74% of population-weighted person-days. Documented mechanism, labels not concentrations, orange USG boundary unmoved, monitored counties only; four-pollutant variant 12.79%/13.39% on PM county-days. Not an EPA-error or air-quality-trend claim.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/aqi-breakpoint-restatement}
}
```

### `polysorbate-vaccine-own-naming` — Preliminary

> Patil, T. (2026). Polysorbate own-naming in contraindications and warnings of US vaccine labels: a label-document census [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`polysorbate-vaccine-own-naming/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.57.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. In a DailyMed name-search frame of 57 original-packager US vaccine label documents (54 brands; documents, not doses or patients), the 25 polysorbate-containing documents never name polysorbate in Contraindications/Warnings/Precautions (0/25) - but 22/25 carry generic any-component allergy language in those sections and 22/25 state the polysorbate amount elsewhere, while yeast (5/25) and neomycin (4/25) are own-named in the same sections. Against EU zero-threshold parenteral policy text (2024 annex entry, phased implementation) this is a naming-placement asymmetry only: no US own-naming mandate found (search-bounded; 21 CFR 610.61 can be met via the enclosed circular), so it is not noncompliance. No allergist adjudication has been done.

```bibtex
@misc{patil2026_polysorbate_vaccine_own_naming,
  author       = {Patil, Tanmay},
  title        = {Polysorbate own-naming in contraindications and warnings of US vaccine labels: a label-document census [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (polysorbate-vaccine-own-naming/), version v0.57.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. In a DailyMed name-search frame of 57 original-packager US vaccine label documents (54 brands; documents, not doses or patients), the 25 polysorbate-containing documents never name polysorbate in Contraindications/Warnings/Precautions (0/25) - but 22/25 carry generic any-component allergy language in those sections and 22/25 state the polysorbate amount elsewhere, while yeast (5/25) and neomycin (4/25) are own-named in the same sections. Against EU zero-threshold parenteral policy text (2024 annex entry, phased implementation) this is a naming-placement asymmetry only: no US own-naming mandate found (search-bounded; 21 CFR 610.61 can be met via the enclosed circular), so it is not noncompliance. No allergist adjudication has been done.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/polysorbate-vaccine-own-naming}
}
```

### `epa-sdwis-join-multiplicity` — Preliminary

Plain text:

> Patil, T. (2026). Counting rows in EPA drinking-water file overstates violations 2.9 times, unevenly by state (2026Q3 file) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`epa-sdwis-join-multiplicity/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. 15,550,611 rows vs 5,417,898 unique violations, naive 2.87x; blank-ID enforcement-only rows 1,005,694; state factors 1.18-5.25x. Join artifact, not EPA miscounting. Independent rerun exact.

```bibtex
@misc{patil2026_epa_sdwis_join_multiplicity,
  author = {Patil, Tanmay},
  title = {Counting rows in EPA drinking-water file overstates violations 2.9 times, unevenly by state (2026Q3 file) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (epa-sdwis-join-multiplicity/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. 15,550,611 rows vs 5,417,898 unique violations, naive 2.87x; blank-ID enforcement-only rows 1,005,694; state factors 1.18-5.25x. Join artifact, not EPA miscounting. Independent rerun exact.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/epa-sdwis-join-multiplicity}
}
```

### `wuenic-mcv-dropout` — Preliminary

Plain text:

> Patil, T. (2026). Same-year measles dropout in WUENIC is negative in 12 percent of country-years, a schedule-age artifact [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil)] (`wuenic-mcv-dropout/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (cite the commit you read). Preliminary. MCV2>MCV1 in 212/1,771 country-years (12.0%, 6.0% of births), 27.6% where MCV2 scheduled age 6+. Artifact, not coverage error; Peck/Yilmaz own mechanism. Independent rerun exact.

```bibtex
@misc{patil2026_wuenic_mcv_dropout,
  author = {Patil, Tanmay},
  title = {Same-year measles dropout in WUENIC is negative in 12 percent of country-years, a schedule-age artifact [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (wuenic-mcv-dropout/) (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Preliminary. MCV2>MCV1 in 212/1,771 country-years (12.0%, 6.0% of births), 27.6% where MCV2 scheduled age 6+. Artifact, not coverage error; Peck/Yilmaz own mechanism. Independent rerun exact.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/wuenic-mcv-dropout}
}
```

### `paq-domain-format-splice` — Preliminary

> Patil, T. (2026). NHANES physical-activity construct splice 2021: trend sign is construct-chosen (adults ≥18, 2017–2023) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`paq-domain-format-splice/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.59.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. NHANES adult activity changed construct Aug 2021–Aug 2023 (GPAQ work+transport+leisure, typical week, ≥10-min bouts → leisure-only NHIS-style frequency×minutes, no bout rule). Meeting ≥150 moderate-equivalent min/week, adults ≥18, interview-weighted: all-domain 2017–18 67.39% (n=5,804) → leisure-only new-format 2021–23 54.75% (n=8,031) is a naive −12.64pp splice, while leisure-restricted both eras 38.11% (n=5,846) → 54.75% is +16.64pp and format-inconsistent; neither contrast estimates true behaviour change — the trend sign is construct-chosen. Search-derived census of papers pooling across the break: 21 codable, 16 classifiable, naive 7/16 = 43.8% of classifiable (33.3% of codable), harmonised 7, acknowledged-only 2, unstated 5 (unstated ≠ misuse); original 16 second-coded 15/16 agreement. Independent fresh-CDC rerun exact pre-2021, headline under missing-excluded handling; reproduce FULL. Attacker 20/30 conditional. No first/priority claim; Whitfield/NHIS/Kaggle prior art credited.

```bibtex
@misc{patil2026_paq_domain_format_splice,
  author       = {Patil, Tanmay},
  title        = {NHANES physical-activity construct splice 2021: trend sign is construct-chosen (adults ≥18, 2017–2023) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (paq-domain-format-splice/), version v0.60.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. NHANES adult activity changed construct Aug 2021–Aug 2023 (GPAQ work+transport+leisure, typical week, ≥10-min bouts → leisure-only NHIS-style frequency×minutes, no bout rule). Meeting ≥150 moderate-equivalent min/week, adults ≥18, interview-weighted: all-domain 2017–18 67.39% (n=5,804) → leisure-only new-format 2021–23 54.75% (n=8,031) is a naive −12.64pp splice, while leisure-restricted both eras 38.11% (n=5,846) → 54.75% is +16.64pp and format-inconsistent; neither contrast estimates true behaviour change — the trend sign is construct-chosen. Search-derived census of papers pooling across the break: 21 codable, 16 classifiable, naive 7/16 = 43.8% of classifiable (33.3% of codable), harmonised 7, acknowledged-only 2, unstated 5 (unstated ≠ misuse); original 16 second-coded 15/16 agreement. Independent fresh-CDC rerun exact pre-2021, headline under missing-excluded handling; reproduce FULL. Attacker 20/30 conditional. No first/priority claim; Whitfield/NHIS/Kaggle prior art credited.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/paq-domain-format-splice}
}
```

### `medrxiv-linkage-decay` — Preliminary

> Patil, T. (2026). medRxiv published-field linkage completeness fell after 2022: about half to two-thirds of the apparent 2021-2023 drop is missing links [Preliminary, not peer-reviewed; AI-assisted] (`medrxiv-linkage-decay/`). Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records, version v0.59.0. Also: Census rerun exact, validation fresh-seed linkage ~51%, hand adjudication 21 definite/1 questionable/0 clear FP of 22 resolved.

### `places-access2-county-crude` — Preliminary

> Patil, T. (2026). Preliminary: CDC PLACES county uninsured (ACCESS2) crude prevalence sits 3.149 percentage points below its age-adjusted value in the 2024 release only — a one-release anomaly, cause not established (pulled 2026-12-30) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`places-access2-county-crude/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.60.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Also: CDC PLACES ACCESS2 county crude anomaly in the 2024 release (cause not established; unweighted county means; county-file-specific as far as checked).

```bibtex
@misc{patil2026_places_access2_county_crude,
  author = {Patil, Tanmay},
  title = {Preliminary: CDC PLACES county uninsured (ACCESS2) crude prevalence sits 3.149 percentage points below its age-adjusted value in the 2024 release only — a one-release anomaly, cause not established (pulled 2026-12-30) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (places-access2-county-crude/), version v0.60.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Also: CDC PLACES ACCESS2 county crude anomaly in the 2024 release (cause not established; unweighted county means; county-file-specific as far as checked).},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/places-access2-county-crude}
}
```

### `arthritis-type-code-swap` — Preliminary

> Patil, T. (2026). NHANES arthritis type: the 1/2 code swap in 2011 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`arthritis-type-code-swap/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.61.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. NHANES arthritis type reversed codes in 2011 (pre-2011 1=RA/2=OA; 2011+ 1=OA/2=RA, order flip and longer OA label bundled). Naive code-1 adult share 3.85% (2009–10) → 11.34% (2011–12) is manufactured; harmonised RA flat 3.85% → 3.62%; harmonised OA age-adjusted 9.26% → 12.03% as don't-know falls 8.40% → 5.90%, so OA change is bounded +0.27 to +2.77pp, not a point trend. Census of 32 codable papers pooling across 2011: stated definitions naive 15, harmonised 1, acknowledged-only 2, unstated 14 — 15/16 classifiable (93.8%) naive as stated in a variable-naming-enriched frame, not misuse prevalence, unstated ≠ misuse. Signature audit of the 15 naive-stated papers: 1 proven implemented swap (exact count match), 5 lean swap including one 3-paper duplicate cohort, 5 strong correct, 2 lean correct, 2 indeterminate — implemented range 1–6/15 papers, correct majority, harm minority but real. Dual-coding 32/32 (blind imperfect, disclosed); fresh-download rerun MATCH headline cells. Attacker 22/30 with evidenced flips. No discovery claim; CDC footnote/Foster/Fu prior art credited.

```bibtex
@misc{patil2026_arthritis_type_code_swap,
  author       = {Patil, Tanmay},
  title        = {NHANES arthritis type: the 1/2 code swap in 2011 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (arthritis-type-code-swap/), version v0.62.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. NHANES arthritis type reversed codes in 2011 (pre-2011 1=RA/2=OA; 2011+ 1=OA/2=RA, order flip and longer OA label bundled). Naive code-1 adult share 3.85% (2009–10) → 11.34% (2011–12) is manufactured; harmonised RA flat 3.85% → 3.62%; harmonised OA age-adjusted 9.26% → 12.03% as don't-know falls 8.40% → 5.90%, so OA change is bounded +0.27 to +2.77pp, not a point trend. Census of 32 codable papers pooling across 2011: stated definitions naive 15, harmonised 1, acknowledged-only 2, unstated 14 — 15/16 classifiable (93.8%) naive as stated in a variable-naming-enriched frame, not misuse prevalence, unstated ≠ misuse. Signature audit of the 15 naive-stated papers: 1 proven implemented swap (exact count match), 5 lean swap including one 3-paper duplicate cohort, 5 strong correct, 2 lean correct, 2 indeterminate — implemented range 1–6/15 papers, correct majority, harm minority but real. Dual-coding 32/32 (blind imperfect, disclosed); fresh-download rerun MATCH headline cells. Attacker 22/30 with evidenced flips. No discovery claim; CDC footnote/Foster/Fu prior art credited.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/arthritis-type-code-swap}
}
```

### `svi-zero-tie-percentile-floor` — Preliminary

> Patil, T. (2026). Preliminary: CDC SVI zero-tie percentile floor — 46.20% of ranked tracts sit at percentile 0 for published EP_MOBILE = 0.0%, and 4,545 of 83,342 tracts change overall quartile under the zero-groups-only midrank counterfactual (SVI 2022 national tract ranking, checked 2026-12-30) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`svi-zero-tie-percentile-floor/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.62.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Also: SVI zero-tie percentile floor re-use audit (zero-groups-only midrank counterfactual, not a correction; national tract ranking, SVI 2022).

```bibtex
@misc{patil2026_svi_zero_tie_percentile_floor,
  author = {Patil, Tanmay},
  title = {Preliminary: CDC SVI zero-tie percentile floor — 46.20% of ranked tracts sit at percentile 0 for published EP_MOBILE = 0.0%, and 4,545 of 83,342 tracts change overall quartile under the zero-groups-only midrank counterfactual (SVI 2022 national tract ranking, checked 2026-12-30) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (svi-zero-tie-percentile-floor/), version v0.62.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Also: SVI zero-tie percentile floor re-use audit (zero-groups-only midrank counterfactual, not a correction; national tract ranking, SVI 2022).},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/svi-zero-tie-percentile-floor}
}
```

### `ctgov-outcome-tier-not-posted` — Preliminary

> Patil, T. (2026). Empty outcome shells inside posted ClinicalTrials.gov results, by outcome tier [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-outcome-tier-not-posted/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.63.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Headline is the stale secondary leg: 3,984 NOT_POSTED secondary outcomes (0.90% of 441,049 secondary outcomes, 34.5% of secondary shells, 1,078 trials = 1.40%) in completed trials with results first posted pre-2024 and no anticipated posting date. Tier shell rates: primary 341/174,881 = 0.20%, secondary 11,541/441,049 = 2.62%, other pre-specified 7,763/28,954 = 26.81% (optional reporting, context only). Legs A+C+D+D2 = 52.4% are prestated-rule exclusions. Hand-coding of the 4,405 completed/pre-2024 stale pool (including dated shells, not leg E alone): unexplained 146/160 = 91.3%, second-coder replication 110/120 = 91.7%. NOT_POSTED does not show suppression, non-compliance, switching, or never-collected; applicability not determined, no compliance rate follows. Independent fresh-download rerun MATCH exact headline cells; attacker 20/30 headline-conditional. No first/priority claim; PRS operational use credited.

```bibtex
@misc{patil2026_ctgov_outcome_tier_not_posted,
  author       = {Patil, Tanmay},
  title        = {Empty outcome shells inside posted ClinicalTrials.gov results, by outcome tier [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-outcome-tier-not-posted/), version v0.63.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Headline is the stale secondary leg: 3,984 NOT_POSTED secondary outcomes (0.90% of 441,049 secondary outcomes, 34.5% of secondary shells, 1,078 trials = 1.40%) in completed trials with results first posted pre-2024 and no anticipated posting date. Tier shell rates: primary 341/174,881 = 0.20%, secondary 11,541/441,049 = 2.62%, other pre-specified 7,763/28,954 = 26.81% (optional reporting, context only). Legs A+C+D+D2 = 52.4% are prestated-rule exclusions. Hand-coding of the 4,405 completed/pre-2024 stale pool (including dated shells, not leg E alone): unexplained 146/160 = 91.3%, second-coder replication 110/120 = 91.7%. NOT_POSTED does not show suppression, non-compliance, switching, or never-collected; applicability not determined, no compliance rate follows. Independent fresh-download rerun MATCH exact headline cells; attacker 20/30 headline-conditional. No first/priority claim; PRS operational use credited.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-outcome-tier-not-posted}
}
```

### `statin-pregnancy-contraindication-persistence` — Preliminary

> Patil, T. (2026). Statin pregnancy contraindication persistence: a decomposition [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`statin-pregnancy-contraindication-persistence/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.64.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. 195/747 single-ingredient statin label documents (openFDA snapshot 2026-12-29; 195/743 content-bearing) still list pregnancy in Contraindications ~5.5 years after FDA *requested* removal (2021-07-20, no deadline stated in the Drug Safety Communication; FDA still advises most pregnant patients to stop) — label-text persistence, never noncompliance: 184/195 are structurally repackager/relabeler documents (11 original-packager; 37 normalized whole-Contraindications texts; 35 ANDA numbers), and lovastatin tablets (55/55 documents, 70/70 NDC-listed product rows) and fluvastatin capsules (7/7, 9/9) have no updated immediate-release document in the census, while extended-release counterparts updated (Altoprev ER marketing ended 2025-11-30). "Listed" = NDC-Directory-listed 2026-12-30, not dispensing volume.

```bibtex
@misc{patil2026_statin_pregnancy_contraindication_persistence,
  author       = {Patil, Tanmay},
  title        = {Statin pregnancy contraindication persistence: a decomposition [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (statin-pregnancy-contraindication-persistence/), version v0.64.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 195/747 single-ingredient statin label documents (openFDA snapshot 2026-12-29; 195/743 content-bearing) still list pregnancy in Contraindications ~5.5 years after FDA *requested* removal (2021-07-20, no deadline stated in the Drug Safety Communication; FDA still advises most pregnant patients to stop) — label-text persistence, never noncompliance: 184/195 are structurally repackager/relabeler documents (11 original-packager; 37 normalized whole-Contraindications texts; 35 ANDA numbers), and lovastatin tablets (55/55 documents, 70/70 NDC-listed product rows) and fluvastatin capsules (7/7, 9/9) have no updated immediate-release document in the census, while extended-release counterparts updated (Altoprev ER marketing ended 2025-11-30). "Listed" = NDC-Directory-listed 2026-12-30, not dispensing volume.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/statin-pregnancy-contraindication-persistence}
}
```

### `step-therapy-exception-denials` — Preliminary

> Patil, T. (2026). Step-therapy exception requests: what regulators counted in Virginia and Massachusetts [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`step-therapy-exception-denials/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.65.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Virginia HD10 2026 executive summary (2023-2025 pooled, exact denominator not stated, >100,000 requests): 33,722 denied, about 31% across surveyed specialties; 1,473 appealed (4.37% of denied), 750 reversed (50.9% of appeals). Massachusetts DRAFT Oct 2026 (accepted as final Oct 9 but still labeled DRAFT; 14 carriers, non-uniform definition): 2024 22,240/64,972 not authorized (34.2%), appeals 5.7%; 2025 39,586/111,148 (35.6%), appeals 11.0%, 42.8% medical/surgical authorized on appeal as reported. Combined count only with period decomposition (VA 2023-2025 + MA 2024 + MA 2025 = 95,548 denied/not-authorized requests); no pooled rate, requests not patients, state-regulated fully-insured only (Virginia scope inference), replication directional only. Coded 21-state subset (11 template families; California may-include, Connecticut boundary, some codings unresolved): annual exception reporting coded yes only Kentucky and Massachusetts; Virginia was a one-off data call; no third denominated state aggregate found 2026-12-30. Aggregates cannot prove statutory non-compliance (no denial-reason/timeliness coding). Independent rerun MATCH; attacker 20/30 conditional at documents-not-lives cap. Audit/synthesis, no discovery claim; regulators and Aimed Alliance credited.

```bibtex
@misc{patil2026_step_therapy_exception_denials,
  author       = {Patil, Tanmay},
  title        = {Step-therapy exception requests: what regulators counted in Virginia and Massachusetts [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (step-therapy-exception-denials/), version v0.65.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Virginia HD10 2026 executive summary (2023-2025 pooled, exact denominator not stated, >100,000 requests): 33,722 denied, about 31% across surveyed specialties; 1,473 appealed (4.37% of denied), 750 reversed (50.9% of appeals). Massachusetts DRAFT Oct 2026 (accepted as final Oct 9 but still labeled DRAFT; 14 carriers, non-uniform definition): 2024 22,240/64,972 not authorized (34.2%), appeals 5.7%; 2025 39,586/111,148 (35.6%), appeals 11.0%, 42.8% medical/surgical authorized on appeal as reported. Combined count only with period decomposition (VA 2023-2025 + MA 2024 + MA 2025 = 95,548 denied/not-authorized requests); no pooled rate, requests not patients, state-regulated fully-insured only (Virginia scope inference), replication directional only. Coded 21-state subset (11 template families; California may-include, Connecticut boundary, some codings unresolved): annual exception reporting coded yes only Kentucky and Massachusetts; Virginia was a one-off data call; no third denominated state aggregate found 2026-12-30. Aggregates cannot prove statutory non-compliance (no denial-reason/timeliness coding). Independent rerun MATCH; attacker 20/30 conditional at documents-not-lives cap. Audit/synthesis, no discovery claim; regulators and Aimed Alliance credited.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/step-therapy-exception-denials}
}
```

### `vaccine-syncope-observation` — Preliminary

> Patil, T. (2026). Vaccine labels name fainting (syncope) but almost never say to observe for 15 minutes — a three-document divergence [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`vaccine-syncope-observation/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.66.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Three-document divergence, Preliminary, US only, 2026-12-30 snapshot: marketed-sensitivity label documents named syncope 55/72 (47 warnings-template, 8 postmarketing-only) but timed 15-minute observation instruction 1/72 (Gardasil 9, FDA-requested Merck text 2009); 54/55 named without timed, most carrying untimed 'procedures should be in place' template (10 labeler names — template effective-n, not independent omissions). Adolescent platform 9/9 named, 1/9 timed; broad youth sensitivity 27/29, 1/29. Current VISs 28/34 faint-named, 0/34 timed (present through 2018 editions, absent 2019 onward checked). Immunize.org standing-order templates checked 8/8 carry timed sentence verbatim. ACIP 'should consider' external standard, CDC guidance quoted separately, no generally applicable FDA mandate found; absence is not noncompliance or harm; documents are not practice. Independent rerun MATCH; attacker 20/30 after evidenced flip conditions (documents-only ceiling). No first/discovery claim; 2009 only-HPV-label prior art credited.

```bibtex
@misc{patil2026_vaccine_syncope_observation,
  author       = {Patil, Tanmay},
  title        = {Vaccine labels name fainting (syncope) but almost never say to observe for 15 minutes — a three-document divergence [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (vaccine-syncope-observation/), version v0.67.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Three-document divergence, Preliminary, US only, 2026-12-30 snapshot: marketed-sensitivity label documents named syncope 55/72 (47 warnings-template, 8 postmarketing-only) but timed 15-minute observation instruction 1/72 (Gardasil 9, FDA-requested Merck text 2009); 54/55 named without timed, most carrying untimed 'procedures should be in place' template (10 labeler names — template effective-n, not independent omissions). Adolescent platform 9/9 named, 1/9 timed; broad youth sensitivity 27/29, 1/29. Current VISs 28/34 faint-named, 0/34 timed (present through 2018 editions, absent 2019 onward checked). Immunize.org standing-order templates checked 8/8 carry timed sentence verbatim. ACIP 'should consider' external standard, CDC guidance quoted separately, no generally applicable FDA mandate found; absence is not noncompliance or harm; documents are not practice. Independent rerun MATCH; attacker 20/30 after evidenced flip conditions (documents-only ceiling). No first/discovery claim; 2009 only-HPV-label prior art credited.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/vaccine-syncope-observation}
}
```

### `noaa-storm-events-join-deletion` — Preliminary

> Patil, T. (2026). NOAA Storm Events — an inner join to the locations file deletes most recorded deaths (sampled years 2007–2025) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`noaa-storm-events-join-deletion/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.67.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: See also the grain/join records grouped in Theme 3 of themes.md.

```bibtex
@misc{patil2026_noaa_storm_events_join_deletion,
  author = {Patil, Tanmay},
  title = {NOAA Storm Events — an inner join to the locations file deletes most recorded deaths (sampled years 2007–2025) [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (noaa-storm-events-join-deletion/), version v0.67.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: See also the grain/join records grouped in Theme 3 of themes.md.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/noaa-storm-events-join-deletion}
}
```

### `ctgov-lead-sponsor-name-fragmentation` — Preliminary

> Patil, T. (2026). ClinicalTrials.gov lead-sponsor names: historical fragmentation in all-time raw-name tables, no public registry/AACT sponsor entity identifier [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-lead-sponsor-name-fragmentation/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.68.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. All-time raw-name grouping splits the Novartis corporate group ("Novartis Pharmaceuticals" 2,735 + "Novartis" 714 = 3,449 named-fragment subtotal, largest fragment 79.3% of that subtotal and at most 75.0% of the 3,646 search universe) because ClinicalTrials.gov has no public registry/AACT sponsor entity identifier (name + agency class only; canonical IDs are proprietary downstream) — historical scope inseparable: fragment share 51.8% of dated starts before 2010, 2.1% in 2024, 0% in 2025–26, within-2024 control flat (8,562 raw vs about 8,552–8,556 normalized distinct names, industry top-12 identical), known/vendor-solved problem, subsidiary/historical rollups are labelled analyst choices in a sensitivity table (never same-legal-entity claims), 53,398 distinct raw names is context (mostly legitimately distinct sponsors), and the live consequence is a disclosed-design blog league table splitting the two Novartis names (ConductScience ranks 5/13 by total trials).

```bibtex
@misc{patil2026_ctgov_lead_sponsor_name_fragmentation,
  author       = {Patil, Tanmay},
  title        = {ClinicalTrials.gov lead-sponsor names: historical fragmentation in all-time raw-name tables, no public registry/AACT sponsor entity identifier [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-lead-sponsor-name-fragmentation/), version v0.68.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. All-time raw-name grouping splits the Novartis corporate group ("Novartis Pharmaceuticals" 2,735 + "Novartis" 714 = 3,449 named-fragment subtotal, largest fragment 79.3% of that subtotal and at most 75.0% of the 3,646 search universe) because ClinicalTrials.gov has no public registry/AACT sponsor entity identifier (name + agency class only; canonical IDs are proprietary downstream) — historical scope inseparable: fragment share 51.8% of dated starts before 2010, 2.1% in 2024, 0% in 2025–26, within-2024 control flat (8,562 raw vs about 8,552–8,556 normalized distinct names, industry top-12 identical), known/vendor-solved problem, subsidiary/historical rollups are labelled analyst choices in a sensitivity table (never same-legal-entity claims), 53,398 distinct raw names is context (mostly legitimately distinct sponsors), and the live consequence is a disclosed-design blog league table splitting the two Novartis names (ConductScience ranks 5/13 by total trials).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-lead-sponsor-name-fragmentation}
}
```

### `alternative-funding-program-erisa-split` — Preliminary

> Patil, T. (2026). Alternative funding programs (AFP): enacted alter-terms laws in Indiana, Maryland, and New Jersey plus a Texas advisory reach state-regulated insurance/PBM conduct, not self-funded ERISA plan design [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`alternative-funding-program-erisa-split/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.69.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, 2026-12-30, documents and employer counts are not covered lives: enacted alter-terms prohibitions in Indiana (PBM-only, IC 27-1-24.5-27.7(e)), Maryland (terminates 2029-07-01), and New Jersey (self-insured excluded) — none names AFPs, scopes differ — plus Texas AG advisory KP-0555 (non-ERISA, assumed facts) constrain AFP-style coverage alteration only in state-regulated insurance/PBM conduct, not self-funded ERISA plan design (67% of covered workers in self-funded plans, worker share not lives). Vanderbilt receipt, two unreconciled variants never averaged or ranged: cohort 260/500 access 83% vs 95%, median 32 vs 8 days (trade-press); poster 299/547 access 86% vs 97%, median 33 vs 9 days; association not causation, no adjusted estimates, not peer-reviewed full text. AFP exposure in lives unknown; 8-14M figures are illustrative scenarios, not bounds. Attacker 20/30 conditional (documents/respondents-not-lives cap); claims fixes applied in publish lane including Indiana/Maryland enacted-text correction. No first/discovery claim; mechanism, receipt, and state census prior art credited.

```bibtex
@misc{patil2026_alternative_funding_program_erisa_split,
  author       = {Patil, Tanmay},
  title        = {Alternative funding programs (AFP): enacted alter-terms laws in Indiana, Maryland, and New Jersey plus a Texas advisory reach state-regulated insurance/PBM conduct, not self-funded ERISA plan design [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (alternative-funding-program-erisa-split/), version v0.69.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, 2026-12-30, documents and employer counts are not covered lives: enacted alter-terms prohibitions in Indiana (PBM-only, IC 27-1-24.5-27.7(e)), Maryland (terminates 2029-07-01), and New Jersey (self-insured excluded) — none names AFPs, scopes differ — plus Texas AG advisory KP-0555 (non-ERISA, assumed facts) constrain AFP-style coverage alteration only in state-regulated insurance/PBM conduct, not self-funded ERISA plan design (67% of covered workers in self-funded plans, worker share not lives). Vanderbilt receipt, two unreconciled variants never averaged or ranged: cohort 260/500 access 83% vs 95%, median 32 vs 8 days (trade-press); poster 299/547 access 86% vs 97%, median 33 vs 9 days; association not causation, no adjusted estimates, not peer-reviewed full text. AFP exposure in lives unknown; 8-14M figures are illustrative scenarios, not bounds. Attacker 20/30 conditional (documents/respondents-not-lives cap); claims fixes applied in publish lane including Indiana/Maryland enacted-text correction. No first/discovery claim; mechanism, receipt, and state census prior art credited.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/alternative-funding-program-erisa-split}
}
```

### `physionet-records-index-integrity` — Preliminary

> Patil, T. (2026). PhysioNet RECORDS index integrity: 15,421 duplicate and 6,489 hard-unresolved entries among 339,086 entries in 149 projects [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`physionet-records-index-integrity/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.70.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. 149 of 324 API dua=false latest-version projects ship top-level RECORDS (339,086 entries, 2026-12-30): 15,421 duplicate-extra entries in 3 projects (grabmyo lists all 15,351 records twice) and 6,489 hard-unresolved entries in 8 projects excluding the credited PTB-XL fused line (6,490/9 incl.); most hard entries have a shipped counterpart under a different path, at least 140 have none. Index integrity only — not data invalidity, no priority claim.

```bibtex
@misc{patil2026_physionet_records_index_integrity,
  author       = {Patil, Tanmay},
  title        = {PhysioNet RECORDS index integrity: 15,421 duplicate and 6,489 hard-unresolved entries among 339,086 entries in 149 projects [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (physionet-records-index-integrity/), version v0.71.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 149 of 324 API dua=false latest-version projects ship top-level RECORDS (339,086 entries, 2026-12-30): 15,421 duplicate-extra entries in 3 projects (grabmyo lists all 15,351 records twice) and 6,489 hard-unresolved entries in 8 projects excluding the credited PTB-XL fused line (6,490/9 incl.); most hard entries have a shipped counterpart under a different path, at least 140 have none. Index integrity only — not data invalidity, no priority claim.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/physionet-records-index-integrity}
}
```

### `fertility-preservation-mandate-reach` — Preliminary

> Patil, T. (2026). Fertility-preservation mandate reach: mandate eligibility is a minority share [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`fertility-preservation-mandate-reach/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.71.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: See also the guideline and payer-gate records grouped in Theme 4 of themes.md.

```bibtex
@misc{patil2026_fertility_preservation_mandate_reach,
  author = {Patil, Tanmay},
  title = {Fertility-preservation mandate reach: mandate eligibility is a minority share [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (fertility-preservation-mandate-reach/), version v0.71.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: See also the guideline and payer-gate records grouped in Theme 4 of themes.md.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/fertility-preservation-mandate-reach}
}
```

### `esc-2024-bp-labels-us-nhanes` — Preliminary

> Patil, T. (2026). European 2024 blood-pressure labels applied to US adults (NHANES 2021-2023): 57.24% elevated, most do not meet drug trigger at this visit [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`esc-2024-bp-labels-us-nhanes/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.72.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. NHANES 2021-2023 adults 20+, single-visit BP: ESC 2024 elevated 57.24%, US-normal-but-ESC-elevated slice 20.59pp, drug-consideration single-visit scenario range 2.30-15.65pp (before confirmation/lifestyle) - a label census, not treatment need or hypertension prevalence.

```bibtex
@misc{patil2026_esc_2024_bp_labels_us_nhanes,
  author       = {Patil, Tanmay},
  title        = {European 2024 blood-pressure labels applied to US adults (NHANES 2021-2023): 57.24% elevated, most do not meet drug trigger at this visit [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (esc-2024-bp-labels-us-nhanes/), version v0.72.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. NHANES 2021-2023 adults 20+, single-visit BP: ESC 2024 elevated 57.24%, US-normal-but-ESC-elevated slice 20.59pp, drug-consideration single-visit scenario range 2.30-15.65pp (before confirmation/lifestyle) - a label census, not treatment need or hypertension prevalence.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/esc-2024-bp-labels-us-nhanes}
}
```

### `cdc-cdi-snapshot-splice` — Preliminary

> Patil, T. (2026). CDC Chronic Disease Indicators is a snapshot splice, not a yearly panel: each year contains a different set of indicators [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`cdc-cdi-snapshot-splice/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.73.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Snapshot splice, Preliminary, 2026-12-30 retrieval: CDC CDI table hksd-2xuw (398,793 rows, 108 questions/19 topics in-table; CDC descriptions conflict at 115 indicators and 113 measures/21 topics, unresolved) contains a different indicator set each year — 2015-2017 only 7 cancer questions/1 topic, 2019 85 questions/18 topics, 2023 48 questions/14 topics with no NVSS-source rows (also absent 2015-2018); missing values (null DataValue) 16.4% to 35.1%; OVERALL stratum only 9.6% of rows. All-rows year averages/state rankings are confounded by which indicators were loaded, in unknown proportion (no decomposition run) — not a health-change estimate. Not a CDC error claim: source cycles explain the splice and CDC 2024 refresh paper warns to exercise caution comparing same-indicator estimates over time, but no per-year universe table is published. Uptake census 9 codable public re-uses (convenience sample, older extracts/vintages): naive pooling 3/9, restrict 6/9 (one restrict item no recorded URL; dropping it 3/8); unstated uncodable, not misuse. Independent fresh rerun MATCH exact; attacker 21/30 conditional. No priority claim.

```bibtex
@misc{patil2026_cdc_cdi_snapshot_splice,
  author       = {Patil, Tanmay},
  title        = {CDC Chronic Disease Indicators is a snapshot splice, not a yearly panel: each year contains a different set of indicators [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (cdc-cdi-snapshot-splice/), version v0.73.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Snapshot splice, Preliminary, 2026-12-30 retrieval: CDC CDI table hksd-2xuw (398,793 rows, 108 questions/19 topics in-table; CDC descriptions conflict at 115 indicators and 113 measures/21 topics, unresolved) contains a different indicator set each year — 2015-2017 only 7 cancer questions/1 topic, 2019 85 questions/18 topics, 2023 48 questions/14 topics with no NVSS-source rows (also absent 2015-2018); missing values (null DataValue) 16.4% to 35.1%; OVERALL stratum only 9.6% of rows. All-rows year averages/state rankings are confounded by which indicators were loaded, in unknown proportion (no decomposition run) — not a health-change estimate. Not a CDC error claim: source cycles explain the splice and CDC 2024 refresh paper warns to exercise caution comparing same-indicator estimates over time, but no per-year universe table is published. Uptake census 9 codable public re-uses (convenience sample, older extracts/vintages): naive pooling 3/9, restrict 6/9 (one restrict item no recorded URL; dropping it 3/8); unstated uncodable, not misuse. Independent fresh rerun MATCH exact; attacker 21/30 conditional. No priority claim.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/cdc-cdi-snapshot-splice}
}
```

### `heart-stroke-atlas-county-rate-availability` — Preliminary

> Patil, T. (2026). CDC Heart/Stroke Atlas county rates exist for 99.4% of counties for White adults but 3.1% for NHPI adults - availability census [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`heart-stroke-atlas-county-rate-availability/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.74.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. CDC Atlas 2022-24, adults 35+, 3,142 counties (50+DC): heart county rate exists for 99.4% of counties (White) vs 3.1% (NHPI), but all-age population coverage (matched 50+DC counties, territories excluded) is >=97% for Black/Hispanic/Asian vs 61.1% NHPI / 75.2% AIAN - an availability census, not a mortality disparity.

```bibtex
@misc{patil2026_heart_stroke_atlas_county_rate_availability,
  author       = {Patil, Tanmay},
  title        = {CDC Heart/Stroke Atlas county rates exist for 99.4% of counties for White adults but 3.1% for NHPI adults - availability census [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (heart-stroke-atlas-county-rate-availability/), version v0.75.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. CDC Atlas 2022-24, adults 35+, 3,142 counties (50+DC): heart county rate exists for 99.4% of counties (White) vs 3.1% (NHPI), but all-age population coverage (matched 50+DC counties, territories excluded) is >=97% for Black/Hispanic/Asian vs 61.1% NHPI / 75.2% AIAN - an availability census, not a mortality disparity.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/heart-stroke-atlas-county-rate-availability}
}
```

### `ctgov-cluster-stepped-wedge-nofield` — Preliminary

> Patil, T. (2026). Cluster-randomized and stepped-wedge trials have no structured design value on ClinicalTrials.gov [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-cluster-stepped-wedge-nofield/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.75.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: Phrase cohort anyN 5,017 cluster / 1,143 stepped-wedge is a floor not a census; brief title 3.6%/2.4% of anyN; any4 (brief+official title, brief summary, detailed) misses 9.4%/18.6% of anyN; detailed-only precision 88.0% cluster-only pooled 86.9%, stepped-wedge pooled 92.0%; absence by data-set design not sponsor non-compliance; missing-code problem named 2017; no BriefTitle-only victim cohort; single AI coder, human coder and gold-set recall owed.

```bibtex
@misc{patil2026_ctgov_cluster_stepped_wedge_nofield,
  author = {Patil, Tanmay},
  title = {Cluster-randomized and stepped-wedge trials have no structured design value on ClinicalTrials.gov [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-cluster-stepped-wedge-nofield/), version v0.75.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: Phrase cohort anyN 5,017 cluster / 1,143 stepped-wedge is a floor not a census; brief title 3.6%/2.4% of anyN; any4 (brief+official title, brief summary, detailed) misses 9.4%/18.6% of anyN; detailed-only precision 88.0% cluster-only pooled 86.9%, stepped-wedge pooled 92.0%; absence by data-set design not sponsor non-compliance; missing-code problem named 2017; no BriefTitle-only victim cohort; single AI coder, human coder and gold-set recall owed.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-cluster-stepped-wedge-nofield}
}
```

### `benzoyl-peroxide-otc-hypersensitivity` — Preliminary

> Patil, T. (2026). OTC acne monograph text still has no serious-hypersensitivity warning 12 years after FDA's 2014 communication; optional sensitivity-test uptake is 31 of 174 benzoyl peroxide documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`benzoyl-peroxide-otc-hypersensitivity/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.76.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Monograph-text lag, not manufacturer noncompliance: OTC benzoyl peroxide documents (eff. 2024-2026, original packager, 2026-12-30) allergic 6/174 (only 2 serious-symptom), hypersensitivity 0/174, optional FDA-encouraged sensitivity-test 31/174; salicylic companion same pattern (15/612, 0/612, 86/612); DailyMed relocation rescue 0/40; trigger ingredient undetermined; documents not patients.

```bibtex
@misc{patil2026_benzoyl_peroxide_otc_hypersensitivity,
  author       = {Patil, Tanmay},
  title        = {OTC acne monograph text still has no serious-hypersensitivity warning 12 years after FDA's 2014 communication; optional sensitivity-test uptake is 31 of 174 benzoyl peroxide documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (benzoyl-peroxide-otc-hypersensitivity/), version v0.76.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Monograph-text lag, not manufacturer noncompliance: OTC benzoyl peroxide documents (eff. 2024-2026, original packager, 2026-12-30) allergic 6/174 (only 2 serious-symptom), hypersensitivity 0/174, optional FDA-encouraged sensitivity-test 31/174; salicylic companion same pattern (15/612, 0/612, 86/612); DailyMed relocation rescue 0/40; trigger ingredient undetermined; documents not patients.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/benzoyl-peroxide-otc-hypersensitivity}
}
```

### `hctz-nmsc-label-lag` — Preliminary

> Patil, T. (2026). Hydrochlorothiazide labels and non-melanoma skin cancer: most carry the 2020 warning, one combination family does not [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`hctz-nmsc-label-lag/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.77.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. NMSC language absent 6/119 (5.0%) content-bearing original-packager Rx oral HCTZ documents (eff. 2024-2026, 2026-12-30): metoprolol tartrate/HCTZ 4/4 absent (one template family, 4 manufacturers/ANDAs), losartan/HCTZ 1/14, single-agent 1/16, bisoprolol/HCTZ 0/8; DailyMed rescue 0/6; absence not proof of noncompliance (per-ANDA records not retrievable); documents not patients.

```bibtex
@misc{patil2026_hctz_nmsc_label_lag,
  author       = {Patil, Tanmay},
  title        = {Hydrochlorothiazide labels and non-melanoma skin cancer: most carry the 2020 warning, one combination family does not [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (hctz-nmsc-label-lag/), version v0.77.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. NMSC language absent 6/119 (5.0%) content-bearing original-packager Rx oral HCTZ documents (eff. 2024-2026, 2026-12-30): metoprolol tartrate/HCTZ 4/4 absent (one template family, 4 manufacturers/ANDAs), losartan/HCTZ 1/14, single-agent 1/16, bisoprolol/HCTZ 0/8; DailyMed rescue 0/6; absence not proof of noncompliance (per-ANDA records not retrievable); documents not patients.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/hctz-nmsc-label-lag}
}
```

### `levothyroxine-biotin-lag` — Preliminary

> Patil, T. (2026). Biotin-instruction propagation across US levothyroxine labels after the 2024 Synthroid supplement [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`levothyroxine-biotin-lag/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.78.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary: biotin stop-before-thyroid-testing instruction (Synthroid NDA-021402 SUPPL-38, 2024-02-20) present in 6/17 oral levothyroxine label documents — ANDA generics 5/7, NDA authorized-generic/unbranded 0/4, other oral brands in frame 0/5 (0/3 sponsors), Synthroid 1/1; 5/13 distinct applications. DailyMed full-SPL rescue 0/11 absent; all listed/finished, listed is not dispensing. Sensitivities: Levo-T SUPPL-28 approved 2026-05-04 reclassification 7/17; discontinued-ANDA exclusion 5/16. Documents are not products, prescriptions, or patients; absence is not noncompliance — no FDA class-wide deadline retrieved, other brands hold own NDAs. EMA 2022 class action predates Synthroid supplement. Independent rerun MATCH exact; claims fixes applied; attacker 16/30 as packaged, evidenced flips (dedup reframe, DailyMed 0/11, marketed join, RLD/deadline freeze) to 20/30. AI-assisted, not peer reviewed, not clinical guidance; 2-day figure is the label's, not validated.

```bibtex
@misc{patil2026_levothyroxine_biotin_lag,
  author       = {Patil, Tanmay},
  title        = {Biotin-instruction propagation across US levothyroxine labels after the 2024 Synthroid supplement [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (levothyroxine-biotin-lag/), version v0.78.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary: biotin stop-before-thyroid-testing instruction (Synthroid NDA-021402 SUPPL-38, 2024-02-20) present in 6/17 oral levothyroxine label documents — ANDA generics 5/7, NDA authorized-generic/unbranded 0/4, other oral brands in frame 0/5 (0/3 sponsors), Synthroid 1/1; 5/13 distinct applications. DailyMed full-SPL rescue 0/11 absent; all listed/finished, listed is not dispensing. Sensitivities: Levo-T SUPPL-28 approved 2026-05-04 reclassification 7/17; discontinued-ANDA exclusion 5/16. Documents are not products, prescriptions, or patients; absence is not noncompliance — no FDA class-wide deadline retrieved, other brands hold own NDAs. EMA 2022 class action predates Synthroid supplement. Independent rerun MATCH exact; claims fixes applied; attacker 16/30 as packaged, evidenced flips (dedup reframe, DailyMed 0/11, marketed join, RLD/deadline freeze) to 20/30. AI-assisted, not peer reviewed, not clinical guidance; 2-day figure is the label's, not validated.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/levothyroxine-biotin-lag}
}
```

### `ctgov-arm-title-join-cost` — Preliminary

> Patil, T. (2026). ClinicalTrials.gov has no shared arm ID, so matching trial arms to results by title fails for about 4 in 10 trials [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-arm-title-join-cost/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.79.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), 2026-12-30. In 80,410 ClinicalTrials.gov trials with posted results and both protocol arms and participant-flow groups (2026-12-30 snapshot), arm title sets matched flow title sets exactly in 36.5% as written and 60.5% after case/punctuation/spacing normalization; normalized-exact or same-count fuzzy (word-overlap ≥0.5) still left 25,607 (31.8%) unjoined by that procedure, including all 10,904 different-count trials where regrouping may be legitimate — failure of the stated procedure, not proof arms cannot be joined, and join-cost/missing-identifier only, never sponsor error or non-compliance. Set-exact-but-reordered trials (2,097; 4.3% of 48,672 set-exact same-count) would be misassigned by a positional join; modeled positional-join exposure ~7,826 (9.7%) using pooled AI-coded MATERIAL share 55/200 same-count mismatches (AI-vs-rule, same-count kappa 0.655, human second coder owed, MATERIAL includes title-indeterminable). No peer-reviewed wrong published number demonstrated; title inconsistency previously documented (Shi & Du 2024; Yazdani et al. 2025), census quantification search-bounded.

```bibtex
@misc{patil2026_ctgov_arm_title_join_cost,
  author       = {Patil, Tanmay},
  title        = {ClinicalTrials.gov has no shared arm ID, so matching trial arms to results by title fails for about 4 in 10 trials [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-arm-title-join-cost/), version v0.79.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. In 80,410 ClinicalTrials.gov trials with posted results and both protocol arms and participant-flow groups (2026-12-30 snapshot), arm title sets matched flow title sets exactly in 36.5% as written and 60.5% after case/punctuation/spacing normalization; normalized-exact or same-count fuzzy (word-overlap ≥0.5) still left 25,607 (31.8%) unjoined by that procedure, including all 10,904 different-count trials where regrouping may be legitimate — failure of the stated procedure, not proof arms cannot be joined, and join-cost/missing-identifier only, never sponsor error or non-compliance. Set-exact-but-reordered trials (2,097; 4.3% of 48,672 set-exact same-count) would be misassigned by a positional join; modeled positional-join exposure ~7,826 (9.7%) using pooled AI-coded MATERIAL share 55/200 same-count mismatches (AI-vs-rule, same-count kappa 0.655, human second coder owed, MATERIAL includes title-indeterminable). No peer-reviewed wrong published number demonstrated; title inconsistency previously documented (Shi & Du 2024; Yazdani et al. 2025), census quantification search-bounded.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-arm-title-join-cost}
}
```

### `brfss-scd-wording-break` — Preliminary

> Patil, T. (2026). BRFSS subjective cognitive decline: do not trend across the 2023 wording break [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`brfss-scd-wording-break/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.81.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Also: BRFSS subjective cognitive decline (age 45+) jumped at the 2023 module wording revision: adjacent balanced 2022-2023 (8 jurisdictions) 11.00% to 17.67%, +6.68pp (SE 0.57), ratio 1.61; pooled era 2019-22 vs 2023-24 (39 jurisdictions) +5.79pp (SE 0.22), ratio 1.53; nine unchanged core items barely moved (placebo DiDs +5.88 to +7.48pp); DECIDE-positive among SCD-positive fell 51.67% to 43.16% (-8.51pp), consistent with milder cases captured. Measurement break, not a surge: do not trend or pool across 2022-2023 without an era indicator; no universal bridge factor (state jumps +3.50 to +8.61pp). Wording effect was predicted by a randomized split-sample experiment; no discovery claim. Mirror 2023 version files lack OH/OK/NY; canonical CDC rerun owed before Settled; 2024-2025 same-wording +3.20pp unexplained, do not trend either.

```bibtex
@misc{patil2026_brfss_scd_wording_break,
  author = {Patil, Tanmay},
  title = {BRFSS subjective cognitive decline: do not trend across the 2023 wording break [Preliminary, not peer-reviewed; AI-assisted]},
  year = {2026},
  howpublished = {Biology Research Records, GitHub repository (brfss-scd-wording-break/), version v0.81.0 (cite the commit you read)},
  note = {Preliminary digital research record, not peer-reviewed. Also: BRFSS subjective cognitive decline (age 45+) jumped at the 2023 module wording revision: adjacent balanced 2022-2023 (8 jurisdictions) 11.00% to 17.67%, +6.68pp (SE 0.57), ratio 1.61; pooled era 2019-22 vs 2023-24 (39 jurisdictions) +5.79pp (SE 0.22), ratio 1.53; nine unchanged core items barely moved (placebo DiDs +5.88 to +7.48pp); DECIDE-positive among SCD-positive fell 51.67% to 43.16% (-8.51pp), consistent with milder cases captured. Measurement break, not a surge: do not trend or pool across 2022-2023 without an era indicator; no universal bridge factor (state jumps +3.50 to +8.61pp). Wording effect was predicted by a randomized split-sample experiment; no discovery claim. Mirror 2023 version files lack OH/OK/NY; canonical CDC rerun owed before Settled; 2024-2025 same-wording +3.20pp unexplained, do not trend either.},
  url = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/brfss-scd-wording-break}
}
```

### `benzodiazepine-boxed-harmonization-lag` — Preliminary

> Patil, T. (2026). Benzodiazepine boxed-warning harmonization lag across US label documents after FDA's 2020 class update [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`benzodiazepine-boxed-harmonization-lag/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.82.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Harmonized-2020 boxed text in 414/496 label documents for 11 core benzodiazepine generics (clobazam outside frame); residue 82/496 concentrated in repackager documents (77/370) vs original packagers (5/126), top-4 repackagers 62/82; dependence language elsewhere 81/82; documents not patients, absence not by itself named-holder noncompliance.

```bibtex
@misc{patil2026_benzodiazepine_boxed_harmonization_lag,
  author       = {Patil, Tanmay},
  title        = {Benzodiazepine boxed-warning harmonization lag across US label documents after FDA's 2020 class update [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (benzodiazepine-boxed-harmonization-lag/), version v0.82.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Harmonized-2020 boxed text in 414/496 label documents for 11 core benzodiazepine generics (clobazam outside frame); residue 82/496 concentrated in repackager documents (77/370) vs original packagers (5/126), top-4 repackagers 62/82; dependence language elsewhere 81/82; documents not patients, absence not by itself named-holder noncompliance.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/benzodiazepine-boxed-harmonization-lag}
}
```

### `methyl-salicylate-burn-warning` — Preliminary

> Patil, T. (2026). Serious-burn warning language on US OTC topical methyl salicylate labels after FDA's 2012 safety communication [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`methyl-salicylate-burn-warning/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.83.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 122/332 OTC topical methyl salicylate label documents carry neither serious-burn language nor a heat prohibition; hand-adjudicated serious-burn naming 13/332, 12/251 in the high-concentration stratum; monograph M017 requires neither, so absence is not noncompliance; documents not users.

```bibtex
@misc{patil2026_methyl_salicylate_burn_warning,
  author       = {Patil, Tanmay},
  title        = {Serious-burn warning language on US OTC topical methyl salicylate labels after FDA's 2012 safety communication [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (methyl-salicylate-burn-warning/), version v0.83.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 122/332 OTC topical methyl salicylate label documents carry neither serious-burn language nor a heat prohibition; hand-adjudicated serious-burn naming 13/332, 12/251 in the high-concentration stratum; monograph M017 requires neither, so absence is not noncompliance; documents not users.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/methyl-salicylate-burn-warning}
}
```

### `encode-preferred-default-per-analysis` — Preliminary

> Patil, T. (2026). ENCODE preferred_default is per-analysis, not one-per-experiment: cross-assay census of preferred files per dataset [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`encode-preferred-default-per-analysis/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.84.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Histone ChIP-seq 5,527 preferred files / 3,071 datasets (1.800x, 79.7% multi-file), TF 1.565x (mostly threshold-variant mixing), DNase 1.482x, GM DNase 2.000x, ATAC/eCLIP exactly 1.000x; per-analysis semantics, not an ENCODE miscount; bulk file-level filtering hazard only, no journal wrong number found.

```bibtex
@misc{patil2026_encode_preferred_default_per_analysis,
  author       = {Patil, Tanmay},
  title        = {ENCODE preferred_default is per-analysis, not one-per-experiment: cross-assay census of preferred files per dataset [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (encode-preferred-default-per-analysis/), version v0.84.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Histone ChIP-seq 5,527 preferred files / 3,071 datasets (1.800x, 79.7% multi-file), TF 1.565x (mostly threshold-variant mixing), DNase 1.482x, GM DNase 2.000x, ATAC/eCLIP exactly 1.000x; per-analysis semantics, not an ENCODE miscount; bulk file-level filtering hazard only, no journal wrong number found.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/encode-preferred-default-per-analysis}
}
```

### `ctgov-masking-label-who-masked` — Preliminary

> Patil, T. (2026). On ClinicalTrials.gov, "single" masking usually does not mean the participant is masked, and "double" often does not either [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ctgov-masking-label-who-masked/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.85.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. SINGLE participant-masked 38.6% (27,919/72,248; outcomes assessor modal 47.6%); DOUBLE explicit no-participant 13.1% plus empty who list 9.7% (modern explicit 17.9% in 2024-2026). Legitimate count-of-roles semantics, not sponsor error; label-only uptake is one clean family plus two weakened, no explicit participant-blinded percentage receipt, projections cohort-checked; human second coder owed.

```bibtex
@misc{patil2026_ctgov_masking_label_who_masked,
  author       = {Patil, Tanmay},
  title        = {On ClinicalTrials.gov, "single" masking usually does not mean the participant is masked, and "double" often does not either [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ctgov-masking-label-who-masked/), version v0.85.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. SINGLE participant-masked 38.6% (27,919/72,248; outcomes assessor modal 47.6%); DOUBLE explicit no-participant 13.1% plus empty who list 9.7% (modern explicit 17.9% in 2024-2026). Legitimate count-of-roles semantics, not sponsor error; label-only uptake is one clean family plus two weakened, no explicit participant-blinded percentage receipt, projections cohort-checked; human second coder owed.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ctgov-masking-label-who-masked}
}
```

### `salicylic-wart-diabetes-warning` — Preliminary

> Patil, T. (2026). Salicylic-acid wart removers: diabetes/circulation warning in label documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`salicylic-wart-diabetes-warning/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.86.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 34/217 documents (15.7%) have no diabetes/circulation language anywhere in the openFDA document, 33/217 (15.2%) after DailyMed full-text rescue of 1/34; monograph eligibility not yet frozen per document, cartons unchecked, documents are not products/patients, absence is not proof of noncompliance.

```bibtex
@misc{patil2026_salicylic_wart_diabetes_warning,
  author       = {Patil, Tanmay},
  title        = {Salicylic-acid wart removers: diabetes/circulation warning in label documents [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (salicylic-wart-diabetes-warning/), version v0.86.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 34/217 documents (15.7%) have no diabetes/circulation language anywhere in the openFDA document, 33/217 (15.2%) after DailyMed full-text rescue of 1/34; monograph eligibility not yet frozen per document, cartons unchecked, documents are not products/patients, absence is not proof of noncompliance.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/salicylic-wart-diabetes-warning}
}
```

### `auq191-tinnitus-age-band-flip` — Preliminary

> Patil, T. (2026). NHANES tinnitus (AUQ191) age-band flip, with a cancellation caveat [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`auq191-tinnitus-age-band-flip/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.87.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. AUQ191 asked ages 20-69 in 2015-16 (15.95%) and 16-19 & 70+ in 2017-18 (70+ 23.06%); naive cross-flip pooling splices disjoint bands (hypothetical fake trend +7.11pp), expanded second-coded census naive 17/18 retrieved classifiable, while the equal two-cycle pooled level 16.93% is barely biased by cancellation — trends/subgroups broken, pooled level not shown wrong.

```bibtex
@misc{patil2026_auq191_tinnitus_age_band_flip,
  author       = {Patil, Tanmay},
  title        = {NHANES tinnitus (AUQ191) age-band flip, with a cancellation caveat [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (auq191-tinnitus-age-band-flip/), version v0.87.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. AUQ191 asked ages 20-69 in 2015-16 (15.95%) and 16-19 & 70+ in 2017-18 (70+ 23.06%); naive cross-flip pooling splices disjoint bands (hypothetical fake trend +7.11pp), expanded second-coded census naive 17/18 retrieved classifiable, while the equal two-cycle pooled level 16.93% is barely biased by cancellation — trends/subgroups broken, pooled level not shown wrong.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/auq191-tinnitus-age-band-flip}
}
```

### `medqa-answer-key-imbalance` — Preliminary

> Patil, T. (2026). MedQA (USMLE) answer-key imbalance: last-position deficit in every split, worst in the test split [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`medqa-answer-key-imbalance/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.88.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. USMLE 4-option key: test A27.7/B24.3/C27.2/D20.8 (n=1,273), train D23.4, dev D21.5, pooled D23.0 — a whole-dataset last-position deficit, worst in test (heterogeneity p=0.050); 5-option pooled E17.7, released files show order-preserving deletion contrary to Jin et al.'s stated shuffle (unresolved provenance discrepancy); canonical release verified 2026-12-30; no model evaluated and no published score shown wrong, frontier impact small and sign-dependent.

```bibtex
@misc{patil2026_medqa_answer_key_imbalance,
  author       = {Patil, Tanmay},
  title        = {MedQA (USMLE) answer-key imbalance: last-position deficit in every split, worst in the test split [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (medqa-answer-key-imbalance/), version v0.88.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. USMLE 4-option key: test A27.7/B24.3/C27.2/D20.8 (n=1,273), train D23.4, dev D21.5, pooled D23.0 — a whole-dataset last-position deficit, worst in test (heterogeneity p=0.050); 5-option pooled E17.7, released files show order-preserving deletion contrary to Jin et al.'s stated shuffle (unresolved provenance discrepancy); canonical release verified 2026-12-30; no model evaluated and no published score shown wrong, frontier impact small and sign-dependent.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/medqa-answer-key-imbalance}
}
```

### `cdc-art-diagnosis-cell-sparsity` — Preliminary

> Patil, T. (2026). CDC ART diagnosis-stratified success-rate cells are mostly not percentages — and the 2023 file changed how no cycles is encoded [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`cdc-art-diagnosis-cell-sparsity/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.89.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. 2023 own-eggs intended-retrieval headline question: no-diagnosis-filter age cells 76.9% plain percentages vs diagnosis-filtered cells 18.8% plain of 14,784 (461 clinics + National; 24.5% of reported; uterine 6.0% raw/9.2% reported vs male factor 40.5%/45.7%); 57.9% fraction-form denominator-under-20, by-design CDC suppression quantified not concealment; 2023 encoding splice (no-cycle 0.0 to N/A/blank, cycle_count dropped, data_value_num zero-share 76.3% to 0.6%) makes naive pooled parseable mean jump +10.1pp; no splice victim or misranking traced.

```bibtex
@misc{patil2026_cdc_art_diagnosis_cell_sparsity,
  author       = {Patil, Tanmay},
  title        = {CDC ART diagnosis-stratified success-rate cells are mostly not percentages — and the 2023 file changed how no cycles is encoded [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (cdc-art-diagnosis-cell-sparsity/), version v0.89.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. 2023 own-eggs intended-retrieval headline question: no-diagnosis-filter age cells 76.9% plain percentages vs diagnosis-filtered cells 18.8% plain of 14,784 (461 clinics + National; 24.5% of reported; uterine 6.0% raw/9.2% reported vs male factor 40.5%/45.7%); 57.9% fraction-form denominator-under-20, by-design CDC suppression quantified not concealment; 2023 encoding splice (no-cycle 0.0 to N/A/blank, cycle_count dropped, data_value_num zero-share 76.3% to 0.6%) makes naive pooled parseable mean jump +10.1pp; no splice victim or misranking traced.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/cdc-art-diagnosis-cell-sparsity}
}
```

### `tka-bmi40-cutoff-turned-away` — Preliminary

> Patil, T. (2026). BMI-40 cutoffs for knee replacement — what happened to patients turned away? (Preliminary audit) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`tka-bmi40-cutoff-turned-away/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.90.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Wilson 2022 (pre-guideline, single centre): 136/256 (53.1% of complete follow-up; 47.2% of 288 enrolled) neither underwent TKA nor became eligible within 2 years — not permanent denial — while 64/256 (25.0%) received TKA above BMI 40 anyway (variable enforcement); Springer 2019 hip+knee pooled corroborates low conversion (58/289, 20.1% operated) and is not pooled; survey/policy percentages count respondents/documents, not patients; waiting harm inferred, not measured.

```bibtex
@misc{patil2026_tka_bmi40_cutoff_turned_away,
  author       = {Patil, Tanmay},
  title        = {BMI-40 cutoffs for knee replacement — what happened to patients turned away? (Preliminary audit) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (tka-bmi40-cutoff-turned-away/), version v0.90.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Wilson 2022 (pre-guideline, single centre): 136/256 (53.1% of complete follow-up; 47.2% of 288 enrolled) neither underwent TKA nor became eligible within 2 years — not permanent denial — while 64/256 (25.0%) received TKA above BMI 40 anyway (variable enforcement); Springer 2019 hip+knee pooled corroborates low conversion (58/289, 20.1% operated) and is not pooled; survey/policy percentages count respondents/documents, not patients; waiting harm inferred, not measured.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/tka-bmi40-cutoff-turned-away}
}
```

### `branded-formulary-rejections` — Preliminary

> Patil, T. (2026). Levy et al. (JAMA 2026) branded-drug formulary rejections, 2018-2024: exclusion vs utilization management — Preliminary synthesis record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`branded-formulary-rejections/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.91.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary synthesis of Levy et al., JAMA 2026 (no new data): among 2,000,347 initial fill attempts for single-source branded drugs that were paid or formulary-rejected (Jan 2018-Sep 2024, IQVIA Formulary Impact Analyzer 10% person sample; other rejection reasons excluded from denominator), 32.0% were rejected at the pharmacy counter — 14.8% formulary exclusion and 17.2% utilization management, where prior authorization and step therapy are inseparable and a UM rejection usually reflects attempt-before-approval, not a refused authorization request. Within 90 days 48.4% of rejected attempts had no observed same-class (USC5) fill recorded (51.6% after exclusion; 45.7% after UM), and 15.5% of all 2,000,347 analytic attempts had no observed same-class fill within 90 days. No health outcomes were measured, and no observed same-class fill does not establish no treatment (different-class, cash/coupon/compounded, samples, out-of-database, and later fills unseen). Never quote as denied care or a PA-only/step-only rate; never pool with vendor 70% figure.

```bibtex
@misc{patil2026_branded_formulary_rejections,
  author       = {Patil, Tanmay},
  title        = {Levy et al. (JAMA 2026) branded-drug formulary rejections, 2018-2024: exclusion vs utilization management — Preliminary synthesis record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (branded-formulary-rejections/), version v0.91.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary synthesis of Levy et al., JAMA 2026 (no new data): among 2,000,347 initial fill attempts for single-source branded drugs that were paid or formulary-rejected (Jan 2018-Sep 2024, IQVIA Formulary Impact Analyzer 10% person sample; other rejection reasons excluded from denominator), 32.0% were rejected at the pharmacy counter — 14.8% formulary exclusion and 17.2% utilization management, where prior authorization and step therapy are inseparable and a UM rejection usually reflects attempt-before-approval, not a refused authorization request. Within 90 days 48.4% of rejected attempts had no observed same-class (USC5) fill recorded (51.6% after exclusion; 45.7% after UM), and 15.5% of all 2,000,347 analytic attempts had no observed same-class fill within 90 days. No health outcomes were measured, and no observed same-class fill does not establish no treatment (different-class, cash/coupon/compounded, samples, out-of-database, and later fills unseen). Never quote as denied care or a PA-only/step-only rate; never pool with vendor 70% figure.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/branded-formulary-rejections}
}
```

### `otp-methadone-takehome-gate` — Preliminary

> Patil, T. (2026). Methadone take-home gate — US receipt in 2020-2024 cohorts, policy-era outcomes, Canadian per-patient cohorts (Preliminary synthesis) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`otp-methadone-takehome-gate/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.92.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. US flexibility take-homes were 13.8% of person-days (total unsupervised 18.6%) among new intakes in 9 OTPs in 2020 and 12.6% of VOICES respondents received >=3 days' supply in 2023-24; US policy-era studies detected no mortality/retention increase (opioid use higher, 64.8% vs 51.1%); Canadian clinician-selected per-patient cohorts associate receipt with lower discontinuation — transport is analogy, no US benefit or lives claim.

```bibtex
@misc{patil2026_otp_methadone_takehome_gate,
  author       = {Patil, Tanmay},
  title        = {Methadone take-home gate — US receipt in 2020-2024 cohorts, policy-era outcomes, Canadian per-patient cohorts (Preliminary synthesis) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (otp-methadone-takehome-gate/), version v0.92.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. US flexibility take-homes were 13.8% of person-days (total unsupervised 18.6%) among new intakes in 9 OTPs in 2020 and 12.6% of VOICES respondents received >=3 days' supply in 2023-24; US policy-era studies detected no mortality/retention increase (opioid use higher, 64.8% vs 51.1%); Canadian clinician-selected per-patient cohorts associate receipt with lower discontinuation — transport is analogy, no US benefit or lives claim.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/otp-methadone-takehome-gate}
}
```

### `ada-diabetes-state-sheets` — Preliminary

> Patil, T. (2026). ADA diabetes state fact sheets: national total preserved, state indirect costs inconsistent with any allocation of it — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ada-diabetes-state-sheets/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.93.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: ADA June 2026 state fact sheets (51 jurisdictions, extraction independently verified 51/51) sum to the printed national $412.9B within rounding ($413.25B total / $306.98B direct / $106.47B indirect), but printed indirect cost per diagnosed adult ranges $163 in New York (1.6% share) to $68,750 in Vermont (86.8%) versus about $3,200 nationally (25.7% share); 5 jurisdictions print under 10% indirect share, 9 over 40%, and 18 of 51 sit outside 0.5-2x the national rate, while the sorted indirect column matches sorted national-rate expectations within 0.80-1.51x — consistent with a mis-joined indirect-cost column, exact mechanism/permutation not claimed and intent not established. Same values persisted February 2025 to June 2026; traced use is North Dakota legislative testimony citing its sheet verbatim, with no fiscal calculation using a state total as an arithmetic input and no decision consequence shown. National total is not impugned; state indirect figures and affected state totals should not be quoted state by state until ADA explains or corrects them.

```bibtex
@misc{patil2026_ada_diabetes_state_sheets,
  author       = {Patil, Tanmay},
  title        = {ADA diabetes state fact sheets: national total preserved, state indirect costs inconsistent with any allocation of it — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ada-diabetes-state-sheets/), version v0.93.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: ADA June 2026 state fact sheets (51 jurisdictions, extraction independently verified 51/51) sum to the printed national $412.9B within rounding ($413.25B total / $306.98B direct / $106.47B indirect), but printed indirect cost per diagnosed adult ranges $163 in New York (1.6% share) to $68,750 in Vermont (86.8%) versus about $3,200 nationally (25.7% share); 5 jurisdictions print under 10% indirect share, 9 over 40%, and 18 of 51 sit outside 0.5-2x the national rate, while the sorted indirect column matches sorted national-rate expectations within 0.80-1.51x — consistent with a mis-joined indirect-cost column, exact mechanism/permutation not claimed and intent not established. Same values persisted February 2025 to June 2026; traced use is North Dakota legislative testimony citing its sheet verbatim, with no fiscal calculation using a state total as an arithmetic input and no decision consequence shown. National total is not impugned; state indirect figures and affected state totals should not be quoted state by state until ADA explains or corrects them.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ada-diabetes-state-sheets}
}
```

### `cchd-mandate-reporting-gate` — Preliminary

> Patil, T. (2026). Critical congenital heart disease (CCHD) pulse-oximetry screening: what the published aggregates do and do not show — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`cchd-mandate-reporting-gate/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.94.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted synthesis, not peer reviewed: early infant CCHD deaths fell 33.4% (95% CI 10.6-50.3) in 8 states with implemented mandatory screening by 2013 (Abouk JAMA 2017, policy form not per-newborn receipt); ~120/yr is a 2011-13-era extrapolation only (roughly 37-191/yr with CI), never present-tense and never mixed with the unverified ~152/yr absolute framing. Across five non-harmonised state reports documented receipt ranged 63.6% recomputed in Virginia 2022 (same-births hearing 97.7%, bloodspot 98.59%; true screened only bounded [63.6,95.8]%) to 97.1% in Pennsylvania 2023 — reporting gaps, not unscreened rates, and no national screened rate. No post-2013 deaths DiD replication was found in searches run 2026-12-30, and the national quality-indicator denominator was discontinued from April 2023 (NewSTEPs), so no present-day lives figure is supported.

```bibtex
@misc{patil2026_cchd_mandate_reporting_gate,
  author       = {Patil, Tanmay},
  title        = {Critical congenital heart disease (CCHD) pulse-oximetry screening: what the published aggregates do and do not show — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (cchd-mandate-reporting-gate/), version v0.94.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted synthesis, not peer reviewed: early infant CCHD deaths fell 33.4% (95% CI 10.6-50.3) in 8 states with implemented mandatory screening by 2013 (Abouk JAMA 2017, policy form not per-newborn receipt); ~120/yr is a 2011-13-era extrapolation only (roughly 37-191/yr with CI), never present-tense and never mixed with the unverified ~152/yr absolute framing. Across five non-harmonised state reports documented receipt ranged 63.6% recomputed in Virginia 2022 (same-births hearing 97.7%, bloodspot 98.59%; true screened only bounded [63.6,95.8]%) to 97.1% in Pennsylvania 2023 — reporting gaps, not unscreened rates, and no national screened rate. No post-2013 deaths DiD replication was found in searches run 2026-12-30, and the national quality-indicator denominator was discontinued from April 2023 (NewSTEPs), so no present-day lives figure is supported.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/cchd-mandate-reporting-gate}
}
```

### `medically-tailored-meals-model-arithmetic-audit` — Preliminary

> Patil, T. (2026). Medically tailored meals national model: an arithmetic audit — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`medically-tailored-meals-model-arithmetic-audit/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.95.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: audit-only incoherence set in Hager et al. 2022 MTM national model (6,309,998 eligible; $38.7B saved, $24.8B cost, $13.6B net printed, $185.1B/10yr) — expenditure pool k=4, 0 RCT, printed SE 6.5 unattainable under IV-RE from supplement cells (recomputed -19.61%, SE 3.27; wider printed SE is conservative), two costing regimes ~419 vs ~315 implied meals/person vs stated 320 dose, five internal 1-year net values {$13.6B,$13.8B,$13.9B,$14.0B,$14.07B}, simulation widths matching independent per-stratum draws not a common effect draw, savings-only discounting pattern, and Deng 2025 identical 47%/19.7% points with supplement/erratum unverified. Triple conservatism may understate net and >97% cost-saving may hold at correct SE; this does not show MTMs do not work, inconsistency is not fraud, and no literal Medicaid §1115 formula reliance was traced in targeted searches (search-grade null; framing/advocacy plus same-team reuse only).

```bibtex
@misc{patil2026_medically_tailored_meals_model_arithmetic_audit,
  author       = {Patil, Tanmay},
  title        = {Medically tailored meals national model: an arithmetic audit — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (medically-tailored-meals-model-arithmetic-audit/), version v0.95.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: audit-only incoherence set in Hager et al. 2022 MTM national model (6,309,998 eligible; $38.7B saved, $24.8B cost, $13.6B net printed, $185.1B/10yr) — expenditure pool k=4, 0 RCT, printed SE 6.5 unattainable under IV-RE from supplement cells (recomputed -19.61%, SE 3.27; wider printed SE is conservative), two costing regimes ~419 vs ~315 implied meals/person vs stated 320 dose, five internal 1-year net values {$13.6B,$13.8B,$13.9B,$14.0B,$14.07B}, simulation widths matching independent per-stratum draws not a common effect draw, savings-only discounting pattern, and Deng 2025 identical 47%/19.7% points with supplement/erratum unverified. Triple conservatism may understate net and >97% cost-saving may hold at correct SE; this does not show MTMs do not work, inconsistency is not fraud, and no literal Medicaid §1115 formula reliance was traced in targeted searches (search-grade null; framing/advocacy plus same-team reuse only).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/medically-tailored-meals-model-arithmetic-audit}
}
```

### `cetirizine-levocetirizine-pruritus-warning-propagation` — Preliminary

> Patil, T. (2026). Cetirizine/levocetirizine discontinuation-itching warning propagation through SPL label documents (Preliminary) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`cetirizine-levocetirizine-pruritus-warning-propagation/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.96.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. In single-substance SPL documents frozen 2026-12-30 effective on/after 2026-09-01, exact warning present in 33/88 cetirizine OTC documents (applications any-present 12/23, all-present 8/23) and 1/17 levocetirizine OTC documents (applications any-present 1/5, 11/17 one application); levocetirizine Rx eff>=2026-01-01 12/17 (different date floor); documents, not cartons, patients, or sales; absence is not noncompliance (no dated OTC deadline identified, ANDA timing unverified).

```bibtex
@misc{patil2026_cetirizine_levocetirizine_pruritus_warning_propagation,
  author       = {Patil, Tanmay},
  title        = {Cetirizine/levocetirizine discontinuation-itching warning propagation through SPL label documents (Preliminary) [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (cetirizine-levocetirizine-pruritus-warning-propagation/), version v0.96.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. In single-substance SPL documents frozen 2026-12-30 effective on/after 2026-09-01, exact warning present in 33/88 cetirizine OTC documents (applications any-present 12/23, all-present 8/23) and 1/17 levocetirizine OTC documents (applications any-present 1/5, 11/17 one application); levocetirizine Rx eff>=2026-01-01 12/17 (different date floor); documents, not cartons, patients, or sales; absence is not noncompliance (no dated OTC deadline identified, ANDA timing unverified).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/cetirizine-levocetirizine-pruritus-warning-propagation}
}
```

### `sepsis-gates-sep1-rory` — Preliminary

> Patil, T. (2026). Two sepsis gates, two different questions: New York Rory's Regulations and federal SEP-1 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`sepsis-gates-sep1-rory/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.97.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. NY crude -1.4pp AND adjusted -3.2pp at Q10 only (Kahn, adults only, pediatric primary null); SEP-1 compliance 50% (2017) to 64% (2024) with ecological population mortality 52.5 to 52.4/100k and no lives estimand, no pooled effect (AIM 2025); Townsend 5.67->4.06pp stringent, shock null, never bare; headline windows zero patient overlap (2015-09-30 / 2015-10-01), deaths never summed; derived VBP swing 0.2875% of base DRG ($28,750/$10M, derived not observed, HAC zero). Preliminary, not peer reviewed.

```bibtex
@misc{patil2026_sepsis_gates_sep1_rory,
  author       = {Patil, Tanmay},
  title        = {Two sepsis gates, two different questions: New York Rory's Regulations and federal SEP-1 [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (sepsis-gates-sep1-rory/), version v0.97.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. NY crude -1.4pp AND adjusted -3.2pp at Q10 only (Kahn, adults only, pediatric primary null); SEP-1 compliance 50% (2017) to 64% (2024) with ecological population mortality 52.5 to 52.4/100k and no lives estimand, no pooled effect (AIM 2025); Townsend 5.67->4.06pp stringent, shock null, never bare; headline windows zero patient overlap (2015-09-30 / 2015-10-01), deaths never summed; derived VBP swing 0.2875% of base DRG ($28,750/$10M, derived not observed, HAC zero). Preliminary, not peer reviewed.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/sepsis-gates-sep1-rory}
}
```

### `minoxidil-spl-citation-mismatch` — Preliminary

> Patil, T. (2026). Over-the-counter minoxidil label documents: cardiac stop-use wording absence and monograph citation mismatch — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`minoxidil-spl-citation-mismatch/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.98.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: among 231 OTC minoxidil SPL documents effective 2024-2026 (openFDA vintage 2026-12-29), 38 lack the entire cardiac stop-use cluster (0/38 on every phrase, DailyMed rescue 0/38); headline intersection is 15 active-listed documents citing a monograph/505G(a)(3) basis that does not cover minoxidil (M016 9 + 505G(a)(3) 6 + M032 0, of 42 active monograph/505G-cited), plus 7 ANDA-cited and 4 no-application-number active residue documents. Documents not products/cartons/patients, cartons unchecked, listed does not mean shipped, absence is not noncompliance, no per-product unapproved assertion; never quote 142/149 vs 28/55 bare (indication-mix manufacture).

```bibtex
@misc{patil2026_minoxidil_spl_citation_mismatch,
  author       = {Patil, Tanmay},
  title        = {Over-the-counter minoxidil label documents: cardiac stop-use wording absence and monograph citation mismatch — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (minoxidil-spl-citation-mismatch/), version v0.98.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: among 231 OTC minoxidil SPL documents effective 2024-2026 (openFDA vintage 2026-12-29), 38 lack the entire cardiac stop-use cluster (0/38 on every phrase, DailyMed rescue 0/38); headline intersection is 15 active-listed documents citing a monograph/505G(a)(3) basis that does not cover minoxidil (M016 9 + 505G(a)(3) 6 + M032 0, of 42 active monograph/505G-cited), plus 7 ANDA-cited and 4 no-application-number active residue documents. Documents not products/cartons/patients, cartons unchecked, listed does not mean shipped, absence is not noncompliance, no per-product unapproved assertion; never quote 142/149 vs 28/55 bare (indication-mix manufacture).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/minoxidil-spl-citation-mismatch}
}
```

### `michigan-prenatal-syphilis-repeat-screen` — Preliminary

> Patil, T. (2026). Michigan prenatal syphilis repeat screening: process gain, no consistent congenital syphilis reduction vs synthetic control — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`michigan-prenatal-syphilis-repeat-screen/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.99.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: in Michigan Medicaid deliveries, early-third-window (93-30 days pre-delivery, proxy not statutory concordance) syphilis screening rose 37.1% (2017) to 53.7% (2023) and both-window screening 30.1% to 45.0%, about the size of the US commercial multiple-test rise 28.8% to 43.9% (2017-2021, different definitions/payer, do not pool); about 5.1k more 2023 deliveries had an early-third screen than at 2017 rates (descriptive, deliveries not tests, not law-attributable), 46.3% still had none, gains smallest in Wayne County, early/ever screening fell, and statewide congenital syphilis showed no consistent reduction vs synthetic control 2020-2023 (+1.3% main model p=0.64; augmented log +19.2% p=0.02). Medicaid-only process joined ecologically to statewide outcome; treatment unmeasured; no CS cases averted shown.

```bibtex
@misc{patil2026_michigan_prenatal_syphilis_repeat_screen,
  author       = {Patil, Tanmay},
  title        = {Michigan prenatal syphilis repeat screening: process gain, no consistent congenital syphilis reduction vs synthetic control — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (michigan-prenatal-syphilis-repeat-screen/), version v0.99.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: in Michigan Medicaid deliveries, early-third-window (93-30 days pre-delivery, proxy not statutory concordance) syphilis screening rose 37.1% (2017) to 53.7% (2023) and both-window screening 30.1% to 45.0%, about the size of the US commercial multiple-test rise 28.8% to 43.9% (2017-2021, different definitions/payer, do not pool); about 5.1k more 2023 deliveries had an early-third screen than at 2017 rates (descriptive, deliveries not tests, not law-attributable), 46.3% still had none, gains smallest in Wayne County, early/ever screening fell, and statewide congenital syphilis showed no consistent reduction vs synthetic control 2020-2023 (+1.3% main model p=0.64; augmented log +19.2% p=0.02). Medicaid-only process joined ecologically to statewide outcome; treatment unmeasured; no CS cases averted shown.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/michigan-prenatal-syphilis-repeat-screen}
}
```

### `fluoroquinolone-aortic-warning-lag` — Preliminary

> Patil, T. (2026). Eight years after FDA required it, a small residue of fluoroquinolone labels still lacks the aortic warning — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`fluoroquinolone-aortic-warning-lag/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.100.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: eight years after FDA's 2018-12-20 Drug Safety Communication requiring an aortic aneurysm/dissection warning for systemic (oral/intravenous) fluoroquinolones, 215/252 systemic SPL documents carry it in warning fields (effective-2026 documents 114/120; any-section companion 217/252 and 115/120), and 39/41 applications (any-listed) have at least one document carrying it — the 2 all-absent applications are ANDA208682 moxifloxacin tablets (3/3 documents absent) and ANDA076126 ciprofloxacin tablets (15/15 absent; combined 18/18, DailyMed full-text rescue 0/18 for the pair), both with active finished-product listings (listed is not shipped). Documents are not cartons/prescriptions/patients, absence is not proven per-holder noncompliance, all 6 effective-2026 absent documents are not flagged original-packager; never quote the all-routes pooled count bare (ophthalmic/otic excluded by design) or the exact-phrase alias trap.

```bibtex
@misc{patil2026_fluoroquinolone_aortic_warning_lag,
  author       = {Patil, Tanmay},
  title        = {Eight years after FDA required it, a small residue of fluoroquinolone labels still lacks the aortic warning — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (fluoroquinolone-aortic-warning-lag/), version v0.100.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: eight years after FDA's 2018-12-20 Drug Safety Communication requiring an aortic aneurysm/dissection warning for systemic (oral/intravenous) fluoroquinolones, 215/252 systemic SPL documents carry it in warning fields (effective-2026 documents 114/120; any-section companion 217/252 and 115/120), and 39/41 applications (any-listed) have at least one document carrying it — the 2 all-absent applications are ANDA208682 moxifloxacin tablets (3/3 documents absent) and ANDA076126 ciprofloxacin tablets (15/15 absent; combined 18/18, DailyMed full-text rescue 0/18 for the pair), both with active finished-product listings (listed is not shipped). Documents are not cartons/prescriptions/patients, absence is not proven per-holder noncompliance, all 6 effective-2026 absent documents are not flagged original-packager; never quote the all-routes pooled count bare (ophthalmic/otic excluded by design) or the exact-phrase alias trap.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/fluoroquinolone-aortic-warning-lag}
}
```

### `croatia-cmm-budget-impact` — Preliminary

> Patil, T. (2026). Croatia pharmacist-led medication management: applying the paper's own Tables 5/6 inputs flips its modelled net from +€92,869 to −€786,632 — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`croatia-cmm-budget-impact/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.101.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: in Mucalo et al. Healthcare 2022 (Croatia CMM model), Results-text savings €7,787,765.60 (abstract: €7,787,765) exceed the paper's own tables (€7,757,094) by €30,671.60, and Table 11 contains two reference-type substitutions (consistent with locked spreadsheet references; workbook not seen) — correcting only those, assuming Tables 5/6 inputs were intended, flips the modelled 3-year net from +€92,869 (+€0.67 per patient-year) to −€786,632 (−€5.69 per patient-year) over 138,308 patient-years (not unique patients), dominant in-model versus the discussion's 'not necessarily dominant… modest cost'. This is a model correction, not observed savings; affordability is unchanged either way, amounts are small, inconsistency is not fraud, no budget appropriation on the printed figure was traced, and authors/journal were not contacted.

```bibtex
@misc{patil2026_croatia_cmm_budget_impact,
  author       = {Patil, Tanmay},
  title        = {Croatia pharmacist-led medication management: applying the paper's own Tables 5/6 inputs flips its modelled net from +€92,869 to −€786,632 — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (croatia-cmm-budget-impact/), version v0.101.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: in Mucalo et al. Healthcare 2022 (Croatia CMM model), Results-text savings €7,787,765.60 (abstract: €7,787,765) exceed the paper's own tables (€7,757,094) by €30,671.60, and Table 11 contains two reference-type substitutions (consistent with locked spreadsheet references; workbook not seen) — correcting only those, assuming Tables 5/6 inputs were intended, flips the modelled 3-year net from +€92,869 (+€0.67 per patient-year) to −€786,632 (−€5.69 per patient-year) over 138,308 patient-years (not unique patients), dominant in-model versus the discussion's 'not necessarily dominant… modest cost'. This is a model correction, not observed savings; affordability is unchanged either way, amounts are small, inconsistency is not fraud, no budget appropriation on the printed figure was traced, and authors/journal were not contacted.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/croatia-cmm-budget-impact}
}
```

### `ketoconazole-monograph-citation-mismatch` — Preliminary

> Patil, T. (2026). Ketoconazole OTC label documents: 19 of 25 cite monographs that do not list ketoconazole — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`ketoconazole-monograph-citation-mismatch/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.102.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: of 25 OTC ketoconazole SPL documents effective 2024-2026 in openFDA (the entire OTC corpus), 19 documents (76.0% of documents) cite M005 (8), M032 (8), or 505G(a)(3) (3), none of which lists ketoconazole; M005+M032 alone are 16/25 documents. Comparator NDA020310 5 documents/1 labeler, no-application 1, ANDA 0. Documents, not products, cartons, patients, shipments, or sales; listed is not shipped; no individual product is asserted unapproved or noncompliant; no labeler contacted.

```bibtex
@misc{patil2026_ketoconazole_monograph_citation_mismatch,
  author       = {Patil, Tanmay},
  title        = {Ketoconazole OTC label documents: 19 of 25 cite monographs that do not list ketoconazole — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (ketoconazole-monograph-citation-mismatch/), version v0.102.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: of 25 OTC ketoconazole SPL documents effective 2024-2026 in openFDA (the entire OTC corpus), 19 documents (76.0% of documents) cite M005 (8), M032 (8), or 505G(a)(3) (3), none of which lists ketoconazole; M005+M032 alone are 16/25 documents. Comparator NDA020310 5 documents/1 labeler, no-application 1, ANDA 0. Documents, not products, cartons, patients, shipments, or sales; listed is not shipped; no individual product is asserted unapproved or noncompliant; no labeler contacted.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/ketoconazole-monograph-citation-mismatch}
}
```

### `dpd-boxed-warning-propagation` — Preliminary

> Patil, T. (2026). DPD boxed-warning listed-document census: capecitabine 3 all-miss of 9 (2 plus Accord unresolved) vs IV fluorouracil 0 of 14 — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`dpd-boxed-warning-propagation/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.103.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: in the 2026-12-29 snapshot, about 15 months after the 2025-10-03 Xeloda supplement added boxed DPD/DPYD-testing language, 3 of 9 capecitabine ANDA applications with Prescription status, a listed SPL, and an active NDC listing list only pre-duty SPLs without the phrase — read as 2 plus Accord mechanism-unresolved (six supplements approved 2026-06-09 content unverified; ASHP reported Accord temporarily discontinued 2026-12-16), with MSN the one marketed-verified stale case and Teyro marketing unverified; 6 are applicant-hit (2 mixed). In the separate IV fluorouracil stratum under dated 505(o)(4) letters, 0 of 14 applications are all-miss. Strata never pooled; documents are not patients; listed is not shipped; absence is not noncompliance (no dated capecitabine deadline found); DailyMed rescue 0 of 18.

```bibtex
@misc{patil2026_dpd_boxed_warning_propagation,
  author       = {Patil, Tanmay},
  title        = {DPD boxed-warning listed-document census: capecitabine 3 all-miss of 9 (2 plus Accord unresolved) vs IV fluorouracil 0 of 14 — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (dpd-boxed-warning-propagation/), version v0.103.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: in the 2026-12-29 snapshot, about 15 months after the 2025-10-03 Xeloda supplement added boxed DPD/DPYD-testing language, 3 of 9 capecitabine ANDA applications with Prescription status, a listed SPL, and an active NDC listing list only pre-duty SPLs without the phrase — read as 2 plus Accord mechanism-unresolved (six supplements approved 2026-06-09 content unverified; ASHP reported Accord temporarily discontinued 2026-12-16), with MSN the one marketed-verified stale case and Teyro marketing unverified; 6 are applicant-hit (2 mixed). In the separate IV fluorouracil stratum under dated 505(o)(4) letters, 0 of 14 applications are all-miss. Strata never pooled; documents are not patients; listed is not shipped; absence is not noncompliance (no dated capecitabine deadline found); DailyMed rescue 0 of 18.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/dpd-boxed-warning-propagation}
}
```

### `nhanes-audiometry-age-band-flip` — Preliminary

> Patil, T. (2026). NHANES audiometry age-band flip: pooled hearing-loss headline mixes ages 20-69 and 70+ cycles — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`nhanes-audiometry-age-band-flip/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.104.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: Mo et al. (2024) pooled 19.1% hearing-loss headline (n=15,498) mixes five NHANES cycles examining ages 20-69 (14.2-15.6%) with three examining ages 70+ (64.5-79.9%); no cycle examined all adults 20+, so 19.1% is a disjoint-band mixture, not an adult prevalence, and pooled severity/subgroup increases do not estimate change in a fixed adult population. Mo disclosed the alternating bands; band-restricted cells are quotable (20-69: 15.6% to 14.9% crude endpoints, no clear change established; 70+: 79.9% to 64.5% across the 2017 instrument change). Sensitivity illustration only, not a corrected prevalence; no correction/critique found in sources searched 2026-12-30.

```bibtex
@misc{patil2026_nhanes_audiometry_age_band_flip,
  author       = {Patil, Tanmay},
  title        = {NHANES audiometry age-band flip: pooled hearing-loss headline mixes ages 20-69 and 70+ cycles — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (nhanes-audiometry-age-band-flip/), version v0.104.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: Mo et al. (2024) pooled 19.1% hearing-loss headline (n=15,498) mixes five NHANES cycles examining ages 20-69 (14.2-15.6%) with three examining ages 70+ (64.5-79.9%); no cycle examined all adults 20+, so 19.1% is a disjoint-band mixture, not an adult prevalence, and pooled severity/subgroup increases do not estimate change in a fixed adult population. Mo disclosed the alternating bands; band-restricted cells are quotable (20-69: 15.6% to 14.9% crude endpoints, no clear change established; 70+: 79.9% to 64.5% across the 2017 instrument change). Sensitivity illustration only, not a corrected prevalence; no correction/critique found in sources searched 2026-12-30.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/nhanes-audiometry-age-band-flip}
}
```

### `gwas-catalog-plural-parameter-consumer-receipt` — Preliminary

> Patil, T. (2026). GWAS Catalog plural-parameter consumer receipt: one extra letter silently shrinks returned records — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`gwas-catalog-plural-parameter-consumer-receipt/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.105.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: EBI GWAS Catalog prose teaches plural show_child_traits while OpenAPI declares singular show_child_trait; in tested endpoints/traits the plural is silently ignored (release 2026-12-08, verified 2026-12-30 ET). A pinned downstream script in openai/plugins (map_locus_to_gene.py, commit e9ae26d8) sends the plural by default: asthma 914 of 4,150 association records (22.0%) not returned, breast cancer 2,422 of 3,141 association records (77.1%) not returned, asthma 67 of 372 study records (18.0%) not returned — records, never people, and no usage denominator is claimed. At default settings the breast-cancer top-25 anchor set flips (trait-query shape 6 of 25 anchors differ; explicit-efo_id shape 8 of 25); asthma top-25 anchors do not flip. Trap novelty is owned by GWASLab/ToolUniverse; the receipt plus flip is the candidate novel unit, no prior report found in searches 2026-12-30. Distinct from gwas-ancestry-multiplicity. Anchor flip only; end-to-end final-gene flip not proven.

```bibtex
@misc{patil2026_gwas_catalog_plural_parameter_consumer_receipt,
  author       = {Patil, Tanmay},
  title        = {GWAS Catalog plural-parameter consumer receipt: one extra letter silently shrinks returned records — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (gwas-catalog-plural-parameter-consumer-receipt/), version v0.105.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: EBI GWAS Catalog prose teaches plural show_child_traits while OpenAPI declares singular show_child_trait; in tested endpoints/traits the plural is silently ignored (release 2026-12-08, verified 2026-12-30 ET). A pinned downstream script in openai/plugins (map_locus_to_gene.py, commit e9ae26d8) sends the plural by default: asthma 914 of 4,150 association records (22.0%) not returned, breast cancer 2,422 of 3,141 association records (77.1%) not returned, asthma 67 of 372 study records (18.0%) not returned — records, never people, and no usage denominator is claimed. At default settings the breast-cancer top-25 anchor set flips (trait-query shape 6 of 25 anchors differ; explicit-efo_id shape 8 of 25); asthma top-25 anchors do not flip. Trap novelty is owned by GWASLab/ToolUniverse; the receipt plus flip is the candidate novel unit, no prior report found in searches 2026-12-30. Distinct from gwas-ancestry-multiplicity. Anchor flip only; end-to-end final-gene flip not proven.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/gwas-catalog-plural-parameter-consumer-receipt}
}
```

### `va-formulary-decision-lag` — Preliminary

> Patil, T. (2026). VA formulary decisions by October 2026 for FDA CDER novel drugs approved in 2025 — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`va-formulary-decision-lag/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.106.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: by October 2026, VA PBM formulary newsletters (21 listed issues, January 2025-October 2026; no September 2025 issue listed, numbering continuous) had published a first disposition for 28 of 46 FDA CDER novel drugs approved in 2025 (60.9%): 24 Not Added, 4 Added with prior authorization, 0 Added without prior authorization (substantially by-design for a novel cohort), and 18 with no decision in the archive as of October 2026 (right-censored, not rejected). Among the 28 decided only, 24/28 (85.7%) were Not Added and median approval-month to newsletter-month lag was 8.5 months (calendar-month index, decided-only, never population rates); among 34 approved by October 2025, 23/34 (67.6%) were decided by October 2026, decided-within-12-months bounded 16/34-26/34. Two blind coders agreed exactly, drug by drug. Formulary status is not dispensing or access: Not Added drugs remain obtainable via VA nonformulary request pathway. Distinct from branded-formulary-rejections and step-therapy-exception-denials; never pool, never a rejection rate. Latest prior systematic look located: GAO-10-776 (2010).

```bibtex
@misc{patil2026_va_formulary_decision_lag,
  author       = {Patil, Tanmay},
  title        = {VA formulary decisions by October 2026 for FDA CDER novel drugs approved in 2025 — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (va-formulary-decision-lag/), version v0.106.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: by October 2026, VA PBM formulary newsletters (21 listed issues, January 2025-October 2026; no September 2025 issue listed, numbering continuous) had published a first disposition for 28 of 46 FDA CDER novel drugs approved in 2025 (60.9%): 24 Not Added, 4 Added with prior authorization, 0 Added without prior authorization (substantially by-design for a novel cohort), and 18 with no decision in the archive as of October 2026 (right-censored, not rejected). Among the 28 decided only, 24/28 (85.7%) were Not Added and median approval-month to newsletter-month lag was 8.5 months (calendar-month index, decided-only, never population rates); among 34 approved by October 2025, 23/34 (67.6%) were decided by October 2026, decided-within-12-months bounded 16/34-26/34. Two blind coders agreed exactly, drug by drug. Formulary status is not dispensing or access: Not Added drugs remain obtainable via VA nonformulary request pathway. Distinct from branded-formulary-rejections and step-therapy-exception-denials; never pool, never a rejection rate. Latest prior systematic look located: GAO-10-776 (2010).},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/va-formulary-decision-lag}
}
```

### `eucast-fda-breakpoint-band` — Preliminary

> Patil, T. (2026). EUCAST vs FDA breakpoint discordant band — share of collated EUCAST histogram observations in five selected cells — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`eucast-fda-breakpoint-band/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.107.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed: in collated EUCAST MIC histograms (multiple sources, geographies and decades; not a US clinical sample), the share of observations sitting exactly at the MIC where EUCAST and FDA criteria disagree ranges across five post-hoc illustrative cells from 26/2,679 (0.97%, P. aeruginosa/cefiderocol MIC 2, small numerator) to 1,046/21,147 (4.95%, K. pneumoniae/piperacillin-tazobactam MIC 16/4, EUCAST ATU 16); E. coli/amikacin MIC 8 is 1,134/28,531 (3.97%, EUCAST wild-type/urinary-S vs FDA intermediate), E. coli/gentamicin MIC 4 is 799/78,136 (1.02%), and E. coli/piperacillin-tazobactam MIC 16/4 is 1,224/51,559 (2.37%, ATU 16). No pooled rate and no all-combinations denominator: other discordant combinations exist. The differences are deliberate (including dosing assumptions and FDA's October 2025 aminoglycoside recognition), not FDA lag or error; a category flip is not a treatment change, and these are not resistance rates. Distinct from stic-breakpoint-tables-retained (label-text retention count); never pool.

```bibtex
@misc{patil2026_eucast_fda_breakpoint_band,
  author       = {Patil, Tanmay},
  title        = {EUCAST vs FDA breakpoint discordant band — share of collated EUCAST histogram observations in five selected cells — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (eucast-fda-breakpoint-band/), version v0.107.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed: in collated EUCAST MIC histograms (multiple sources, geographies and decades; not a US clinical sample), the share of observations sitting exactly at the MIC where EUCAST and FDA criteria disagree ranges across five post-hoc illustrative cells from 26/2,679 (0.97%, P. aeruginosa/cefiderocol MIC 2, small numerator) to 1,046/21,147 (4.95%, K. pneumoniae/piperacillin-tazobactam MIC 16/4, EUCAST ATU 16); E. coli/amikacin MIC 8 is 1,134/28,531 (3.97%, EUCAST wild-type/urinary-S vs FDA intermediate), E. coli/gentamicin MIC 4 is 799/78,136 (1.02%), and E. coli/piperacillin-tazobactam MIC 16/4 is 1,224/51,559 (2.37%, ATU 16). No pooled rate and no all-combinations denominator: other discordant combinations exist. The differences are deliberate (including dosing assumptions and FDA's October 2025 aminoglycoside recognition), not FDA lag or error; a category flip is not a treatment change, and these are not resistance rates. Distinct from stic-breakpoint-tables-retained (label-text retention count); never pool.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/eucast-fda-breakpoint-band}
}
```

### `elevidys-age-gate` — Preliminary

> Patil, T. (2026). Elevidys payer age-gate sample — age thresholds in 29 retrieved public U.S. payer policy documents vs the FDA label (sensitivity <6 = 3 of 25/23) — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0] (`elevidys-age-gate/`). Biology Research Records, GitHub repository https://github.com/TanmayPatil-1/biology-research-records, version v0.108.0 (cite the commit you read). Preliminary digital research record (not peer-reviewed), December 30, 2026. Preliminary, AI-assisted, not peer reviewed, document-descriptive only: in a 29-document convenience sample of retrieved public payer/PBM/state policies (document counts only, no enrollment weighting, not covered lives, denial rates, access, or harm), partition 7 cap below age 6 + 2 cap below age 8 (2 documents, 1 Evernorth template) + 12 no upper ceiling as written + 1 Excellus split + 7 no-coverage = 29, against the FDA label ambulatory 4 years and older with no ceiling; sensitivity excluding flagged upcoming/stale/undated documents leaves 25 documents with <6 = 3, and 23 documents with <6 = 3 and no-ceiling = 10, so discordance survives but the unqualified 7 does not; silence is not denial, ambulatory definitions are operationalizations of an undefined label term, same-coder double-code 6/29, and nothing here estimates requests, denials, access, or outcomes. Distinct from bariatric-payer-discordance; never pool.

```bibtex
@misc{patil2026_elevidys_age_gate,
  author       = {Patil, Tanmay},
  title        = {Elevidys payer age-gate sample — age thresholds in 29 retrieved public U.S. payer policy documents vs the FDA label (sensitivity <6 = 3 of 25/23) — Preliminary record [Preliminary, not peer-reviewed; produced with substantial AI assistance (Muse agents directed by Tanmay Patil); licenses: code MIT, written notes/figures/derived aggregate results/data CC BY 4.0]},
  year         = {2026},
  howpublished = {Biology Research Records, GitHub repository (elevidys-age-gate/), version v0.108.0 (cite the commit you read)},
  note         = {Preliminary digital research record, not peer-reviewed. Preliminary, AI-assisted, not peer reviewed, document-descriptive only: in a 29-document convenience sample of retrieved public payer/PBM/state policies (document counts only, no enrollment weighting, not covered lives, denial rates, access, or harm), partition 7 cap below age 6 + 2 cap below age 8 (2 documents, 1 Evernorth template) + 12 no upper ceiling as written + 1 Excellus split + 7 no-coverage = 29, against the FDA label ambulatory 4 years and older with no ceiling; sensitivity excluding flagged upcoming/stale/undated documents leaves 25 documents with <6 = 3, and 23 documents with <6 = 3 and no-ceiling = 10, so discordance survives but the unqualified 7 does not; silence is not denial, ambulatory definitions are operationalizations of an undefined label term, same-coder double-code 6/29, and nothing here estimates requests, denials, access, or outcomes. Distinct from bariatric-payer-discordance; never pool.},
  url          = {https://github.com/TanmayPatil-1/biology-research-records/tree/main/elevidys-age-gate}
}
```
