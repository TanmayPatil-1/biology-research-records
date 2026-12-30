# Spanish-ACASI nonspecific sexual-identity answers rose 6.19% (pooled 2009–14) to 30.39% (2015–16) after NHANES changed the question wording, while English-ACASI stayed flat (1.62% to 2.14%) — age 18–59, Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim: the qualitative Spanish-comprehension problem was documented in cognitive testing (Miller & Ryan 2011, before 2015; Michaels et al. 2017 and NORC 2016, after adoption — see Prior work). Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) · [Claim](#claim) · [Headline results](#headline-results) · [Supporting checks](#supporting-checks) · [Methods](#methods) · [Limitations](#limitations) · [Prior work](#prior-work) · [Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES is a large US health survey. From 2009 to 2014 it asked adults aged 18–59 about sexual identity with one set of answer choices, including "heterosexual or straight (attracted to …)" in English (the pre-2015 Spanish version never contained "straight": "Heterosexual (le atraen…)"). In 2015–16 it switched to a harmonised wording — English "straight, that is, not gay"; the documented harmonised Spanish is "Heterosexual, o sea, no gay" (NHIS-documented; the exact NHANES Spanish screen text is not publicly retrievable) — dropped the attraction gloss, flipped category order, and replaced "not sure" with "I don't know the answer". Several things changed at once, so no single element can be identified as the cause. Among respondents who took this part of the survey in Spanish (ACASI is the private audio computer interview), the share giving a "nonspecific" answer — something else, not sure / I don't know the answer, refused, or don't know — jumped from 6.19% (pooled 2009–14) to 30.39% in 2015–16. Among English-ACASI respondents it barely moved, 1.62% to 2.14%. The Spanish-language nonspecific respondents in 2015–16 look like straight respondents on a separate behaviour question (0.81% ever had a same-sex partner, vs 0.67% for Spanish-ACASI straight respondents), so the pattern is consistent with most of the incremental Spanish nonspecific answers coming from would-be-straight respondents who could not map onto the revised wording; a real identity change is not a credible main explanation. Behaviour is not identity and no individual is reclassified here. It also means analyses that pool NHANES across 2015 and drop nonspecific answers silently drop about 30% of Spanish-ACASI respondents from 2015 onward — mostly straight, foreign-born, lower-education respondents.

![Preliminary figure, NHANES age 18–59. Panel A: nonspecific sexual-identity answers as a percentage of identity respondents, pooled 2009–14 vs 2015–16. English ACASI: 1.62% (SE 0.17, n=9,401) to 2.14% (SE 0.42, n=2,904). Spanish ACASI: 6.19% (SE 0.99, n=1,255) to 30.39% (SE 3.11, n=441). Panel B: ever had a same-sex partner in 2015–16, within identity group. English nonspecific 23.40% (SE 5.12, n=87), English straight 5.69% (SE 0.75, n=2,638), Spanish nonspecific 0.81% (1 event in n=136; Taylor SE degenerate, not quoted), Spanish straight 0.67% (SE 0.44, n=293). Whiskers are standard errors. Status: Preliminary, not peer-reviewed.](figures/fig1_sexual-identity-spanish-break.png)

*Figure 1 (Preliminary, not peer-reviewed).* Nonspecific = something else + not sure / "I don't know the answer" + refused + don't know, as a share of identity respondents aged 18–59. Survey-weighted, Taylor-linearised SEs. All values are also in the tables below and in `results/sexual-identity-spanish-break_results.csv`; the figure is never the only source of a number.

A nonspecific answer here is a survey response category, not a diagnosis, not a sexual identity, and not evidence about any individual's orientation.

## Claim

