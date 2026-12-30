# Changelog

## 2026-12-30 — Preliminary package rebuilt for accessibility (not yet published)

Rebuilt from the HUNT-H2 HRSA package skeleton. Accessibility
fixes versus the skeleton README: Preliminary H1 + house status
block + AI line up top; plain-language summary first; tier
definitions stated explicitly at every use (56.5% =
permanent + freestanding + ≥40 h/week; 114 thin-presence
counties = permanent + ≥40 h/week with no freestanding
condition — the skeleton left this distinction to a flag);
results tables in README; Figure 1 with alt text; descriptive
link text (no bare URLs); defined jargon; no-disparity-claim
strata collapse stated with the gradient; one-command
reproduce.sh with download-to-scratch and table comparison;
requirements; MIT + CC BY 4.0 licenses scoped to HRSA/CHR;
data provenance; how-to-cite. One code change versus the
skeleton: scripts/01_verify_sites.py reads the County Health
Rankings file from data/ instead of an internal team path.
No numbers changed (thin-presence counties 114, not the
pre-correction 117). Status remains Preliminary; the full
download reproduction was not rerun in this accessibility build
(independent rerun is a Settled/publish gate, owned by the
rerun lane), and the live register will drift past the
2026-12-29 warehouse snapshot.

## 2026-12-30 — Publish-lane fixes applied, Preliminary publish

Independent fresh-download rerun (exact), claims/novelty audit, and
attacker review applied before publishing: one headline tier
definition (full-tier = permanent + freestanding + ≥40 h/week)
for both the 56.5% site share and the 135 thin-presence CHR
counties / 4.61M residents, with the broader permanent-≥40h floor
(114 / 4.00M) as a labelled sensitivity and the 1,402 permanent
school ≥40h sites named as the wedge; thin-county CSV columns
split CHR vs all-FIPS; withheld-location text corrected (256
blank address, 246 whitespace-blank county FIPS); school volume
stated in the matched UDS 2024 frame with share-ratio wording and
suppression caveat; org gradient demoted (1.31× excluding school
sites, visits/FTE 1.09×, elasticities 0.83 vs 0.13); hours factor
as 1.03–1.06× range; novelty dates corrected (Factbook Dec 4 2026,
AcademyHealth May 31 2026, gov.house Dec 27 2026, KFF on 2025 UDS)
with UDS 2025 disclosure. No disparity claim. Status: Preliminary.
