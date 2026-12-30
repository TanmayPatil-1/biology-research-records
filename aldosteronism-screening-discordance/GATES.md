# Gates — aldosteronism-screening-discordance

## Pre-stated kill criteria (written before results are finalised)

| # | Criterion (numeric, falsifiable) | Triggered? | Evidence |
|---|---|---|---|
| K1 | Endocrine-only discordance <35% under diagnosed-only hypertension after P_SLQ (sleep apnea) merge + combination-pill class-splitting kills the record | **No — 51.1%** [48.6–53.5] with witnessed-apnea ≥3 nights/wk proxy; 55.5% at 5+ nights/wk. Note: P_SLQ has no diagnosed-OSA item (dropped after 2007–08); symptom proxy is broader than diagnosed OSA, so this is conservative w.r.t. OSA alone | results/results.csv (htndiag, osa_occ); README |
| K2 | A published NHANES person-level gate census surfaces (scoop) | Not found in worker3/attacker search; adjacent sizing conceded (Flack/CCJM/Quest), residue = person-level census + profile + stage-2 range only | README sources |

## Attacker sensitivity (not pre-stated kill, co-headlined)

Stage-2-or-medicated Class 2b reading: discordance 15.3% diagnosed-only
(13.3% with OSA proxy), below 35%. This reading overstates the 2b gate
(many medicated patients were stage 1) and was not K1's
operationalization; it is co-headlined in README as the lower bound of
a 13–51% diagnosed-only range. Any quotation of a single discordance
number without the range + OSA-proxy + unobservable-gate qualifiers
violates this package's headline rule.

## Publish-lane checklist

- [x] Design-based CIs (Taylor, df=25) on every headline number
- [x] Fresh-download data only (2026-12-30); row counts in results/meta.json
- [x] Independent rerun (own code, fresh download) recorded in CHANGELOG
- [x] Prior-art conceded narrowly, search-bounded (README)
- [x] Qualifier-inseparable headline (range, diagnosed-only lead)
- [x] Figure + value-bearing alt text; same numbers in README table
- [x] reproduce.sh one-command, headline self-check MATCH (CHANGELOG)
- [x] No raw participant data in package; aggregate results only
- [ ] Duplication check vs live repo index + in-flight publish lanes (publisher)
- [ ] Exclusion screen at staging time, allowlist-built (publisher)

## Owed before Settled (beyond Preliminary publish)

- [ ] (1) independent re-run, (2) claims audit, (3) record-specific
      gates above, (4) promotion logged in CHANGELOG — all four;
      passing (1)+(2) alone does not make a record Settled.
      (1) is done; status remains Preliminary, no promotion logged.
