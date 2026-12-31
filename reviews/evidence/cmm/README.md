# Which costs explain Croatia’s modeled medication-management budget?

**Reviewer note · December 31, 2026 · Preliminary, AI-assisted, no external peer review**

[Mucalo et al., *Healthcare* 2022](https://doi.org/10.3390/healthcare10040722) forecast a **€92,869 net cost** for pharmacist-led comprehensive medication management over 2022–2024. Applying their group-specific rates and event prices to their enrolled counts instead gives **€786,632 in modeled net savings**. Both numbers depend on the model. Neither establishes what Croatia spent or how patient outcomes changed.

## What survives review

**The published inputs and outputs cannot all describe the same simple multiplication.** We allowed each printed amount and count to vary by half its last reported unit.

* For nonfatal myocardial infarction, angina and revascularization in both groups, savings divided by avoided events are compatible with €864.79, the fatal-infarction price. All six intervals exclude their own Table 6 prices, even before adding follow-up costs.
* For cardiovascular disease without diabetes, 94,884 modeled patient-years times the Table 5 stroke risk reduction gives about 230 avoided strokes. Table 12 gives 436. Applying the diabetes-group rate to those same patient-years reproduces 436. Fatal infarctions show a similar pattern, with about 149 versus 307.

One reconstruction using those patterns reproduces **all 162 monetary and avoided-event outcomes in Tables 9–13** (excluding the three repeated staffing labels in Table 9) at printed precision. It also matches 27 selected enrollment and staffing entries. The workbook remains unavailable. The match identifies a possible calculation and cannot identify the intended formulas.

**The €1 difference is compatible with rounding.** Summing [annual nets](results/annual.csv) gives €21,851 + €30,897 + €40,121 = €92,869. Using the grand totals gives €92,868. Two sets of unrounded inputs preserve the same 188 other entries while reproducing each possibility. Separately, the Results sentence gives €7,787,765.60 in savings, €30,671.60 more than the two savings tables combined.

## Why the economic conclusion remains uncertain

| Three-year scenario | Net cost |
|---|---:|
| Published headline, reproduced | +€92,869 |
| Table 5 risks and Table 6 totals, printed enrollment | −€786,632 |
| Same calculation, half the heart-failure device amount | +€84,606 |
| Same calculation, 20% lower savings on both components | +€940,687 |

The conditional result is −€5.69 per patient-year. Ordinary rounding of the displayed risks, prices, annual enrollment and totals leaves the sign negative. The assumed value of prevented events matters much more. A separate [tariff check](METHODS.md#tariff-basis) also finds that a 3% rise in the tariff component alone reverses the reproduced headline’s sign.

## What would resolve it

A worked formula for cardiovascular-only stroke and one for nonfatal infarction would distinguish group-specific inputs from alternative rates, cost weights or denominators. A reviewer also needs the tariff year and conversion convention, treatment of training, and whether the device and rehabilitation amounts apply to every modeled event. Until then, the useful result is the reconciliation and its limits. A revised budget estimate would be premature.

[Methods and replay](METHODS.md) · [Interval checks](results/diagnostics.csv) · [Scenarios](results/scenarios.csv) · [189-cell comparison](results/witness.csv) · [Sources](sources.csv)
