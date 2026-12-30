# The monitor-first band: 31.97M US adults with hypertension pass narrow salt-substitute exclusions but take an ACE inhibitor/ARB — neither clearly included nor excluded by WHO, should-not-use per NICE, monitor-potassium gate per 2025 AHA/ACC (NHANES 2017–Mar 2020; monitor ≠ exclude)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — digital research record, 2026-12-30.
Not peer-reviewed. Not clinical guidance. Settled, if later logged, means
independent rerun + claims audit + record-specific gates + promotion —
Settled is not peer review either. Independent-rerun and audit evidence is
in [`CHANGELOG.md`](CHANGELOG.md); no promotion is logged. This record
sizes a population that different sanctioned guidance treats differently;
it is NOT a recommendation to start, avoid, or cover a salt substitute,
and NOT evidence anyone was harmed, under-treated, or denied anything.
Monitor-first does not mean excluded, and the band is never a count of
people denied a product.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. No first, discovery,
or priority claim. Status does not transfer or inherit through citation,
grouping, or linking. Cite this record, not a bundle, for its numbers.

**Contents:** [In plain language](#in-plain-language) · [Caveats — read first](#caveats--read-first) · [The gates compared](#the-gates-compared) · [Claim, and what is not claimed](#claim-and-what-is-not-claimed) · [Headline results](#headline-results) · [Receipt census](#receipt-census-how-the-band-is-treated-in-practice) · [Prior work](#prior-work-and-novelty-stated-narrowly) · [Methods](#methods) · [Data and provenance](#data-and-provenance) · [Limitations](#limitations) · [Reproduction](#reproduction) · [AI-use disclosure](#ai-use-disclosure) · [Repository layout](#repository-layout) · [How to cite](#how-to-cite) · [License](#license)

## In plain language

Potassium-containing lower-sodium salt substitutes (LSSS) lower blood
pressure. The open question is what to do about people taking ACE
inhibitors or ARBs — common blood-pressure medicines that can raise blood
potassium. Sanctioned guidance disagrees about exactly those people:

- **WHO (2025)** suggests adults who use table salt switch to a potassium
  substitute, excluding kidney impairment or "other circumstances or
  conditions that might compromise potassium excretion" — exemplified in
  its remarks only as potassium-sparing diuretics or potassium
  supplements. ACE inhibitors/ARBs are never named — so WHO neither clearly includes nor clearly excludes the band (unnamed ≠ included).
- **NICE NG136 (UK; wording from 2004, amended 2019, retained in the
  guideline last updated 26 Feb 2026)** says potassium-chloride salt
  substitutes "should not be used by … people taking some
  antihypertensive drugs, such as ACE inhibitors and angiotensin II
  receptor blockers" (it also lists older people, diabetes, pregnancy,
  and kidney disease; those arms are not censused here).
- **2025 AHA/ACC hypertension guideline** says potassium-based
  substitutes "can be useful … except in the presence of CKD or use of
  drugs that reduce potassium excretion where monitoring of serum
  potassium levels is indicated" — and its footnote explicitly lists ACE
  inhibitors and ARBs among those drugs. Monitor, not avoid.

