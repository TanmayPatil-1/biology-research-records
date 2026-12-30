# In most sampled NHANES subsample-domain papers, readers cannot tell which survey weight was used

**Status: Preliminary** · AI-assisted analysis · Not peer reviewed · Not clinical guidance

[Back to all records](../README.md)

## Plain summary
CDC calls using the wrong NHANES subsample weight a common processing error. Its January 2026 guidance now says to specify which weight was used; most sampled papers predate that guidance, so this is a retrospective baseline, not non-compliance with guidance that did not yet exist. In 52 eligible sampled subsample-domain papers, only 9 (17.3%) identifiably stated the correct weight after audit recoding; 25 (48.1%) said only generic weighted, 11 (21.2%) stated no weight, 3 (5.8%) were explicitly unweighted, 3 (5.8%) were ambiguous intersections, and 1 (1.9%) stated an explicitly wrong weight. Categories sum to 52.
This is a reporting/identifiability audit. Generic or unstated does not prove wrong. For "did not use the correct weight," text alone bounds prevalence only between 4/52 (explicitly wrong or unweighted) and 42/52 (everyone not identifiably correct).

## Methods
Open-access PMC frame, relevance-ordered stride sample (not a random frame), single coder with dual-check of ambiguous cases; supplements/code not audited. Eligible years were 2015-2019, 2021, 2022, 2025, and 2026 (no 2020, 2023, or 2024 papers); 42/52 predate the January 2026 guidance. Denominator includes DXA/elastography-domain papers as controls; excluding three MEC-only controls gives 9/49=18.4% identifiably correct, so the headline is not driven by them. Intersection papers may have no single correct weight and are reported separately where coded ambiguous. Wilson intervals, where shown in audit materials, are descriptive only because the frame was not random. Audit rows with DOI/PMCID/URL, correct vs stated weight, and verdict are in `results/audit.csv`; `code/summarize_audit.py` recomputes counts. Sampling queries and manual coding judgments are not fully reproducible from shipped artifacts.

## Caveats
The single explicitly wrong paper stated an MEC weight for a PFAS subsample analysis; that is a stated-methods finding, not a misconduct claim. Adjacent prior art on NHANES reporting quality exists (for example Suchak et al. 2025 on design-ignoring analyses); any novelty is confined to subsample-weight identifiability specifically. Next step: random-frame double-coded audit plus estimate fingerprinting. Independent arithmetic rerun reproduced counts conditional on coding; Settled requires that stronger audit.

## Reproduce
Run `python3 code/summarize_audit.py` from this package root to regenerate `results/summary.json` from `results/audit.csv`. No dependencies.

## Sources
- CDC NHANES subsample weights: https://wwwn.cdc.gov/nchs/nhanes/tutorials/module3.aspx
- NCHS guidance (January 2026) is cited as a prospective standard; most sampled papers predate it.

## License / disclosure
Code MIT (LICENSE); authored text/derived aggregates CC BY 4.0 (LICENSE-CC-BY-4.0). Bibliographic source material not relicensed. AI-assisted; not peer reviewed.