Among NHANES identity respondents aged 18–59 (examined, MEC weights), the survey-weighted nonspecific share for Spanish-ACASI respondents rose from 6.19% (SE 0.99, n=1,255) pooled over 2009–14 to 30.39% (SE 3.11, n=441) in 2015–16, a change of +24.20 percentage points (pp; SE 3.26), driven by "I don't know the answer" (the successor to "not sure") rising 2.26% (SE 0.51) to 24.68% (SE 3.00), while the Spanish-ACASI straight share fell 92.07% (SE 1.01) to 67.67% (SE 2.78) and the lesbian/gay/bisexual (LGB) share was flat (1.74%, SE 0.38, to 1.93%, SE 0.75). English-ACASI nonspecific was flat: 1.62% (SE 0.17, n=9,401) to 2.14% (SE 0.42, n=2,904), +0.51 pp (SE 0.46). The Spanish-vs-English difference-in-differences is +23.69 pp (SE 3.29). Spanish-ACASI respondents were 7.30% of 2015–16 identity respondents (weighted; Spanish-ACASI is interview language, not Hispanic ethnicity), so approximate accounting — 7.3% × +24.20 pp ≈ +1.77 pp — attributes roughly three quarters (~75%, approximate; 67–80% at pre-period share) of the +2.35 pp (SE 0.64) national nonspecific increase (2.02% pooled 2009–14 to 4.38%, SE 0.62, in 2015–16) to this group. In a census of 8 codable papers pooling NHANES across the 2015 break and using sexual identity, 2/8 substantively acknowledge the wording change (3/8 with any mention) and 0/8 handle interview language (see Methods for the census frame; this is a small codable sample, not a systematic review or a field-wide rate). The Spanish share rose about fivefold (30.39/6.19 = 4.9×, pooled baseline named).

This is an instrument/measurement claim about a response category. It is not a claim that Spanish speakers' identities changed, and association with the 2015 wording change is supported by the timing, language specificity, category decomposition, and behaviour checks below — not by randomisation.

## Headline results

