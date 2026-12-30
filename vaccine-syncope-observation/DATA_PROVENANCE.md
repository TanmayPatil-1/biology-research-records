# Data provenance

**Status: Preliminary** — research record / working analysis,
December 30, 2026. Not peer-reviewed. Not clinical guidance.

Snapshot: 2026-12-30, pulled same day. US documents only.

## Sources

- DailyMed SPL services (public, no account):
  `https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json`
  with `doctype=53404-0` (VACCINE LABEL), plus per-setid SPL XML.
- CDC current Vaccine Information Statement pages:
  `https://www.cdc.gov/vaccines/hcp/current-vis/` — all 34 current
  VIS documents censused, edition dates in `results/vis_census.csv`.
- Immunize.org standing-order templates — 8 checked, URLs in
  `results/standing_orders_census.csv`. Immunize.org templates
  (some CDC technical review), not CDC standing orders.
- ACIP "should consider" observation guidance (MMWR 2011) and CDC
  administration guidance quoted verbatim in README; external
  standards, not FDA label mandates.

## What is shipped

- `results/census.csv` — 87 per-label rows with frame, marketed-
  sensitivity, adolescent-platform, and broad-youth flags.
- `results/vis_census.csv` — 34 VIS rows with edition dates.
- `results/standing_orders_census.csv` — 8 template rows.
- `results/summary.json` — aggregate counts quoted in README.
- `prior_art_log.md` — dated search log.
Classifications and aggregates only; no raw label text beyond
short attributed quotations.

## Known gaps

- Marketed status is a sensitivity judgment, not verified
  marketing/dispensing; retained set includes stockpile/military/
  travel/oral products.
- Standing-order census covers 8 templates, not every template
  or clinic adoption/adherence. Manufacturer web pages not
  exhaustively audited.
- VIS verification via CDC page full text, not PDF-by-PDF.
- No frozen source XML/pages shipped; live re-pull may drift.
