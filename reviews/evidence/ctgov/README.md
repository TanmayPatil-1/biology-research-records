# Three ClinicalTrials.gov appendices

**31 December 2026 · AI-assisted aggregate audit · Preliminary**
Original [repository snapshot](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559). The new [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) checks used v2.0.5. The independent text and date extractions saw registry data timestamp 2026-12-29T10:00:05.

## 1. What does a missing structured pointer measure?

The [original appendix](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/ipd-unresolved) counts completed records marked YES for individual participant data sharing. Its queries reproduced every aggregate for both windows, covering 9,867 completions through 2020 and 8,049 in 2021–2023.

The extension checks for an email-like string or HTTP(S) address in the description, access criteria or time frame only when the IPD statement URL is blank and the available-IPD list is empty. Everything is aggregate. No address is stored or contacted.

| Completion period | All YES | Neither structured field | Email or web pattern in prose | Neither structured field nor pattern |
|---|---:|---:|---:|---:|
| 2016–2020 | 6,653 | 4,783 (71.89%) | 509 | 4,274 (64.24%) |
| 2021–2023 | 8,049 | 5,744 (71.36%) | 962 | 4,782 (59.41%) |

Among the latter 5,744 records, 626 have an email pattern and 351 have a web pattern, with 15 in both. The union is 962 (16.75%). A broader rule including www and DOI strings finds 1,091. The stricter rule found a pattern in 330 of 732 industry records lacking structured fields, versus 632 of 5,012 others. This is a meaningful distinction when constructing a queue for manual review. Links can point to journal pages or expired portals, and other statements can give usable non-electronic instructions. No link was followed. None of these counts measure data availability, unmet promises or violations.

[Plan](IPD_PLAN.md) · [Counts by stratum](ipd/ipd_text.csv) · [Queries](ipd/ipd_queries.csv) · [Extraction](ipd_text.py)

## 2. Are whole calendar months unusually frequent?

The [duration appendix](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/ctgov-actual-start-date-heaping) covered a wider registry census. We separately retrieved 187,263 interventional records with actual start and primary completion dates. Both dates had day precision and were ordered for 170,826. Of these, 3,478 pairs were in the same month. Among **167,348 later-month pairs**, 20,075 had equal days of the month (12.00%). A count of 10,764 pairs both starting and ending on day one includes 310 in the same month. Only 10,454 are in the later-month numerator.

| Conditional comparison for later months | Expected equal days | Difference from observed | Singleton records |
|---|---:|---:|---:|
| Pool all days | 4.93% | 7.06 points | 0 |
| Preserve both exact months | 5.64% | 6.36 points | 5,820 |
| Preserve calendar layouts and weekdays | 8.60% | 3.39 points | 4,459 |
| Preserve exact months and weekdays | 10.07% | 1.92 points | 79,097 |

Within each stratum randomly re-pair the two day-of-month lists. Expected matches equal the dot product of their frequency vectors divided by stratum size. Singleton strata match their observation by construction. The post hoc layout diagnostic pools months that start on the same weekday and have the same length, preserving each endpoint’s weekday. The latter two comparisons substantially attenuate the pattern. Whole-month follow-up schedules and other design choices remain plausible. No record was diagnosed as miscoded. We did not repeat the full 618,020-record historical system-date comparison.

[Initial plan and correction](DATES_PLAN.md) · [Counts](dates/summary.json) · [Additional interior-day and non-singleton checks](dates/calendar_baselines.csv)

## 3. Data monitoring committees

The [DMC appendix](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/dmc-field-validity) reproduced exactly except for the query timestamp. In its randomized, Phase 3, FDA-regulated-drug slice, the field had 5,229 yes, 2,153 no and 709 missing values. The explicit-no proportion is 26.61% overall or 29.17% among respondents. Coding alone cannot determine whether a committee actually operated. The original top-level shell command covers the main census and figure. Run the separate appendix script for this result. We did not re-adjudicate trial documents.

## Verification

Run `python test_registry.py` here with Python 3.11 or newer. [Comparison receipts](appendix/verification.csv) specify the exact scope. To compare frozen files with a checkout at the commit above, run `python freeze_compare.py "$REPO"`. For a public-data refresh use an empty scratch path.

```sh
W="$(mktemp -d)"
python ipd_text.py --out "$W/ipd"
python date_check.py --out "$W/date"
python "$REPO/ipd-unresolved/code/02_appendix_access_pointers.py" > "$W/ipd.json"
python "$REPO/dmc-field-validity/code/02_appendix_a_fda_phase3.py" "$W/dmc.json"
```

Check registry versions before comparing runs. The repeated duration extraction matched on all shared outputs. The six offline tests include exact enumeration of a small synthetic permutation and membership checks for contact patterns. Neither a rerun of published code nor a second algorithm using the same records is external validation.
