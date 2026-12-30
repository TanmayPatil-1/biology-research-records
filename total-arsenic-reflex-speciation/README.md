# Preliminary: At the ≥10 µg/L speciation reflex, 97.7% end toxic <35 µg/L; even at total ≥35, 91.7% do (NHANES adults, no seafood abstinence)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

## In plain language

A urine "total arsenic" test adds together toxic inorganic arsenic (from water, rice, soil) and a mostly harmless seafood form, arsenobetaine. Some labs only split the forms ("speciation") when total arsenic is at least 10 µg/L, and use a toxic-arsenic reference of <35 µg/L (and flag ≥20 µg/L as 'considered toxic' in interpretive text). In NHANES 2015–March 2020 adults who got both tests (n=4,765), **8.76% had total arsenic ≥35 µg/L, but 91.7% of them (95% CI 88.0–95.5) had a toxic-part sum below 35 µg/L** after speciation — median toxic sum 13.1 µg/L (unweighted sample median), median arsenobetaine share 70.9% of the total (unweighted). Only 0.72% of all adults were high on both. A high total-arsenic number, on its own, is usually dominated by arsenobetaine (median share 70.9%, unweighted), consistent with a seafood source, rather than crossing the toxic-sum reference; the speciation step is what carries the clinical meaning. Total ≥35 µg/L is an analytic stratum here, not a laboratory flag — the cited pathway already speciates automatically at total ≥10 µg/L, and NHANES participants had no 48-hour seafood abstinence, so reclassification in an abstinent clinical pathway would be smaller. Mayo's interpretive text also states inorganic/toxic arsenic ≥20 µg/L is 'considered toxic'; by that line 76.6% (95% CI 70.1–83.1) of total-≥35 adults fall below 20 µg/L and 23.4% (16.9–29.9) remain at or above it. 'Reclassified' means only toxic sum <35 µg/L, not 'not toxic'. This does not show any individual's result is safe — toxic sums below 35 are not zero exposure, and DMA (counted in the toxic sum here) has its own toxicity debate.

Table 1. Reclassification by total-arsenic threshold (survey-weighted adults; CIs Taylor-linearized, clipped to 0–100%).

| Total arsenic ≥ threshold | Adults (n) | Share of population | Toxic sum <35 µg/L |
|---|---:|---:|---:|
| 10 µg/L (reflex trigger) | 1,720 | 31.34% | 97.7% (96.6–98.8) |
| 20 µg/L | 911 | 15.5% | 95.3% (93.2–97.5) |
| 35 µg/L | 508 | 8.76% | **91.7% (88.0–95.5)** |
| 50 µg/L | 331 | 5.95% | 88.9% (83.4–94.3) |
| 100 µg/L | 129 | 2.22% | 85.7% (78.2–93.1) |

![Line chart, NHANES 2015–March 2020 adults with both arsenic tests (n=4,765): share whose speciated toxic sum is below 35 µg/L, by total-arsenic threshold — 97.7% at ≥10 µg/L (n=1,720), 95.3% at ≥20 (n=911), 91.7% at ≥35 (n=508), 88.9% at ≥50 (n=331), 85.7% at ≥100 (n=129); survey-weighted, 95% CI whiskers, axis truncated at 60%. Preliminary.](figures/fig1_reclassification_by_threshold.png)

*Figure 1 (Preliminary). Source: `results/by_threshold.csv`; axis truncated at 60%.*

## Claim

Among US adults in NHANES 2015–16 + 2017–March 2020 with both total and speciated urinary arsenic (n=4,765), 91.7% (survey-weighted, 95% CI 88.0–95.5; n=508, 455 reclassified) of those with total arsenic ≥35 µg/L had a speciated toxic sum (arsenous + arsenic acid + MMA + DMA, the Mayo Clinic Laboratories reporting definition) below 35 µg/L. Jointly, 8.04% (6.77–9.31) of adults were total-high/toxic-not-high versus 0.72% (0.36–1.08) high on both — roughly 11 total-only highs per both-high. Per cycle the ≥35 reclassification was 91.2% (2015–16) and 92.0% (2017–Mar 2020).

## Supporting checks

- **Reflex yield:** at the ≥10 µg/L speciation trigger (31.34% of adults), 97.7% end toxic <35 and 91.6% end toxic <20 µg/L.
- **Falsification:** nobody with total <10 µg/L (n=3,045) had toxic sum ≥20 µg/L (max 11.6) — the trigger does not miss toxic highs in this sample.
- **Arsenobetaine majority:** 80.6% of total-≥35 adults had arsenobetaine >50% of total; 92.2% at total ≥100.
- **Exclude DMA:** inorganic + MMA alone was <35 µg/L in 100% (508/508) of total-≥35 adults — DMA is what pushes the toxic sum over 35 when it crosses.
- **Creatinine-corrected (toxic sum <35 µg/g creatinine in both cases):** total ≥35 µg/g (n=461) reclassified 94.0% (91.7–96.3); total ≥50 µg/g (n=310), 92.0% (88.6–95.3).
- **Subgroups (total ≥35):** reclassification 90.5% female, 92.8% male; 92.6/90.0/92.7% by age 18–39/40–59/60+; 94.2% non-Hispanic (NH) White, 91.9% NH Black, 91.5% Hispanic, 83.5% (77.3–89.7) NH Asian — lower in NH Asian adults (reason not tested here), but still a large majority. 8 of the 508 adults are in other/multiracial groups not shown. See `results/subgroups_total_ge35.csv`.
- Unweighted Spearman correlation total vs toxic sum 0.81 — related, but the threshold label flips for most high totals.

