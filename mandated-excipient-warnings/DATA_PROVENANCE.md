# Data provenance
- Source: openFDA drug/label API (api.fda.gov), human Rx, original-packager,
  effective >=2024-01-01; snapshot 2026-12-29. Raw label text processed in
  memory only; aggregates in results/summary.json.
- Mandates: 21 CFR 201.20 (tartrazine), 201.22 (sulfite); phenylalanine
  201.21 arm not yet run.
- Kill criteria pre-stated in PRESTATE.md before counting (2 documented
  amendments: denominator field repair; negation filter after hand-reading).
