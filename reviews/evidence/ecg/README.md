# Brugada-HUCA in ECGBench

**31 December 2026 · AI-assisted reproducibility check · Local review copy**

The [Muse record](https://github.com/TanmayPatil-1/biology-research-records/tree/634c617019ba5d38c73553ee5a26ed23919696ab/brugada-label-revision) compares the two PhysioNet label files. [Issue 84](https://github.com/vlbthambawita/ECGBench/issues/84) describes one repeated signal across the default training and test sets. This follow-up checks the actual data loader, every choice of two held-out folds and the example’s behavior with different local label files. It includes separate, tested patch proposals. No model was trained or scored.

## What a benchmark user should do

1. **Record the source release and label file checksum.** ECGBench’s `clean` and `original` select fold tables. The local `metadata.csv` supplies labels. On the same fixed partition, choosing the v2 label file changes 9 of 36 test values of `brugada` even though the configuration still reports v1.0.0.
2. **Preserve the published split for replication.** Report a separate sensitivity run excluding the training copy of the repeated test signal. The default train, validation and test counts change from 291 / 36 / 36 to 290 / 36 / 36. Three repeated pairs remain wholly within training.
3. **Recheck each rotation.** A training filter cannot separate validation and test if they already share a signal. For future partitions, keep identical waveforms in one group. Grouping by a record identifier alone cannot enforce waveform independence.

## A. The held-out sets

The two [published fold tables](https://huggingface.co/datasets/vlbthambawita/ECGBench/tree/ecedddd876af6b871db9e91eea65c4f124f29fb6/brugada_huca) have identical membership. Both match the upstream [snapshot](https://github.com/vlbthambawita/ECGBench/blob/031d22b1cc3f12c44e6a0b82f555756c172d129d/ecgbench/data/snapshots/brugada_huca.json). Their 363 distinct paths map to 359 distinct .dat digests. For the four pairs, we verified eight data files, eight headers, raw byte equality within each pair and exactly equal nonconstant 12 × 1,200 tensors returned by ECGBench. This persists after bypassing the repeated line in the separate RECORDS list.

The splitter permits custom validation and test folds. Counting all 10 × 9 ordered choices once gives the following results.

| Scenario | Choices | Implication |
|---|---:|---|
| No shared exact signal across roles | 20 | Keep the partition |
| Training copies of held-out signals, validation and test disjoint | 62 | Exclude 1 to 4 training rows for a separate sensitivity analysis |
| Validation and test share a signal | 8 | The proposed training filter declines the request |

The eight conflicts use folds 2/3, 2/6, 5/6 or 5/10 in either order. In 43 of 90 choices training and test share a digest. These counts describe possible assignments. They give no estimate of how frequently people use those assignments. [All decisions](rotations.csv) include row counts only.

## B. The local source file matters

We reused the same v1 fold tables with each official local label file. In 12 loader calls covering both files, both profiles and all three roles, every cell matched an independent ID-based CSV join. No Python or ECGBench log warning appeared during construction. Both profiles gave the same result.

| Default split | Records | Changed brugada values | Changed basal_pattern values | Changed sudden_death values |
|---|---:|---:|---:|---:|
| Training | 291 | 75 | 34 | 0 |
| Validation | 36 | 9 | 7 | 0 |
| Test | 36 | 9 | 3 | 0 |
| Total | 363 | 93 | 44 | 0 |

The [v2 dictionary](https://physionet.org/files/brugada-huca/2.0.0/metadata_dictionary.csv) explains that `any_basal_pattern` refers to history and `basal_pattern` to the supplied ECG. The former matches all 363 old `basal_pattern` values. The latter includes seven values outside the v1 binary vocabulary. The v1 loader reads only the three named fields in the table. A changed cell can reflect a different definition. Counts for different fields can involve the same record.

The [example](https://github.com/vlbthambawita/ECGBench/blob/031d22b1cc3f12c44e6a0b82f555756c172d129d/examples/load_brugada_huca.py) already specifies a v1 data path in its usage instructions. We deliberately supplied v2 metadata as a reproducibility stress test. This establishes no past misuse and no effect on diagnosis, people or scores. The label revision itself is documented by the depositors. The specific addition is the observed behavior of the fixed downstream partition and example.

## Local patch proposals

- **[Training filter and ten tests](brugada-overlap.patch)** adds `signal_disjoint_train_indices` to the dataset strategy. It reports positions in the supplied training order, rejects a validation/test conflict and leaves the default split untouched. The [guide patch](brugada-usage.patch) shows a PyTorch Subset and requires regenerating the catalogue locally.
- **[Example label check and eight tests](brugada-label-source.patch)** compares the local metadata digest with the bundled v1 snapshot before the example prints v1 meanings. A nonmatching file can simply have different formatting. The check is deliberately strict and limited to the example. Other label workflows stay available.
- **[Optional older-stack compatibility fix](boolean-collation.patch)** converts Boolean metadata scalars to Python booleans at collation. With PyTorch 2.7.1 on CPU, the original profile’s NumPy Boolean flag can cause a TypeError. PyTorch 2.16.0 on CPU handled all our cases without the patch. Treat this separately from the scientific comparisons.

[Reproduction instructions and sources](REPRODUCE.md) cover the scripts, aggregate logs, version checks, tests and a worked rotation option. No record identifiers or ECG samples are distributed here. Replays are internal verification. Independent review is pending.
