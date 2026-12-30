# Lung-screening eligibility rests on round-number smoking reports exactly at its cliffs — modern-era NHANES 2013–18 and BRFSS 2022 measurement record (not a misclassification rate, not an ACS-vs-USPSTF headcount)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — digital research record, 2026-12-30.
Not peer-reviewed. Not clinical guidance. An independent rerun from a
fresh public download (separate worker, own code) is recorded in
[`CHANGELOG.md`](CHANGELOG.md); no promotion is logged.
This is a measurement record about how smoking-history answers heap on
round numbers at the exact values a screening gate uses. It is **not**
a measured misclassification rate, **not** a rival eligibility
headcount, and **not** a recommendation to screen or not screen anyone.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Claim, and what is not claimed](#claim-and-what-is-not-claimed) ·
[Headline results](#headline-results) ·
[Prior work, and novelty stated narrowly](#prior-work-and-novelty-stated-narrowly) ·
[Methods](#methods) · [Data and provenance](#data-and-provenance) ·
[Limitations](#limitations) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

US lung-cancer screening eligibility (USPSTF 2021) is a gate with
three numbers: age 50–80, at least 20 pack-years of smoking, and
currently smoking or quit within the past 15 years. A pack-year is
smoking 20 cigarettes (one pack) a day for a year. Two of the gate's
numbers — 20 cigarettes a day and 15 years since quitting — are also
the round numbers people naturally round their answers to. This record
asks how much of the eligibility determination sits exactly on those
rounded answers, in modern data.

In NHANES 2013–18, among adults aged 50–80 who smoke now or quit
within 15 years and whose pack-years can be constructed (n=2,337),
18.8% (95% CI 16.7–20.8) sit in the fragile band of 15–25 pack-years
around the 20 pack-year cutoff, and 31.3% (28.4–34.1) would cross the
cutoff if their reported cigarettes-per-day were 5 higher or 5 lower
— an illustrative sensitivity, **not** a measured error rate. Exactly
20 cigarettes/day is reported by 28.0%, versus about 0% reporting 19
or 21. In BRFSS 2022 (same pool definition, n=46,544), the fragile
share is 21.9% (21.2–22.7), the ±5 sensitivity is 36.6% (35.7–37.5),
and exactly 20/day is 29.8% versus 0.04% at 19/day. On the quit-year
cliff, 5.8% (3.9–7.7) of NHANES 2013–18 USPSTF-eligible adults are
former smokers reporting they quit exactly 15 years ago — the last
eligible year.

The strongest caveat, up front: rounding to a round number is not the
same as being wrong about eligibility. Some "20 a day" and "quit 15
years ago" answers are true, and rounding draws from both sides of
each cliff. The excess mass at exactly 15 years (above the average of
14 and 16) is an **upper bound** of about 4.0% (1.9–6.1) of the
USPSTF-eligible count whose eligibility rests on the heap; the net
bias is plausibly about half that. The American Cancer Society (ACS)
2023 guideline drops the quit-year criterion entirely, so ACS
eligibility is invariant to the quit-year heap — but it inherits all
the pack-year heaping. How many more people ACS makes eligible is
already published (about 4.9 million; Landy et al. 2024, Liu 2025, Manful
2026) and is **not** claimed here.

Why care: eligibility is computed from recalled smoking history, and
the recall heaps exactly where the gate is sharpest. Anyone auditing
screening eligibility from survey or intake answers should expect a
large fragile margin around 20 pack-years and a visible pile-up on
the last eligible quit-year, and should not treat either as precise.

![Two-panel bar chart. Panel A, reported cigarettes per day (exact value) as percent of the age 50-80 current-or-quit-within-15-years pool: NHANES 2013-18 vs BRFSS 2022 — at 20/day, 28.0% and 29.8%; at 19/day, about 0.1% and 0.04%; at 21/day, about 0% and 0.04%; at 10/day, 17.3% and 21.9%; smaller heaps at 5, 15, 25, 30, 40/day and near-zero at 9 and 11/day. Panel B, reported years since quitting (exact value) as percent of NHANES pooled 1999-2018 former smokers aged 50-80 who quit 5-30 years ago: exactly 15 years 8.5% (highlighted, last USPSTF-eligible year) versus 14 years 2.3% and 16 years 2.2%, with similar heaps at 10 years (8.6%) and 20 years (11.3%) where there is no cliff. Same numbers are in the tables below.](figures/fig1_heap_on_cliff.png)

*Figure 1. Heap-on-cliff, modern era primary (Panel A) with pooled
quit-year heap (Panel B). The same numbers are in the tables below,
so the figure is not needed to read the result.*

| Modern-era pool (age 50–80, current or quit ≤15y, constructible pack-years) | n | Fragile 15–25 pack-years % (95% CI) | Crosses 20 pack-years under ±5 cig/day % (95% CI) | Exactly 20 cig/day % | Exactly 19 / 21 cig/day % |
|---|---|---|---|---|---|
| NHANES 2013–18 | 2,337 | 18.8 (16.7–20.8) | 31.3 (28.4–34.1) | 28.0 | ~0.1 / ~0 |
| BRFSS 2022 | 46,544 | 21.9 (21.2–22.7) | 36.6 (35.7–37.5) | 29.8 | 0.04 / 0.04 |

*Survey-weighted percents, design-based (Taylor-linearized) 95% CIs.
The ±5 column is sensitivity to an illustrative perturbation, not
measured misclassification. Full output: `results/lung_heaping_results.csv`.*

**Public data:** NHANES (CDC/NCHS, https://wwwn.cdc.gov/nchs/nhanes/)
and BRFSS 2022 (CDC, https://www.cdc.gov/brfss/annual_data/annual_2022.html)
— raw participant-level data are **not** redistributed here;
[`download_data.py`](download_data.py) fetches them from the source
(see [Data and provenance](#data-and-provenance)).
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
and derived aggregate results CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data remain under
their own terms.
**Reproduce (one command, from this folder):**

```bash
bash reproduce.sh
```

Raw downloads go to a scratch directory **outside this package**
(default: a fresh temporary directory deleted on exit; set
`OPENBIOLOGY_SCRATCH=/path/with/room` to choose and keep it — the
BRFSS zip is ~64 MB, so pick a disk-backed path if your temp
directory is small). Only aggregate `results/` and `figures/` are
written here.

**Words used below:** *pack-year* = 20 cigarettes/day for one year.
*Fragile band* = 15–25 pack-years, straddling the 20 cutoff.
*Heaping* = answers piling up on round numbers. *Recency pool* = the
age 50–80, current-or-quit-within-15-years group above. *USPSTF* =
US Preventive Services Task Force. *ACS* = American Cancer Society.
*NHANES* = National Health and Nutrition Examination Survey. *BRFSS*
= Behavioral Risk Factor Surveillance System. Survey *weights* make
the sample represent the US population; *strata/PSU* are the survey's
sampling units, used for honest confidence intervals.

## Claim, and what is not claimed

**Claim (measurement only).** In modern-era national surveys, smoking
answers heap exactly on the USPSTF gate's cliff values: exactly
20 cigarettes/day is reported by 28.0% (NHANES 2013–18 recency pool,
n=2,337) and 29.8% (BRFSS 2022, n=46,544), versus ≤0.1% at 19 or
21/day; 18.8% (NHANES) to 21.9% (BRFSS) of the pool sits in the
15–25 pack-year fragile band and 31.3–36.6% crosses the 20 pack-year
cutoff under an illustrative ±5 cigarettes/day perturbation; and
5.8% (3.9–7.7) of NHANES 2013–18 USPSTF-eligible adults report
quitting exactly 15 years ago, the last eligible year, with heap
excess above neighbouring years bounded above at about 4.0%
(1.9–6.1) of the eligible count. ACS 2023 eligibility (no quit-year
criterion) is invariant to the quit-year heap but not to pack-year
heaping.

**Not claimed:** any measured misclassification or false-eligibility
rate (the ±5 flip shares and the 4.0% excess are sensitivity/bound
quantities, not error counts); any ACS-vs-USPSTF eligibility headcount
or composition claim (scooped — see Prior work); that heaping is
cliff-seeking behaviour (heaps at 10 and 20 quit-years, where there is
no cliff, are as large — this is generic round-number reporting that
happens to land on the cutoff); that heap-eligible people differ in
lung-cancer risk (no outcome leg); any screening recommendation.

## Headline results

Design-based Taylor-linearized SEs throughout (NHANES: strata =
cycle × SDMVSTRA, PSU = SDMVPSU, interview weights divided by number
of pooled cycles; BRFSS: strata = _STSTR, PSU = _PSU, weight =
_LLCPWT). Full machine-readable output:
`results/lung_heaping_results.csv` + `results/meta.json`, columns in
`results/DATA-DICTIONARY.md`. Every number below is in those files.

### Modern era (headline): NHANES 2013–18 + BRFSS 2022

| Estimate (recency pool unless stated) | NHANES 2013–18 (n=2,337) | BRFSS 2022 (n=46,544) |
|---|---|---|
| Eligible ≥20 pack-years | 60.3% (57.6–62.9) | 64.7% (63.8–65.7) |
| Fragile 15–25 pack-years | 18.8% (16.7–20.8) | 21.9% (21.2–22.7) |
| Fragile 17.5–22.5 pack-years | 10.6% | — (in results file) |
| Flip under +5 / −5 cig/day | 16.7% / 14.6% | 18.2% / 18.4% |
| Flip under either ±5 cig/day | 31.3% (28.4–34.1) | 36.6% (35.7–37.5) |
| Intensity exactly 20/day (19 / 21) | 28.0% (~0.1 / ~0) | 29.8% (0.04 / 0.04) |
| Intensity exactly 10/day; multiple of 5 | 17.3%; 72.9% | 21.9%; 78.3% |
| Exact-15 quitters, share of eligible | 5.8% (3.9–7.7) | 3.1% (2.7–3.5) |

BRFSS asks average cigarettes/day *when smoking regularly*
(lifetime-average framing) and derives quit-years from two reported
ages, which smooths quit heaping; NHANES asks current/at-quit
intensity and quit time directly. The two instruments agreeing on the
intensity heap and fragile/flip magnitudes — with BRFSS larger — is
the replication. Fragility is concentrated where eligibility is
lowest (pooled NHANES: women fragile 20.5% vs men 14.6%; non-Hispanic
Black adults 22.2% fragile / 45.6% eligible vs non-Hispanic White
16.2% / 72.7%; see results file).

### Quit-year heap and the ACS leg (NHANES 2013–18)

Among former smokers aged 50–80 with ≥20 pack-years, reported
quit-years heap at every multiple of 5 (10y, 15y, 20y each ≈6–7%)
versus 14y 2.7% and 16y 1.5%. Excess at exactly 15 versus the mean of
14 and 16 is 4.0% (1.9–6.1) of the USPSTF-eligible count and 9.6%
(4.1–15.1) of the ACS-minus-USPSTF gap — both **upper bounds** on
false-in eligibility, because rounding to the nearest 5 draws from
both sides and the density below 15 exceeds that above it; a
symmetric-rounding read puts net bias at roughly half the bound
(~2% of eligible). No-cliff controls: excess at 10 and at 20 years
are of similar size, confirming generic 5-year rounding. ACS
eligibility does not move when a quit report moves between 15 and 20
years; USPSTF eligibility does. The ACS-added group (quit >15y,
≥20 pack-years) is itself pack-year-fragile: 24.2% sit at 20–25
pack-years and 6.0% at exactly 20.0 pack-years (results file), so
"ACS count is cleaner" is false in aggregate — it is quit-heap-
invariant but pack-year-fragile at the margin it adds. Medicare/CMS
coverage still uses a quit-within-15-years criterion (age 50–77), so
the heap cliff remains payment-relevant even where ACS is adopted.

### Stability appendix: NHANES pooled 1999–2018

Pooling ten cycles (n=7,142) buys precision on heaping but averages a
heavier-smoking era with modern cohorts, so pooled fragile/flip
shares are **not** current-population estimates and are reported only
as stability evidence: eligible 66.1% (64.4–67.8); fragile 15–25
pack-years 17.3% (16.1–18.5) — this **fails** the pre-stated ≥20%
fragile bar, with CI excluding 20; flip either ±5 cig/day 28.0%
(26.5–29.4); flip under ±2 cig/day 5.7% (+2) / 6.8% (−2); intensity
exactly 20/day 29.1% versus 19/day 0.06% and 21/day 0.0%; multiple
of 5: 76.3%. Quit exactly 15 years: 8.5% (7.4–9.5) of former smokers
aged 50–80 who quit 5–30 years ago (n=5,345), versus 14y 2.3% and
16y 2.2% (3.8× neighbours; heaps also at 10y 8.6% and 20y 11.3%);
exact-15 quitters are 5.5% (4.6–6.4) of eligible. Era trend in
fragile share: 1999–2006 15.0%, 2007–12 18.3%, 2013–18 18.8%
(eligibility falling 74.3% → 60.3%) — fragility rises as smoking
lightens, which is why the modern era is the headline and the pooled
average is the appendix. Current-smokers-only pooled: fragile 18.1%,
flip 32.0%. Age 50–79 sensitivity: fragile 17.3%, flip 27.6%
(topcoded age 80 is not driving results). Per-cycle intensity=20
ranges 24–33% in every cycle (results file).

Pre-stated criteria (written before pooled results): pooled fragile
≥20% **failed** (17.3%); flip ≥25%, intensity-heap, quit-heap (≥2×
neighbours), exact-15 ≥3% of eligible, and era-stability (<7pp)
criteria **passed**; no kill trigger fired. Verdict carried into this
package: Preliminary, modern-era headline, pooled as appendix — not
upgraded, not settled. See `GATES.md`.

## Prior work, and novelty stated narrowly

Already published, and not claimed here: heaping/digit preference in
cigarettes-per-day reports (Klesges et al. 1995; Wang & Heitjan 2008;
Shiffman et al. 2009; Heitjan et al., arXiv:1301.2429 — biochemical
markers are smooth while self-report heaps); eligibility flips from
recall error in small retest studies (11.8% flip at the 20 pack-year
threshold over one month, n=102, PMC6951268) and measurement-error
microsimulation in VA data; EHR (electronic health record) smoking-data inaccuracy moving
eligibility counts (JAMIA 2022); pack-year versus duration rules and
disparities (JCO 2024); and the ACS-vs-USPSTF eligibility count
itself — Landy et al. (Katki senior author), Cancer 2024 (+4.9 million eligible when the
quit-year criterion is removed, NHIS (National Health Interview Survey) 2015–18), Liu et al., Cancer
Prevention Research 2025 (BRFSS 2022, +4,980,187), Manful et al.,
CHEST 2026 (27% → 33% eligible across three cohorts). Any generic
"ACS makes ~5 million more eligible" or "pack-years misclassify"
headline is scooped and is disowned above.

Narrow residue claimed: national quantification of heaping *exactly
on the two cliff values* (20 cigarettes/day, where neighbours are
~0%; quit exactly 15 years, 3.8× neighbours) together with the
fragile-band/flip sensitivity of USPSTF eligibility and the share of
the eligible count resting on the exact-15 report, replicated across
two instruments in the modern era with design-based CIs, and the
excess-15 upper bound relative to the ACS–USPSTF gap. No publication
doing that interaction was found in searches on 2026-12-30; that is a
search-bounded statement, not a priority claim. Novelty is thin by
design and the record is graded Preliminary accordingly (attacker
score 17/30 in the originating hunt).

## Methods

Guidelines, exact: USPSTF 2021 (Grade B) — annual low-dose CT (computed tomography scan) for
"adults aged 50 to 80 years who have a 20 pack-year smoking history
and currently smoke or have quit within the past 15 years";
discontinue after 15 years not smoking; "one pack-year is the
equivalent of smoking an average of 20 cigarettes — 1 pack — per day
for a year" (JAMA 2021;325:962–970, doi:10.1001/jama.2021.1117;
https://uspstf.ahrq.gov/uspstf/recommendation/lung-cancer-screening).
ACS 2023 — age 50–80, ≥20 pack-years, current/former smoker; years
since quitting is not a criterion (Wolf et al., CA Cancer J Clin
2023, doi:10.3322/caac.21811).

NHANES construction: DEMO+SMQ, cycles 1999–00 to 2017–18. Ever-smoker
SMQ020=1 (≥100 cigarettes); current SMQ040 1/2, former SMQ040=3;
quit-years from SMQ050Q/SMQ050U (66666 coded 50 years; refused/don't
know missing); intensity = SMD090 (1999–2002) / SMD650 (2003–18)
current past-30-day average, SMD057 at-quit for former, valid 1–95;
start age SMD030 valid 5–60; duration = (age − quit-years) − start
age; pack-years = intensity/20 × duration. 2021–23 excluded (SMQ
lacks the needed items); 2017–Mar 2020 pre-pandemic file excluded
(overlaps 2017–18). BRFSS 2022 construction: SMOKE100=1; current
SMOKDAY2 1/2, former 3; intensity LCSNUMCG (average when smoking
regularly), ages LCSFIRST/LCSLAST, age _AGE80; quit-years = age −
LCSLAST; duration from regular-smoking ages; codes ≥777 missing.
Pool: age 50–80, current or quit ≤15 years, constructible pack-years
(NHANES 2013–18 n=2,337; BRFSS 2022 n=46,544; pooled NHANES n=7,142).
Pack-years missing for 3.3–3.6% of the age/recency pool in 2013–18
NHANES cycles, 7–11% in 1999–2012 cycles, 6.3% in BRFSS 2022
(`results/meta.json`). Variance: Taylor linearization as above.
Software: Python 3.12.3, pandas 2.1.4, numpy 1.26.4, matplotlib
3.8.4 (figure only).

## Data and provenance

NHANES public-use XPT files from
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{1999,2001,…,2017}/DataFiles/{DEMO,SMQ}[_B.._J].xpt
(20 files, fresh-downloaded by `download_data.py`; row counts in
`results/meta.json`). BRFSS 2022 LLCP2022 SAS transport file
(445,132 records) from
https://www.cdc.gov/brfss/annual_data/2022/files/LLCP2022XPT.zip.
Accessed 2026-12-30. No raw participant-level data are redistributed;
only aggregate results ship in this package.

## Limitations

Ordered by severity. (1) Flip shares are sensitivity to an
illustrative ±5 cigarettes/day perturbation (one heap step), not a
measured error distribution; rounding 17–23 to 20 is ±3, and the ±2
flip shares (5.7%/6.8% pooled) are the smaller, equally illustrative
companion. Do not quote 28–37% as "misclassified". (2) Heap excess
at 15 years is an upper bound, not a false-in count; net bias
plausibly ~half. (3) NHANES intensity is current/at-quit, not
lifetime average; former smokers taper before quitting, understating
pack-years — BRFSS's lifetime-average framing giving *larger*
fragile/flip shares argues this does not explain the headline, but
levels are construction-dependent and NHANES weighted totals run
above BRFSS/NHIS (National Health Interview Survey) counts, which is why only shares are reported.
(4) Pooled 1999–2018 averages dilute modern fragility (era trend
above); early-cycle pack-year missingness (7–11%) selects the early
pool. (5) Age is topcoded at 80 (80+ in 2007+ cycles); the 50–79
sensitivity is unchanged. (6) Some heaping may be true pack-size
behaviour (packs of 20, half-packs of 10); neighbour counts near
zero (19/day 0.06% vs 20/day 29.1% pooled) are incompatible with a
smooth true-consumption distribution plus small rationing, so most
of the heap is reporting — but heap size is not error magnitude.
(7) Quit heaping differs by instrument (NHANES direct report vs
BRFSS age difference: BRFSS quit=15 is 4.6% vs neighbours 3.3%/2.9%,
1.5×); do not pool quit heap across instruments. (8) No outcome leg:
nothing here shows heap-eligible people differ in cancer risk.
(9) Novelty residue is narrow (attacker 17/30); this is a
Preliminary measurement record, not a settled discovery claim.

## Reproduction

`bash reproduce.sh` downloads the 20 NHANES files and the BRFSS 2022
zip from CDC into scratch outside the package, runs
`code/01_analysis.py` (aggregate `results/lung_heaping_results.csv`,
`results/meta.json`) and `code/02_figure.py`
(`figures/fig1_heap_on_cliff.png`), then self-checks eleven headline
values (modern fragile/flip/intensity/exact-15, BRFSS fragile/flip,
pooled fragile/flip/intensity, pooled quit=15, excess-15 bound)
against the committed record and exits nonzero on mismatch, printing
`REPRODUCE_STATUS=FULL` on success. Verified end-to-end from a fresh
download on 2026-12-30 (Python 3.12.3; pinned deps in
`requirements.txt`, installed into a scratch venv only if absent).
That rerun was independent in the programme sense — a separate
worker with its own code, not external peer review. Status remains
Preliminary absent a logged promotion.

## AI-use disclosure

This analysis — hypothesis screening, adversarial try-to-break
checks, code, figures, this write-up, and packaging this record —
was produced with substantial AI assistance (Muse agents directed
by Tanmay Patil, 2026-12-30). All numbers above are outputs of the
committed scripts on the cited public-use data and can be reproduced
end-to-end as shown. Responsibility for the work is Tanmay Patil's.
This record is Preliminary and has not been peer-reviewed. External
independent checking is welcomed and should precede any citation or
clinical use.

## Repository layout

```
README.md                  this file
CHANGELOG.md               rerun/audit evidence + corrections; no promotion logged
GATES.md                   pre-stated kill criteria + owed publish/Settled gates
download_data.py           fetch NHANES + BRFSS public-use files from CDC
requirements.txt           pinned dependencies (verified versions)
code/01_analysis.py        all estimands -> results/ (aggregate only)
code/02_figure.py          Figure 1 from results/
figures/fig1_heap_on_cliff.png
results/lung_heaping_results.csv, meta.json, DATA-DICTIONARY.md
LICENSE-MIT                code license
LICENSE-CC-BY-4.0          notes/figures/aggregate-results license
LICENSES.md                license summary
(scratch, outside package) downloaded source files; not shipped
```

## How to cite

Preliminary, non-peer-reviewed research record. If you use these
results, cite the record, its status, and the commit you read, and
carry the qualifiers with the numbers (modern era; recency-pool
denominator; ±5 flip = illustrative sensitivity, not
misclassification; excess-15 = upper bound; no ACS headcount claim):

> Patil T. Lung-screening eligibility rests on round-number smoking
> reports exactly at its cliffs — modern-era NHANES 2013–18 and
> BRFSS 2022 measurement record
> (`lung-screening-heaping/`). Biology Research Records, GitHub
> repository. Preliminary research record (not peer-reviewed;
> produced with substantial AI assistance directed by Tanmay Patil),
> 2026-12-30. Cite the commit you read and the date you accessed it.
> Source data: NHANES 1999–2018 and BRFSS 2022 public-use files (CDC).

Also cite Landy et al. 2024, Liu et al. 2025, and Manful et al. 2026
for ACS-vs-USPSTF eligibility counts rather than presenting any
count as new, and the heaping literature above for digit preference
itself.

License: code is under the [MIT License](LICENSE-MIT). Written notes,
figures, and derived aggregate results authored for this package are
under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data remain under their
own terms and are not relicensed here.

## License

Code in this package is licensed under the MIT License (see
[`LICENSE-MIT`](LICENSE-MIT)). Written notes, figures, and derived
aggregate results authored for this package are licensed under
[CC BY 4.0](LICENSE-CC-BY-4.0). Third-party source data are not
covered by either license, remain under their own terms, and are not
relicensed here; no raw participant-level source data are included in
this package.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
