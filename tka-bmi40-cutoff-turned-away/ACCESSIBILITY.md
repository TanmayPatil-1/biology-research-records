# Accessibility & staging checklist — TKA Preliminary record (Worker 3/7)

Staging only. Not pushed. Allowlist-built from
`team-f57/worker1-tka/package-tka/` (README.md + reproduce.py) — no tree sweep,
no held material, aggregates only, no raw participant data.

## Allowlist (every file in staging, and why)

| File | Purpose |
|---|---|
| `README.md` | Accessible record: status + plain-language summary before any table; key-numbers tables; figure + embedded alt text; inseparable qualifiers; AI disclosure; not-peer-reviewed; reproduce; licenses |
| `data/key-numbers.csv` | Machine-readable key numbers; `qualifier_do_not_quote_without` column on every row so qualifiers travel with the data |
| `figures/figure1_wilson_pathways.png` | Wilson pathways bar chart; direct labels, colourblind-safe (Okabe–Ito), qualifier footer burned into image |
| `figures/figure1_alt-text.txt` | Standalone alt text + long description (same text embedded in README) |
| `reproduce.py` | Aggregates-only recomputation (copied verbatim from source package) |
| `code/make_figure.py` | Figure regeneration script |
| `LICENSE-MIT` | Code license (house convention) |
| `LICENSE-CC-BY-4.0` | Text/figure/aggregate-data license (house convention) |
| `ACCESSIBILITY.md` | This checklist |
| `CHANGELOG.md` | Version note |

## Accessibility checks

- [x] Plain-language summary is the first substantive section, before tables/figure; jargon (TKA, BMI, eligible, modelled) defined in-line.
- [x] Status (Preliminary / not peer reviewed / not clinical guidance / not a discovery) in the first lines and repeated in figure, caption, alt text, and AI disclosure.
- [x] Headings are hierarchical Markdown (single H1, H2 sections); contents list with anchor links; no heading skipped.
- [x] Tables have header rows; every row carries its qualifier in-row (inseparable); CSV repeats qualifiers per row.
- [x] Figure: alt text contains every plotted value (not "chart showing results"); long description provided; direct bar labels (no legend-only or colour-only encoding); Okabe–Ito colourblind-safe palette; black text on white; ≥11pt labels at render size; qualifier footer inside the image so a screenshot cannot detach it.
- [x] Numbers given as "136 of 256 (53.1%)" — count + denominator + percent together, never a bare percent for patient cohorts.
- [x] Respondent/policy percentages explicitly labelled "not patients" in heading, row, CSV unit column, and never-quote list.
- [x] Links are descriptive (source names + PMID), no "click here"; relative links only inside package.
- [x] Reproduce instructions need only Python 3 stdlib (matplotlib optional, figure only).
- [x] Licenses split code (MIT) vs text/figure/data (CC BY 4.0); third-party sources not relicensed.
- [ ] Not checked: screen-reader pass on rendered GitHub HTML; colour-contrast meter on PNG (palette + black-on-white chosen to pass by construction). Recommend both at publish gate if tooling available.

## Qualifier integrity (never-quote list carried in README)

53.1% ≠ permanent denial (2-y, single centre) · 25.0% above-40 surgery ≠ gate
success or denial · 1,148-vs-83 = modelled, not observed · survey/policy % ≠
patient/lives rates · modelled race/SES eligibility ORs ≠ observed disparities ·
19.1% only with pre-GLP-1 / no-protocol / 2-y qualifiers.

## Known nits for publish gate

- 37/256 computes to 14.5%; published as 14.4% — both shown everywhere.
- Giori ratio computes 13.8:1, PPV 6.7%; published ≈14:1, 6.74% — both shown.
- Index back-link (`../README.md`) not added: staging location unknown until
  publish worker places it; add at placement, per house convention.
