# Methods and limitations — acetylcysteine IV overdosage label residue

Status: Preliminary, 2026-12-31. Not peer-reviewed, not clinical
guidance. This file expands the README's Methods and Limits
sections. Cells were second-coded exact on 2026-12-31 and then
reproduced exactly by a fresh publish-lane re-pull the same day.

## Question

After the November 2024 Acetadote (NDA021539 S-019) label update
adding fatal-overdosage outcomes (anaphylaxis, cerebral edema,
hemolytic-uremic syndrome) to section 10, how many current US
intravenous acetylcysteine label documents contain that wording,
counted in partitions that are never pooled — and which post-duty
applications still lack it?

## Duty timeline (verified against primary FDA sources 2026-12-31)

- November 2024: Acetadote label (NDA021539 S-019, an efficacy
  supplement for a two-bag regimen approved 2024-11-26, not a
  section 505(o)(4) safety supplement) updated;
  Warnings and Precautions, Adverse Reactions, and Overdosage
  sections revised to describe fatal outcomes of acetylcysteine
  overdosage including HUS, seizure/cerebral edema, and anaphylaxis
  (FDA AEMS signal page). Section 10 exact language: "Fatal and
  life-threatening adverse events have been reported following
  acetylcysteine overdosage, including anaphylaxis, cerebral edema,
  and hemolytic-uremic syndrome (HUS). Stop acetylcysteine
  administration in the setting of suspected acetylcysteine
  overdosage and manage as clinically indicated."
- Same supplement: Dosage and Administration (2.1–2.5) revised
  11/2024 — the second propagation marker behind the Glenmark
  selective-propagation receipt, narrowed (its label lists Dosage (2.2, 2.3) only, vs brand 2.1-2.5, two-bag regimen absent; and
  Administration (2.2, 2.3) 11/2024 in Recent Major Changes).
- No section 505(o)(4) letter and no ANDA alignment deadline were
  retrieved. Generic duty is label alignment with the reference
  listed drug; absence is therefore reported as lag/discordance,
  never as noncompliance.

Source links are in `DATA_PROVENANCE.md`.

## Data and frame

- Source: openFDA drug/label endpoint, snapshot frozen 2026-12-31.
  openFDA republishes DailyMed label content.
- Frame pre-stated by the second coder: `generic_name:"acetylcysteine"`
  (21 documents), route INTRAVENOUS only → 13 documents.
  Cross-check `substance_name` frame (23 documents): IV set IDs
  identical (13), no frame leak.
- Route-pure: oral/inhalation acetylcysteine (different reference
  label) excluded, never pooled.
- Unit of count: label documents, except the latest-per-application
  row (applications). Units are never mixed in one rate.
- All 13 documents original-packager; no repackager stratum.

## Marker

Hit = "hemolytic" anywhere in full label text (all fields). The
marker lives in the openFDA `overdosage` field, not `warnings`; a
warnings-only query fabricates 0/21 (field-alias trap, caught in
the hunt and confirmed by the second coder). "Cerebral edema" and
fatal-overdosage wording move with "hemolytic" in every hit.
Glenmark's "fatal" is in section 5.1 hypersensitivity warnings, not section 10 (whose 10-fold narrative says "died"); fatal coded in overdosage field only. The pre-2024 10-fold decimal-error death
narrative, not the new language — correctly a miss.

## Results (second-coded exact, freeze 2026-12-31)

| Partition | Hit | Miss |
|---|---|---|
| IV documents, all | 3/13 (23.1%) | 10/13 |
| Latest label per application | 2/8 (25.0%) | 6/8 (4 stale pre-duty, excluded from headline) |
| Documents effective ≥2024-11-01 | 3/6 (50.0%) | 3/6 = 2 applications (headline residue) |
| Documents effective <2024-11-01 | 0/7 (0.0%) | 7/7 (expected) |
| DailyMed rescue of post-duty misses | 0/3 rescued | 3/3 confirmed absent |

Headline post-duty misses: Glenmark ANDA213693 (eff 2026-05-06,
selective propagation narrowed: 11/2024 Dosage (2.2, 2.3) RMC listed (two-bag absent), section 10
without HUS/cerebral-edema); Onesource ANDA217182 (eff 2026-11-06)
and Hikma ANDA217182 (eff 2026-12-03). Latest-label hits:
NDA021539 (brand + authorized generic), ANDA091684 (Sagent). Stale
pre-duty latest misses, excluded from the headline: Indoco
ANDA215620 (2022), Fresenius ANDA200644 (2022, 2 documents in
frame), Eugia ANDA207358 (2023), Somerset ANDA218397 (2024-06);
plus superseded Xellia ANDA217182 (2023) and a superseded Sagent
ANDA091684 document (2022). All 13 documents are identified in
`results/table_census_13.csv` from the publish-lane re-pull.

DailyMed rescue re-run by the second coder and again at the
publish lane: 0/3 ("hemolytic" 0,
"cerebral edema" 0 in each SPL XML). NDC linkage: every miss
application has finished listings with no marketing end date
(ANDA213693 start 2024-09-25; ANDA217182 latest start 2026-03-31;
stale four likewise listed). Listed is not shipped.

Never quote a pooled route rate, and never quote 6/8 as post-duty
lag.

## Limitations

1. Documents ≠ lives: no patients, prescriptions, dispensing, or
   sales data; listed ≠ shipped; no exposure denominator.
2. Absence ≠ noncompliance: no ANDA deadline in hand; pending
   supplements, discretion, exemptions, and listing artifacts are
   unexcluded explanations.
3. Small denominator: 8 applications / 13 documents; one update
   moves the headline materially.
4. Stale-label share: 4 of 6 latest-label misses are pre-duty
   inertia, not post-duty filings.
5. Word-search risk: differently worded warnings would be missed;
   mitigated for the 3 post-duty misses via DailyMed full text.
6. Snapshot risk: 2026-12-31 freeze; labels revise continuously.
7. Census completeness: all 13 documents individually identified
   on fresh re-pull (exact dates, SPL set IDs in census CSV).
   Company names are openFDA labeler/manufacturer names, not
   verified sponsors; labeler is not necessarily the holder.
   Denominator is listed applications (Rising ANDA203173, approved
   with no label document and no finished listing, is outside the
   frame); ANDA-only latest-label figure is 1/7 beside 2/8.
   Claim is SPL-effective-date lag, never approval-date (all
   generic applications originally approved pre-November 2024).
8. Novelty search (hunt + second coder) found the FDA signal page,
   brand label, mirrors, and one unrelated census; no priority
   claim is made. Never "first".

## What would strengthen or kill this record

- Strengthen: shipped/utilization partition for the 2 post-duty
  miss applications, or a retrieved ANDA alignment deadline; a
  re-freeze on/after 2027-05-06 (30 months post-supplement) still
  showing the residue.
- Kill/demote: both post-duty applications harmonize before
  packaging (residue becomes stale-label inertia only); discovery
  that a miss application is discontinued/not marketed in a way
  that empties the frame; a wording variant that rescues the
  misses on re-pull.
