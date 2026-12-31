# What does each reproduction command do?

**31 December 2026 · AI-assisted static review of [commit 38ff4ba](https://github.com/TanmayPatil-1/biology-research-records/tree/38ff4bad6b628b8c9c733d7f1bb213c2ae060559)**

Two launchers end after installing dependencies and printing instructions. Two others promise headline arithmetic checks but only verify a status and the presence of data before rebuilding a chart. **The chart numbers themselves pass a separate check.**

## Default paths

The [inventory](paths.csv) covers the 149 record folders with a top-level `reproduce.sh`. Fourteen Python-only entries in the 163-folder index are outside this review. We inspected shell commands, referenced files and documentation without running those launchers. Each count describes the default route with no options, no existing data cache and no special environment settings. Execution, availability and scientific validity remain separate questions.

| Route | Count | What the launcher attempts |
|---|---:|---|
| fetch | 122 | Includes source retrieval in a calculation or census. Some components still use stored inputs. |
| staged | 1 | Requires user-supplied source files before the analysis. |
| table | 17 | Calculates results from packaged or embedded values, including coded inputs. |
| check | 5 | Focuses on consistency, a subset, a classifier self-test or selected headline checks. May also plot. |
| figure | 2 | Checks status and nonempty input, prints the headline and redraws the figure. |
| setup | 2 | Installs requirements and prints directions. The analysis is a separate command. |

The categories describe the main route. We coded mixed routes as fetch if they included a source request by default. Installing dependencies alone does not count. Among packaged workflows we distinguished deriving a result from checking previously computed results. Scope notes highlight selected exceptions. Each entry has a one-based launcher line and a supporting line in a file relative to that record. The path labels are reviewer judgments. The script checks coverage, source anchors and hashes, including a request marker in every fetch entry. It cannot prove runtime reachability or check every dependency.

A status word alone can mislead. [Draw-time labels](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/draw-time-labels/reproduce.sh#L10-L20) explicitly limits FULL to a selected cross-check of sibling results. [Outcome tier](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/ctgov-outcome-tier-not-posted/reproduce.sh#L3-L9) queries the live registry yet reports AGGREGATES_ONLY because the figure and hand coding have separate provenance. [Pregnancy registry](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/pregnancy-registry-silence/README.md#L1498-L1511) explicitly requires four additional inputs for full completion.

## Specific fixes

- In [urine creatinine](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/urine-creatinine-correction-uptake/reproduce.sh#L4-L5) and [youth ACR](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/youth-acr-confirmation/reproduce.sh#L4-L5), label the shell command as setup. The respective READMEs explain manual input staging followed by `python3 code/nhanes_acr.py` or `python3 code/analyze.py`.
- Align the [BRFSS shell precheck](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/brfss-missing-state-pooled-trend-artifact/reproduce.sh#L11-L15) with the [reader](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/brfss-missing-state-pooled-trend-artifact/code/01_brfss_episodes.py#L5-L30). On case-sensitive systems with ordinary shell globbing, one unmatched extension can make the combined `ls` fail even with all five years present. The precheck also ignores `BRFSS_SCRATCH`.
- [Vial discard](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/single-dose-vial-discard-statement/README.md#L229-L237) and [allergy labeling](https://github.com/TanmayPatil-1/biology-research-records/blob/38ff4bad6b628b8c9c733d7f1bb213c2ae060559/sulfonamide-cross-allergy-discordance/README.md#L269-L277) promise arithmetic checks. In both launchers, lines 11–13 check for Preliminary status and nonempty rows, then print the stored headline. Both plotting scripts read the displayed percentages directly. Run the dedicated check below or narrow the wording.

## Verification

[All 21 displayed rates](plots.csv) agree with the paired aggregate counts to one decimal. The seven vial rows include a three-cohort sum check. The 14 allergy rows match their original-packager counts. A fifteenth generic, indapamide, is in the source tables only. Its original-packager denominator is one. We retain the small-cell caveats in the source paper trail. These comparisons check internal arithmetic on the published aggregates. They do not repeat label review or assess safety.

Use Python 3.10 or newer with the standard library. In this directory run `python -B verify.py` for the inventory and stored table checks. The new checker rejects each of 21 in-memory single-cell changes of 0.1 percentage point. This is a test of the new checker. No original launcher was executed. For source verification, set `REPO` to a local checkout of the exact commit above.

```sh
python -B verify.py --repo "$REPO"
python -B figures.py --repo "$REPO" --csv > regenerated.csv
cmp plots.csv regenerated.csv
```

[Recorded output](checked.txt) · [Verifier](verify.py) · [Figure joins](figures.py). Each pair digest in the inventory is SHA-256 of the launcher bytes, a single zero byte and the evidence-file bytes in that order. When the evidence is in the launcher itself, its bytes appear twice.
