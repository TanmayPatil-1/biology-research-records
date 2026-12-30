# European 2024 blood-pressure labels applied to US adults (NHANES 2021–2023): 57.24% "elevated", but most do not meet the drug trigger at this visit — a label census, not treatment need

[Back to Biology Research Records — index of all records and their status labels](../README.md)

> **Status: Preliminary** — exploratory research record, not peer reviewed,
> not clinical guidance. Prepared 2026-12-30. Preliminary means numbers may
> change as checking continues. "Settled" in this repository is an internal
> checking label (independent re-run + claims audit + record gates in
> `GATES.md` + logged promotion), not peer review; passing two checks alone
> is not Settled. Status does not transfer through citation, grouping, or linking.
>
> Produced with substantial AI assistance (Muse agents directed by Tanmay
> Patil); responsibility is Tanmay Patil's. No first, discovery, or priority
> claim is made.

**Contents:** Plain-language summary · Scope partition · Claim · Key numbers ·
Figures · Methods in brief · Limitations — read before citing · Data
provenance · Reproduce · AI-use disclosure · License · How to cite

## Plain-language summary

Europe's 2024 guideline (ESC) calls blood pressure "non-elevated" only below
120/70, stricter than the US "normal" below 120/80. What happens if that
European label is applied to measured blood pressure in US adults?

1. (Core) In NHANES Aug 2021–Aug 2023 (adults 20+, n=5,863, one exam visit),
   **27.13%** are ESC non-elevated, **57.24%** ESC elevated, and **15.63%**
   at or above 140/90. A slice of **20.59 percentage points** (43.1% of
   US-normal adults) is US-normal but ESC-elevated, entirely because the
   lower number (diastolic) is 70–79.
2. (Core) "Elevated" does **not** mean drugs: 34.60 points of all adults are
   ESC-elevated but below 130/80, so they do not meet the ESC
   ≥130/80 drug-consideration trigger at this visit (lifestyle/monitoring
   pathway if confirmed at this level) — including the
   whole 20.59-point slice. The untreated group that could even be
   considered for drugs spans a single-visit scenario range of **2.30 to
   15.65 points** (holding this visit's classification fixed, before
   confirmation and the lifestyle period) — not bounds on eventual
   eligibility and not a single eligibility number.
3. (Exploratory) Crude observable-risk-marker shares in the relabelled slice
   were similar to the non-elevated group despite a different age mix
   (no adjusted or outcome claim), and the same pattern appears in the
   2017–Mar 2020 cycle (53.43% elevated) — period-specific levels, no trend
   claim.

What this does not show: hypertension prevalence, treatment need, or that
either guideline is wrong. One visit's readings are not a diagnosis; ESC
diagnosis requires confirmation or out-of-office measurement.

**Words used below:** *ESC* — European Society of Cardiology; *systolic /
diastolic* — the top / bottom blood-pressure numbers, in mmHg; *pp* —
percentage points, the arithmetic difference of two percentages; *SE* —
standard error, a measure of sampling uncertainty; *NHANES* — the US
National Health and Nutrition Examination Survey; *drug band* — ESC-elevated
and at or above 130/80 (the same range as US stage 1); *SCORE2* — a
Europe-calibrated cardiovascular risk score that cannot be transported to
this US sample, which is why the drug-consideration pool is bounded, not
estimated; *eGFR / ACR* — kidney-function / urine-albumin measures.

## Scope partition — core vs exploratory appendix

- **Core:** 2021–23 ESC category census, US-vs-ESC slice, drug-consideration
  pool scenarios.
- **Exploratory appendix (never headline without the tag):** risk-marker
  profile of the slice, within-visit fragility, 2017–Mar 2020 replication.

## Claim (exact wording)

