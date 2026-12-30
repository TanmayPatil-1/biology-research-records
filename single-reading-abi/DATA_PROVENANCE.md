# Data provenance — single-reading ABI

All inputs are CDC/NCHS NHANES public-use files plus the NCHS public-use
linked mortality file, downloaded 2026-12-29. **No raw or participant-level
data are included in this record** — code, aggregate results, and figures
only. Run `python3 code/download_nhanes.py` (or `bash reproduce.sh`) to fetch
everything from CDC/NCHS public URLs, no account: XPT files from
`https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<year>/DataFiles/<file>.xpt`
(years 1999/2001/2003) and the three linked-mortality `.dat` files from
`https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/`
(e.g. `.../NHANES_1999_2000_MORT_2019_PUBLIC.dat`; verified publicly
fetchable, HTTP 200, no credentials, 2026-12-29). Mortality downloads are
fixed-width-validated (SEQN/ELIGSTAT/MORTSTAT layout, record count) and
written atomically. On failure it does not stop the whole reproduction:
it warns clearly, prints the manual fallback (download that file from
the same URL in a browser, place it in `<scratch>/data_cycle2/`, re-run with
`OPENBIOLOGY_SCRATCH` set to that scratch folder), and the
run continues with everything that does not need mortality data,
writing `_no_mortality`-suffixed outputs and leaving the committed full
results and mortality figure untouched. Mortality numbers are only
regenerated once all three files are present. Such a partial run
exits 3 (`REPRODUCE_STATUS=PARTIAL`), not 0 — exit 0 means the full
record, mortality included, was regenerated (see README
"Exit-status contract"). Follow NCHS acknowledgment and data-use guidance:
statistical reporting/analysis only, no attempt to identify participants
(<https://www.cdc.gov/nchs/policy/data-user-agreement.html>; LMF page
<https://www.cdc.gov/nchs/data-linkage/mortality-public.htm>). Suggested
citation: National Center for Health Statistics, Division of Analysis and
Epidemiology. Continuous NHANES Public-use Linked Mortality Files, 2019.
Hyattsville, Maryland. doi:10.15620/cdc:117142.

## Files to place in `<scratch>/data/` (first + second analysis versions)

Raw files live in scratch outside this package tree
(`$OPENBIOLOGY_SCRATCH`, else `$RECORD_SCRATCH`, else a temp-dir
folder; `reproduce.sh` uses a fresh temp dir and deletes it on exit).
`data/`, `data_cycle2/`, and `data_extra/` below are subfolders of
that scratch directory; the in-package folders of those names hold
only `.gitkeep` placeholders.

`LEXABPI.xpt` (1999–2000 ABI), `LEXAB_B.xpt`, `LEXAB_C.xpt`;
`DEMO.xpt`, `DEMO_B.xpt`, `DEMO_C.xpt`.

## Files to place in `<scratch>/data_cycle2/` (second version: covariates + mortality)

`DIQ.xpt`, `DIQ_B.xpt`, `DIQ_C.xpt` (diabetes);
`LAB18.xpt`, `L40_B.xpt`, `L40_C.xpt` (creatinine);
`LAB10.xpt`, `L10_B.xpt`, `L10_C.xpt` (HbA1c);
`NHANES_1999_2000_MORT_2019_PUBLIC.dat` (487,666 bytes, 9,965 records),
`NHANES_2001_2002_MORT_2019_PUBLIC.dat` (540,362 bytes, 11,039 records),
`NHANES_2003_2004_MORT_2019_PUBLIC.dat` (495,722 bytes, 10,122 records)
(NCHS 2019 public-use linked mortality, follow-up through 2019-12-31;
fixed-width SEQN / ELIGSTAT / MORTSTAT / UCOD_LEADING / PERMTH_EXM;
auto-downloaded and validated by `code/download_nhanes.py` — sizes/counts
as fetched 2026-12-29, for eyeball verification).

## Files to place in `<scratch>/data_extra/` (appendix robustness only)

`BMX.xpt`, `BMX_B.xpt`, `BMX_C.xpt` (BMI);
`SMQ.xpt`, `SMQ_B.xpt`, `SMQ_C.xpt` (smoking);
`BPQ.xpt`, `BPQ_B.xpt`, `BPQ_C.xpt` (hypertension).

## References for provenance/novelty context

- ABI codebook: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2003/DataFiles/LEXAB_C.htm
- Selvin & Erlinger, Circulation 2004: https://pubmed.ncbi.nlm.nih.gov/15262830/
- NHANES 1999–2004 PAD prevalence: https://pmc.ncbi.nlm.nih.gov/articles/PMC4436703/
- Look AHEAD ABI measurement study: https://pmc.ncbi.nlm.nih.gov/articles/PMC2713116/
- Linked mortality file description: https://cdc.gov/nchs/data/datalinkage/public-use-linked-mortality-file-description.Pdf

## Sample accounting

Age ≥40 in ABI files: 9,145. Duplicate protocol, both legs complete,
ages 40–59: n = 2,721 (core; mortality-eligible 2,715; 407 deaths,
104 CVD — mortality is exploratory appendix material, see README
Scope partition). Age ≥60 single-reading, both legs: n = 3,406
(exploratory-appendix transport denominator, canonical;
3,405 = protocol-ABI variant via provided mean vars in the first
version, one person missing mean vars; mortality-eligible n = 3,402 —
do not mix denominators; see README appendix).
