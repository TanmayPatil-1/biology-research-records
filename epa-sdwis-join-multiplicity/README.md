# EPA SDWIS join multiplicity (Preliminary): counting file rows overstates drinking-water violations about 2.9× in the 2026Q3 file, unevenly by state, type, era, and system size

**Status: Preliminary descriptive record. Not peer reviewed. Aggregates only. No raw EPA records redistributed.**

## Plain summary

EPA's public drinking-water file `SDWA_VIOLATIONS_ENFORCEMENT.csv`
(ECHO bulk download; SDWIS = Safe Drinking Water Information System,
ECHO = Enforcement and Compliance History Online) is a violation ×
enforcement join. One row is not one violation. If you count rows,
you overstate violations, and by how much depends on where and what
you count, so comparisons built on row counts partly compare
recording and enforcement practice.

This is a join artifact, not EPA miscounting violations: nothing
here shows EPA publishing row counts as violation counts, and EPA's
own reporting separates violations from enforcement actions. The trap
is for reusers of the row-level file. The fix is deduplication on the correct key
(`PWSID`, `VIOLATION_ID`) — `VIOLATION_ID` alone is not unique — and
excluding rows whose `VIOLATION_ID` is blank.

## Headline numbers (fresh pull 2026-12-30, 2026Q3 vintage)

- 15,550,611 file rows. Of these, 1,005,694 (6.5%) have a blank
  `VIOLATION_ID`, blank violation category, and blank enforcement
  category: enforcement-only rows carrying no violation, spread over
  130,614 systems (all 1,005,694 carry an `ENFORCEMENT_ID`,
  enforcement date and action type; only the enforcement category is
  blank — audit tally, 2026-12-30). A further 495,169 rows carry a violation but no
  enforcement category.
- Unique (`PWSID`, `VIOLATION_ID`) violations: **5,417,898**
  (`PWSID` = public water system ID). Rows-with-ID per violation:
  **2.68** (+168%). Naive all-rows per unique violation: **2.87**
  (+187%). Median 2 rows per violation, max 90, 69.9% of violations
  are multi-row.
- Correction to an earlier internal estimate: it treated the blank key as one
  violation per system, giving 5,548,512 "unique" and 2.80×. That
  count replicates exactly here as the blank-key-compatible figure, but
  130,614 of those are blank-key pseudo-violations, not violations.
  Florida illustrates it: 312,626 rows → 117,823 unique violations
  (2.65 naive, 2.02 excluding blank rows), matching an independent
  published Florida analysis that deduplicated the same file.
- By state/territory (61 with ≥1,000 unique violations, state = PWSID
  prefix): naive factor ranges **1.18× (MP) to 5.25× (RI)**;
  excluding blank rows, 1.08×–5.04×. Focal states (naive / excl.
  blank): FL 2.65/2.02, TX 3.63/3.26, OH 3.47/3.38, CA 1.72/1.63.
  (Envirofacts full-state factors from an earlier check — FL 5.52, TX 3.39, OH 3.38,
  CA 2.02 — are a different view/scope; see caveats.)
- By category (rows-with-ID per violation; MCL = maximum contaminant
  level, MRDL = maximum residual disinfectant level, TT = treatment
  technique, MON = monitoring, MR = monitoring/reporting,
  RPT = reporting): MCL 3.66, MRDL 3.53, TT 3.07, MON 2.98, MR 2.64,
  RPT 2.61, Other 1.95. Health-based
  violations: 3.54× vs 2.58× non-health-based, so row counting
  overstates the health-based share: 13.79% of rows-with-ID vs
  10.46% of unique violations (+3.33 percentage points).
- By era (noncompliance begin): pre-1990 1.42×, 1990s 2.26×,
  2000s 2.88×, 2010–14 3.02×, 2015–19 3.01×, 2020–26 2.77×. This is
  not only a historical artifact: 2021+ state factors still range
  1.01×–4.30× (RI), and 2019+ up to 5.61× (MT).
- By current system size (population served in the same-vintage
  system file): ≤500: 2.68×, 501–3,300: 2.77×, 3,301–10,000: 2.79×,
  10,001–100,000: 2.45×, >100,000: 1.82×. By system type the factor
  is near-flat (CWS community water systems 2.67, TNCWS transient
  non-community 2.70, NTNCWS non-transient non-community 2.72).
