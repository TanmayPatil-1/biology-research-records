# Weak-salt taste failure depends on solution order: 19.7% last vs 3.5% first (NHANES 2013–2014, adults 40+)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis,
December 30, 2026. Not peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. This
record makes no first, discovery, or priority claim. Status does not
transfer or inherit through citation, grouping, or linking. Settled
is an internal reproducibility/claims status, not peer review.

**Plain summary:** In the U.S. National Health and Nutrition
Examination Survey (NHANES) 2013–2014, adults aged 40 and older
tasted three whole-mouth solutions in one of two assigned orders:
strong salt, bitter quinine, then weak salt — or the reverse salt
order. The same weak salt solution (0.32M NaCl) was misidentified
by **19.7%** of adults when it came last but only **3.5%** when it
came first. Any taste-impairment label that counts weak-salt
failure inherits that order effect; the canonical quinine-only
label does not, because quinine was always in the middle.

**Contents:** [In plain language](#in-plain-language) ·
[Claim](#claim) · [Headline results](#headline-results) ·
[Supporting checks](#supporting-checks) · [Methods](#methods) ·
[Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduction](#reproduction) ·
[Files in this package](#files-in-this-package) ·
[AI-use disclosure](#ai-use-disclosure) ·
[How to cite](#how-to-cite) · [License](#license)

## In plain language

NHANES 2013–2014 assigned taste-exam completers aged 40+ to one of
two whole-mouth sequences (CDC variable CSXTSEQ): arm A tasted
1M NaCl (strong salt), 1mM quinine (bitter), then 0.32M NaCl
(weak salt); arm B tasted the weak salt first and the strong salt
last. Quinine was always middle. Assigned counts were A n=1,576
and B n=1,658; analysis denominators are smaller and are shown
per row below. Arms were balanced on age, sex, and smell score,
and the quinine-middle negative control was null — consistent
with the randomized design described in the protocol literature,
though the retrieved CDC codebook text itself lists the sequences
without stating the assignment mechanism in so many words.

Weak-salt identification failure was **19.7%** (SE 2.2,
n=1,569) when the weak salt came last, after strong salt and
quinine, versus **3.5%** (SE 0.8, n=1,649) when it came first:
a difference of **+16.2 percentage points** (pp; SE 2.7).
A constructed "failed any of the 3 solutions" label — our label,
not the published definition — reads **33.5%** vs **21.8%**
by arm (+11.8 pp, SE 2.5). But the canonical published label,
failing quinine only (Liu et al. 2016), is order-invariant here
by construction: 17.6% vs 16.9% by arm. A quinine-or-strong-salt
label moves slightly the other way. So the warning is specific:
definitions that count weak-salt failure — and the literature's
"quinine or NaCl" wording is genuinely ambiguous about which
salt concentration counts — inherit a large order effect;
quinine-only definitions do not.

![Preliminary bar chart. Two measures for adults 40 and older in
NHANES 2013-2014. Weak salt failed: 19.7 percent when tasted last
(arm A, standard error 2.2, n=1,569) versus 3.5 percent when
tasted first (arm B, standard error 0.8, n=1,649). Any-of-3
constructed label: 33.5 percent in arm A versus 21.8 percent in
arm B. Error bars show one standard error. Single cycle; taste
exam completers only.](figures/fig1_taste_order.png)

*Figure 1 (Preliminary). Weak-salt failure and the constructed
any-of-3 label by solution order. Error bars are ±1 SE. Values
are in Table 1 and [`results/headline.csv`](results/headline.csv).*

The extra failures when weak salt came last mostly called it
"sour" or "something else" — the naming signature predicted by
classic salt-adaptation psychophysics (Bartoshuk et al. 1964:
a weaker-than-adapting NaCl solution tastes sour/bitter).
Rated intensity also fell, so this is not pure mislabelling of
an unchanged sensation. Mechanism — carryover, contrast, or
fatigue — is not separable in these data.

## Claim

In NHANES 2013–2014 taste-exam completers aged 40+, weak-salt
(0.32M NaCl) identification failure depends strongly on
presentation position: 19.7% last vs 3.5% first (+16.2 pp).
Any impairment label counting weak-salt failure inherits the
effect (constructed any-of-3: 33.5% vs 21.8%); the canonical
quinine-only label does not (17.6% vs 16.9%). This is a
measurement/label record, not a taste-function prevalence
estimate.

## Headline results

Survey-weighted (MEC exam weights, WTMEC2YR), Taylor-linearised
standard errors (SEs). "pp" means percentage points. Full
machine-readable table:
[`results/headline.csv`](results/headline.csv).

Table 1. Failure rates by arm (adults 40+, NHANES 2013–2014).

| Measure | Arm A (weak last) | Arm B (weak first) | A − B |
|---|---|---|---|
| Weak salt 0.32M failed | 19.7% (SE 2.2, n=1,569) | 3.5% (SE 0.8, n=1,649) | +16.2 pp (SE 2.7) |
| Any-of-3 label (constructed) | 33.5% (SE 1.4, n=1,521) | 21.8% (SE 1.3, n=1,589) | +11.8 pp (SE 2.5) |
| Quinine-only label (Liu 2016) | 17.6% | 16.9% | +0.7 pp (SE 1.0) |
| Quinine-or-1M label | 18.0% | 19.7% | −1.7 pp |
| Strong salt 1M failed | 1.4% (first) | 3.5% (last) | −2.1 pp (SE 1.0) |
| Replicate weak salt failed* | 9.8% | 9.4% | null |

\* Replicate solution after the smell test; concentration itself
was randomized, this row is the 0.32M-replicate subset (pooled
9.6%, SE 1.3, n=1,613) — between the first- and last-position
rates, with no arm difference.

## Supporting checks

- **Balance / negative control.** Age 57.6 vs 57.7 years;
  female 50.0% vs 53.4%; smell score ≤5/8 12.3% vs 11.8%.
  Quinine (always middle) failure 17.6% vs 16.9% — null, as
  required if arms are exchangeable.
- **Naming signature.** Weak salt called "sour": 9.3% (last)
  vs 1.5% (first); "something else": 4.2% vs 0.6%; "bitter":
  4.0% vs 1.3%. Weak-salt intensity (general Labeled Magnitude
  Scale, gLMS) was also lower when last.
- **Replication of published level.** Quinine failure overall
  17.3% (SE 1.1, n=3,114), matching Liu et al. 2016; only 2.9%
  of quinine failures said "no taste". Quinine-failure
  intensity ratings were similar to passes (gLMS 50.3 vs 52.1),
  and self-reported taste problem was 3.8% vs 4.7% — naming
  failure is not the same as reported taste loss.
- **Completer estimand.** 474 of 3,708 examined adults 40+
  (weighted 8.9%) have no assigned sequence and no taste data;
  they were older. Taste missingness was 11.5% vs smell 3.8%
  of examined 40+. Manski bounds for quinine failure among all
  examined 40+ are [15.3%, 26.8%]. The order contrast is
  estimated in taste-exam completers only.
- **Appendix-grade second unit (not a finding).** Grape smell
  item correct, conditional on rest-of-7 score ≥6: 51.5%
  (SE 2.9, n=283) in non-Hispanic Asian vs 78.4% (SE 1.8,
  n=1,179) in non-Hispanic White participants. Other items
  show smaller gaps (natural gas excepted, −7.0 pp). No formal
  differential-item-functioning model adjusting for age, sex,
  education, and language has been run; conditioning on a
  rest-score is collider-prone. Do not quote as a finding.

## Methods

Public CDC NHANES 2013–2014 files DEMO_H, CSX_H, CSQ_H.
Failure = naming the solution incorrectly (salty=1, bitter=2
correct codes). Domain Taylor-linearised SEs keeping the full
design; joint linearisation for arm differences; design df=15.
One-command reproduction downloads the files outside the package
and asserts the two headline rates. Independent rerun from
fresh downloads reproduced every headline exactly before
publication; claims/novelty audit and an adversarial review
forced the label framing above (canonical vs constructed
labels shown side by side).

## Limitations

Single cycle (taste component ran 2013–2014 in this form);
completers only; mechanism inseparable; the any-of-3 label is
constructed here to show definition sensitivity, not a
published prevalence. Prevalence and self-report discordance
are already published (below). Novelty is search-bounded:
no analysis of the CSXTSEQ order effect was located; that is
not a priority claim. Taste carryover/contrast in general is
established psychophysics.

## Prior work

- Liu, Zong, Doty & Sun, *BMJ Open* 2016 — NHANES 2013–14
  smell/taste prevalence; Methods define taste dysfunction as
  quinine whole-mouth failure (17.3%), abstract wording says
  "quinine or NaCl". https://pmc.ncbi.nlm.nih.gov/articles/PMC5129069/
- Rawal et al. 2015 — NHANES taste/smell protocol and
  test–retest; randomized salt order described as design.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5100746/
- Rawal, Hoffman et al. 2016 — self-reported alterations.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4715252/
- Hoffman et al. 2016 — measured olfaction.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5033684/
- On, Moein, Khan & Doty 2023 — Pocket Smell Test norms on
  the same cycle. https://pubmed.ncbi.nlm.nih.gov/37410621/
- CDC CSX_H codebook — sequence definitions and arm counts.
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/CSX_H.htm
- Bartoshuk et al. 1964 — salt adaptation changes quality
  naming of weaker NaCl (classic psychophysics).

## Reproduction

```bash
bash reproduce.sh
```

Downloads public CDC XPTs to a scratch directory outside the
package, recomputes [`results/headline.csv`](results/headline.csv)
and the figure, asserts 19.7%/3.5% headlines, and prints
`REPRODUCE_STATUS=MATCH`. Data: CDC NHANES public files,
https://wwwn.cdc.gov/nchs/nhanes/ .

## Files in this package

- `README.md` — this record.
- `code/analysis.py` — download + analysis + figure.
- `results/headline.csv`, `results/results.json` — aggregates
  and source-file hashes. No participant rows.
- `figures/fig1_taste_order.png` — Figure 1.
- `reproduce.sh`, `requirements.txt`, `CHANGELOG.md`,
  `LICENSE-MIT`, `LICENSE-CC-BY-4.0`.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed
by Tanmay Patil), including independent rerun, claims audit,
and adversarial review by separate agents in the same
programme. "Independent" means separate audit team within the
programme, not external peer review.

## How to cite

> Patil, T. (2026). Weak-salt taste failure depends on solution
> order: 19.7% last vs 3.5% first (NHANES 2013–2014, adults
> 40+) [Preliminary, not peer-reviewed; produced with
> substantial AI assistance (Muse agents directed by Tanmay
> Patil); licenses: code MIT, written notes/figures/derived
> aggregate results/data CC BY 4.0] (`taste-order-label/`).
> Biology Research Records, GitHub repository
> https://github.com/TanmayPatil-1/biology-research-records
> (cite the commit you read). December 30, 2026.

## License

Code: [MIT](LICENSE-MIT). Written notes, figures, and derived
aggregate results: [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under CDC/NHANES terms and are not relicensed here.
