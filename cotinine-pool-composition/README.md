# The cotinine-positive pool changed composition: fewer cigarette smokers, more nonsmokers

[← All records](../README.md)

**Status: Preliminary.** AI-assisted analysis; not peer reviewed. Settled requires 2017–Mar 2020 cycle and anabasine check. Independent rerun and claims audit were completed 2026-12-30 (see CHANGELOG).

## Plain-language summary
Cotinine is a nicotine metabolite measured in blood; ≥10 ng/mL is a common cutoff for nicotine exposure. In NHANES (National Health and Nutrition Examination Survey) adults, cotinine ≥10 prevalence stayed roughly flat (~23–27%), but who is in that pool changed: current cigarette smokers were 75.5% of it in 2007–08 and 57.1% in 2021–23, while self-reported nonsmokers rose from 20.2% to 42.4% (unclassified smoking status: 4.3% → 0.5%). Cotinine still labels nicotine exposure; it increasingly mislabels cigarette smoking specifically. The nonsmoker share is not all e-cigarettes: people reporting e-cigarette use and not current cigarette smoking were 14.3% of the pool in 2021–23, and the rest of the nonsmoker share is not source-identified here.

## Contents
- [Results](#results) · [Caveats](#caveats) · [Reproduce](#reproduce) · [How to cite](#how-to-cite) · [License](#license)
- Files: `code/analyze.py`, `results/results.csv` (one row per cycle; column names are self-describing, shares are survey-weighted %)

## Results
- Cotinine ≥10 among self-reported nonsmokers, full series: 7.25% (2007–08), 7.00%, 6.48% (2011–12), 7.94%, 8.28%, 8.48% (2017–18), 11.36% (2021–23). Age 18–29 nonsmokers: 7.72% (2011–12) → 21.36% (2021–23).
- E-cigarette-reporting non-current-cigarette-smokers were 14.3% of the cotinine-positive pool in 2021–23 (this group can include other tobacco/NRT use; it is not exclusive e-cigarette-only).
- At the 3.08 ng/mL cutoff, sensitivity for current smoking stays 94–97% while specificity vs nonsmokers falls 92.2% (2011–12 maximum of the series; 91.0% in 2007–08) → 87.3% (2021–23).
- Instrument audit: NHANES's SMDANY summary variable (any nicotine product, past 5 days) captured 90.3% (2015–16, n=35) and 79.1% (2017–18, n=40) of nonsmokers vaping ≥20 of past 30 days — small-n, no SE quoted. Its derivation changed in 2021–23: the old three-item rule (SMQ681/851/863) agrees 100% with SMDANY in 2013–18 but only 96.28% in 2021–23; adding SMQ846 (e-cigarette) restores 100%, while codebook text still states the old derivation (see `smdany_*_agree_pct` columns).
- E-cigarette definition churn alone moves median cotinine in the defined group 156 → 7–10 → 179 ng/mL across definitions/cycles.

Survey-weighted, Taylor SEs in results file, adults 18+, serum cotinine 2007–08→2021–23 (2017–Mar 2020 cycle not included).

## Caveats
Cutoffs and mechanism are prior art (Benowitz 2009; SRNT 2019); the contribution is pool-composition trend + SMDANY capture/derivation audit, search-bounded, no priority claim. Early discordance partly reflected real tobacco (pre-vape NNAL, a tobacco-specific nitrosamine metabolite, medians), so this is source substitution, not pure artefact. Source of most nonsmoker pool membership is not identified without anabasine/other biomarkers — do not quote the nonsmoker share as vaping.

## Reproduce
`./reproduce.sh` downloads public CDC NHANES files (2007–23 cycles listed) to scratch outside the package (set `NHANES_SCRATCH` to reuse), regenerates `results/results.csv` including age, capture, and derivation-agreement columns, and asserts headlines 75.5% → 57.1%.

## How to cite
Patil, T. (2026). The cotinine-positive pool changed composition [Preliminary, not peer-reviewed; AI-assisted]. Biology Research Records, https://github.com/TanmayPatil-1/biology-research-records (`cotinine-pool-composition/`), version and commit as read. No DOI assigned.

## License
Code MIT ([LICENSE](LICENSE)); text/tables CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). NHANES data are public (CDC/NCHS) and not relicensed.

[← All records](../README.md)
