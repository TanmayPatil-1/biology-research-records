# Applying a single-hand grip cutoff to NHANES combined grip strength suppresses low-strength prevalence ~40-fold (NHANES 2011–2014, age ≥60)

[Back to Biology Research Records — index of all records and their status labels](../README.md)

New here? Start with the [plain-language summary](#plain-language-summary), then read the
caveats in full before quoting any number.

**Status: Preliminary** — research record / working analysis, December 30, 2026. Not
peer-reviewed. Not clinical guidance.

Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

<a id="contents"></a>

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Claim](#claim) ·
[Results in full](#results-in-full) · [Why it matters](#why-it-matters) ·
[Methods](#methods) · [Caveats](#caveats--read-first) ·
[Prior work](#prior-work) · [Reproduce](#reproduce) ·
[How to cite](#how-to-cite) ·
[Data provenance](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) ·
[License](#license) · [Repository layout](#repository-layout)

## Plain-language summary

Grip strength is how hard you can squeeze a handheld device, measured in
kilograms (kg). Low grip strength is one sign used to flag sarcopenia
(age-related loss of muscle strength). A widely used rule (EWGSOP2) calls
grip "low" below **27 kg for men** and below **16 kg for women** — and
those numbers are for **one hand**.

NHANES (the National Health and Nutrition Examination Survey, a large U.S.
health survey) publishes a variable called `MGDCGSZ`. Despite the similar
name, it is not one hand: it is the **sum of the best squeeze from each
hand added together** — roughly double a one-hand value.

So if a researcher applies the one-hand cutoff (27/16 kg) to the two-hand
sum, almost nobody falls below it, no matter how weak they are. Low grip
strength does not get rarer — it gets hidden by a units mismatch, like
comparing a person's height in centimetres against a cutoff written in
inches.

In NHANES 2011–2014, among adults aged 60 and over who completed grip
testing with both hands (n=3,020), the wrong pairing labels **0.14%**
as low strength. The same cutoff on the best single-hand squeeze labels
**5.61%** — a gap of **5.46 percentage points**, or about **39 times**
as many people. The combined-variable estimate rests on only 7 labelled
participants, so the exact ratio is imprecise (approximate 95% CI
17–93×); the percentage-point gap is the stable headline. The gap is
similar at ages 65+ and 70+, and in men and women separately. Which
squeeze you pick also matters (the best of each hand's first trial gives
8.70% at age 60+), but that is a smaller effect than the one-hand vs
two-hand mix-up.

**Words used below:** *prevalence* = the share of people labelled low
strength; *cutoff* = the line below which grip counts as "low";
*combined grip strength* (`MGDCGSZ`) = best left-hand squeeze + best
right-hand squeeze; *max single-hand* = the single hardest squeeze from
either hand across all tries; *SE* = standard error, a measure of
uncertainty (smaller = more precise); *survey-weighted* = adjusted so the
sample represents the U.S. population, not just the people tested.

## Key numbers

NHANES 2011–2014, survey-weighted, Taylor-linearized SEs. Age groups
overlap (age ≥50 includes everyone aged ≥60, and so on) — read each row
as "everyone at least this old", not as separate age bands.
Machine-readable: [`results/grip_cutoff.csv`](results/grip_cutoff.csv).

On a phone, this table may scroll sideways; read each row in full, with
its labels, before quoting a number.

| Age group (all adults) | n | Wrong pairing: cutoff on two-hand sum | Correct pairing: cutoff on best one-hand squeeze | Ratio (correct ÷ wrong) |
|---|---|---|---|---|
| Age ≥50 | 4,639 | 0.08% (SE 0.04) | 3.63% (SE 0.40) | ~44× |
| Age ≥60 | 3,020 | **0.14% (SE 0.07)** | **5.61% (SE 0.57)** | **~39×** |
| Age ≥65 | 2,106 | 0.17% (SE 0.10) | 7.72% (SE 0.81) | ~45× |
| Age ≥70 | 1,459 | 0.24% (SE 0.15) | 10.64% (SE 0.99) | ~44× |

![Grouped bar chart, share of adults labelled low grip strength in NHANES 2011-2014, survey-weighted. Four overlapping age groups on the horizontal axis: age 50 and over (n=4,639), 60 and over (n=3,020), 65 and over (n=2,106), 70 and over (n=1,459). Three bars per group. Orange hatched bars, the wrong pairing of a single-hand cutoff applied to the combined two-hand sum MGDCGSZ, are near zero: 0.08%, 0.14%, 0.17% and 0.24%. Blue bars, the correct pairing of the same cutoff applied to the best single-hand trial, are 3.63%, 5.61%, 7.72% and 10.64%. Green dotted bars, using only the first trial from each hand, are higher still: 5.65%, 8.70%, 11.62% and 16.18%. Every bar is labelled with its value. The wrong pairing suppresses low-strength prevalence roughly 40-fold at every age.](figures/figure1_grip_cutoff.png)

*Figure 1: Share labelled low grip strength (EWGSOP2 cutoffs <27 kg men,
<16 kg women) under three pairings of cutoff and variable, NHANES
2011–2014, survey-weighted. Age groups overlap (≥50 ⊃ ≥60 ⊃ ≥65 ⊃ ≥70).
The orange hatched bars (cutoff on the two-hand sum `MGDCGSZ`) are the
mismatch this record is about; they are near zero at every age, which is
the finding, not a plotting error. Values are printed on every bar and
in the table above, so the figure is not needed to read the numbers
([PDF of Figure 1](figures/figure1_grip_cutoff.pdf); data:
[`results/grip_cutoff.csv`](results/grip_cutoff.csv)).*

> **Do not quote this record as** a sarcopenia prevalence estimate, a
> claim about which grip cutoff is clinically correct, or evidence about
> health outcomes. It is about a variable–cutoff mismatch only (see
> [Caveats](#caveats--read-first)).

## Claim

> In NHANES 2011–2014, applying EWGSOP2 single-hand low-strength cutoffs
> (<27 kg men, <16 kg women) to the combined grip-strength variable
> `MGDCGSZ` — the sum of the best reading from each hand — suppresses
> low-strength prevalence roughly 40-fold compared with applying the
> same cutoffs to the maximum single-hand trial: age ≥60, 0.14%
> (SE 0.07; 7 unweighted cases) vs 5.61% (SE 0.57), a 5.46
> percentage-point gap (SE 0.54), n = 3,020 both-hands completers,
> survey-weighted; ratio ~39× (approximate 95% CI 17–93×). The ratio is
> similar at age ≥50 (~44×), ≥65 (~45×) and ≥70 (~44×), and in men and
> women separately. Dominant-hand-only gives 7.35% (SE 0.76) at age ≥60
> (~52× the combined-variable estimate), so the max-single-hand headline
> is conservative. Using the best of each hand's first trial gives
> 8.70% at age ≥60, so trial choice also matters; on the
> percentage-point scale the combined-vs-single gap (5.46 pp) is about
> 1.8× the first-trial-vs-max gap (3.09 pp).

Three qualifiers are load-bearing and should never be dropped when citing
this work:

1. **Mismatch, not a prevalence claim.** 5.61% (age ≥60, max single-hand)
   is the correctly-paired comparator, not a recommended sarcopenia
   prevalence; cutoff choice itself is contested.
2. **Comparator is max single-hand, not dominant-hand.** Dominant-hand-only
   sensitivity (checked 2026-12-30) is higher: 7.35% at age ≥60. EWGSOP2
   specifies single-hand cutoffs but not dominant vs highest-of-both-hands;
   both are used in the literature, and the combined-variable error dwarfs
   the difference between them.
3. **Novelty is search-bounded.** No prior correction/audit paper was
   found in searches dated 2026-12-30 — a statement about those
   searches, not a priority claim (see [Prior work](#prior-work)).

## Results in full

Every cell of [`results/grip_cutoff.csv`](results/grip_cutoff.csv),
written out as a list so it can be read on a phone or by a screen reader
without sideways scrolling. Each line gives, in order: n; wrong pairing
(cutoff on two-hand sum `MGDCGSZ`), % (SE); correct pairing (cutoff on
best single-hand trial), % (SE); first-trial-only, % (SE); ratio of
correct to wrong. Age groups overlap (≥50 includes ≥60, etc.).

- **Age ≥50, all:** n 4,639; wrong pairing 0.082% (SE 0.038); correct pairing 3.628% (SE 0.400); first-trial-only 5.653% (SE 0.463); ratio 44.35×.
- **Age ≥50, men:** n 2,272; wrong pairing 0.076% (SE 0.044); correct pairing 3.688% (SE 0.504); first-trial-only 5.928% (SE 0.584); ratio 48.25×.
- **Age ≥50, women:** n 2,367; wrong pairing 0.087% (SE 0.066); correct pairing 3.575% (SE 0.448); first-trial-only 5.407% (SE 0.553); ratio 41.21×.
- **Age ≥60, all:** n 3,020; wrong pairing 0.142% (SE 0.066); correct pairing 5.606% (SE 0.566); first-trial-only 8.701% (SE 0.635); ratio 39.60×.
- **Age ≥60, men:** n 1,480; wrong pairing 0.137% (SE 0.079); correct pairing 5.548% (SE 0.702); first-trial-only 9.071% (SE 0.800); ratio 40.60×.
- **Age ≥60, women:** n 1,540; wrong pairing 0.146% (SE 0.110); correct pairing 5.655% (SE 0.674); first-trial-only 8.392% (SE 0.814); ratio 38.83×.
- **Age ≥65, all:** n 2,106; wrong pairing 0.172% (SE 0.098); correct pairing 7.715% (SE 0.806); first-trial-only 11.619% (SE 0.912); ratio 44.95×.
- **Age ≥65, men:** n 1,026; wrong pairing 0.171% (SE 0.104); correct pairing 7.442% (SE 1.032); first-trial-only 11.515% (SE 1.143); ratio 43.57×.
- **Age ≥65, women:** n 1,080; wrong pairing 0.172% (SE 0.155); correct pairing 7.938% (SE 0.923); first-trial-only 11.703% (SE 1.136); ratio 46.06×.
- **Age ≥70, all:** n 1,459; wrong pairing 0.242% (SE 0.145); correct pairing 10.640% (SE 0.986); first-trial-only 16.183% (SE 1.103); ratio 43.96×.
- **Age ≥70, men:** n 704; wrong pairing 0.267% (SE 0.161); correct pairing 10.458% (SE 1.316); first-trial-only 16.217% (SE 1.462); ratio 39.22×.
- **Age ≥70, women:** n 755; wrong pairing 0.223% (SE 0.224); correct pairing 10.780% (SE 1.317); first-trial-only 16.158% (SE 1.583); ratio 48.25×.

## Why it matters

Any paper applying EWGSOP2 (or similar single-hand) cutoffs to `MGDCGSZ`
will report drastically suppressed low-strength prevalence (0.14% vs
5.61% at age ≥60 here), and any sarcopenia definition built on that
strength criterion inherits the suppression. This record estimates
low-strength labelling only, not sarcopenia proper. Published instances of the combined-variable
pairing, and an example of correct handling, are linked under
[Prior work](#prior-work). The check for readers and reviewers is simple:
if a NHANES grip analysis names `MGDCGSZ` (or "combined grip strength")
next to a 27/16 kg cutoff, the prevalence that follows is not
interpretable as low single-hand strength.

## Methods

- **Data.** NHANES 2011–12 and 2013–14 public-use files (DEMO and MGX
  components), downloaded from CDC/NCHS by `reproduce.py`. Raw data are
  **not** redistributed here; see [Reproduce](#reproduce).
- **Variables.** Combined grip strength `MGDCGSZ` (sum of the best
  reading from each hand, per the NHANES codebook). Max single-hand =
  maximum over the six trial variables `MGXH1T1`, `MGXH2T1`, `MGXH1T2`,
  `MGXH2T2`, `MGXH1T3`, `MGXH2T3`. First-trial-only = maximum of
  `MGXH1T1` and `MGXH2T1`.
- **Cutoffs.** EWGSOP2 low-strength thresholds applied identically in all
  three pairings: <27 kg for men, <16 kg for women. Only the variable
  the cutoff is applied to changes.
- **Statistics.** Survey-weighted domain prevalence for ages ≥50/60/65/70,
  overall and by sex, among both-hands completers (non-missing `MGDCGSZ`
  and trial data). At age ≥60 the flow is 3,632 aged ≥60 → 3,472 examined
  → 3,020 both hands, 101 one hand only, 351 did not perform; levels are
  both-hands-completer estimates, while the paired contrast uses the same
  denominator in both arms. Pooled MEC weights halved (`WTMEC2YR`/2);
  Taylor-linearized SEs with strata `SDMVSTRA` and PSUs `SDMVPSU`.
- **Dominance sensitivity.** Hand 1 in NHANES files is the randomised
  starting hand (`MGATHAND`), not right/dominant. Dominant hand is derived
  from `MGD130` handedness plus `MGATHAND` mapping; dominant-only at age
  ≥60 (n=2,899, excluding 121 'both hands equally') is 7.35% (SE 0.76),
  non-dominant-only 9.94% (SE 0.61); see `results/dominance.csv`.

<a id="caveats--read-first"></a>

## Caveats — read first

1. **Cutoff choice itself is contested.** This record is about the
   variable–cutoff mismatch, not about which cutoff is clinically right,
   and it makes no sarcopenia-prevalence or clinical recommendation.
2. **Comparator protocol.** Headline uses max single-hand trial across both
   hands, not dominant-hand-only. Dominant-only is 7.35% at age ≥60
   (9.97% ≥65, 13.66% ≥70) vs 5.61%/7.72%/10.64% max-single. Recent hand
   pain (30% of the ≥60 domain) and ever hand/wrist surgery (7%) were not
   exclusions; excluding them, or requiring all six trials, leaves
   dominant-only at 6.9–7.3% and combined ≤0.14%. One-hand testers excluded
   from the denominator were weaker (15.6% low on the tested hand).
3. **Trial choice matters too, mechanism unisolated.** Best-of-first-trials
   prevalence is 8.70% vs 5.61% max-trial at age ≥60. A subset maximum is
   mechanically ≤ the all-trials maximum, so this direction alone does
   not establish a learning/warm-up effect. Studies should state which
   trial(s) they used.
4. **Cross-sectional label prevalence only.** No health outcomes, no
   muscle-mass or physical-performance criteria, and no longitudinal
   claim are assessed.
5. **Preliminary; ratio fragile, gap stable.** An independent re-run
   (fresh CDC download, 96/96 CSV cells exact) and claims/novelty/
   dominance/attacker audits were completed 2026-12-30 and are logged in
   `CHANGELOG.md`; no promotion is logged, so the record stays Preliminary.
   The combined arm rests on 7 unweighted cases at age ≥60 (relative SE
   ~47%); quote the 5.46 pp gap with the ratio, never the ratio alone.

## Prior work

EWGSOP2 cutoffs: Cruz-Jentoft AJ et al. Sarcopenia: revised European
consensus on definition and diagnosis. *Age Ageing*. 2019;48(1):16–31.
https://doi.org/10.1093/ageing/afy169 (Table 3: grip <27 kg men,
<16 kg women, single-hand).

NHANES grip protocol and the definition of `MGDCGSZ` as combined grip
strength (sum of the largest reading from each hand):
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm
and 2011–12: https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2011/DataFiles/MGX_G.htm

Published instances of single-hand cutoffs applied to the combined
variable found in searches dated 2026-12-30, scoped as found:
- OUP machine-learning paper, verbatim "combined grip strength MGDCGSZ
  <27 kg in men and <16 kg in women" (secondary/descriptive use):
  https://academic.oup.com/rescon/article/1/4/vmag169/8826344
- Koni et al., *J Cachexia Sarcopenia Muscle* 2026, apparent instance at
  methods-text level (combined sum, then EWGSOP2 27/16 "in both studies";
  tables/supplement not fully checked for a rescaling step):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12833499/
- Periodontitis analysis, weaker instance: ≤27/≤16 (not <), ages 30–59,
  continuous-primary: https://link.springer.com/article/10.1007/s40520-023-02471-2

Correct handling already in print: Ling et al. (2026) define grip as the
maximum single-hand measurement "and not the combined sum across hands
(MGDCGSZ)" before applying EWGSOP2 cutoffs
(https://pmc.ncbi.nlm.nih.gov/articles/PMC13081341/), and a 2024 NHANES
analysis divided combined grip by two before applying them.

No prior correction, letter, or audit quantifying this mismatch was found
in web searches dated 2026-12-30 (14 queries on `MGDCGSZ`/combined grip,
EWGSOP2 cutoffs, and sarcopenia prevalence, including erratum- and
preprint-targeted searches). That is absence in a bounded search, not
proof of absence, and this record makes no first, discovery, or priority
claim. What is reported here is a quantification of the prevalence
suppression when the pairing is made incorrectly, together with published
instances of that incorrect pairing, not the first notice that the
variables differ.

## Reproduce

```bash
bash reproduce.sh
```

That downloads the public CDC DEMO/MGX 2011–2014 XPT files to scratch
outside this package (`OPENBIOLOGY_SCRATCH`/`GRIP_SCRATCH`), recomputes
`results/grip_cutoff.csv` and `results/dominance.csv`, regenerates
Figure 1, and asserts the headline exactly (age ≥60: 0.142% vs 5.606%).
Pinned dependencies in `requirements.txt` (clean install verified on
Python 3.12.3; other versions untested). No raw participant-level data
are included; only aggregate results are committed. Exit 0 prints
`REPRODUCE_STATUS=FULL`.

## How to cite

Cite as a preliminary, unreviewed research record, with its qualifiers —
for example: Patil T. *Applying a single-hand grip cutoff to NHANES
combined grip strength suppresses low-strength prevalence ~40-fold.*
Preliminary research record (not peer-reviewed; produced with substantial
AI assistance directed by Tanmay Patil), 2026-12-30. NHANES 2011–2014
public-use data (CDC/NCHS). Quote the pair together — age ≥60: 0.14%
(SE 0.07) for the cutoff on the two-hand sum vs 5.61% (SE 0.57) on the
best single-hand trial — and never as a sarcopenia prevalence estimate or
a claim about which cutoff is clinically correct.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

## Data provenance and redistribution

Source: National Center for Health Statistics (NCHS), National Health
and Nutrition Examination Survey (NHANES) 2011–2012 and 2013–2014
public-use data files (DEMO, MGX), CDC. Grip protocol/codebook:
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2013/DataFiles/MGX_H.htm

**No raw NHANES data are redistributed in this package** — no
participant-level rows, only aggregate prevalences, SEs, and counts.
`reproduce.py` fetches the public files from CDC/NCHS under its terms;
cite NHANES/NCHS in any reuse.

## AI-use disclosure

This analysis — candidate screening, code, statistical checks, figure,
and this write-up — was produced with substantial AI assistance (Muse
agents directed by Tanmay Patil, December 30, 2026). All numbers above
are outputs of the committed script on the cited public data and can be
reproduced end-to-end. This record is Preliminary and has not been
peer-reviewed; an independent re-run and claims audit were completed 2026-12-30
(see `CHANGELOG.md`) with no promotion logged; independent checking
should still precede any citation or clinical use.
Responsibility for the work is Tanmay Patil's.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and
derived aggregate results: CC BY 4.0
([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)). NHANES public-use data remain
under their own terms and are not relicensed here.

## Repository layout

```
README.md                  this file
LICENSE-MIT / LICENSE-CC-BY-4.0
reproduce.sh               one-command reproduction
code/reproduce.py          downloads NHANES 2011-2014 DEMO/MGX, recomputes results
code/make_figure.py        regenerates Figure 1 from results/
requirements.txt           pinned dependencies
CHANGELOG.md               checks and fixes log
figures/                   figure1_grip_cutoff.png/.pdf
results/                   grip_cutoff.csv, dominance.csv (aggregate only)
```

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
