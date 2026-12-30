# CMS star labels in October 2026: dialysis carryover census and opposite era drift by program

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — exploratory research record, not peer reviewed, not clinical guidance.
Prepared 2026-12-30.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil);
responsibility for the work is Tanmay Patil's. This record makes no first,
discovery, or priority claim. Status does not transfer or inherit through
citation, grouping, or linking.


## Plain-language summary

Prior reporting first: IDATAREPORT (Dec 11, 2026) already reported the
dialysis fresh distribution and code-281 carryover; Moraph Insights
(Dec 12, 2026) published the hospital census; Becker's, MedDataUSA,
bestdialysis, getopenhealth, and cliniccount reported pieces. This
record's residue is the cross-program juxtaposition plus denominator-
verified era baselines, recomputed independently (33/33 checks exact).
Inconsistency is not fraud; carryover is CMS-documented.

## Key numbers

Dialysis (Oct 2026 release; rating period 2022-2025 for 7,454 facilities,
2021-2024 for 17): 7,471 facilities, 7,019 rated, mean 2.77 stars,
4-5 stars 22.99% of rated, 5 stars 7.07%. Fresh-rated (code 001,
n=4,324): mean 2.631 stars, 4-5 stars 20.26%. Carryover (code 281):
2,781 facilities (2,780 DaVita), 2,695 displayed stars, mean 2.994
stars = **38.40% of all rated** showing a prior-cycle rating, essentially
one chain — the fresh-vs-carryover contrast is chain-confounded and must
not be read as drift. Pooled figures mix two vintages. 2017 baseline
(Adler et al., doi 10.1001/jamanetworkopen.2021.26719): 4-5 stars
55.44% of 5,869 star-holders, like-for-like rated denominator. CMS reset
dialysis cutoffs Oct 2023 to a 10/20/40/20/10 baseline; most of the era
shift is baseline/drift, not proven quality change. Unrated concentrate
in independents (29.72%) and small facilities (31.01% at 10 or fewer
stations vs 0.41% above 30); profit vs non-profit rated means 2.775 vs
2.724 stars.

Hospitals (Oct 2026): 5,435 listed. Acute-care 3,094 listed, 14.22%
unrated, mean 3.165 stars, 5 stars 10.93% of rated acute. Like-for-like
era: 5 stars 12.13% of all rated / 7.07% of all listed now vs 2.79% /
2.2% in 2016 (102/4,599). Critical Access Hospitals 71.14% unrated;
Rural Emergency and psychiatric hospitals unrated by design. Voluntary
non-profit acute: 3.32 stars, 7.08% unrated. VA mean 4.161 stars under a
different regime — flag, do not pool.

![Bar chart: dialysis facilities rated 4 or 5 stars fell from 55.44 percent of rated in 2017 to 22.99 percent in October 2026, while hospital 5-star share rose from 2.79 percent of rated in 2016 to 12.13 percent of all rated hospitals in October 2026. Era comparisons measure label transport after methodology and baseline changes, not proven quality change.](figures/fig1_star_eras.png)

*Figure: Bar chart: dialysis facilities rated 4 or 5 stars fell from 55.44 percent of rated in 2017 to 22.99 percent in October 2026, while hospital 5-star share rose from 2.79 percent of rated in 2016 to 12.13 percent of all rated hospitals in October 2026. Era comparisons measure label transport after methodology and baseline changes, not proven quality change.*

## Methods in brief

Fresh CMS Provider Data Catalog API pull, independent rerun exact.
Novelty search-bounded as of 2026-12-30; prior Dec 2026 reporting
credited above at first mention.

## Limits

Star methodology, measure sets, baselines, and listed universes changed;
era comparisons measure label transport, not quality. Unrated shares
reflect eligibility/selection. Facility-level public registry aggregates
only.

## Reproduce (one command)

`bash reproduce.sh` (stdlib only; re-downloads CMS datasets 23ew-n7w9 and
xubh-q36u; live endpoint, so later releases will differ).

## AI-use disclosure

Analysis and drafting were AI-assisted (Muse agents directed by Tanmay
Patil), with independent rerun, claims/novelty audit, accessibility audit,
and adversarial check before publication. Responsibility is Tanmay Patil's.
Preliminary, not peer reviewed.

## License

Code: MIT (LICENSE-MIT). Written notes, figures, and derived aggregate
results: CC BY 4.0 (LICENSE-CC-BY-4.0). Source data are not relicensed;
see DATA_PROVENANCE.md.

## How to cite

Patil, T. (2026). This record [Preliminary, not peer-reviewed; AI-assisted].
Biology Research Records, GitHub repository
https://github.com/TanmayPatil-1/biology-research-records (cite the commit
you read).
