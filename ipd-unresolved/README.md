# After completion and posted results, many trials still have no resolved IPD-sharing statement on record

**Status: Preliminary** — not peer reviewed. AI-assisted record (see AI-use disclosure below). Settled/Preliminary status does not transfer from other records in this programme.

Among 26,506 completed interventional trials first posted on ClinicalTrials.gov in 2016 or later that had posted results as of 2026-12-30, 5,711 (21.5%) had no IPD-sharing module at all (ABSENT) and, separately, 1,219 (4.6%) were still recorded as "Undecided" — ABSENT and UNDECIDED are reported split throughout this record and are never pooled in any headline or figure.

> **Read before citing.** Citable claim (narrow): in that exact completed + results-posted denominator (snapshot 2026-12-30, exact census, not a sample), ABSENT was 5,711/26,506 (21.5%) and UNDECIDED was 1,219/26,506 (4.6%); among StartDate ≥2019 trials ABSENT was 2,568/14,986 (17.1%) and UNDECIDED was 485/14,986 (3.2%); among YES records only 3,461/5,978 (57.9%) carried all three of description, time frame, and access criteria. Do **not** quote any of this as non-compliance, refusal to share, or evidence data were not shared: the registry field was historically optional, ICMJE applicability (enrollment beginning ≥2019 plus ICMJE-journal submission) is not observable in the registry, and actual sharing is unobserved. The framing is only "no statement on record after results." No priority claim: Chen et al. (PLoS ONE 2024) already saturates generic IPD-YES prevalence, and Zhang et al. (BMC Medicine 2025) already reported undecided/missing pooled (79/383, 20.6%) in an elite published cohort — the only delta claimed here is the completed + results-posted conditioning, the ABSENT/UNDECIDED split, census scale, and YES field-presence completeness in that mature cohort.

AI disclosure (short form): this record was produced with AI assistance under human direction; full disclosure near the end of this README.

