# Uptake search log — masking label versus who-masked (Preliminary)

Status: Preliminary, December 30, 2026. Produced with substantial
AI assistance directed by Tanmay Patil; a human second coder for
the description check is still owed (see ../README.md).
Qualifiers, inseparable from every number below: the registry
label has legitimate count-of-roles semantics (not sponsor
error); materiality figures are registry-rate projections, not
recounts of any paper's trial list and not receipts of a wrong
participant count; no paper below explicitly claims a
participant-blinded percentage in text.

1. ClinicalTrials.gov masking single double triple quadruple characteristics cohort analysis blinding
2. "ClinicalTrials.gov" "double-blind" proportion registered trials masking systematic review
3. whoMasked ClinicalTrials.gov masking who masked analysis
4. AACT database masking design_masking single double trials characteristics study
5. meta-analysis subgroup double-blind trials identified ClinicalTrials.gov masking registry
6. "masking" "ClinicalTrials.gov" cohort "double blind" participants blinded percent trials characteristics
7. risk of bias blinding ClinicalTrials.gov registry masking field automated assessment machine learning
8. "single blind" "double blind" ClinicalTrials.gov landscape analysis trials percent
9. Zwierzyna ClinicalTrials.gov characteristics masking double blind 119840 registry comparison IRCT
10. "double-masked" ClinicalTrials.gov AACT percent trials sponsor JAMA Network Open masking definition
11. digital health studies ClinicalTrials.gov single-blinded 417 double-blinded 107 masking extracted methods
12. pediatric mental health trials ClinicalTrials.gov double blinding decline 26.2 18.0 masking
13. COVID-19 RCTs ClinicalTrials.gov masking single blind double blind 122 registration changes
14. "ClinicalTrials.gov" trials "quadruple blind" percent masking characteristics registry-based analysis
15. "double blind" filter ClinicalTrials.gov search included trials systematic review masking
16. mental health clinical research ClinicalTrials.gov blinding double safeguards bias decreased masking generated
17. patient-reported outcome trials ClinicalTrials.gov blinding single double quadruple 3889
18. neurology psychiatry drug trials ClinicalTrials.gov masking open label 38% 18609 rigor
19. AACT designs masking design_maskings table who masked schema ClinicalTrials.gov
20. "outcome assessor" blinded single blind ClinicalTrials.gov trials percent assessor masked cohort
21. "update on the clinical trial landscape" 2000 2020 masking double blind percent AACT
22. orphan drug trials EMA masking single-blind double-blind ClinicalTrials.gov methodological features
(22 queries total; one browser.open of PMC table failed, not retried per instruction — table values taken from search snippets, cross-checked across two queries.)

## Tier A receipts (label-only + blind relabel + interpretive claim; no whoMasked)
A1. Wortzel et al., Trends in US pediatric mental health clinical trials, PLoS One 2021;16:e0248898 (n=1,019).
 Methods quote: "Blinding (categories included 'None', 'Single', and 'Double'). The category 'Blinding' was generated from the category Masking in ClinicalTrials.gov."
 Claim: "Trials using double blinding declined (26.2% to 18.0%)" (abstract/results).
 URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC8016324/
A2. Wortzel et al., Trends in mental health clinical research, PLoS One 2020;15:e0233996.
 Same methods quote as A1. Claim: "The proportion of trials with safeguards against bias, including blinding and oversight by data monitoring committees (DMCs), decreased."
 URL (PDF): https://rcastoragev2.blob.core.windows.net/b9341d4e87f2fd105872931e3c5ffbef/PMC7274444.pdf
 Note A1/A2 same group/methods — count as ONE independent receipt family conservatively.
