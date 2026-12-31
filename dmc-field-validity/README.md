# The ClinicalTrials.gov DMC field encodes sponsor-account conventions and selective non-entry — it is not a clean measure of whether a trial had a data monitoring committee

**Status: Preliminary** — not peer reviewed. AI-assisted record (see AI-use disclosure below). Settled/Preliminary status does not transfer from other records in this programme.

> **Read before citing — caveats first.** Citable claim (narrow): in a ClinicalTrials.gov API v2 census snapshot 2026-12-30, the `oversightHasDmc` field behaved as a sponsor-account convention plus selective non-entry, not as a comparable measure of data monitoring committee (DMC/DSMB) presence. NCI-lead Phase 3 trials starting 2015–24 were coded explicit No in 71/74 cases (95.9% of Yes+No, 0 missing) versus 0/29 explicit No for other-NIH Phase 3 (0.0%; 10/39 missing); named NCTN cooperative groups ranged 0.0–68.4% explicit No across sponsor classes; and among 95,004 interventional Phase 1–4 trials starting 2015–24 the DMC item was missing in 16.0% while design fields were missing in ≤0.23%, with 92.0% of DMC-missing records having the neighbouring FDA-regulated-drug item filled. Protocol/publication validation (coded n=252) found documented DSMBs in at least 15/95 (15.8%, audited lower bound after removing false-positive codes) residual explicit-No high-risk trials and in at least 20/60 (33.3%) field-missing ones. Do **not** quote any pooled high-risk explicit-No percentage as the share of trials without a DSMB, do not pool Yes/No/Missing, and do not frame any of this as non-compliance or as evidence that DSMBs were absent in care: DMCs are generally recommended, not generally required (FDA guidance is nonbinding outside a narrow emergency-research exception), steering/adjudication/internal monitoring are invisible to this field, and absence is almost never stated in public documents. Corrected residual true-absence scenarios of roughly 5–7% (formal bounds 0.31% to about 8.25%) are secondary, qualified sensitivity analyses only (see below), not the headline.

AI disclosure (short form): this record was produced with AI assistance under human direction; full disclosure near the end of this README.

