# What the manuals and released files establish

This [post hoc plan](PLAN.md) followed the earlier analyses and inspection of the equipment documentation. The candidate 90 and 95 dB thresholds have different origins. The former is an approximate manual level. The latter is an observed upper value and is used here as an analyst-chosen common cutoff. Neither is a verified maximum for every earphone in the field.

## Documentation

* [2005 manual](https://wwwn.cdc.gov/nchs/data/nhanes/public/2005/manuals/AU.pdf#page=99) and [2009 manual](https://wwwn.cdc.gov/nchs/data/nhanes/public/2009/manuals/audiometry_09.pdf#page=101), printed page 3-27. The default limits are 100 dB HL at 500–6000 Hz and 90 at 8000 Hz. The instructions describe a possible 20 dB increase using Extended Range. Page 3-36 (PDF pages 108 and 110) limits activation to manual mode. These passages do not separately certify a 110 dB ceiling for every standard and insert earphone.
* The [2018 manual](https://wwwn.cdc.gov/nchs/data/nhanes/public/2017/manuals/2018-Audiometry-Procedures-Manual-508.pdf#page=174) covers the 2017–18 analysis. Printed page 3-56 (PDF 173) describes how to record no response at maximum output. Table 3-1 on the next page gives **approximate** output constraints of 100 at 500–6000 Hz and 90 at 8000 Hz for both standard and insert earphones. The text explicitly notes variation between earphones.
* The [2005–06](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AUX_D.htm), [2009–10](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/AUX_F.htm) and [2017–18](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUX_J.htm) codebooks list an AD226 with TDH-39 standard headphones in the earlier cycles and ART with TDH-49P standard headphones later. All name EarTone 3A inserts.
* A risk of canal collapse can lead to inserts during initial testing (older manuals p. 3-11 and later p. 3-17). Crossover retesting uses inserts when feasible (older p. 3-30 and later p. 3-60). The original AUXU fields cannot isolate the standard-headphone route. AUXR retests are sparse and selectively triggered. Test mode (AUAMODE) does not identify a transducer or show the maximum stimulus actually used for each ear.

## Evidence from the upper tails

The numerical [codebook ranges](codebooks.csv) include other ages. The following [counts from raw columns](tails.csv) are restricted to ages 70+. The original and retest columns describe the same sample. Each ear can contribute to both, so counts cannot be added as participants.

| Cycle | Original numeric maximum, right / left | Original >90, right / left | Original 666, right / left | Numeric retests, right / left | Retest maximum, right / left |
|---|---:|---:|---:|---:|---:|
| 2005–06 | 110 / 110 | 96 / 98 | 33 / 16 | 5 / 2 | 95 / 90 |
| 2009–10 | 110 / 110 | 136 / 130 | 33 / 47 | 4 / 6 | 85 / 90 |
| 2017–18 | 95 / 95 | 2 / 5 | 161 / 147 | 2 / 5 | 80 / 80 |

Seven original ear readings in the last cycle are 95 dB HL. Treating 90 as an absolute hard limit would contradict the release. The [mode check](mode.csv) also finds 14, 3 and 3 people marked automatic with at least one original value above 90. This prevents reconstructing per-frequency operations from that label alone. No inference of miscoding follows.

Among the 619, 804 and 657 people passing the stringent four-frequency rule, the selected 8 kHz value exceeded 90 numerically in at least one ear for 114, 168 and 2 people, respectively. Some already failed another seven-frequency requirement. Only 96, 146 and 1 were newly excluded. [Support by frequency](support.csv) uses the largest recorded numeric measurement in either ear among the four-frequency participants, even when another frequency was unavailable.

## Analysis

Use the [same records and definitions](../hearing_severity/METHODS.md), including the stringent repeat and crossover checks. All tested screens preserve the original hearing measure. Apply each extra numerical cutoff to both ears at each required frequency after choosing original or retest readings. Above-limit values disqualify profiles under the specified rule. Existing 666, 888 and blank values remain nonnumeric. No attempt is made to predict who might have responded at a different stimulus level. A common recorded range cannot equalize measurement behavior.

The reported comparison is the 2017–18 minus 2005–06 change under four frequencies minus the analogous change under seven. Subtract paired, linearized scores within each survey cycle, including the additional covariance when comparing a cutoff with the original result. Add variances across the two disjoint cycles. Nominal 95% intervals use Student t with 30 degrees of freedom for changes and 15, 16 or 15 for levels. The fixed mix uses the 2000 U.S. standard for ages 70–74, 75–79 and 80+. All cutoffs, including data-derived maxima, are held fixed during uncertainty calculations. The intervals omit uncertainty in those choices.

An [alternate reader and calculation](crosscheck.py) uses the [survey jackknife implementation’s XPT reader and classification](../hearing_qa/README.md) plus a separate estimator. It reconstructs both cohorts, counts and severity directly. Each replicate drops one masked PSU and inflates the remaining weights in the same stratum by m/(m−1) for m PSUs. The jackknife variance sums squared full-estimate deviations weighted by (m−1)/m. Central differences with step 0.0001 independently check the linearized standard errors. For the 90 dB screen at 8 kHz, the stringent ≥35 trend difference gives standard errors of 2.16 by jackknife and 2.15 by linearization. For the change from the original comparison they are 1.50 and 1.49.

## Replay

Keep this directory beside hearing_quality, hearing_qa and hearing_severity. Use the [source register](../hearing_quality/sources.csv) for the six AUX and DEMO XPT files with suffixes D, F and J and the age reference std19.htm. Set INPUTS to their folder outside the repository. The offline verifier needs only Python and the aggregate results. The optional documentation check additionally reads the three AUX codebooks, manual2005.pdf, manual2009.pdf and manual2017.pdf and requires Poppler's pdftotext. This audit used previously extracted manual text from those source receipts. The original PDF bytes were not retrieved again.

```sh
python verify.py
python -m pip install -r ../hearing_quality/requirements.txt
python device.py --inputs "$INPUTS" --out replay
python crosscheck.py --inputs "$INPUTS" --out replay
python verify.py --folder replay
python documentation.py --inputs "$INPUTS" --out replay
```

In levels.csv and changes.csv, value7 and value4 are levels or changes respectively. The delta_pp column subtracts value7 from value4. In changes.csv, vs_unchanged_delta_pp subtracts the original delta_pp from the screened one. In screens.csv, 120 indicates the original numeric range through 120 dB with no additional cutoff. Fields labeled limit are analysis settings. They have no engineering interpretation.
