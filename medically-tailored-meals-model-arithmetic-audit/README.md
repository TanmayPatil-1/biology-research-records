# Medically tailored meals national model: an arithmetic audit

> **Status: PRELIMINARY, conditional 20/30 (documents≠lives cap binding).** Audit-only framing; no traced §1115 formula reliance.
> AI-assisted audit. Not peer reviewed.
> Aggregates only; no participant-level data.
> This does **not** show medically tailored meals
> (MTMs) do not work. Several inconsistencies found
> below are *conservative* for headline savings —
> fixing them could make savings look larger, not
> smaller. Inconsistency is not fraud.
> Do not cite as settled evidence, and do not quote
> any number below without its qualifier.

## Plain-language summary

Medically tailored meals are home-delivered meals
designed for people with serious illness.

A widely cited 2022 model (Hager et al., *JAMA
Network Open*) estimated that giving these meals
nationally — 10 meals a week, 8 months a year, to
about 6.31 million eligible adults, if everyone
eligible took part — would avert about 1.594 million
hospitalisations in a year and save money overall:
$38.7B saved, $24.8B cost, $13.6B net, with
">97% of simulations" cost-saving. A 2025 follow-up
from the same team (Deng et al., *Health Affairs*)
reused the same two headline effects (47% fewer
hospitalisations, 19.7% lower spending) for
10.4 million eligible people and $23.7B net.

This record does not re-test whether the meals help
patients. It checks something narrower: whether the
printed numbers in those models can all be correct
at the same time. Several cannot — as a set. The
uncertainty range, the meal costing, the simulation
widths, and even savings-minus-cost do not line up
with each other.

That matters because the headline figures are used
in advocacy for real programs. But read the
qualifier with every finding: some of the errors
*understate* savings. The claim here is incoherence
of the printed confidence intervals, uncertainty
intervals, break-evens, and costs as a set — not
that the direction is wrong, and not that the meals
are ineffective.

## Key findings (each with its qualifier)

| Check | Printed | Recomputed | Qualifier |
|---|---|---|---|
| Spending effect uncertainty (SE) | 6.5 points | 3.27 from printed cells | Printed SE is too *wide*: conservative. Chance of falling below break-even is ~1.7%, not the printed 14th percentile |
| Meals costed per person, primary group | 320 stated dose | ~419 implied by $3,930/person | Primary group costed for more meals than stated: conservative for net savings |
| Meals costed, diabetes / heart-failure groups | 320 stated dose | ~315 implied | Matches stated dose; so two costing regimes sit in one table, |
| Savings − cost, primary, 1 year | $13.6B net | $38.7B − $24.8B = $13.9B | $0.3B gap exceeds rounding; simulation means must add exactly. Direction of the "true" net is not settled by this alone |
| Simulation uncertainty width (net) | SD $7.22B reported | $6.98B if payer groups draw independently; ~$12.89B decomposed common-effect draw ($13.24B sum-of-SDs upper bound) | Reported widths match independent draws, which shrink total uncertainty; ">97% cost-saving" also conflicts with the printed 14th-percentile break-even (~86%) |
| Inputs pooled for spending effect | −19.7% | Berkowitz-only −16.5%; gross-claims-only −27.2% | Two inputs were already net of meal cost, then the model subtracts meal cost again: conservative double-count |
| 10-year discounting | Both savings and costs discounted (text) | Implied cost ~$298B at 0%, 3%, and 5% | Pattern matches savings-only discounting, contrary to the text |
| 2025 reuse (Deng et al.) | "8-study" meta-analysis | Same points (47% / 19.7%); spending CI unchanged, hospitalisation CI narrowed | Supplement input table not visually verified (see limits); national interval crosses zero while 49/50 states are point-positive |

SE = standard error, a measure of uncertainty.
SD = standard deviation of the simulation results.
CI = confidence interval. UI = uncertainty interval.
CHF = chronic heart failure.

More detail, all Preliminary and all subject to the
qualifiers above:

- The printed spending pair (−19.7%, SE 6.5) cannot
  be obtained from the printed study cells under the
  stated pooling method: an SE of 6.5 would require
  so much between-study variation that the pooled
  mean would move to about −21.3%. Again, the wider
  printed SE is conservative.
- At the stated 320-meal dose, primary net would be
  about $19.7B, not $13.6B. At the primary group's
  $3,930 per person, diabetes net would be $8.2B
  (printed $10.9B) and CHF net $4.2B (printed $5.8B).
  Which regime was intended is not resolved here.
- Hospitalisation uncertainty has no cancelling
  error: reported SD 157k vs ~289k decomposed common-effect draw (349k sum-of-SDs upper bound).
- Minor printed anomalies: break-even 12.6% vs
  12.7%; one cost interval printed reversed,
  "1.9 (2.1 to 1.6)"; CHF headcount differs by 2,010
  between tables; private-payer net $3.1B in text vs
  $3.0B in table.

![Two-panel bar chart, titled Preliminary audit, internal consistency only, not evidence meals do not work. Panel A, two costing regimes in one table: implied meals costed per person are about 419 for the primary group and 418 for the food-insecure group, versus about 316 for diabetes and 314 for chronic heart failure, with a dashed line at the stated dose of 320 meals. Panel B, reported uncertainty widths match independent draws: for savings, net, diabetes net, and heart-failure net, the reported standard deviations in billions of dollars (7.40, 7.22, 3.88, 2.37) sit next to the independent-draw values (7.33, 6.98, 3.80, 2.30) and far below the common-draw sum-of-SDs upper bounds (13.90, 13.24, 7.24, 4.11; decomposed common-effect SDs are about 13.07 and 12.89 for savings and net).](figure-costing-and-uncertainty.png)

