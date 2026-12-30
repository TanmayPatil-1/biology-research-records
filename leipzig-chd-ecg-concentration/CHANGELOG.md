# Changelog

## 2026-12-30 — publish-lane audit fixes (Preliminary)

- Independent-code rerun (fresh PhysioNet download, 87/87 SHA-verified)
  reproduced every headline cell exactly; no participant-identifying
  rows in the package. Stale uptake_census.csv hash in
  DATA_PROVENANCE.md corrected.
- Claims audit fixes: full PhysioNet-required attribution (RRID) and
  ODC-By/CC BY clarifier; Chen v1 concentration warning conceded, v2
  link/DOI corrected; 80.5% denominator stated (17 child-only labels,
  95.3% of child beats); cohort-file child/adult definition and
  >=500-label sensitivity disclosed; census language downgraded
  systematic/exhaustive -> structured with named gaps; Shimizu labeled
  preprint with dual-arm design; effective-N and use-gate wording
  scoped; doctrine citations given URLs.
- Attacker review 20/30, publish Preliminary narrow; wounds ride
  in-record. Settled gates owed are listed in README Reproduction.

## 2026-12-30 — second-pass deepening (independent rerun + systematic census)

- Independent fresh download (87/87 non-waveform SHA-256 verified) and a
  separately written parser reproduce every headline exactly: 113,924
  beats; top-5 61.46% beats / 61.19% time; effective N 12.0/39; top-5
  72.8% of child beats; 9/13 labels >=500 beats child-only; 80.47% of
  beats in child-only labels; headers 1,107.02 vs 1,075.85 claimed min.
- Uptake census upgraded convenience -> systematic: 9 works/repos/
  listings found, 2 split-codable (1 window-level, 1 patient-level).
  Correction: the pediatric classification study's arXiv v2 / journal
  version states the window-level (not subject-independent) split
  explicitly and acknowledges possible optimism; top-1 is 96.22% in v2
  (97.76% was v1). Age/label handling and second-coder self-checks added
  per census row; unstated splits coded unstated, never as misuse.
- Claims audit: generic inter-patient ECG evaluation (de Chazal 2004
  onward) credited as prior art; residue is dataset-specific
  quantification. No prior audit of this dataset found in dated searches.
- Minor correction: annotation-span minus quality sections = 1,094.97
  min (header total minus quality = approx. 1,095.2); both still fail to
  reconcile 1,075.85.


## 2026-12-30 — Preliminary record (deepened)

- Independent fresh download from PhysioNet v1.0.0 (87/87 non-waveform
  files SHA-256 verified); .atr parse reproduces 113,924 beats,
  1,824 Q, 228 quality marks, 2,238 rhythm annotations exactly.
- Concentration: top-5 (all children) 61.5% of beats / 61.2% of time;
  effective N 12.0/39; HHI 0.0833; Gini 0.61 (beats) / 0.63 (time);
  top-5 are 72.8% of beats within the pediatric subset.
- Confounding: child SVT vs adult TOF perfect split, non-overlapping
  age ranges; 9/13 labels ≥500 beats child-only; 80.5% of beats in
  child-only labels.
- Uptake census added (convenience sample): 6 citing/using works,
  2 split-codable — 1 segment-level, 1 patient-level.
- Duration mismatch stands: headers 1,107.02 min vs 1,075.85 claimed
  (+31.17); child channels 18/19/20 vs uniform-19 README.
- Package rebuilt aggregates-only (no per-patient rows): ranked share
  vectors, label-by-group, group×diagnosis, duration reconciliation,
  uptake census; figure with alt text; reproduce.sh asserts headlines.
