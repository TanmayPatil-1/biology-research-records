Source: ClinicalTrials.gov API v2 pull, 2026-12-29T22:26Z (891 deduped
interventional semaglutide/tirzepatide records; see ../FUNNEL.md and
../results/pull_metadata.json).

Raw/frozen registry extracts are NOT redistributed in this repository.
What ships instead is derived data for the 56 included trials (plus the
6 BMI-broad sensitivity trials): row-level derived tables and the
derived inputs needed to rerun the extraction offline — see the last
paragraphs. Withheld are the full raw API responses and the all-pulled
input tables covering all 891 deduped records. Removed from this
folder:
  raw_semaglutide_2026-12-29.json.gz  (4,086,700 bytes,
    sha256 8974c9b27f54bcad947553f94d636b0f40e3b73c3c3c153e056e0d99598f9d39)
  raw_tirzepatide_2026-12-29.json.gz  (1,621,196 bytes,
    sha256 00cf4c2bc929736c610fdfd769922ae84ae9ed334dcc3a4f7575e8acfceb7cfe)
  outcomes_all_pulled.csv             (3,708,294 bytes,
    sha256 dff1ad5a720f8face87576c585c3640930696a740ecc54d049d123355bc35ac7)
  trials_all_pulled.csv               (429,490 bytes,
    sha256 2b36f085ee3874c11e21e4cc0194fa02d59461fdd8e125d1b9c7d971433ed1ba)
The hashes identify the exact frozen files the committed results were
computed from; they are provenance, not a download. The shipped derived
inputs below were extracted from those exact frozen files (hashes
re-verified before extraction, 2026-12-29).

Selection-replay aggregates DO ship (public NCT identifiers + reason
codes only, in ../results/): funnel_records.csv (891-row disposition
with per-record exclusion step/reason), funnel_step_survivors.csv
(per-step survivor NCT lists, steps 0-8), funnel_exclusion_counts.csv
(per-step/per-reason counts), and funnel_exclusion_audit_sample.csv
(54 sampled exclusions + 4 included adjudication controls rechecked
against the live registry, 54/54 and 4/4 agreement; see ../FUNNEL.md).
Regeneration: ../code/04_funnel_lists.py from trials_all_pulled.csv.

Offline rerun boundary: `bash ../reproduce.sh` reruns the dual
extraction (both passes, including Pass A over outcome descriptions),
adjudication, headline/sensitivity tables, age classification, summary
tables and the figure from the shipped derived inputs, regenerating
../results/ byte-identically. It does NOT rerun the 891-record funnel
or the selection of the 56 included and 6 BMI-broad trials from raw
payloads; that needs the withheld all-pulled tables or a live
re-pull. The shipped funnel lists above do make which records were
excluded at each step, and why, auditable offline and spot-checkable
against the live registry.

