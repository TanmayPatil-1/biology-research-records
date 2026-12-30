# Croatia pharmacist-led medication management: applying the paper's own Tables 5/6 inputs flips its modelled net from +€92,869 to −€786,632

**Status: Preliminary. Not peer reviewed. AI-assisted (see disclosure below).**
Do not quote the corrected figure as observed savings — it is a recalculation
of a published model, not money that was measured or spent.

**Headline, with its qualifiers kept together:** In Mucalo et al.,
*Healthcare* 2022, a model of pharmacist-led Comprehensive Medication
Management (CMM) in Croatia, the Results-text savings figure
(€7,787,765.60; abstract: €7,787,765) exceeds the savings in the
paper's own tables (€7,757,094) by €30,671.60. Separately, the
savings table (Table 11) contains two reference-type substitutions
(consistent with locked spreadsheet references; the workbook was
not seen). Correcting only those two
errors — *assuming* the input tables (Tables 5 and 6) are the intended
inputs — flips the 3-year net from **+€92,869** (+€0.67 per
patient-year, over 138,308 patient-years) to **−€786,632**
(−€5.69 per patient-year). In model terms that is "dominant"
(cost-saving), which contradicts the paper's discussion wording that
the service is "not necessarily dominant" and carries a "modest cost."
The amounts are small in absolute terms, affordability is unchanged
either way, 138,308 is patient-years (not 138,308 unique patients),
and an inconsistency like this is not evidence of fraud. Figures are
rounded to the nearest euro; components may not sum (exact correction
€879,498).

## Plain-language summary

Pharmacists in Croatia were modelled as reviewing medicines for people
with cardiovascular disease (heart and blood-vessel disease), with or
without type 2 diabetes, over 2022–2024. The model adds up what the
service would cost (pharmacist time, training, and extra medicines)
and subtracts what it might save (fewer clinic visits, fewer heart
attacks, strokes, and similar events). As printed, costs slightly
exceed savings: a net cost of about €93 thousand over three years,
under €1 per patient per year.

We re-typed the paper's own published inputs and recomputed every
savings cell. Two reference-type substitutions in Table 11 (consistent with
locked spreadsheet references; the workbook was not seen) explain
the printed numbers almost exactly:

1. Two rows used the wrong disease group's event rate, which
   *overstated* savings by €783,987.
2. Six rows used the wrong event price (the €864.79 price of a fatal
   heart attack, repeated for three other event types), which
   *understated* savings by €1,663,486.

Fixing both raises modelled savings by €879,500 — a model correction
assuming Tables 5/6 were the intended inputs, not observed savings;
affordability is unchanged either way and the absolute amounts are
small — more than the printed
net cost, so the sign flips: the model becomes cost-saving by about
€787 thousand over three years — still only about €5.69 per
patient-year. A third, smaller mismatch (€30,671.60) sits between the
Results-text sentence and the tables; on its own it changes no conclusion.

This does **not** show the service actually saves money in practice.
It shows the paper's printed conclusion ("modest cost") does not follow
from the paper's own stated inputs, under the assumption above.

## Words used in this record

- **CMM (Comprehensive Medication Management):** a pharmacist-led
  service that reviews all of a patient's medicines.
- **Budget impact:** modelled costs minus modelled savings over a set
  period. Positive here means a net cost; negative means a net saving.
- **Patient-year:** one patient enrolled for one year. Someone enrolled
  in all three years counts three times. 138,308 patient-years is the
  sum of yearly enrolments (32,542 + 46,014 + 59,752), not a count of
  distinct people.
- **Dominant:** in health-economics models, an intervention that is
  both cheaper and at least as effective as the alternative. Here it
  refers only to the model's cost side flipping sign.
- **Incidence:** how often an event (for example a stroke) occurs,
  here per 1,000 patients per year.
- **DRG (diagnosis-related group):** a standard hospital payment
  category; the paper prices events from the Croatian Health Insurance
  Fund (CHIF) DRG catalogue plus rehabilitation.
- **Reference-type substitution:** printed cells that exactly match
  computing with the wrong row's input (for example, another disease
  group's rate), consistent with a spreadsheet formula pointing at
  the wrong cell; the workbook was not seen, so the mechanism is
  inference, while the substitutions themselves are exact.

## Results

All amounts in euros (€), 2022–2024 horizon, as in the paper.

### Costs, savings, and net: printed vs recalculated