- Category, violation code, and begin year are constant within every
  (PWSID, VIOLATION_ID) key (0 inconsistent rows), so deduplicated
  attribution is clean.


| Era (noncompliance begin) | Rows-with-ID per violation |
|---|---:|
| pre-1990 | 1.42× |
| 1990s | 2.26× |
| 2000s | 2.88× |
| 2010–14 | 3.02× |
| 2015–19 | 3.01× |
| 2020–26 | 2.77× |

![Three horizontal bar panels. Panel A: naive EPA SDWIS file rows per real
(deduplicated) violation by state/territory with at least 1,000 unique
violations, sorted ascending; values range from about 1.18 (MP) to 5.25
(RI), with most states between 2 and 4. A vertical line marks 1.0 (no
inflation). Panel B: rows-with-ID per violation by noncompliance-begin
era: pre-1990 1.42, 1990-1999 2.26, 2000-2009 2.88, 2010-2014 3.02,
2015-2019 3.01, 2020-2026 2.77. Panel C: rows-with-ID per violation by
current population-served bin: 500 or fewer 2.68, 501-3,300 2.77,
3,301-10,000 2.79, 10,001-100,000 2.45, over 100,000 1.82.](figures/fig1_inflation_by_state_era_size.png)

*Figure 1 (Preliminary). Inflation factor by state, era and system size.
Join artifact, not EPA miscounting. State table:
[table1_by_state.csv](results/table1_by_state.csv).*

Licenses: code MIT ([LICENSE-MIT](LICENSE-MIT)); text, figures and
aggregate results CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0));
EPA source data are public domain (see
[DATA_PROVENANCE.md](DATA_PROVENANCE.md)).

## Consequence: rankings and rates

Naive row-count state ranking vs deduplicated violation ranking
(61 states/territories): Spearman ρ (rank correlation) = 0.948, but individual states
move up to **15 places** (OR naive rank 21 vs deduplicated 6;
AZ 20 vs 7; MN 40 vs 51; CA and ID 10 places). Ranking by rate
(rows or violations per 1,000 currently-active systems, all-history
numerator — rank comparison only, not a present-day rate):
ρ = 0.905, shifts up to **18 places**. Percent inflation by state is
in `results/table1_by_state.csv` (`inflation_pct`, plus naive factor).
No constant correction factor exists; deduplication is the only fix.

## Does EPA documentation warn about this?

Audited 2026-12-30 ([table8](results/table8_documentation_audit.csv),
exact wording). Short answer: in the six EPA documentation sources
audited, the grain is inferable but never stated as a counting
warning.

- ECHO data dictionary: "Key fields uniquely identify the records
  within each file" and the bold key fields for this file include
  `ENFORCEMENT_ID` alongside `PWSID` + `VIOLATION_ID` — a careful
  reader can infer violation × enforcement grain. But no sentence
  says rows must not be counted as violations, `VIOLATION_ID` is
  defined only as "System-generated identifier for a violation" (no
  "unique only within PWSID"), and blank-`VIOLATION_ID` rows are not
  mentioned. Full-page search: "duplicate" 0 hits; "each row" occurs
  once, about the systems file, not this one.
