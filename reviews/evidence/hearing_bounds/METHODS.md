# Definitions and reproduction

The source records are the NHANES public [D](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AUX_D.htm), [F](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2009/DataFiles/AUX_F.htm) and [J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/AUX_J.htm) audiometry and demographics files for 2005–06, 2009–10 and 2017–18. [Source hashes](sources.csv) distinguish replay inputs from documentation and prior literature.

## Targets and observations

Start with DEMO participants aged 70+ examined in the MEC (RIDSTATR=2), with positive WTMEC2YR. Left-join AUX by SEQN. All matched a component status. This defines an examined age group, including participants who could not take the hearing test. Enrollment in the population, examination and audiometry completion are distinct. The component status AUAEXSTS can be 1 complete, 2 partial or 3 not done. Status 2 may reflect missing portions other than pure-tone testing. Status 1 can include nonnumeric responses. It is an administrative restriction assessed during testing and need not be independent of hearing.

The main three targets use statuses 1, 1–2 and 1–3 respectively. Count any observed outcome passing the same measurement screen in the target. The fourth CSV target, `all_mec_complete_evidence`, leaves every partial exam unresolved to show the cost of discarding its measurements. In [completion.csv](completion.csv) the status shares use the full examined denominator. The classified percentages use each status group. The final column is each group's classified share of the entire examined weight.

* Use the initial AUXU 1 kHz threshold for the mean. The second is a reliability check. An available AUXR crossover retest supersedes the original at that frequency, including a recorded 666 (no response) or 888 (could not obtain). A blank retest retains the original. No numeric value is assigned to either code. Numeric thresholds here span −10 to 120 dB.
* Require both original 1 kHz readings in each ear to be numeric and differ by less than 10 dB. Apply the same difference check to paired numeric crossover retests. This is an analyst's stringent rule informed by [Benedict et al.](https://doi.org/10.3390/toxics13090801). The [NHANES manual, pp. 3-54 and 3-64 to 3-66](https://wwwn.cdc.gov/nchs/data/nhanes/public/2017/manuals/2018-Audiometry-Procedures-Manual-508.pdf) identifies differences **greater than** 10 dB as unacceptable. The `le10` sensitivity allows exactly 10 dB while retaining the analyst's crossover convention.
* A case requires four numeric values in each ear and sums ≥80 dB in both. Under bilateral repeat quality, a fully measured ear below 80 dB suffices to rule out a case. The script verifies that this adds no one beyond bilateral numeric outcomes. `ear_only` additionally accepts such a noncase if the opposite ear fails repeat quality. This can only reduce an upper prevalence bound. The seven-frequency count further requires numeric 3, 6 and 8 kHz values in both ears.
* The screen coarsens unreliable or incomplete tests to unknown. Sharpness applies to that retained binary information. The analysis makes no claims about all possible physiological completions of a partial audiogram.

## Endpoint arithmetic

Within a target let W be total weight, Y classified positive weight and N classified negative weight. The lower endpoint is Y/W and the upper endpoint is 1 − N/W. Their difference is the unresolved fraction. Assigning all unknowns negative or all positive attains those two endpoints. For the fixed age mix, average the separate age-specific endpoints using [SEER 2000 U.S. standard counts](https://seer.cancer.gov/stdpopulations/stdpop.19ages.html) of 8,725,574, 7,414,559 and 9,159,407 at 70–74, 75–79 and 80+, normalized to sum to one. The last bin combines ages 80–84 and 85+ to accommodate age top-coding.

For independent assignments across the two cross-sections the change spans late lower minus early upper through late upper minus early lower. These endpoints are attainable. Interior values need not all be attainable with discrete weights. Survey strata and clusters affect sampling uncertainty, which these calculations do not estimate.

For the full MEC sample let L be the lower endpoint, U the unresolved share and q the case fraction within unresolved weight. Subscripts 0 and 1 denote 2005–06 and 2017–18. Then prevalence equals L + Uq. A nonnegative change requires

```
q1 − q0 ≥ (L0 − L1) / U1 + (U0 / U1 − 1) q0.
```

The multiplier of q0 is positive in both mixes. Dropping its term gives the necessary minimum gap in [tipping.csv](tipping.csv), a continuous relaxation. For example the crude requirement is q1 ≥ 0.48349 + 1.21381 q0. Even if all late unresolved weight were positive, early unresolved prevalence could be at most 42.55% for the decline to disappear. In the standardized comparison q refers to unresolved weight *after* standardizing the whole target, which can differ from standardizing only the unresolved subgroup.

## Context and checks

[Mo et al. 2024](https://doi.org/10.1186/s12889-024-18426-9) motivates the comparison. [Wang, Mo and Wang 2026](https://doi.org/10.3390/audiolres16040111) already examined high-frequency missingness and bounded a different discordance outcome using NHANES G, I and P. The contribution here is the sensitivity of an older-age, four-frequency comparison to explicit target populations and quality rules. The authors' original implementation is unknown. This is neither independent human review nor a claim of priority.

Run these commands in this folder. The first block uses the Python standard library only.

```bash
sha256sum -c SHA256SUMS
python verify.py
python bounds.py --out replay
for f in bounds changes completion tipping; do cmp "$f.csv" "replay/$f.csv"; done
```

The full replay used Python 3.12.14. Public data are read into memory and only grouped outputs are saved. Status-by-age denominator cells contain at least 10 people. Some outcome subcounts are small. Aggregated weight sums are rounded to four decimals in units of persons.

```bash
python -m pip install -r requirements.txt
mkdir -p replay
python prepare.py --refresh --out replay/aggregate.csv
cmp aggregate.csv replay/aggregate.csv
python bounds.py --input replay/aggregate.csv --out replay
python verify.py --folder replay
```

Use `--inputs DIRECTORY` in place of `--refresh` for a local copy of the seven replay files. Refreshed source bytes must match their recorded digests. Verification independently enumerates age-specific extreme assignments from the aggregate rather than importing the bounds functions. It does not independently certify the clinical choices.
