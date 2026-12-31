"""Check how a fixed fold table and local label file interact, without reading ECGs.

The default is a standard-library reproduction. Add --loader for an in-process
check using ecgbench.ECGDataset with both versions of the released fold table.
The only durable output is aggregate stdout. No labels are corrected.
"""

import argparse
import csv
import logging
import warnings
from hashlib import sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

from audit_overlap import FILES, parse, released_inputs, require

ROOT = "https://physionet.org/files/brugada-huca/"
SUMS = {
    1: FILES["SHA256SUMS.txt"],
    2: "b8de13b45428323824e307c0f1bcac61fe5889c9b0ed2bb01a59de9bfe83a6ee",
}
METADATA = {
    1: "2ae5e0c11e86f1675ebc3e1efb5a7a9ff6b6abdce75796a4013020fe46b11ef8",
    2: "43f1f50dc7c12f1009efd6e5408086d39baac9c4fe6c1dd0f365e8e945e6018b",
}
FIELDS = ("brugada", "basal_pattern", "sudden_death")


def read_verified(source_version, name, expected):
    with urlopen(f"{ROOT}{source_version}.0.0/{name}", timeout=45) as rsp:
        b = rsp.read(1_000_000)
    require(sha256(b).hexdigest() == expected, "Changed public source. Review release.")
    return b


def read_table(b):
    return list(csv.DictReader(StringIO(b.decode("utf-8-sig"))))


def metadata(blobs):
    raw = {}
    records = {}
    signals = {}
    for version in (1, 2):
        checksums = (
            blobs["SHA256SUMS.txt"] if version == 1 else read_verified(2, "SHA256SUMS.txt", SUMS[2])
        )
        m = {path: h for h, path in [s.split(maxsplit=1) for s in checksums.decode().splitlines()]}
        signals[version] = {k: h for k, h in m.items() if k.endswith((".dat", ".hea"))}
        require(m["metadata.csv"] == METADATA[version], "Changed label file in manifest")
        raw[version] = read_verified(version, "metadata.csv", METADATA[version])
        r = read_table(raw[version])
        records[version] = {x["patient_id"]: x for x in r}
        require(len(records[version]) == len(r) == 363, "Label coverage")
    require(
        signals[1] == signals[2] and len(signals[1]) == 726, "Waveform or header manifest mismatch"
    )
    require(records[1].keys() == records[2].keys(), "Record ID mismatch")
    return raw, records


def compare(blobs, records):
    rows = read_table(blobs["clean/folds.csv"])
    a, b = records[1], records[2]
    require(a.keys() == {r["patient_id"] for r in rows}, "Table join failed")
    print(
        "Both source files have 363 unique IDs. "
        "Both waveform manifests match on 726 .dat/.hea files."
    )
    print("Holding one published v1 partition fixed, changed field values by default split")
    print("role n", *FIELDS)
    for role in ("train", "val", "test", "all"):
        cohort = [r["patient_id"] for r in rows if role == "all" or r["default_split"] == role]
        diff = [sum(a[k][field] != b[k][field] for k in cohort) for field in FIELDS]
        print(role, len(cohort), *diff)
    print(
        "v1 basal_pattern equals v2 any_basal_pattern",
        sum(a[k]["basal_pattern"] == b[k]["any_basal_pattern"] for k in a),
        "of",
        len(a),
    )
    print(
        "v2 basal_pattern outside the v1 binary vocabulary",
        sum(x["basal_pattern"] not in ("0", "1") for x in b.values()),
    )
    print("A field name can persist across releases while its definition changes.")


class CountWarnings(logging.Handler):
    def __init__(self):
        super().__init__(logging.WARNING)
        self.count = 0

    def emit(self, record):
        self.count += 1


def check_loader(blobs, raw, records):
    from ecgbench import ECGDataset
    from ecgbench.metadata.snapshot import SNAPSHOTS_DIR, load_snapshot

    config = load_snapshot(SNAPSHOTS_DIR / "brugada_huca.json")
    require(
        config["inputs"]["metadata.csv"] == METADATA[1] and config["dataset_version"] == "1.0.0",
        "Snapshot outside scope",
    )
    count = 0
    listener = CountWarnings()
    logger = logging.getLogger("ecgbench")
    logger.addHandler(listener)
    try:
        with TemporaryDirectory() as td, warnings.catch_warnings(record=True) as alerts:
            warnings.simplefilter("always")
            base = Path(td)
            for v in (1, 2):
                folder = base / str(v)
                folder.mkdir()
                (folder / "metadata.csv").write_bytes(raw[v])
                for profile in ("clean", "original"):
                    name = f"{profile}/folds.csv"
                    (folder / profile).mkdir()
                    (folder / name).write_bytes(blobs[name])
                    rows = read_table(blobs[name])
                    for role in ("train", "val", "test"):
                        ds = ECGDataset(
                            "brugada_huca",
                            data_path=folder,
                            version=profile,
                            split=role,
                            labels=True,
                            metadata_source="local",
                        )
                        ids = [r["patient_id"] for r in rows if r["default_split"] == role]
                        require(
                            ds.config.version == "1.0.0" and ds.version == profile,
                            "Different configured version",
                        )
                        require(
                            ids == ds.metadata_df["patient_id"].astype(str).tolist(),
                            "Loader row order",
                        )
                        labels = ds.labels_df
                        require(
                            set(labels.columns) == set(FIELDS) and len(labels) == len(ids),
                            "Unexpected labels",
                        )
                        for field in FIELDS:
                            expected = [int(records[v][k][field]) for k in ids]
                            require(
                                expected == labels[field].tolist(),
                                "Independent input join differs from loader",
                            )
                        count += 1
            print("Loader joins agreeing with direct CSV extraction", count, "of 12")
            print("Configured source version 1.0.0 in all calls, fold profiles clean and original")
            print(
                "Python warnings during construction",
                len(alerts),
                "ECGBench logged warnings or errors",
                listener.count,
            )
    finally:
        logger.removeHandler(listener)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--loader", action="store_true")
    args = p.parse_args()
    blobs = released_inputs()
    parse(blobs)
    raw, records = metadata(blobs)
    compare(blobs, records)
    if args.loader:
        check_loader(blobs, raw, records)


if __name__ == "__main__":
    main()
