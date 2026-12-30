# Sponsor restrictions on PI publication rights in results-posted trials (2018–2024) are common — and mostly filed as "Other"

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — not peer reviewed. AI-assisted record. Settled/Preliminary status does not transfer from other records in this programme.

>  **Read before citing.** Citable claim: among interventional ClinicalTrials.gov records with results first posted 2018–2024 and at least one principal investigator (PI, lead investigator) who was not a sponsor employee (`piSponsorEmployee=false`, i.e. not all PIs were sponsor employees; restrictive-agreement field known), **13,711/25,880 (53.0%)** reported an agreement with at least one non-employee PI restricting PI discussion/publication of results after trial completion, and **9,231/13,711 (67.3%)** of those records classified the most restrictive such agreement only as "OTHER" (snapshot 2026-12-30, Preliminary, not peer reviewed). Do not quote this as suppression, censorship, or proof any publication was delayed: the bounded LTE60/GT60 categories alone account for 2,673/13,711 (19.5%) of restrictions, and OTHER includes bounded clauses the category cannot express. No priority claim: this field was characterised in a 2009 ClinicalTrials.gov poster (n=594) and Stretton et al. (2016; n=388), and Chen, Wang & Zhang (2026 working paper) analyse embargo clauses in >18,000 U.S. industry-sponsored trials; in searches documented 2026-12-30 we found no all-sponsor-class census of results posted 2018–2024 reporting the OTHER-category share by sponsor class — a search-bounded statement, not proof of firstness.