## Contents
- [Plain-language summary](#plain-language-summary)
- [Claim](#claim)
- [Headline results](#headline-results)
- [Appendix: access pointers among IPD = YES completed trials (era-split)](#appendix-access-pointers-among-ipd--yes-completed-trials-era-split)
- [What this does and does not show](#what-this-does-and-does-not-show)
- [Methods](#methods)
- [Limits](#limits)
- [Prior work](#prior-work)
- [Pending gates](#pending-gates)
- [Reproduction](#reproduction)
- [Data provenance](#data-provenance)
- [AI-use disclosure](#ai-use-disclosure)
- [How to cite](#how-to-cite)
- [License](#license)
- [Layout](#layout)

## Plain-language summary
ClinicalTrials.gov records can say whether individual participant data (IPD) will be shared: Yes, No, or Undecided — or the section can be missing entirely. This record looks only at trials that are already finished and have already posted their results, first posted in 2016 or later (after the IPD fields existed). Even at that late stage, about one in five such trials has no IPD-sharing section at all, and about one in twenty-two still says "Undecided." Those are two different things — a blank optional section versus an explicitly undecided answer — so they are always shown separately here. Among trials that said Yes, only about three in five filled in all three basic details (what will be shared, when, and how to get access); the most common incomplete pattern is a description with no time frame and no access criteria (the modal pattern overall is all three fields present). None of this proves anyone broke a rule or refused to share data; it shows the public record often does not say, even after results are in.

![Preliminary figure, snapshot 2026-12-30. Panel A, no statement on record after completion plus posted results, ABSENT and UNDECIDED as separate bars never pooled: All trials (n=26,506) ABSENT 21.5%, UNDECIDED 4.6%; Start 2019 or later (n=14,986) ABSENT 17.1%, UNDECIDED 3.2%; Start 2016-2018 (n=10,438) ABSENT 27.1%, UNDECIDED 6.2%; Start 2019-2021 (n=9,734) ABSENT 17.1%, UNDECIDED 3.2%; Start 2022 or later (n=5,252) ABSENT 17.1%, UNDECIDED 3.3%. Panel A strata overlap (Start 2019 or later = 2019-2021 + 2022 or later) and pre-2016 starters are omitted from the figure. Panel B, field presence among YES records (n=5,978), presence not adequacy: Description 95.6%, Time frame 62.4%, Access criteria 61.6%, Info types 62.5%, URL 43.9%, All 3 core fields (description, time frame, access criteria) 57.9%.](figures/fig1_ipd_unresolved_split.png)

## Claim
One falsifiable descriptive statement: as of the 2026-12-30 snapshot, in the exact denominator defined in Methods (completed, interventional, results posted, first posted ≥2016; n=26,506, exact census), ABSENT = 5,711/26,506 (21.5%) and UNDECIDED = 1,219/26,506 (4.6%), reported split; YES all-3 field presence = 3,461/5,978 (57.9%). A rerun of the shipped script against a frozen registry state that returns different counts for that denominator would falsify it; a live rerun may drift as the registry changes (see Reproduction).

## Headline results
Snapshot 2026-12-30 (ClinicalTrials.gov API v2; committed `results/summary.json` snapshot_utc 2026-12-30T10:01:54Z, an independent rerun that reproduced the original 2026-12-30T09:32:22Z census counts exactly, record for record in aggregate). Exact census, not a sample: fetched = totalCount = unique NCTs = 26,506 (27 pages, 0 duplicates), asserted in-script.

| IPD-sharing statement | n/N | % |
|---|---:|---:|
| ABSENT (no IPD module at all) | 5,711/26,506 | 21.5% |
| UNDECIDED | 1,219/26,506 | 4.6% |
| YES | 5,978/26,506 | 22.6% |
| NO | 13,598/26,506 | 51.3% |

ABSENT is whole-module absence: 5,711/5,711 ABSENT records carry none of the other IPD fields (description/timeFrame/accessCriteria/infoTypes/URL); 0 are blank-value-beside-filled-subfields. The labelled sum ABSENT + UNDECIDED ("unresolved") is 6,930/26,506 (26.1%); it appears only as a labelled sum in tables and labelled prose (comparator and kill criteria), never as a pooled headline or figure bar, because the two components mean different things.

StartDate ≥2019 subset (descriptive proxy clock only — not an ICMJE-applicability determination): ABSENT 2,568/14,986 (17.1%), UNDECIDED 485/14,986 (3.2%), YES 4,055/14,986 (27.1%), NO 7,878/14,986 (52.6%); labelled unresolved sum 3,053/14,986 (20.4%).

YES completeness (field presence, not adequacy): all three of description + time frame + access criteria in 3,461/5,978 (57.9%); 2,517/5,978 (42.1%) lack at least one; 1,824/5,978 (30.5%) are description-only; 219/5,978 lack all three. Field presence overall: description 95.6%, time frame 62.4%, access criteria 61.6%, info types 62.5%, URL 43.9%. Among StartDate ≥2019 YES records (n=4,055), all-3 completeness was 2,512/4,055 (61.9%).

Strata (ABSENT % / UNDECIDED % shown split; full counts in `results/tables.csv` and `results/summary.json`):
- First-posted era: 2016–2018 (n=11,892) ABSENT 26.9%, UNDECIDED 6.5%; 2019–2021 (n=9,653) 17.0% / 3.1%; 2022+ (n=4,961) 17.6% / 3.1%. A step-down then a plateau, descriptively — not a policy effect (see Limits).
- Start era: pre-2016 (n=1,082) 29.4% / 8.0%; 2016–2018 (n=10,438) 27.1% / 6.2%; 2019–2021 (n=9,734) 17.1% / 3.2%; 2022+ (n=5,252) 17.1% / 3.3%.
- Sponsor class (lead-sponsor class, not funder): FED (n=568) ABSENT 3.7%, UNDECIDED 2.1%; OTHER (n=14,140) 18.8% / 5.2%; INDUSTRY (n=11,137) 24.6% / 4.0%; NIH (n=453) 49.4% / 4.0%; NETWORK (n=101) 48.5% / 5.0%. The NIH/NETWORK cells are small template clusters (audit: NIH ABSENT concentrated in NIAID 144 and NCI 41 of 224; NETWORK SWOG 16/16 and COG 9/9 ABSENT; FED driven by VA 433/568 with 2 ABSENT) and must not be headlined without a sponsor-name audit; INDIV (n=14) and other tiny classes are in the CSV and should not be quoted. Start ≥2019: FED 2.9% / 1.0% (n=312), OTHER 15.8% / 3.7% (n=8,262), INDUSTRY 18.5% / 2.7% (n=6,078), NIH 41.0% / 3.4% (n=234).
- Phase (non-exclusive contains-flags, per-row denominators): contains PHASE3 (n=3,878) ABSENT 24.0%, UNDECIDED 5.0%; contains PHASE2 (n=6,472) 26.3% / 5.2%; contains PHASE4 (n=2,234) 18.3% / 5.5%; PHASE1/early (n=3,638) 24.7% / 4.2%; NA-only (n=11,621) 18.1% / 4.4%.
- Time since results: results posted ≥1 year before snapshot (n=22,456) ABSENT 22.3%, UNDECIDED 4.6%; ≥3 years (n=13,092) 24.9% / 5.4%; ≥5 years (n=7,711) 26.8% / 6.7% (era-confounded: older results are older registrations; this only rules out pure short-term updating lag).
- Updated ≥365 days after results posting (n=3,255): ABSENT 24.7%, UNDECIDED 4.3% — actively maintained records remain without a resolved statement at similar rates.

YES completeness structure: missing-pattern counts (description/timeFrame/accessCriteria) are 111: 3,461; 100 (description-only): 1,824; 110: 230; 101: 200; 000: 219; all other patterns ≤20 each. All-3 by first-posted era: 2016–2018 50.6% (1,037/2,049), 2019–2021 59.6%, 2022+ 66.0%. By sponsor, all-3 field presence was INDUSTRY 46.1% (1,464/3,178), OTHER 71.1% (1,775/2,496), FED 61.8%, NIH 81.9% (113/138, small n); contains-PHASE3 47.6% versus NA-only 71.6% — but see URL sensitivity below: ordering reverses counting URL, so these are not completeness rankings. UNDECIDED records carry a description in 215/1,219 (17.6%, median 125 chars); NO records in 1,889/13,598 (13.9%) — value/text discordance exists in both directions.

URL sensitivity (added in pre-publication audit, same snapshot): 861/1,824 (47.2%) description-only YES records carry a URL (often a sponsor data-sharing portal), and 1,077/2,517 YES records missing at least one core field carry a URL. Counting all-3-fields-or-URL as specified gives 4,538/5,978 (75.9%) versus 57.9% all-3 — still below the pre-stated 85% completeness kill threshold, but the 57.9% figure is field-presence in the three named fields only and must be quoted with this URL sensitivity adjacent. Sponsor completeness ordering reverses under all-3-or-URL (INDUSTRY 78.2% vs OTHER 72.7%), so no sponsor completeness ranking is claimed; the phase contrast is likewise not claimed as a completeness ranking. URL targets were not followed and a URL is not adequate specification.

Attack checks shipped in the script (aggregate counts only):
- Description-only prose rescue: among the 1,824 description-only YES records, a crude regex finds access terms in 1,223 (67.1%) but time terms in only 255 (14.0%); both in 203 (11.1%), neither in 549 (30.1%). Crediting both-terms-in-prose as complete would raise all-3 only to 3,664/5,978 (61.3%) under the shipped regex; time-term hits among description-only records are regex-dependent (strict 74 / shipped 255 / broad 1,037 of 1,824 in audit), so prose rescue is bounded, not settled, pending hand-coding. Regex terms are not adequate specification and URL targets were not followed.
- Survivorship comparator: completed interventional first-posted ≥2016 trials without posted results (derived by count subtraction, n=114,885) had ABSENT 26,952 (23.5%) and UNDECIDED 12,084 (10.5%), labelled unresolved sum 34.0% versus 26.1% with results — split, the ABSENT gap is only −1.9pp and the UNDECIDED gap −5.9pp. Results posters are selected toward resolved statements, mostly via UNDECIDED; the headline does not generalize to all completed trials.

Hand-check: seeded (20261230) stratified random sample, 10 per cell (YES/NO/UNDECIDED/ABSENT), full-record refetch via `/api/v2/studies/{nct}`: 40/40 concordant, including all 10 ABSENT records genuinely lacking the module in the full record and YES field-presence concordance. Sample NCT IDs (public registry identifiers) in `results/handcheck_sample_ncts.json`. No disagreements were observed in this sample; that is a 40-record trace, not proof of zero misclassification at census scale.

Kill criteria (pre-stated before the original run; result vs threshold):
| # | Criterion | Result | Verdict |
|---|---|---|---|
| K1 | Prior census, same denominator / post-2019 YES completeness | Not found in documented searches | pass |
| K2 | Unresolved <10% overall or <5% Start ≥2019 | 26.1% / 20.4% (labelled sums; split above) | pass |
| K3 | YES all-3 ≥85% overall and Start ≥2019 | 57.9% / 61.9% | pass |
| K4 | Pagination retrieved ≠ totalCount ≠ unique NCT | 26,506 = 26,506 = 26,506, 0 duplicates | pass |
| K5 | >20% of ABSENT carry other IPD fields, or hand-check <95% | 0/5,711; hand-check 40/40 | pass |
| K6 | Unresolved <5% among records updated after results | Original form vacuous (posting results updates the record, so it holds for 26,506/26,506); stricter updated ≥365 days after results: 29.0% (943/3,255) | pass on stricter form; flaw disclosed |
| K7 | Unresolved <5% among results ≥3 years before snapshot | 30.3% (3,969/13,092) | pass |

## Appendix: access pointers among IPD = YES completed trials (era-split)

Plain language: among completed trials that already say participant-data sharing = YES, about 71% of modern-era records carry neither of the two machine-readable access pointers checked here. That does not show data were not shared, were refused, or that any rule was broken.

This appendix asks a narrower question than the headline above, in a different denominator: among trials whose record already says IPD sharing = YES and whose status is COMPLETED, how often does the record carry a machine-readable access *pointer* — an "Available IPD and Supporting Information" listing (`availIpds`, in the References module) or an IPD-sharing URL? It is not a follow-through, compliance, or actual-sharing measure. The IPD-sharing URL is defined as the web address "if any," the Available-IPD listing is optional, and access can legitimately run through description/access-criteria prose, a repository not linked from the record, or direct request. Absence of both pointers therefore does not show that data were not shared, were refused, or that any rule was broken.

Two completion-era cohorts were censused exactly (ClinicalTrials.gov API v2, snapshot 2026-12-30; fetched = totalCount = unique NCTs in both): IPD = YES + COMPLETED + completion ≤2020 (n = 9,867) and IPD = YES + COMPLETED + completion 2021–2023 (n = 8,049, a comparator at least two years post-completion at snapshot). Unlike the headline denominator, this appendix does not require interventional type, first-posted ≥2016, or posted results, so its rates must not be spliced onto the headline ABSENT/UNDECIDED rates or onto the YES-completeness arm above (n = 5,978; URL presence 43.9% there versus ~28% here, because that arm conditions on posted results).

### Era split is mandatory: the pooled Available-IPD rate is a field-regime artifact

| Completion era | N (IPD = YES, COMPLETED) | Any `availIpds` listing | Neither `availIpds` nor IPD URL |
|---|---:|---:|---:|
| ≤2015 | 3,214 | 1,337 (41.6%) | 1,149 (35.8%) |
| 2016–2020 | 6,653 | 114 (1.7%) | 4,783 (71.9%) |
| 2019–2020 (subset of row above) | 3,507 | 52 (1.5%) | 2,480 (70.7%) |
| 2021–2023 | 8,049 | 107 (1.3%) | 5,744 (71.4%) |

The pre-2016 mass appears (labelled inference) to be retrospective, template-like industry bundles (836 records carry exactly 7 Available-IPD entries and 292 carry 6 — dataset, protocol, clinical study report, consent form, dataset specification, statistical analysis plan, annotated case report form; INDUSTRY lead sponsors hold 1,295 of the 1,451 Available-IPD listings in the ≤2020 cohort). Use of that optional listing fell over the period when the IPD Sharing Statement module arrived (temporal co-occurrence, not shown causation) (plan fields Dec 2015; expanded statement Jun 2017). The pooled ≤2020 Available-IPD rate (1,451/9,867, 14.7%; dataset-type entries 1,290/9,867, 13.1%) and any ≤2020-versus-recent "decline" are therefore era/sponsor composition, not behaviour, and must never be quoted as declining follow-through. Only the era-split rows above are citable.

### What survives: in the modern regime the statement fills in, the pointer does not

| Cell | Completed ≤2020 (N = 9,867) | Completed 2021–2023 (N = 8,049) |
|---|---:|---:|
| Any `availIpds` listing | 1,451 (14.7%) — pooled, artifact; see era table | 107 (1.3%) |
| …of which type = Individual Participant Data Set | 1,290 (13.1%) — pooled, artifact | 57 (0.7%) |
| IPD-sharing URL present | 2,724 (27.6%) | 2,266 (28.2%) |
| Neither `availIpds` nor IPD URL | 5,932 (60.1%) — pooled; modern rows ~71–72% | 5,744 (71.4%) |
| infoTypes empty-or-absent | 5,791 (58.7%) | 2,450 (30.4%) |
| All 3 of description + time frame + access criteria | 3,480 (35.3%) | 4,688 (58.2%) |

Read era-split, the modern pattern is flat: neither-pointer was 71.9% for 2016–2020 completions and 71.4% for 2021–2023 completions, and the IPD URL was present in only about 28% in both the pooled ≤2020 cohort and the recent cohort, while statement completeness was higher in the recent cohort than in the pooled ≤2020 cohort (all-3 description/time-frame/access-criteria 35.3% pooled ≤2020 → 58.2% in 2021–2023; infoTypes — the list of information types to be shared — nonempty 41.3% pooled ≤2020 → 69.6% in 2021–2023; pooled-vs-recent descriptive wording, not a modern-vs-modern trend). The record increasingly *describes* sharing while still not *pointing* to it. That stability across the two modern cohorts reads as a structural field-use pattern rather than short updating lag, though the recent cohort has fewer posted results (34.5% vs 43.5% ≤2020) and current statement values may have been updated retrospectively (no history pull). Pointer absence is concentrated in OTHER-class lead sponsors (neither-pointer 4,467/4,885 = 91.4% pooled ≤2020, 89.8% in 2021–2023) versus INDUSTRY (1,093/4,480 = 24.4% pooled ≤2020 / 29.8% in 2021–2023, routing mainly via URL; era-by-sponsor n/N in `results/appendix_aggregates.json`); lead-sponsor class is not funder, and tiny sponsor classes are not headlined.

### Appendix caveats (travel with any citation)

- Pointer absence ≠ data not shared, ≠ refusal, ≠ non-compliance. Both pointer fields are optional/"if any"; prose routes and unlinked repositories are unobserved; no URL targets were followed (presence only).
- `availIpds` lives at `/protocolSection/referencesModule/availIpds`, not in the IPD-sharing statement module. Absence must never be quoted from a payload that did not request the AvailIPD fields or that read the wrong module. In this census those fields were explicitly requested, the key was present exactly when non-empty, every present entry carried a URL, and an independent count query for dataset-type entries reproduced the census cell exactly (1,290). `referencesModule` absent versus present-but-empty is one phenomenon ("no listing in the field-limited payload"), not two findings.
- `infoTypes` is reported as empty-or-absent combined; do not quote it as specifically an empty list.
- Era contrasts are completion-era, current-value snapshots: statements may have been added or edited retrospectively, so era is not the regime in force when each statement was written. The ≤2015 row in particular reflects retrospective answering/bundling.
- Novelty is capped: intent is owned by Chen et al. (PLoS ONE 2024), YES statement content by Statham et al. (PLoS ONE 2020), realised discoverability in a bounded frame by the JMLA supporting-materials study, and realised eligibility at audit depth by Modi et al. (JAMA Oncology 2022). The only delta claimed is the exact joint `availIpds` × IPD-URL × era × sponsor census cell, as appendix material.

## What this does and does not show
Shows: how often the public registry record still has no resolved IPD-sharing statement (split: module absent vs explicitly undecided) after a trial has completed and posted results, and how often a Yes statement omits basic specification fields, in the defined denominator.
Does not show: non-compliance with ICMJE or any other rule (field historically optional; ICMJE applicability unobservable here); refusal or unwillingness to share; whether data were actually shared or requested (YES ≠ shared, NO ≠ never shared); the statement's value at registration or at results posting (current value only, no history pull; statements can be updated retrospectively); anything about trials that never posted results beyond the survivorship comparator above; adequacy or quality of statement text (presence only).

## Methods
Exact query: `GET https://clinicaltrials.gov/api/v2/studies?format=json&pageSize=1000&countTotal=true&query.term=AREA[OverallStatus]COMPLETED AND AREA[StudyType]INTERVENTIONAL AND AREA[ResultsFirstPostDate]RANGE[2008-01-01,MAX] AND AREA[StudyFirstPostDate]RANGE[2016-01-01,MAX]&fields=NCTId,OverallStatus,StudyType,Phase,LeadSponsorClass,StartDate,PrimaryCompletionDate,CompletionDate,ResultsFirstPostDate,StudyFirstPostDate,LastUpdatePostDate,IPDSharing,IPDSharingDescription,IPDSharingTimeFrame,IPDSharingAccessCriteria,IPDSharingInfoType,IPDSharingURL,EnrollmentCount`, paginated by `nextPageToken`. First-posted ≥2016 avoids structural pre-field absence (IPD fields added Dec 2015; expanded module Jun 2017). Assertions in-script: fetched = totalCount = unique NCTs, else abort. No contact information fetched. Aggregates only shipped; description free text is coded in memory (presence/length/regex attack check) and never written out row-level. Definitions: IPD value verbatim YES/NO/UNDECIDED, ABSENT = `ipdSharing` missing (split absent-no-fields vs blank-with-fields); YES completeness = non-empty field presence; sponsor = leadSponsor.class verbatim; phase = non-exclusive contains-flags. Hand-check as described above. Kill criteria pre-stated in the script docstring before the original run, including the K6 design flaw disclosed in the table above.
 Appendix census queries: `AREA[IPDSharing]YES AND AREA[OverallStatus]COMPLETED AND AREA[CompletionDate]RANGE[MIN,2020-12-31]` (n = 9,867) and `…RANGE[2021-01-01,2023-12-31]` (n = 8,049), field-limited to NCTId, OverallStatus, CompletionDate, StudyType, HasResults, LeadSponsorClass, the IPD-sharing statement fields, and AvailIPDType/URL/Id; sequential 1,000-record pages; fetched = totalCount = unique NCTs asserted in both cohorts. Aggregates only; no contact/location fields fetched; no URL targets followed. Appendix census script: `code/02_appendix_access_pointers.py`; committed aggregates: `results/appendix_aggregates.json` (snapshot 2026-12-30; independent rerun 2026-12-30 America/New_York reproduced every cell exactly).

## Limits
- **ABSENT is a blank optional field, and it is the larger part.** UNDECIDED is only 4.6% overall / 3.2% Start ≥2019; ABSENT is 21.5% / 17.1%. Any framing beyond "no statement on record after results" overclaims. Crude audit regex: NO descriptions with will-share terms 434/1,889 and undecided terms 14/1,889; UNDECIDED descriptions with will-share terms 46/215 — value/text discordance exists, magnitude regex-dependent.
- **No compliance claim is possible from this data.** The field was optional from Dec 2015 (expanded Jun 2017); the ICMJE data-sharing-plan requirement applies to trials beginning enrollment ≥2019-01-01 as a condition of consideration at ICMJE journals, and the registry still offers "Undecided." StartDate ≥2019 is a descriptive proxy clock only.
- **Survivorship / selection on results posting** (comparator above): headline is conditional on posting results and is, if anything, conservative for all completed trials; it cannot speak to sharing in non-results trials.
- **Field presence ≠ specification adequacy**, and description prose may partly rescue field absence — tested above; the shipped regex finds time terms in a minority, but hits are regex-dependent (74–1,037 of 1,824 across strict-to-broad patterns), so rescue magnitude is unsettled pending hand-coding; the regex is crude and URL targets were not followed, so completeness stays labelled field-presence.
- **YES ≠ shared, NO ≠ never shared**; actual access unobserved; current statement value may differ from its value at registration/results (no history pull).
- **Era contrasts are confounded** by selection, updating, and field-introduction timing; the 2019 step-down plus plateau is descriptive, not a policy effect. Time-since-results strata are likewise era-confounded.
- **Sponsor class ≠ funder**; OTHER is heterogeneous; NIH/NETWORK cells are small and artifact-prone and are not headlined.
- **Snapshot drift**: the registry is live; counts will move. Frozen query, snapshot timestamp, and script are shipped; reruns report MATCH/DRIFT rather than failing.
- Novelty is capped (see Prior work): if the bar is conceptual novelty rather than a defensible descriptive census record, this record does not clear it.

- **Appendix pointer absence is not non-sharing.** The Available-IPD listing is optional and the IPD URL is "if any"; the pooled ≤2020 Available-IPD rate is an era/sponsor field-regime artifact and only era-split rows are citable; appendix denominators (IPD = YES, completed, results not required) differ from the headline denominator and must not be spliced onto ABSENT/UNDECIDED.

## Prior work
Search-bounded statement (searches documented in the originating Hunt-B2 worker2 report, 2026-12-30): no prior census of the completed + results-posted denominator, and no post-2019 YES field-presence completeness census, was found. That is not proof of firstness; no first/discovery/priority claim is made. The concepts are not new:
- Chen et al., PLoS ONE 2024 — 313,990 studies 2000–2023, 10.3% intent-to-share, era/phase/funder odds. Generic IPD-YES prevalence is saturated. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0301917
- Zhang et al., BMC Medicine 2025 — closest prior art for unresolved: 383 trials published 2021–23 in 6 elite journals, enrolled ≥2019; undecided/missing pooled 79/383 (20.6%) in registration. Elite published sample, pooled categories, no registry-results denominator, no YES field audit. Its 20.6% is numerically close to this record's Start ≥2019 labelled unresolved sum (20.4%) in a very different denominator. https://pmc.ncbi.nlm.nih.gov/articles/PMC12403310/ ; https://link.springer.com/article/10.1186/s12916-025-04328-z
- Statham et al., PLoS ONE 2020 ("Primed to comply") — first-posted Jan–Jun 2018, YES n=112 (5.5%), variability in YES statement content/quality; pre-ICMJE-2019 cohort, not completed+results conditional. https://Journals.Plos.org/plosone/article?id=10.1371/journal.pone.0226143
- Bergeris et al., JAMA 2018 — interventional registered Jan 2016–Aug 2017; 72% responded, 25.3% of responders undecided; fields added Dec 2015 as optional. https://pmc.ncbi.nlm.nih.gov/articles/PMC5806046/
- Samuel et al., JSCDM 2023 — single institution, first 27 months of the ICMJE requirement; blank/undecided 21/198 (10%). https://www.jscdm.org/article/id/257/
- Sharing of IPD from Clinical Trials (2020) — 10.8% Yes among trials first-registered after 2015-12-01 that answered the field and had enrollment >0 (conditioning on answering); retrospective answering documented; undecided folded into No. https://pmc.ncbi.nlm.nih.gov/articles/PMC7153161/
- ICMJE policy (data-sharing plan in registration for trials beginning enrollment ≥2019-01-01; "undecided" not an acceptable answer; journal-conditional, not a registry mandate): http://www.icmje.org/recommendations/browse/publishing-and-editorial-issues/clinical-trial-registration.html
- Institutional guidance confirming the registry still offers Undecided while ICMJE does not recognize it: http://research.unc.edu/clinical-research-compliance/clinicaltrials-gov/icmje-data-sharing-statement-guidance/ ; https://research.cuanschutz.edu/crs/clinical-research-support/clinical-research-administration/clinicaltrials.gov-support/tips-of-the-week-archive/tip-of-the-week-april-2-2020/examples-of-good-and-bad-individual-participant-data-(ipd)-sharing-statements

Delta, stated plainly: unresolved status persisting after both completion and results posting, split ABSENT vs UNDECIDED (never pooled in headlines/figures), plus YES description-only incompleteness, at census scale with a StartDate ≥2019 subset. Neighbouring records in this programme that use results-poster denominators (deadline-bunching, posted-but-uninterpretable) estimate different quantities; denominators are fenced here and theirs are not re-derived.

- Discoverability of supporting materials in ClinicalTrials.gov (JMLA) — US federally funded COVID-19 records: 27% intended to share, 45% of those gave sufficient access information, only 1 dataset record located linking back; the realised-pointer concept in a bounded frame. https://jmla.mlanet.org/ojs/jmla/article/view/1799
- Modi et al., JAMA Oncology 2022 — actual IPD-sharing eligibility audit, 304 pivotal oncology trials, 45% eligible; realised availability owned at audit depth this registry-only appendix cannot match. https://pmc.ncbi.nlm.nih.gov/articles/PMC9335250/

## Pending gates
Preliminary until: larger hand-coding of description-only YES texts (prose-rescue validation beyond crude regex); sponsor-name audit before any NIH/NETWORK cell is quoted. Independent rerun (exact aggregate match) and claims/accessibility/attacker audits within the programme were done 2026-12-30 and their fixes applied pre-publication (URL sensitivity, split survivorship, template-cluster disclosure); that is not external peer review. Promotion to Settled requires the pending gates plus a logged promotion decision — not claimed here. No publish/outreach is authorized by this package copy itself.

## Reproduction
`./reproduce.sh` — fetches live API data into scratch **outside** the package tree (`$OPENBIOLOGY_SCRATCH` > `$RECORD_SCRATCH` > fresh `mktemp -d`, canonicalized, refused if inside the tree; TMPDIR/MPLCONFIGDIR/PIP_CACHE_DIR redirected into scratch; `PYTHONDONTWRITEBYTECODE=1`), reruns `code/01_fetch_and_analyze.py` and `code/make_figures.py` there, compares headline counts to the committed `results/summary.json` snapshot (MATCH/DRIFT reported, not failed — the registry is live), reruns the appendix census (`code/02_appendix_access_pointers.py`) into scratch and compares its era-split cells to `results/appendix_aggregates.json` (MATCH/DRIFT reported), and ends with `REPRODUCE_STATUS=FULL`. Analysis is Python 3 standard library only (verified on Python 3.12.3); the figure script needs the pinned `matplotlib==3.6.3` in `requirements.txt`, installed into a scratch venv only if that exact pin is not already importable (never bare pip). Nothing is written into the package tree by a reproduce run.

## Data provenance
ClinicalTrials.gov (U.S. National Library of Medicine) public registry data via API v2, snapshot 2026-12-30 (committed aggregates: 2026-12-30T10:01:54Z rerun; original census 2026-12-30T09:32:22Z, identical counts). Aggregates only; no row-level data shipped (`data/README.txt` is a provenance note only). Registry content is not relicensed by this record; attribution to ClinicalTrials.gov / U.S. National Library of Medicine.

## AI-use disclosure
This record was produced with AI assistance (candidate generation, novelty search, code, analysis, figure, and drafting) under human direction, within an AI-assisted research programme. Numbers were computed by the shipped script from the public API, hand-checked as described, and independently rerun within the programme with an exact aggregate match. Not peer reviewed. Preliminary status and all caveats above are part of the record and must travel with any citation.

## How to cite
Patil, T. After completion and posted results, many trials still have no resolved IPD-sharing statement on record (Preliminary record, AI-assisted, not peer reviewed), biology-research-records, snapshot 2026-12-30. Cite the version/commit you read; no DOI assigned. Quote ABSENT and UNDECIDED separately with their denominators, and do not cite as non-compliance or as evidence about actual data sharing.

## License
Code: MIT (`LICENSE-MIT`). Notes/figures/derived aggregates: CC BY 4.0 (`LICENSE-CC-BY-4.0`). ClinicalTrials.gov registry content (U.S. National Library of Medicine, API v2, snapshot 2026-12-30) is third-party source data, remains under its own terms, and is explicitly **not relicensed** by either license — see the scope preambles in both license files.

## Layout
- `README.md` — this record (caveats first)
- `CHANGELOG.md` — status/version log
- `code/01_fetch_and_analyze.py` — census + attack checks + hand-check (kill criteria and definitions in docstring); aggregates only
- `code/02_appendix_access_pointers.py` — appendix census (IPD = YES completed, era-split; AvailIPD fields requested; fetched = totalCount = unique-NCT asserted); aggregates only
- `code/make_figures.py` — figure from `results/summary.json` (ABSENT/UNDECIDED separate bars)
- `results/summary.json` — committed aggregate snapshot; `results/tables.csv` — flat aggregate strata (ABSENT/UNDECIDED separate columns); `results/handcheck_sample_ncts.json` — seeded hand-check trace (public NCT IDs); `results/appendix_aggregates.json` — appendix era × sponsor aggregates (pooled ≤2020 Available-IPD rate flagged artifact in README; era-split rows citable)
- `figures/fig1_ipd_unresolved_split.png` — figure; alt text in Plain-language summary, checked value-by-value against the snapshot
- `data/README.txt` — provenance note only, no row-level data
- `reproduce.sh`, `requirements.txt` — scratch-outside-tree reproduction
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0` — licenses with registry carve-out
