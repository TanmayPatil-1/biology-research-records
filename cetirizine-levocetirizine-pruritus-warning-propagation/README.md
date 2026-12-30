# Cetirizine/levocetirizine discontinuation-itching warning: how far it had spread through public label documents by late 2026 (Preliminary, not peer reviewed)

**Status: Preliminary research record, not peer reviewed.** Counts are a
snapshot frozen **2026-12-30** (openFDA vintage 2026-12-29) and drift as
label documents update; re-freeze before quoting. Independent rerun and second coding matched headline cells at this freeze.

## Plain-language summary

In May 2025 the FDA warned that stopping cetirizine (Zyrtec) or levocetirizine (Xyzal) after long-term daily use can, rarely, cause severe itching; it said it was revising prescription labeling and would subsequently request the warning on over-the-counter Drug Facts labels. Supplement approval letters for the cited brand (NDA) holders show that request was a CBE Supplement Request letter dated 2025-07-11; when generic (ANDA) holders were asked was not verified, and no dated OTC compliance deadline was identified, so absence of the warning from a label document is not noncompliance.

This record counts how often the standardized warning sentence — for OTC
labels, "in rare cases, you may experience itching after stopping
cetirizine…" — actually appears in the public label documents (called SPL
documents, for Structured Product Labeling) held in the openFDA/DailyMed
repository, in a freeze dated 2026-12-30.

**Bottom line, with qualifiers that must travel with the numbers:** In single-substance SPL label documents frozen 2026-12-30 (openFDA vintage 2026-12-29) and effective on or after 2026-09-01, the exact standardized sentence was present in 33/88 cetirizine OTC documents (applications any-present 12/23, all-present 8/23) and 1/17 levocetirizine OTC documents (applications any-present 1/5); documents, not cartons, patients, or sales; absence is not noncompliance. Among levocetirizine Rx documents effective on or after 2026-01-01 (a different effective-date floor, so not a like-for-like channel contrast) it was present in 12/17 documents; documents, not cartons, patients, or sales; absence is not noncompliance. These are documents, not cartons, patients, products, or sales; a document without the sentence does not prove the printed carton on a shelf lacks the warning. Levocetirizine OTC documents are concentrated: 11/17 documents are one application (ANDA210375), so the application count 1/5 governs interpretation. The share was rising through 2026, so this is a lagging-propagation snapshot, not a final state.

## Figure

![Two bar charts of the share of SPL label documents containing the exact
discontinuation-itching warning phrase, frozen 2026-12-30; documents are
not cartons, patients, or sales, and absence is not noncompliance. Panel A,
cetirizine over-the-counter single-substance documents by effective-date
stratum: before 2025-05-16, 0 of 144 (0%); 2025-05-16 to 2025-12-31, 2 of
60 (3%); first half of 2026, 5 of 60 (8%); July–August 2026, 8 of 26
(31%); on/after 2026-09-01, 33 of 88 (38%). Panel B, headline strata:
cetirizine OTC effective on/after 2026-09-01, 33 of 88 (38%);
levocetirizine OTC effective on/after 2026-09-01, 1 of 17 (6%);
levocetirizine prescription effective on/after 2026-01-01, 12 of 17
(71%). All values are also in the table below.](figure-warning-propagation.png)

## Results table

Every row is single-substance SPL label **documents** frozen 2026-12-30
(openFDA vintage 2026-12-29), searched for the exact phrase ("itching after
stopping" for OTC; "pruritus after discontinuation" for Rx — pruritus is
the medical word for itching). Documents are not cartons, patients, or
sales; absence is not noncompliance. Machine-readable version with
per-row qualifiers: [`data/table.csv`](data/table.csv).

| Stratum (documents) | Exact phrase present | Qualifiers (inseparable) |
|---|---|---|
| Cetirizine OTC, effective ≥2026-09-01 | 33/88 | Original-packager-flagged documents 32/78; applications with any document present 12/23, all-present 8/23; all 88 documents' NDCs listed-current in the FDA NDC directory (listed ≠ shipped) |
| Levocetirizine OTC, effective ≥2026-09-01 | 1/17 | Original-packager-flagged 1/6; applications any-present 1/5 |
| Cetirizine OTC, effective ≥2026-01-01 | 46/174 | Original-packager-flagged 45/137; children-brand proxy 9/32 |
| Levocetirizine OTC, effective ≥2026-01-01 | 3/24 | Original-packager-flagged 3/12 |
| Cetirizine OTC, effective 2025-05-16–2025-12-31 | 2/60 | Trajectory stratum; propagation rising through 2026 |
| Cetirizine OTC, effective before 2025-05-16 | 0/144 | Pre-communication baseline; exact phrase absent |
| Levocetirizine Rx, effective ≥2026-01-01 | 12/17 | Original-packager-flagged 3/3 — absent documents are all original-packager flag absent in openFDA (flag missing, not proven flag-absent labeler status); flag-present documents 3/3; pre-2025-05-16 baseline 0/18 |
| Cetirizine Rx, effective ≥2026-01-01 | 2/9 | **Weak cell — do not headline:** denominator includes 2 intravenous documents; the exact phrase pre-existed in 2 cetirizine Rx documents effective before 2025-05-16; oral-only 2/7 |
| DailyMed rescue check, absent OTC documents effective ≥2026-09-01 | 0/71 rescued | Absent documents re-fetched as DailyMed SPL XML and re-searched (exact and near-context): cetirizine 0/55, levocetirizine 0/16 rescued |
| DailyMed rescue check, absent Rx documents effective ≥2026-01-01 | 0/12 rescued | Near-context hits are pre-existing adverse-event/discontinuation wording, not the new warning |

