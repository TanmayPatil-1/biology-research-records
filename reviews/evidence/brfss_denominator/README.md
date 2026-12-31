# Can the percentage and the count describe the same adult population?

The [2021 America's Health Rankings report](https://assets.americashealthrankings.org/americashealthrankings-2021annualreport.pdf#page=105) says its U.S. BRFSS value is the median of state and DC values. We checked two sentences about 2020. **Both percentages match that median. Both counts match the rounded sum of survey weights for adults reporting the condition.** The median treats each jurisdiction as one entry. A population count gives more weight to more populous jurisdictions. These summaries can be useful together if readers know how each was constructed.

| Report finding | Reported count | Median | Pooled valid-response rate | Sum of event weights |
|---|---:|---:|---:|---:|
| [Avoided care due to cost, 9.8%](https://assets.americashealthrankings.org/americashealthrankings-2021annualreport.pdf#page=20) | Nearly 27.4M | 9.810% | 10.656% | 27.364M |
| [Frequent mental distress, 13.2%](https://assets.americashealthrankings.org/americashealthrankings-2021annualreport.pdf#page=32) | Approximately 34.1M | 13.233% | 13.500% | 34.080M |

All calculations above use the 50 states and DC. The counts are survey estimates.

**Cost.** If one percentage were the count divided by an adult denominator, ordinary rounding would require 277.665–281.538 million adults. July 2020 Census estimates give 257.311 million adult residents. Even including both reporting territories, BRFSS weights sum to 260.408 million. Allowing a half-million in either direction around the stated count still requires over 273 million adults.

**Distress.** Rounding allows 256.981–259.696 million adults. Both Census and the full states-plus-DC survey weight fit. Dividing the event weight by that full survey weight gives 13.2315%, which also rounds to 13.2%. Its valid-response denominator gives 13.5003%. This pair alone cannot distinguish methods.

**Practical takeaway.** Label the median percentage, count calculation, geography and handling of unanswered questions separately. Avoid multiplying a jurisdiction median by a national population to recover a count. We found no explicit count formula in the reviewed sources. The numerical matches cannot establish the publisher's procedure or demonstrate an erroneous count.

[Methods and source review](METHODS.md) · [All geographic comparisons](frames.csv) · [Rounding checks](bounds.csv) · [Verification](checks.txt)
