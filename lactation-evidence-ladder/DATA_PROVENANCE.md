# Data provenance — lactation evidence ladder

- Source: openFDA drug-label bulk partitions
  (https://download.open.fda.gov/drug/label/drug-label-NNNN-of-0014.json.zip),
  snapshot `last_updated` 2026-12-29, 266,582 SPL records. Harmonized subset
  carries `openfda.*` fields; Rx restriction (37,696 labels) and all
  generic/substance/manufacturer keys are defined on that subset.
- Feasibility stage (API counts, 2026-12-30): `code/01_feasibility_counts.py`,
  `results/feasibility_counts.json` (corrected co-carry 7,468/19,591 = 38.1%).
- Census stage: `code/02_census.py` + `code/classifier.py` (classifier v2,
  standalone stdlib; v1 patterns plus general guard/phrasing fixes).
  Classifier v2 frozen before fresh blinded validation; standalone package
  copy verified identical rung output to the frozen v2 on all 300 blinded
  validation segments (0 mismatches).
- Blinded validation: stratified 30/predicted rung over substance-set
  representative labels (most-recent effective_time, tie smallest label id).
  V1 round seed 20261231 (FAILED, became development set); v2 round seed
  20270102 excluding v1 keys. Coding files contained segment text + blind ID
  only; hand codes hashed before prediction keys were opened. Sole coder:
  AI agent. Aggregates + confusion matrices in `results/handval_summary.json`;
  no label text or per-label dump is redistributed in this package.
- LactMed cross-check: random sample seed 20261232, 12 single-substance
  classifier-R1 keys, monographs checked via web search 2026-12-30
  (NCBI Bookshelf; a few summaries via pages quoting LactMed verbatim).
  `results/lactmed_crosscheck.json`.
- Prior art verified via web search 2026-12-30: Byrne et al. JAMA Network
  Open 2020 (human lactation data 2.8%, 8/290); Patel et al. J Pediatr 2023
  (5%, 23/422).
- Raw pulls are not redistributed; reproduce downloads to scratch and
  deletes bulk partitions after extraction. See `data/README.txt`.