Trajectory (cetirizine OTC single-substance documents, exact phrase, same
freeze and qualifiers): effective before 2025-05-16 **0/144**;
2025-05-16–2025-12-31 **2/60**; first half of 2026 **5/60**; July–August
2026 **8/26**; effective ≥2026-09-01 **33/88** (applications any-present 12/23, all-present 8/23; documents, not cartons, patients, or sales; absence is not noncompliance) — rising, then plateauing
around one-third to one-half in late-2026 monthly strata, not converging
to all documents.

## What this does NOT prove

- It does not show what is printed on cartons currently on store shelves.
  Shelf stock and print lag are not publicly observable at scale; this
  record is scoped to SPL label documents only.
- Absence of the phrase is **not noncompliance**. No dated OTC compliance
  deadline was identified, the FDA's 2025-07-11 request letter is verified
  via innovator (brand) approval letters, and per-holder request timing
  for generic (ANDA) holders was not verified — do not imply every generic
  holder was asked on that date or faced a deadline.
- Documents are not products, patients, or sales; one application can have
  many documents, and document counts weight labelers/package configurations, not
  exposure.
- A document's effective date is its SPL version date, not a print or
  ship date; strata are document-vintage strata, not exposure strata.
- Bare words "pruritus" or "itching" are pre-existing indication /
  adverse-event wording and must never be quoted as the new warning; only
  the exact standardized phrases were counted.
- The cetirizine Rx cell (2/9 documents, qualifiers above) is weak and
  must not be headlined.
- Nothing here estimates how often the itching itself occurs; the FDA
  communication reported 209 cases against very large OTC use.

## Methods in brief

Full openFDA `drug/label` sets for cetirizine hydrochloride (427 documents)
and levocetirizine dihydrochloride (82 documents), frozen 2026-12-30, all
text fields searched including the principal-display-panel (carton front)
field — 0 exact-phrase hits there and 0 panel-only rescues. Exact phrases:
"itching after stopping" (OTC) and "pruritus after discontinuation" (Rx).
Alias variants ("itching after discontinuation", "pruritus after stopping",
"severe itching") had 0 hits; an itch/discontinuation proximity search
added no OTC documents beyond the exact phrase. Documents were partitioned
by Rx/OTC × molecule × single-substance/combination × original-packager
flag × effective-date stratum, with application/manufacturer collapse.
Absent headline documents were re-fetched as DailyMed SPL XML (rescue
0/71 OTC and 0/12 Rx documents, qualifiers in table). Marketed-status
join: all headline documents' NDCs listed-current in openFDA `drug/ndc`
(listed ≠ shipped). No prior census of this warning's label propagation
was found in web search on 2026-12-30; coverage of the FDA communication
itself is extensive.

The 2025-07-11 CBE request date is evidenced only for the cited NDA holders; per-holder ANDA request timing was not verified and no dated OTC implementation deadline was identified in the sources retrieved (the CBE request letter itself was not retrieved), so no elapsed-time or noncompliance inference is made for generic documents. Some cited supplements were Prior Approval rather than CBE, so 2026 approval dates partly reflect FDA review time.

Bare 'pruritus' and bare 'itching' are pre-existing indication/adverse-event wording (e.g. bare 'itching' in 88/88 headline cetirizine OTC documents) and must never be quoted as the new warning; only the exact standardized discontinuation phrases count.

The original-packager flag in openFDA is present-or-missing in these strata, never explicitly false; 'flag-absent' means flag missing, not proven repackager status. Cetirizine absent documents are concentrated (top-3 absent applications = 28/55 absents). DailyMed rescue included a positive control (present documents 13/13 found in XML; absent 0/71). Scope is oral cetirizine hydrochloride / levocetirizine dihydrochloride single-substance documents. Whitespace-normalized matching and broader proximity variants added zero documents at re-freeze. Script run order for a live re-freeze: scripts/census.py, then scripts/analyze.py and scripts/rescue_marketed.py.

## Reproduce

Offline check + figure regeneration (asserts every headline value above
against `data/table.csv`):

```
python3 reproduce.py
```

Live re-freeze from public APIs (no key; counts drift as SPLs update, so
this produces a new freeze, not an exact replay):

```
python3 reproduce.py --live
```

which runs `scripts/census.py` (openFDA census, flags only, label text
discarded) → `scripts/analyze.py` (strata) → `scripts/rescue_marketed.py`
(DailyMed SPL XML rescue + NDC listed-status join).

## Primary sources

- FDA Drug Safety Communication, 2025-05-16:
  https://www.fda.gov/safety/medical-product-safety-information/cetirizine-or-levocetirizine-drug-safety-communication-fda-warns-about-risk-severe-itching-after
- Supplement approval letters citing the Agency's CBE Supplement Request
  letter dated 2025-07-11 (examples): NDA019835/S-055 (Zyrtec tablets,
  approved 2026-06-11)
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/019835Orig1s055ltr.pdf ;
  NDA021621/S-018 (chewables)
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/021621Orig1s018ltr.pdf ;
  NDA022155/S-031 (oral solution)
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/022155Orig1s031ltr.pdf ;
  NDA022429/S-026 (capsules)
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/022429Orig1s026ltr.pdf ;
  NDA209090/S-007 (Children's Xyzal solution)
  https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/209090Orig1s007ltr.pdf
- Data: openFDA `drug/label` and `drug/ndc` APIs; DailyMed SPL XML service.

## AI disclosure

Produced by an AI agent (Muse Spark) under human direction from public
FDA/openFDA/DailyMed sources. Aggregates only; no participant data; no
outreach or contact made. Preliminary, not peer reviewed; not clinical guidance.
