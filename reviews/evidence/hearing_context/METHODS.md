# A check against the closest paper

## What can be recovered from the published tables?

[Wang, Mo and Wang](https://doi.org/10.3390/audiolres16040111) call the average at 0.5, 1, 2 and 4 kHz PTA4 and the average at 6 and 8 kHz PTA68. Each requires all its component measurements in both ears. The smaller ear-specific mean is used. For the two older groups, [supplementary Tables S2 and S3, page 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13510126.1/audiolres-16-00111-s001.zip), report these margins.

| Ages | Valid PTA4 | Missing PTA68 | PTA4 ≤25 dB | Missing PTA68 within PTA4 ≤25 |
|---|---:|---:|---:|---:|
| 70–79 | 796 | 14.8% | 430 | 4.0% |
| 80+ | 434 | 38.2% | 90 | 14.4% |

Interpreting these **missingness** percentages as unweighted shares rounded to one decimal yields exactly one integer solution per cell. The missing counts are 118 and 166 overall, and 17 and 13 among people with PTA4 ≤25 dB. This interpretation concerns the counts and missingness columns only. Table S3’s discordance estimates and bounds are survey-weighted. The [public-file check](diagnostic.csv) independently reproduces all eight counts.

Thus 254 of 284 people without PTA68 already exceed 25 dB at PTA4. Among older participants with measured PTA4, 710 of 1,230 (57.72%) exceed 25 dB. Restricting them to complete PTA68 leaves 456 of 946 (48.20%). A **9.52-point difference** is implicit under that interpretation of the earlier tables. This is our arithmetic, separate from the paper’s primary analysis.

Applying the same simple screen at ≥35 dB in the public files gives 444 of 1,230 (36.10%) versus 242 of 946 (25.58%). These are unweighted checks in the overlapping 2017–March 2020 release. They cannot validate the weighted 2017–18 result independently. The earlier tables do not supply these ≥35 dB counts.

## Scope and reproducibility

* Use [P_AUX](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_AUX.htm) and P_DEMO. Join by SEQN and select ages 70+. Use first original 1 kHz readings, no crossover substitution, numeric thresholds −10 to 120 dB and bilateral availability. Code 666 means no response and 888 means a threshold could not be obtained. Adding a numeric 3 kHz requirement leaves this particular six-frequency group unchanged. No participant data are distributed.
* Related studies illustrate the scope. [Choi et al., Table 1](https://doi.org/10.1002/ohn.70451) compare hearing screening with NHANES severity categories among adults aged 55+ without reported hearing aid use. [Rein et al.](https://doi.org/10.1016/j.lana.2023.100670) pool multiple survey cycles to model geographic burden. [Humes and Zapala](https://doi.org/10.1177/23312165241260041) treat 8 kHz separately for audiogram classification. [Flamme et al.](https://doi.org/10.1080/14992027.2019.1698068) derive occupational age adjustments using earlier cycles. These are different research questions.
* [Sixteen queries](queries.csv) on 31 December 2026 returned 581 entries across Europe PMC and OpenAlex, including 27 distinct citation keys for Mo et al. The [328 distinct identifier keys](matches.csv) use lowercased DOI or source-specific fallback. Versions can duplicate studies. The focus flag prioritizes citations, targeted queries and title or abstract terms for triage. Only selected primary papers received full-text review. Index omissions, terminology, access limits and unexamined supplements can conceal overlap. No systematic-review or priority claim follows.

Run from this folder. The first command needs only Python 3.12. The public-data replay requires pandas 2.2.3 and checks both raw-file digests before use. The literature refresh saves only identifiers and search tags. The live indexes can change.

~~~sh
python -B verify.py
python -B verify.py --refresh
S=$(mktemp -d)
python -B literature.py --refresh --out "$S/search.csv"
diff -u matches.csv "$S/search.csv"
~~~

Use the inputs option in place of refresh to provide cached XPTs or query JSON named by query identifier. The frozen bibliography contains no abstracts or full-text copies.
