# BMI-40 cutoffs for knee replacement — what happened to patients turned away? (Preliminary audit)

**Status: Preliminary** — research record / working analysis, December 30, 2026.
**Not peer reviewed. Not clinical guidance. Not a novel discovery** — this is an
audit/synthesis of already-published studies, and every component is owned by its
original authors. Produced with substantial AI assistance (see
[AI-use disclosure](#ai-use-disclosure)).

**Claim (audit framing only, not a novel discovery):** BMI-40 cutoff gates for total knee arthroplasty are documented in surgeon surveys and payer policies, including sources fielded after the 2023 ACR/AAHKS guideline conditionally recommended against delaying arthroplasty to reach a BMI target and stated there should be no inflexible weight/BMI requirement. In the one denominated TKA turned-away cohort with complete 2-year pathways (Wilson 2022, pre-guideline), 136/256 (53.1% of complete follow-up; 47.2% of 288 enrolled) neither underwent TKA nor became eligible within 2 years, while 64/256 (25.0%) received TKA above BMI 40 anyway (variable enforcement).

Springer 2019 (hip+knee pooled, median BMI 46.9, follow-up ≥2 years) corroborates low conversion to surgery after withholding (58/289, 20.1% operated) but does not measure reached-sub-40 among the non-operated and is not pooled with Wilson into a single 'neither' rate.

Ownership: Wilson et al. own the turned-away TKA pathways; Springer et al. own the withheld-TJA pathways; Giori/Harris own the modeled trade-off; AAHKS surveys/census own gate prevalence; ACR/AAHKS own the guideline anchor. This record's contribution is synthesis and audit framing only; the synthesis cap (20/30) binds and this is not a novel discovery.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Figure 1](#figure-1) ·
[What this does not show](#what-this-does-not-show-read-before-quoting) ·
[The other side: surgical risk is real](#the-other-side-surgical-risk-is-real) ·
[Methods in brief](#methods-in-brief) · [Reproduce](#reproduce) ·
[How to cite](#how-to-cite) · [Data provenance](#data-provenance) ·
[AI-use disclosure](#ai-use-disclosure) · [References](#references) ·
[License](#license)

## Plain-language summary

Some hospitals, surgeons, and insurers will not offer a knee replacement
(total knee arthroplasty, or TKA) to a patient whose body mass index (BMI) is
40 or higher, until the patient loses weight. BMI is weight in kilograms divided
by height in metres squared; 40 is in the range labelled severe obesity.

In 2023, two specialist societies (the American College of Rheumatology and the
American Association of Hip and Knee Surgeons, ACR/AAHKS) said the opposite:
obesity alone should not delay joint replacement, and there should be **no
inflexible BMI target** a patient must reach first. That advice was
*conditional* and based on *very-low-certainty* evidence, and the same guideline
strongly encourages weight loss. Older guidance pointed the other way, which is
part of why cutoffs persist.

This record asks a simple follow-up question: **when patients are actually
turned away under a BMI-40 cutoff, what happens to them?** In the clearest
published cohort (Wilson et al. 2022, one centre, 256 patients followed for
2 years), just over half — **136 of 256 (53.1%) — had neither received a knee
replacement nor become eligible (BMI below 40) within 2 years**. Only 49 of 256
(19.1%) reached BMI below 40 at all in that window, without a structured
weight-loss programme. At the same time, the cutoff was not applied
inflexibly: 64 of 256 (25.0%) received a knee replacement at BMI above 40
anyway. A second cohort (Springer et al. 2019, hip and knee patients combined, pre-guideline) corroborates low conversion to surgery after withholding, but is not pooled with Wilson (see Claim).

Surveys and insurance-policy reviews show BMI cutoffs are still common in
surgeon practice and payer policy — but those percentages count *survey
respondents and policy documents*, not patients, so they cannot say what share
of people are turned away.

**Words used below:** *cutoff / gate* = a BMI threshold used to delay or deny
surgery; *eligible* = BMI below 40 under that centre's rule; *turned away* =
denied or deferred because of the cutoff; *modelled* = estimated by a
calculation, not directly observed.

## Key numbers

Every number below carries its qualifier in the same row. Please do not quote
a number without its qualifier. The same table is available as a spreadsheet:
[`data/key-numbers.csv`](data/key-numbers.csv).

### What happened to turned-away patients (counts of patients)

| Result | Number | Qualifier — part of the result |
|---|---|---|
| Neither knee replacement nor eligible within 2 years (Wilson) | 136 of 256 (53.1%) | 2-year window; single centre; 256 of 288 enrolled had complete follow-up; **not permanent denial** |
| Knee replacement at BMI above 40 despite the cutoff (Wilson) | 64 of 256 (25.0%) | Variable enforcement — the gate leaked; neither gate success nor denial |
| Became eligible (BMI <40), no knee replacement (Wilson) | 37 of 256 (14.5%; published as 14.4%) | Single centre; 2-year window |
| Knee replacement at BMI below 40 (Wilson) | 12 of 256 (4.7%) | Single centre; 2-year window; no structured weight-loss programme |
| Surgery at an outside hospital (Wilson) | 7 of 256 (2.7%) | Single centre; 2-year window |
| Reached BMI below 40 in total (Wilson) | 49 of 256 (19.1%) | Pre-GLP-1-era cohort; absent weight-loss protocols; 2 years |
| Had hip or knee replacement by ≥2 years (Springer) | 58 of 289 (20.1%) | Hip and knee pooled — not a knee-only rate; median BMI 46.9 |
| Operated at BMI below 40 (Springer) | 23/58 operated patients (39.7% of operated; 8.0% of cohort) | Hip and knee pooled; most operated patients were still above 40; met-threshold vs operated-below-threshold are distinct — only operated-below is claimed here |
| Refused or lost to follow-up (Springer) | 82 of 289 (28.4%) | Hip and knee pooled; high loss limits inference |

### How common cutoffs are (counts of respondents / documents — not patients)

| Result | Number | Qualifier — part of the result |
|---|---|---|
| Surgeons reporting a cutoff at BMI 40 (AAHKS 2021 survey, pre-2023-guideline) | 49.9% of respondents | Respondent-weighted only; **not** a share of patients denied (cutoff 45: 24.5%; 50: 8.3%) |
| Surgeons reporting knee cutoff below 40 (AAHKS survey fielded 2024, post-2023-guideline; JAAOS Glob 2026 citation) | 222 of 533 (41.7%) | Respondent-weighted only; 130 of 533 (24.4%) reported no strict cutoff |
| California surgeons using cutoffs (fielded 2023, published 2025, PMID 39891295) | 75% of respondents; mean knee cutoff 41 | Respondent-weighted only; not a share of patients |
| Insurance policies with BMI exclusion criteria (AAHKS 2024 census, post-2023-guideline) | 10 of 13 policies (9 large commercial payers) | Policy-count only, unweighted by enrolment; **never** quote as a share of patients denied |

### Modelled trade-off (calculation, not observed patients)

| Result | Number | Qualifier — part of the result |
|---|---|---|
| Complication-free procedures that a BMI ≥40 rule would have denied, per major complication avoided (Giori/Harris, VA data, n=27,671) | 1,148 vs 83 (about 14 to 1; PPV 6.74% as published) | **Modelled**, not observed denials; do not quote as real patients turned away |

## Figure 1

![Preliminary horizontal bar chart: What happened within 2 years to patients turned away under one centre's BMI-40 knee-replacement cutoff (Wilson et al. 2022). Of 256 patients with complete 2-year follow-up (of 288 enrolled): 136 of 256 (53.1%) had neither knee replacement nor became eligible at 2 years; 64 of 256 (25.0%) had knee replacement at BMI above 40 despite the cutoff; 37 of 256 (14.5%, published as 14.4%) became eligible with BMI below 40 but had no knee replacement; 12 of 256 (4.7%) had knee replacement at BMI below 40; 7 of 256 (2.7%) had surgery at an outside hospital. Single centre, 2-year window only — not permanent denial. Aggregates transcribed from the published paper; no patient-level data. This record is not peer reviewed.](figures/figure1_wilson_pathways.png)

*Figure 1. Pathways within 2 years for patients denied/deferred under one
centre's BMI-40 cutoff (Wilson et al. 2022; 256 of 288 with complete
follow-up). The five bars sum to all 256 patients. Single centre, 2-year
window — 53.1% is not permanent denial, and 25.0% receiving surgery above
BMI 40 shows enforcement varied. Plain-text alt text and long description:
[`figures/figure1_alt-text.txt`](figures/figure1_alt-text.txt). Data:
[`data/key-numbers.csv`](data/key-numbers.csv).*

## What this does not show (read before quoting)

- **53.1% is not permanent denial.** It is "neither surgery nor eligible
  within 2 years," at one centre. Some patients may have had surgery later.
- **The 25.0% operated above BMI 40** is neither proof the gate works nor
  proof of denial; it shows enforcement was variable.
- **Survey and policy percentages are not patient rates.** 49.9%, 41.7%, 75%,
  and 10-of-13 count respondents or documents, with no weighting by how many
  patients each surgeon or policy covers.
- **1,148 vs 83 is a model**, not 1,148 real people turned away.
- **Outcomes while waiting were not measured** in either turned-away cohort:
  no pain, function, opioid, or mortality results for the group that waited.
  Harm from waiting is plausible (continued end-stage arthritis) but
  unquantified in these cohorts.
- **Race/sex/income differences are modelled eligibility, not observed
  denial.** National-data modelling finds BMI cutoffs would disproportionately
  exclude Black and female patients, and NHANES modelling gives lower
  eligibility odds for Black vs White patients (OR 0.62 at BMI <35), women vs
  men (OR 0.61), and lower-income groups (ORs 0.66–0.81). Neither turned-away
  cohort reports a race/sex/income breakdown, so no such split is claimed here.
- **Never quote:** 19.1% reached-sub-40 without its 2-year, no-weight-loss-protocol, pre-GLP-1 qualifiers; any Wilson three-fraction subset as a complete partition; Springer percentages as TKA-only rates; the derived 82.7% survey sum (49.9+24.5+8.3) as a cutoff-prevalence headline; NHANES BMI<35 eligibility ORs as BMI-40 TKA-gate disparities; BMI≥40 and BMI>40 as interchangeable (exactly-40 is unclassified in Wilson).
- **Era-bound weight-loss numbers.** 19.1% (Wilson) and ~8% (Springer) reaching
  BMI below 40 come from pre-GLP-1-era cohorts without structured programmes.
  Achievability may improve in the GLP-1 era; these historical rates are
  era-stamped and not assertable for current practice. No GLP-1-era
  turned-away cohort is claimed here.

## The other side: surgical risk is real

A cutoff is a crude proxy, not an evidence-free invention. In meta-analyses,
morbid obesity vs non-obese patients carried higher revision risk (all-cause
revision RR 1.93; septic revision RR 3.69) and, in a 3.1-million-TKA
meta-analysis, deep infection OR 1.98, superficial infection OR 2.44, and
readmission OR 1.33. The 2023 ACR/AAHKS recommendation against
inflexible targets is conditional, on very-low-certainty evidence, and strongly
encourages weight loss; older AAHKS (2013: delay/reduce weight at BMI ≥40) and
AAOS toolkit ("<40 accepted threshold") language supports the gate. This record
audits the tension between those positions and the turned-away pathways; it
does not settle where any individual patient's threshold should sit.

The 2023 recommendation is conditional on very-low-certainty evidence, applies to moderate-to-severe OA/osteonecrosis patients who have failed nonoperative therapy and are shared-decision candidates, strongly encourages weight loss, and prohibits inflexible targets — it does not prohibit every cutoff, exception pathway, or shared-decision delay. AAHKS 2013 (delay above BMI 40) and AAOS toolkit ('<40 accepted threshold') language means the gate has older-guideline lineage; discordance is between guidelines, not proof of rogue practice.

Relative risks above are not absolute rates; the gradient is dose-ordered and steepens above BMI 50. No pain, function, mortality, or opioid outcome was measured for patients who neither reached sub-40 nor received surgery in Wilson or Springer — waiting harm is inferred, not measured, in this record.

## Methods in brief

Synthesis/audit only — no new patients, no new data collection. Aggregate
counts were transcribed from published abstracts/tables of the two denominated
turned-away cohorts (Wilson 2022; Springer 2019), surgeon surveys, a
payer-policy census, the 2023 ACR/AAHKS guideline summary, and the falsification
sources above. Percentages were recomputed from the transcribed counts
(`reproduce.py`); where a recomputed value differs from the published rounding
(37/256 = 14.5% vs 14.4% published), both are shown. No patient-level or raw
participant data are included anywhere in this package.

## Reproduce

Requires Python 3 (standard library only) for the numbers; `matplotlib` only
to redraw the figure.

```bash
python3 reproduce.py            # recomputes every percentage from transcribed aggregates
python3 code/make_figure.py     # optional: redraws figures/figure1_wilson_pathways.png
```

Expected: Wilson partitions sum to 256 (12+64+7+37+136); 53.1% neither,
25.0% operated above 40, 19.1% reached sub-40; Springer 20.1% operated,
8.0% of cohort operated below 40; modelled ratio 1148/83 ≈ 13.8:1 (≈14:1 as
published, PPV ≈6.7% vs 6.74% published — rounding).

## How to cite

Cite the original studies for every number (see References). If citing this
record itself, cite it as a preliminary, not-peer-reviewed audit/synthesis and
carry the qualifier attached to any number you quote.

## Data provenance

All inputs are published aggregate counts (abstracts/tables/guideline summary);
sources are listed in References with PubMed/PMC links. No raw participant
data were accessed, generated, or redistributed. Third-party publications remain
under their own terms and are not relicensed here.

## AI-use disclosure

This record was produced with substantial AI assistance: Muse agents directed
by Tanmay Patil searched and synthesised the published literature, transcribed
aggregate counts, recomputed percentages, and drafted this text and figure.
AI systems can make transcription and interpretation errors; every number
should be checked against its cited source before reliance. This record is
**not peer reviewed** and is not clinical guidance.

## References

- Wilson et al., *J Knee Surg* 2022. PMID 33607678. https://pubmed.ncbi.nlm.nih.gov/33607678
- Springer et al., *Bone Joint J* 2019. PMID 31256642. https://pubmed.ncbi.nlm.nih.gov/31256642/
- 2023 ACR/AAHKS guideline summary. https://assets.contentstack.io/v3/assets/bltee37abb6b278ab2c/blt7e2dab19eaec9de2/total-joint-arthroplasty-guideline-summary-2023.pdf
- Giori & Harris, *JBJS* 2018 (VA modelled trade-off). PMID 29613922. https://pubmed.ncbi.nlm.nih.gov/29613922
- AAHKS surgeon survey 2021. PMID 33865649. https://pubmed.ncbi.nlm.nih.gov/33865649/
- California surgeons survey fielded 2023, published 2025. PMID 39891295. https://pubmed.ncbi.nlm.nih.gov/39891295/
- AAHKS survey fielded 2024 (JAAOS Glob 2026). https://pmc.ncbi.nlm.nih.gov/articles/PMC12915733/
- AAHKS 2024 payer-policy census letter. https://www.aahks.org/wp-content/uploads/2024/11/AAHKS-2024-MA-UM-Information-Collection-Request-Comment-Letter.pdf
- Modelled eligibility by race/sex: PMID 35182664. https://pubmed.ncbi.nlm.nih.gov/35182664/ ; NHANES eligibility: https://pmc.ncbi.nlm.nih.gov/articles/PMC6259890/
- Revision meta-analysis. PMID 31365448. https://pubmed.ncbi.nlm.nih.gov/31365448/

## License

Code (`reproduce.py`, `code/`) is licensed under the MIT License
([`LICENSE-MIT`](LICENSE-MIT)). Written notes, figure, and derived aggregate
results (`data/key-numbers.csv`) are licensed under CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Third-party source publications are
not covered and remain under their own terms.