| Item | As printed | Recalculated from the paper's own inputs |
|---|---:|---:|
| Patient-years (Table 2 sum) | 138,308 | 138,308 |
| Total costs, 3 years (Table 9) | €7,849,962 | €7,849,962 |
| Savings: avoided services (Table 10) | €1,147,267 | €1,147,267 retained as printed (formula at an inferred 2 visits/patient-year: €1,147,231; using it would move the net by €36) |
| Savings: avoided events (Table 11) | €6,609,827 | €7,489,327 |
| Total savings (Tables 10 + 11) | €7,757,094 | €8,636,594 |
| Savings stated in Results text (abstract rounds to €7,787,765) | €7,787,765.60 | €30,671.60 above the tables |
| **Net (costs − savings), 3 years** | **+€92,869** | **−€786,632** |
| Net per patient-year | +€0.67 | −€5.69 |
| Avoided events (Table 12) | 2,742 | 2,377 |

Notes: costs are Table 9 as printed (year-legs within €1 rounding).
The printed headline net (+€92,869) follows the tables
(€7,849,962 − €7,757,094 = €92,868, a €1 rounding difference), not the
Results-text sentence. A reader using only the abstract's two legs gets
+€62,196 (+€0.45 per patient-year), understating the headline net by
about a third. Costs are €56.76 per patient-year either way.

### The two Table 11 substitutions

| Substitution | Rows affected | Wrong input used | Intended input (Tables 5/6) | Effect on savings |
|---|---|---|---|---:|
| 1. Wrong incidence row | Stroke, CVD-only; fatal heart attack (MI), CVD-only | Diabetes+CVD rates: 14.60 and 18.00 per 1,000 | CVD-only rates: 7.70 and 8.70 per 1,000 | Overstates by €783,987 |
| 2. Wrong price row | Nonfatal MI, angina, revascularization — both groups (6 rows) | €864.79 (fatal-MI total) for all | €2,982.20 / €2,303.51 / €2,237.83 | Understates by €1,663,486 |

Net correction: +€879,500 of savings (exact €879,498; rounded
components may not sum). Applying exactly these two substitutions
to the paper's inputs reproduces all 36 printed Table 11 year-cells
to within €8.57 (encoded in `reproduce.py`) — the signature of
locked cell references rather than an alternative costing choice.
Every printed year-cell in the six price-substitution rows equals
unrounded avoided events × €864.79 to within €1.32 (row totals
within €1.08). No text in the paper states such a choice; the
methods say incidence is by disease group (Table 5) and event costs
are the printed Table 6 totals. Stroke risk reduction uses the
unrounded 31.5% (35% × 0.9; Table 5 prints 32% rounded,
after-incidence confirms 31.5%). Table 6 totals are taken as
intended, including fatal MI at €864.79 excluding the €1,176
rehabilitation column despite methods text saying rehabilitation
was added to all events; including it would deepen the corrected
net by ~€340,000, so the correction as stated is conservative. Avoided-event counts in Table 12 carry
the same incidence error (stroke in CVD-only: 436 printed vs 230 from
own inputs; fatal MI in CVD-only: 307 vs 149).

### Sensitivity: what if savings were smaller or larger?

Sensitivity (both savings legs scaled, equivalent to the paper's
two-rate analysis in Table 13):

| Savings scenario | Net as printed | Net after correction |
|---|---:|---:|
| +5% | −€294,987 | −€1,218,462 |
| −5% | +€480,723 | −€354,802 |
| −20% | +€1,644,287 | +€940,687 |
| −40% | +€3,195,706 | +€2,668,006 |

After correction, modelled benefits could fall 9.1% before a net cost
appears. As printed, benefits needed to be 1.2% higher just to break
even.

![Bar chart of the 3-year net budget impact in euros. The printed net is a small positive bar at +92,869 euros (a net cost). The corrected net, assuming Tables 5 and 6 are the intended inputs, is a negative bar at −786,632 euros (a modelled saving). A zero line separates net cost above from modelled saving below. Both amounts are small: +0.67 and −5.69 euros per patient-year over 138,308 patient-years.](figures/fig1-net-printed-vs-corrected.svg)

*Figure 1. Printed vs corrected 3-year net. The correction assumes
Tables 5/6 inputs were intended; the corrected bar is a model
recalculation, not observed savings.*

## How this was checked

Every Table 11 row was recomputed as: patients in group (Table 2,
summed over 2022–2024) × incidence ÷ 1,000 (Table 5) × risk-reduction
share (Table 5) × event cost (Table 6). Table 10 was recomputed from
Table 4 rates × an inferred 2 visits per patient-year × prices
(the paper does not state the visit count; printed Table 10 is
retained in the corrected net). The "error model"
above was then run to confirm it reproduces the printed table. Full
inputs are in `aggregates.csv`; run `python3 reproduce.py` to repeat
the arithmetic offline (no network needed). The script's header
documents how to retrieve the primary source to verify the inputs.