*Figure: Preliminary. Left: implied meals costed per
person vs the stated 320-meal dose. Right: reported
simulation widths vs independent-draw and common-draw
widths. Neither panel says anything about whether
the meals help patients.*

## What reproduced correctly

Fairness requires listing what checked out:

- Baseline: 6.31M people × $31,134 = $196.5B;
  19.7% of that is $38.7B.
- Hospitalisations: 3.41M baseline × 46.8% ≈ 1.594M
  averted.
- Hospitalisation pool: relative risk 0.531,
  SE 0.078, from 4 studies. One is a randomized
  trial (Hummel GOURMET-HF, 66 people randomized,
  relative risk 0.68); observational-only pool 0.50.
- Spending point estimate −19.61% vs printed −19.7%.
- Five internal 1-year net values appear as a set:
  {$13.6B, $13.8B, $13.9B, $14.0B, $14.07B}; and
  10-year strata nets sum to $186.3B vs printed
  $185.1B total (the $0.7B 10-year savings-minus-cost
  gap alone is within simulation error and is not
  claimed as proof).

## Policy receipt, stated carefully

Advocacy material from the Food Is Medicine
Coalition cites the 1.6M / $13.6B figures for the
MTM Pilot Act. The pilot was reported enacted in December
2026 as §221 (sponsor/summary grade; enacted statutory text not yet visually verified) of the Health Care Extenders and
Improvement Act (6 years, 40 hospitals). Its budget
neutrality is a statutory offset — hospital payment
reductions equal to program payments — **not** the
Hager formula, and the payment amount is set by the
Secretary considering other payers. The enacted
statutory text itself was not visually verified for
this record; that part is sponsor/summary grade.

No literal Medicaid §1115 budget-neutrality formula reliance on 19.7%/47% was traced in targeted searches (search-grade null, not proof of absence); reliance shown is framing/advocacy plus same-team reuse, not formula use. Deng et al. themselves note
§1115 waivers require cost-neutrality (16 states,
January 2025). So reliance traced here is
framing/advocacy plus same-team reuse, not formula
use. The §1115 search was search-grade only; a null
search result is not proof none exists.

## What this does not prove

- It does not prove MTMs are ineffective, and it
  does not estimate a better "true" effect.
- It does not show savings are overstated overall:
  triple conservatism (doubled SE, net-of-cost inputs
  with costs subtracted again, 419-meal primary
  costing) may *understate* true net, and ">97%
  cost-saving" may hold at the correct SE.
- Inconsistency is not fraud, and no intent is
  claimed or implied.
- It is not a systematic review and not new patient
  evidence. It re-derives arithmetic from published
  aggregates, transcribed by one coder (AI-assisted).
- Distinctness limit: this record is distinct from
  earlier produce-prescription modelling critiques
  only as a costing / SE / uncertainty audit. A
  generic "weak inputs" framing would duplicate
  existing critiques and is not claimed here.

## Limits and open gates

- Hager supplement eTable cells were read directly
  in this audit lane and match the transcription
  exactly. Deng et al.'s supplement input table is
  not visually verified — that gate is open; the
  8-study claim is therefore unverified, and identical
  points are an observation, not proof of reuse.
- An August 2025 erratum to Deng et al. (44(8):1022)
  was noted but its content was not retrieved.
- Enacted statutory text not visually verified
  (above). §1115 null result is search-grade only.
- Status is Preliminary, conditional: the result is
  about documents and their arithmetic, not about
  traced patient lives or outcomes.

## Reproduce it

One command, from this folder:

```sh
python3 reproduce.py
```

Needs Python 3 with `matplotlib` (see
`requirements.txt`); the arithmetic itself is
standard-library only. It recomputes every number
above from the transcribed aggregates in the script
and `data.csv`, prints them, checks headline values
with assertions, and regenerates the figure.
Captured output is in `results.txt`.

Files:

- `README.md` — this record (Preliminary).
- `data.csv` — transcribed published aggregates
  only. No participant-level data.
- `reproduce.py` — all computation and the figure.
- `results.txt` — captured output of the script.
- `figure-costing-and-uncertainty.png` — figure above.
- `sources.md` — public sources and how each was read.
- `LICENSE.md` — what may be reused, and how.

## Sources (public)

- Hager K, et al. Association of national expansion
  of insurance coverage of medically tailored meals
  with estimated hospitalizations and health care
  expenditures in the US. *JAMA Network Open*. 2022.
  Open access:
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC9577678/>
- Deng S, et al. *Health Affairs*. 2025 (same team,
  state-level model). Open access:
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC12919973/>
- Hummel SL, et al. GOURMET-HF randomized trial.
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC6205816/>
- Berkowitz SA, et al. 2018 (net-of-meal-cost inputs).
  <https://pmc.ncbi.nlm.nih.gov/articles/PMC6324546/>
- Full source list, including legislative material
  and its verification grade, in `sources.md`.

## Disclosure and license

Preliminary, AI-assisted, not peer reviewed.
Aggregates only; no raw participant data.
This audit does not show MTMs do not work, several
inconsistencies are conservative for headline
savings, and inconsistency is not fraud — those
qualifiers are part of the result and must travel
with any quotation of it.
See `LICENSE.md`: code under MIT, text and figure
under CC BY 4.0, source aggregates remain their
publishers' and are attributed above.