## Contents
- [Plain-language summary](#plain-language-summary)
- [Claim](#claim)
- [Headline results](#headline-results)
- [Secondary residual estimate](#secondary-residual-estimate)
- [What this does and does not show](#what-this-does-and-does-not-show)
- [Methods](#methods)
- [Limits](#limits)
- [Appendix A: FDA-regulated randomised Phase 3 slice](#appendix-a-fda-regulated-randomised-phase-3-slice)
- [Prior work](#prior-work)
- [Pending gates](#pending-gates)
- [Reproduction](#reproduction)
- [Data provenance](#data-provenance)
- [AI-use disclosure](#ai-use-disclosure)
- [How to cite](#how-to-cite)
- [License](#license)
- [Layout](#layout)

## Plain-language summary
Every ClinicalTrials.gov record can say whether the trial has a data monitoring committee — an independent group that watches accumulating safety and efficacy data. Researchers often download that one yes/no field and treat it as fact. This record shows why that is unsafe. Some large, well-run trial networks that are required by their funder to have a standing safety board are nevertheless coded "No" almost every time, while other parts of the same funder are coded "No" never — the answer depends on whose account filled in the form, not only on whether a board exists. Separately, the DMC box is left blank far more often than neighbouring boxes on the same form, even when the rest of the form is complete. And when we checked actual protocols and papers for high-risk trials coded "No" or left blank, we repeatedly found the safety board documented anyway. None of this shows trials were unmonitored or that anyone broke a rule. It shows the registry field itself cannot be read at face value, and any study that pools it without accounting for sponsor account and blank answers inherits that distortion.

![Preliminary figure, snapshot 2026-12-30. Panel A, explicit No as percent of Yes+No, Phase 3 trials starting 2015-24: NCI-lead 95.9% (n=74), other-NIH 0.0% (n=39), Alliance 21.2% (n=33), SWOG 10.5% (n=19), ECOG-ACRIN 60.0% (n=15), NRG Oncology 56.7% (n=30), Children's Oncology Group 68.4% (n=19), Canadian Cancer Trials Group 0.0% (n=13). Panel B, missing percent among 95,004 interventional Phase 1-4 trials starting 2015-24: DMC field 16.0%, allocation 0.15%, masking 0.05%, intervention model 0.06%, primary purpose 0.23%, enrollment 0.01%, whole oversight module absent 1.3%. Yes, No and Missing are never pooled.](figures/fig1_dmc_field_validity.png)

## Claim
Field-validity, two mechanisms: (1) **account conventions** — explicit-No coding follows the lead-sponsor account (NCI vs other NIH institutes; NCTN cooperative groups differing by group and crossing sponsor classes, so class-based exclusions both under- and over-exclude); (2) **selective non-entry** — the DMC item is left blank inside otherwise completed records at rates far above comparator fields, and blank hides documented DSMBs. Naive registry DMC analyses inherit both. Residual true absence in high-risk trials is secondary and qualified (detection-correction scenarios ~5–7%, formal bounds 0.31%–~8.25%; raw rates are not absence rates).
 Appendix A denominates one broader slice (FDA-regulated randomised Phase 3, all eras) inside the same field-validity reading; it adds no new absence claim.

## Headline results
Census snapshot 2026-12-30T10:42:04Z, ClinicalTrials.gov API v2. Cohort A: interventional Phase 1–4, start 2008–2025, fetched = totalCount = 165,001, unique NCTs asserted; 2015–24 subset n=95,004. Cohort B: interventional phase-NA, start 2015–24, enrollment ≥500, n=10,234. Outcome is Yes / explicit No / Missing, never pooled; No% denominator is Yes+No (Wilson 95% CIs in `results/tables.csv`).

**Account conventions.**
- NCI-lead (sponsor class NIH) Phase 3, 2015–24: 71/74 explicit No = 95.9% (88.8–98.6), 0 missing. Other-NIH Phase 3: 0/29 explicit No = 0.0%, 10/39 missing (25.6%). NCI records are complete, just coded No (design-field missingness 0%).
- All phases 2015–24, institutes differ in both directions (false-No vs missing): e.g. NCI 77.3% No / 16.5% missing (n=764); NIAID 9.5% / 46.6% (n=453); NHLBI 0% / 82.2% (n=45); NIMH 95.2% missing. The field is not comparable across NIH, let alone pooled.
- The artifact unit is the cooperative-group account, crossing classes (Phase 3 2015–24 explicit-No %): Children's Oncology Group 68.4% (13/19), ECOG-ACRIN 60.0% (9/15), NRG Oncology 56.7% (17/30, class OTHER), Alliance 21.2% (7/33, class OTHER), SWOG 10.5% (2/19), Canadian Cancer Trials Group 0.0% (0/13). Sponsor class alone is therefore the wrong exclusion unit: NETWORK class was not >10pp above OTHER as pre-stated, and that pre-stated criterion failed and was dropped (post-hoc replacement by group name, labelled).
- Sponsor name vs class is itself inconsistent: 13/87 NCI-named Phase 3 trials carry class OTHER (50.0% No, 38.5% missing) versus 95.9% No / 0% missing for class-NIH NCI.
- Protocol validation: all 33 NIH/NETWORK explicit-No high-risk trials were affiliated with an NCI cooperative group (33/33 group-affiliated; ECOG-ACRIN 10, COG 8, Alliance 6, SWOG 5, NRG 4), and 11/33 had trial-level documented DSMBs. NCI/NCTN funding policy requires DSMB plans for randomized Phase 2 and all Phase 3 network trials (see Prior work), so a near-universal "No" from that account cannot be read as absence; policy coverage is not proof a board convened for a given trial, and per-group policy citations remain a pending gate.

**Selective non-entry.**
- Missingness 2015–24 (n=95,004): DMC field 16.0% (15,194) vs allocation 0.15%, masking 0.05%, intervention model 0.06%, primary purpose 0.23%, enrollment 0.01%. The whole oversight module was absent in only 1.27%; of 15,194 DMC-missing records, 13,978 (92.0%) had the FDA-regulated-drug item in the same module filled — selective non-entry of the DMC item inside a completed module, not sparse records.
- DMC missingness rose over time while comparator fields completed (e.g. OTHER sponsors 9.0% in 2015–17 → 20.1% in 2021–24; INDUSTRY 10.5% → 19.2%), the opposite of generic registry maturation.
- Missing ≠ No, quantified by validation: ≥20/60 (33.3%) field-missing high-risk trials had a documented DSMB after audit removal of false-positive codes (original coding 24/60).

**False-No lower bound (validation).** Among residual explicit-No high-risk trials (excluding NIH/NETWORK lead class), at least 15/95 (15.8%) had protocol/publication-documented DSMBs despite the "No" after independent audit removed false-positive codes (original coding 18/95); only 3/95 explicitly stated no DSMB; the remaining 77/95 were indeterminate in public sources. Presence is documented, absence is almost never stated — that asymmetry is the central measurement problem, and indeterminate must never be counted as absent.

## Secondary residual estimate
High-risk set HR-A (randomized Phase 3, enrollment ≥500, mortality/major-morbidity primary-outcome lexicon, start 2015–24; n=1,141: Yes 903 / No 128 / Missing 110) replicated exactly across independent runs. Excluding NIH/NETWORK lead class, raw explicit-No was 95/970 = 9.8% with 108 missing — **raw, not a true-absence rate, and never to be quoted as one**; the pooled HR-A rate is likewise not a headline and appears only as a labelled replication stratum in `results/tables.csv`. Detection-correction scenarios put residual true absence at roughly **5.2–7.2%** (original overall 6.9%; depth-stratified 5.2%; audited detection endpoint ~7.2%) — post-hoc scenarios, not a bound or confidence interval; formal bounds are 0.31% to about 8.25%, resting on contestable transportability assumptions (see Limits). The residual concentrates in non-US (81/95 no US site), single-/few-site (52/95 ≤1 site), OTHER-sponsor, not-yet-mature records (UNKNOWN status 32/95; estimated enrollment 66/95), with one sponsor supplying 15/95 — sponsor-account clustering, not 95 independent decisions. In mature/multisite strata raw explicit-No falls to ~2–3% (≥50 sites excluding NIH/NETWORK 2.7%; completed+results 2.9%; masked+≥1000+≥50 sites 2.1%). Determinate validation share was 21/95 = 22.1%, below the pre-stated 25% threshold, which triggered this field-validity-primary reframe rather than a point-estimate absence claim.

## What this does and does not show
Shows: the `oversightHasDmc` field encodes sponsor-account conventions and selective non-entry at census scale, explicit No is documented-wrong in at least 15/95 residual cases even outside NIH/NETWORK in the high-risk set, and blank frequently hides a DSMB.
Does not show: that DSMBs were absent in care; non-compliance with any rule (DMCs are recommended, not generally required; some funders require them for specific portfolios, which is exactly why those accounts' "No" coding is an artifact signal, not a care signal); anything about steering committees, adjudication, or internal sponsor monitoring, which this field cannot see; field-change trajectories (history is not exposed by the public API); or a precise false-No point estimate from public documents alone.

## Methods
Census: `code/01_fetch_and_analyze.py` fetches cohorts A/B from `https://clinicaltrials.gov/api/v2/studies` (advanced filters and field list in the script; parallel start-year chunks, `pageToken` pagination, fetched = totalCount and unique-NCT assertions), parses `oversightModule.oversightHasDmc` as Yes/No/Missing in memory, and writes aggregates only (`aggregates.json`, `tables.csv`) to a caller-supplied scratch directory. Definitions: HR-A as above with the exact outcome lexicon regex in the script (death/mortality/survival/hospitalization/myocardial infarction/stroke/major adverse/MACE/mechanical ventilation/intubation/organ failure/ICU admission); sponsor = lead-sponsor class/name verbatim; NCTN group = name match regardless of class (post-hoc, labelled). Kill criteria were pre-stated before the census outcome pull and before validation coding in the originating programme; failures/triggers (NETWORK-class criterion, residual-missing > residual-No, no-US concentration, determinate-share reframe) are reported above, not retro-fitted.
Validation (frozen aggregates in `results/summary.json`, not regenerated by `reproduce.sh`): stratified coded n=252 — all 95 residual explicit-No, all 33 NIH/NETWORK explicit-No, 64 explicit-Yes, 60 field-missing (deterministic NCT-ascending every-kth selection). Public sources only: posted protocol/SAP PDFs, linked publications (Europe PMC / NCBI PMC), NCT-ID search, registry descriptions; affirm/negation lexicon plus snippet-level adjudication (COI-disclosure and other-trial mentions invalidated). Detection correction originally used Yes-stratum confirmation 41/64 = 64.1% (audited ≤38/64 after false-positive removal) as the detection rate, overall and depth-stratified, labelled post-hoc sensitivity.

## Limits
- **Indeterminate dominates validation** (74/95 residual): formal false-No bounds after audit are 15.8% to about 96.8% (15 documented false, 3 confirmed absent, 77 indeterminate); the 5–7% corrected scenarios assume Yes trials truly have DSMBs and detection transports across strata conditional on document depth. Document availability is itself field-correlated (posted protocol: 10.5% residual-No vs 50% Yes), so corrections are sensitivity analyses, not estimates with clean identification.
- Snippet adjudication was rule-based plus eyeball audit, not dual human coding; capped snippets may hide valid hits (conservative direction). NCT-search publications can mention other trials (screened).
- HR-A lexicon is PFS/DFS-heavy and outcome-measure-text based; phase-NA high-risk trials report No far more (27.5%) and DMC norms differ by intervention class — a drug-trial yardstick does not port unadjusted. NA-phase results are not pooled into any headline.
- Snapshot rates for ongoing/UNKNOWN-status trials are not final oversight status; the field may be updated over trial life and history is unavailable via public API (404/403 probed 2026-12-30, not bypassed).
- Sponsor class ≠ funder; OTHER is heterogeneous; small institute/group cells (n=13–39) have wide intervals and are shown with counts.
- Registry is live; counts drift. Frozen filters, snapshot timestamp, and script are shipped; reruns report MATCH/DRIFT rather than failing.
- Novelty is capped (see Prior work): general DMC prevalence is saturated prior art. If the bar is conceptual novelty rather than a defensible field-validity record, this record does not clear it.

## Appendix A: FDA-regulated randomised Phase 3 slice

Plain language: in this slice, 26.6% of all records (29.2% of records that answer the item) code the data-monitoring-committee (DMC/DSMB) item as explicit No. That is a coding share only — it does not show those trials had no DMC, no oversight, or broke a rule.

This appendix denominates one broader, weaker slice of the same field, to
show how the two mechanisms above (account conventions, selective non-entry)
appear inside a frame readers often pool. It is not a new prevalence
estimate and not an absence estimate. Frame (ClinicalTrials.gov API v2,
snapshot 2026-12-30): `AREA[Phase]PHASE3 AND
AREA[DesignAllocation]RANDOMIZED AND AREA[IsFDARegulatedDrug]true`,
n=8,091. Outcome is Yes / explicit No / Missing, never pooled.

| OversightHasDMC | n | % of all (n=8,091) | % of answered (n=7,382) |
|---|---:|---:|---:|
| Yes (true) | 5,229 | 64.6 | 70.8 |
| Explicit No (false) | 2,153 | 26.6 | 29.2 |
| Missing | 709 | 8.8 | — |

The 26.6% (of all, missing in the denominator) and 29.2% (of answered) are
different denominators for the same explicit-No **coding** share. Neither
is a "trials without a DMC/DSMB" rate, a no-oversight rate, or a
non-compliance rate: this record's validation found documented DSMBs behind
both explicit-No and missing coding, DMCs are generally recommended rather
than generally required, and steering/adjudication/internal monitoring are
invisible to this field. Quote the three cells separately, with
denominators, or not at all.

**The account-convention mechanism replicates inside this frame.** Every
NIH-class explicit No in the frame is NCI-named: lead sponsor "National
Cancer Institute (NCI)" accounts for 83 trials coded 79 explicit No / 4 Yes
/ 0 missing (95.2% of answered), while other-NIH lead trials (n=67; NCI is name-defined here, other-NIH is lead-sponsor-class-defined, so the two arms use different definitions) code
0 explicit No / 49 Yes / 18 missing. This is the same partition as the
headline 2015–24 Phase 3 result (NCI-lead 95.9% explicit No of Yes+No vs
other-NIH 0/29), in a different frame, and it must likewise never be
pooled. Removing NCI-named trials barely moves the pooled coding share
(2,074/8,008 = 25.9% of all; 28.4% of answered), so NCI coding is not the
numerical driver of the slice — it demonstrates in this frame that the pooled cell mixes
account conventions with any true absence in unknown proportions.

**Risk proxies do not rescue a pooled reading.** Masked trials code
explicit No at 26.8% of all (1,633/6,089) versus 25.9% for open-label
trials (518/1,998) — masking, the classic DMC indication, does not separate
the coding in these crude, unadjusted strata (4 records lack masking classification and are in neither stratum; full n/N for every stratum are in `results/summary.json`). Size separates it (explicit No 32.2% of all at enrollment <100
versus 16.4% at ≥1,000; 14.7% at ≥1,000 and masked), and record status
separates it more (completed 33.6%, withdrawn 34.1%, unknown-status 35.1%
versus recruiting 19.4%, active-not-recruiting 16.0%), a pattern consistent
with stale records and field updating over trial life rather than with
oversight absence at conduct; withdrawn trials, which never enrolled,
coding one-third explicit No is a semantics tell. Median enrollment in the
frame is 303.5 (IQR 105–620; n=8,088 with enrollment); 250 is the
explicit-No subgroup median only (Yes 350, missing 229) and must not be
quoted as the frame median.

**Missing is a distinct state, not a default.** Missingness is 8.8% overall
and populated in every start era (7.5–13.9% at this era granularity), so explicit No is not the
registry default for non-entry; the DMC element is an optional Y/N item.
Era cells (explicit No % of all / % of answered; missing %): 2010–14
(n=414) 20.5/22.2, missing 7.5; 2015–19 (n=2,537) 31.2/33.9, missing 8.2;
2020–24 (n=3,405) 25.7/28.4, missing 9.5; 2025+ (n=1,533) 22.7/24.6,
missing 7.7; pre-2010 (n=201) 27.4/31.8, missing 13.9; unknown start (n=1) Yes. Era rows sum to the frame n=8,091. The 2015–24 window matching this record's headline cohort
codes 1,665 explicit No / 3,745 Yes / 532 missing of 5,942 (28.0% of all;
30.8% of answered). Frame caveats: the FDA-regulated-drug item is required
only for trials starting on/after 2017-01-18, so pre-2015 cells are
retrospectively filled subsets, not era censuses; 2025+ includes
not-yet-started trials; the registry is live and counts drift.

**Sensitivity.** Adding `AREA[InterventionType]DRUG` gives 1,897/7,193 =
26.4% explicit No of all (28.8% of answered; 617 missing). Restricting to
Phase 3 only (excluding Phase 2/3 combinations, n=1,066 removed) gives
1,883/7,025 = 26.8% of all. The coding share is not an artefact of combo
phases or non-drug interventions — and, per the validation above, still not
an absence share.

**Prior art for this slice.** DMC prevalence from this field is saturated:
Califf et al. (JAMA 2012, by sponsor/phase/specialty, 2007–2010), Gresham
et al. (Trials 2022, 2000–2020 landscape), Machado et al. (Clinical Trials
2023, pediatric RCTs: 39.7% Yes / 49.0% No / 11.3% no answer), and the
ACTTION review (J Clin Epidemiol 2017, publication-side reporting). No
source was found publishing this exact three-filter cell, but an exact
unpublished intersection is slice novelty only; this appendix claims none.
Its value is denominating, inside record 41's field-validity frame, a slice
that would otherwise circulate as a pooled "26.6% without a DMC" headline —
a reading this record falsifies.

## Prior work
Search-bounded statement (web searches 2026-12-30 for `oversightHasDmc` field validity / NCI false-No, Califf/Gresham prevalence, NCTN standing-DSMB policy, and FDA DMC requirement status): no prior study quantifying NCI-account false-No coding, NCTN group-level account conventions crossing sponsor classes, or selective DMC-item non-entry against comparator fields was found in those searches. That is not proof of firstness; no first/discovery/priority claim is made. The concepts and prevalence are not new:
- Califf et al., JAMA 2012 — characteristics of trials registered 2007–2010, including reported DMC use by sponsor/phase/specialty. https://www.ovid.com/journals/jama/abstract/10.1001/jama.2012.3424~characteristics-of-clinical-trials-registered-in?redirectionsource=fulltextview
- Gresham et al., Trials 2022 — ClinicalTrials.gov landscape 2000–2020 (n=274,043); DSMC reported ~20% (2000) to 34.2% (2020). https://pmc.ncbi.nlm.nih.gov/articles/PMC9540299/
- Lewis, Calis & DeMets, JAMA 2016 — DMC roles and CTTI recommendations. https://jamanetwork.com/journals/jama/article-abstract/2592508?widget=personalizedcontent&previousarticle=0
- FDA guidance (March 2006, nonbinding) — DMCs recommended for mortality/major-morbidity trials; FDA regulations impose no general DMC requirement except emergency research under 21 CFR 50.24(a)(7)(iv). http://www.fda.gov/downloads/RegulatoryInformation/Guidances/ucm127073.pdf
- NCI NCTN Network Group Operations Centers RFA — DSMB plan/policy required for all randomized Phase 2 and all Phase 3 network trials. https://grants.nih.gov/grants/guide/rfa-files/rfa-ca-17-056.html and reissue https://grants.nih.gov/grants/guide/rfa-files/RFA-CA-24-030.html
- Alliance study-monitoring policy (revised 2024-12-16) — all Alliance-led Phase 3 and randomized Phase 2 NCTN/NCORP trials monitored by a standing Alliance DSMB. https://legacy.allianceforclinicaltrialsinoncology.org/main/cmsfile?cmsPath=/Public/Monitoring/files/Alliance 16 Study Monitoring.12.16.2024.pdf

Delta, stated plainly: account-convention quantification (NCI 95.9% vs other-NIH 0.0%; NCTN groups 0–68% across classes), selective-non-entry measurement against comparator fields, and protocol-document false-No/missing validation — a field-validity record, not another prevalence estimate.

## Pending gates
Preliminary until: dual human coding / full re-adjudication of validation codes with reference-type filtering (independent audit 2026-12-30 found false positives; audited lower bounds are used here), per-group standing-DSMB policy citations, and larger validation before any narrower residual point estimate is quoted. Census independent rerun exact and claims/attacker audits within the programme are done; that is not external peer review. Promotion to Settled requires the pending gates plus a logged promotion decision — not claimed here. No publish/outreach is authorized by this package copy itself.

## Reproduction
`./reproduce.sh` — fetches live API data into scratch **outside** the package tree (`$OPENBIOLOGY_SCRATCH` > `$RECORD_SCRATCH` > fresh `mktemp -d`, canonicalized, refused if inside the tree; TMPDIR/MPLCONFIGDIR/PIP_CACHE_DIR redirected into scratch; `PYTHONDONTWRITEBYTECODE=1`), reruns `code/01_fetch_and_analyze.py` and `code/make_figures.py` there, compares headline census counts to the committed `results/summary.json` snapshot (MATCH/DRIFT reported, not failed — the registry is live), and ends with `REPRODUCE_STATUS=FULL` for the census+figure lane. The frozen protocol-validation aggregates are **not** regenerated by reproduce.sh (they required coded document review); they are labelled frozen in `summary.json` and Methods. Analysis is Python 3 standard library only; the figure script needs the pinned `matplotlib==3.6.3` in `requirements.txt`, installed into a scratch venv only if that exact pin is not already importable (never bare pip). Nothing is written into the package tree by a reproduce run.

## Data provenance
ClinicalTrials.gov (U.S. National Library of Medicine) public registry data via API v2, snapshot 2026-12-30T10:42:04Z; validation documents were public protocols/publications/registry text coded 2026-12-30. Aggregates only; no row-level data, NCT lists, snippets, or participant data shipped (`data/README.txt` is a provenance note only). Registry content is not relicensed by this record; attribution to ClinicalTrials.gov / U.S. National Library of Medicine.

## AI-use disclosure
This record was produced with AI assistance (candidate generation, novelty search, code, analysis, validation coding, figure, and drafting) under human direction, within an AI-assisted research programme. Census numbers were computed by the shipped script from the public API and replicated exactly across programme runs; validation coding was rule-based plus adjudication as described. Not peer reviewed. Preliminary status and all caveats above are part of the record and must travel with any citation.

## How to cite
Patil, T. The ClinicalTrials.gov DMC field encodes sponsor-account conventions and selective non-entry (Preliminary record, AI-assisted, not peer reviewed), biology-research-records, snapshot 2026-12-30. Cite the version/commit you read; no DOI assigned. Quote Yes/No/Missing separately with denominators, and do not cite as evidence that DSMBs were absent in care or that any trial was non-compliant.

## License
Code: MIT (`LICENSE-MIT`). Notes/figures/derived aggregates: CC BY 4.0 (`LICENSE-CC-BY-4.0`). ClinicalTrials.gov registry content (U.S. National Library of Medicine, API v2, snapshot 2026-12-30) is third-party source data, remains under its own terms, and is explicitly **not relicensed** by either license — see the scope preambles in both license files.

## Layout
- `README.md` — this record (caveats first)
- `CHANGELOG.md` — status/version log
- `code/01_fetch_and_analyze.py` — census fetch + aggregates (Yes/No/Missing never pooled); aggregates only, writes only to caller scratch
- `code/02_appendix_a_fda_phase3.py` — Appendix A slice fetch + aggregates (Yes/No/Missing never pooled; aggregates only, JSON to stdout or a given path)
- `code/make_figures.py` — figure from `results/summary.json` (account conventions + selective non-entry; no pooled bar)
- `results/summary.json` — committed aggregate snapshot (census + frozen validation aggregates); `results/tables.csv` — flat census strata (Yes/No/Missing separate columns)
- `figures/fig1_dmc_field_validity.png` — figure; alt text in Plain-language summary, checked value-by-value against the snapshot
- `data/README.txt` — provenance note only, no row-level data
- `reproduce.sh`, `requirements.txt` — scratch-outside-tree reproduction (census+figure; validation frozen)
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses with registry carve-out
