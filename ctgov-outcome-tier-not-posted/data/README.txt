Provenance only. No row-level data are shipped in this
package, and none belong in this directory.

Source: ClinicalTrials.gov API v2
(https://clinicaltrials.gov/api/v2/studies),
snapshot 2026-12-30.
Query: filter.advanced =
  AREA[HasResults]true AND AREA[StudyType]INTERVENTIONAL
Fields fetched: NCTId, LeadSponsorClass, OverallStatus,
Phase, ResultsFirstPostDate, CompletionDate,
OutcomeMeasureType, OutcomeMeasureReportingStatus,
OutcomeMeasureAnticipatedPostingDate.
Universe: 76,903 interventional trials with posted
results. Aggregates were computed in memory; raw downloads
and hand-coding dumps (with identifiers) were deleted
after coding and are never written into this package.
Reproduction downloads go to scratch outside the package
tree (see reproduce.sh). Registry data remain under the
ClinicalTrials.gov Terms and Conditions
(https://clinicaltrials.gov/about-site/terms-conditions)
and are not relicensed here.
