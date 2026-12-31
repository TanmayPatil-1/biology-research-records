"""Run the documented local tests without downloads, external services or a model."""

import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Tests require ordinary Python without -O")
    manifests = (
        "hearing",
        "hearing_quality",
        "hearing_qa",
        "hearing_bounds",
        "hearing_aux",
        "hearing_severity",
        "ecg",
        "indexes",
        "hearing_device",
        "hearing_context",
        "brfss_cdc",
        "brfss_context",
        "brfss_ahr",
        "shell_review",
        "hearing_extension",
        "brfss_mask",
        "brfss_sex",
        "brfss_holdout",
        "brfss_qa",
        "brfss_earlier",
        "brfss_pairs",
        "brfss_denominator",
        "brfss_counts",
        "brfss_prior",
        "brfss_benchmarks",
    )
    for name in manifests:
        src = ROOT / name
        manifest = src / (
            "SHA256SUMS.txt" if name in ("ecg", "indexes") else "SHA256SUMS"
        )
        for line in manifest.read_text().splitlines():
            sha, path = line.split(maxsplit=1)
            assert sha == hashlib.sha256((src / path).read_bytes()).hexdigest(), (
                name,
                path,
            )
    steps = [
        ("hearing", "verify.py"),
        ("hearing_quality", "verify.py"),
        ("hearing_bounds", "verify.py"),
        ("hearing_qa", "verify.py --compare ../hearing_quality/results"),
        ("hearing_aux", "verify.py --reference ../hearing_bounds/aggregate.csv"),
        ("hearing_severity", "verify.py"),
        ("cmm", "-m unittest -q test_audit"),
        ("ecg", "-m unittest -q test_audit"),
        ("indexes", "-m unittest -q test_indexes"),
        ("ctgov", "test_registry.py"),
        ("va", "audit.py"),
        ("va", "-m unittest -q test_audit"),
        ("hearing_device", "verify.py"),
        ("hearing_context", "verify.py"),
        ("brfss", "verify.py"),
        ("brfss_ahr", "verify.py"),
        ("brfss_cdc", "verify.py"),
        ("brfss_fixed", "verify.py"),
        ("brfss_context", "verify.py"),
        ("shell_review", "verify.py"),
        ("hearing_extension", "verify.py"),
        ("brfss_mask", "verify.py"),
        ("brfss_cdc", "-m unittest -q test_controls"),
        ("brfss_sex", "verify.py"),
        ("brfss_holdout", "verify.py"),
        ("brfss_qa", "verify.py"),
        ("brfss_earlier", "verify.py"),
        ("brfss_pairs", "verify.py"),
        ("brfss_denominator", "verify.py"),
        ("brfss_counts", "verify.py"),
        ("brfss_prior", "verify.py"),
        ("brfss_benchmarks", "verify.py"),
        ("lab", "make.py --check"),
    ]
    for path, args in steps:
        print("Checking", path, flush=True)
        subprocess.run(
            [sys.executable, "-B", *args.split()], cwd=ROOT / path, check=True
        )
    print(
        "PASS", len(steps), "offline checks and suites, plus", len(manifests), "integrity manifests."
    )


if __name__ == "__main__":
    main()
