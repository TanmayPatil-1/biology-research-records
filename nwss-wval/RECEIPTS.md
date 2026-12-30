# Downstream re-use receipt set (search-bounded; live re-verification 2026-12-30)

Appendix to the Preliminary `nwss-wval` record (not peer-reviewed,
not clinical guidance). In plain language: this page lists who
else publishes numbers built from CDC site WVAL values and how
they combine sites — by averaging (mean-type, the pattern the
host record warns can be dominated by extreme tail values), by
median (median-guard), or by bounded/passthrough methods. It is
an availability/method receipt only: no distorted published
value is shown anywhere on this page. "WVAL" is CDC's wastewater
viral activity level; "site-week" is one site's value for one
pathogen in one week (see host record glossary).

Denominator, stated honestly: 10 named products with a stated WVAL
aggregation method found across G8–the appendix audit, of which one is CDC itself (the
originator, not downstream). Of the 9 non-CDC products: 3 mean-type,
3 median-guard, 3 bounded/passthrough. Plus 2 literature mean-aggregation
items (not in denominator). Search-bounded receipt set (3 mean-type of 9 non-CDC found;
not a census of all re-users). This audit fetched every URL below live (text only) on 2026-12-30:
10/10 resolve; 9/10 match the stated method exact; CDC matches on median
aggregation generally (national = median of jurisdictional WVALs since
Aug 2026) — the the appendix audit "state = median of sites" phrasing was not explicit in
the fetched page text and is trimmed here.

## Mean-type WVAL aggregation (3/9 non-CDC products + 2 literature)
- Rhode Island DOH: statewide WVAL = weighted average, larger-population
  facilities weighted more. https://health.ri.gov/data/wastewater-monitoring
  (already in published record) — live re-verified 2026-12-30.
- California Cal-SuWers (CDPH): regional/statewide = population-weighted
  average of sewershed WVALs; own WVAL modifications + outlier removal
  stated on page; state/regional summaries last updated 12/25/2026.
  https://skylab.cdph.ca.gov/calwws/ — live re-verified 2026-12-30.
- oanor API: national endpoint "Weekly median and mean site WVAL".
  https://www.oanor.com/docs/cdc-wastewater-api — LIVE re-verified the appendix audit
  (was search-index-only in G8/G9; gate closed). National mean is
  tail-exposed in principle; distortion magnitude not audited (API key).
- Literature: Ontario WSI weekly mean WVAL aggregated regional/provincial
  (own-computed WVAL, not CDC field) https://www.alphaxiv.org/abs/10.1101/2025.02.07.25321887
- Literature: spatial-aggregation study evaluates unweighted + pop-weighted
  WVAL aggregation vs median https://link.springer.com/article/10.1186/s12982-026-02934-7

## Median guard (CDC + 3/9 non-CDC)
- CDC itself: median WVAL aggregation; national = median of jurisdictional
  WVALs (Aug 2026 update); Winsorization at 99th percentile Aug 2026.
  https://www.cdc.gov/wastewater/about/wval.html — live re-verified 2026-12-30.
- OutbreakLens: state/national/county median WVAL.
  https://episurveillance.com/about-data/ — live re-verified 2026-12-30.
- FluFollower/FluTrack: state median, ≥3 sites, excludes site WVAL >500
  (and <0) and carried-forward repeats. https://flufollower.com/methodology/
  — live re-verified 2026-12-30.
- South Carolina DPH: median WVAL across plants.
  https://dph.sc.gov/diseases-conditions/infectious-diseases/wastewater-surveillance
  — live re-verified 2026-12-30.

## Bounded / passthrough (3/9 non-CDC)
- Pipeworx CDC MCP: population-weighted mean of category rank 1–5 (bounded,
  not raw-mean poisoning). https://www.pipeworx.io/packs/cdc/ — live-verified 2026-12-30.
- data.co: raw site WVAL passthrough API/MCP, no aggregation stated.
  https://data.co/datasets/cdc-nwss-wastewater-activity-levels — live-verified 2026-12-30.
- Pennsylvania PaWSS FAQ: WVAL explained (own calculation may differ
  slightly from CDC), no mean WVAL aggregation stated; population weighting
  stated only for variant percentages.
  https://www.pa.gov/content/dam/copapwp-pagov/en/health/documents/topics/documents/environmental-health/WSS%20Dashboard%20FAQ.pdf
  — live re-verified 2026-12-30.

## Novelty check
No source found reporting the =1.0 floor share, >10^6 tail census, VA/OK
concentration, or population gradient. Closest prior: CDC method page
(Winsorization Aug 2026, new-site lab baseline) and Sharon Lohr category-
threshold analysis https://www.sharonlohr.com/blog/2026/8/31/wastewater-viral-activity-level-maps
— neither censuses the raw-field distribution. Novelty owned only at
appendix grain; standalone estimand already published by us (nwss-wval).
