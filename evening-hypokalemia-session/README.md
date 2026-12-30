# A low-potassium label is about twice as common in attended evening exams (NHANES)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Settled** — digital research record, December 29, 2026.
Not peer-reviewed and not clinical guidance. A single potassium
value below a cutoff is a *label*, not a diagnosis of hypokalemia.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Headline results](#headline-results) ·
[Held-out replication](#held-out-replication) ·
[Claim discipline: what this record does and does not claim](#claim-discipline-what-this-record-does-and-does-not-claim) ·
[Limits (read before citing)](#limits-read-before-citing) ·
[Methods in brief](#methods-in-brief) · [Reproduce it](#reproduce-it) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## Plain-language summary

Potassium is a mineral measured in routine blood tests. A result below
3.5 mmol/L is commonly flagged as "low" (hypokalemia). In NHANES, a large
U.S. health survey where people attend morning, afternoon, or
evening exam sessions, that low-potassium flag was about twice as common
among evening attendees as among morning attendees (attended session,
not assigned session): 3.49% of morning attendees versus
6.90% of evening attendees in 2011–2018. Average potassium itself was
lower among evening attendees (4.04 vs 3.90 mmol/L), while
high-potassium flags were not more common among evening attendees —
the distribution among evening attendees sat lower, so more of them
crossed the low cutoff. The same attended-evening excess appeared in
an independent set of survey years (1999–2010). This does not mean
evening attendees were sicker, or that anyone was misdiagnosed: these
are different people attending different sessions, not the same people
tested twice, and one low value is not a diagnosis. It does mean that
comparing low-potassium rates between clinics or surveys that test at
different times of day can mislead. Under existing guidance and
practice, a single borderline value is confirmed with repeat testing
rather than treated as a diagnosis; this record adds only that exam
session is part of the context of such a value. It makes no
recommendation about whether or when any individual's result should
be repeated.

**Words used here:** *session* = the morning/afternoon/evening exam
appointment a participant attended. *Adjusted* = after statistically
accounting for age, sex, race/ethnicity, survey cycle, and body-mass
index. *pp* = percentage points (the difference between two
percentages). *Label* = crossing a fixed cutoff on one measurement.

## Headline results

Discovery era (the sample in which the pattern was first estimated in
this record — a sample label, not a claim that the underlying physiology
or the time-of-day pattern is new; see "Prior work and novelty ceiling"
below),
NHANES 2011–2018, adults ≥20, nonpregnant, by attended session
(attended session is not assigned session)
(n = 20,059 with potassium measured; adjusted n = 19,802):

On a phone, this table may scroll sideways; read each row in full, with
its labels and qualifiers, before quoting a number. The underlying
results files are in [`results/`](results/).

| Measure | Morning | Afternoon | Evening | Adjusted attended-evening − morning |
|---|---:|---:|---:|---:|
| K < 3.5 mmol/L | 3.49% | 4.95% | 6.90% | **+3.64 pp** [95% CI 2.17, 5.12], p = 1.3×10⁻⁶ |
| Mean potassium, mmol/L | 4.04 | 4.00 | 3.90 | −0.132 [−0.152, −0.112] |
| K > 5.0 mmol/L | 0.87% | 0.82% | 0.48% | −0.21 pp (ns) |
| K > 5.5 mmol/L | 0.13% | 0.06% | 0.05% | −0.04 pp (ns) |

- Adjusted afternoon − morning for K < 3.5: +1.32 pp [0.51, 2.13].
  Evening − afternoon: +2.32 pp [0.78, 3.86] — this contrast compares
  groups with near-equal fasting time, so it is not explained by the
  overnight fast bundled with morning sessions. With fasting hours
  added to the model, the attended-evening excess is +2.33 pp [0.72, 3.94].
- The attended-evening excess was positive in all four discovery cycles
  (+4.52, +2.30, +6.56, +1.21 pp; the last, 2017–2018, is not
  significant on its own).
- High-potassium labels move the other way or not at all, as expected
  if the distribution shifts down rather than evening attendees simply
  having more abnormal results of every kind. (The table's adjusted
  column does not adjust for fasting hours; with fasting hours added,
  the K > 5.5 evening − morning difference is −0.08 pp — not
  significant either way.)

![Bar chart of the share of adults with potassium below 3.5 mmol/L by attended exam session (attended, not assigned, session) in three eras: in 2011-2018 it was 3.49% among morning attendees, 4.95% among afternoon attendees and 6.90% among evening attendees, with the same morning-to-evening difference in the 1999-2010 replication era and a smaller morning versus afternoon/evening difference in 2021-2023.](figures/fig1_prevalence_by_session_era.png)

*Figure 1. Share of adults with potassium below 3.5 mmol/L by attended
session; in 2011–2018, 3.49% morning, 4.95% afternoon, 6.90% evening.*

![Forest plot of the adjusted difference between evening and morning attendees (attended, not assigned, session) in the low-potassium label for each of ten survey cycles from 1999-2000 to 2017-2018; every cycle's estimate is positive, ranging from about +1.2 to +6.6 percentage points.](figures/fig2_per_cycle_evening_excess.png)

*Figure 2. Adjusted attended-evening-minus-morning difference in the
low-potassium label by survey cycle, 1999–2000 to 2017–2018; every
cycle positive, about +1.2 to +6.6 percentage points.*

## Held-out replication

The gate was stated before computing held-out results (see
`analysis/02_replication_1999_2010_2021_2023.py`): pass requires the
1999–2010 pooled adjusted attended-evening − morning difference to be positive
with its 95% CI excluding 0, and the 2021–2023 afternoon/evening −
morning point estimate to be positive (2021–2023 public data only
distinguish morning from afternoon/evening combined, so no
evening-specific test exists there).

- **1999–2010 (n = 27,027): +2.90 pp [2.01, 3.78], p = 6.9×10⁻⁹** —
  replicates (prevalence 2.56% / 3.63% / 5.21% morning/afternoon/
  evening; adjusted afternoon +1.06 pp, evening−afternoon +1.83 pp at
  near-equal fasting). Positive in all six cycles (+1.49 to
  +3.89 pp) — **10/10 cycles positive** with discovery.
- **Aug 2021–Aug 2023 (n = 5,301): afternoon/evening − morning
  +0.27 pp [−0.32, 0.86], p = .38** — point estimate positive as
  required, but small and not significant; the combined
  afternoon/evening coding dilutes any evening-specific effect, and
  this era should be read as weak/attenuated, not as confirmation.
  Crucially, the **continuous potassium shift fully replicates**
  there (adjusted PM − morning −0.108 mmol/L [−0.136, −0.079], same
  size as earlier evening shifts) while the **label attenuates**:
  that era's average potassium runs higher and is reported to
  1 decimal, putting 3.5 farther into the tail (morning label rate
  1.61% vs. 2.56% / 3.49% earlier; at K < 3.6 the label difference
  is +2.04 pp [1.28, 2.80]). **Absolute percentage-point sizes are
  platform-dependent** (assay/calibration/reporting differ by era);
  the claim is the within-era session contrast, not a transportable
  absolute pp.
- **Strata (1999–2010, adjusted attended-evening − morning):** women
  **+4.12 pp** [2.58, 5.66] vs. men **+1.71 pp** [0.83, 2.58]
  (interaction p = .0075); people **not taking a diuretic +2.91 pp**
  [2.02, 3.81] — so this is not a diuretic artifact (diuretic,
  RAAS-inhibitor, and CKD evening cells are underpowered; a null
  point there is not evidence of absence). Full strata in
  `results/replication_strata.csv`.

## Claim discipline: what this record does and does not claim

**It claims:** in these NHANES samples, the share of adults crossing
the K < 3.5 cutoff on a single measurement was substantially higher
among evening attendees than morning attendees (attended session, not
assigned session), after adjustment, in two
independent eras, with high-potassium labels not rising.

**It does not claim:**

- That evening attendees truly had lower potassium in a clinical
  sense, or that any session gives the "true" value. There is no
  gold-standard session here.
- That anyone was misdiagnosed or harmed. Hypokalemia is a clinical
  assessment, not one flagged value.
- A within-person effect of appointment time. Attended session is not
  assigned session (switching was allowed), and these are comparisons
  between different people.
- That the 2021–2023 era confirms the effect (see above).

### Prior work and novelty ceiling (search dated December 29, 2026)

This record makes **no priority, first-report, or discovery claim**.
Time-of-day variation in blood potassium — and the point that how
often a low-potassium cutoff is crossed varies with when blood is
drawn — were both reported decades before this record:

- In 7,685 British middle-aged men sampled between 9 a.m. and 7 p.m.,
  mean potassium was higher in the morning than later in the day
  (Pocock et al., 1989).
- In 8 healthy volunteers and 10 people with essential hypertension
  studied over 28 hours, plasma potassium peaked around noon and
  reached its trough around midnight (average peak-to-trough
  difference 0.62 mmol/L); the authors reported that the frequency
  of hypokalemia (K ≤ 3.0 mmol/L in that study) was related to the
  time of measurement and concluded the rhythm "must be considered
  when defining the frequency of hypokalemia" (Solomon et al., 1991).
- In 24 healthy young men sampled every 3 hours, potassium fell
  through the day to a nadir around midnight, and the authors
  advised considering diurnal variation when evaluating potassium
  results (Sennels et al., 2012).
- In 30 subjects sampled every 2 hours, mean potassium was lowest
  at 9 p.m. in both normal and impaired kidney function groups
  (Schmidt et al., 2015).
- NHANES serum-potassium distributions and hypokalemia prevalence
  have also been reported before, without (in the reports found)
  a morning/afternoon/evening session contrast: e.g. NHANES
  1999–2016 prevalence trends (Sun & Weaver, 2021) and NHANES
  2009–2016 sodium/potassium distributions (Overwyk et al., 2021).

A dated web search on December 29, 2026 (queries on potassium
circadian/diurnal variation, hypokalemia by time of day, and NHANES
potassium by examination session) found no earlier report of this
exact NHANES morning/afternoon/evening session contrast for the
K < 3.5 mmol/L label. That is a bounded search result, not proof
that none exists: the search was not a systematic review, did not
cover every database or non-English literature, and should not be
quoted as establishing priority. "Discovery era / discovery
cycles" is a sample label only — the era in which this analysis
first computed the contrast, held out from the replication era —
not a discovery claim. The narrow contribution claimed is the
quantified session contrast in these NHANES samples, with its
replication and limits as stated, consistent with the prior
diurnal-rhythm literature above.

**Prior-work references**

- Pocock SJ, Ashby D, Shaper AG, Walker M, Broughton PM. Diurnal
  variations in serum biochemical and haematological measurements.
  *J Clin Pathol*. 1989;42(2):172–179.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC1141821/
- Solomon R, Weinberg MS, Dubey A. The diurnal rhythm of plasma
  potassium: relationship to diuretic therapy.
  *J Cardiovasc Pharmacol*. 1991;17(5):854–859.
  https://pubmed.ncbi.nlm.nih.gov/1714003/
- Sennels HP, Jørgensen HL, Goetze JP, Fahrenkrug J. Rhythmic
  24-hour variations of frequently used clinical biochemical
  parameters in healthy young males — the Bispebjerg study of
  diurnal variations. *Scand J Clin Lab Invest*. 2012;72(4):287–295.
  https://pubmed.ncbi.nlm.nih.gov/22397709/
- Schmidt ST, et al. Circadian rhythm and day to day variability of
  serum potassium concentration: a pilot study. *J Nephrol*.
  2015;28(2):165–172. https://pubmed.ncbi.nlm.nih.gov/24990164/
- Sun H, Weaver CM. Rising trend of hypokalemia prevalence in the
  US population and possible food causes. *J Am Coll Nutr*.
  2021;40(3):273–279. https://pubmed.ncbi.nlm.nih.gov/32401639/
- Overwyk KJ, et al. Serum sodium and potassium distribution and
  characteristics in the US population, National Health and
  Nutrition Examination Survey 2009–2016. *J Appl Lab Med*.
  2021;6(1):63–78. https://stacks.cdc.gov/view/cdc/153591/cdc_153591_DS1.pdf

## Limits (read before citing)

- **Attended ≠ assigned, and fasting is bundled with session.**
  Morning attendees fasted overnight; evening attendees generally did
  not. The evening-vs-afternoon contrast and fasting adjustment argue
  the effect is not only fasting, but residual selection (who can
  attend when) cannot be ruled out. Evening attendees in these cycles
  are younger on average; adjustment handles measured differences
  only. Trait/falsification controls in the 2011–2018 cohort
  (HbA1c mean, sodium, MCV) were flat or sub-bound by session; see
  the falsification panel in
  [`../session-falsification-nulls/`](../session-falsification-nulls/).
  The correct summary is **"no material selection detected
  in-cohort"** — never "selection excluded": label-level equivalence
  for binary traits was not proven.
- **No clock time in public files** — session (morning/afternoon/
  evening) is the finest time resolution available.
- **Single measurement.** Potassium is sensitive to sample handling
  (e.g. hemolysis raises it); no hemolysis index or processing-time
  variable exists in the public files, so no direct test is
  possible. Directionally, hemolysis and delayed separation *raise*
  measured potassium, so they cannot manufacture an evening
  hypokalemia excess and would bias against it; proxy labs (LDH,
  AST, bilirubin) and the flat high-potassium tail show no pattern
  that explains the evening fall.
- **Era heterogeneity / platform dependence.** The 2017–2018 cycle
  and the 2021–2023 label are weaker. Assay platform changes by era
  (Hitachi 917 → Beckman LX20 → Beckman DxC800 → Roche Cobas 8000);
  within-era contrasts are platform-constant, but absolute label
  rates and pp sizes are platform-dependent — quote within-era
  contrasts only.
- This is the potassium member of a family of session-label records
  (thyroid, iron, white blood cells, blood pressure, pulse); see
  [`../draw-time-labels/`](../draw-time-labels/) for the bundle and
  its shared limits. Each label has its own size and direction; do
  not average them into a single "draw-time effect."

## Methods in brief

Adults ≥20, nonpregnant, attended session morning/afternoon/evening.
Survey-weighted prevalences and means; weighted linear probability /
linear models adjusted for age + age², sex, race/ethnicity, cycle,
and BMI, with PSU-cluster sandwich variance (strata nested in cycle).
MEC weights divided by the number of pooled cycles (CDC combined
weights for 1999–2010; phlebotomy weight primary in 2021–2023).
Sensitivities in the scripts: fasting adjustment, per-cycle
contrasts, continuous potassium, high-potassium tails, medication /
kidney-function strata, and threshold sensitivity (K < 3.3–3.7).
Aggregate results only are written to `results/`; no participant-level
output.

## Reproduce it

Raw NHANES public-use data are not redistributed here. From this
folder, with Python 3 and the packages in `requirements.txt`
(numpy, pandas, scipy, matplotlib):

One command chain:

```sh
bash reproduce.sh   # installs pinned requirements into a scratch .venv (PEP 668-safe), then runs all steps
```

Step by step, the same thing is:
Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```


```sh
python3 download_data.py                      # fetches 51 .xpt files + codebooks from CDC/NCHS into scratch outside the package
python3 analysis/01_discovery_2011_2018.py    # discovery era -> results/discovery_*.{csv,json}
python3 analysis/02_replication_1999_2010_2021_2023.py  # held-out eras -> results/replication_*
python3 analysis/03_figures.py                # figures from aggregate results/ only
```

Manual prerequisite: internet access to the CDC/NCHS public-use site
(https://wwwn.cdc.gov/nchs/nhanes/) for the download step. No other
manual inputs. Data provenance: CDC National Center for Health
Statistics, NHANES public-use files, cycles 1999–2018 and
Aug 2021–Aug 2023 (file list and URL pattern in
`download_data.py`).

**Checked by re-running it (December 29, 2026).** Checking counted
once totals three reruns plus one claims audit: an earlier rerun of
the two analysis scripts (result files byte-identical, figures not
rerun), and two distinct end-to-end reruns of this chain as written.
Separate teams within the same AI-assisted programme ran those
end-to-end reruns ("independent" here means a separate team, not
external peer review; one was by a further internal team), each from a fresh download
of 51 `.xpt` files in a fresh venv with the pinned package versions,
including the figures step (`03_figures.py`); each finished
successfully (exit 0). The
headline numbers above came back the same at the stated rounding —
for example, the K < 3.5 mmol/L label in 3.49% of morning attendees
and 6.90% of evening attendees (attended session, not assigned
session), an adjusted attended-evening − morning difference of +3.64 pp, and
+2.90 pp in the held-out 1999–2010 years, positive in 10/10 cycles.
The result files matched numerically (largest difference
2.1×10⁻¹¹, in the last decimal digits) rather than byte-for-byte, and
the regenerated figures carried the same values and labels. The full
record of these reruns and of the accompanying claims audit is in
[`CHANGELOG.md`](CHANGELOG.md). This checking alone did not change the
status: the record is Settled (promotion logged in
[`CHANGELOG.md`](CHANGELOG.md)), is not peer-reviewed, and is
not clinical guidance.

## AI-use disclosure

This record was produced with substantial AI assistance (Muse agents directed by
Tanmay Patil, December 29, 2026): literature and data screening, analysis code,
drafting, and packaging this record. All numbers are reproducible from the
committed scripts on the cited public-use data. This record is Settled (see CHANGELOG.md) and has not been peer-reviewed. Checking counted once totals three
reruns plus one claims audit and is recorded in
[`CHANGELOG.md`](CHANGELOG.md): separate teams within the same
AI-assisted programme re-ran the analysis from fresh downloads — two
end-to-end reruns as written, figures included, and an earlier
scripts-only rerun, figures not rerun — and every headline claim was
audited against the shipped results (one rerun and the audit were by
a further internal team). That is internal checking by separate teams — it is not external
peer review, and it does not make this record clinical guidance. Further
independent checking is welcomed. If you cite this record, please keep its
Settled status and its framing — attended session, not assigned
session, and a low-potassium label on one measurement, not a diagnosis of
hypokalemia — and do not use it as clinical guidance. Responsibility for
the work is Tanmay Patil's.

## How to cite

> Patil, T. (2026). *A low-potassium label is about twice as common in
> attended evening exams (NHANES).* Settled digital research record
> (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), December 29, 2026. Biology Research Records,
> GitHub repository (`evening-hypokalemia-session/`). Source data:
> NHANES 2011–2018, with held-out 1999–2010 public-use files
> (CDC/NCHS). Cite the commit you read and the date you accessed it.

Please retain the "Settled" status and the label-not-diagnosis
framing when citing.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## License

Written notes, figures, and derived aggregate tables in this package
are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0). Code is licensed
under the [MIT License](LICENSE-MIT). NHANES public-use data are not
covered by either license, remain under CDC/NCHS terms, and are not
relicensed or redistributed here.

---

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
