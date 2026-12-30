# Garmin Venu 3 ECG inconclusive rate rises after exercise in 32 healthy young adults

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
[Why it matters](#why-it-matters) · [Methods](#methods) ·
[Caveats](#caveats--read-first) · [Prior work](#prior-work) ·
[Pending gates](#pending-gates) · [Reproduce](#reproduce) ·
[How to cite](#how-to-cite) ·
[Data provenance](#data-provenance-and-redistribution) ·
[AI-use disclosure](#ai-use-disclosure) · [License](#license) ·
[Repository layout](#repository-layout)

## Plain-language summary

Some smartwatches record a single-lead ECG (electrocardiogram, a heart
rhythm tracing) and label it sinus rhythm (normal), AFib (atrial
fibrillation, an irregular rhythm), or inconclusive (the watch will
not classify it). This record asks a yield question: how often does
the watch refuse to classify, before vs after exercise?

In a PhysioNet dataset of 32 healthy volunteers aged 19–30 wearing a
Garmin Venu 3, inconclusive labels were 9.9% of pre-exercise windows
and 27.4% of post-exercise windows. The main reason is documented by
Garmin: above 100 beats per minute the app returns inconclusive by
design for non-AFib rhythms. This is yield quantification in one
dataset — not an AFib accuracy claim, and not a claim about all
smartwatches.

**Words used below:** *window* = one watch ECG recording attempt;
*inconclusive* = device label, not a diagnosis; *pp* = percentage
points; *paired difference* = each participant's post-minus-pre change,
averaged.

## Key numbers

PhysioNet smartwatch-and-12-lead-ecg v1.0.0, 32 participants
(21 men, 11 women, 19–30 years), 647 windows. Machine-readable:
[`results/smartwatch_ecg.csv`](results/smartwatch_ecg.csv).

| Condition | Windows | Inconclusive |
|---|---:|---:|
| Pre-exercise | 322 | 32 (9.9%) |
| Post-exercise | 325 | 89 (27.4%) |

- Participant-paired difference +17.7 pp (bootstrap 95% CI +9.3 to
  +26.9); 20/32 participants increased, 4 decreased, 8 unchanged;
  24/32 had at least one post-exercise inconclusive window.
- Post-exercise device heart rate 101–120 bpm: 49/49 inconclusive;
  >120 bpm: 17/17 inconclusive — as Garmin's instructions specify
  (non-AFib at 100–120, any rhythm >120, return inconclusive).
  Heart rate 50–100 post: 11/247 (4.5%) inconclusive; pre 16/306
  (5.2%). HR=0 poor-signal windows are their own bucket: 12 post,
  7 pre, all inconclusive.
- By post-exercise window order 1–10, inconclusive share was
  65.6, 46.9, 40.6, 31.3, 21.9, 18.8, 9.4, 12.5, 12.5, 18.8%
  (n=32 each; 5 additional window-11 repeats, all sinus). Window timing relative to exercise end is not
  pinned here, so no recovery-time claim is made; the series falls
  then rebounds.
- Dataset alignment-reliable flag: 89.2% post (290/325) vs 96.6% pre
  (311/322). This is the dataset's alignment flag, not a direct
  signal-quality measure.
- AFIB labels: exactly 3, all pre-exercise, one participant, heart
  rates 86/86/90 bpm. No adjudication against the 12-lead is done in
  this record; no false-positive claim is made.

> **Do not quote this record as** smartwatch AFib accuracy, a claim
> about all devices/users, or recovery kinetics. One watch model,
> 32 healthy young adults, seated protocol.

## Claim

> In PhysioNet smartwatch-and-12-lead-ecg v1.0.0 (Garmin Venu 3,
> 32 healthy volunteers 19–30 y, 647 windows), inconclusive labels
> rose from 9.9% pre-exercise (32/322) to 27.4% post-exercise
> (89/325); participant-paired difference +17.7 pp (bootstrap 95% CI
> +9.3 to +26.9). Post-exercise windows above 100 bpm were 100%
> inconclusive (66/66), as Garmin's documented heart-rate gate
> specifies; 50–100 bpm windows were 4.5% inconclusive post
> (11/247). Yield quantification only; no AFib accuracy claim.

## Why it matters

Post-exercise is when users may most want a rhythm check and when
heart rate is most likely to exceed the classification gate. Yield —
how often no answer is returned — is part of device usefulness and
should be reported with denominators, by heart-rate band.

## Methods

Downloaded the five metadata CSVs of PhysioNet
smartwatch-and-12-lead-ecg v1.0.0 (Puszkarski et al. 2026,
DOI 10.13026/b402-y671, published 2026-12-18) and counted device
labels by condition, heart-rate band (HR=0 shown separately), window
order, and participant. Paired bootstrap over participants
(10,000 resamples). Labels are unmodified app outputs. Five
volunteers were under Garmin's intended age ≥22 per dataset
limitations. `code/reproduce.py` recomputes every number.

## Caveats — read first

- One device/app version, healthy young cohort, seated cycle-ergometer
  protocol; do not generalise to patients or other watches.
- The >100 bpm 100% figure is true by documented design; the empirical
  content is how many post-exercise windows fall in that band (66/325).
- Window timing after exercise is unpinned; no recovery-time claim.
- 12-lead adjudication pending; AFIB labels unadjudicated here.
- Repeat/additional windows exist in the dataset; order counts are
  as shipped in the metadata.

## Prior work

Garmin ECG instructions document the heart-rate gate
(https://www.garmin.com/garmin-technology/health-science/ecg/results/
and instructions for use PDF linked from the dataset page).
Resting/clinical inconclusive rates around 15–21% are reported in
prior wearable studies (different setting). Novelty
(search-bounded, 2026-12-30): searches for the dataset slug/DOI
returned only the PhysioNet record
(https://www.physionet.org/content/smartwatch-and-12-lead-ecg/1.0.0/),
no prior analysis; the dataset authors' own pairing claim is theirs
and bounded. Contribution claimed: yield quantification in this
dataset only.

## Pending gates

12-lead adjudication, window-timing pinning, promotion decision.
Record remains Preliminary.

## Reproduce

`bash reproduce.sh` downloads the v1.0.0 metadata CSVs from PhysioNet
into scratch, recomputes counts, prints MATCH and
`REPRODUCE_STATUS=FULL`. Version-pinned dataset: exact match expected.

## How to cite

Patil, T. (2026). Garmin Venu 3 ECG inconclusive rate rises after
exercise in 32 healthy young adults. Biology Research Records.
Preliminary, not peer reviewed. AI-assisted.
https://github.com/TanmayPatil-1/biology-research-records/tree/main/smartwatch-ecg

## Data provenance and redistribution

Source: Puszkarski et al., PhysioNet smartwatch-and-12-lead-ecg
v1.0.0, DOI 10.13026/b402-y671, RRID:SCR_007345. Dataset licence as
stated on PhysioNet; no participant-level data redistributed here,
aggregates only.

## AI-use disclosure

Produced with substantial AI assistance (Muse agents directed by
Tanmay Patil); responsibility for the work is Tanmay Patil's. Independent
re-run, claims/novelty audit, accessibility pass, and adversarial
quote-mine were completed before publication (2026-12-30) and fixes
applied. Not peer reviewed.

## License

Code: MIT (`LICENSE-MIT`). Notes and aggregates: CC BY 4.0
(`LICENSE-CC-BY-4.0`). Source data remain under their providers' terms
and are not relicensed here; no participant-level source data are
redistributed in this record.

## Repository layout

- `README.md` — this record.
- `code/reproduce.py` — downloads public source data to scratch and
  recomputes every headline number.
- `reproduce.sh` — one-command reproduction.
- `requirements.txt` — pinned dependencies (or standard-library note).
- `results/` — aggregate summary tables shipped with the record.
- `data/README.txt` — source-data pointer; no raw data shipped.
- `CHANGELOG.md` — checks logged at publication.
- `LICENSE-MIT`, `LICENSE-CC-BY-4.0`, `.gitignore`.
