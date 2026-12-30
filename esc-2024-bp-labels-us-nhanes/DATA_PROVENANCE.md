# Data provenance — esc-2024-bp-labels-us-nhanes

- Sources: CDC NHANES public-use files, Aug 2021–Aug 2023 (DEMO_L, BPXO_L,
  BPQ_L, MCQ_L, DIQ_L, GHB_L, BIOPRO_L, ALB_CR_L) and 2017–Mar 2020
  pre-pandemic (P_DEMO, P_BPXO), from
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{2021,2017}/DataFiles/.
- Pull date: 2026-12-30 (exact re-run matched headline Δ=0.00pp).
- Access terms: public-use files, no account needed. Source data remain
  under providers' terms, are not relicensed, and are not redistributed.
- What ships: aggregate estimates only (results/aggregates.csv, 75 rows;
  results/figure_data.csv). Raw downloads go to scratch outside this tree
  and are deleted by the analysis workflow.
- Small-cell rule: smallest headlined denominator is n=5,863; pool
  components with small n are shown only inside the aggregate table.