## Methods

NHANES 2015–16 (UAS_I/UTAS_I) and 2017–March 2020 pre-pandemic (P_UAS/P_UTAS), adults ≥18 with total (URXUAS) and all speciated species (4,930 adults in the overlap → 165 excluded missing, 3.3% → 4,765 analytic); subsample weights WTSA2YR (2015–16) and WTSAPRP (2017–Mar 2020), scaled as below; demographics/design from DEMO_I/P_DEMO, urine creatinine from ALB_CR_I/P_ALB_CR. Toxic sum = URXUAS3+URXUAS5+URXUMMA+URXUDMA. Below-LOD values as released (LLOD/√2). Thresholds: Mayo Clinic Laboratories arsenic speciation — speciate if total ≥10 µg/L, toxic reference <35 µg/L (ACGIH BEI-based). Survey-weighted proportions, Taylor-linearized SEs over masked strata (nested in cycle)/PSU, df=40 pooled. Pooled weights period-proportional (2015–16 ×2/5.2; 2017–Mar2020 ×3.2/5.2); per-cycle estimates use native subsample weights and agree closely.

## Limits — read before citing

- Spot urine, one sample; recent seafood (48 h) drives arsenobetaine and was not excluded — that is the point of the label question, but NHANES participants were not instructed to abstain as clinical patients are, so reclassification in a seafood-abstinent clinical pathway would be smaller.
- DMA is counted in the toxic sum per the lab definition, yet DMA also comes from seafood arsenosugars; excluding DMA makes reclassification 100%, so the headline is conservative in that direction. Conversely DMA/MMA toxicity is real; "below 35" ≠ harmless.
- 35 µg/L is an occupational BEI-based reference, not a general-population health threshold; lower toxic sums may still matter chronically.
- General-population sample: in a high-inorganic-exposure clinic (well water, occupation) the reclassification share would differ.
- Pooled weight scaling is period-proportional approximation; per-cycle results stand alone.

## Prior work (gap)

Speciation matters and arsenobetaine share rises with total arsenic was shown in NHANES 2003–04 (Caldwell et al.; 95th percentiles total 65.4 vs inorganic-related 18.9 µg/L) and aggregate percentiles were re-tabulated in a 2024 editorial. In bounded searches on 2026-12-30 (web/PubMed/PMC queries on NHANES arsenic speciation, reflex thresholds, and reclassification), we found no individual-level reclassification at the ≥10 speciate / toxic <35 thresholds in NHANES cycles after 2003–04. This is a bounded search result, not a priority claim. This record estimates that quantity; it does not claim the underlying chemistry is new.

- [Caldwell et al., NHANES 2003–04 speciated arsenic](https://doi.org/10.1038/jes.2008.32)
- [2024 editorial on arsenic standards/NHANES speciation](https://pmc.ncbi.nlm.nih.gov/articles/PMC11007617/)
- [Mayo Clinic Laboratories arsenic speciation test definition](https://www.mayocliniclabs.com/test-catalog/Overview/607691)
- [NHANES P_UAS codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_UAS.htm)
- [NHANES UAS_I codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/UAS_I.htm)
- [ACOEM arsenic guidance](https://acoem.org/acoem/media/News-Library/Arsenic_Exposure_Assessment_Toxicity_Diagnosis.pdf)

## Reproduce

```bash
python3 -m pip install -r requirements.txt
bash reproduce.sh
```

Downloads public NHANES XPT files to scratch outside the package (raw data not redistributed; set `OPENBIOLOGY_SCRATCH` to a folder with room), then runs `analysis/01_primary_analysis.py`, writing `results/` and `figures/`. Python 3.12.3, pinned `requirements.txt`.

**Public data:** [NHANES](https://wwwn.cdc.gov/nchs/nhanes/)

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes/figures/aggregate data CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data under their own terms, not redistributed.

## How to cite

Patil, T. (2026). *At the ≥10 µg/L speciation reflex, 97.7% end toxic <35 µg/L; even at total ≥35, 91.7% do (NHANES adults, no seafood abstinence)* [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records (cite the commit you read, with qualifiers above).

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil): candidate generation, literature search, code, and drafting were AI-assisted; numbers were computed from the public data by the included code. Responsibility is Tanmay Patil's.