A3. Characteristics of Digital Health Studies Registered in ClinicalTrials.gov, JAMA Internal Medicine 2019 (PMC6547144), n=1,561 interventional with masking.
 Methods: "Variables were exported as structured fields when downloaded from ClinicalTrials.gov."
 Results: "107 (6.9%) were double-blinded and 417 (26.7%) single-blinded"; table Masking: Double-blind 107, Single-blind 417, Open-label 1,031.
 Mitigation: single-blind footnote lists patient/PI/assessor (who-aware footnote, counts still label-only).
 URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC6547144/
A4. Lotfi et al., Med J Islam Repub Iran 2020;34:116, reusing Zwierzyna CT.gov N=119,840.
 Table: Blinding — Open label 64,222 (53.6%), Single blind 6,383 (5.3%), Double blind 45,094 (37.6%), Triple blind 0, Masking missing 4,141.
 Claim: CT.gov trials "more likely to be randomized, double-blind and get published".
 URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7722953/ (table: https://pmc.ncbi.nlm.nih.gov/articles/PMC7722953/table/T1/)
A5. Sponsor trends checked and NOT counted: masking binary (open/masked); sponsor percentages are composite multisite+randomized+masked, not DOUBLE-label share.
 URL: https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2769830

## Tier B (label-only tables, no verified interpretive participant claim — context, not receipts)
- COVID-19 RCTs n=122: Single/Double/Triple/Quadruple blind table. https://pmc.ncbi.nlm.nih.gov/articles/PMC12215962/table/Tab1/
- MS silent modifications n=112: masking table single 7/double 20/triple 10/quadruple 17. http://pmc.ncbi.nlm.nih.gov/articles/PMC12214315/table/table2-17562864251335247/
- Nasopharyngeal carcinoma n=448: Masking Single/Double/Triple/Quadruple (label names kept). https://pmc.ncbi.nlm.nih.gov/articles/PMC10296046/
- Landscape 2000-2020 (274,043): "single or double+ masked (blinded)" >40% — binary masked is true regardless of who; not material. https://link.springer.com/article/10.1186/s13063-022-06569-2
- Neurology/psychiatry 18,609: 38% open label, masking harmonized; no single/double split in abstract. http://link.springer.com/article/10.1186/s13063-026-09909-8
- CTTI oncology poster: Double blind 9% vs 40%. https://ctti-clinicaltrials.org/wp-content/uploads/2021/06/CTTI_Poster_SOCT_Oncology.pdf
- EMA orphan-drug table: registry source not verified as CT.gov — excluded.

## Counter-evidence (whoMasked-aware; counts against harm/novelty)
- Penic et al. BMJ Open 2020: CT.gov masking field tabulated WITH who (e.g. Single (outcomes assessor) 8, Double (investigator, outcomes assessor) 1 of 157).
- Lung-cancer-vaccine landscape: masking table with who in parentheses (Single (investigator), Double (participant, investigator)...). https://jtd.amegroups.org/article/view/128767/html
- Orthodontics 2014: single/double blind % plus "Outcome assessors were blinded in only 6 studies."
- Viergever & Ghersi Trials 2012; Devereaux 2001; Haahr 2006; Lang 2020 (conceded prior art).

## Materiality (registry-rate projections, NOT recounts of their cohorts)
- SINGLE participant-masked 38.6% registry-wide => A3 single-blinded 417 projects to ~161 participant-masked; label reading overstates by ~256 = 16.4pp of its 1,561 denominator.
- Projections for Lotfi/Wortzel withdrawn (cohort composition / folded triple-quadruple); see README.
- A1 mental-health mix is behavioral-heavy; DOUBLE explicit-no-participant is 43.0% in BEHAVIORAL vs 3.8% DRUG, so participant-double share is plausibly far below the 26.2%->18.0% label trend (illustrative 0.57x: ~14.9%->10.3%). Trend direction may survive; level does not.
- No Tier A paper explicitly claims "participants blinded in X%" — harm is relabel-imported conventional meaning (single=participant, double=participant+investigator per guides/glossaries), not a proven wrong participant count in text. This caps the uptake credit.
