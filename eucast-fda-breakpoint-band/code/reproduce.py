#!/usr/bin/env python3
"""Recompute the five discordant-band shares from transcribed EUCAST MIC bins.

Aggregates only. Bins are exact-MIC observation counts transcribed from the
public EUCAST MIC distribution pages (mic.eucast.org; source pages dated
2026-12-31, retrieved 2026-12-30 EST and re-verified 2026-12-31 UTC).
Each cell records the discordant MIC, its bin index, the stated numerator
and denominator, and the 19 bin counts. The script checks that the bins sum
to the denominator and that the discordant-MIC bin equals the numerator,
then prints each share with a Wilson 95% interval. The interval is a
descriptive precision guide only: the collated histograms are not a defined
sample, so it does not capture collation bias. No pooled figure is printed:
the five cells are an illustrative subset, not a population.
"""
import math
import sys

# EUCAST histogram column labels, mg/L (19 doubling-dilution bins).
MIC_BINS = [0.002, 0.004, 0.008, 0.016, 0.03, 0.06, 0.125, 0.25, 0.5,
            1, 2, 4, 8, 16, 32, 64, 128, 256, 512]

# name: (discordant MIC mg/L, numerator, denominator, bin counts)
CELLS = {
    "E. coli / amikacin (MIC 8: EUCAST wild-type/urinary S, FDA I)":
        (8, 1134, 28531,
         [0, 0, 0, 2, 1, 0, 1, 28, 329, 4723, 15660, 6316, 1134, 191, 56, 36, 4, 5, 45]),
    "E. coli / gentamicin (MIC 4: EUCAST R, FDA I)":
        (4, 799, 78136,
         [0, 0, 4, 6, 25, 49, 522, 8516, 32023, 20499, 3360, 799, 1362, 3725, 6360, 512, 138, 166, 70]),
    "E. coli / piperacillin-tazobactam (MIC 16/4: EUCAST R, ATU 16; FDA I)":
        (16, 1224, 51559,
         [0, 0, 8, 6, 8, 45, 99, 212, 2970, 16358, 20882, 5478, 1855, 1224, 799, 533, 757, 236, 89]),
    "K. pneumoniae / piperacillin-tazobactam (MIC 16/4: EUCAST R, ATU 16; FDA I)":
        (16, 1046, 21147,
         [0, 0, 2, 0, 2, 10, 17, 36, 423, 2498, 7683, 4960, 1756, 1046, 536, 382, 1268, 319, 209]),
    "P. aeruginosa / cefiderocol (MIC 2: EUCAST S, FDA I; small numerator)":
        (2, 26, 2679,
         [48, 78, 68, 89, 246, 572, 761, 499, 169, 85, 26, 16, 18, 4, 0, 0, 0, 0, 0]),
}


def wilson95(numerator, denominator):
    p = numerator / denominator
    z = 1.959963984540054
    scale = 1 + z * z / denominator
    centre = (p + z * z / (2 * denominator)) / scale
    half = z * math.sqrt(p * (1 - p) / denominator
                         + z * z / (4 * denominator * denominator)) / scale
    return 100 * (centre - half), 100 * (centre + half)


def main():
    failures = []
    for name, (mic, numerator, denominator, bins) in CELLS.items():
        if len(bins) != len(MIC_BINS):
            failures.append(f"{name}: {len(bins)} bins, expected {len(MIC_BINS)}")
            continue
        if sum(bins) != denominator:
            failures.append(f"{name}: bins sum to {sum(bins)}, stated denominator {denominator}")
        index = MIC_BINS.index(mic)
        if bins[index] != numerator:
            failures.append(
                f"{name}: discordant-MIC bin ({mic} mg/L) holds {bins[index]}, "
                f"stated numerator {numerator}")
        low, high = wilson95(numerator, denominator)
        print(f"{name}: {numerator}/{denominator} = "
              f"{100 * numerator / denominator:.2f}% "
              f"(Wilson 95% {low:.2f}-{high:.2f}%)")
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print("All bin sums match stated denominators and every numerator equals "
          "its discordant-MIC bin.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
