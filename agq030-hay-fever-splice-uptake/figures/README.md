# Figure 1 — alt text and text-only version

Alt text (also embedded in the package README):

Preliminary line chart, not peer-reviewed. AGQ030 yes share by NHANES cycle under two naive codings. Among those asked (nonmissing-only): 59.29 percent in 2005-06 when only people ever told they had hay fever were asked, 15.71 in 2007-08, 14.44 in 2009-10 and 16.80 in 2011-12 when all participants age 1+ were asked, 32.68 in 2013-14, 30.76 in 2015-16 and 24.50 in 2017-18 when only people with current asthma (ever told they had asthma and still have it) were asked, and 17.98 in 2021-23 when all participants age 1+ were asked with told-diagnosis wording. Counting not-asked as no (missing-as-no): 5.99, 15.61, 14.39, 16.75, 3.06, 2.83, 2.16 and 17.97 percent in the same cycles. The two lines jump in opposite directions at each change in who was asked; neither line is a hay-fever trend.

Text-only data (age 1+, weighted % (SE); full table in
`../results/aggregates.csv`):

| Cycle | Who was asked | Among those asked | Not-asked counted as no |
|---|---|---:|---:|
| 2005-06 | Ever hay fever only | 59.29 (3.49) | 5.99 (0.55) |
| 2007-08 | All age 1+ | 15.71 (0.82) | 15.61 (0.82) |
| 2009-10 | All age 1+ | 14.44 (0.69) | 14.39 (0.69) |
| 2011-12 | All age 1+ | 16.80 (0.83) | 16.75 (0.82) |
| 2013-14 | Current asthma only | 32.68 (1.87) | 3.06 (0.17) |
| 2015-16 | Current asthma only | 30.76 (2.61) | 2.83 (0.26) |
| 2017-18 | Current asthma only | 24.50 (1.78) | 2.16 (0.20) |
| 2021-23 | All age 1+; told-diagnosis wording | 17.98 (0.64) | 17.97 (0.64) |

Regenerate the figure with `python3 code/make_figure.py` from the
package root. Census counts are in `../results/census.csv`
(15 codable; naive 9, harmonised 0, acknowledged-only 0, unstated 6 not counted as misuse).
