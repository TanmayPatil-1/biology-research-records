# About half of NHANES "peripheral neuropathy" is exactly one insensate monofilament site — and almost no paper reports the stricter definition (1999–2004)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory research record, not peer reviewed, not clinical guidance.
Prepared 2026-12-30 by Tanmay Patil.
Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

**Inseparable caveat:** exactly-1-site ≠ false positive and ≠ "not neuropathy" — there is no gold standard here. Diabetes is associated with higher adjusted odds of exactly-1 vs 0 sites, and exactly-1 cases report more foot numbness than 0-site cases (below). The claim is definition sensitivity plus a reporting-uptake gap: the standard ≥1-of-6-sites label is about half exactly-1 (52.9%, SE 1.80; 95% CI 49.4–56.4%, which includes 50%), prevalence roughly halves under ≥2 sites, the diabetes association is materially stronger under ≥2, yet stricter-definition reporting in the published NHANES literature is rare. Any use of these numbers must carry this caveat.

**Contents:** [Plain-language summary](#plain-language-summary) · [Results](#results) · [Uptake census](#uptake-census-stated-definitions-stated--done) · [Methods](#methods) · [Limitations](#limitations) · [Novelty](#novelty-search-bounded-conceded-parts) · [Reproduce](#reproduce-one-command) · [AI-use disclosure](#ai-use-disclosure) · [License](#license) · [How to cite](#how-to-cite)

## Plain-language summary

In NHANES 1999–2004, adults aged 40+ had foot sensation tested with a 10-g monofilament at 3 sites on each foot (6 sites). Papers almost always call someone positive for peripheral neuropathy (PN) if **at least 1** of the 6 sites is insensate (cannot feel the filament).

About half of those positives — 52.9% (95% CI 49.4–56.4%, so the interval includes exactly half; 49.5–56.1% by cycle) — are insensate at exactly 1 site. So about 13 in 100 adults are labelled positive under ≥1 site, but only about 6 in 100 under ≥2 sites: headline prevalence 13.15% vs 6.20%, a 2.12× difference from definition alone. Diabetes is also more strongly associated with the stricter definition.

Exactly-1-site does not mean "false positive" — those people still have more diabetes and more foot numbness than 0-site people; the point is that the label depends heavily on the cutoff rule. In a census of 34 codable published NHANES monofilament papers, 30 state ≥1 plainly as the primary definition (32/34 including one bilateral wording and one implied composite component), and only 1 reported a ≥2-site sensitivity analysis — stated "unchanged", without numbers. In our non-identical sample/model the diabetes association strengthens materially under ≥2; we do not claim that paper's analysis was wrong, only that the ≥2 numbers were not reported and differ materially in this recomputation.

**Words used below:** *insensate* = the participant could not feel the monofilament at that site; *PN* = peripheral neuropathy (here, only the monofilament label, not a clinical diagnosis); *prevalence* = share of the population with the label; *SE* = standard error, the sampling uncertainty around an estimate; *pp* = percentage points; *prevalence ratio (PR)* = how many times as common in one group vs another; *odds ratio (OR)* = the same comparison on the odds scale; *HbA1c* = glycated haemoglobin, a blood-sugar measure; *MEC* = NHANES mobile examination center; *Taylor SEs* = design-based standard errors accounting for NHANES strata/PSU sampling; *sensitivity analysis* = re-running under a different definition or assumption to see if conclusions change; *codable* = the paper states a threshold clearly enough to classify.

![Two bar charts. Left: PN prevalence by definition — pooled 1999–2004 ≥1 site 13.15%, ≥2 sites 6.20%, ≥3 sites 3.41%, with a dip in 2001–2002 under every definition. Right: exactly-1-site cases are 52.9% of ≥1 positives pooled, and 49.5–56.1% in each cycle, above the dashed 50% line in two of three cycles. Error bars are design-based SEs.](figures/figure1.png)

*Figure 1. Prevalence by site-count definition (left) and exactly-1-site share of ≥1 positives (right), pooled and by cycle. Whiskers are design-based SEs; the dashed line is 50%.*

## Results

NHANES 1999–2004, age ≥40, MEC weights/3, Taylor SEs; primary denominator both feet valid, n=7,839 of 9,145 eligible MEC-examined adults.

| Group | n | ≥1 site % (SE) | ≥2 sites % (SE) | ≥3 sites % (SE) | Exactly-1 share of positives % (SE) |
|---|---:|---:|---:|---:|---:|
| Pooled 1999–2004 | 7,839 | 13.15 (0.48) | 6.20 (0.37) | 3.41 (0.25) | 52.89 (1.80) |
| 1999–2000 | 2,469 | 14.49 (0.73) | 6.65 (0.57) | 3.83 (0.45) | 54.11 (3.27) |
| 2001–2002 | 2,735 | 10.64 (1.00) | 4.67 (0.73) | 2.64 (0.44) | 56.13 (3.86) |
| 2003–2004 | 2,635 | 14.36 (0.71) | 7.25 (0.56) | 3.78 (0.40) | 49.53 (2.48) |
| Age 40–59 | 3,656 | 8.17 (0.58) | 3.50 (0.41) | 1.58 (0.24) | 57.12 (3.36) |
| Age 60–74 | 2,741 | 18.04 (0.79) | 8.30 (0.71) | 5.15 (0.63) | 53.98 (3.18) |
| Age 75+ | 1,442 | 31.21 (1.37) | 17.23 (1.15) | 10.20 (0.87) | 44.78 (2.51) |
| Diabetes (diagnosed or HbA1c ≥6.5%) | 1,320 | 25.99 (1.44) | 15.15 (0.84) | 9.71 (0.69) | 41.70 (2.91) |
| No diabetes | 6,330 | 11.35 (0.50) | 4.89 (0.37) | 2.52 (0.24) | 56.90 (2.26) |
| Diagnosed diabetes | 1,070 | 27.40 (1.79) | 16.32 (1.14) | 10.56 (0.84) | 40.43 (3.39) |
| Normoglycemia (HbA1c <5.7%, undiagnosed) | 4,837 | 10.40 (0.53) | 4.36 (0.38) | 2.18 (0.25) | 58.14 (2.39) |

The exactly-1 share is below half in 2003–04 (49.53%), in diabetes (41.70%), and at age 75+ (44.78%); "about half" is a pooled statement whose 95% CI (49.4–56.4%) includes 50%, not a claim that the share exceeds half. Diabetes/no-diabetes rows are subsets of the 7,839 both-valid participants, not a partition of it (189 both-valid participants have unknown diabetes status; see below).

Site-count distribution pooled (% of population): 0 sites 86.85, 1 site 6.96, 2 sites 2.78, 3 sites 1.34, 4 sites 0.92, 5 sites 0.54, 6 sites 0.61. Exactly-1 is 6.96pp of the 13.15% headline. Among ≥1 positives, 64.7% are unilateral and 35.3% bilateral; among ≥2 positives, 74.9% are bilateral.

**Sensitivities for the exactly-1 share** (saved in [`results/attacker_checks.csv`](results/attacker_checks.csv)): cell-IPW reweighting both-valid participants to the eligible population (age-group × sex × diabetes-status cells) gives 52.3% (SE 1.77). A maximal left-artifact bound — if the entire left-minus-right excess (+1.59pp, see Limitations) were exam-order artifact concentrated in exactly-1 cases — puts the share at 46.4% (49.8% if half the excess is artifact). The missingness tipping point is small: 0.67pp of the eligible population (about 6% of the missing) being multi-site positives, with no exactly-1 cases among the missing, would push the share under 50%. Plausible enriched-missing scenarios stay at or above ~50.7%, but ">50%" cannot be asserted; "about half" is the supported wording.

### Consequence for the diabetes association (age/sex/race-adjusted, n=7,650)

The association sample excludes the 189 both-valid participants with unknown diabetes status (7,839 − 189 = 7,650).

| Outcome | Prevalence ratio, diabetes vs no diabetes (95% CI) |
|---|---:|
| ≥1 site | 1.78 (1.56–2.04) |
| ≥2 sites | 2.45 (2.05–2.92) |
| ≥3 sites | 3.00 (2.40–3.74) |

Diabetes is associated with higher adjusted odds of exactly-1 vs 0 sites (OR 1.54, 95% CI 1.14–2.08; subset n=7,005) and of ≥2 vs 0 sites (OR 3.02, 2.48–3.68; subset n=6,966). So exactly-1 is an intermediate, diabetes-associated state — not noise — but the ≥1 PR (1.78) is 27% lower than the ≥2 PR (2.45); equivalently the ≥2 PR is 37% higher than the ≥1 PR.

Diabetes-category PRs vs normoglycemia (adjusted, linear age; Katon-style categories in our non-identical sample/model): diagnosed diabetes 1.96 (≥1) → 2.73 (≥2) → 3.46 (≥3); prediabetes 1.16 → 1.28 → 1.38; undiagnosed 1.37 → 1.61 → 1.88. Katon et al. reported results "unchanged" under ≥2 sites without numbers, in a different sample/model; in our sample/model the diagnosed-diabetes PR rises 1.96 → 2.73 from ≥1 to ≥2. We do not claim their analysis was wrong; the point is that the ≥2 numbers were not reported, and in this recomputation they differ materially. A like-for-like rerun is owed before quoting these against their estimates (see Limitations).

Symptom gradient (foot numbness past 3 months, unadjusted %): 0 sites 8.44, exactly-1 11.62, 2 sites 24.89, ≥3 sites 36.13 (n/SE per cell in `results/attacker_checks.csv`). Adjusted for age/sex/race/diabetes/cycle, numbness OR exactly-1 vs 0 is 1.32 (95% CI 1.00–1.73) and ≥2 vs 0 is 4.35 (3.52–5.38). Any foot symptom (unadjusted %): 12.45 / 18.67 / 27.32 / 43.60. Foot ulcer history is **not** supporting evidence for exactly-1: raw % is non-monotone (2.53 / 3.82 / 2.96 / 9.64) and the adjusted exactly-1-vs-0 OR is 1.29 (0.61–2.71), compatible with no association. Exactly-1 sits between 0 and multi-site on diabetes odds and numbness; the ulcer data do not show that pattern.

## Uptake census (stated definitions; stated ≠ done)

Europe PMC search 2026-12-30, query `(NHANES) AND (monofilament) AND (insensate)`: 54 hits → 35 with NHANES in abstract using the monofilament PN variable analytically → **34 with a codable stated threshold** (1 not codable). Three of the 34 are 2026-dated records (ahead-of-print/indexed as of the 2026-12-30 search), so the census is bounded at that date.

Of these 34: **30 (88%) state ≥1 insensate site plainly as the primary definition; 32/34 (94%) including** 1 stating "at least one insensate site on each foot" (a bilateral wording that, if done as stated, is a stricter primary and may not match what was done) and 1 where ≥1 is implied as the insensate component of a lower-extremity-disease composite. The remaining 2: 1 uses a site count (worse foot) with no binary primary; 1 contrasts 0 vs 4–6 sites. **Only 1/34 (2.9%) reports a ≥2-site sensitivity** (Katon 2013, "unchanged", no numbers); 3/34 (8.8%) report any stricter/count analysis — 4/34 if the bilateral-worded primary is counted as stricter. One paper states that participants with "not enough information" were coded as having no PN (missing-as-negative).

Adding 3 foundational records found outside that query (Gregg 2004, Cheng 2006, CDC MMWR 2005 — the latter also reporting ≥3-site "severe PN" 3.3% vs ≥1 12.9% in 1999–2002) gives 33/37 plain stated ≥1-primary (35/37 including the implied/bilateral wordings) and 4/37 any stricter reporting. Full coded table, which is also the inclusion list: [`results/census_coded.csv`](results/census_coded.csv) (38 rows = 35 primary-query + 3 foundational, flagged in `in_primary_census`; manual coding decisions are in its `note` column and summarised in [`code/README.md`](code/README.md)). Caveat: this is a search-bounded census of stated definitions, coded by one coder with regex assistance (second coder owed), not proof of what code authors ran; papers not using the word "insensate" in indexed text can be missed, which is why foundational additions are flagged separately. The qualitative gap (≥2 sensitivity reported by 1/34) survives any of the recounts above; the exact percentage depends on the bilateral/implied coding.

Key sources: [Katon et al. Diabetes Care 2013, doi:10.2337/dc12-1102](https://doi.org/10.2337/dc12-1102) ([full text](https://diabetesjournals.org/care/article-split/36/6/1604/33143/Peripheral-Neuropathy-Defined-by-Monofilament)); [Hicks et al. Sci Rep 2021, doi:10.1038/s41598-021-98565-w](https://doi.org/10.1038/s41598-021-98565-w) ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8476511/)); [Hicks et al. Ann Intern Med 2021, doi:10.7326/M20-1340](https://doi.org/10.7326/M20-1340) ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7932559/)); [Gregg et al. Diabetes Care 2004, doi:10.2337/diacare.27.7.1591](https://doi.org/10.2337/diacare.27.7.1591); [CDC MMWR 2005](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5445a4.htm); [CDC LEXPN codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/LEXPN_C.htm).

## Methods

Public CDC NHANES XPTs 1999–2000/2001–2002/2003–2004 — the only cycles with monofilament testing, age ≥40, MEC-examined (`RIDSTATR==2`; eligible n=9,145). Data provenance: per cycle, DEMO / LEXPN / DIQ plus HbA1c (LAB10 / L10_B / L10_C), at `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<1999|2001|2003>/DataFiles/<FILE>.xpt` with `.htm` codebooks at the same path (e.g. [LEXPN_C codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/LEXPN_C.htm)). Public, no account; downloaded by `reproduce.sh` to scratch outside the package; no participant-level data in this package.

Sites = LEALPN+LEARPN (0–3 insensate areas per foot, NCHS-computed; a foot is −1 if any site "could not obtain"). Site rule: a site counts insensate only under the 2-of-3-trials retest protocol (insensate on at least 2 of 3 applications, with first-trial felt counting as sensate); this rule is load-bearing — counting a site insensate on the first trial alone would give ≥1 prevalence of 27.1% instead of 13.15% (`results/attacker_checks.csv`). Primary denominator: both feet valid (n=7,839; weighted 88.81% of eligible). MEC weights/3 pooled; strata offset by cycle; Taylor-linearized domain-ratio SEs; survey-weighted log-Poisson PRs and logistic ORs with Taylor sandwich SEs. Diabetes = diagnosed (DIQ010=1) or HbA1c ≥6.5% (no medication-only capture, unlike some census papers); no-diabetes requires undiagnosed and HbA1c <6.5%. Aggregates only in [`results/`](results/README.md).

Missing/partial sensitivities: partial-info definition (positive if any observed foot ≥1, negative only if both feet 0; n=7,902) gives ≥1 prevalence 13.59% (0.51) and ≥2 6.33% (0.38) — numerically near Hicks et al.'s 13.5%, which used a different denominator (Black/white participants, age 40–85, n=5,200 analysed), so this is not a like-for-like match. Any-valid-foot denominator: exactly-1 share 53.60% (1.78). Missing-as-negative over all eligible: ≥1 11.68%, ≥2 5.50%. Both-feet-valid rate is lower at 75+ (79.76%) and in diabetes (83.91% vs 90.63% no diabetes); complete-case prevalence would understate burden in those groups if missingness is associated with insensitivity within subgroups — direction not identified from these data. Extreme all-missing-positive bounds are wide (≥1: 11.68–22.87% of eligible); the exactly-1-share arithmetic under missingness is the tipping point given in Results (0.67pp), not a robustness guarantee.

## Limitations

- **"About half", not over half:** 52.89% (SE 1.80), 95% CI 49.4–56.4% includes 50%; 2003–04, diabetes, and age-75+ shares are below half. The definition-effect and census claims do not depend on crossing 50%.
- **Cycle dip:** 2001–2002 prevalence is ~3.5pp lower under every definition (age-standardised ≥1: 14.23 / 10.94 / 14.26%), at every site, with the same stated protocol. Cause unknown (technician/equipment/population); pooled numbers are a 1999–2004 average, per-cycle numbers are in the table. Exactly-1 share is stable across the dip (49.5–56.1%), so the headline does not depend on pooling.
- **Left–right asymmetry:** any-insensate left exceeds right by 1.59pp (SE 0.38), every cycle, every site type (left site rates 4.80–5.15% vs right 4.14–4.24%; retest rates also higher on the left). Consistent with an exam-order/learning effect; it could inflate exactly-1 counts, degree unknown (maximal bound 46.4%, half-excess bound 49.8% — see Results), and is itself unreported in the census papers.
- **Confounding:** diabetes PRs adjust age/sex/race only (height, a known PN correlate, not included; adding cycle/height/BMI in sensitivity checks leaves the ≥2/≥1 PR ratio ≈1.37); cross-sectional, so no causal reading. The definition-sensitivity of the PR is the estimand, not a causal effect. Age is topcoded at 85 inside the quadratic age adjustment.
- **No gold standard:** monofilament insensitivity is a screen for loss of protective sensation, not a clinical PN diagnosis; ≥2 is not "true PN" either. Published sensitivity/specificity for ≥1 vary widely by reference standard (Katon et al. cite ranges of 30–100% and 63–100%); no gold standard exists in NHANES.
- **Katon comparison is non-identical:** our diabetes-category PRs (diagnosed 1.96 at ≥1) exceed theirs (1.74); sample (both-feet-valid vs their n=7,818), age modelling (linear here, and inconsistent with the quadratic main model), covariate set, and HbA1c handling differ. The within-our-analysis ≥1→≥2 strengthening is the robust part; this does not refute their "unchanged" statement for their estimand, and must not be quoted as a correction of their point estimates without a like-for-like rerun.
- **Single era:** monofilament was only fielded 1999–2004; nothing here estimates current prevalence.
- **Census bounds:** search-bounded, stated-definition coding by one coder with regex assistance (second census coder owed); full-text retrieval failed for a few PMC items and abstract/publisher text was used instead (flagged in `results/census_coded.csv`). `code/census.py` is archival provenance, not standalone-runnable from the package (see [`code/README.md`](code/README.md)).

## Novelty (search-bounded, conceded parts)

Conceded/scooped: ≥1 prevalence itself (Gregg 2004; Hicks 2021: 13.5%); ≥3-site "severe PN" prevalence (CDC MMWR 2005); a ≥2-site sensitivity sentence (Katon 2013, no numbers); 0-vs-4–6 contrast ([vitamin D paper, doi:10.1111/j.1464-5491.2011.03379.x](https://doi.org/10.1111/j.1464-5491.2011.03379.x)); site-count severity ([cognition paper, doi:10.1097/md.0000000000026071](https://doi.org/10.1097/md.0000000000026071)). Not found in search (web searches 2026-12-30 for NHANES monofilament exactly-one-insensate-site definition sensitivity, Katon 2013 "unchanged" two insensate sites, "number of insensate areas" NHANES distribution, and CDC MMWR 2005 severe PN, plus the Europe PMC census query above): an uptake census of stated definitions across NHANES monofilament papers; the exactly-1 share of positives with design SEs; ≥1-vs-≥2 prevalence/association consequences quantified together. No priority claim.

## Reproduce (one command)

Install pinned requirements first (`pip install -r requirements.txt`; Python 3.12, numpy/pandas/matplotlib pinned in [`requirements.txt`](requirements.txt)), then `bash reproduce.sh`. It downloads the public CDC files to scratch outside the package (deleted on exit), reruns [`code/analysis.py`](code/README.md) + `code/attacker.py` + `code/figure.py`, asserts the headline (≥1 13.15%, ≥2 6.20%, exactly-1 share 52.89%) and the coded census counts (38 rows, 35 primary-query), and prints `REPRODUCE_STATUS=FULL (prevalence/association headline + coded census counts; census search itself is not rerun)`. Census coding is not rerun because it depends on live Europe PMC/PMC retrieval and manual review; `code/census.py` is archival (see [`code/README.md`](code/README.md)). See [`CHANGELOG.md`](CHANGELOG.md) for provenance and gates owed.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil) on 2026-12-30; responsibility for the work is Tanmay Patil's. Status: Preliminary, not peer reviewed, not clinical guidance. Gates owed before any Settled status: second census coder and human review. No participant-level data, no raw XPTs in this package.

## License

Code MIT ([`LICENSE-MIT`](LICENSE-MIT)); text, figures, and aggregate results CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data are public CDC data, downloaded at reproduction time and not redistributed here; neither license covers CDC data.

## How to cite

> Patil T. *About half of NHANES "peripheral neuropathy" is exactly one insensate monofilament site — and almost no paper reports the stricter definition (1999–2004).* Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), 2026-12-30. NHANES 1999–2004 public-use data (CDC/NCHS). Quote numbers only with the inseparable caveat above.