## Contents
- [Plain-language summary](#plain-language-summary)
- [Headline results](#headline-results)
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
- [Repository layout](#repository-layout)

## Plain-language summary
When trial results are posted on ClinicalTrials.gov, the record says whether the sponsor had an agreement limiting what investigators who are not sponsor employees may discuss or publish. In about half of interventional ClinicalTrials.gov trials with results first posted 2018–2024 and at least one PI who was not a sponsor employee (13,711/25,880, 53.0%), the record reports an agreement restricting that PI's discussion or publication of results after trial completion. For two-thirds of those records (9,231/13,711, 67.3%), the registry category for the most restrictive agreement is just "Other," so a reader cannot tell a bounded review-plus-confidential-removal clause from a multi-site-first or sponsor-consent clause without reading free text (a pure ≤60-day embargo with no required changes should be coded LTE60, not OTHER). Within the same denominator, industry lead sponsors report restrictions in 79.7% (12,447/15,625) vs 7.4% (660/8,873) for lead-sponsor class OTHER.

![Bar chart, Preliminary: restrictive agreements by sponsor class — Industry 79.7%, Network 60.5%, NIH 52.8%, Other 7.4%, Federal 2.8%; ≥1 non-employee PI, results posted 2018–2024, denominator n=25,880, bars cover 25,800 (3 small classes omitted)](figures/fig1_by_sponsor.png)

*Figure 1 (Preliminary). Share of trials with a restrictive sponsor agreement, by lead-sponsor class, among trials with ≥1 non-employee PI with results first posted 2018–2024. Bar values: Industry 79.7%, Network 60.5%, NIH 52.8%, Other class 7.4%, Federal 2.8%. Denominators for each bar are in the sponsor-class table under Headline results. Three small classes are omitted from the figure: other government (n=56), individual (n=17), and unknown (n=7); see the table.*

## Headline results
Snapshot 2026-12-30 (API v2; snapshot_utc in `results/summary.json`). Denominator: interventional, results first posted 2018–2024, `piSponsorEmployee=false` (not all PIs sponsor employees), restrictive-agreement field known. Records where all PIs were sponsor employees (10,967 of 36,847 eligible; the restriction questions are skipped for these, so their restrictive status is structurally absent) are excluded from the denominator; only their count is in `results/summary.json`. The certainAgreement object was present for all 36,847 eligible records and piSponsorEmployee/restrictiveAgreement were known for all 25,880 denominator records; restriction type was missing for 1,807/13,711 (13.2%) of restrictive records.

| Measure | n/N | % |
|---|---:|---:|
| Restrictive agreement | 13,711/25,880 | 53.0% |
| …classified OTHER | 9,231/13,711 | 67.3% |
| …only restriction is review + embargo ≤60 days, no required changes/extension (LTE60) | 1,331/13,711 | 9.7% |
| …only restriction is review + embargo >60–180 days, no required changes/extension (GT60) | 1,342/13,711 | 9.8% |
| …restrictive, type missing | 1,807/13,711 | 13.2% |

By sponsor class:

| Sponsor class | Restrictive n/N | % restrictive | "OTHER" share of its restrictions |
|---|---:|---:|---:|
| Industry | 12,447/15,625 | 79.7% | 71.5% |
| Network | 178/294 | 60.5% | 46.6% |
| NIH | 399/756 | 52.8% | 7.8% (mostly embargo ≤60 days) |
| Other class (heterogeneous) | 660/8,873 | 7.4% | 31.5% |
| Federal | 7/252 | 2.8% | 71.4% |
| Other government | 11/56 | 19.6% | 45.5% |
| Individual † | 2/17 | 11.8% | 0.0% |
| Unknown † | 7/7 | 100.0% | 0.0% |

† Very small classes; do not quote these percentages. Other government (n=56) and Federal restrictive n=7 are also small-numerator rows; quote only with n/N. Registry codes for these classes (INDUSTRY, NETWORK, NIH, OTHER, FED, OTHER_GOV, INDIV, UNKNOWN) are used in `results/by_sponsor_class.csv`.

By results-first-posted period (not when the trial ran or the agreement was signed; sponsor-mix/composition changes confound any trend reading): 55.3% restrictive (2018–2020, 6,430/11,638) and 51.1% (2021–2024, 7,281/14,242). OTHER share of restrictions was 69.9% and 65.1% respectively, but missing restriction type rose 9.3% (596/6,430) to 16.6% (1,211/7,281); among restrictions with a type, OTHER share was 77.0% and 78.0% — the apparent OTHER decline is a missing-type artifact, not evidence opacity improved. Differential missing type also affects sponsor OTHER shares (OTHER class 28.5% of its restrictions vs NIH 2.3%, NETWORK 2.2%, INDUSTRY 12.9%). Secondary, same denominator definition, other results-posted periods: ≤2012 4,880/6,130 (79.6%), 2013–2017 9,125/15,264 (59.8%), 2025–snapshot 3,684/8,102 (45.5%, incomplete period including partial 2026). Not a causal trend.

OTHER free text (denominator for every % below: all 9,231 OTHER records, including 665 with no text; 8,566 with text; regex keyword coding, categories overlap, false positives and negatives both possible — keyword mentions, not hand-coded clause types): mentions confidential/proprietary/trade-secret 41.7%; mentions until/delay/defer/postpone/embargo 46.0%; mentions a day count 40.7% (per-mention median 60 days across 4,899 mentions, 95.1% of mentions ≤90 days); mentions multi-site/consortium/primary- or joint-publication terms 32.1%; mentions modify/amend/change/delete terms 19.2%; mentions consent/approval/permission terms 16.5%; mentions a month count 15.6%. 19.9% (1,838/9,231) match a narrow keyword heuristic (a day mention, all day mentions ≤90, and no multi-site/consent/content-change/committee keyword; confidential/delay/month language may still be present, and no-text records cannot match). Non-matching does **not** imply a harsher-than-90-day clause. Hand-coding validation (n=240 seeded OTHER records, single AI coder, blind to per-record regex output; see Pending gates): multi-site/primary-first precision 97.7%, recall 68.9% (hand-coded ≈47.1% of OTHER vs keyword 32.1%); delay/temporal precision 100%, recall 64.3% (semantic ≈70.3% vs keyword 46.0%); consent precision 84.8%/recall 83.0%; content-change precision 82.7%/recall 71.7% (false positives were "cannot require changes" negations); plain-≤90 heuristic precision only 14.6%, recall 46.2%, hand-coded plain-only ≈5.0% [3.0, 8.4] of OTHER — the 19.9% is a regex-match rate, not a plain-clause share.

Hand-check: a seeded sample of 30 OTHER records (NCT IDs in `results/handcheck_sample_ncts.json`, public registry identifiers; 28 industry, 2 OTHER class) was re-fetched in full and certainAgreement fields matched the census extract in 30/30 cases (60/60 cumulative with an independent 30-record re-fetch at publish audit); this checks extract consistency, not the underlying agreements. An independent full census re-run at publish audit reproduced every headline exactly (fetched = 81,671; denominator 25,880; restrictive 13,711; OTHER 9,231).

## What this does and does not show
Shows: prevalence and registry-category opacity of reported publication restrictions, with a large sponsor-class gradient, in results-posted trials.
Does not show: that any result was suppressed or delayed; that restrictions are improper (bounded embargo, patent filing, confidential-information removal, and multi-site-first rules can be legitimate); restrictions in trials that never posted results (survivorship: denominator is results-posters only); the actual contract text beyond the registry summary.

## Methods
Exact query: `GET https://clinicaltrials.gov/api/v2/studies?format=json&filter.advanced=AREA[HasResults]true&pageSize=1000&countTotal=true&fields=NCTId,StudyType,LeadSponsorClass,ResultsFirstPostDate,Phase,EnrollmentCount,AgreementPISponsorEmployee,AgreementRestrictiveAgreement,AgreementRestrictionType,AgreementOtherDetails`, paginated by `nextPageToken`. Assertions: fetched = totalCount = 81,671; unique NCTs = fetched. No contact information fetched. Records with missing/unparseable resultsFirstPostDate are excluded from period denominators (count not reported). Aggregates plus a 30-record public-identifier sample (NCT ID, sponsor class, results year) shipped; OTHER free text is coded by regex in-script and not redistributed.
Kill criteria (restrictive <10% with OTHER <25%; field missing >40%; ≥90% plain ≤90-day OTHER; flat sponsor/era structure): (a)–(c) are evaluated in code (`kill_checks`, none triggered; (c) via the keyword heuristic above, not hand-coding) and (d) was assessed from the stratified tables, not in code.

## Limits
- Registry summary ≠ contract; some OTHER texts mention short day counts alongside other terms; whether these are miscoded or correctly OTHER (short embargo plus additional rights) cannot be determined from aggregates. 665 OTHER records have no text. Regex shares are approximate keyword-mention rates with unknown error direction, not hand-coded truth and not lower bounds; hand-coding validation above quantifies several categories (single AI coder, no inter-rater check).
- Sponsor class is lead-sponsor class, not funder; OTHER is heterogeneous.
- Results-posted survivorship and era composition (sponsor mix, FDAAA Final Rule) confound trend reading.
- "Most restrictive agreement" is what the field asks for when agreements vary; per-PI variation is invisible.
- Independent re-run, claims audit, novelty recheck, and hand-coding validation were done at publish audit (2026-12-30) within the same AI-assisted programme, not external peer review — hence Preliminary. Remaining: human second coder for hand-coding, external review.

## Prior work
- [2009 ClinicalTrials.gov Certain Agreements poster (PDF)](https://cdn.clinicaltrials.gov/documents/publications/ctgov-Certain-Agreements-2009-Poster-508.pdf) (n=594; 415/513 = 81% restricted among non-employee-PI studies, 308/415 = 74% OTHER; population and era differ from this census, figures not directly comparable)
- Stretton et al. (2016), "Sponsor-imposed publication restrictions disclosed on ClinicalTrials.gov," *Accountability in Research* 23(2):67–78, doi:10.1080/08989621.2015.1020375 (2012 import, eligible n=388, 92.5% industry, 80.7% restricted, GPP2-consistency coding). https://hmns.uq.edu.au/profile/1343/karen-woolley
- Chen, Wang & Zhang (2026 working paper, SSRN 6485602), "Disclosure Control as a Real Option": AACT 2007–2023, Phase 2+, industry-sponsor-only, results-disclosed with external PIs, >18,000 U.S. trials, embargo prevalence ~72–75% vs this record's industry 79.7% (different denominator/era — consistency, not first measurement); no OTHER/LTE60/GT60 breakdown or non-industry classes. https://event.olin.washu.edu/washu-2nd-annual-conference-economics-finance-healthcare-medicine
- Tomonaga/Kasenda et al. (2016), *PLoS Medicine* 13(6):e1002046 (647 industry-involved RCT protocols; 86.2% of publication agreements gave industry disapprove/review rights). https://pmc.ncbi.nlm.nih.gov/articles/PMC4924795/
- [Paludan-Müller et al. (2021), adjacent publication-rights literature](https://link.springer.com/article/10.1186/s12910-021-00681-9)
- [Certain Agreements field definitions (PDF, reginfo.gov)](https://www.reginfo.gov/public/do/DownloadDocument?objectID=9952201)
Search-bounded novelty: no all-sponsor-class census of results posted 2018–2024 reporting the OTHER-category share by sponsor class was found in searches documented 2026-12-30 (including "embargo clause" synonyms, which surfaced Chen et al.). Not proof of firstness.

## Pending gates
Done at publish audit: independent full re-run exact, claims audit, novelty recheck, hand-coding validation n=240 + committee enrichment. Remaining for Settled: human second coder, external review, logged promotion — not claimed here.

## Reproduction
`./reproduce.sh` — fetches live API data into a scratch directory outside this package tree (the script prints the scratch path; set `OPENBIOLOGY_SCRATCH` to choose it), reruns `code/01_fetch_and_analyze.py` there so the shipped `results/` are not overwritten, compares headline counts to the shipped `results/summary.json` (MATCH/DRIFT; the registry grows daily so small drift is expected), rebuilds the figure in scratch with `code/make_figures.py`, and prints `REPRODUCE_STATUS=FULL` on completion. Needs Python 3 and an internet connection. The analysis uses the Python 3 standard library only; the figure script needs matplotlib (see `requirements.txt`).

## Data provenance
ClinicalTrials.gov (U.S. National Library of Medicine) public registry data via API v2, snapshot 2026-12-30. Registry content is not relicensed by this record; attribution to ClinicalTrials.gov.

## AI-use disclosure
This record was produced with substantial AI assistance (candidate generation, code, drafting; Muse agents directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. Numbers were computed by the shipped script from the public API and hand-checked as described. Not peer reviewed.

## How to cite
Patil, T. Sponsor restrictions on PI publication rights in results-posted trials (2018–2024) are common — and mostly filed as "Other" (Preliminary record, AI-assisted, not peer reviewed), biology-research-records, snapshot 2026-12-30. Cite the version/commit you read; no DOI assigned.

## License
Code: MIT (`LICENSE-MIT`). Notes/figures/aggregates: CC BY 4.0 (`LICENSE-CC-BY-4.0`). ClinicalTrials.gov registry content remains under its own terms and is not relicensed.

## Repository layout
- `README.md` — this record. `CHANGELOG.md` — status and change history.
- `code/01_fetch_and_analyze.py` — fetches the ClinicalTrials.gov API v2 census and writes the aggregate results. `code/make_figures.py` — rebuilds Figure 1 from `results/summary.json`.
- `results/summary.json` — headline counts and breakdowns. `results/by_sponsor_class.csv` and `results/by_era.csv` — the same breakdowns as tables. `results/handcheck_sample_ncts.json` — the 30 public NCT identifiers in the hand-check sample.
- `figures/fig1_by_sponsor.png` — Figure 1. `data/README.txt` — why no row-level data ship.
- `reproduce.sh`, `requirements.txt` — reproduction entry point and the one pinned dependency (matplotlib, figure only).
- `LICENSE-MIT` (code), `LICENSE-CC-BY-4.0` (notes, figure, aggregates).

Codes used in the results files: `LTE60` = embargo of 60 days or less; `GT60` = embargo over 60 days (the registry band is >60–180 days); `OTHER` = restriction type filed only as "Other"; `MISSING_TYPE` = restrictive agreement with no type recorded. In the CSVs, `denominator` is the ≥1-non-employee-PI trial count for the row, `restrictive` the count with a restrictive agreement, and `other`/`lte60`/`gt60`/`missing_type` the counts of each restriction type (or missing type) among those; they sum to `restrictive`.
