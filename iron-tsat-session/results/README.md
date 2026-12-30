# Results data dictionary — iron/TSAT session record

Aggregate outputs only; no participant-level data. **Do not pool across
domains**: each domain is a separate era/population, the women 20–59
domain overlaps (contains) the women 20–49 domain, and the modern era
(2017–Mar 2020, in `modern_results.txt`) must not be pooled with the
1999–2006 domains or with the 2021–23 afternoon/evening-combined coding.

## Domains (`domain` column)

Read each entry in full, with its labels and qualifiers, before quoting a number.

- **`A_adults1999_2002`**
  - Population and era: Primary: nonpregnant adults ≥20, NHANES 1999–2002 (n = 8,918)
- **`B_women20_49_1999_2006`**
  - Population and era: Confirmatory: women 20–49 pooled 1999–2006 (n = 4,396). Not a 2003–06-only estimate; 2003–06 iron testing was restricted to females ≤59
- **`B59_women20_59_1999_2006`**
  - Population and era: Sensitivity: women 20–59 pooled 1999–2006 (n = 5,613); overlaps the B domain, not independent

## Session codes (`session` column, and `morn`/`aft`/`eve` prefixes)

`0` = morning, `1` = afternoon, `2` = evening — the attended exam
session, not assigned. In `meta.json`, `by_session` keys `"0.0"`,
`"1.0"`, `"2.0"` use the same coding.

## Outcome codes (`outcome` column)

| Code | Definition | Unit of `*_pct` / contrasts |
|---|---|---|
| `tsat20` / `tsat16` / `tsat25` | Transferrin saturation below 20% / 16% / 25% | % / percentage points (pp) |
| `tsat45` | TSAT ≥45% (iron-overload screen) | % / pp |
| `iron60` | Serum iron <60 µg/dL | % / pp |
| `fer15` / `fer30` | Ferritin <15 / <30 ng/mL (`fer30` is the control) | % / pp |
| `id_label` | Iron-deficiency label: ferritin <30 ng/mL **or** TSAT <20% | % / pp |
| `discordant` | TSAT <20% with ferritin ≥30 ng/mL | % / pp |
| `anemia` | Anemia (low hemoglobin) | % / pp |
| `ida_label` | Iron-deficiency anemia label: `id_label` plus anemia | % / pp |

Rows with `type = label_pp` are the label outcomes above. Rows with
`type = continuous` carry survey-weighted means in the `morn`/`aft`/`eve`
columns (not `*_pct`): `tsat` (%), `iron` and `tibc` (µg/dL),
`ferritin` (ng/mL), `hb` hemoglobin (g/dL), `fast_hrs` (hours), and
`log_*` natural-log versions of the same.

## Columns

- `morn_pct`, `aft_pct`, `eve_pct`: survey-weighted prevalence (%) by
  session; `*_se` standard errors (pp), `*_n` unweighted denominators
  (these differ slightly by outcome due to missing labs).
- `adj_aft`, `adj_eve`, `adj_eve_aft`: adjusted afternoon−morning,
  evening−morning, and evening−afternoon differences (pp for labels),
  adjusting for age + age², sex, race/ethnicity, cycle, BMI; `*_se`
  and `*_p` alongside. `fastadj_*` additionally adjusts for fasting
  hours. `adj_n` is the adjusted-model denominator. Exception: for the
  `fast_hrs` outcome rows themselves (all three domains, one row
  each), `fastadj_*` adjusts fasting hours for fasting hours, so the
  coefficients are identically ~0 (≤10⁻¹¹) and the `fastadj_*_p`
  values on those rows — including the three `fastadj_eve_p` cells —
  are degenerate numerical noise — **do not quote them**; they are
  not stable across reruns, and no quotable sentence in the package
  README, the bundle, or the root index uses them. All other `fastadj_*` values are
  unaffected.
- `per_cycle.csv`: same adjusted contrasts (`aft`, `eve`, `eve_aft`,
  pp) estimated separately within each survey cycle — use this to see
  that pooled ferritin flatness in women masks opposite-sign
  2003–04 (−9.21 pp) and 2005–06 (+9.96 pp) contrasts.
- `strata.csv`: adjusted contrasts within sex/age strata (`stratum`).
- `sens_*.csv`: sensitivity analyses (`analysis` column: e.g.
  SES-adjusted, subsets) per domain.
- `quantiles_*.csv`: survey-weighted TSAT quantiles (%) by session
  (`q10`…`q90` are TSAT values in percent).
- `fastbins_*.csv`: TSAT <20% and ferritin <30 prevalence (%) within
  fasting-duration bins (`fast_bin`, hours) by session.
- `meta.json`: domain sizes, session/cycle counts, weighted population
  (millions), mean fasting hours and age by session.
- `modern_results.txt`: plain-text modern-era output (2017–Mar 2020
  primary modern domain; 2017–18 subset; 2021–23 iron-only, combined
  afternoon/evening coding — not comparable to pure-evening contrasts).
  Outcome codes there follow the table above; `LBDPCT` = TSAT (%),
  `LBXIRN` = serum iron (µg/dL), `LBDTIB` = TIBC (µg/dL),
  `log*` = natural-log outcomes.
- `scientific_checks.txt`: plain-text output of
  `code/03_scientific_checks.py` — modern-era (2017–Mar 2020)
  balance/IPW and low-hsCRP subset checks plus the era-difference test
  vs 1999–2002. `ses=True` adds education/income to the propensity
  model; SMD = standardised mean difference; hsCRP thresholds in mg/L.
  Aggregates only, same outcome codes as above (`idlab`/`discord`/`ida`
  = `id_label`/`discordant`/`ida_label`).