To re-download/rebuild the withheld files from the public source, run
../code/01_rebuild_funnel.py (or `bash ../reproduce.sh --live`), which
queries the public ClinicalTrials.gov API v2
(https://clinicaltrials.gov/api/v2/studies) for interventional
semaglutide and tirzepatide studies with no condition filter at query
stage, and regenerates the raw gzipped responses and the
*_all_pulled.csv input tables in scratch outside this package tree
(never in this folder, which holds only the shipped derived inputs;
$OPENBIOLOGY_SCRATCH or $RECORD_SCRATCH if set, else a temp-dir
folder; reproduce.sh --live uses a fresh temp dir and deletes it
on exit). A fresh pull will differ from the frozen 2026-12-29
record as the registry changes, so regenerated inputs will not
reproduce the committed results byte-for-byte.

Kept here:
  included.csv (104,701 bytes) — derived row-level 56-trial included
    input table (parsed registry fields for the included trials,
    including eligibility-criteria text truncated to 2,000 characters;
    no contact fields).
  outcomes_included56.csv (373,254 bytes) — all 1,211 primary/
    secondary/other outcome rows for the 56 included trials
    (nct, kind, measure, description, timeframe), i.e. the Pass A
    measure+description text, in frozen-extract order.
  bmi_broad_extra_trials.csv (3,345 bytes) — parsed registry fields
    for the 6 BMI>=27-eligibility sensitivity trials (n=62 denominator;
    selection rule in ../FUNNEL.md and ../code/02_dual_extract.py).
  outcomes_bmi_broad_extra.csv (24,571 bytes) — their 104 outcome rows,
    same columns as outcomes_included56.csv.
  age_baseline_inputs.csv (5,919 bytes) — flattened baseline
    age/denominator measures for the 56 trials (group, measure/class/
    category titles, value, spread; one has_results=False row per
    trial without posted results), sufficient to rerun the %>=65
    extractability classification.
Kept in ../results/: derived row-level tables for the same 56 trials
(trials_adjudicated.csv, included56_list.csv, included55_list.csv,
age_extraction.csv), row-level outcome tables (outcomes_dual_extract.csv,
1,211 outcome rows; outcome_hits_all.csv; dual_extract_discordances.csv),
and aggregate summary tables (funnel.csv, headline_and_sensitivities.csv,
era_trend.csv, dual_extract_agreement.csv) — together, the tables every
README number traces to (see ../TRACEABILITY.md).
Registry data are public trial records (no participant-level data, no
contact fields). Source: ClinicalTrials.gov, a United States Government
database (National Library of Medicine, NIH), under its Terms and
Conditions (https://clinicaltrials.gov/about-site/terms-conditions);
registry content reproduced here is not relicensed under this package's
MIT / CC BY 4.0 licenses (see ../README.md, Licence). Frozen snapshot
pulled 2026-12-29T22:26Z; not kept current — check ClinicalTrials.gov for
current records. Modifications: trial selection by the funnel in
../FUNNEL.md, field selection/flattening, eligibility text truncated to
2,000 characters, contact fields excluded, authored derived columns and
aggregates added; no registry values altered.

SHA-256 of shipped derived inputs (this folder):
  included.csv (104,701 bytes,
    sha256 924d6fce9f18344f7cba41f4d356296a975f7445e20d9b5435ac23226793246d)
  outcomes_included56.csv (373,254 bytes,
    sha256 bf00d7183067bd2c35abaa7ac7ab43786a467a01f98c4098e3b44afb149136e2)
  bmi_broad_extra_trials.csv (3,345 bytes,
    sha256 13e1c7a5b9a213812abcc90f60b1bc4d66d80d894c68f323d39edb009dd6c7e5)
  outcomes_bmi_broad_extra.csv (24,571 bytes,
    sha256 2dfe6ed7f4149172989bafd5f087a27ca8d0874ad07241feb829a8f8732c8a27)
  age_baseline_inputs.csv (5,919 bytes,
    sha256 21e94aaac2be56c5b4663b77637fabfeb0c362c24acbc2eac7820fcd3652c1c2)
SHA-256 of shipped funnel-list files (../results/, ../code/):
  ../results/funnel_records.csv (53,952 bytes,
    sha256 5944e6be0834fcfaececd18e539e428b96f0140001f1f988f50fdd390f9d57f1)
  ../results/funnel_step_survivors.csv (48,995 bytes,
    sha256 f494462badf35d217adc70139316a74f108f801af905691e5c425e2371f397be)
  ../results/funnel_exclusion_counts.csv (2,719 bytes,
    sha256 7058fe9a4d8e9007792ab648a04667c3a4adf5d4b17f48389f41835cc9a46c7d)
  ../results/funnel_exclusion_audit_sample.csv (7,833 bytes,
    sha256 cf455ed5844b3303aa2d724fbf64eeff9d1a412a9a5a4a7ca90d0b309e90128d)
  ../code/04_funnel_lists.py (6,000 bytes,
    sha256 11848fea925a677d66fc789070c72ccca163b46179acc8ca904410aa2f6e28c7)
