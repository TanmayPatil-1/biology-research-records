# Pre-stated kill criteria — removed-countries census (verbatim from the originating run)
Written 2026-12-30 BEFORE census pull (only B3 Jan-slice lead + count probes seen).

Primary cohort: interventional, StartDate 2015-01-01..2022-12-31 (start<=2022
limits right-censoring). Secondary: 2010-2014 and 2023-2024 starts, reported
separately, never pooled into headline.
Denominator (ever-multicountry): distinct current LocationCountry set UNION
derivedSection.miscInfoModule.removedCountries has size >=2.
Numerator: removedCountries non-empty. "Removed from record" only.

KILL / DOWNGRADE if any:
K1 Headline <5% of ever-multicountry in primary cohort -> kill; 5-<10% -> note-grade only.
K2 >50% of removed-country trials overall WITHDRAWN/TERMINATED, or COMPLETED <25%
   of them -> artifact framing, kill survivor claim. (B3 bar was 70% W/T; tightened.)
K3 Sponsor gradient INDUSTRY vs OTHER <3pp in primary, AND <3pp within PHASE2/PHASE3
   strata -> kill gradient claim (headline may survive alone, downgraded).
K4 Re-add/name artifact: removed-intersect-current in >10% of removed trials, or
   plausible name-change pairs (Turkey/Turkiye variants, Czechia/Czech Republic,
   Macedonia variants, Swaziland/Eswatini, etc.) in >5% of removed trials -> definition
   flawed, kill until cleaned; report cleaned sensitivity either way.
K5 Denominator sensitivity: including ever-single-country-removed and zero-current-
   location trials (ever>=1 with removal) moves a like-for-like share by >5pp, or
   zero-location removed trials are >10% of all removed trials -> headline denominator
   misleading, reframe required.
K6 Hand-validation: <27/30 seeded removed trials confirm (via record-history versions)
   each sampled removed country present in an earlier version's locations and absent
   from current locations -> field not trustworthy as defined, kill.
K7 Novelty: a prior registry-wide census of removedCountries share found in literature
   search -> kill novelty; at most replication/update note.
K8 Per-country: no country with ever-present n>=1000 has removal rate >=5%, and US
   ever-present removal rate <1% -> country-level story trivial, downgrade to trial-level only.
Survive requires K1>=10% plus K2,K4,K5,K6,K7 not triggered.

Outcome vs these criteria is scored in README.md (Claim). K5 partially
triggered (disclosure required) and K6 was not assessable (history
endpoints 404/403, not bypassed); neither is retro-fitted here.
