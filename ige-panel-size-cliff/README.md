# "Sensitized to at least one allergen" depends on how many allergens were tested: the age-6 IgE panel-size effect in NHANES 2005–2006

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim. Status does not transfer or inherit through citation, grouping, or linking.

**Plain summary:** In the U.S. National Health and Nutrition Examination
Survey (NHANES) 2005–2006, protocol assigned younger children antibody tests
(immunoglobulin E, IgE) for 9 allergens and older children for 19, so
"sensitized to at least one allergen" is easier to reach at older ages
for a purely mechanical reason. At ages 6–11 the larger panel labels
4.48 percentage points more children sensitized than the smaller panel
(45.31% vs 40.83%). Age comparisons that cross age 6 without using the
same panel for everyone overstate how much sensitization rises with age.

**Contents:** [In plain language](#in-plain-language) · [Claim](#claim) · [Headline results](#headline-results) · [Supporting checks](#supporting-checks) · [Figure data and supporting tables](#figure-data-and-supporting-tables) · [Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work) · [Reproduction](#reproduction) · [Files in this package](#files-in-this-package) · [AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

In NHANES 2005–2006, protocol assigned children aged 1–5 IgE tests
for 9 allergens and everyone aged 6 and older for 19, because more
blood could be drawn from older participants. Analytic samples with
IgE results are n=938 (ages 1–5) and n=924 (ages 6–11), of 1,410 and
1,145 sampled. The headline label
"sensitized to at least one allergen" therefore gets mechanically easier
to earn at age 6: there are ten more chances to cross the threshold.

Recomputing the same 9-allergen panel for everyone (≥1 non-missing
allergen rule; complete-panel sensitivity +4.49pp, SE 1.27, n=898),
sensitization at ages 6–11 is **40.83%**; with the as-tested
19-allergen panel it is **45.31%** — a **+4.48 percentage-point**
panel-size inflation (SE 1.21, n=924). Single-year harmonised point
estimates at the boundary are similar (age 5: 42.09%; age 6:
41.87%) but imprecise (difference −0.22pp, SE 5.32); this neither
establishes nor rules out a discontinuity. The claim rests on the
pooled 6–11 paired inflation. Harmonised sensitization still rises
from ages 1–5 to 6–11 (35.74% to 40.83%), so not all of the age
gradient is panel mechanics. The apparent age
gradient in the published headline (36.2% at ages 1–5 vs 44.6% at 6+)
mixes real age differences with this panel-size mechanics; the two age
groups were not measured with the same instrument.

![Preliminary line chart. Horizontal axis: age in years, 1 to 15. Vertical axis: percentage sensitized to at least one allergen, about 20 to 65 percent. A dashed vertical line between ages 5 and 6 marks where the tested panel grows from 9 to 19 allergens. The blue harmonised 9-allergen series and the orange as-tested series overlap at ages 1 to 5; from age 6 the orange series sits above the blue series at every age. Single-year harmonised point estimates are similar at ages 5 and 6 (42.09 and 41.87 percent) but imprecise; as-tested age 6 is 44.55 percent. Error bars are shown at each age; single-year values with standard errors are in Table 2. Pooled ages 6 to 11 inflation is plus 4.48 percentage points, standard error 1.21.](figures/fig1_panel_cliff.png)

*Figure 1 (Preliminary). Any-sensitization by single year of age, NHANES
2005–2006: harmonised 9-allergen panel vs as-tested panel (9 allergens
under age 6, 19 at age 6 and older). The dashed line marks the panel
change. Error bars are plotted at each age; the underlying estimates
and standard errors (SEs) are in Table 2 below and in
[`results/ige_panel_results.csv`](results/ige_panel_results.csv). The
error-bar definition is not stated in the source package and should be
confirmed before this record leaves Preliminary status.*

Sensitization is not allergic disease: a positive IgE test alone does not
mean a person has symptoms. This record is about comparability of the
label across ages, not about any individual's allergy status.

## Claim

In NHANES 2005–2006, "sensitized to ≥1 allergen" (specific IgE ≥0.35 kU/L,
the assay detection limit) is panel-size dependent: at ages 6–11 the
19-allergen panel labels 4.48pp more children sensitized than the
9-allergen panel used under age 6. Single-year boundary estimates
are too imprecise to establish or rule out a discontinuity; the
claim is the pooled paired inflation. Age comparisons of any-sensitization
that cross the age-6 boundary without harmonising the panel overstate
the age gradient.

## Headline results

Survey-weighted (WTMEC2YR), Taylor-linearised standard errors (SEs).
"pp" means percentage points; "n" is the number of participants. A dash
means not applicable: ages 1–5 were not tested on the extra 10
allergens, so no 19-allergen value exists for them. Full machine-readable
table: [panel results CSV](results/ige_panel_results.csv).

Table 1. Headline any-sensitization by age group and panel size.

| Group | n | Any of 9 (%) | Any of 19 (%) | Inflation (pp) |
|---|---|---|---|---|
| Ages 1–5 (9 tested) | 938 | 35.74 (SE 1.60) | — | — |
| Ages 6–11 | 924 | 40.83 (SE 1.86) | 45.31 (SE 2.43) | **+4.48 (SE 1.21)** |
| Ages 12–19 | 1,982 | 42.25 (SE 1.43) | 49.13 (SE 1.37) | +6.88 (SE 0.61) |
| Ages 6+ | 7,399 | 36.40 (SE 0.92) | 44.46 (SE 1.22) | +8.06 (SE 0.83) |

Single years around the boundary (harmonised 9): age 5 = 42.09%
(SE 4.70, n=165), age 6 = 41.87% (SE 5.06, n=151); as-tested age 6 =
44.55%. Single-year estimates are noisy; the pooled 6–11 inflation is
the headline.

## Supporting checks

- **Flip drivers at 6–11:** each figure is the share of the analytic
  sample (n=924) positive on that allergen and negative on all 9
  Group-1 allergens: rye grass 2.92pp, Bermuda grass 1.82pp, thistle
  1.22pp, oak 0.72pp, ragweed 0.47pp, birch 0.43pp;
  shrimp/mouse/rat/Aspergillus ≈ 0. Children positive on several
  added allergens are counted in each, so figures overlap and do not
  sum to the 4.48pp inflation. The largest marginal contributors are
  added pollens.
  [extra-allergen drivers CSV](results/ige_extra_drivers_6_11.csv); see also Table 3
- **Pre-stated criteria:** survive if 6–11 inflation ≥3pp with CI
  excluding 0 — met (+4.48pp, 95% CI ≈2.11–6.85). A harmonised
  jump ≥3pp at age 6 was a point-estimate kill with almost no power
  at single years (difference SE 5.32pp); it is not evidence of
  flatness.
- Levels vs Salo et al.: our ≥1-non-missing rule gives 35.74% (1–5)
  and 44.46% (6+); Salo's complete-panel denominator gives 36.23%
  (SE 1.49, n=856) and 44.63% (SE 1.16, n=7,268), matching their
  published 36.2% / 44.6%. Complete-panel 6–11 inflation is
  +4.49pp (SE 1.27, n=898) — inflation robust, levels shift ~1.3pp.

## Figure data and supporting tables

Table 2. Figure 1 data: any-sensitization (%) by single year of age.
At ages 1–5 the two columns are identical because only the 9-allergen
panel was tested. Single-year estimates are imprecise (SEs around
4–6pp); the pooled ages 6–11 inflation in Table 1 is the headline.

| Age (years) | n | Any of 9 (%) | As-tested panel (%) |
|---|---|---|---|
| 1 | 226 | 26.88 (SE 4.00) | 26.88 (SE 4.00) |
| 2 | 231 | 30.81 (SE 4.27) | 30.81 (SE 4.27) |
| 3 | 146 | 39.56 (SE 4.67) | 39.56 (SE 4.67) |
| 4 | 170 | 39.43 (SE 3.91) | 39.43 (SE 3.91) |
| 5 | 165 | 42.09 (SE 4.70) | 42.09 (SE 4.70) |
| 6 | 151 | 41.87 (SE 5.06) | 44.55 (SE 4.93) |
| 7 | 131 | 44.94 (SE 6.02) | 51.00 (SE 6.45) |
| 8 | 153 | 36.22 (SE 5.21) | 40.28 (SE 5.59) |
| 9 | 164 | 40.76 (SE 5.09) | 45.26 (SE 6.25) |
| 10 | 175 | 41.39 (SE 3.37) | 44.01 (SE 4.11) |
| 11 | 150 | 40.25 (SE 5.42) | 48.57 (SE 5.68) |
| 12 | 251 | 36.12 (SE 4.14) | 41.16 (SE 5.42) |
| 13 | 241 | 35.42 (SE 3.56) | 42.32 (SE 2.48) |
| 14 | 222 | 44.72 (SE 4.30) | 49.67 (SE 4.62) |
| 15 | 246 | 48.88 (SE 4.36) | 54.41 (SE 4.92) |

Table 3. Extra-allergen drivers at ages 6–11: percentage of the
analytic sample (n=924) positive only through that extra allergen
(negative on all 9 harmonised allergens), sorted largest first. These
overlap (a child can appear under more than one allergen), so they do
not sum to the 4.48pp total. Machine-readable version:
[extra-allergen drivers CSV](results/ige_extra_drivers_6_11.csv).

| Extra allergen | NHANES variable | Extra-only positives (% of analytic sample) | n |
|---|---|---|---|
| Rye grass | LBXIG5 | 2.92 (SE 0.89) | 924 |
| Bermuda grass | LBXIG2 | 1.82 (SE 0.62) | 924 |
| Thistle | LBXW11 | 1.22 (SE 0.48) | 924 |
| Oak | LBXIT7 | 0.72 (SE 0.32) | 924 |
| Ragweed | LBXIW1 | 0.47 (SE 0.17) | 924 |
| Birch | LBXIT3 | 0.43 (SE 0.23) | 924 |
| Shrimp | LBXF24 | 0.04 (SE 0.04) | 924 |
| Aspergillus | LBXIM3 | 0.00 (SE 0.00) | 924 |
| Mouse | LBXE72 | 0.00 (SE 0.00) | 924 |
| Rat | LBXE74 | 0.00 (SE 0.00) | 924 |

## Methods

NHANES 2005–2006 public files `AL_IGE_D` + `DEMO_D` from CDC.
Group 1 panel (ages 1+): D. farinae, D. pteronyssinus, cat, dog,
cockroach, Alternaria, peanut, egg, milk. Group 2 additions (ages 6+):
ragweed, rye grass, Bermuda grass, oak, birch, shrimp, Aspergillus,
thistle, mouse, rat. Positive = specific IgE ≥0.35 kU/L (the lower
limit of detection; below-limit fill values are 0.25 and count negative).
Any-of-k requires at least one non-missing allergen in the panel.
Weights WTMEC2YR; SEs Taylor-linearised over SDMVSTRA/SDMVPSU.
No raw participant data are redistributed; the analysis downloads
public files to scratch at reproduction time.

## Limitations

- One cycle only: CDC states specific-IgE collection at this breadth
  "was limited only to the NHANES 2005–2006 survey cycle, and did not
  continue in 2007" (prior specific-IgE was latex only), so there is
  no second NHANES cycle with this panel; external replication was
  not assessed.
- Single-year estimates near the boundary are imprecise (SE ≈ 5pp);
  the claim rests on the pooled paired within-child difference under the
  stated missing-data rule (complete-panel sensitivity +4.49pp), not
  on the noisy age-5-vs-6 contrast.
- Panel harmonisation answers "same instrument" comparability; the
  extra positives are measured positives at the 0.35 kU/L threshold;
  cross-reactivity and assay false positives are possible. The
  19-panel number is not "wrong" — it is not comparable to the 9-panel
  number across the age boundary.
- Sensitization ≠ clinical allergy; no symptom/outcome claim is made.
- Cross-reactivity among pollens means extra positives are correlated;
  this affects driver attribution, not the paired inflation total.

## Prior work

- Salo PM et al. Prevalence of allergic sensitization in the United
  States: NHANES 2005–2006. J Allergy Clin Immunol. 2014;134:350–359.
  [PubMed record for Salo et al. 2014](https://pubmed.ncbi.nlm.nih.gov/24522093/)
  — published 36.2% (1–5,
  9 allergens) vs 44.6% (6+, 19 allergens) with panel sizes stated in
  methods. That any-sensitization prevalence rises with panel size is
  established in the skin-prick literature. Searches on 2026-12-30
  found no harmonised 9-allergen series or panel-inflation estimate
  for NHANES 2005–2006, and Salo's supplement has not yet been
  checked (search-bounded; no priority claim).
- NHANES 2005–2006 Allergy Component codebook (panel design, blood
  volume rationale, LLOD 0.35 kU/L):
  [CDC NHANES 2005–2006 allergy (IgE) codebook, AL_IGE_D](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/AL_IGE_D.htm)

## Reproduction

```bash
bash reproduce.sh
```

One command, run from this package's folder. Requires Python 3.12
(see `requirements.txt`), `bash`, and internet access. It creates a
temporary virtual environment, installs the pinned dependencies,
downloads the public CDC files to a temporary scratch folder (no raw
participant data are stored in this package), regenerates
`results/ige_panel_results.csv` and
`results/ige_extra_drivers_6_11.csv` in place and asserts the 4.48pp
headline (prints `MATCH` / `REPRODUCE_STATUS=FULL` for the tables;
the figure is a static preliminary rendering, not regenerated).
Note: `figures/fig1_panel_cliff.png` is **not** regenerated by this
command; its data are regenerated (Table 2 / the panel results CSV),
but the image itself is a static file in this package.

## Files in this package

- `README.md` — this record (Preliminary).
- `CHANGELOG.md` — version history and status.
- `analysis/analysis.py` — analysis code (downloads public CDC files).
- `reproduce.sh` — one-command reproduction (see above).
- `requirements.txt` — pinned Python dependencies.
- `results/ige_panel_results.csv` — Table 1 and Table 2 values.
- `results/ige_extra_drivers_6_11.csv` — Table 3 values.
- `figures/fig1_panel_cliff.png` — Figure 1 (static; see Reproduction).
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — license texts (see License).

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): candidate generation, prior-art search, analysis code,
and drafting were AI-assisted; responsibility for the work is
Tanmay Patil's. Independent fresh-download rerun and claims audit were recorded
2026-12-30 before publication (driver denominator and boundary
wording corrected); single-cycle and supplement gates remain open,
so it stays Preliminary.

## How to cite

Patil T. "Sensitized to at least one allergen" depends on how many
allergens were tested: the age-6 IgE panel-size effect in NHANES
2005–2006. Biology Research Records, Preliminary record, 2026-12-30.
[Biology Research Records repository on GitHub](https://github.com/TanmayPatil-1/biology-research-records) — cite the
version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT ([MIT license text](LICENSE-MIT)). Notes, figures, and
aggregate results: CC BY 4.0 ([CC BY 4.0 notice](LICENSE-CC-BY-4.0);
[full legal text at creativecommons.org](https://creativecommons.org/licenses/by/4.0/legalcode)).
NHANES data are public CDC data, downloaded at reproduction time and
not redistributed here.
