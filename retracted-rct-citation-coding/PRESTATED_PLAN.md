# Pre-stated plan (written 2026-12-30, BEFORE any coding of citing papers)

## Sampling
CENSUS attempt: all 114 SR/MA/guideline citations (2024-2026) to the 66 retracted-in-2023 RCTs
from Team H worker7, re-enumerated via Europe PMC CITES: + PUB_TYPE filter.
Unit = citing-paper x retracted-trial pair. If a citing paper cites 2 cohort trials, 2 pairs.
No sampling unless census enumeration fails; uncodable pairs (no open full text) stay in
denominator and are reported with Manski bounds (all-uncodable-yes / all-uncodable-no),
never silently dropped. Codable-subset rate is headline only if codable share >=50%.

## Coding (per pair, open full text only; no paywall bypass)
(a) Role: POOLED/INCLUDED (in included-studies/characteristics table, forest plot,
    quantitative synthesis, or results text as an included study) vs
    CITED-ONLY (intro/discussion/background/reference-list only) vs
    EXCLUDED (named in excluded-studies table/text, incl. exclusion for retraction) vs UNCLEAR.
(b) Retraction acknowledged: "retract*" in citing full text referring to this trial
    (or any retract* mention if clearly generic screening) vs not mentioned.
(c) Knowability: citing search date (abstract/methods "searched up to/until/on") vs
    retraction-notice date; fallback received/submitted date; else publication date
    flagged as weak proxy. Categories: search-after-retraction / search-before / unknown.
(d) Direction of reliance: relied-upon (pooled or cited as supporting evidence) /
    cautionary-or-excluded / neutral-background.

## Kill criteria (headline = "retracted trials are being pooled unacknowledged")
KILL/DOWNGRADE headline if ANY:
K1. Pooled+unacknowledged+search-after-retraction pairs <5 absolute AND <10% of codable pairs.
K2. Codable share <50% of 114 (then only bounded statement allowed, no population rate).
K3. Majority of pooled+unacknowledged pairs had search dates BEFORE retraction
    (could not have known) -> reframe as pipeline-lag, not screening failure.
SURVIVOR (Preliminary record warranted) if >=10 pairs OR >=15% of codable are
pooled+unacknowledged, with at least half of those search-after-retraction or
submitted-after-retraction, and codable share >=50%.
Intermediate zone (5-9 pairs): Preliminary warranted only as bounded audit note,
headline must carry absolute count, not a rate-led claim.

## Attack
Blind re-code of a random 30-pair subsample (seed fixed in script) from extracted
snippets with first-pass labels hidden, plus a strict-rule algorithmic variant
(table/forest-plot evidence only). Report disagreement rate; adjudicate disagreements
by re-reading full text and keep the more conservative label.
