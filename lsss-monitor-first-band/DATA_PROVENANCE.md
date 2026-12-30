# Data provenance
NHANES 2017–March 2020 pre-pandemic public-use XPT files, downloaded
fresh 2026-12-30 from
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/ .
Raw files are never packaged; reproduce.sh re-downloads to scratch
outside the package, verifies SHA-256 + row counts, and deletes the
scratch copy. Aggregates only in this package.

| File | Rows | SHA-256 |
|---|---|---|
| P_DEMO.xpt | 15560 | 2e46c6c26bf77cd8989f64011ace12cbf42c0f3e03414eb59acc5328c8f87913 |
| P_BIOPRO.xpt | 10409 | f242cb9f9da5787f77d81ffb02822350e01cea4adf072d23bc96eb008182010c |
| P_BPQ.xpt | 10195 | 88af3557dd185cee2533c94c5302b361e89a54eb50754704f35d4e8120868c02 |
| P_KIQ_U.xpt | 9232 | e1f6cc9b6b06c826731b453a77c8b44acd53f03e254f1a0690a0c6e3598d2e15 |
| P_RXQ_RX.xpt | 32962 | 0ee30345ccfee5ce0ff55e51fca4dec7389d3a8e985c59485d13400e9ec2ee2e |
| P_BPXO.xpt | 11656 | 5edbcb81e99fe8dad38deb8b642570278b200c525d88ffa29ae3ceb4dd38bde4 |
| P_DR1TOT.xpt | 14300 | 02cf0fcb15cdef9442594747a6699c43a65fd280f0f807e82ca0b888b0d97b5e |
| P_DIQ.xpt | 14986 | 79153f799fc2171792771c4aa250029c62807f14915f1f81405b03233b1e5ae3 |
| P_GHB.xpt | 10409 | dac9e423f56041c2ec46486cb16be16d3347e0a81a575985882ffad5a60e1195 |

Weights WTMECPRP (MEC) / WTDRD1PP (dietary receipt rows);
Taylor-linearized SEs with SDMVSTRA/SDMVPSU. Exam BP = mean of
available BPXOSY1–3/BPXODI1–3. eGFR 2021 CKD-EPI creatinine
(race-free). Kidney flag eGFR<60 or KIQ022=1. Hyperkalaemia flag serum
K>5.0 mmol/L (LBXSKSI). Drugs by explicit generic-name lists matched on
whole tokens of RXDDRUG (see README Methods; no substring matching).
Receipt-census sources and URLs: results/receipt_census.csv (searched
2026-12-30; NHS ramipril primary page verified 2026-12-30).
