# Vaccine labels name fainting (syncope) but almost never say to observe for 15 minutes — a three-document divergence

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis,
December 30, 2026. Not peer-reviewed. Not clinical guidance.
US documents only.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Anchor wording](#anchor-wording-verbatim) ·
[How the count was built](#how-the-count-was-built) ·
[Prior art](#prior-art) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [How to cite](#how-to-cite) ·
[Related record](#related-record)

## In plain language

**What this is about.** After a vaccination, some people faint. The
medical word for fainting is *syncope*. Three kinds of US document
speak to it, and they do not say the same thing:

1. **Vaccine labels** (official prescribing information) usually
   name syncope, with an untimed action sentence — "Procedures
   should be in place to avoid injury from fainting" — but almost
   never give a timed observation instruction.
2. **Vaccine Information Statements** (VISs, the CDC patient
   handouts) name fainting in most current editions, with no timed
   action. Editions through 2018 carried "Sitting or lying down
   for about 15 minutes can help prevent fainting…"; editions from
   2019 onward checked here do not.
3. **Immunize.org standing-order templates** (pre-written clinic
   instructions a practice signs; some note CDC technical review —
   these are Immunize.org templates, not "CDC standing orders")
   retain the timed sentence verbatim: "To prevent syncope,
   vaccinate patients while they are seated or lying down and
   consider observing them for 15 minutes after receipt of the
   vaccine." All 8 templates checked here carry it.

So the finding is a **three-document divergence**, not an absent
instruction: the timed step lives in standing-order templates and
ACIP/CDC guidance, not in most labels or current VISs.

**What we counted.** On December 30, 2026, we read current US
vaccine labels in DailyMed (document type 53404-0, "VACCINE
LABEL"; 87 original-packager labels hand-validated, 80
content-bearing), keeping one deduplicated label per brand (78)
and then a marketed-sensitivity denominator of 72 label documents
(sensitivity judgment, not verified marketing — see definitions).
For each label: does it name syncope, and does it give a timed
instruction to observe for 15 minutes (seated or lying)? We also
censused all 34 current VIS documents and checked 8 Immunize.org
standing-order templates.

**What we found.** Of the 72 marketed-sensitivity label documents,
55 name syncope (47 via the §5 warnings template, 8 only in
postmarketing/trial lists), but only 1 of 72 (Gardasil 9) gives a
timed 15-minute observation instruction; 54 of 55 syncope-naming
labels lack the timed instruction (they are not silent — most
carry the untimed "procedures should be in place" sentence). In
the adolescent-platform subset (9 brands: HPV, Tdap, MenACWY, MenB
— listed below), 9 of 9 name syncope and 1 of 9 gives the timed
instruction. Of 34 current VISs, 28 name fainting and 0 of 34
(0 of 28 faint-named) carry a 15-minute or sit/lie sentence. Of
8 standing-order templates checked, 8 of 8 carry the timed
sentence.

**Template effective-n, inseparable from those counts.** These are
not 54 independent decisions. The 47 warnings-template labels span
10 labeler names carrying a near-identical §5 template; the VIS
faint sentence is 1 CDC template; the standing-order sentence is
1 Immunize.org template. The census is of a document system:
about three templates diverge on one sentence. Gardasil 9's timed
text is FDA-requested Merck wording from 2009, inherited from
Gardasil — one sponsor's negotiated label, not evidence the other
71 considered and rejected timed observation.

**What this does not show.** No generally applicable FDA mandate
requiring the timed sentence in vaccine labels or VISs was found,
so its absence is **not noncompliance** and not evidence of harm.
Documents are not practice: clinics may observe under standing
orders or local protocol regardless of label text, and actual
observation practice is not measured here (the last national
adherence survey found is from 2008–09; see Prior art).

**Words used below:** *Syncope* — fainting. *Label* — official US
prescribing information. *SPL* — Structured Product Label, the
machine-readable label in DailyMed. *Original packager* — the
company that originally packages the product, vs a repackager.
*Marketed-sensitivity denominator* — the 72 deduplicated label
documents left after removing six named labels in a sensitivity
judgment (Gardasil, Influenza A 2009, Prehevbrio, Menactra, and
two Fluzone Southern-Hemisphere formulations; reasons in
`results/census.csv`); marketed status is **not** verified
dispensing/marketing, SPL marketing-date fields were not used as
proof, and wider denominators are reported alongside.
*Adolescent platform* — the 9 marketed-sensitivity brands for the
routine adolescent platform vaccines: Gardasil 9 (HPV), Boostrix
and Adacel (Tdap), Menveo, MenQuadfi, Penbraya, Penmenvy
(MenACWY-containing), Trumenba and Bexsero (MenB). A broader
29-brand youth-overlapping sensitivity set is also reported; it
includes influenza/COVID/hepatitis/MMR/varicella/DTaP-IPV brands
and is not "aimed at adolescents." *VIS* — Vaccine Information
Statement, CDC patient handout. *ACIP* — Advisory Committee on
Immunization Practices.

## Key numbers

Preliminary, 2026-12-30 snapshot. Counts (n/N) are canonical;
percentages rounded to one decimal and never quotable without
n/N and date. Read each row with its qualifiers before quoting.

| Count (2026-12-30 snapshot) | Value |
|---|---|
| Marketed-sensitivity labels naming syncope | 55 of 72 (76.4%) |
| — of which §5 warnings template / postmarketing-only | 47 of 55 / 8 of 55 |
| Marketed-sensitivity labels with timed 15-min instruction | 1 of 72 (1.4%; Gardasil 9 only) |
| Naming syncope without timed instruction | 54 of 55 (98.2%) |
| Adolescent platform (9 brands): named / timed | 9 of 9 / 1 of 9 |
| Broad youth sensitivity (29 brands): named / timed | 27 of 29 (93.1%) / 1 of 29 (3.4%) |
| Current VISs: faint-named / with 15-min or sit/lie | 28 of 34 / 0 of 34 (0 of 28 faint-named) |
| Standing-order templates checked with timed sentence | 8 of 8 |
| Wider frame, content-bearing: named / timed | 62 of 80 / 2 of 80 |
| Name-search frame (replication): named / timed | 38 of 57 / 2 of 57 |

The 2 timed labels in wider frames are Gardasil and Gardasil 9;
Gardasil is one of the six removed in the marketed-sensitivity
denominator, leaving Gardasil 9 only in the headline 72. Timed
count is 1–2 under every denominator tried, so denominator choice
does not drive the result. US labels only — EU summaries of
product characteristics routinely carry "close observation for at
least 15 minutes" and are out of scope.

## Figure

![Bar chart with two pairs of bars. In the marketed-sensitivity set of 72 vaccine label documents, 55 name syncope but only 1 gives a timed 15-minute observation instruction. In the adolescent-platform subset of 9 labels, 9 name syncope and 1 gives the timed instruction. Full numbers in the text below.](figures/fig1_named_vs_timed.png)

**Figure in words and numbers:** Marketed-sensitivity labels
(denominator 72): 55 name syncope; 1 gives a timed 15-minute
observation instruction (Gardasil 9). Adolescent platform
(denominator 9): 9 name syncope; 1 gives the timed instruction.
Same numbers in the Key numbers table.

*Figure 1: Naming syncope is common; the timed instruction in the
label is rare. Generated by `code/make_figure.py` from
`results/summary.json` only.*

## Claim

> In a December 30, 2026 census of US vaccine labels in DailyMed
> (document type 53404-0; 87 original-packager labels
> hand-validated, 80 content-bearing), the marketed-sensitivity
> denominator of 72 label documents named syncope in **55 of 72**
> (47 warnings-template, 8 postmarketing-only) but carried a
> timed 15-minute observation instruction in only **1 of 72**
> (Gardasil 9, FDA-requested Merck text from 2009); **54 of 55**
> syncope-naming labels lacked the timed instruction while most
> carried the untimed "procedures should be in place to avoid
> injury from fainting" template (10 labeler names). Adolescent
> platform: **9 of 9** named, **1 of 9** timed. All **34**
> current VISs: **28 of 34** name fainting, **0 of 34** carry a
> 15-minute/sit-lie sentence (present in editions through 2018,
> absent in editions from 2019 onward checked). All **8**
> Immunize.org standing-order templates checked carry the timed
> sentence verbatim. ACIP's "should consider" observation
> guidance is an external standard, not an FDA label mandate; no
> generally applicable FDA mandate for the timed sentence was
> found, absence is not noncompliance or harm, and document
> content is not evidence about clinical practice.

## Anchor wording (verbatim)

- **ACIP** (General Recommendations on Immunization, MMWR 2011):
  "Vaccine providers, particularly when vaccinating adolescents,
  should consider observing patients (with patients seated or
  lying down) for 15 minutes after vaccination to decrease the
  risk for injury should they faint."
  https://www.cdc.gov/mmwr/preview/mmwrhtml/rr6002a1.htm
  Verb strength is "should consider" — never required/mandated.
  (2006/2008 formulation was "strongly consider"; do not blend.)
- **CDC administration guidance** (separate, stronger; page dated
  June 23, 2025): "For most vaccines, a 15-minute observation
  period is recommended."
  https://www.cdc.gov/vaccines/hcp/administration/after.html
  The 30-minute COVID tier is an anaphylaxis-history overlay,
  distinct from syncope.
- **FDA label template** (untimed substitute inside labels):
  "Syncope (fainting) can occur in association with
  administration of injectable vaccines, including [BRAND].
  Procedures should be in place to avoid injury from fainting."
  21 CFR 201.57 is general warnings/format law with no
  syncope-specific or 15-minute requirement; HPV timed language
  was product-specific, FDA-requested in 2009.
- **Standing-order template** (Immunize.org): "To prevent
  syncope, vaccinate patients while they are seated or lying
  down and consider observing them for 15 minutes after receipt
  of the vaccine." Templates checked are listed in
  `results/standing_orders_census.csv`.
- **Current VIS template:** "People sometimes faint after medical
  procedures, including vaccination. Tell your provider if you
  feel dizzy or have vision changes or ringing in the ears." No
  15 minutes, no sit/lie. Per-VIS edition dates in
  `results/vis_census.csv`.

## How the count was built

Full steps in `reproduce.md`; per-label classifications with
marketed/platform/broad flags in `results/census.csv` (87 rows),
VIS census in `results/vis_census.csv` (34 rows), standing-order
templates in `results/standing_orders_census.csv` (8 rows). In
brief: frame = every DailyMed SPL of document type 53404-0 minus
repackager labelers and one homeopathic labeler = 87
original-packager labels, each hand-read for
syncope/faint/observe/15-minute/30-minute contexts.
Content-bearing = ≥5,000 characters (80). Dedup = newest
content-bearing label per brand (78). Marketed-sensitivity = 78
minus the six named labels above (72). "Timed" = an
observe/sit/seated/lie/lying instruction within 80 characters of
"15 minutes", hand-read; posture is a separate flag (also 1/72).
Trial-monitoring, reconstitution, thawing, and vial-warming
mentions were excluded by definition — other 15/30-minute
mentions in these labels were those, and no timed
anaphylaxis-observation instruction was found either. Patient
Information / counseling / carton-panel sections in a 35-label
sample carried a timed instruction only for Gardasil/Gardasil 9;
relocation rescue 0. Independent fresh re-download rerun matched
every headline cell; independent hand-validation sample agreed
35/35 on named and timed.

## Prior art

No prior census of syncope-observation language across vaccine
labels, and no analysis of the VIS faint-sentence change, was
found in the searches logged in `prior_art_log.md` (2026-12-30) —
a search-bounded negative, not proof of firstness. Adjacent prior
art caps the novelty and is cited here: 2009 commentary already
noted the HPV vaccine was the only label with the 15-minute wait
(Jackson, "Lying down for vaccinations," 2009), so the
qualitative "only Gardasil" fact is ~17 years old; the new
content is the quantified 2026 three-document census. MMWR 2008
syncope surveillance (80% of episodes ≤15 min; females 11–18).
FDA 2009 Gardasil label strengthening, with stated evaluation of
other labels/VISs. Suh et al., Am J Prev Med 2011: 2008–09
survey, awareness 37% pediatrics / 24% family practice, ~17%
routinely observed adolescents ≥15 min — dated practice context
only, never current adherence; practice since then (pharmacy
channel, COVID-era observation norms) is unmeasured here.

## Limits — read before citing

- **Not a mandate, not noncompliance, not harm.** ACIP "should
  consider" is discretionary practice guidance; no generally
  applicable FDA mandate for the timed sentence was found.
  Setting-dependent discretion may be correct; the gap measured
  is specificity divergence between templates.
- **Documents ≠ practice.** Standing-order templates carry the
  instruction; template presence ≠ adoption ≠ adherence. Nothing
  here shows patients are or are not observed.
- **Template effective-n.** 54/55 is not 54 independent
  omissions (see plain language). Quote counts as documents in a
  template system.
- **Denominator is a sensitivity judgment.** Marketed status not
  verified; retained 72 includes stockpile/military/travel/oral
  products. Wider frames shown; timed count 1–2 in all of them.
- **VIS dating bounded.** Timed sentence present through
  2018-08-24 edition checked, absent from 2019-08-15 edition
  onward; transition Aug 2018–Aug 2019, retained through 2021
  and 2025 batches. No source found stating deliberate removal.
  VIS verification via CDC current-VIS page full text, edition
  date per document in `results/vis_census.csv`.
- **Standing-order census is 8 templates checked**, all carrying
  the sentence; not a census of every template or of clinic
  adoption. Manufacturer web pages not exhaustively audited.
- **One snapshot, US only.** Labels/VISs/templates revise;
  counts as of 2026-12-30 will drift.
- **Preliminary, AI-assisted, not peer-reviewed.** Independent
  rerun, claims audit, full VIS census, and standing-order check
  were completed in the publish lane (2026-12-30); external
  review and any practice/receipt evidence remain open before
  any Settled promotion.

## Reproduce

One command, from this folder:

```bash
bash reproduce.sh
```

Runs `code/verify_census.py` (stdlib only): recomputes every
count from the shipped CSVs — name frame 38/57 & 2/57,
content-bearing 62/80 & 2/80, deduplicated 60/78 & 2/78,
marketed-sensitivity 55/72 & 1/72, adolescent platform 9/9 &
1/9, broad youth 27/29 & 1/29, VIS 0/34 (28/34 faint-named),
standing orders 8/8 — and checks them against the committed
snapshot. To rebuild from source, follow the live DailyMed/CDC/
Immunize.org steps in `reproduce.md` (public endpoints, no
account). Re-running later will move numbers as documents
revise; drift is expected. `code/make_figure.py` regenerates the
figure from `results/summary.json` (needs matplotlib).

Public sources: DailyMed SPL services
(`https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json`,
document type 53404-0), CDC current VIS pages
(`https://www.cdc.gov/vaccines/hcp/current-vis/`), Immunize.org
standing-order templates (URLs in
`results/standing_orders_census.csv`).

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil), including the censuses, hand-validation passes,
and this write-up. Responsibility for the work is Tanmay Patil's.
Not peer-reviewed; not clinical guidance.

## License

Code (`code/`, `reproduce.sh`) is MIT-licensed (`LICENSE-MIT`).
Written notes, the figure, and the derived classifications and
aggregate results are CC BY 4.0 (`LICENSE-CC-BY-4.0`). DailyMed
label content, CDC VIS text, and Immunize.org template text are
not relicensed here; no raw label text is redistributed beyond
short attributed quotations — only per-document classifications
and aggregates.

## How to cite

Tanmay Patil, "Vaccine labels name fainting (syncope) but almost
never say to observe for 15 minutes — a three-document
divergence," Biology Research Records, Preliminary record,
December 30, 2026. Cite counts with denominators, the
three-document framing, and Preliminary status; never the title
alone.

## Related record

Distinct from the polysorbate vaccine own-naming record
(`../polysorbate-vaccine-own-naming/`), which counts ingredient
naming in vaccine labels; this record counts syncope naming
versus timed observation instructions across labels, VISs, and
standing-order templates. The two are not pooled.
