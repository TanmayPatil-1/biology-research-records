# Bariatric surgery guideline-vs-payer-template discordance by payer among insured US adults, NHANES 2021–23 (Preliminary): 33.3M insured adults met ASMBS 2022 criteria but not their payer-template rule — 20.6M in the ASMBS "recommend" tier and 12.6M in the "consider" tier, medium comorbidity definition; discordant-with-template is not a denial and not a recommendation for surgery

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — digital research record, 2026-12-30.
Not peer-reviewed. Not clinical or coverage guidance. An independent
fresh-download rerun (189/189 aggregate cells exact) and a claims/
novelty audit were completed before publication and are recorded in
[`CHANGELOG.md`](CHANGELOG.md); no promotion is logged. Settled in
this repository means internal gates passed (independent rerun, claims
audit, record gates, logged promotion). It is not peer review, not
journal acceptance, and does not transfer through citation.
A discordance count is NOT a recommendation to operate, NOT evidence
anyone was denied care or under-treated, and NOT an estimate of demand
for surgery (roughly 0.5–1% of guideline-eligible adults undergo
bariatric surgery per year).

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[The guidelines compared](#the-guidelines-compared) ·
[Claim, and what is not claimed](#claim-and-what-is-not-claimed) ·
[Headline results](#headline-results) ·
[Prior work](#prior-work-and-novelty-stated-narrowly) ·
[Methods](#methods) · [Data and provenance](#data-and-provenance) ·
[Limitations](#limitations) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) ·
[Repository layout](#repository-layout) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

Two different rulebooks decide who is a candidate for metabolic/bariatric
surgery in the United States. The surgical society's 2022 guideline
(ASMBS/IFSO) recommends offering surgery at a body-mass index (BMI) of
35 or above regardless of other conditions, or at BMI 30–34.9 with type
2 diabetes (its "recommend" tier), and says surgery should be
*considered* at BMI 30–34.9 with other metabolic disease (its "consider"
tier). Most US payers still use older, stricter thresholds: the 1991 NIH
rule (BMI 40+, or 35–39.9 with a comorbidity) for most commercial and
Medicaid plans, and Medicare's national coverage rule (BMI 35+ *with* a
comorbidity, plus failed medical treatment).

We counted, person by person in a nationally representative examination
survey (NHANES, August 2021–August 2023, measured BMI), how many insured
adults meet the ASMBS criteria but not the template rule for their payer
type. The answer depends on which ASMBS tier and which comorbidity list
you use, so we never report a single pooled number without its tiers:
under the headline "medium" comorbidity definition (diabetes or told
hypertension), **33.3M insured adults (95% CI 29.0–37.6) were
discordant with their payer template — 20.6M (16.9–24.4) in the ASMBS
recommend tier and 12.6M (10.5–14.7) in the consider tier**, out of
64.7M insured adults meeting ASMBS-any criteria (51.4% discordant,
47.6–55.3%). (The small other-government/military group, n=39
discordant, also has discordant 1.61M > template-eligible 1.14M; it is
sensitivity-only.) Medicare is the only one of the three large payers where the discordant pool
(12.2M, 10.6–13.7; 58.2% of ASMBS-any) is larger than the
template-eligible pool (8.7M), because Medicare's rule has no
"BMI 40+ alone" carve-out. Medicaid/CHIP/state plans (47.3% discordant)
and commercial insurance (47.6%) are lower, largely because that
carve-out shields their younger, higher-BMI members.

Uninsured adults (5.7M meeting ASMBS-any) and adults whose payer could
not be classified (0.9M) are reported separately and are never in the
headline: with no payer there is no template, so they would be 100%
"discordant" by construction, which is absence of coverage, not a
payer-rule gap. The strongest caveats, up front: the commercial and
Medicaid "templates" are the modal policy, not each plan's actual rule
(some plans have already adopted ASMBS thresholds; some plans exclude
bariatric surgery entirely — we bound both directions below); payer type
is bundled with age and disability, so this is a census of
payer-as-administered, not a causal payer effect; and the data are from
2021–23, straddling the ASMBS 2022 guideline and pre-dating mass GLP-1
adoption and later coverage changes. Quote the numbers only with these
qualifiers.

![Stacked bar chart, insured adults by payer, NHANES 2021-23, medium comorbidity definition (diabetes or told hypertension). Each bar totals ASMBS-any adults and stacks template-eligible (bottom), discordant ASMBS recommend tier (middle), discordant ASMBS consider tier (top), in millions. Medicare (CMS template): ASMBS-any 20.9M = template-eligible 8.7 + recommend-tier discordant 6.5 + consider-tier discordant 5.6. Medicaid/CHIP/state (NIH template): 12.6M = 6.6 + 4.1 + 1.9. Commercial (NIH template): 28.5M = 14.9 + 9.2 + 4.4. Other government/military (NIH template): 2.8M = 1.1 + 0.8 + 0.8. Discordant-with-template is not a denial and not a recommendation for surgery; same numbers with 95% CIs in the table below.](figures/fig1_bariatric_payer_discordance.png)

*Figure 1. ASMBS 2022 vs payer-template discordance by payer among
insured US adults, NHANES 2021–23, medium comorbidity definition
(diabetes or told hypertension), tiers never pooled silently. Same
numbers in the table below.*

| Group (medium definition) | n discordant (people) | ASMBS-any (M) | Template-eligible (M) | Discordant total (M, 95% CI) | of which recommend tier (M, 95% CI) | of which consider tier (M) | Discordant share of ASMBS-any (%, 95% CI) |
|---|---|---|---|---|---|---|---|
| **Insured, known payer (headline)** | 908 | 64.66 | 31.40 | **33.26 (28.98–37.55)** | **20.64 (16.87–24.40)** | **12.63** | **51.4 (47.6–55.3)** |
| Medicare (CMS template) | 428 | 20.88 | 8.73 | 12.15 (10.63–13.67) | 6.54 (5.17–7.92) | 5.60 | 58.2 (54.0–62.3) |
| Medicaid/CHIP/state (NIH template) | 144 | 12.59 | 6.63 | 5.96 (4.64–7.27) | 4.10 (3.05–5.15) | 1.85 | 47.3 (41.8–52.9) |
| Commercial (NIH template) | 297 | 28.45 | 14.90 | 13.55 (10.19–16.91) | 9.19 (6.13–12.26) | 4.36 | 47.6 (41.7–53.5) |
| Other gov/military (NIH template) | 39 | 2.75 | 1.14 | 1.61 (0.85–2.36) | 0.79 (0.32–1.27) | 0.81 | 58.4 (43.9–72.9) |
| Uninsured (no template; separate) | 129 | 5.74 | 0 | 5.74 (3.94–7.55) | 4.61 | 1.14 | 100 by construction |
| Unknown payer (separate) | 17 | 0.92 | 0 | 0.92 (0.28–1.57) | 0.77 | 0.15 | 100 by construction |

*Weighted millions (M), Taylor-linearized design 95% CIs, df=15.
Consider-tier adults (BMI 30–34.9) can never meet a ≥35 template, so
consider-tier discordant equals the whole consider tier by construction
— one more reason tiers are reported separately. Every number here is
in `results/headline_medium_tiered.csv`.*

**Public data:** CDC/NCHS NHANES public-use files,
https://wwwn.cdc.gov/nchs/nhanes/ — raw participant-level data are not
redistributed; [`download_data.py`](download_data.py) fetches from source.
**Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT)); notes, figures,
derived aggregates CC BY 4.0 ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0));
source data under their own terms.
**Reproduce:** `bash reproduce.sh` (scratch outside package; only
aggregate `results/` + `figures/` written here).

**Words used below:** *discordant* = meets ASMBS criteria but not the
payer-template rule (defined next); *template-eligible* = meets the
template rule for one's payer type — not a coverage determination for
any individual; *comorbidity definition* = which conditions count as
"metabolic disease" for the BMI 30–39.9 bands; *design CI* = confidence
interval accounting for NHANES's stratified, clustered sampling and
weights, not a simple random-sample interval.

## The guidelines compared

| Source | Recommendation | Operational gate used here | Unobservable in NHANES (bias direction) |
|---|---|---|---|
| ASMBS/IFSO 2022 guideline | Recommend surgery BMI ≥35 regardless of comorbidity, or 30–34.9 with type 2 diabetes; consider 30–34.9 with metabolic disease; Asian BMI ≥27.5 offer (sensitivity only) | Recommend tier as stated (diabetes = diagnosed or HbA1c ≥6.5%); consider tier crossed by comorbidity definition below | Patient preference, surgical risk, prior surgery — discordance is a rule census, not candidacy |
| CMS Medicare NCD 100.1 | BMI ≥35 with ≥1 obesity-related comorbidity and failed medical treatment | BMI ≥35 + comorbidity (crossed definition) | Failed medical treatment unobserved → Medicare template-eligible is an **upper bound**, Medicare discordant a **lower bound**; sleeve coverage varies by regional contractor |
| NIH 1991 consensus (modal commercial/Medicaid template) | BMI ≥40, or 35–39.9 with comorbidity | Same, crossed comorbidity definition | Actual plan rule varies: some plans adopted ASMBS (e.g. Cigna), some exclude the benefit entirely (marketplace benchmark/self-funded) — bounded by plan-mix sensitivity below; prior-auth steps (supervised diet, evaluations) unobserved |

Crossed comorbidity definitions (headline = medium; every defensible
reading shown, tiers always separate):

| Definition | Insured discordant total (M) | Recommend tier (M) | Consider tier (M) | Medicare discordant (M) | Medicare share (%) |
|---|---|---|---|---|---|
| Narrow (diabetes only) | 27.94 | 27.94 | 0.00 | 10.79 | 70.6 |
| **Medium (diabetes or told hypertension)** | **33.26** | **20.64** | **12.63** | **12.15** | **58.2** |
| Broad (+ measured hypertension/meds, prediabetes, dyslipidemia) | 41.51 | 11.32 | 30.19 | 13.19 | 55.4 |
| Diagnosed plan-list (diagnosed diabetes, told hypertension/cholesterol/liver) | 37.57 | 17.44 | 20.13 | 12.97 | 57.1 |
| Medium + MASLD proxy (FibroScan CAP ≥248 dB/m) | 38.94 | 11.13 | 27.81 | 12.88 | 55.4 |
| Medium + MASLD proxy (CAP ≥274) | 36.94 | 12.79 | 24.15 | 12.88 | 55.9 |
| Broad + MASLD proxy | 42.84 | 9.11 | 33.73 | 13.31 | 55.2 |

Note the broad definition is non-nested against medium (it drops
told-hypertension-only; 46 adults / 2.13M are medium-but-not-broad), so
broad is a bound, not a strict widening. The tier flip is the central
robustness fact: widening the comorbidity
list *raises* total discordance (more consider-tier adults) while
*lowering* recommend-tier discordance (more BMI ≥35 adults become
template-eligible). Any single pooled "guideline-eligible but
payer-ineligible" number is therefore definition-manufactured; only the
tiered, medium-primary reporting above is claimed. Obstructive sleep
apnea (OSA) cannot be added in 2021–23 — that cycle's sleep
questionnaire asked sleep/wake times only. In the 2017–Mar 2020 cycle,
which did ask about told sleep apnea, adding OSA on top of medium+MASLD
moved insured discordance from 40.99M to 42.57M total and recommend-tier
discordance from 11.21M to 10.77M — a small increment that does not
change any conclusion (`results/osa_masld_bound_2017_2020.csv`). MASLD
proxies likewise do not rescue or kill the headline: they shift mass
between tiers, and the Medicare discordant > template-eligible ordering
survives every definition above.

## Claim, and what is not claimed

**Claim.** Among insured US adults with a known payer type in NHANES
2021–23, 33.26M (28.98–37.55) met ASMBS 2022 criteria but not their
payer-template rule under the medium comorbidity definition — 20.64M
(16.87–24.40) recommend-tier and 12.63M consider-tier; 51.4%
(47.6–55.3%) of the 64.66M insured ASMBS-any pool. Medicare is the only
one of the three large payers whose discordant pool (12.15M) exceeds its
template-eligible pool (8.73M), at 58.2% (54.0–62.3%) discordant vs
47.3% Medicaid/CHIP/state and 47.6% commercial; the small
other-government/military group (1.61M vs 1.14M, n=39) also exceeds,
sensitivity-only. The ordering and the tier structure survive
narrow/broad/diagnosed-plan-list/MASLD-proxy definitions, pooled-cycle
estimation, and plan-mix scenarios short of near-total ASMBS adoption by
commercial plans (below).

**Not claimed:** that discordant adults were denied surgery, should
receive surgery, want surgery, or were harmed; that payer type *causes*
discordance net of age/disability (payer is an age/disability bundle —
see pooled age cells below); that the NIH template is any specific
plan's current rule; anything about uninsured adults as "payer
discordance"; anything about the post-2023 GLP-1/coverage era; any
first/discovery/priority claim. The plain ASMBS-vs-NIH expansion count
is already published (STEPS 2026: NIH 17.1M vs ASMBS/IFSO 48.5M,
https://pmc.ncbi.nlm.nih.gov/articles/PMC13562079/ ; see Prior work); the residue claimed here is only
the person-level payer × rule × tier census with design CIs.

## Headline results

Design-based estimates throughout (Taylor linearization, strata/PSU,
t critical value at design df). Machine-readable aggregates:
`results/headline_medium_tiered.csv`, `results/payer_x_definition.csv`,
`results/planmix_sensitivity.csv`, `results/pooled_small_cells.csv`,
`results/osa_masld_bound_2017_2020.csv`, `results/meta.json`; columns in
`results/DATA-DICTIONARY.md`.

**Plan-mix weighting sensitivity** (medium definition; scenario
arithmetic, `results/planmix_sensitivity.csv`). If a share *s* of
commercial adults were in ASMBS-adopted plans (their discordance → 0)
and a share *b* had no bariatric benefit at all (their discordance →
all ASMBS-any): at s=25%, b=0, insured discordance is 29.87M total /
18.34M recommend-tier; at s=50%, b=0, 26.48M / 16.05M; at s=25%, b=10%
(the two errors partly cancel), 31.36M / 19.83M; even at s=100%, b=0
(every commercial plan ASMBS-adopted), insured recommend-tier
discordance is 11.45M — above the pre-stated 10M downgrade trigger.
Only the extreme joint scenario (all commercial *and* all
Medicaid/state discordance zeroed) takes recommend-tier discordance to
7.35M (Medicare + other-gov only). Symmetrically, if 25% of
Medicaid/state adults were in ASMBS-like-threshold states, insured
discordance falls only to 31.77M / 19.62M recommend-tier. The commercial
magnitude is thus an upper bound on *threshold* discordance and a lower
bound on *benefit* discordance; the Medicare leg needs no template
assumption at all.

**Pooled cycles** (2017–Mar 2020 pre-pandemic + 2021–23, weights
rescaled 3.2/5.2 and 2/5.2, era-mixed sensitivity only, n=15,025,
df=40): insured discordant 33.52M (30.86–36.18), 52.2% (49.7–54.8%) of
ASMBS-any; Medicare 11.17M (9.73–12.61), 56.4% (52.7–60.1%) — consistent
with the primary cycle. Small cells that were unreportable in one cycle:
non-Medicare adults ≥65, discordant 0.87M (0.51–1.22), 64.3%
(48.6–80.0%), n=73 — wide, and a reminder that the ≥65 non-Medicare
population is tiny (3.54M), so payer and age cannot be fully separated;
Medicare under 65 (disability pathway), discordant 2.03M, 52.5%
(45.5–59.5%) — discordance is not only an old-age phenomenon.
Asian adults at BMI 27.5–34.9 (ASMBS Asian-offer band) by payer, pooled:
commercial 2.36M (n=214), Medicaid/CHIP/state 0.75M (n=71), Medicare
0.36M (n=39) — now countable as a sensitivity band, still not a
discordance claim, because Asian-specific payer ladders vary by plan.

**BRFSS Medicaid state-merge feasibility.** NHANES has no state
identifier, so state Medicaid policy cannot be merged there. BRFSS 2023
does carry state (`_STATE`), primary insurance (`PRIMINS1`, including a
Medicaid category), self-reported height/weight (`_BMI5`), told diabetes
(`DIABETE4`), told hypertension (`BPHIGH6`) and told cholesterol
(`TOLDHI3`), with design variables (`_STSTR`, `_PSU`, `_LLCPWT`) — so a
state-policy merge is mechanically feasible. It is not a substitute
primary source: BMI is self-reported (systematically understates obesity
vs measured BMI, compressing exactly the 30–40 bands this census turns
on), comorbidity is told-only, and there is no OSA/MASLD measurement.
Verdict: feasible as a directional Medicaid-leg cross-check with
self-report bias declared; NHANES measured BMI remains primary. MEPS
likewise cannot do current eligibility at all — its full-year files no
longer carry adult BMI (HC-251 2023 and HC-201 2017 checked) — and is
usable only for payer-mix denominators.

Pre-stated kill criteria (written before the payer analysis) and
outcomes are recorded in `GATES.md`: scoop, size, payer heterogeneity,
definition collapse, precision, age-proxy, template validity, and MEPS
feasibility. None triggered for the tiered insured headline as framed
here; Asian-payer and other-gov cell claims remain sensitivity-only.

## Prior work, and novelty stated narrowly

The ASMBS-vs-NIH eligibility expansion in aggregate is published
(including global STEPS modelling), insurer-policy surveys document that
most commercial/Medicaid policies retain NIH thresholds with named
ASMBS-adopting exceptions, and utilization-by-payer studies describe who
actually receives surgery (commercial-dominant, unlike this discordant
pool, which is ~37% Medicare). Secondary explainers already state the
three-rulebook gap qualitatively (e.g. Cigna coverage policy 0051,
which adopted ASMBS thresholds,
https://static.cigna.com/assets/chcp/pdf/coveragePolicies/medical/mm_0051_coveragepositioncriteria_bariatric_surgery.pdf ;
Anthem CG-SURG-83 retaining NIH thresholds,
https://www.anthem.com/medpolicies/abc/active/gl_pw_d085821.html ). No published US person-level census
crossing payer type × NIH/ASMBS/CMS template × ASMBS tier with design
CIs was found in our search; that census, the tier-flip under crossed
comorbidity definitions, and the Medicare discordant > template-eligible
ordering are the narrow residue claimed. Search-bounded wording: this
is "not found", not "does not exist".

## Methods

NHANES Aug 2021–Aug 2023, adults ≥18 with measured BMI, n=6,235,
weighted population 250.4M, examination weights (WTMEC2YR),
Taylor-linearized SEs (SDMVSTRA/SDMVPSU, df=15, t=2.131). Payer hierarchy
(mutually exclusive, pre-stated): Medicare (incl. Medi-Gap) >
Medicaid/CHIP/state-sponsored > private/commercial > military/other-gov
> uninsured; unclassifiable = unknown, reported separately. Dual
Medicare+Medicaid and Medicare+private (Medicare Advantage vs supplement
unresolvable in NHANES) count as Medicare. Rules and tiers as in the
guidelines table; comorbidity definitions crossed as listed (diabetes =
diagnosed or HbA1c ≥6.5%; told hypertension; measured hypertension =
mean oscillometric ≥130/80 or BP medication; prediabetes HbA1c
5.7–6.4%; dyslipidemia = total cholesterol ≥240, low HDL, or told high
cholesterol; MASLD proxy = FibroScan CAP ≥248 or ≥274 dB/m, missing CAP
counted as not-MASLD, CAP observed for 94.2% of weighted adults; OSA =
told sleep apnea, 2017–Mar 2020 cycle only). Boundary convention: BMI
bands are [30,35), [35,40), ≥40 exactly as written. Pooled-cycle
sensitivity rescales weights by cycle length share and makes strata
cycle-unique (df=40). Plan-mix sensitivity is deterministic scenario
arithmetic on the medium-definition aggregates, not a re-estimation.
Software: Python 3.12.3, pinned packages in `requirements.txt`.

## Data and provenance

Fresh downloads from CDC/NCHS public-use NHANES files (2021–23 `_L` and
2017–Mar 2020 pre-pandemic `P_` files: DEMO, BMX, DIQ, BPQ, GHB, BPXO,
TCHOL, HDL, HIQ, SLQ, MCQ, LUX) via `download_data.py`, which verifies
file headers and records SHA-256 hashes in the scratch manifest. Row
counts match codebooks (e.g. DEMO_L 11,933; SLQ_L 8,501 with sleep-time
variables only, confirming OSA was not asked in 2021–23). No
participant-level data are included in this package; aggregates only.

## Limitations

Template ≠ actual plan rule for commercial/Medicaid (bounded above, not
eliminated); prior-authorization steps unobserved, so template-eligible
overstates real access in every payer; Medicare failed-medical-treatment
requirement unobserved (Medicare discordant is a lower bound); payer is
an age/disability bundle and the ≥65 non-Medicare cell is small even
pooled; Medicare+private ambiguity (MA vs supplement); state-sponsored
plan category inflates the Medicaid bucket vs strict Medicaid (shares
barely move under a strict hierarchy); comorbidity lists are proxies —
OSA unobservable in the primary cycle, MASLD by CAP threshold, no
osteoarthritis/GERD/PCOS; single-visit measured hypertension inflates
the broad definition; 2021–23 era straddles ASMBS 2022 and pre-dates
mass GLP-1 adoption, later Medicaid/commercial threshold changes, and
the ~34% fall in surgery volume 2022–24 — do not transport these counts
to the current coverage landscape without re-estimation; discordance is
not demand, denial, or harm.

## Reproduction

`bash reproduce.sh` — downloads NHANES files to scratch outside the
package, rebuilds `results/` and `figures/`, and self-checks the
headline numbers (prints MATCH/MISMATCH, exits non-zero on mismatch).
Verified with Python 3.12.3 and `requirements.txt` pins.

## AI-use disclosure

Substantial AI assistance: candidate generation, analysis code,
sensitivity design, drafting, and attacker audits by Muse agents
directed by Tanmay Patil. Independent fresh-download rerun (189/189
cells exact) and claims/novelty audit completed pre-publication; see
`CHANGELOG.md`. Responsibility for the work is Tanmay
Patil's.

## Repository layout

- `README.md` — this record
- `download_data.py` — fetch NHANES public-use files to scratch
- `code/analysis.py` — census, crossed definitions, plan-mix, pooled cells
- `code/make_figure.py` — Figure 1 from aggregates
- `code/self_check.py` — headline MATCH/MISMATCH check
- `results/` — aggregate CSV/JSON only + data dictionary
- `figures/` — Figure 1 PNG (alt text above)
- `reproduce.sh`, `requirements.txt` — one-command reproduction
- `CHANGELOG.md`, `GATES.md` — status, kill criteria, index line
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0`, `LICENSES.md`

## How to cite

Patil, T. Bariatric surgery guideline-vs-payer-template discordance by
payer among insured US adults, NHANES 2021–23 (Preliminary): 33.3M
insured adults met ASMBS 2022 criteria but not their payer-template
rule — 20.6M recommend tier, 12.6M consider tier, medium comorbidity
definition; discordant-with-template is not a denial and not a
recommendation for surgery. Biology Research Records, 2026-12-30.
Quote numbers only with their qualifiers (insured, tier, definition,
era).

## License

Code MIT; text/figures/aggregates CC BY 4.0; source data own terms.
See `LICENSES.md`.
