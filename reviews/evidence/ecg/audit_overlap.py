"""Check the pinned Brugada-HUCA v1 partitions. Public manifests only.

Python 3.10+. No dependency on ECGBench. No local cache unless supplied.
Results are aggregate counts for the ten-fold partition and its rotations.
"""

import argparse
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from io import StringIO
from itertools import permutations
from pathlib import Path
from urllib.request import urlopen

SOURCE = "https://physionet.org/files/brugada-huca/1.0.0/"
GITHUB = "031d22b1cc3f12c44e6a0b82f555756c172d129d"
REV = "ecedddd876af6b871db9e91eea65c4f124f29fb6"
HF = f"https://huggingface.co/datasets/vlbthambawita/ECGBench/resolve/{REV}/brugada_huca/"
PARTITION = "2b866149bfe23c54802d88f329c1e8e9f3c7ebb1f66ea4899699dbdad81fe5c5"
FILES = {
    "SHA256SUMS.txt": "e97ed22632bc69330080ed26afbda923da94467b60dd84350aac4f4406c8fe43",
    "clean/folds.csv": "ad65d8d3d6a4afc45b4ccc426e335a63bf1070a2fd104dd3968ceaec54916052",
    "original/folds.csv": "d6fe37f420679fac77c376aacc36f0266acc48c9e173c5a4a65fefe89b206552",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_bytes(name, local=None):
    if local is None:
        url = (SOURCE if name == "SHA256SUMS.txt" else HF) + name
        with urlopen(url, timeout=45) as response:
            payload = response.read(1_000_000)
    else:
        payload = (local / name).read_bytes()
    require(sha256(payload).hexdigest() == FILES[name], "Unexpected source bytes for " + name)
    return payload


def released_inputs(local=None):
    """Reject source drift before deriving any results from these releases."""
    return {name: read_bytes(name, local) for name in FILES}


def parse(blobs):
    sums = {}
    for line in blobs["SHA256SUMS.txt"].decode().splitlines():
        digest, name = line.split(maxsplit=1)
        key = name.removeprefix("*").removeprefix("./")
        require(key not in sums, "Duplicate checksum path")
        sums[key] = digest

    versions = []
    for version in ("clean", "original"):
        data = blobs[f"{version}/folds.csv"].decode("utf-8-sig")
        fold = {}
        for row in csv.DictReader(StringIO(data)):
            i = row["patient_id"]
            f = int(row["fold"])
            require(i.isdecimal() and i not in fold, "Unexpected ID")
            require(row["signal_path"].removesuffix(".dat") == f"files/{i}/{i}", "Path mismatch")
            require(1 <= f <= 10, "Unexpected fold")
            role = "test" if f == 10 else "val" if f == 9 else "train"
            require(role == row["default_split"], "Default assignment mismatch")
            fold[i] = f
        digest = sha256("\n".join(f"{i},{fold[i]}" for i in sorted(fold)).encode()).hexdigest()
        require(digest == PARTITION and len(fold) == 363, "Unexpected partition")
        versions.append(fold)
    require(versions[0] == versions[1], "Split versions differ")
    return sums, {f"files/{i}/{i}.dat": f for i, f in versions[0].items()}


def classify(training, validation, testing):
    """Count cross-role digest matches and derive a train-only sensitivity status."""
    tr, va, te = map(set, (training, validation, testing))
    collision = len(va & te)
    drop = sum(h in va or h in te for h in training)
    if collision:
        status = "held_out_conflict"
    elif drop == len(training):
        status = "no_training_left"
    elif drop:
        status = "filter_train"
    else:
        status = "unchanged"
    usable = status in ("filter_train", "unchanged")
    return dict(
        n_train=len(training),
        n_val=len(validation),
        n_test=len(testing),
        train_val_shared_digests=len(tr & va),
        train_test_shared_digests=len(tr & te),
        val_test_shared_digests=collision,
        matched_training_rows=drop,
        train_size_after=len(training) - drop if usable else "",
        status=status,
    )


def rotations(sums, folds):
    """Sweep the 10 x 9 ordered, distinct validation/test fold choices."""
    by_fold = defaultdict(list)
    for path, f in folds.items():
        by_fold[f].append(sums[path])
    require(set(by_fold) == set(range(1, 11)), "Ten nonempty folds required")
    output = []
    for val, test in permutations(sorted(by_fold), 2):
        train = [h for f, digests in by_fold.items() if f not in (val, test) for h in digests]
        result = classify(train, by_fold[val], by_fold[test])
        output.append(dict(val_fold=val, test_fold=test, **result))
    return output


def report(sums, folds, results):
    groups = defaultdict(list)
    for path, f in folds.items():
        groups[sums[path]].append(f)
    pairs = sorted(sorted(fs) for fs in groups.values() if len(fs) > 1)
    default = next(r for r in results if (r["val_fold"], r["test_fold"]) == (9, 10))
    print("v1 clean and original: identical membership, counted once")
    print("Distinct paths", len(folds), "unique .dat digests", len(groups))
    print("Repeated fold pairs", pairs)
    print("Default", default)
    print("Ordered validation/test choices", len(results))
    print("Status", dict(sorted(Counter(r["status"] for r in results).items())))
    for pair in ("train_test", "train_val", "val_test"):
        print(
            pair,
            "rotations with shared digests",
            sum(r[pair + "_shared_digests"] > 0 for r in results),
        )
    counts = Counter(r["matched_training_rows"] for r in results if r["status"] == "filter_train")
    print("Training records removed -> eligible choices", dict(sorted(counts.items())))
    print("No model performance or subject identity inferred.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--local", type=Path, help="Root with SHA256SUMS.txt and both fold directories"
    )
    parser.add_argument("--out", type=Path, help="Write a new aggregate CSV")
    args = parser.parse_args()
    sums, folds = parse(released_inputs(args.local))
    results = rotations(sums, folds)
    report(sums, folds, results)
    if args.out:
        with args.out.open("x", encoding="utf8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=results[0])
            writer.writeheader()
            writer.writerows(results)


if __name__ == "__main__":
    main()
