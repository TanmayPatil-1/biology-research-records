# Provenance — sexual-identity-spanish-break

- Record: Spanish-ACASI nonspecific sexual-identity answers rose 6.19%
  (pooled 2009–14) to 30.39% (2015–16) after NHANES changed the question
  wording, while English-ACASI stayed flat (1.62% to 2.14%) — age 18–59;
  **Status: Preliminary**, 2026-12-30. Not peer-reviewed, not clinical
  guidance. No first/discovery/priority claim.
- AI disclosure: produced with substantial AI assistance (Muse agents
  directed by Tanmay Patil); responsibility is Tanmay Patil's. Status does
  not transfer through citation, grouping, or linking.
- Source data: NHANES 2009–10, 2011–12, 2013–14, 2015–16, public CDC
  files DEMO_F, SXQ_F, DEMO_G, SXQ_G, DEMO_H, SXQ_H, DEMO_I, SXQ_I from
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<YYYY>/DataFiles/ —
  downloaded fresh at reproduction time to scratch outside the package,
  never redistributed; aggregates only in `results/`. Uptake census:
  EuropePMC search 2026-12-30 + manual full-text coding (8 codable
  papers; `results/uptake_census.csv`). Restricted-era counts:
  transcribed from public NCHS codebooks (`results/rdc_codebook_counts.csv`).
- Download integrity: `reproduce.sh` writes SHA-256 of each downloaded
  file to scratch outputs. Hashes from the 2026-12-30 package-build run
  (fresh download, scratch outside the package):
  DEMO_F 78c4d4a6e5eafa9da3bbb24a90d140fef5d8c0cda932a7ff8ee609288d4fae07;
  DEMO_G eaf0525d1952626885af3e935415a1f66ad62c18698080e7354789c125af252d;
  DEMO_H f8f0cbb3085a323d4cde22349b164878fea1e64dbc404e65b5815c7816b547d7;
  DEMO_I c9297c6c37ae8f78f29be9568fa2a03cf3b112616a39afee04030fc775a66a0d;
  SXQ_F 25979db5d2f946457210fc0e3beaa8cf49bd89a5a435934847815907cd520c66;
  SXQ_G 6546c06e69988c3f8c5bc21f51094112713953e62809e2832b752bc77a62d1b1;
  SXQ_H 291d00ff804e776e0e50d3b17c5eb8b08ed7c8bd88e2f8fd37b07c5678cf0c7c;
  SXQ_I 6db887159ef8607f77ebb741136d829a03f5e5db7c4112cb76fd7f9e54683b52.
- Definitions: variable/wording sources are NCHS codebook URLs in the
  README Prior work section, not memory. Pooling: 2009–14 pooled with
  WTMEC2YR/3; cycle-unique strata. 2017–Mar 2020 and 2021–23 identity
  data are restricted-access and are never pooled here.
- Pre-stated kill criteria: fixed before the language decomposition and
  uptake coding (instrument vs real-change prongs; ≥90% uptake
  acknowledgment demote gate); outcome: instrument account survives,
  uptake 2/8 substantive acknowledge (3/8 any), 0/8 handle language.
- Verification ledger: package-build `bash reproduce.sh` end-to-end run
  2026-12-30: fresh download to scratch outside the package, results +
  figure regenerated, 12/12 headline assertions MATCH,
  REPRODUCE_STATUS=FULL, exit 0 (Python 3.12.3; numpy 1.26.4,
  pandas 2.1.4, matplotlib 3.6.3). Independent rerun MATCH, claims audit, Spanish-text check,
  uptake second check, attacker 23/30 recorded 2026-12-30; fixes applied. Preliminary
  until rerun + claims audit + record-specific gates + logged promotion.
- Duplication check: nearest prior work (Miller & Ryan 2011; Michaels et
  al. 2017; NORC 2016; NCHS analytic notes) differentiated in README
  Prior work. Live repo index recount is a publish-lane step and has not
  been done for this staging package; no record total is quoted here.
- Screening: held-term grep over the exact 18-file staging payload on
  2026-12-30 = 0 hits; credential-pattern grep = 0 true hits (two
  benign matches on the words describing this screen itself, in
  CHANGELOG.md and this file); raw-data filenames = 0; absolute local
  paths / internal codenames = 0. Results are aggregates only; the
  participant identifier appears only as a merge key in analysis code,
  never in outputs. (The held list is coordinator-supplied; it is not
  written into the package.)
