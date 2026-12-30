# On time but invisible: industry trial results bunch at the FDAAA deadline, so legal compliance and public availability diverge

[Back to Biology Research Records — index of all records and their status labels](../README.md)

**Status: Preliminary** — research record / working analysis, December 29, 2026.
Not peer-reviewed. Registry-timing audit only; no claim about any sponsor's
intent or about the content of any trial's results.

Not clinical guidance. Produced with substantial AI assistance (Muse agents
directed by Tanmay Patil); responsibility for the work is Tanmay Patil's. This record makes no first, discovery, or priority claim.
Status does not transfer or inherit through citation, grouping, or linking.

**Contents:** [Plain-language summary](#plain-language-summary) ·
[Key numbers](#key-numbers) · [Claim](#claim) · [Design](#design) ·
[Results](#results) · [Limitations](#limitations) · [Prior work](#prior-work) ·
[Reproduce](#reproduce) ·
[Data provenance and redistribution](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [How to cite](#how-to-cite) ·
[License](#license) · [Repository layout](#repository-layout)

## Plain-language summary

US law (the FDAAA Final Rule; FDAAA is the U.S. Food and Drug
Administration Amendments Act, and a *sponsor* is the organization
running/funding a trial) gives trial sponsors 12 months after a
trial's main end date ("primary completion") to *submit* results to
ClinicalTrials.gov, the public trial registry. Submitting is not the same
as the public seeing them: the registry then reviews the submission,
which takes weeks, before *posting* it. This record shows industry
sponsors tend to submit right against the deadline — in trials ending in
2024 (each at least 728 days past primary completion at the 2026-12-29
data pull, so the one-year outcomes are fully determined), 447 of 1,101
industry trials (40.6%) first submitted in the final month allowed,
versus 253 of 867 other-sponsor trials (29.2%; "other" means the
registry lead-sponsor class `leadSponsor.class` = OTHER only, a mixed
academic/hospital/nonprofit/other class, with NIH, federal, network,
individual, other-government and unknown classes excluded) — so even
though both groups submitted on time (submitted within 365 days) at
similar rates (627/1,101 =
56.9% industry vs 481/867 = 55.5% other), only 157 of 627 industry
on-time submissions (25.0%) were actually visible to the public at the
one-year mark, versus 192 of 481 (39.9%) for other sponsors. Submitting
at the deadline is legal; the finding is about what the public can see,
and when — not about rule-breaking. **Caveat, up front:** in the most
recent cohort (primary completion in the first half of 2025, descriptive
only), the bunching gap shrank to +1.23 percentage points (pp; 157/467 =
33.6% industry vs 126/389 = 32.4% other). That shrinkage is mostly
industry bunching falling (40.6% → 33.6%, about 69% of the 10.19 pp
shrinkage) and partly other sponsors bunching more (29.2% → 32.4%,
about 31%) — whether that is real
convergence or an artefact of recent-cohort censoring (recent trials
having had less time to be observed submitting/posting) cannot be
separated here, so the confirmed claim is the 2018–2024 pattern (see
qualifier 3 under Claim).

**Words used below:** *FDAAA* — the U.S. Food and Drug Administration
Amendments Act, the law behind the 12-month results-submission rule.
*Primary completion date (PCD)* — when a trial finished collecting
its main outcome data; the 12-month clock runs from there.
*Submission* — results sent to the registry. *Posting* — results
made public after registry quality-control (QC) review by the
National Library of Medicine (NLM). *Held-out cohort* — a separate
set of trials, not used to spot the pattern, used to check it.
*pp* — percentage points (the arithmetic difference between two
percentages, so +11.42 pp is 40.6% minus 29.18%; component percentages below are rounded to one decimal, gaps and confidence intervals are shown at the canonical two-decimal precision in `results/summary.json`). *95% CI* — confidence
interval, the range the true value plausibly lies in. *Discovery
cohort* — the earlier set of trials where the pattern was first noticed
after the fact (post-hoc); it is a label for that sample, not a claim
of discovery. *NIH* — U.S. National Institutes of Health. The contrast
is `leadSponsor.class` (the registry's lead-sponsor class field)
= INDUSTRY versus class = OTHER only; every
other sponsor class (NIH, federal, network, individual,
other-government, unknown) is excluded, which is why the two sponsor
denominators (1,101 + 867 = 1,968) sum to less than the full held-out
cohort (2,049). Percentages below are shown with their
counts or with the sponsor denominators for their cohort.

## Key numbers

Preliminary (see status line above). Submission is not posting: the
law governs submission within 12 months, and posting follows registry
QC review, so bunching at the deadline is compliant behaviour — the
finding is about public visibility at the one-year mark. "Other" is a
mixed sponsor class (academic, hospital, nonprofit, and other lead
sponsors), not a pure academic comparator. The contrast is
INDUSTRY versus `leadSponsor.class` = OTHER only; all other sponsor
classes (NIH, federal, network, individual, other-government, unknown)
are excluded. The confirmed claim is the 2018–2024
pattern; the 2025H1 row is descriptive only (see qualifier 3 under
Claim).

On a phone, this table may scroll sideways; read each row in full, with its labels and qualifiers, before quoting a number.

| Cohort | First submitted days 331–365, industry vs other | Posted by day 365 among on-time submitters, industry vs other | Submitted on time (≤365 days), industry vs other |
|---|---|---|---|
| **Held-out, primary completion 2024 (n=2,049)** | 447/1,101 = 40.6% vs 253/867 = 29.2% (**+11.42 pp**, 95% CI 7.23 to 15.61) | 157/627 = 25.0% vs 192/481 = 39.9% (**−14.88 pp**, 95% CI −20.41 to −9.34) | 627/1,101 = 56.9% vs 481/867 = 55.5% |
| Discovery, primary completion 2018–2023 (n=13,287; post-hoc, exploratory) | 2,197/6,587 = 33.4% vs 1,291/6,000 = 21.5% (**+11.84 pp**, 10.29–13.38) | 659/2,937 = 22.4% vs 988/2,547 = 38.8% (**−16.35 pp**) | 2,937/6,587 = 44.6% vs 2,547/6,000 = 42.5% |
| Secondary, primary completion 2025H1 (first half of 2025; n=889; descriptive only) | 157/467 = 33.6% vs 126/389 = 32.4% (+1.23 pp) | 70/236 = 29.7% vs 90/238 = 37.8% (−8.15 pp) | 236/467 = 50.5% vs 238/389 = 61.2% |

Full counts and denominators are in the Results table below and in
`results/summary.json`.

## Claim

> Industry sponsors submit ClinicalTrials.gov results against the 12-month
> FDAAA deadline, not ahead of it. In a confirmatory held-out cohort
> (primary completion in 2024, n=2,049), **40.6% of industry-led trials
> (447/1,101) first submitted results in days 331–365** after primary
> completion, vs 29.2% of other-sponsor trials (253/867; +11.42 pp, 95%
> CI 7.23 to 15.61) — while on-time submission overall was similar
> (627/1,101 = 56.9% vs 481/867 = 55.5%). Because registry QC review
> then takes a median ~7–9 weeks, only **25.0% of industry on-time
> submissions (157/627) were publicly posted by day 365**, vs 39.9% for
> other sponsors (192/481; −14.88 pp, 95% CI −20.41 to −9.34). A trial can be
> legally on time and publicly invisible at the one-year mark, and that
> combination is systematically more common for industry sponsors. The
> pattern was found post-hoc in a 2018–2023 discovery cohort and confirmed
> at near-identical magnitude in the disjoint 2024 cohort under thresholds
> fixed before the held-out data were pulled
> ([results/PRESTATE.md](results/PRESTATE.md)).

Three qualifiers are load-bearing and should never be dropped when citing this:

1. **Submission ≠ posting, and the law governs submission.** The FDAAA Final
   Rule deadline (42 CFR 11.44) is submission within 12 months of primary
   completion; posting follows NLM QC review. Bunching at day 331–365 is
   compliant behaviour. The finding is about what the public can see at
   12 months, not about rule-breaking.
2. **"Other" is a mixed class** (academic, hospital, nonprofit, and other
   lead sponsors per ClinicalTrials.gov `leadSponsor.class`), not a pure
   academic comparator. The contrast is INDUSTRY versus
   `leadSponsor.class` = OTHER only; all other sponsor classes (NIH,
   federal, network, individual, other-government, unknown) are excluded.
3. **The most recent cohort attenuates.** In PCD 2025H1 (descriptive,
   n=889) the bunching gap shrank to +1.23 pp (157/467 = 33.6% industry
   vs 126/389 = 32.4% other). Of the 10.19 pp shrinkage from the 2024
   gap, about 69% is industry bunching falling (40.6% → 33.6%) and
   about 31% is other sponsors bunching more (29.2% → 32.4%) — not
   other-sponsor bunching alone. Industry on-time submission was also
   lower (236/467 = 50.5% vs 238/389 = 61.2%).
   Whether that is a real convergence, a status-censoring artefact (trials
   not yet marked completed are excluded, and industry never-submitted share
   is higher in recent cohorts), or certification-of-delay use cannot be
   separated here. The confirmed claim is the 2018–2024 pattern.

## Design

- **Universe (identical all cohorts, HLACT-like approximation — HLACT
  means "highly likely applicable clinical trial", the standard
  approximation to the trials legally required to report; ACT below
  means "applicable clinical trial"):**
  interventional, completed/terminated, ≥1 US site, drug/biological,
  Phase 2/3/4, from ClinicalTrials.gov API v2 (snapshot 2026-12-29).
- **Discovery:** PCD 2018–2023, n=13,287. The bunching pattern was noticed
  post-hoc while testing a different (killed) hypothesis about sponsor
  posting lag; discovery numbers below are therefore exploratory.
- **Confirmatory held-out:** PCD 2024, n=2,049, disjoint from discovery
  (zero NCT overlap, verified), same Final Rule regime, every trial at
  least 728 days past PCD at the 2026-12-29 pull (the latest possible
  PCD, 2024-12-31, is just under two years before the pull), so day-365
  outcomes are fully determined. Hypotheses,
  endpoints, and pass/kill thresholds were written down before the pull
  ([results/PRESTATE.md](results/PRESTATE.md)): H1 bunching gap ≥ +5 pp with
  CI excluding 0; H2 posted-by-365 gap among on-time submitters ≤ −8 pp with
  CI excluding 0; H3 industry on-time submission not worse than −3 pp.
  **All three passed.**
- Month-precision PCD set to mid-month (10/2,049 held-out; day-precision
  sensitivity unchanged). Negative lags from revised PCD retained.

## Results

| Cohort | Bunch 331–365 d, industry vs other | Posted ≤365 given on-time submit | Submit ≤365 |
|---|---|---|---|
| Discovery PCD 2018–2023 (n=13,287) | 33.4% vs 21.5% (**+11.84 pp**, 10.29–13.38) | 22.4% vs 38.8% (**−16.35 pp**) | 44.6% vs 42.5% (+2.14) |
| **Held-out PCD 2024 (n=2,049)** | 40.6% vs 29.2% (**+11.42 pp**, 7.23–15.61) | 25.0% vs 39.9% (**−14.88 pp**, −20.41 to −9.34) | 56.9% vs 55.5% (+1.47) |
| Held-out Phase 3/4 only (n=860) | 41.8% vs 24.8% (+16.98 pp) | 27.8% vs 41.2% (−13.34 pp) | 59.9% vs 48.4% (+11.44) |
| Secondary PCD 2025H1 (n=889, descriptive) | 33.6% vs 32.4% (+1.23 pp) | 29.7% vs 37.8% (−8.15 pp) | 50.5% vs 61.2% (−10.65) |
| Diabetes, PCD 2024+2025H1 (n=100, descriptive) | 35.9% vs 24.2% (+11.70 pp, CI wide) | 14.8% vs 41.2% (−26.36 pp, CI wide) | 42.2% vs 51.5% |
| Incretin diab/obesity, 2024+2025H1 (n=37, descriptive) | 55.6% vs 22.2% (+33.33 pp) | 0.0% vs 42.9% (−42.86 pp) | 55.6% vs 77.8% |

*Denominators for every percentage in the table (industry / other).
The contrast is INDUSTRY versus `leadSponsor.class` = OTHER only; all
other sponsor classes (NIH, federal, network, individual,
other-government, unknown) are excluded, so these sum to less than
each cohort n. Bunching and submit-≤365 percentages use all trials
in the sponsor class; posted-≤365 percentages use only on-time
submitters. Discovery 2018–2023: 6,587 / 6,000 trials, on-time
2,937 / 2,547. Held-out 2024: 1,101 / 867, on-time 627 / 481.
Held-out Phase 3/4: 486 / 351, on-time 291 / 170. Secondary 2025H1:
467 / 389, on-time 236 / 238. Diabetes 2024+2025H1: 64 / 33, on-time
27 / 17. Incretin 2024+2025H1: 27 / 9, on-time 15 / 7. Full counts in
`results/summary.json`.*

![Chart of when trial results were first submitted relative to the 12-month deadline, showing submissions bunching in the final month (days 331 to 365) — 447 of 1,101 industry trials (40.6 percent) versus 253 of 867 other-sponsor trials (29.2 percent) in the held-out 2024 cohort — with a sharp drop right after day 365.](figures/fig1_submit_lag_bunching.png)

*Figure: first-submission timing relative to the 12-month deadline in
the held-out 2024 cohort (industry n=1,101, other n=867; contrast is
INDUSTRY versus `leadSponsor.class` = OTHER only, all other sponsor
classes excluded). Generated by `code/make_figures.py` from
`results/summary.json`.*

Supporting details (held-out 2024): industry submissions on days 364–365
numbered 161 vs 10 on days 366–367 (other sponsors 73 vs 18) — a cliff at
the deadline, not a smooth tail. Median submit→post QC gap was *shorter*
for industry (51 vs 60 days), so the invisibility gap is submission timing,
not slower QC. Bunching rose in both classes versus discovery (industry
2,197/6,587 = 33.4% → 447/1,101 = 40.6%; other 1,291/6,000 = 21.5% →
253/867 = 29.2%) alongside higher on-time submission —
recent compliance gains are substantially deadline-eve compliance.
Held-out diabetes/incretin cells (2024+2025H1 pooled, in the table
above) are small and reported descriptively only.

## Limitations

- Certifications of delay (legal deferral up to 2 years for products seeking
  approval) are not observed in this pull and likely explain part of
  industry late/never submission, especially in recent cohorts.
- `resultsFirstPostDate` may postdate first public availability with QC
  comments (posted-with-comments since 2020), so true public availability is
  somewhat earlier than measured — for both classes.
- Universe is an HLACT-like approximation, not a legal ACT determination;
  some included trials may not be legally required to report, and vice versa.
- Status (completed/terminated) is as of pull date; recent cohorts are
  subject to status-censoring, the likely driver of part of the 2025H1
  attenuation and of higher never-submitted shares there (industry
  34.3% of 467 industry trials in 2025H1).
- Sponsor class is lead sponsor only; collaborator/funder industry involvement
  in "other" trials is not captured.

## Prior work

Sponsor compliance levels are well documented: Anderson et al., NEJM 2015
(13.4% reported within 12 months, 2008–2012 HLACTs); DeVito et al., Lancet
2020 (40.9% submitted within 1 year; industry 50.3% vs non-industry 33.8%);
sponsor-level analyses through 2024 (Mughal et al. 2025); and the Oxford
FDAAA TrialsTracker live monitor. Those works quantify *whether* results
arrive on time. Targeted searches on 2026-12-29 found no paper quantifying
*within-window deadline bunching by sponsor class* or the resulting
submit-vs-posted inversion at day 365; timing histograms in prior work may
show bunching descriptively. That is a statement about those searches, not a
claim of priority.

## Reproduce

Preferred: `bash reproduce.sh` from this folder — it uses your
`python3` if `matplotlib` is already available, otherwise installs the
pinned requirements into a `.venv` in scratch, re-runs everything below,
and prints a MATCH/DRIFT headline check against the 2026-12-29 snapshot.

Raw downloads and trial/participant-level intermediates go to a scratch
directory **outside this package** — by default a fresh temporary
directory that `reproduce.sh` deletes when it finishes. Nothing raw is
written into the package folder; only aggregate `results/` and
`figures/` are written here. If your temp directory is small or full,
choose the scratch location yourself (a directory you set is kept after
the run, so downloads can be reused):

```bash
OPENBIOLOGY_SCRATCH=/path/with/room bash reproduce.sh
```

Equivalently, by hand (the fetch/analysis script itself is
standard-library only — `matplotlib`, pinned in `requirements.txt`, is
needed only to redraw the figure):

```bash
bash reproduce.sh   # installs pinned requirements into a scratch .venv (PEP 668-safe), then runs both steps
```

(`01_fetch_and_test.py` pulls the cohorts, writes the raw API caches
and `trials.csv` to scratch outside this package plus
`results/summary.json` here, and prints the verdict; `make_figures.py`
builds the figure from `results/summary.json`. Run by hand without
`OPENBIOLOGY_SCRATCH` set, the script uses a
`deadline-bunching-on-time-invisible-scratch` folder in your system
temp directory.)

**Public data:** ClinicalTrials.gov API v2
https://clinicaltrials.gov/api/v2/studies (trial records and
submission/posting dates; see Data provenance below).

## Data provenance and redistribution

Source: ClinicalTrials.gov (U.S. National Library of Medicine), API v2 —
public registry records, no participant-level data. No raw registry dump and
no trial-level table are redistributed here — only aggregate counts, rates,
and percentages, plus fetch/analysis code.

## AI-use disclosure

This analysis — hypothesis screening, the post-hoc discovery, pre-statement,
code, statistical checks, figure, this write-up, and packaging this record — was
produced with substantial AI assistance (Muse agents directed by Tanmay Patil,
December 29, 2026), including a confirmatory held-out test designed to kill the
finding before it was kept. All numbers above are outputs of the committed
scripts on the cited public data. This record is Preliminary and has not been
peer-reviewed; independent checking is welcomed and should precede any citation
or policy use. Responsibility for the work is Tanmay Patil's.

Version history and verification logging are recorded in [`CHANGELOG.md`](CHANGELOG.md); the label remains Preliminary.

## How to cite

This is a preliminary, non-peer-reviewed research record. If you use
these results, cite the record and its status, e.g.:

> Patil T. On time but invisible: industry trial results bunch at the FDAAA deadline, so legal compliance and public availability diverge. Preliminary research record (not peer-reviewed; produced with substantial AI assistance directed by Tanmay Patil),
> December 29, 2026. Analysis code and aggregate results in this
> repository; source data: ClinicalTrials.gov public registry data (API v2).

Please also cite the source data above, and carry the preliminary
status and the limitations stated in this record with any reuse.

License: code is under the [MIT License](LICENSE-MIT). Written
notes, figures, and derived aggregate results authored for this
package are under [CC BY 4.0](LICENSE-CC-BY-4.0). Source data
remain under their own terms and are not relicensed here; see
the license section in this record for the full terms.

<a id="licence"></a>

## License

Code: MIT ([LICENSE-MIT](LICENSE-MIT)). Written notes, figures, and derived
aggregate results: CC BY 4.0 ([LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)).
ClinicalTrials.gov records remain under their own terms and are not
relicensed here.

## Repository layout

```
README.md                  this file
requirements.txt
LICENSE-MIT / LICENSE-CC-BY-4.0
code/
  01_fetch_and_test.py     fetch cohorts, endpoints, pre-stated verdict
  make_figures.py          figure from results/ tables only
figures/                   fig1 (generated by make_figures.py)
results/                   summary.json (aggregate) + PRESTATE.md
data/README.txt            provenance note only; raw caches/trial-level CSV go to scratch outside the package
```

[Back to Biology Research Records — index of all records and their status labels](../README.md) · [Back to plain-language summary](#plain-language-summary)