Downstream use, checked 2026-12-30: the two journal papers in
PubMed's cited-by list quote no euro figures; one cites the paper
for "the service is affordable," the other among demonstrated
benefits (see `sources.md`). A 2025 Research Square preprint
(Dugonjić Okroša et al., co-authored by Mucalo) and a 2026
*British Journal of Clinical Pharmacology* paper (Okroša et al.)
also cite it, likewise with no euro figures. A JoVE Visualize
summary page reproduces all three inconsistent abstract numbers
together (€7,849,962 / €7,787,765 / €92,869). No erratum,
correction, comment, or PubPeer entry was found (search
2026-12-30); absence of a found correction is not proof none
exists. No document appropriating money on the €92,869 figure
was found; nobody was found to have spent money on either number. The
consequence is the dominant-vs-modest-cost framing a payer or
reimbursement reader takes from the paper, not a traced budget line.
Authors and journal were not contacted.

## Limits — what this record does not prove

- It does not prove CMM in Croatia actually saves money. The corrected
  net is the paper's own model with two substitutions corrected,
  assuming Tables 5/6 were intended; affordability is unchanged
  either way. The
  model transfers international utilisation, incidence, and
  risk-reduction rates into Croatia; documents are not lives, and the
  corrected figure is only as good as those inputs. Never present
  −€786,632 as observed savings.
- It does not prove with certainty that Tables 5/6 are the intended
  inputs. If the authors intended the Table 11/12 outputs and Tables
  5/6 are the erroneous tables, the correction direction reverses.
  The methods text and the exact €864.79 repetition across six rows
  support the reading used here, but only the authors' workbook could
  settle intent. The substitution pattern is proven; the locked-
  reference mechanism is the parsimonious inference.
- It does not prove any budget, reimbursement decision, or payment was
  made on the printed €92,869 / €0.67 figures.
- It does not prove intent or fraud. Locked spreadsheet references and
  a stale Results-text total are ordinary error mechanisms.
  Inconsistency is not fraud.
- It does not validate the model's other inputs. Noted but not
  corrected: Table 3 labour+training exceeds Table 9 by €16,460
  unexplained; at Table 3 labour the corrected net is −€770,172,
  still dominant. The medication uplift is €37.47 per patient-year;
  Table 7's +5% column is garbled as printed, though Table 13's money
  scales correctly. None of these is load-bearing for the sign flip.
  Fatal-MI rehabilitation exclusion (above) is likewise disclosed,
  not corrected, and makes the correction conservative.
- The €30,671.60 Results-text gap alone changes no decision; both
  candidate nets are small positive numbers with the same affordability
  conclusion. It is reported for completeness, not as the finding.
- The paper states no price-year, inflation, discounting, or
  kuna-conversion basis; CHIF DRG prices were accessed February 2022.
  Absolute amounts are small either way (€0.67 vs −€5.69 per
  patient-year).

## Files in this record

- `README.md` — this summary, with results tables.
- `aggregates.csv` — every aggregate input and output used, with its
  location in the paper. Aggregates only; no patient-level data.
- `reproduce.py` — offline recomputation from `aggregates.csv`;
  prints printed vs corrected figures and asserts the headline values.
- `figures/fig1-net-printed-vs-corrected.svg` — Figure 1 (alt text in
  the image link above).
- `sources.md` — primary source, downstream citations, retrieval
  details, with URLs and DOI.
- `DOES_NOT_PROVE.md` — short standalone limits list.
- `CHANGELOG.md` — record history.
- `LICENSE-MIT` (code) and `LICENSE-CC-BY-4.0` (text/figures).

## Sources

Primary: Mucalo I. et al. Budget Impact Analysis of Pharmacist-Led
Medication Management in Cardiovascular and Type 2 Diabetic Patients.
*Healthcare* 2022, 10(4):722. DOI:
[10.3390/healthcare10040722](https://doi.org/10.3390/healthcare10040722).
Open-access full text:
[PMC9027851](https://pmc.ncbi.nlm.nih.gov/articles/PMC9027851/).
Publisher page: https://www.mdpi.com/2227-9032/10/4/722
Full source list and retrieval notes: `sources.md`.

## Disclosure

Preliminary record, produced with AI assistance (Muse) by recomputing
published aggregate figures from the open-access paper. Not peer
reviewed. No patient-level data were used. The authors and journal
were not contacted; if they publish a correction or the underlying
workbook, that supersedes this recalculation.
