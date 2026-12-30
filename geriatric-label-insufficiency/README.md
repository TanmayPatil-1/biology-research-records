# Geriatric insufficiency statements in FDA labels show no detected improvement

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 29, 2026.
Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Claim](#claim) ·
[Denominator (the point of this record)](#denominator-the-point-of-this-record) ·
[Results](#results) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Reproduce](#reproduce) · [AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

When a new drug is approved in the US, its official label has a short
"Geriatric Use" section about patients aged 65 and older. In about 4 in 10
new drugs approved from 2012 to 2025 (216 of 535 labels with a geriatric
section, 40.4%), that section says the clinical studies did not
include enough older patients to tell whether they respond differently
from younger patients. Comparing approval eras, this record found **no
detected improvement**: the share was 42.9% (90 of 210) for drugs
approved in 2021–2025 versus 38.3% (106 of 277) for 2012–2019, a
difference of +4.6 percentage points with a 95% confidence interval of
−4.2 to +13.4 percentage points. That interval includes no change, and
also includes an improvement of up to about 4 percentage points, so
these data do not show that the share rose or stayed exactly the same —
only that no improvement was detected. Almost
no label (13 of 535, 2.4%) mentions patients aged 85 or older at all.
That does not mean these drugs are unsafe for older people — it means the label itself
says the evidence in older patients was too thin to judge.

**Words used below:** *Insufficiency statement* — the label sentence
saying studies did not include enough patients aged 65 or older to
tell whether they respond differently. *Classifier* — the automated
text rule that flags those statements. *Blinded holdout* — a fresh set
of labels, not used to build the rule, coded by hand without seeing the
rule's answer, to check its accuracy. *95% CI (confidence interval)* —
an uncertainty range; if it includes no change, the data do not rule
out no change. *Percentage point (pp)* — the arithmetic difference
between two percentages. *NME* — new molecular entity, a drug with a
new active ingredient. *FDA* — the US Food and Drug Administration.
*Wilson 95% CI* — an uncertainty range for a percentage (the whiskers
in Figure 1). *Geriatric-relevant subset* — the labels left after
excluding clearly low-relevance ones (largely pediatric,
pregnancy-associated, contraception/postpartum, age-capped or
premenopausal, or pediatric-only; see Relevance below). *openFDA* —
the FDA's public data service; a *Structured Product Label* is the
standard electronic form of a drug label.

## Key numbers

Preliminary (see status line above), 2026-12-29 snapshot of current
label text by approval cohort, unless a row says "at approval"
(sampled initial labels). No detected improvement: 42.9% (90/210) for
2021–2025 approvals versus 38.3% (106/277) for 2012–2019, a
difference of +4.6 percentage points (95% CI −4.2 to +13.4) — that
interval includes no change and up to a 4.2 pp improvement, so it
does not establish a rise. An insufficiency statement does not mean
a drug is unsafe for older people (see Limits).

| Headline count (2026-12-29 snapshot) | Value |
|---|---|
| Labels with a ≥65 insufficiency statement, 2012–2025 approvals | 216 of 535 (40.4%) |
| Same, 2021–2025 approvals (current label) | 90 of 210 (42.9%) |
| Same, geriatric-relevant subset only | 198 of 511 (38.7%) |
| Same at approval, sampled 2016–2019 initial labels | 26 of 69 (37.7%) |
| Same at approval, sampled 2021–2025 initial labels | 36 of 70 (51.4%) |
| Labels mentioning age 85 at all, 2012–2025 | 13 of 535 (2.4%) |
| Classifier accuracy, fresh blinded holdout | 141 of 150 (94.0%) |

![Bar chart, share of new-drug labels with geriatric insufficiency statement (age 65 and older), Wilson 95% confidence intervals. A, current label by approval era: 2012–2015 33.9% (n=124), 2016–2019 41.8% (n=153), 2020 41.7% (n=48), 2021–2025 42.9% (n=210). B, relevance subsets: all labels 2012–2025 40.4% (216/535), geriatric-relevant 38.7% (198/511), relevant 2021–2025 40.6% (80/197), high-geriatric-burden 18.4% (41/223).](figures/fig1_era_relevance.png)

*Figure 1. Share of labels with a ≥65 insufficiency statement
(current label text, 2026-12-29 snapshot; whiskers are Wilson 95%
CIs). Panel A: by approval era. Panel B: relevance subsets. The same
numbers are in the tables below, so the figure is not needed to read
the result. Generated by `code/08_make_figure.py` from
`results/table1_era_rates.csv` and `results/table3_relevance.csv`.*

**Public data:** FDA label and approval data via openFDA —
Drugs@FDA approvals at https://api.fda.gov/drug/drugsfda.json and
current Structured Product Labels at
https://api.fda.gov/drug/label.json ; initial-approval label PDFs
from Drugs@FDA (accessdata.fda.gov). Full provenance, queries, and
prior-work links are in [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md).
Raw label text and label PDFs are **not** redistributed here; the
scripts below re-fetch them from FDA.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
and derived aggregate results CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); FDA/openFDA source data
remain under their own terms and are not relicensed here.
**Reproduce (one command, from this folder). Prerequisite first:
`pdftotext` from poppler must be on PATH (steps 06–07 extract text
from the initial-label PDFs with it; pip cannot install it —
Debian/Ubuntu `sudo apt install poppler-utils`, macOS
`brew install poppler`). `reproduce.sh` checks for it before any
download and stops with those instructions if it is missing:**

```bash
bash reproduce.sh
```

## Claim

> In a December 29, 2026 snapshot of current FDA Structured Product
> Labels (via openFDA) for ingredient-deduped new molecular entities
> approved 2012–2025 with a geriatric-use section, **216 of 535 labels
> (40.4%, Wilson 95% CI 36.3–44.6)** carry a regulatory insufficiency
> statement for patients ≥65 (e.g. "did not include sufficient numbers
> of patients aged 65 and over to determine whether they respond
> differently"). The share is **42.9% (90/210)** for 2021–2025 approvals
> versus 38.3% (106/277) for 2012–2019 (difference +4.6 pp, 95% CI
> −4.2 to +13.4; logistic OR/year 1.034, 0.988–1.082) — no detected improvement
> (the CI includes no change and up to a 4.2 pp improvement; it does not
> establish a rise)
> after the FDA's 2020 draft geriatric-labeling guidance, which urged
> reporting in 65–74 / 75–84 / 85+ subgroups. Only **2.4% (13/535)** of
> labels mention age 85 at all.

This is a dated census of public label text, not a priority claim:
earlier audits exist (2002–2011 approvals; 2016–May 2019 NMEs at 32%,
26/82, in trade press — see `DATA_PROVENANCE.md`). The contribution
here is the post-2020-guidance window, the relevance restriction, the
at-approval check, and a validated classifier, all on a deduped
denominator.

## Denominator (the point of this record)

Raw label-document counts are duplicate-riddled (generics, repackagers,
paired NDAs). This record dedupes first:

1. Drugs@FDA via openFDA `drugsfda`: TYPE 1 / TYPE 1/4 original
   approvals 1998–2025 = 996 applications → **984 ingredient-set-deduped**
   (paired oral/IV NDAs collapsed to earliest approval; generics
   excluded by construction).
2. Joined to the current openFDA SPL label by application number
   (1 label/application, latest `effective_time`): 832/984 labeled.
3. Primary cohort 2012–2025: 616 deduped approvals → 561 labeled →
   **535 with a geriatric-use section** (the headline denominator).
   Bounds over all 616 approvals, treating the 81 without a geriatric
   section as all-insufficient or none-insufficient: **35.1–48.2%**, so
   denominator attrition cannot make the rate trivial.

The primary estimand is *current label text by approval cohort*. The
at-approval analysis below checks that this is not a label-aging
artifact.

## Results

### By approval era (current label)

On a phone, this table may scroll sideways; read each column in full, with its labels and qualifiers, before quoting a number.

| Measure | 2012–2015 | 2016–2019 | 2020 | 2021–2025 | 2012–2025 |
|---|---|---|---|---|---|
| Approvals | 151 | 175 | 53 | 237 | 616 |
| Geriatric section | 124 | 153 | 48 | 210 | 535 |
| Insufficient ≥65 | 42 (33.9%) | 64 (41.8%) | 20 (41.7%) | 90 (42.9%) | 216 (40.4%) |
| Wilson 95% | 26.1–42.6 | 34.3–49.8 | 28.8–55.7 | 36.4–49.6 | 36.3–44.6 |
| Mention 75 | 62.1% | 49.7% | 47.9% | 58.1% | 55.7% |
| Mention 85 | 2.4% | 1.3% | 4.2% | 2.9% | 2.4% |
| %≥65 reported | 58.1% | 55.6% | 58.3% | 64.3% | 59.8% |

Yearly rates (`results/table2_yearly.csv`) range 25–50% with no
downward drift. Full era table: `results/table1_era_rates.csv`.

### Relevance: it is not just pediatric drugs

Excluding clearly low-geriatric-relevance labels (label/indication says
largely pediatric, pregnancy-associated, contraception/postpartum,
age-capped or premenopausal, pediatric-only; 24/535, listed in
`results/table4_low_relevance_excluded.csv`) moves the headline only
40.4% → **38.7% (198/511, 34.6–43.0)**; relevant 2021–2025 is 40.6%
(80/197). A stricter exclusion (also acne/ADHD and pediatric-onset
diseases, +8) gives 38.8% (195/503). Even in a high-geriatric-burden
keyword subset (oncology, cardiometabolic, COPD, osteoporosis,
neurodegenerative, CKD, prostate, eye-aging, etc.) the rate is
**18.4% (41/223)**, 21.0% (17/81) for 2021–2025 — above the
pre-stated 15% kill line. Exploratory keyword therapeutic-area strata
are in `results/table3_relevance.csv` (immune/inflammatory 21/25 =
84.0% is the largest; keyword assignment is crude — see Limits).

### At approval: not a label-aging artifact

Initial labels were fetched from Drugs@FDA (accessdata PDFs) for a
random geriatric-relevant sample of 75 approvals from 2016–2019 and
75 from 2021–2025 (seed in `PRESTATE.md`); 139/150 were retrieved and
the geriatric section extracted from all 139.

| Era | Insufficient at approval | Current label, same drugs |
|---|---|---|
| 2016–2019 | 26/69 = 37.7% (27.2–49.5) | 28/69 = 40.6% |
| 2021–2025 | 36/70 = 51.4% (40.0–62.8) | 35/70 = 50.0% |

At-approval difference 2021–2025 minus 2016–2019: **+13.7 pp (95% CI
−2.6 to +30.1)** — no detected post-guidance improvement at approval
(the CI includes no change); the CI
excludes any improvement larger than ~3 pp in this sample. Paired
transitions: 134/139 unchanged from initial to current label (3 gained
the statement, 2 lost it), so the current-label trend is not older
labels shedding the statement over time. Age-85 mention was **0/139 at
approval** (1/139 current in this sample). Sample levels run above
population rates (sampling variation at n=70); use the paired/difference
contrasts, not sample levels. Per-drug rows: `results/table6_at_approval_rows.csv`.

### Classifier validation (fresh holdout)

The insufficiency classifier is a regex over the geriatric-use section
(`code/02_analyze.py`, `INS65`; 75-only insufficiency excluded). It was
developed on 60 hand-read labels (56/60 pre-fix, 60/60 post-fix on the
same sample — optimistic), then validated under a protocol pre-specified
before adjudication (`PRESTATE.md`): era-stratified random sample of 150
labels excluding all 60 development labels, blinded single-adjudicator
semantic coding frozen before scoring.

- **Accuracy 141/150 = 94.0%** (Wilson 89.0–96.8), clearing the ≥90%
  point-estimate gate; the CI lower bound is below 90%, so the claim is
  "94.0% on n=150", not "≥90% with 95% confidence".
- Sensitivity 88.4%, specificity 98.8%, positive predictive value
  (PPV) 98.4%, negative predictive value (NPV) 90.9%, κ=0.878.
  Confusion: true positives (TP) 61, false negatives (FN) 8, false
  positives (FP) 1, true negatives (TN) 80. Era accuracy: 2012–15 35/35,
  2016–19 40/42, 2020 13/14, 2021–25 53/59.
- Errors run conservative (8 FN / 1 FP): the classifier *undercounts*
  semantic insufficiency. On the same 150 drugs, manual prevalence was
  46.0% (69/150) vs classifier 41.3% (62/150). A Rogan–Gladen correction
  using holdout sensitivity/specificity gives 44.9% (2012–25), 47.7%
  (2021–25), 43.0% (relevant-broad) — reported as sensitivity only; the
  headline estimand stays the regulatory statement as written.
- No classifier edits were made after seeing the holdout; any fix
  (e.g. "too few", "not established", "did not enroll") requires a new
  holdout before claiming improvement. Rows: `results/table5_holdout_rows.csv`;
  frozen manual codes: `results/manual_codes.txt`.

## Limits — read before citing

- **Insufficiency statement ≠ unsafe in older adults, and ≠ no older
  patients enrolled.** Some labels report a substantial %≥65 *and* carry
  the statement. The claim is about label-declared evidentiary
  sufficiency for judging differential response, nothing more.
- **Current-label estimand.** Headline rates use label text as of
  2026-12-29 grouped by approval year. The at-approval sample (above)
  is the check against label-aging confounding; it is a sample
  (139/150 retrieved), and retrieval failure (11/150) is unproven to be
  unrelated to geriatric text.
- **Missing labels.** 81/616 approvals (2012–25) have no geriatric
  section in the joined current label, concentrated in
  discontinued/withdrawn products; bounds are 35.1–48.2%. DailyMed
  brand-level recovery (tested: 25/57 missing 2012+ labels recoverable)
  was not folded into the headline.
- **Single adjudicator** for holdout coding; one ambiguous label
  (EPIDIOLEX, >55 threshold) was coded positive in the primary analysis
  (flipping it: 142/150 = 94.7%). One openFDA section misparse was found
  in the full cohort (AKLIEF, 1/535) — negligible.
- **Keyword strata are exploratory.** Relevance, high-burden, and
  therapeutic-area subsets use indication/label keyword rules
  (indications truncated at 2000 chars in the pull); they are for
  robustness and wedge selection, not precise epidemiology. No ATC/EPC
  cleanup was done.
- **Scope:** new molecular entities only. Legacy drugs and generics,
  where older-adult use is often heaviest, are out of scope.
- Prior work exists and no priority is claimed (see
  `DATA_PROVENANCE.md`).

## Reproduce

One command chain, from this folder (same steps as the annotated list
below it):

```bash
bash reproduce.sh
```

Raw pulls (the ~17 MB cohort JSON and ~144 MB of initial-label PDFs)
and regenerated tables go to a scratch directory **outside this
package** — by default a fresh temporary directory that
`reproduce.sh` deletes when it finishes. Nothing raw is written into
the package folder; only the figure in `figures/` is written here,
and the committed `results/` snapshot is not overwritten. If your
temp directory is small or full — or you want to keep the pulls and
regenerated tables to compare against `results/` — choose the scratch
location yourself (a directory you set is kept after the run, so
downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

Step by step, the same thing is (set `OPENBIOLOGY_SCRATCH` first so
every step shares one scratch directory; without it, each script uses
a `geriatric-label-insufficiency-scratch` folder in your system temp
directory):

```
export OPENBIOLOGY_SCRATCH=/path/with/room
python3 code/01_fetch_cohort.py        # openFDA pull -> $OPENBIOLOGY_SCRATCH/nme_cohort_labels.json
python3 code/02_analyze.py             # era/yearly rates, bounds, trend
python3 code/03_relevance.py           # relevance + area strata
python3 code/04_draw_holdout.py        # blinded holdout sheet (seed 202612295)
python3 code/05_score_holdout.py       # score vs frozen manual codes
python3 code/06_at_approval_fetch.py   # initial-label PDFs from Drugs@FDA
python3 code/07_at_approval_rescore.py # structural geriatric-section extraction
python3 code/08_make_figure.py         # figure from committed results tables
```

Prerequisite, checked by `reproduce.sh` before any install or
download: `pdftotext` (poppler) on PATH for steps 06–07 — it is a
system tool, not pip-installable (Debian/Ubuntu
`sudo apt install poppler-utils`, macOS `brew install poppler`);
if it is missing the script stops immediately with that message
instead of failing at step 06. Python side requires `requests` and
`matplotlib` (figure only); see `requirements.txt`. Raw pulls are not
redistributed (see `data/README.txt`). Snapshot-dependent: re-running
later will move the numbers as labels revise, and the holdout manual
codes correspond to the 2026-12-29 label text.

Packaging note: the scripts write regenerated tables to scratch
outside this package, so a re-run does not overwrite — and is not
byte-identical to — the committed `results/` snapshot. The
scratch → `results/` differences are
formatting-only, with no number changes: in
`results/per_drug_flags_2012_2025.csv` the flag cells are blanked on
the 81 rows with no geriatric section;
`results/table4_low_relevance_excluded.csv` lists the 24 broad
low-relevance exclusions plus the 8 additional strict-sensitivity
exclusions (32 rows); and in `results/table6_at_approval_rows.csv` the
blank at-approval fields are the 11 sampled labels whose initial-label
PDF could not be retrieved.

## AI-use disclosure

This analysis was produced with substantial AI assistance (Muse agents directed
by Tanmay Patil, December 29, 2026), including packaging this record and review
passes designed to kill the finding before it was kept — the relevance
restriction, fresh holdout, and at-approval check above are the result of those
passes, each with a pre-stated kill/gate criterion (`PRESTATE.md`). All numbers
are outputs of the committed scripts on the cited public data. This record is
Preliminary and has not been peer-reviewed; independent checking is welcomed and
should precede any citation or policy use. Responsibility for the work is Tanmay
Patil's.

Version history and verification logging are recorded in [`CHANGELOG.md`](CHANGELOG.md); the label remains Preliminary.

## How to cite

Preliminary, non-peer-reviewed research record. If you use these
results, cite the record, its status, and the commit you read, and
carry the qualifiers with the numbers (current-label text by approval
cohort, 2026-12-29 snapshot; insufficiency statement is not a safety
finding; holdout 141/150 = 94.0% is a point estimate, not >=90% with
95% confidence; era difference +4.6 pp, 95% CI −4.2 to +13.4, and
the at-approval difference CI both include no change):

> Patil T. Geriatric insufficiency statements in FDA labels show no
> detected improvement. (2021–2025 vs 2012–2019 difference +4.6 pp,
> 95% CI −4.2 to +13.4, including no change.)
> (`geriatric-label-insufficiency/`). Biology Research
> Records, GitHub repository. Preliminary research record
> (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil), December 29, 2026. Cite the commit you read and
> the date you accessed it. Source data: FDA Drugs@FDA approvals
> and Structured Product Labels via openFDA, snapshot
> December 29, 2026.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and the
derived per-drug flags, adjudications, and aggregate results authored
for this package: CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)).
Brand names, FDA application numbers, approval years/dates, and FDA
label URLs reproduced in the row-level tables are FDA/openFDA source
data, remain under their providers' terms, and are not relicensed
here.

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#in-plain-language)