Single-visit measured BP, adults ≥20, NHANES Aug 2021–Aug 2023 (n=5,863,
MEC weights, Taylor SEs, protocol mean of readings 2–3): ESC 2024
non-elevated (<120/70) **27.13% (SE 0.94; 64.3M)**, elevated (120–139/70–89)
**57.24% (SE 0.83; 135.6M)**, ≥140/90 **15.63% (SE 0.86; 37.0M)** of 237.0M
weighted adults. US-normal-but-ESC-elevated slice **20.59pp (SE 0.63;
48.8M)** = 43.1% of US-normal, entirely diastolic 70–79. ESC-elevated and
<130/80: **34.60pp (SE 0.84; 82.0M)** do not meet the ESC ≥130/80
trigger at this visit. Untreated drug band **15.65pp (SE 0.60; 37.1M)**
is a ceiling scenario and, with observable high-risk proxies
(diabetes/CVD/eGFR<60), **2.30pp (SE 0.25; 5.45M)** a floor scenario —
single-visit classification held fixed, before confirmation/lifestyle;
neither bounds eventual eligibility (broad-CKD floor incl. ACR≥30:
2.92pp; only the broad version partitions: 2.92+12.73=15.65, the
0.62pp gap from the strict floor being ACR-only). ESC elevated ≠
drug treatment indicated; this is not hypertension prevalence (medication/
history excluded from categories).

## Key numbers

On a phone this table may scroll sideways; read each row in full, with its
qualifier, before quoting a number.

| Quantity | Estimate (SE) | Denominator / n | Uncertainty | Source file + field |
|---|---|---|---|---|
| ESC non-elevated <120/70 | 27.13% (0.94), 64.3M | adults ≥20 with BP, n=5,863 | design-based Taylor | `results/aggregates.csv` headline/ESC non-elevated |
| ESC elevated 120–139/70–89 | 57.24% (0.83), 135.6M | same, n=5,863 | design-based Taylor | `results/aggregates.csv` headline/ESC elevated |
| ≥140/90 | 15.63% (0.86), 37.0M | same, n=5,863 | design-based Taylor | `results/aggregates.csv` headline/ESC >=140/90 |
| US-normal but ESC-elevated slice | 20.59pp (0.63), 48.8M; 43.1% of US-normal | n=5,863; US-normal n=2,589 | design-based Taylor | `results/aggregates.csv` headline/diastolic slice |
| ESC-elevated & <130/80, below trigger at this visit | 34.60pp (0.84), 82.0M | n=5,863 | design-based Taylor | `results/aggregates.csv` pool/below-trigger row |
| Untreated drug band (ceiling scenario) | 15.65pp (0.60), 37.1M | n=5,863 | design-based Taylor | `results/aggregates.csv` pool/ceiling-scenario row |
| Floor scenario, observable high-risk proxy | 2.30pp (0.25), 5.45M (broad CKD 2.92pp) | n=5,863 | design-based Taylor | `results/aggregates.csv` pool/floor-scenario row |
| (Exploratory) 2017–Mar 2020 elevated / slice | 53.43% (1.04) / 17.69pp (0.63) — period-specific, no trend | n=7,648 | design-based Taylor | `results/aggregates.csv` cycle2017_20 |

Full aggregate table (75 rows): `results/aggregates.csv`.

## Figures

![Preliminary, not peer-reviewed. Horizontal bar chart, percentage points of all US adults 20+ in NHANES 2021-2023 (n=5,863, single-visit measured BP): ESC elevated 57.24, of which below the drug trigger at this visit (below 130/80) 34.60; US-normal but ESC-elevated diastolic slice 20.59; untreated drug band ceiling scenario 15.65; floor scenario with observable high-risk proxies 2.30; scenario range holds this visit fixed, before confirmation/lifestyle. Core result. ESC elevated is a label census, not treatment need or hypertension prevalence. Same numbers in the key-numbers table.](figures/fig1_esc_scenarios.png)

*Figure 1 (core). The 57.24% "elevated" label decomposes mostly into people
below the drug trigger at this
visit (34.60pp, 60.4% of the elevated band); the drug-consideration pool
is the 2.30–15.65pp single-visit scenario range, not a point estimate. Figure data:
`results/figure_data.csv`.*

## Methods in brief

