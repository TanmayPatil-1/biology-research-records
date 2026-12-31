# What do the interviews show about missing hearing outcomes?

**31 December 2026 · AI-assisted, post hoc sensitivity analysis · Independent human review pending**

**In 2017–18, older adults whose audiometry could not be classified were more likely to report hearing difficulty.** Among adults aged 70+ who attended a mobile examination center (MEC), interview responses indicated at least a little trouble or deafness for **71.28%** of those with unresolved hearing outcomes and **47.79%** of those with classifiable outcomes under a stringent four-frequency screen. The 23.49-point difference had a design-based standard error of 4.93 points. Both broad age bands showed the same direction. An interview response cannot establish measured hearing loss.

| 2017–18 group | Classifiable, n | Trouble reported | Unresolved, n | Trouble reported | Difference in points (95% interval) |
|---|---:|---:|---:|---:|---:|
| 70–79 | 498 | 42.16% | 81 | 67.44% | +25.28 (9.59 to 40.97) |
| 80+ | 284 | 60.98% | 98 | 74.09% | +13.11 (1.12 to 25.10) |
| All 70+ | 782 | 47.79% | 179 | 71.28% | +23.49 (12.98 to 33.99) |
| Complete components | 657 | 46.51% | 50 | 78.57% | +32.07 (15.91 to 48.23) |
| Partial components | 125 | 55.13% | 59 | 69.53% | +14.41 (−4.89 to 33.70) |
| Not done vs all classifiable | 782 | 47.79% | 70 | 67.84% | +20.05 (6.23 to 33.87) |

Counts are unweighted. Percentages use MEC weights. The same participants appear in multiple rows. Complete and partial rows compare outcomes within that status. No outcomes are classified among those with audiometry marked “not done,” so the final row uses the full classifiable group as a reference. The partial-exam interval includes zero. [Survey intervals](interview_design.csv) are approximate, post hoc and unadjusted for multiple comparisons.

The 179 unresolved outcomes are those still unknown under the four-frequency quality screen. The [134 recovered outcomes](../hearing_quality/README.md) from relaxing the seven-frequency requirement belong to the classifiable group. These are separate questions.

The [other two cycles](ratings.csv) show a different pattern, with negative differences in the younger band and positive differences in the older one. Questionnaire wording changed. We use comparisons within each cycle. Some interviews may involve a proxy.

## Could the unresolved outcomes erase the decline?

The [unrestricted analysis](../hearing_bounds/README.md) allowed either direction of change from 2005–06 to 2017–18 across all MEC attendees aged 70+. This exercise asks how far unresolved hearing loss rates would have to depart from those of peers with measured outcomes. A peer shares the same survey cycle, broad age band and interview category. We allow departures in either direction, separately for each group.

* **Assuming equal rates** among unresolved participants and their classifiable peers gives 81.49% in 2005–06, 80.03% in 2009–10 and 72.62% in 2017–18. The first-to-last decline is 8.87 points. Grouping by age alone gives a 10.19-point decline.
* **Allowing differences** of up to 20 points in every age and rating group gives a change between −13.46 and −4.26 points. Allowing at least 41.96 points is necessary for a flat or rising result. This is a threshold for a hypothetical model, with no estimate of the actual differences.
* **Leaving everyone with audiometry marked “not done” unrestricted** lowers the threshold for the remaining unresolved outcomes to 8.56 points. At this boundary every untested participant would have to be assigned no loss in 2005–06 and loss in 2017–18. Even if the remaining cap were 10 points, the rate in the untested group would need to rise by at least 96.73 points. The 10- and 20-point examples illustrate assumptions and have no clinical calibration.

Using a fixed 2000 U.S. age distribution brings the two thresholds to **37.66 and 2.23 points**. The latter again requires opposite extremes among the untested. [Thresholds](thresholds.csv) · [Full grid](change.csv) · [Untested group](untested.csv)

## Can measured partial exams check the assumptions?

We held out all 48, 70 and 125 classifiable partial exams in the three cycles and predicted each group's weighted aggregate from completed exams. Observed minus predicted rates were +4.33, −2.55 and +1.57 points. Using age alone gave +4.45, −0.86 and +4.17. Adding the interview rating did not uniformly improve prediction. Errors can cancel across groups, and people with measurable partial exams may differ from those unable to complete testing. The [holdout](holdout.csv) cannot validate any cap for unresolved participants.

Report the interview distribution and exam status alongside the measured estimate. Keep the no-assumption range visible. The conditional missing-outcome ranges hold the sample and weights fixed. Only the interview contrasts include sampling uncertainty. Equipment changes, interview wording and selection into testing remain unresolved. No corrected population estimate or clinical conclusion follows.

[Methods, question wording and replay](METHODS.md) · [Initial plan](PLAN.md) · [Design decisions](DESIGN.md) · [Source register](sources.csv) · [Checks](checks.txt)
