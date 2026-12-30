# Both groups do worse in rural counties, so the Black–White health-gap ratio is smaller there — a leveling-down replication

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory descriptive replication/extension record, not peer reviewed, not clinical guidance, not causal.
Prepared 2026-12-30.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim — the core direction was already published (Cohen et al. 2024 and Rhubart & Santos (Demography 2023), below). Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) · [Scope partition](#scope-partition--core-vs-exploratory-appendix-read-before-quoting) · [Claim (exact wording)](#claim-exact-wording) · [Key numbers](#key-numbers) · [Figures](#figures) · [Methods in brief](#methods-in-brief) · [Limits](#limits--read-before-quoting-any-number) · [Data provenance](#data-provenance--no-raw-data-in-this-record) · [Reproduce](#reproduce-one-command) · [Prior art](#prior-art) · [AI-use disclosure](#ai-use-disclosure) · [License](#license) · [How to cite](#how-to-cite)

## Plain-language summary

In US counties where County Health Rankings (CHR) 2025 publishes separate Black and White health rates, more rural counties are worse for **both** groups — but White rates worsen proportionally more with rurality, so the Black/White **ratio** is smaller in rural counties. That is "leveling down," not a rural advantage for Black residents: the worst absolute cell in the table is Black residents of high-rural counties. Never describe this pattern as rural racial equity, and never quote the ratio without the absolute levels beside it.

1. **(Core) Absolute levels lead.** Median premature death (years of potential life lost before age 75, YPLL-75, per 100,000, age-adjusted) by %rural tertile of the analytic counties: Black **13,156 → 15,559 → 16,510**; White **8,023 → 10,379 → 12,273** (low → mid → high rural; n = 1,433 counties). Both groups are worst off in high-rural counties.
2. **(Core) The ratio compresses.** The median county Black/White YPLL ratio falls **1.62 → 1.45 → 1.35** across the same tertiles (Black-population-weighted median: 1.70 → 1.42 → 1.34). The life-expectancy gap (Black − White, median county) narrows **−4.5 → −3.9 → −3.1 years** (n = 1,267), while both groups' life expectancy falls rural (Black 72.7 → 69.8 y; White 77.4 → 73.0 y).
3. **(Core) The driver is White worsening faster, proportionally.** Log-level slopes on %rural (0→1 scale, paired counties): White YPLL **+0.537** vs Black **+0.278**; within-state (state fixed effects): +0.364 vs +0.202. Both slopes are positive — both groups worsen rural.
4. **(Core) It survives the obvious attacks, with one honest null.** Within-state log-ratio slope −0.162 (state-clustered SE 0.034, 95% CI −0.230 to −0.094, p = 1.5×10⁻⁵); population weighting strengthens it (−0.480 Black-pop-weighted); South-only and non-South-only, every rural definition, and excluding unreliable/small counties all agree in sign. **But the within-state absolute YPLL gap slope is null** (−250/100,000 per unit rural, p = 0.57): the proven claim is relative (ratio) compression plus life-expectancy-gap narrowing, not a within-state absolute-gap decline.
5. **(Core caveat, inseparable) Selected counties.** Black YPLL is published for only 1,443 of 3,152 counties (45.8%), covering 97.7% of the Black population. In ≥80%-rural counties only 23.5% of counties report it (88.8% of that band's Black population). The "high-rural" cell is high-rural counties with enough Black residents to report — largely Southern — not rural America in general. Ecological, descriptive, non-causal; selective migration cannot be separated from place effects in county aggregates.

**Words used below:** *YPLL-75* = years of potential life lost before age 75 per 100,000 (age-adjusted; a death at 35 counts far more than a death at 70). *Tertile* = thirds of the analytic counties sorted by %rural (median %rural 11% / 43% / 99% for YPLL). *State fixed effects (FE)* = comparisons only among counties in the same state. *Clustered SE* = standard error allowing counties in the same state to be correlated. *Weighted median* = median county when counties count in proportion to population.

Also in this package: [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md), `code/`, `results/` (aggregates only), `figures/`.

## Scope partition — core vs exploratory appendix (read before quoting)

**The whole record remains Preliminary.** **Core:** the YPLL absolute levels + ratio gradient, the life-expectancy levels + gap gradient, the leveling-down driver slopes, and the Table 2/3 robustness set, in CHR 2025 race-specific county aggregates. **Supporting (not co-primary):** premature age-adjusted mortality (same death data family as YPLL) and preventable hospital stays — both lose significance under full controls, so neither carries the claim alone. **Exploratory appendix:** the cause/age decomposition (homicide, firearm, child/infant mortality compress; injury/overdose/suicide vanish within-state), the low-birthweight and Hispanic/White negative controls, and every subgroup cut. Anything unlisted is appendix. Appendix numbers must never be headlined without the exploratory tag.

## Claim (exact wording)

> In County Health Rankings 2025 race-specific county aggregates (premature death and life expectancy pooled 2020–2022), among the 1,433 counties with published Black and White premature-death (YPLL-75) rates and a %rural value, median Black YPLL rose across %rural tertiles from 13,156 to 16,510 per 100,000 and median White YPLL from 8,023 to 12,273, while the median county Black/White ratio fell from 1.62 to 1.45 to 1.35. Among 1,267 counties with both-race life expectancy, the median Black−White gap narrowed from −4.5 to −3.9 to −3.1 years as both groups' life expectancy fell. The within-state slope of log YPLL ratio on %rural (0–1) was −0.162 (state-clustered SE 0.034, p = 1.5×10⁻⁵); the within-state absolute-gap slope was null (p = 0.57). This is a descriptive, ecological replication/extension of Cohen et al. (2024), driven by proportionally faster White worsening ("leveling down") in selected reporting counties; it is not evidence of rural racial equity and not a causal effect of rurality.

## Key numbers

Every number below is in `results/` (`table1_absolute_levels.csv`, `table2_regressions.csv`, `table2b_level_slopes.csv`, `table3_sensitivities.csv`, `selection_coverage.csv`, `appendix_cause_age.csv`, `results.json`). SEs are clustered by state throughout (G/(G−1) correction, t with G−1 df; G = 50 states in the YPLL sample — Connecticut's 8 counties lack %rural and drop out).

**Table 1 — absolute levels first, ratio/gap second (median county; tertiles within each outcome's analytic sample)**

| Outcome | Tertile (median %rural) | n | Black median | White median | Ratio median | Gap median | Ratio, Black-pop-wtd median |
|---|---|---:|---:|---:|---:|---:|---:|
| YPLL-75 /100k (core) | low (11%) | 478 | 13,156 | 8,023 | 1.62 | +4,792 | 1.70 |
| | mid (43%) | 477 | 15,559 | 10,379 | 1.45 | +4,684 | 1.42 |
| | high (99%) | 478 | 16,510 | 12,273 | 1.35 | +4,213 | 1.34 |
| Life expectancy, y (core) | low (9%) | 423 | 72.7 | 77.4 | — | −4.5 | — |
| | mid (39%) | 422 | 70.6 | 74.8 | — | −3.9 | — |
| | high (86%) | 422 | 69.8 | 73.0 | — | −3.1 | — |
| Premature mortality /100k (supporting) | low → high | 1,433 | 622 → 775 | 395 → 598 | 1.50 → 1.38 → 1.30 | +203 → +171 | 1.57 → 1.26 |
| Preventable hospital stays /100k (supporting) | low → high | 1,281 | 4,000 → 3,746 | 2,530 → 3,059 | 1.57 → 1.33 → 1.22 | +1,468 → +647 | 1.69 → 1.22 |

Note the preventable-stays exception to "both worsen": Black median stays *fall* slightly rural while White stays rise — one reason that outcome is supporting, not co-primary.

**Table 2 — regressions on %rural (0→1 scale; state-clustered SE)**

| Estimand | n | Coef | SE | 95% CI | p |
|---|---:|---:|---:|---|---:|
| log YPLL ratio, unadjusted (core) | 1,433 | −0.259 | 0.036 | −0.331, −0.186 | 3.9×10⁻⁹ |
| log YPLL ratio, state FE (core) | 1,433 | −0.162 | 0.034 | −0.230, −0.094 | 1.5×10⁻⁵ |
| log YPLL ratio, state FE + %Black | 1,433 | −0.161 | 0.034 | −0.229, −0.094 | 1.6×10⁻⁵ |
| log YPLL ratio, state FE + full controls* | 1,349 | −0.091 | 0.038 | −0.168, −0.014 | 0.022 |
| log YPLL ratio, Black-pop-weighted | 1,433 | −0.480 | 0.078 | −0.637, −0.323 | 1.4×10⁻⁷ |
| log YPLL ratio, total-pop-weighted | 1,433 | −0.459 | 0.072 | −0.604, −0.314 | 6.2×10⁻⁸ |
| log YPLL ratio, state FE + Black-pop-wtd | 1,433 | −0.354 | 0.037 | −0.429, −0.279 | 1.3×10⁻¹² |
| Absolute YPLL gap, state FE (core null) | 1,433 | −250 /100k | 435 | −1,124, +624 | 0.57 |
| Life-expectancy gap, unadjusted (core) | 1,267 | +1.79 y | 0.44 | +0.90, +2.68 | 1.9×10⁻⁴ |
| Life-expectancy gap, state FE (core) | 1,267 | +1.46 y | 0.56 | +0.34, +2.58 | 0.012 |
| log Black YPLL level slope (driver) | 1,433 | +0.278 | 0.050 | +0.178, +0.378 | 9.5×10⁻⁷ |
| log White YPLL level slope (driver) | 1,433 | +0.537 | 0.059 | +0.419, +0.655 | 3.6×10⁻¹² |
| log Black / White slopes, state FE | 1,433 | +0.202 / +0.364 | 0.052 / 0.037 | — | 2.7×10⁻⁴ / 2.4×10⁻¹³ |

\* Full controls = %Black, log population, segregation, Black/White income ratio (South is collinear with state FE and omitted). Segregation/income may be mediators, so attenuation is expected; premature mortality (p = 0.14) and preventable stays (p = 0.28) lose significance here — the multi-outcome claim rests on YPLL + life expectancy.

**Robustness (Table 3, all same sign):** quartiles 1.66 → 1.49 → 1.40 → 1.34; quintiles 1.64 → … → 1.34; <20% rural ratio 1.64 (n = 383) vs ≥80% 1.34 (n = 297) and 100%-rural 1.34 (n = 235); South-only slope −0.133 (p = 7×10⁻⁴, n = 983), non-South −0.224 (p = 5×10⁻⁴, n = 450); excluding unreliable-flagged values −0.257 (n = 1,095; 21.8% of Black values are flag=1); Black-pop ≥5,000 −0.259 (n = 820); leave-one-state-out FE coef range −0.183 to −0.153 (50 states); common YPLL+LE sample (n = 1,235, YPLL tertile cuts): ratio 1.62 → 1.44 → 1.34, LE gap −4.6 → −3.7 → −3.2 y; excluding 4 counties with either-race life expectancy >90 y, LE-gap FE slope +1.56 (p = 0.005).

**Exploratory appendix:** cause/age tertile ratios low → high — homicide 8.24 → 5.15 (FE p = 1.5×10⁻⁹), firearm 2.30 → 1.53, child mortality 2.65 → 1.98, infant 2.91 → 2.54; injury, overdose, suicide compression vanishes within-state (FE p = 0.53 / 0.84 / 0.10) — a real boundary. Negative controls pass: low-birthweight ratio 1.97 → 1.96 → 1.98 (FE ≈ 0, p = 0.95, n = 1,378), so this is not a generic rural ratio artifact; Hispanic/White YPLL ratio 0.86 → 0.73 → 0.78 (p = 0.16, non-monotone). Cause-specific pooled years differ by measure (see `DATA_PROVENANCE.md`).

**Selection (must travel with every number):** Black YPLL present in 1,443/3,152 counties (45.8%; 97.7% of Black population, 87.2% of total population); missing counties have median population 14,468, median 100% rural, median 0.97% Black. Availability: <20% rural 88.7% of counties report (98.8% of band Black pop covered) vs ≥80% rural 23.5% of counties (88.8% covered) — 11.2% of Black residents of ≥80%-rural counties live in suppressed counties and are invisible here.

## Figures

![Three-panel line chart, core results. Panel A, absolute median premature death (YPLL-75 per 100,000) by %rural tertile among 1,433 counties: Black median rises 13,156 to 15,559 to 16,510 and White median rises 8,023 to 10,379 to 12,273 from low (median 11% rural) to mid (43%) to high (99%) rural — both groups worst in high-rural counties. Panel B, Black/White YPLL ratio compresses: median county ratio 1.62 to 1.45 to 1.35, Black-population-weighted median 1.70 to 1.42 to 1.34. Panel C, median life expectancy falls rural for both groups (Black 72.7 to 70.6 to 69.8 years; White 77.4 to 74.8 to 73.0 years, n=1,267) while the median Black-minus-White gap narrows from -4.5 to -3.9 to -3.1 years. All panels core, Preliminary.](figures/fig1_absolute_levels_ratio_lifeexp.png)

*Figure 1 (core, Preliminary).* Absolute levels lead (A); the ratio compression (B) is leveling down, and the life-expectancy gap narrowing (C) accompanies falling life expectancy for both groups. Data: `results/figure1_data.csv`. PDF: `figures/fig1_absolute_levels_ratio_lifeexp.pdf`.

## Methods in brief

One open file: CHR 2025 analytic CSV (`analytic_data2025_v3.csv`, 3,152 counties; SHA-256 pinned in code — see `DATA_PROVENANCE.md`). Race-specific county aggregates as labelled by CHR (Black / White); underlying deaths largely NCHS natality/mortality files via CDC WONDER, pooled years per CHR documentation (premature death, premature mortality, life expectancy: 2020–2022 in the 2025 annual release). Analytic sample per outcome = counties with both-race values, positive White (and Black) rate, and %rural (YPLL n = 1,433 — 8 Connecticut counties have both-race YPLL but no %rural; life expectancy n = 1,267). Tertiles are within each outcome's analytic sample, so tertile cutpoints differ slightly by outcome; the common-sample sensitivity above shows this does not drive the pattern. Regressions are OLS/WLS of log ratio (or gap) on %rural (0–1), state fixed effects by within-state demeaning, SEs clustered by state. Population weights use CHR population × race share. No participant-level or controlled data; only aggregate results are written.

**Independent rerun (2026-12-30):** this package's `code/analysis.py` was written independently of the originating worker script (within-state demeaning vs dummy-variable OLS; fresh download, hash-verified) and reproduces every headline number exactly at reported precision; 12 assertions in the script enforce the audited values (ratio tertiles, LE gap, state-FE coef/p, weighting direction, leveling-down slopes, absolute-gap null, region/definition monotonicity, selection shares, negative control, analytic n). Scope: core + appendix tables as shipped. This is an internal AI-assisted rerun, not external peer review.

## Limits — read before quoting any number

- **Leveling down, always.** The ratio is smallest where both groups do worst. Any headline, chart, or quote that shows the ratio/gap without Black and White absolute levels is a misquote of this record. "Rural equity" framing is barred.
- **Selected, ecological, descriptive.** Reporting counties are larger, less rural, and higher-%Black than missing counties (above); the high-rural cell is selected, largely Southern counties. County aggregates cannot separate place effects from selective migration (healthier out-migration, return migration, age structure), and no individual-level or causal claim is made. YPLL/premature mortality are age-adjusted; life expectancy is a period life-table summary, not age-adjusted in the same way, and small-county life tables produce implausible values (4 analytic counties exceed 90 y for one race; excluding them strengthens the LE result).
- **Absolute gap ≠ ratio.** Within-state, the absolute YPLL gap slope is null (p = 0.57); tertile median gaps fall (4,792 → 4,213) largely between states. Do not claim a proven within-state absolute-gap decline.
- **Measurement.** Race on death certificates vs Census denominators may vary by rurality; CHR suppresses small race-specific cells and flags 21.8% of Black YPLL values unreliable (excluding them changes nothing). Pooled years differ across appendix causes. Neighbouring counties are not independent beyond state clustering, so p-values are best read as "not a within-state fluke at state-cluster level," not exact.
- **Age boundary.** Compression is shown for premature mortality / life expectancy. Prior work finds the older-adult (≥65) rural racial gap *widened* over 1968–2016; do not extrapolate this record to older ages.
- **What would change the conclusion:** race-specific rates for the suppressed rural counties (the missing 11.2% of ≥80%-rural Black residents) showing a wider ratio; individual-level data attributing the gradient wholly to migration selection; or a CHR vintage revision moving the tertiles. None is available in open aggregates today.

## Data provenance — no raw data in this record

See [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md). In brief: CHR 2025 analytic CSV from countyhealthrankings.org (open download, no account), re-downloaded to scratch outside the package by `reproduce.sh`, SHA-256 verified, never committed. This package ships aggregate tables/figures only — no county-level rows, no participant-level data. Third-party data remain under their own terms and are not relicensed here.

## Reproduce (one command)

```bash
bash reproduce.sh
```

Downloads the CHR 2025 analytic CSV to scratch outside the package (`OPENBIOLOGY_SCRATCH` to choose the location), verifies its SHA-256, recomputes all tables and Figure 1, and runs the assertions. Exit 0 with `REPRODUCE_STATUS=FULL` means full regeneration; any download/hash/assertion failure exits non-zero with no FULL status (no partial mode). Known non-byte-identical output: the figure PDF embeds a creation date; result CSVs/JSON and the figure PNG are deterministic given the pinned input hash. Python 3.12.3 verified; pinned dependencies in `requirements.txt`.

## Prior art

- **Cohen S, Metcalf E, Brown MJ, Ahmed NH, Nash C, Greaney ML (2024).** A closer examination of the "rural mortality penalty": variability by race, region, and measurement. *Journal of Rural Health* 41(1). DOI 10.1111/jrh.12876. CDC WONDER 2015–19 age-standardized mortality: Black–White difference larger in urban (65.1/100,000) than rural (46.1) counties, both groups worse rural — the core direction of this record, already published. https://pubmed.ncbi.nlm.nih.gov/39198995/ · https://scholarcommons.sc.edu/sph_epidemiology_biostatistics_facpub/844/
- Race × urbanicity county life expectancy 1990–2019 (gaps wider in metro areas): https://pmc.ncbi.nlm.nih.gov/articles/PMC9485214/
- County life expectancy at 25 by race × rurality, 2000–2005 (Jian et al. 2019): https://pdxscholar.library.pdx.edu/cgi/viewcontent.cgi?article=1251&context=sph_facpub
- Differential rural mortality penalty by race (2017): https://pmc.ncbi.nlm.nih.gov/articles/PMC5769119/
- Older-adult (≥65) rural racial gap widened 1968–2016 (age boundary): https://www.ajmc.com/view/all-cause-mortality-disparities-persist-among-black-white-men-living-in-rural-us
- Henning-Smith et al. 2019, *Health Affairs* (majority-composition counties, not race-specific rates): https://stacks.cdc.gov/view/cdc/222937/cdc_222937_DS1.pdf

Extension value over Cohen et al.: updated pooled years (CHR 2025, 2020–2022), continuous %rural with within-state and population-weighted estimates, four outcomes with absolute levels leading, cause/age decomposition with negative controls, and quantified selection coverage. That is a replication record, not a first. Novelty statement: no priority claim is made; the exact multi-outcome continuous-%rural within-state package was not found in the sources above as of 2026-12-30.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil, 2026-12-30), including the originating analysis, an adversarial review, and the independent rerun named in Methods. Preliminary, not peer-reviewed; independent checking is welcomed and should precede citation or any policy/clinical use. Responsibility for the work is Tanmay Patil's.

## License

Code: MIT (`LICENSE-MIT`). Written notes, figures, and derived aggregate results: CC BY 4.0 (`LICENSE-CC-BY-4.0`). Third-party source data (County Health Rankings / NCHS / Census) are not covered by either license, remain under their own terms, and are not relicensed here; no raw source data are included in this package.

## How to cite

Patil, T. (2026). *Both groups do worse in rural counties, so the Black–White health-gap ratio is smaller there — a leveling-down replication* (Preliminary research record, Biology Research Records). Cite with the Preliminary label, the absolute levels, and the selection caveat; do not cite the ratio alone.