So the same person is neither clearly included nor excluded by WHO,
told not to use by NICE, and carved out by AHA/ACC 2025 (CKD /
K-excretion-reducing drugs, ACEi/ARB listed, "where monitoring of
serum potassium levels is indicated") — a monitor gate, neither
NICE-style should-not-use nor unconditional inclusion. We counted that
**monitor-first band** in NHANES 2017–March 2020: among non-pregnant
adults ≥18 with a creatinine measurement who have combined hypertension
(diagnosed/medicated **or** exam BP ≥130/80; 114.71M people), the band —
passing narrow exclusions (no kidney flag, serum potassium ≤5.0, no
potassium-sparing diuretic, no potassium supplement) but taking an ACE
inhibitor and/or ARB — is **27.87±0.95% = 31.97±1.87M people**. Counting
the band as inside the narrow-exclusion pool changes that pool from
64.79M (no ACEi/ARB) to 96.76M, a ratio of **1.493×** on the combined
denominator. The honest statement is not "eligible vs left out": it is
unsupervised-eligible vs monitor-first vs should-not-use, depending on
which guidance a clinician follows.

The denominator matters, and both other readings are co-reported, never
quoted bare. On a diagnosed/medicated-only denominator (73.93M) the band
is 30.92M and the pool ratio is 2.123× — mechanically inflated, because
nearly the whole band is already diagnosed. On an exam-only,
undiagnosed denominator (40.78M) the band collapses to 1.05M and the
ratio to 1.028×, because undiagnosed people rarely take ACEi/ARB. Any
quotation of the 2.123× figure without its diagnosed-only denominator —
and without the combined-denominator 1.493× beside it — misstates this
record.

What this does not mean: nobody here is shown to have been denied a salt
substitute, harmed, or under-treated. Actual lite-salt/substitute table
use is low everywhere and indistinguishable by band (2.60±0.77% in the
combined monitor band vs 2.90±0.61% in the no-ACEi/ARB residual,
dietary weights). The strongest caveats: single-visit exam BP and a
single creatinine/potassium measurement, millions that are floors over
the creatinine-measured population, and data (2017–Mar 2020) that
pre-date the 2025 guidelines — this is counterfactual sizing, not an
observed guideline effect.

## Caveats — read first

> **Headline and qualifiers are inseparable.** Estimand: non-pregnant US
> adults ≥18 with a creatinine measurement, NHANES 2017–Mar 2020,
> survey-weighted (WTMECPRP, Taylor SEs). Combined hypertension =
> diagnosed/medicated or single-visit exam BP ≥130/80 (114.71M; millions
> are floors over the creatinine-measured base, and undiagnosed adults
> missing exam BP count as not exam-hypertensive). Monitor-first band =
> passes narrow exclusions (eGFR ≥60 and not told weak kidneys, serum
> K ≤5.0 mmol/L, no potassium-sparing diuretic, no potassium-chloride
> supplement) and takes an ACE inhibitor and/or ARB by explicit
> generic-name list: 27.87±0.95% = 31.97±1.87M; pool ratio 1.493×
> combined, 2.123× diagnosed/medicated-only (30.92M band), 1.028×
> exam-only undiagnosed (1.05M band) — always quote the three together.
> Monitor ≠ exclude; the band is not a denied/harmed/under-treated
> count. Single creatinine (2021 CKD-EPI eGFR, not confirmed CKD),
> single potassium, single-visit BP. NICE wording predates SSaSS (2021)
> though retained Feb 2026; WHO states its guideline is not a clinical
> management guideline. Household/shared-salt exposure is not estimable
> in public NHANES and is not modelled. A reader quoting only this block
> must not become wrong.

![Stacked bars, percent of each hypertension denominator (survey-weighted, NHANES 2017–Mar 2020, non-pregnant adults ≥18 with creatinine measured; millions are floors over that measured population; monitor ≠ exclude). Combined hypertension (114.71M): 56.5% pass narrow exclusions with no ACE inhibitor/ARB, 27.9% are the ACEi/ARB monitor-first band, 15.7% fail kidney/potassium exclusions. Diagnosed/medicated only (73.93M): 37.2%, 41.8%, 20.9%. Exam-only undiagnosed (40.78M): 91.4%, 2.6%, 6.0%. Same values in the key-numbers table below.](figures/fig1_monitor_band.png)

*Figure 1. Monitor-first band by hypertension denominator (combined /
diagnosed-medicated-only / exam-only undiagnosed), NHANES 2017–Mar 2020.
Same numbers in the table below; alt text in `figures/figure-alt.txt`.*

### Key-numbers table

| Denominator (exact) | Cell | n (people) | Estimate ± SE | Weighted population |
|---|---|---|---|---|
| Combined HTN, creatinine base (114.71M) | Fails narrow exclusions | 866 | 15.65% | 17.95M |
| Combined HTN, creatinine base | Passes narrow exclusions (WHO-exemplified reading) | 3,628 | 84.35±1.07% | 96.76M |
| Combined HTN, creatinine base | — monitor-first band (on ACEi and/or ARB) | 1,273 | 27.87±0.95% | 31.97±1.87M |
| Combined HTN, creatinine base | — no ACEi/ARB (residual) | 2,355 | 56.48±1.37% | 64.79M |
| Diagnosed/medicated only (73.93M) | Monitor-first band | 1,214 | 41.83±1.29% | 30.92M |
| Diagnosed/medicated only | No ACEi/ARB (residual) | 1,071 | 37.23±1.60% | 27.53M |
| Exam-only undiagnosed (40.78M) | Monitor-first band | 59 | 2.57±0.40% | 1.05±0.17M |
| Exam-only undiagnosed | No ACEi/ARB (residual) | 1,284 | 91.39±1.20% | 37.26M |

*Survey-weighted; Taylor-linearized SEs (SDMVSTRA/SDMVPSU); pp =
percentage points. Pool ratio (passes narrow ÷ residual): 1.493×
combined, 2.123× diagnosed/medicated-only, 1.028× exam-only — quote
together. The band is 33.04±1.17% of everyone passing the narrow
exclusions on the combined denominator. Every number exists in
`results/` and is regenerated by `reproduce.sh`.*

**Public data:** NHANES 2017–Mar 2020 pre-pandemic public-use files,
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/ — raw
participant-level data not redistributed; [`download_data.py`](download_data.py)
fetches from source. **Licenses:** code MIT ([`LICENSE-MIT`](LICENSE-MIT));
notes, figures, derived aggregates CC BY 4.0
([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)); source data and
guideline/label text under their own terms. **Reproduce:**
`bash reproduce.sh` (scratch outside package).
**Words used below:** *narrow exclusions* = kidney flag / K>5.0 /
potassium-sparing diuretic / potassium supplement (the WHO-exemplified
set); *monitor-first band* = passes narrow exclusions, on ACEi/ARB;
*residual* = passes narrow exclusions, no ACEi/ARB; *receipt* = how
operational sources (labels, patient guidance, programmes, payers)
actually treat the band.

## The gates compared

| Source (issuer, date) | Gate text (short verbatim) | Operational gate here | Unobservable in data |
|---|---|---|---|
| WHO LSSS guideline, 2025 | switch to potassium substitute, excluding kidney impairment / compromised potassium excretion (exemplified: potassium-sparing diuretics, potassium supplements; ACEi/ARB unnamed) | Narrow exclusions L3; band counted inside | Whether WHO intends ACEi/ARB inside "compromised excretion" — the ambiguity is the finding |
| NICE NG136 rec. 1.4.5 (2004 wording, amended 2019, retained 26 Feb 2026) | salt substitutes "should not be used by … people taking some antihypertensive drugs, such as ACE inhibitors and angiotensin II receptor blockers" | Band counted outside | Older-people/diabetes/pregnancy arms not censused (diabetes is a sensitivity only) |
| 2025 AHA/ACC hypertension guideline | substitutes "can be useful … except in the presence of CKD or use of drugs that reduce potassium excretion where monitoring of serum potassium levels is indicated" (footnote lists ACEi/ARB) | Band = monitor-first (third state, neither in nor out) | Whether monitoring actually happens; dose/adherence/indication |

Crossed-definition check (all in `results/aggregates.csv`): complete-case
exam+creatinine combined denominator 109.18M, band 30.00±1.83M, ratio
1.477×; exam readings 2–3 only: band 30.00M, ratio 1.480×; ≥140/90
combined: 83.50M denominator, band 29.46M (35.28%), ratio 1.756×.
ACEi-only 19.34M, ARB-only 12.62M, both ~0.01M (combined). Diabetes
sensitivity: residual without diabetes 50.40% (57.81M) — SSaSS included
diabetics, so diabetes is never a headline exclusion here. Adding
potassium citrate to the supplement exclusion leaves the band unchanged
at 31.97M (narrow pool 96.76M → 96.74M).

## Claim, and what is not claimed

**Claim.** In NHANES 2017–Mar 2020, among non-pregnant adults ≥18 with
creatinine measured and combined hypertension (114.71M), 27.87±0.95%
(31.97±1.87M) pass narrow salt-substitute exclusions but take an ACE
inhibitor/ARB — a monitor-first band that WHO neither clearly includes nor excludes, NICE
(2004/2019 wording, retained Feb 2026) says should not use, and
2025 AHA/ACC says use with serum-potassium monitoring. The pool ratio
from counting the band inside is denominator-dependent: 1.493× combined,
2.123× diagnosed/medicated-only, 1.028× exam-only undiagnosed. Within
the band, monitoring is not ceremonial for a substantial minority:
16.01±2.16% (5.12M) already sit at serum K 4.5–5.0 mmol/L and
20.99±1.57% (6.71M) at eGFR 60–75; 37.96±1.55% (12.13M) have diabetes
and 40.74±2.38% (13.02M) are ≥65. Operational sources split all three
ways (receipt census below), including exclude-in-practice and
include-without-exclusion poles, with no payer gate found.

**Not claimed:** no one is shown denied, harmed, or under-treated; no
benefit/harm estimate for the band; no use-trend claim; no
guideline-discordance discovery (Xu et al. 2024 own that, below); no
global modelling (Huang et al. 2026 own that); monitor-first is not a
synonym for excluded, and the diagnosed-only 2.123× ratio is never a
standalone headline.

## Headline results

Design-based estimates throughout: WTMECPRP weights (WTDRD1PP for
dietary receipt rows), Taylor linearization over SDMVSTRA/SDMVPSU.
Machine-readable results: `results/aggregates.csv` (126 rows: 10 panels
× rungs + 6 receipt rows), `results/substrata.csv` (monitoring-yield
substrata), `results/means.csv` (band vs residual weighted means:
serum K 4.09 vs 4.09 mmol/L, eGFR 89.9 vs 97.2, age 60.9 vs 49.3),
`results/receipt_census.csv`; columns in `results/DATA-DICTIONARY.md`.

Monitoring-yield substrata (share of the combined-denominator band,
`results/substrata.csv`): diabetes 37.96±1.55% (12.13M), age ≥65
40.74±2.38% (13.02M), age ≥75 13.04±1.40% (4.17M), serum K 4.5–5.0
16.01±2.16% (5.12M; residual K ≥4.5 is 13.22±1.97%), eGFR 60–75
20.99±1.57% (6.71M), eGFR 60–90 47.18±2.33% (15.08M),
married/partnered 66.04±1.89% (21.11M; residual 64.17%). Roughly a
sixth to a fifth of the band already sits near a potassium or kidney
threshold, so a monitor-first gate would actually bite there — that,
not uptake, is the honest yield leg: receipt use is indistinguishable
by band (2.60±0.77% band vs 2.90±0.61% residual).

Prestated kills and verdicts are in `PRESTATE.md`; gates still owed
before any promotion are in `GATES.md`. Sensitivities run, including
the ones that shrink the headline, are listed under "The gates
compared" and in `results/aggregates.csv`.

## Receipt census: how the band is treated in practice

Twelve codable operational sources plus a payer null
(`results/receipt_census.csv`, searched 2026-12-30). Divergence is real
in both directions — this is not guideline-text-only:

| Treatment of ACEi/ARB users | Sources |
|---|---|
| **Exclude / do-not-use in practice** | NHS ramipril patient page (reviewed Mar 2026): "Do not use salt substitutes such as Lo-Salt"; Rotherham NHS FT heart-failure potassium page (HF context); Bangladesh CHW LSSS programme protocol (excludes ACEi/ARB households outright); NICE NG136 (should-not-use, 2004/2019 wording retained Feb 2026) |
| **Monitor gate** | FDA lisinopril label (not without consulting physician; periodic serum K); Morton Lite Salt retail label (physician approval for restricted diets); Mayo Clinic; UW Health patient handout |
| **Include without ACEi/ARB exclusion** | India LSSS consensus (conference 02 Dec 2025, statement disseminated 2026; do not routinely exclude ACEi/ARB/elderly/diabetes); SSaSS (~22.8% ACEi/ARB, no routine K testing, as reported via Wei 2026); ESC 2024 as quoted in secondary position paper (exclude only moderate–advanced CKD; ESC primary not fetched, cited as secondary); WHO 2025 (ACEi/ARB unnamed, exemplar-only) |
| **Payer** | **No gate found** — no coverage/medical-policy gate for an over-the-counter food product was found (searched 2026-12-30). The payer leg is a null; it is stated, not filled in. |

## Prior work, and novelty stated narrowly

- **Wei et al., Hypertension 2026** (https://pmc.ncbi.nlm.nih.gov/articles/PMC12919642/)
  own use trends and eligible-use (2.3–5.1%); their "eligible" definition
  (eGFR ≥60, no potassium-excretion-reducing medication) implicitly
  excludes this band without censusing it. No band size or denominator
  decomposition. Nothing about use trends is claimed as new here.
- **Xu et al., Hypertension 2024;81:400–414** (https://pmc.ncbi.nlm.nih.gov/articles/PMC10863666/)
  already own guideline-discordance-in-text (32 hypertension + 14 kidney
  guidelines, "incomplete and inconsistent"; quotes the NICE ACEi/ARB
  should-not-use wording) and proposed draft wording excluding only
  advanced CKD / potassium supplement / potassium-sparing diuretic.
  Discordance discovery is not claimed here.
- **Huang et al., Nature Health, Nov 2026** (193-country modelling)
  own global benefit/harm modelling; the harm arm is advanced CKD only,
  with no ACEi/ARB band.
- **India consensus (George Institute/RTSL, Dec 2025)** owns the
  do-not-routinely-exclude policy position.

**Residue, one sentence:** nobody has censused the US ACEi/ARB
monitor-first band (31.97M combined / 30.92M diagnosed-medicated /
1.05M exam-only), its 1.493×-vs-2.123×-vs-1.028× denominator
dependence, its monitoring-yield substrata, or the operational
exclude-vs-monitor-vs-include split that band faces in practice. That
residue — and only that — is this record's claim.

## Methods

Estimand and denominators are defined in the caveats block. Inclusion:
age ≥18, not pregnant (RIDEXPRG ≠ 1), creatinine measured (LBXSCR).
Combined hypertension: diagnosed/medicated (BPQ020 = 1 or BPQ050A = 1)
or exam BP ≥130/80 (mean of available oscillometric readings
BPXOSY1–3/BPXODI1–3); undiagnosed adults missing exam BP count as not
exam-hypertensive, so millions are floors. Kidney flag: eGFR <60
(2021 CKD-EPI creatinine, race-free) or told weak kidneys (KIQ022 = 1).
Hyperkalaemia flag: serum K >5.0 mmol/L (LBXSKSI). Diabetes
(sensitivity only): DIQ010 = 1 or HbA1c ≥6.5%.

Drug flags use **explicit generic-name lists** matched on whole tokens
of the prescription-medication inventory name (RXDDRUG), never
substrings: ACE inhibitors benazepril, captopril, enalapril, fosinopril,
lisinopril, moexipril, perindopril, quinapril, ramipril, trandolapril;
ARBs azilsartan, candesartan, eprosartan, irbesartan, losartan,
olmesartan, telmisartan, valsartan (sacubitril/valsartan counts as ARB
via its valsartan token); potassium-sparing spironolactone, eplerenone,
amiloride, triamterene, finerenone; potassium supplement = the exact
phrase "potassium chloride". Audit: a naive "-pril" substring search
false-positives 2 medication rows ("lidocaine; prilocaine topical"),
neither in the combined denominator — zero aggregate impact, but the
explicit lists are what the code ships. Dose, adherence, and indication
are unobserved. Software pinned in `requirements.txt`.

Household/shared-salt exposure (WHO: do not use in a family meal eaten
by an at-risk member) is not estimable in public NHANES — the public
demographics file carries no household identifier or household size —
and is not modelled. A MEPS Household Component family-linkage
sensitivity is feasible in principle (no labs, no exam BP, family ≠
shared-salt household) and is gated as optional in `GATES.md`, never as
a headline. 2021–23 public files carry no drug names, so medication
rungs cannot replicate there.

## Data and provenance

Summary here; full detail in `DATA_PROVENANCE.md`: fresh-download URLs,
access date, SHA-256, and row counts per file. Aggregates only in this
package; raw participant-level data is never redistributed and
`reproduce.sh` deletes its scratch copy.

## Limitations

Cross-sectional; single creatinine/potassium (eGFR not confirmed CKD)
and single-visit exam BP (white-coat/masked misclassification remains).
Millions are floors over creatinine-measured adults. Medication flags
are name-based; dose/adherence/indication unobserved. WHO states its
guideline is not a clinical management guideline; NICE wording predates
SSaSS (2021) though retained at the Feb 2026 update — vintage is stated
wherever discordance is claimed. Data pre-date the 2025 guidelines:
counterfactual sizing, not observed guideline effects. Household
sharing not estimable (above). Receipt census is a codable-source
census (n = 12 + payer null), not a prevalence-weighted measure of what
any individual patient was told. This record does not advise any
individual to start or avoid a salt substitute; that decision belongs
with their clinician. What would change the conclusion: NICE/WHO
revising the ACEi/ARB wording, a US programme or payer adopting an
ACEi/ARB gate, or a household-linkage sensitivity showing large
shared-salt spillover.

## Reproduction

`bash reproduce.sh` — downloads the public NHANES files to scratch
outside the package (SHA-256 + row-count verified), recomputes
aggregates/substrata/means, prints MATCH/MISMATCH per headline
(combined denominator, band %, band millions, diagnosed and exam-only
band millions, three pool ratios) and per results file, exits non-zero
on any mismatch. Python 3; deps in `requirements.txt`.
`code/make_figure.py` regenerates Figure 1 from `results/aggregates.csv`.

## AI-use disclosure

Substantial AI assistance: candidate generation, analysis code,
drafting, independent reruns, and attacker audits by Muse agents
directed by Tanmay Patil. Independent rerun from freshly downloaded
source data with separately written code matched all 126 aggregate rows
exactly (see `CHANGELOG.md`). Human responsibility for the record is
Tanmay Patil's.

## Repository layout

`README.md` this record · `PRESTATE.md` prestated kills/saves ·
`GATES.md` gates owed · `DATA_PROVENANCE.md` sources/hashes ·
`ACCESSIBILITY.md` figure accessibility · `CHANGELOG.md` version/rerun
log · `INDEX-LINE.md` proposed index entry · `LICENSES.md`,
`LICENSE-MIT`, `LICENSE-CC-BY-4.0` · `requirements.txt` ·
`download_data.py` fetch+verify source data to scratch ·
`reproduce.sh` fresh-download recompute + MATCH assert ·
`staging_screen.sh` allowlist/raw-data/held-term screen ·
`STAGING-ALLOWLIST.md` exact staged file list ·
`code/analyze.py` census code · `code/make_figure.py` Figure 1 ·
`figures/fig1_monitor_band.png` + `figures/figure-alt.txt` ·
`results/aggregates.csv`, `results/substrata.csv`, `results/means.csv`,
`results/receipt_census.csv`, `results/DATA-DICTIONARY.md`.

## How to cite

Tanmay Patil, "The monitor-first band: 31.97M US adults with
hypertension pass narrow salt-substitute exclusions but take an ACE
inhibitor/ARB — neither clearly included nor excluded by WHO, should-not-use per NICE,
monitor-potassium per 2025 AHA/ACC (NHANES 2017–Mar 2020; monitor ≠
exclude)", Preliminary digital research record, Biology Research
Records, 2026-12-30. Quote numbers only with their qualifiers
(denominator, era, creatinine-measured floor, monitor ≠ exclude).

## License

Code MIT; text/figures/derived aggregates CC BY 4.0; source data and
quoted guideline/label text under their own terms. See `LICENSES.md`.

## Sources

- WHO 2025 LSSS guideline: https://www.ncbi.nlm.nih.gov/sites/books/NBK612035/
- NICE NG136: https://www.nice.org.uk/guidance/ng136/chapter/recommendations
- 2025 AHA/ACC hypertension guideline slide set (recommendation + drug footnote): https://professional.heart.org/en/-/media/PHD-Files-2/Science-News/2/2025/2025-High-Blood-Pressure-GL/2025-High-Blood-Pressure-Guideline-Slide-Set.pdf
- Wei et al., Hypertension 2026: https://pmc.ncbi.nlm.nih.gov/articles/PMC12919642/
- Xu et al., Hypertension 2024;81:400–414: https://pmc.ncbi.nlm.nih.gov/articles/PMC10863666/
- Huang et al., Nature Health, Nov 2026 (global modelling; harm arm advanced CKD only)
- NHS ramipril patient page: https://www.nhs.uk/medicines/ramipril/common-questions-about-ramipril/
- NHANES 2017–Mar 2020 files: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_BPXO.htm
- Receipt-census sources: `results/receipt_census.csv` (URL per row)
