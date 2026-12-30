No raw label text is redistributed in this package (aggregates + code only).
Reproduce downloads the openFDA bulk partitions to scratch
(OPENBIOLOGY_SCRATCH, else ./scratch), extracts harmonized Rx labels to
labels_rx.jsonl.gz in scratch, and deletes the partitions. Reuse a frozen
extraction with OPENBIOLOGY_LABELS_RX=/path/to/labels_rx.jsonl.gz.
Source: https://download.open.fda.gov/drug/label/ snapshot 2026-12-29.
