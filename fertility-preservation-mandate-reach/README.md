# Fertility-preservation mandate reach: mandate eligibility is a minority share — Preliminary

[Back to Biology Research Records — index of all records and their status labels](../README.md)

> **Status: Preliminary.** Research record / working analysis,
> 2026-12-30. **Not peer-reviewed. Not clinical guidance. Not legal advice.**
> In California, **165 of 903 young cancer patients (18.3%)** at one
> NCI-designated center in 2021–2024 were eligible under the state
> fertility-preservation (FP) mandate. Among eligible patients whose
> benefits could be assessed, insurers **inaccurately reported no FP
> coverage in 42 of 149 cases (28.2%)** — that is misreporting during
> benefit verification, **not** a wrongful-denial rate. A simple model
> puts mandate eligibility at about **27% of nonelderly people in a
> generic non-Medicaid mandate state at the US-average coverage mix**
> (an upper-bound style model, not the average mandate state) and
> about **11–16% nationally** (point model about 14%). Eligibility is
> not coverage: voluntary self-insured coverage is bounded below —
> even at 100% voluntary coverage a generic mandate state caps at
> about 66% covered, so the 80% kill line is unreachable there — but
> the exact voluntary amount is unmeasured. Do not quote
> any number here without its denominator and that qualifier.
>
> **Preliminary vs Settled:** in this collection, *Settled* means a
> record has passed an independent re-run from source data, an audit
> of its written claims against its results files, any record-specific
> gates, and a logged promotion. **Settled is not peer review**, and
> neither label is peer review. This record is Preliminary, not
> Settled. Status does not transfer or inherit through citation,
> grouping, or linking.
>
> **Gates run before publication:** independent re-run (exact),
> claims/novelty audit, census second-check, falsification, and a
> binding attacker re-score of **20/30 conditional** (at the
> documents-not-lives cap) — see [`GATES.md`](GATES.md). Settled
> gates remain open; this is Preliminary.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's.
See the [AI-use disclosure](#ai-use-disclosure).
This record makes no first, discovery, or priority claim. It is a
derivative policy record synthesising published receipts and public
statutes, not novel biology.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) ·
[Claim](#claim) · [Census](#census) · [Methods](#methods) ·
[Limitations](#limitations-read-before-citing) ·
[Glossary](#glossary) · [Reproduction](#reproduction) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license)

## In plain language

Some cancer treatments can cause infertility. Guidelines from the
American Society of Clinical Oncology (ASCO, 2025 update) say sperm
cryopreservation should be offered to males before cancer-directed
treatment, and established fertility-preservation methods — including
embryo, oocyte (egg), and ovarian tissue cryopreservation — should be
offered to females. Clinicians should also advocate for comprehensive
coverage and help patients access benefits.

Many states have laws ("mandates") requiring some health plans to
cover this care. This record asks a narrower question: **how many
young cancer patients do those mandates actually reach?**

The reach is structurally narrow, for reasons visible in the laws
themselves:

- Mandates bind state-regulated, fully-insured plans (in California,
  SB 600 reaches DMHC-regulated health care service plans only, with
  no Insurance Code counterpart). Self-funded
  employer plans — covering 67% of covered workers — are exempt
  everywhere under federal ERISA preemption.
- Most mandates exclude Medicaid. Observed Medicaid inclusion is
  Illinois and Maryland (from 2023), plus Utah's Medicaid-only
  waiver (approved 2024, under 40, no commercial mandate). New York
  Medicaid (SPA 25-0067, approval blank, FFP-contingent) is submitted,
  not observed; Montana is pending and Nevada/Hawaii future-dated.
- Many mandates also exclude storage of frozen eggs, sperm, or
  embryos; non-cancer causes of treatment-induced infertility;
  individual or small-group markets; or specific cancers.

In the one denominated patient cohort found (California, one center,
903 patients), 18.3% were mandate-eligible. Most ineligible patients
were on Medicaid (49.5% of the ineligible) or in ineligible
commercial plans (36.9% of the ineligible). And eligibility did not
guarantee a correct answer: in 28.2% of assessable eligible cases,
the insurer inaccurately said there was no FP coverage.

Two cautions matter as much as the headline. First, **eligibility is
not coverage**: some ineligible patients may have voluntary coverage
through a self-insured employer plan (federal employees in the cohort
are state-ineligible but actually covered under FEHB since 2022).
That amount is unmeasured, but bounded: self-insured lives are about
38.7% of the population in the model, so even 100% voluntary coverage
caps a generic mandate state at about 65.7% covered and the nation at
about 53% — the 80% kill line needs Medicaid. Measured voluntary
rates are far lower (9% of 165 self-insured plans fully covered
oncologic FP in a 2026 document audit; KFF 2024: 12% of large firms
cover egg/sperm freezing, firms not lives).
Second, this is **one Medicaid-heavy center in one state**; it is not
a national patient rate. The national figure here (about 14%) is a
model, not a measurement.

Barred headlines: "insurers wrongfully deny 28% of patients" (the
28.2% is inaccurate benefit reporting, with no denial or use outcome
measured), "only 18% of young cancer patients are covered" (18.3% is
mandate eligibility at one California center; voluntary coverage is
unknown), and "23 states cover fertility preservation" (several
counted jurisdictions are partial, diagnosis-restricted, or
future-dated; Virginia's contested 2028 benchmark is excluded here —
see Census).

## Key numbers

Never quote a number without its denominator. Machine-readable
summary: [`results/results.json`](results/results.json); aggregate
table: [`results/aggregates.csv`](results/aggregates.csv); statute
and payer census: [`results/census.csv`](results/census.csv).

Observed cohort — Chacón et al., *Journal of Clinical Oncology*
2026, single NCI-designated center (UCSD), 2021–2024, females
age 0–42 and males age 0–49:

| Measure | Count | Share |
|---|---:|---:|
| Mandate-eligible | 165 / 903 | 18.3% of cohort |
| Ineligible — Medicaid | about 365 / 738 ineligible | 49.5% of ineligible; 40.5% of cohort |
| Ineligible — ineligible commercial | about 272 / 738 ineligible | 36.9% of ineligible; 30.2% of cohort |
| Ineligible — military / federal / uninsured | — | 9% / 2% / 3% of ineligible |
| Insurer inaccurately reported no FP coverage | 42 / 149 assessable eligible | 28.2% (misreporting, not denial) |
| Misreporting persisted after supervisor escalation | about 13 / 42 | 30.2% of misreported cases |
| Gonadotropin coverage confirmed | 0 / 37 assessable eligible females | 0% confirmed |
| Benefit-verification time | median 45 min | range 9–350 min |

- Non-English language was associated with lower eligibility:
  adjusted relative risk 0.36 (95% CI 0.17–0.75), as reported.
- Exact counts 165, 42/149, and 0/37 come from the ASCO Post summary
  of the same paper; shares from the primary abstract. Ineligible
  subgroup counts (about 365, about 272) are derived from rounded
  percentages, so they are approximate.

Modeled eligibility — arithmetic model, not measured coverage
(inputs and caveats in Methods):

| Denominator | Modeled mandate-eligible share |
|---|---:|
| Nonelderly (age 0–64), generic individual+group mandate state at US-average mix, no Medicaid (upper-bound style; assumes all nongroup eligible) | 27.0% |
| Same, group-only mandate state | 19.1% |
| Same, Medicaid-inclusive mandate state | 48.7% |
| California population model (for comparison with 18.3% observed) | 25.7% |
| Young cancer patients nationally (mandate jurisdictions about 51% of population × 27.0%; honest band about 11–16%) | about 14% |

- Adolescent and young adult denominator: 85,480 diagnoses at
  ages 15–39 per year (NCI 2025); modeled mandate-eligible is on the
  order of 12,000 per year. False precision warning: the age band
  mismatches the cohort (0–42/0–49), not all diagnoses are at
  gonadotoxic risk, and this is a model output, not a caseload.
- Supporting receipts, not load-bearing: California DMHC independent
  medical review, 2001–2023 — 133 fertility cases of 34,616; 47%
  overturned overall; cancer-FP cases about 17% (about 23 cases,
  inferred from rounded percentages) with 91% overturned
  (about 21/23, inferred). Appeal-selected and mostly pre-mandate.
  A sperm-bank secret-shopper study found insurance accepted by
  61.0% of mandate-state clinics (n=41) versus 27.8% of non-mandate
  clinics (n=108). A Massachusetts interview study (n=20) found a
  vague statute, implementation heterogeneity, and reactive,
  complaint-driven oversight.

## Figure

![Preliminary bar chart, not peer-reviewed. Mandate-eligible share on four different denominators, each labelled with its denominator so they are not read as one series. Observed California cohort: 165 of 903 young cancer patients, 18.3 percent. Modeled nonelderly eligibility in a typical individual-plus-group mandate state without Medicaid: 27.0 percent. Modeled eligibility in a Medicaid-inclusive mandate state: 48.7 percent. Modeled national eligibility among young cancer patients: about 14 percent. A dashed reference line at 80 percent marks the pre-stated kill threshold; no denominator reaches it. Eligibility is not coverage: voluntary self-insured coverage is unmeasured but bounded.](figures/fig1_fertility-preservation-mandate-reach.svg)

*Figure 1 (Preliminary, not peer-reviewed).* Every value is also in
the tables above and in `results/aggregates.csv`; the figure is
never the only source of a number. The same alt text is in
[`figures/fig1_alt-text.txt`](figures/fig1_alt-text.txt), with a
text-only version in [`figures/README.md`](figures/README.md).
Regenerate with `python3 code/make_figure.py`.

## Claim

State fertility-preservation mandates are structurally narrow: they
reach state-regulated fully-insured plans (self-funded ERISA plans,
67% of covered workers, are exempt everywhere), usually exclude
Medicaid, and often exclude storage, non-cancer iatrogenic causes,
individual/small-group markets, or specific cancers. Observed reach
in California was 165/903 (18.3%) of young cancer patients
mandate-eligible at one center. Among eligible patients with
assessable benefits, insurers inaccurately reported no FP coverage
in 42/149 (28.2%) — misreporting, not wrongful denial. Modeled
eligibility is about 27% of nonelderly people in a typical
individual+group mandate state and about 14% nationally.
Eligibility is not coverage: voluntary self-insured benefits are
unmeasured but bounded (generic-state cap about 65.7% covered even
at 100% voluntary; measured plan/firm rates 9-12%).

## Census

Dated December 2026 census of 26 documents: 23 statute/regulator
documents (including Florida partial and Nevada/Hawaii future-dated) and
3 payer policies (Aetna CPB 0327, Cigna 0089, UnitedHealthcare).
Full per-document table with citations, effective dates, plans
reached, Medicaid inclusion, storage rules, limits, and URLs:
[`results/census.csv`](results/census.csv).

- Only 19 of the 22 coded states+DC are current general mandates
  (18+DC commercial, excluding Utah Medicaid-only). Partial or
  restricted jurisdictions are coded as such, not counted as general
  mandates: Florida covers state-employee plans only (from 2026);
  Nevada covers breast or ovarian cancer only with coverage sections
  effective 2027-01-01 (Medicaid section-1115-contingent); Hawaii
  Act 218 applies to policies after 2026-12-31; Utah is Medicaid-only
  (waiver approved 2024, under 40); Colorado is large-group only;
  New Jersey is
  group over 50; New Hampshire is group-only; Texas, Louisiana,
  Montana, Oklahoma, and Georgia are cancer- or diagnosis-restricted.
- Medicaid observed: Illinois, Maryland (from 2023), Utah waiver.
  New York SPA 25-0067 is submitted with approval blank and
  FFP-contingent — not observed. Montana pending, Nevada/Hawaii
  future-dated; promised repairs count as zero. Kentucky/Louisiana
  disputed in secondary sources, coded disputed, not counted.
  Virginia (2028 benchmark, CMS-pending) is excluded by rule:
  contested/future jurisdictions are coded future or excluded, never
  counted as current. Some rows cite secondary URLs (Florida/Nevada
  via Triage) or bill PDFs rather than codified law; "primary docs"
  overstates those rows — see census.csv URLs.
- Storage is excluded in Maryland, New Jersey, Texas, Oklahoma,
  Hawaii, and Connecticut (per JAMA mapping, primary confirm owed);
  included in Illinois and Delaware;
  capped at 1 year in Kentucky and Georgia, 3 years in Louisiana and
  Florida, 5 years in Maine, and to the policy term in New Hampshire.
- Payer medical-necessity criteria are ASCO-concordant but
  benefit-gated: coverage applies only under an applicable benefit
  unless a state mandate requires it.
- Prior censuses exist (for example a 16-state table in 2024 and a
  2025 policy review, plus Alliance/Triage/RESOLVE charts), and the
  receipts are largely one research program (Su lab: cohort,
  secret-shopper, interviews, ASCO guideline) — synthesis, not
  independent convergence. Partition vs the earlier oncofertility
  payer-exclusion candidate (killed 17/30 as owned and
  non-census-able): that estimand was payer exclusion/storage gates
  in plan documents; this record's estimand is mandate-eligibility
  reach (denominated cohort + dated census + lives model +
  misreporting correction), derivative and capped at 20/30. No
  priority claim is made.

## Methods

- **Receipts:** published aggregates only; no patient-level data.
  Primary receipt: Chacón et al., *J Clin Oncol* 2026,
  DOI 10.1200/JCO-26-01296 (abstract, plus ASCO Post summary of the
  same paper for exact denominators). Anchor guideline: ASCO 2025
  fertility-preservation update, PubMed 40106739; statutes
  incorporate ASCO/ASRM definitions by reference (for example
  California Health & Safety Code 1374.551). Supporting receipts:
  Tolani et al., *Fertil Steril* 2023 (California DMHC independent
  medical review); Stal et al., *Health Affairs Scholar* 2026
  (Massachusetts interviews, n=20); sperm-bank secret-shopper study,
  *Urology Practice*. Provenance: [`DATA_PROVENANCE.md`](DATA_PROVENANCE.md).
- **Census:** manual coding of 26 documents in
  `results/census.csv`. It is not regenerated by script. Future-dated
  and waiver-contingent provisions are coded as promised, not
  observed, and excluded from observed reach.
- **Lives model:** mandate-state nonelderly eligibility =
  employer coverage 57.8% × fully-insured share 33% (1 − 67%
  self-funded; KFF Employer Health Benefits Survey 2025) + nongroup
  7.9% = 27.0% (coverage shares: KFF State Health Facts 2024, ages
  0–64). Variants drop nongroup (19.1%) or add Medicaid 21.7%
  (48.7%). California model uses employer 54.8% and nongroup 7.6%
  (25.7%). National estimate multiplies by mandate-jurisdiction
  population share, about 173.6M/340M (about 51%), excluding Florida
  state-employee-only, Nevada future-dated, and Hawaii 2027.
  Caveats: the fully-insured share is measured on covered workers,
  not lives; 27.0% assumes all nongroup plans eligible (upper-bound
  style) and is a generic state at US-average mix, not the average
  mandate state (state-weighted recomputation about 31% mandate-state,
  about 15.8% national ages 0–64; young-cancer band about 11–16%);
  the 173.6M population input is approximate.
- **Kill conditions (pre-stated):** a denominated multi-state cohort
  showing at least 80% of at-risk patients actually covered
  (including voluntary self-insured coverage) kills the claim, as
  does a voluntary-coverage audit closing the gap to at least 80%.
  Evidence that misreporting is a verification artifact with no
  downstream delay or denial would wound it. Observed
  Medicaid-inclusive expansion lifting modeled eligibility to at
  least 50% would trigger a re-score. None fired on the denominators
  above: 18.3% observed, 27.0% modeled mandate-state, about 14%
  modeled national.

## Limitations (read before citing)

- **Eligibility is not coverage, and coverage is not use.** Voluntary
  self-insured FP coverage is unmeasured but bounded (100% voluntary
  caps a generic mandate state at about 65.7% covered; measured
  plan/firm rates 9–12%). True coverage exceeds eligibility by an
  unknown, bounded amount — the main weakness of this record.
- **One center, one state.** The 18.3% comes from a single
  NCI-designated center whose cohort was Medicaid-heavy (about 40%
  of the cohort versus 29% of Californians age 0–64) with a notable
  military share. It does not generalise to other states or centers.
- **28.2% is misreporting, not denial.** No denial, delay, or
  utilisation outcome was measured for the 42 cases. Do not rename it.
- **Model inputs are approximations.** Fully-insured share is for
  covered workers, not lives; mandate-jurisdiction population share
  is approximate; subgroup counts derived from rounded percentages
  (including the DMHC cancer-FP about 21/23) are inferred, not exact.
- **Ownership and novelty are weak.** The primary receipt is owned
  by the Su lab (the senior author also led the ASCO 2025 guideline),
  and prior mandate censuses are saturated. This is a derivative
  policy record, capped at attacker 20/30 conditional accordingly;
  Settled gates in [`GATES.md`](GATES.md) remain open.
- Statutes and payer policies change; the census is dated December
  2026. Check the linked primary document before relying on any
  single jurisdiction's rules. This record is not legal advice.

## Glossary

- **Fertility preservation (FP)** — procedures such as sperm, egg,
  embryo, or ovarian tissue freezing done before treatment that may
  cause infertility.
- **Iatrogenic infertility** — infertility caused by medical
  treatment, for example chemotherapy or pelvic radiation.
- **Mandate** — a state law requiring certain health plans to cover
  a service. **Fully-insured** plans are regulated by the state;
  **self-funded / self-insured** employer plans are exempt under
  federal ERISA law.
- **Medicaid / Medi-Cal** — public coverage for low-income people;
  Medi-Cal is California's program. **Nongroup** coverage is bought
  individually, not through an employer.
- **Eligible / covered / used** — eligible means the mandate applies
  to your plan; covered means the plan actually pays; used means the
  patient received the service. This record mostly measures the first.
- **Misreporting** — an insurer inaccurately stating during benefit
  verification that no FP coverage exists. Not the same as a denial.
- **Gonadotropins** — hormone medicines used to stimulate egg
  production for egg or embryo freezing.
- **DMHC IMR** — California Department of Managed Health Care
  independent medical review: appeals of plan decisions.
- **AYA** — adolescents and young adults (here, diagnoses at
  ages 15–39). **pp** — percentage points.
- **Preliminary / Settled** — this collection's status labels (see
  banner). Neither means peer-reviewed.

## Reproduction

```bash
bash reproduce.sh
```

One command: recomputes every headline number from the packaged
aggregates and census, regenerates Figure 1, and runs headline
asserts that fail loudly if the packaged numbers do not match this
README. Requires Python 3, standard library only (see
[`requirements.txt`](requirements.txt)). No data download: inputs are
published aggregates and the manual census in `results/`, which the
script reads but does not regenerate. To check headlines only:
`python3 code/check_headlines.py`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil): candidate generation, census coding, analysis code,
figure, and drafting were AI-assisted; responsibility for the work
is Tanmay Patil's. Independent re-run, claims audit, census
second-check, falsification, and binding attacker re-score (20/30
conditional) were run before publication (see [`GATES.md`](GATES.md)).
not completed checks. Not peer-reviewed; not clinical guidance; not
legal advice. Settled, if reached, would still not be peer review.
See also [`AI-DISCLOSURE.md`](AI-DISCLOSURE.md).

## How to cite

Patil T. Fertility-preservation mandate reach: mandate eligibility
is a minority share — Preliminary. Biology
Research Records, Preliminary record, 2026-12-30.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/fertility-preservation-mandate-reach
— cite the version and commit you read. Not peer-reviewed;
AI-assisted.

## License

Code: MIT ([`LICENSE-MIT`](LICENSE-MIT)). Notes, figures, and
aggregate results: CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)). Source publications,
statutes, and payer policies remain under their own terms; census
entries summarise them and URLs link to the originals. No
patient-level data are included.