- Envirofacts metadata calls `SDW_VIOL_ENFORCEMENT` "A summary table,
  containing the violations and enforcement actions for the different
  PWSs…" with no row-grain statement. The EPA download page and
  Envirofacts API docs give generic join guidance ("best to use
  tables that share an ID column") and nothing on join fan-out.

## Do published analyses fall into the trap?

Uptake census, n = 12 publicly accessible analyses/dashboards/
datasets found by web search on 2026-12-30 (convenience sample, not
a systematic census; [table9](results/table9_uptake_census.csv),
with URLs and evidence). The join mechanism and correct-key fix were
already documented by reusers (NRDC 2017; several 2026 dashboards
state it explicitly); what is new here is the national
quantification, the blank-ID census, and the heterogeneity/rank
consequences:

- 3 explicitly deduplicate (NRDC 2017 on the correct PWSID +
  Violation ID key; a 2026 Florida analysis explicitly excluding
  blank-violation rows; a republished dataset validating unique
  PWSID + violation_id).
- 2 are numerically consistent with deduplication despite silent
  methods (state totals match deduplicated magnitudes and exclude
  row counting).
- 1 is a probable row count, inferred not proven: a national
  2001–2024 analysis reporting 10,241,953 "violations" — roughly
  double the all-history unique total here — with enforcement-category
  shares that are row-level concepts and no stated deduplication.
  Source vintage/file may differ, so this is not claimed as proof.
- 5 are uncodable (methods silent, magnitudes not decisive) and 1
  uses a utility-year binary design that multiplicity does not
  inflate the same way.

Among the codable examples, deduplication is the norm; the
documented risk is concentrated in methods-silent dashboards and
rankings, where a reader cannot tell which unit was counted.

## Data and methods

Fresh pull 2026-12-30 from EPA ECHO
(https://echo.epa.gov/files/echodownloads/SDWA_latest_downloads.zip;
558,010,511 bytes; Last-Modified 2026-10-14; SHA-256
`4d92d5f4…dccb0`, full hash in `DATA_PROVENANCE.md`). The file is
byte-identical to an earlier pull the same week — same 2026Q3
vintage, exact replication, not a new quarter. Envirofacts row
counts re-checked the same day also match that pull exactly (4,725,176 total; FL 70,537).
Members used: `SDWA_VIOLATIONS_ENFORCEMENT.csv` and
`SDWA_PUB_WATER_SYSTEMS.csv` (434,757 systems incl. inactive).
EPA data are public domain under the EPA Standard Open Data License
(17 U.S.C. § 105); see `DATA_PROVENANCE.md`.

Pipeline (`code/01_analyze.py`): cut/sort/uniq extraction of nine
comma-free code/date fields (every line verified to split into
exactly 9 fields), grouped aggregation by (PWSID, VIOLATION_ID),
system size/type/activity joined from the system file. Figure from
aggregates (`code/02_make_figure.py`, alt text alongside).

## Files

- `results/summary.json` — headline census.
- `results/table1_by_state.csv` — state factors, inflation %, ranks,
  rates, recent-era factors, health-CWS 2015–24 check columns.
- `results/table2–7` — category, era, system size, system type,
  health flag, top violation codes.
- `results/table8_documentation_audit.csv`,
  `results/table9_uptake_census.csv`.
- `figures/fig1_inflation_by_state_era_size.png` + `fig1_alt.txt`.
- `code/`, `reproduce.sh`, `DATA_PROVENANCE.md`, licenses.

## Reproduce

```
bash reproduce.sh   # downloads the EPA zip, regenerates results + figure
```

EPA refreshes quarterly; a later vintage will differ from the numbers
above. The script prints the zip SHA-256 for comparison.

## Caveats

- Join artifact, not EPA miscounting: multiplicity partly reflects
  genuinely more enforcement activity. Never read a state's factor as
  water quality ("RI 5.25×" is about rows, not water).
- All-history factors mix decades of recording practice; era and
  recent-period slices are provided, but even 2021+ factors vary
  1.01×–4.30× by state.
- System size/type are current attributes from the 2026Q3 system
  file applied to historical violations; systems that changed size,
  type, or closed are classified as they appear now (inactive systems
  remain in the file; violations whose system has no row would fall
  in "unknown" — none did at size-bin level beyond the bins shown).
- State is the PWSID prefix (primacy agency), including tribal and
  territorial codes (e.g. 09, 10, MP, AS, VI); Envirofacts `STATE`
  is state-served and its view is a subset, so Envirofacts factors
  and bulk factors here are not the same quantity.
- Rates per 1,000 active systems use an all-history numerator over a
  current denominator; they are for rank-shift comparison only.
- Deduplication assumes `VIOLATION_ID` identifies one violation
  within a system (supported by 0 within-key inconsistencies in
  category, code and begin year).
- `population_served_sum` in table1 is current population summed
  over all systems incl. inactive, by PWSID prefix; not used in any
  claim.
- Uptake coding is limited to publicly stated methods and published
  totals; "uncodable" means exactly that, not an accusation.

## AI disclosure

This record was produced with AI assistance (Muse, Meta) under
human direction: data download, analysis code, documentation audit,
uptake census, figure, and text were AI-generated and checked against
the aggregate outputs in `results/`. No outreach, contact, or spend
was involved. Verify headline numbers via `reproduce.sh` before
citing.