Survey-weighted (WTMEC2YR; pooled 2009–14 weights divided by 3), Taylor-linearised SEs over cycle-unique SDMVSTRA strata and SDMVPSU. Denominator for every share below: identity respondents aged 18–59 in the named group (respondents include refused/don't-know codes; people with no identity response are excluded — response rates are in Supporting checks). Full table: [`results/sexual-identity-spanish-break_results.csv`](results/sexual-identity-spanish-break_results.csv).

| Group (identity respondents 18–59) | n pooled 2009–14 | n 2015–16 | Nonspecific pooled 2009–14 (%) | Nonspecific 2015–16 (%) | Change (pp) |
|---|---|---|---|---|---|
| Spanish ACASI | 1,255 | 441 | 6.19 (SE 0.99) | 30.39 (SE 3.11) | **+24.20 (SE 3.26)** |
| English ACASI | 9,401 | 2,904 | 1.62 (SE 0.17) | 2.14 (SE 0.42) | +0.51 (SE 0.46) |
| Asian-language ACASI (AIALANGA=3, Chinese/Korean/Vietnamese; 2011+ only, so pooled n is 2011–14) | 103 | 75 | 22.46 (SE 3.13) | 20.85 (SE 3.07) | −1.61 (SE 4.38) |
| All respondents | 10,759 | 3,420 | 2.02 (SE 0.18) | 4.38 (SE 0.62) | +2.35 (SE 0.64) |

Spanish-ACASI category decomposition (same denominator, n=1,255 pooled / 441 in 2015–16):

| Category | Pooled 2009–14 (%) | 2015–16 (%) | Change (pp) |
|---|---|---|---|
| Straight | 92.07 (SE 1.01) | 67.67 (SE 2.78) | −24.39 (SE 2.96) |
| Lesbian/gay/bisexual | 1.74 (SE 0.38) | 1.93 (SE 0.75) | +0.20 (SE 0.85) |
| Something else | 1.04 (SE 0.25) | 2.31 (SE 0.73) | +1.27 (SE 0.77) |
| Uncertain ("not sure" → "I don't know the answer") | 2.26 (SE 0.51) | 24.68 (SE 3.00) | +22.43 (SE 3.04) |
| Nonspecific (something else + uncertain + refused + don't know) | 6.19 (SE 0.99) | 30.39 (SE 3.11) | +24.20 (SE 3.26) |

Spanish-ACASI nonspecific by cycle was 8.07% (SE 1.71, n=593) in 2009–10, 5.10% (SE 2.01, n=317) in 2011–12, and 5.22% (SE 1.17, n=345) in 2013–14, then 30.39% in 2015–16 — no pre-trend step. Both sexes jumped (men 5.33%, SE 1.07, n=643, to 28.36%, SE 3.32, n=209; women 7.22%, SE 1.20, n=612, to 32.84%, SE 4.02, n=232).

Behaviour check, 2015–16 (ever had a same-sex partner, SXQ809/SXQ709, among those answering that item):

| Group | n | Ever same-sex partner (%) |
|---|---|---|
| Spanish ACASI, nonspecific identity | 136 (1 event) | 0.81 (SE degenerate — see note) |
| Spanish ACASI, straight identity | 293 | 0.67 (SE 0.44) |
| English ACASI, nonspecific identity | 87 | 23.40 (SE 5.12) |
| English ACASI, straight identity | 2,638 | 5.69 (SE 0.75) |

The new Spanish-ACASI nonspecific group behaves like Spanish-ACASI straight respondents (1/136 events vs English nonspecific 15/87); English-ACASI nonspecific respondents are a genuinely mixed group. This is decisive against the new group being LGB-like, not a precise equality with straight respondents: the subset-Taylor SE (0.06) is degenerate for 1 event (full-design domain SE ≈0.74) and is not quoted as a level.

## Supporting checks

- **Pre-stated kill criteria** (fixed before the language decomposition and uptake coding, from the earlier generic wording-break finding): the instrument account survives if the jump concentrates in the uncertain category rather than refused/don't-know/something-else, and/or in comprehension-exposed groups (interview language, nativity, education) with English/US-born/non-Hispanic-White near-flat; a real-change account requires a broad-based jump, largest in young respondents, with behaviour moving comparably. The uptake claim would be demoted if ≥90% of codable pooling papers acknowledged the wording change. Outcome: instrument account survives on every prong; uptake substantive acknowledgment was 2/8 (3/8 any mention), far from the demote gate.
- **Category decomposition (all respondents):** uncertain 1.07% → 3.03% (+1.97 pp, SE 0.49) is 84% of the national nonspecific jump; something else +0.51 pp (SE 0.21); refused −0.13 pp and don't-know −0.00 pp (placebo categories flat); straight −3.72 pp (SE 1.05).
- **Placebo breaks:** national nonspecific changed −0.29 pp (SE 0.42) from 2009–10 to 2011–12 and +0.20 pp (SE 0.41) from 2011–12 to 2013–14 — no steps before the wording change. A placebo item (SXD021 ever-had-sex don't-know/refused) was flat: 0.06% / 0.03% / 0.08% / 0.03% across the four cycles.
- **Corroborating gradients** (nonspecific, pooled 2009–14 → 2015–16): foreign-born 5.14% → 14.95% vs US-born 1.33% → 1.95%; Mexican-American 3.82% → 16.05% vs non-Hispanic White 1.07% → 1.61%; less than high school (age 25–59) 5.99% → 20.00% vs more than high school 1.20% → 1.99%. Crucially, foreign-born respondents who took ACASI in English were flat (3.98%, SE 0.67, n=1,639, to 4.71%, SE 0.90, n=586): it tracks interview language, not nativity or ethnicity as such. (All gradient values with SEs and n are in the results CSV.)
- **Age pattern opposes a youth-questioning story:** the jump appears in both sexes and all age bands and is smallest/non-significant in women 18–29. 2015–16 "I don't know the answer" respondents vs pre-2015 "not sure" respondents: mean age 42.9 vs 39.6 years, 53.6% vs 72.5% female, 67.3% vs 38.6% with less than high school (age 25+, unweighted profiles).
- **Behaviour falsification:** ever same-sex partner overall rose smoothly (6.36% / 7.96% / 8.04% / 10.15% by cycle; 2015–16 step vs 2013–14 +2.11 pp, SE 1.30) with no proportional break at 2015, and behaviour-item nonresponse was flat.
- **Denominator/response stability:** identity response among examined 18–59 was 86.46% (SE 1.13, n=4,355), 87.72% (SE 0.91, n=3,928), 91.14% (SE 0.56, n=4,139), 89.34% (SE 1.33, n=3,926) by cycle — no denominator expansion explains the jump. Respondent composition was stable (Spanish-ACASI share 7.80% / 6.98% / 6.45% / 7.30% by cycle). Denominator choice matters for pooled LGB estimates: LGB/all respondents 4.02% → 6.06% by cycle endpoints vs LGB/classified (straight-or-LGB only) 4.11% → 6.34%.
- **Asian-language ACASI:** broad nonspecific change is null (−1.61 pp, SE 4.38) from an already-high 22.46% base, but only because don't-know/refused collapsed while uncertain jumped 2.48% → 16.41%. So this is a Spanish-led non-English instrument failure, not purely Spanish-specific — which strengthens the instrument account. Spanish-ACASI LGB share change is null (+0.20 pp, SE 0.85); refused/don't-know placebo categories are null.
- **Later eras are restricted-access; no mode claim.** In 2017–Mar 2020 the same wording moved to interviewer-administered (CAPI) at the start of the MEC interview, and in Aug 2021–Aug 2023 it returned to ACASI; both eras' identity data are restricted-access (RDC) only (2017–Mar 2020 stem also differs: interviewer-read list). Public codebook unweighted nonspecific counts are lower in both later eras than 2015–16 and do not rebound on the ACASI return (`results/rdc_codebook_counts.csv`), but samples and language eligibility differ and the language×identity split is not public (language vars MIALANG 2017–20 / AIALANGA 2021–23 exist in public DEMO files; identity itself is RDC-only), so the Spanish-specific mode/reversal question cannot be answered from public data. This record makes no mode-effect claim.
- **Replication / independent rerun:** the headline is a single wording-change event in one survey; there is no held-out cycle that replicates the 2015 break. The three pre-2015 cycles serve as the flat baseline. An independent fresh-download rerun (separate code, full-design domain SEs) reproduced every headline point estimate exactly at reported rounding on 2026-12-30; attacker re-score 23/30, FIX-then-publish, fixes applied in this version.

## Methods

NHANES public files `DEMO_F`/`SXQ_F` (2009–10), `DEMO_G`/`SXQ_G` (2011–12), `DEMO_H`/`SXQ_H` (2013–14), `DEMO_I`/`SXQ_I` (2015–16) from CDC (https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/), downloaded fresh to scratch at reproduction time; no participant data are redistributed. Eligibility: examined (RIDSTATR=2), age 18–59 (the identity item's target age in every era). Examined n by cycle: 4,355 / 3,928 / 4,139 / 3,926. Identity respondents (any coded answer including refused/don't-know): 3,736 / 3,334 / 3,689 / 3,420. Shares use identity respondents as denominator unless a row says otherwise.

Wording eras (from NCHS codebooks; URLs in Prior work): 2009–14, SXQ292 (men) / SXQ294 (women), "Do you think of yourself as…" with heterosexual-or-straight and homosexual-or-gay/lesbian options carrying attraction glosses, bisexual, something else, not sure; 2015–16, SXQ296 (men) / SXQ295 (women), NHIS-harmonised "Which of the following best represents how you think of yourself?" with gay/lesbian-or-gay, straight-that-is-not-gay, bisexual, something else, "I don't know the answer" (replacing on-screen "unsure"), attraction gloss dropped, straight moving from first to second position. Category mapping is in `code/02_analysis.py`. "Uncertain" pairs pre-2015 "not sure" with 2015–16 "I don't know the answer" as the successor category; they are not assumed identical in meaning — that non-identity is part of the finding. ACASI language: AIALANG (2009–10, English/Spanish only) / AIALANGA (2011–16), 1=English, 2=Spanish, 3=Asian languages (Chinese/Korean/Vietnamese; verified against codebooks 2026-12-30). Estimand: identity respondents in-language; examined adults 18–59 with no ACASI language (~10.5% weighted) are excluded from language rows. Behaviour: ever same-sex partner from SXQ809 (men) / SXQ709 (women); placebo nonresponse from SXD021.

Weights WTMEC2YR, divided by 3 when pooling 2009–14. SEs Taylor-linearised over cycle-unique SDMVSTRA/SDMVPSU, computed on each domain subset; change SEs treat cycles as independent. The 2017–Mar 2020 prepandemic and 2021–23 cycles are never pooled here (restricted-access identity data); only their public codebook counts are transcribed, labelled unweighted.

Uptake census (manual, not rerun by `reproduce.sh`): EuropePMC title/abstract search on 2026-12-30 for NHANES and sexual orientation/identity/minority terms, 2017–2026, yielded 53 hits; codable = full text retrievable, pool spans the 2015 break (starts ≤2014, ends ≥2016), identity used. Eight papers were codable and coded for (A) acknowledges wording/category change, (B) age range correctly bounded at ≤59, (C) nonspecific handling stated, (D) any language/Spanish handling: A 2/8 substantive (3/8 any mention; one says only that the item 'evolved'), B 6/8, D 0/8; two papers actively fold a nonspecific category into the sexual-minority group. Independent second check (2026-12-30) confirmed these counts and found one further frame-fitting paper (PMC9947804, JAMA Cardiology 2023) missing from the 8; including it gives A 3/9 substantive, D still 0/9 — so the census is a codable sample, not exhaustive. Per-paper coding is in `results/uptake_census.csv`. Two flagship non-census checks (an AJCN 2003–2016 food-security paper and NCHS's own NHSR 171 pooling 2005–2018) also did not surface the Spanish nonspecific surge in the text searched; these are spot checks, not census rows.

## Limitations

These limitations are inseparable from the headline; quote them with it.

- **Preliminary, single-event.** One wording change in one survey. Independent rerun, claims/novelty audit, Spanish-text/codebook verification, uptake second check, and attacker re-score were recorded 2026-12-30 (see CHANGELOG.md); Settled still requires the full promotion gates. The exact 2015–16 Spanish NHANES screen text is not publicly retrievable — Spanish strings quoted are NHIS-documented harmonised text, attributed as such.
- **Precision:** Spanish-ACASI n=441 in 2015–16 (SE 3.11 on 30.39%); the effect is large relative to its SE (change z≈7.4), but subgroup cells (e.g. behaviour within Spanish nonspecific, n=136, near-zero events) are imprecise and their Taylor SEs near the boundary are optimistic.
- **Domain-SE approximation:** SEs are computed on domain subsets with cycle-unique strata rather than full-design domain estimation; singleton-PSU strata contribute zero. Independent full-design domain estimation gives slightly larger headline SEs (Spanish pooled SE 1.00 vs 0.99; change 3.27 vs 3.26; DiD 3.31 vs 3.29); inference is unchanged (z≈7.4).
- **ACASI language is self-selected.** The Spanish-ACASI share of respondents was stable across cycles (6.45–7.80%), which argues against a composition shift, but selection into interview language is not random and unmeasured composition change cannot be fully excluded.
- **Mechanism is inferred, not directly observed.** Stem, attraction-gloss removal, category order, and the uncertain label all changed together, so no single element (e.g. "heterosexual, o sea, no gay" comprehension, documented in Michaels/NORC cognitive work) is identified as the cause. Composition does not explain it: standardising 2015–16 Spanish-ACASI to pre-period sex×age×education×nativity composition gives 29.56% vs raw 30.39% (≤0.83 pp explained; attacker check).
- **Asian-language group** (AIALANGA=3) already had 22.46% nonspecific before 2015 and its uncertain share jumped 2.48% → 16.41%; small n (103 → 75, pooled is 2011–14 only) limits precision.
- **Later eras untestable publicly:** whether CAPI administration (2017–Mar 2020) or the ACASI return (2021–23) changed Spanish-ACASI nonspecific rates is restricted-access-locked. No claim is made about current NHANES cycles.
- **Uptake census is small and search-bounded:** 8 codable papers from one EuropePMC frame (second-checked; one frame-fitting paper was missed, 0/9 language handling including it). "0/8 handle language" describes this codable sample, not all NHANES sexual-identity literature.
- **Category labels are survey responses, not identities or diagnoses.** Nothing here estimates the true prevalence of any sexual identity in any language group.

## Prior work

- The qualitative Spanish-comprehension problem is credited, not claimed, with chronology: Miller & Ryan 2011 (pre-2015; no Spanish equivalent for "straight"; high Spanish missingness) https://wwwn.cdc.gov/QBank/report/Miller_2011_NCHS_NHIS%20Sexual%20Identity.pdf ; Michaels et al. 2017 (interviews Aug 2015–Jan 2016, after NHANES adoption; about 60% of non-LGBT older Spanish speakers in cognitive interviews, n=33 Spanish non-LGBT, did not select "heterosexual, that is, not gay") https://pubmed.ncbi.nlm.nih.gov/29154714/ ; NORC 2016 Spanish testing report (also post-adoption) https://stacks.cdc.gov/view/cdc/150773/cdc_150773_DS1.pdf . Field magnitude in another survey is also published: the NSFG 2015–17 randomized wording experiment found Spanish-ACASI "something else" 16.3% (women) / 9.5% (men) under NHIS wording vs 2.8%/1.6% English (unweighted, age 15–49) — credited; it caps novelty.
- NCHS codebooks and analytic notes themselves warn that combining years requires considering "the changes to the question and response categories" and the high nonspecific rate: 2015–16 https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/SXQ_I.htm ; 2013–14 https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/SXQ_H.htm ; 2017–Mar 2020 (restricted) https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_SXQ_R.htm ; 2021–23 (restricted) https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/SXQ_L_R.htm .
- Mode prior art: Dahlhamer et al. NHIS split-ballot found CAPI vs ACASI null for minority reporting/nonresponse https://pmc.ncbi.nlm.nih.gov/articles/PMC7304855/ — relevant background for the restricted eras, not evidence about the 2015 Spanish break.
- What this record adds, search-bounded: searches on 2026-12-30 found no published NHANES-specific Spanish-ACASI nonspecific magnitude at harmonisation, language-specific pooling warning, or pooling-uptake census (EuropePMC frame in Methods plus codebook/prior-art sources above). NCHS analytic notes do warn generically about combining cycles and the high nonspecific rate; that warning does not surface the Spanish magnitude. This is a negative-search statement, not a priority claim.

## Reproduction

```bash
bash reproduce.sh
```

Downloads the 8 public CDC files to scratch outside the package, regenerates `results/sexual-identity-spanish-break_results.csv` and Figure 1, asserts 12 headline values (MATCH/MISMATCH, nonzero exit on mismatch), and prints `REPRODUCE_STATUS=FULL` only if all of that passes. The uptake census and restricted-era codebook counts are manual/live-API steps disclosed above and are not rerun by the script; every NHANES estimate in this README is regenerated.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by Tanmay Patil): candidate generation, prior-art search, analysis code, uptake coding, and drafting were AI-assisted; responsibility for the work is Tanmay Patil's. Independent rerun, claims audit, Spanish-text verification, uptake second check, and attacker re-score were recorded 2026-12-30 and their fixes applied; it remains Preliminary pending Settled promotion gates.

## How to cite

Patil T. Spanish-ACASI nonspecific sexual-identity answers rose 6.19% (pooled 2009–14) to 30.39% (2015–16) after NHANES changed the question wording, while English-ACASI stayed flat (1.62% to 2.14%) — age 18–59, Preliminary. Biology Research Records, Preliminary record, 2026-12-30. https://github.com/TanmayPatil-1/biology-research-records — cite the version and commit you read. Not peer-reviewed; AI-assisted.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and aggregate results: CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). NHANES data are public CDC data, downloaded at reproduction time and not redistributed here.
