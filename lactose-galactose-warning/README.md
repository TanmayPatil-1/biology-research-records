# Galactose-intolerance warning language in US oral drug labels listing lactose: a label-document census (Preliminary)

[← Back to Biology Research Records — index](../README.md)

**Status: Preliminary** — research record / working analysis, 2026-12-30.
Not peer-reviewed. **Not clinical guidance** — do not use this record to
decide whether any patient can take any medicine.

Produced with substantial AI assistance (Muse agents directed by Tanmay
Patil); responsibility for the work is Tanmay Patil's. This record makes
no first, discovery, or priority claim. Status does not transfer or
inherit through citation, grouping, or linking.

**Contents:** [In plain language](#in-plain-language) ·
[Key numbers](#key-numbers) · [Figure](#figure) · [Claim](#claim) ·
[Denominator](#denominator) · [Results](#results) ·
[Limits — read before citing](#limits--read-before-citing) ·
[Words used](#words-used) · [Reproduce](#reproduce) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[How to cite](#how-to-cite)

## In plain language

Lactose (milk sugar) is a common inactive ingredient — an excipient, a
non-active filler — in oral tablets and capsules. For most people that
is unremarkable, and this record is **not** about ordinary lactose
intolerance. It is about rare inherited conditions — hereditary
galactose intolerance, total lactase deficiency (older wording: Lapp
lactase deficiency), and glucose-galactose malabsorption — for which
the European excipient annex carries a zero-threshold warning text for
every oral medicine containing lactose, however little. We counted how
often current US label *documents* whose composition lists lactose
carry any galactose warning, and how often they state the lactose
amount. In prescription oral labels the warning appears in
38/2,864 (1.3%) of documents and a hand-adjudicated amount is stated
in 18/2,864 (0.6%). Composition listing does identify lactose
presence; what is usually missing is the condition warning and the
amount, so exposure cannot be dose-judged from US labeling alone.
**No US mandate found** (search-bounded, 2026-12-30) for such a
warning or amount declaration in general oral drug labeling, apart
from a >5 g/day antacid milk-allergy statement, so absence is **not**
noncompliance. No metabolic/genetics adjudication has been done and
nobody has been contacted; whether these absences matter clinically
at real doses is unjudged. Adjudication is owed before any Settled
status.

## Key numbers

Snapshot 2026-12-30 (openFDA drug/label, `meta.last_updated`
2026-12-29); labels effective 2024–2026, original packager unless
stated. Documents, not drugs, prescriptions, or patients.
Machine-readable copies: `results/key_numbers.csv`,
`results/summary.json`.

| Stratum | Documents |
|---|---:|
| Rx oral: galactose in warnings/contraindications/precautions | 38/2,864 (1.3%) |
| Rx oral: galactose anywhere in label | 44/2,864 (1.5%) |
| Rx oral: galactose in patient sections | 12/2,864 (0.4%) |
| Rx oral: lactose amount stated (hand-adjudicated) | 18/2,864 (0.6%) |
| OTC: galactose anywhere in label (different denominator field, see below) | 7/2,063 (0.3%) |
| Rx all-packager incl. repackagers, lactulose excluded: galactose warning | 62/10,306 (0.6%) |

Warning-bearing prescription documents are concentrated in six
generics — voriconazole (11), nilotinib (8), everolimus (8),
nifedipine (5), bromocriptine (4), lomitapide (2); the top three are
68% of warning-bearing documents but 2.9% of the denominator. Whether
that concentration is dose-selected or brand-template provenance
cannot be distinguished from these labels, because no
warning-bearing document states a lactose amount (overlap 0/38) and
amounts are almost never stated anywhere; the claim below is
therefore restricted to asymmetry plus amount-opacity, with
dose-triage named as open. Repackagers dilute rather than inflate
presence (62/10,306 (0.6%) all-packager vs 38/2,864 (1.3%)
original-packager, both lactulose-excluded), and searching the whole
label instead of warning fields rescues only 6 of 2,826
warning-absent documents (0.2%).

## Figure

![Bar chart: galactose-intolerance warning language and stated lactose amount in US oral drug label documents listing lactose, snapshot 2026-12-30. Prescription (Rx) oral labels: galactose in warnings, contraindications or precautions 38/2,864 (1.3%); galactose anywhere in the label 44/2,864 (1.5%); galactose in patient sections 12/2,864 (0.4%); lactose amount stated, hand-adjudicated, 18/2,864 (0.6%). Over-the-counter (OTC) labels, different denominator field: galactose anywhere 7/2,063 (0.3%). Rx labels including repackagers, lactulose excluded: galactose warning 62/10,306 (0.6%). Documents, not drugs or patients. Absence of the warning is not proof of regulatory error: no US mandate for it was found; the European annex carries zero-threshold warning text.](figures/fig1.png)

Figure 1. Source `results/summary.json` / `results/key_numbers.csv`.
Bar scale: full width = 100%. Alt text also in `figures/fig1-alt.txt`.

## Claim

> Among 2,864 modern (effective 2024–2026) original-packager US
> prescription oral label **documents** whose description lists
> lactose (lactulose-active documents excluded; documents, not drugs
> or patients), 38 (1.3%) mention galactose in
> warnings/contraindications/precautions and 18 (0.6%,
> hand-adjudicated) state a lactose amount — so for the rare
> hereditary conditions the EU annex names at zero threshold
> (galactose intolerance, total lactase deficiency,
> glucose-galactose malabsorption; not common lactose intolerance),
> US labeling usually neither warns nor states the dose, and dose
> cannot be judged from the label. No US mandate for such a warning
> or amount was found (search-bounded; >5 g/day antacid milk-allergy
> statement excepted), so this absence is not noncompliance. No
> metabolic adjudication has been done; clinical significance at
> real doses is unjudged. Not clinical guidance.

The European anchor, stated precisely: the excipient annex lactose
row (oral, zero threshold) gives package-leaflet text "If you have
been told by your doctor that you have an intolerance to some sugars,
contact your doctor before taking this medicinal product," with an
SmPC proposal that patients with rare hereditary problems of
galactose intolerance, total lactase deficiency or glucose-galactose
malabsorption should not take the medicine. Those are two different
texts and are not merged here. The annex requires an amount only at
the 5 g/dose row; EU SmPCs in practice state lactose amounts, but no
zero-threshold annex amount mandate is claimed in this record.

Novelty is quantification only, search-bounded, with no priority
claim. Prior work already described US amount-opacity and the EMA/US
asymmetry in subsets: JAAD Reviews 2026 (35 dermatologic medicines;
quantities largely unavailable from US labeling, EU SmPC quantities
25.97–171 mg/dose) and J Am Pharm Assoc 2025 (635 leaflets scanned,
25.35% of lactose-containing leaflets specify an exact amount; not a
US SPL census and not directly comparable), plus a Cureus 2026 census
of declared inactive ingredients in US oral listings (declaration
prevalence, not warning presence). What this record adds is warning
presence jointly with amount presence at US SPL-census scale, with
lactulose decontamination, dedup, relocation and repackager checks.
It differs from the adjacent sorbitol/hereditary-fructose-intolerance
analysis in excipient, conditions and frame (galactosemia-spectrum
conditions are not lactose intolerance and not fructose
intolerance), and from mandated-excipient-warning records in
expectation tier: here the warning text is European, with no US
specific mandate found; rates must not be pooled across those
records.

## Denominator

Prescription stratum: openFDA drug/label, human prescription, oral
route, effective 2024–2026, original packager, lactose listed in the
description field, excluding lactulose-active documents (lactulose
is an active ingredient whose own galactosemia-diet contraindication
contaminated the naive numerator: 16 of 54 naive warning documents;
pre-exclusion frame 2,880 documents). The frame is
"description-listed" lactose; labels listing lactose only in
structured product data or inactive-ingredient fields would be
missed. OTC stratum: denominator field differs
(`inactive_ingredient` listing lactose; OTC labels have no
description field), no route restriction in the headline OTC cell
(oral-only sensitivity 7/2,003 anywhere) — the Rx/OTC field
asymmetry is stated wherever both appear, and Rx and OTC are never
pooled. Numerator: "galactose" in warnings, contraindications or
precautions (headline; EMA-exact phrases give the identical
38/2,864), anywhere in the whole label including patient Medication
Guide / package-insert fields (relocation check), patient sections
alone, principal display panel (0/2,864), and a stated amount
(strict syntactic number-plus-unit attachment to lactose in the
description, hand-adjudicated; see Results). Exact definitions are
frozen in `PRESTATE.md`; census code is in `code/`.

## Results

The ladder is flat: warning fields 38/2,864 (1.3%), whole label
44/2,864 (1.5%), patient sections 12/2,864 (0.4%), principal display
panel 0/2,864 — relocation to patient-facing sections rescues only
6/2,826 warning-absent documents (0.2%). Substitute language among
warning-absent documents is also rare and non-equivalent: whole-label
"lactose intolerance"-type terms in 40/2,826 (1.4%), concentrated in
colchicine and lenalidomide templates and addressing common lactose
intolerance, not the annex-named rare conditions.

Dedup does not collapse the absence: generic × manufacturer ×
form-set units 38/2,694 (1.4%), generics 7/704 (1.0%), substance sets
7/640 (1.1%). Form-set is derived from the dosage-forms-and-strengths
section (openFDA has no dosage-form field; unknown for 32% of Rx
documents). Era split by effective year — 2024: 5/514 (1.0%),
2025: 6/811 (0.7%), 2026: 27/1,539 (1.8%) — tracks SPL
recertification of the same templates, not new adoption; do not read
it as a trend.

Amount: a screen-stage phrase search ("mg lactose" co-occurrence)
gave 37/2,864 and was a search artifact; never quote it. A strict
syntactic classifier flagged 23/2,864, of which hand adjudication
confirmed 18 true oral amounts (temozolomide and lofexidine
templates) and 5 false or ambiguous; an independent audit of the
phrase-search hits found 19 true amounts. Either way the stated-amount
rate is at most 0.7%, and the publishable figure is the
hand-adjudicated 18/2,864 (0.6%) under the strict rule, with
23/2,864 (0.8%) as classifier upper bound. No warning-bearing
document states an amount.

Hand-validation: all 38 warning-bearing documents read — lactose an
inactive excipient and warning addressing the annex-named conditions
in 38/38. Seeded warning-absent sample 40: lactose excipient 40/40,
galactose anywhere 0/40. Amount-absent sample 40: 0 missed amounts.
DailyMed spot-check of 12 warning-absent documents: 12/12 retrieved,
lactose present 12/12, galactose 0/12. An independent re-run
reproduced every headline cell exactly on the same snapshot.

## Limits — read before citing

- **Not clinical guidance.** Nothing here estimates any patient's
  risk or supports giving/withholding any medicine. The conditions
  named are rare inherited disorders, not common lactose intolerance;
  do not paraphrase this record as being about lactose intolerance,
  and do not borrow lactose-intolerance prevalence for these
  conditions or vice versa.
- Absence is not noncompliance, error, or proof of unsafe labeling:
  no US mandate requiring this warning was found (search-bounded;
  antacid exception above). Presence tracks brand templates, not
  necessarily risk; dose-selected vs template-provenance explanations
  are indistinguishable on this evidence.
- Documents ≠ drugs: deduped rates are reported in Results, but the
  headline unit is the label document. Marketed status of denominator
  SPLs is unverified.
- No metabolic/genetics adjudication has been done and nobody has
  been contacted; whether these absences matter clinically at real
  doses is unjudged. Adjudication is owed before any Settled status.
  Hand-validation above is same-programme AI-agent hand-reading, not
  external peer review.
- Composition capture via the description field can miss lactose
  listed only elsewhere; the amount classifier's precision after one
  documented repair was 78% (18/23), which is why the amount figure
  is hand-adjudicated rather than raw classifier output. Carton
  images beyond SPL text were not checked. Snapshot drift: labels
  revise; re-run `bash reproduce.sh` before quoting later.

## Words used

- **Excipient:** an inactive ingredient (filler, binder, coating).
  **Lactose:** milk sugar, used as a tablet filler. **Galactose:** a
  sugar unit in lactose. **Hereditary galactose intolerance /
  galactosemia, total lactase deficiency (older: Lapp lactase
  deficiency), glucose-galactose malabsorption:** rare inherited
  conditions named in the European warning text; distinct from
  common lactose intolerance.
- **SPL:** structured product label, the machine-readable US label
  document. **openFDA:** FDA's public API over label documents.
  **Original packager:** manufacturer/packager of record, not a
  repackager. **Rx / OTC:** prescription / over-the-counter.
  **Zero-threshold:** the European warning text applies at any
  amount.

## Reproduce

Python 3, standard library for the census, matplotlib for the figure
(see `requirements.txt`). `bash reproduce.sh` runs in a scratch copy,
re-fetches the openFDA frame into scratch outside the package (raw
documents are never redistributed, see `data/README.txt`),
reclassifies, and regenerates Figure 1 from `results/summary.json`.
The live census outputs the strict-classifier amount count
(23/2,864 at snapshot); the committed amount figure is the
hand-adjudicated 18/2,864 explained in Results. Counts will drift
as openFDA updates; compare against the committed snapshot
(`meta.last_updated` 2026-12-29).

```bash
bash reproduce.sh
```

## AI-use disclosure

See [AI_DISCLOSURE.md](AI_DISCLOSURE.md). Summary: substantial AI
assistance (screening, census querying, code, figure, drafting);
human responsibility Tanmay Patil; hand-validation is same-programme
AI-agent hand-reading; metabolic/genetics adjudication: none yet,
nobody contacted — descriptive census only, no clinical judgment
claimed.

## License

Code: MIT (`LICENSE-MIT`). Text, figures and derived aggregates:
CC BY 4.0 (`LICENSE-CC-BY-4.0`). Source data are FDA label documents
via openFDA; they are not relicensed here. Attribute openFDA/FDA as
source.

## How to cite

Patil, T. Galactose-intolerance warning language in US oral drug labels listing lactose: a label-document census (`lactose-galactose-warning/`). Biology Research Records,
Preliminary record, 2026-12-30. Cite the repository URL, version,
commit, and snapshot date you read; no DOI assigned. Quote the claim
with its qualifiers: documents not drugs, rare-condition framing (not
lactose intolerance), no US mandate found, not clinical guidance.