NHANES public files (2021–23 primary; 2017–Mar 2020 replication), protocol
BP = mean of readings 2–3 (fallback reading 1; diastolic 0 = missing), MEC
weights, Taylor-linearization SEs. Diabetes proxy: diagnosis or HbA1c ≥6.5;
CVD proxy: self-reported conditions; eGFR from creatinine (2021 CKD-EPI);
ACR from urine albumin/creatinine. An exact re-run reproduced the headline
(27.13/57.24/15.63, Δ=0.00pp). The 2025 AHA/ACC guideline retained US
thresholds, so the ESC <120/70 label is not US practice. European
reclassification studies own the concept (Italy, Paris, Türkiye, Germany,
2025–26); no US/NHANES ESC-2024 census was found in searches on 2026-12-30.
First-found US weighted census in a bounded search on 2026-12-30, with
the European prior art above in the same breath; residue itemised as
weighted census + decomposition + pool scenarios + cross-cycle
replication, nothing more. Risk proxies are unconfirmed (single HbA1c /
self-report / single creatinine; ACR≥30 is not moderate–severe CKD), and
treated 6.96 + untreated 15.65 = 22.61 vs drug band 22.64 (0.03pp
medication-status missing). Whether isolated diastolic 80–89 meets the
ESC drug trigger must be verified against the primary guideline before
publish (see GATES.md).

## Limitations — read before citing

- **Single visit, inseparable from the headline:** no confirmation or
  out-of-office measurement, which ESC diagnosis requires; 58.51% of the
  slice has mean diastolic 70–74, within 5 mmHg of the threshold.
- Pool scenario range is wide (2.30–15.65pp) because SCORE2 is
  Europe-calibrated and some ESC risk criteria are unobserved in NHANES;
  confirmation/lifestyle can shrink even the floor, and repeat
  measurement can move people across 130/80 — never quote either end as
  "the" eligible pool. Creatinine missing for 9.95% of the
  untreated drug band.
- Categories exclude medication/history, so treated-controlled adults can
  sit in "non-elevated"; this is not hypertension prevalence.
- Risk-marker comparison is cross-sectional, unadjusted, no outcomes.
- Cycle levels are period-specific (pandemic-era cycle, nonresponse);
  no trend or causal claim across cycles.
- Barred readings: "57% need treatment"; hypertension prevalence; "US
  guideline wrong"; an outcome-risk claim for the slice.

## Data provenance

Summary here; full record in `DATA_PROVENANCE.md`. [CDC NHANES public data
files](https://wwwn.cdc.gov/nchs/nhanes/); [NCHS Data Brief 511 (US
≥130/80-or-meds, for contrast)](https://www.cdc.gov/nchs/products/databriefs/db511.htm).
Aggregates only ship here; no respondent-level rows. Source data remain
under their providers' terms and are not relicensed (see License).

## Reproduce (one command, honest status)

```sh
bash reproduce.sh
```

Expected status: **FULL for the aggregate table** (exit 0 if downloads
succeed): downloads fresh public NHANES files to scratch outside this tree,
regenerates the aggregate table there, asserts 57.24 / 20.59 / 2.30, and
redraws the figure to scratch. It does not overwrite committed `results/`.
What it does not regenerate: the literature/novelty search. Python 3.12.3
verified 2026-12-30; see `requirements.txt`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil, 2026-12-30). Preliminary, not peer-reviewed; independent checking is
welcomed and should precede citation or clinical use. Publish-lane independent re-run matched exactly and the binding attacker
score is 20/30 conditional (2026-12-30); claims-audit must-fixes are
applied in this staging and a re-audit of this artifact is still owed
(see `GATES.md`). Responsibility is Tanmay Patil's.

## License

Code: MIT (`LICENSE-MIT`). Written notes, figures, and derived aggregate
results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data are not covered by
either license, remain under their providers' terms, and are not
relicensed or redistributed here.

## How to cite

Tanmay Patil. European 2024 blood-pressure labels applied to US adults
(NHANES 2021–2023): 57.24% "elevated", but most do not meet the drug trigger at
this visit — a label census, not treatment need. Biology Research Records,
Preliminary, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/esc-2024-bp-labels-us-nhanes
— cite this component record with its Preliminary status and the commit you
read. No DOI assigned. See `CITATION.cff`.
