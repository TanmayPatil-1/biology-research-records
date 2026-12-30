Provenance: ClinicalTrials.gov API v2 (https://clinicaltrials.gov/api/v2/studies),
snapshot 2026-12-30.
Query, fields, and definitions are in ../README.md (Methods) and in
../code/01_fetch_and_analyze.py, which is the authoritative record.

No raw or row-level registry data are shipped in this package: results/
contains aggregates only (summary.json, tables.csv). reproduce.sh
re-downloads from the live registry into scratch space outside the
package tree; anything it writes there is a local reproduction artifact,
not part of this package, and is deleted with the scratch directory when
reproduce.sh created it.

The census code's optional --hand-sample flag writes registry titles and
summaries for manual coding. That file is not shipped, reproduce.sh does
not use the flag, and anyone who generates such a file should keep it
outside the package tree and delete it after coding.

Registry content remains under the ClinicalTrials.gov Terms and
Conditions (https://clinicaltrials.gov/about-site/terms-conditions)
and is not relicensed here; see ../LICENSE-MIT and
../LICENSE-CC-BY-4.0 for the carve-out.
