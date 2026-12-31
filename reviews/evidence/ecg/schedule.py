"""Optional illustration of a ten-run *alternative* protocol. Standard library.

This protocol has no status in ECGBench. It illustrates a constrained design,
without optimizing on model scores. Use rotations.csv from audit_overlap.py.
"""

import csv
from functools import lru_cache
from itertools import permutations
from pathlib import Path

BASE = (10, 1, 2, 3, 4, 5, 6, 7, 8, 9)
FOLDS = tuple(range(1, 11))


def read(path):
    with path.open(encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    lookup = {(int(r["test_fold"]), int(r["val_fold"])): r for r in rows}
    if len(rows) != 90 or set(lookup) != set(permutations(FOLDS, 2)):
        raise ValueError("Require all 90 ordered, distinct choices")
    return lookup


def solve(lookup):
    # A ten-bit mask records the previously used validation folds.
    # Each cached value is a histogram of all viable completions.
    @lru_cache(None)
    def finish(test, used):
        if test == 11:
            return {(0, 0, 0): (1, ())}
        out = {}
        for val in FOLDS:
            bit = 1 << (val - 1)
            if used & bit or val == test or ((test == 10) != (val == 9)):
                continue
            r = lookup[test, val]
            if r["status"] not in ("filter_train", "unchanged"):
                continue
            removed = int(r["matched_training_rows"])
            for (changes, peak, total), (count, tail) in finish(test + 1, used | bit).items():
                cost = (changes + int(val != BASE[test - 1]), max(peak, removed), total + removed)
                ordered = (val,) + tail
                n, old = out.get(cost, (0, ordered))
                out[cost] = (n + count, min(old, ordered))
        return out

    return finish(1, 0)


def main():
    lookup = read(Path(__file__).resolve().with_name("rotations.csv"))
    solutions = solve(lookup)
    cyclic = [t for t, v in enumerate(BASE, 1) if lookup[t, v]["status"] == "held_out_conflict"]
    if not solutions:
        raise ValueError("No feasible schedule")
    costs = min(solutions)
    count, best = solutions[costs]
    first = sum(n for (d, _, _), (n, _) in solutions.items() if d == costs[0])
    if sorted(best) != list(FOLDS) or best[-1] != 9:
        raise ValueError("Invalid schedule")
    if {z for _, _, z in solutions} != {16}:
        raise ValueError("Expected 16 total removals among eligible schedules")
    print(
        "Illustration only. Fixed test order 1..10, "
        "each validation fold once, default 9/10 retained."
    )
    print("Baseline validation folds", BASE)
    print("Baseline tests with validation/test overlap", cyclic)
    print("Eligible schedules", sum(n for n, _ in solutions.values()))
    print("Minimum changed validation choices", costs[0], "achieved by", first, "schedules")
    print("Smallest peak training exclusions at that distance", costs[1], "achieved by", count)
    print("Total training exclusions over ten runs", costs[2])
    print("First tied schedule in lexicographic order", best)
    print("Test  Validation  Reference train  Remove  Retained train")
    for t, v in enumerate(best, 1):
        r = lookup[t, v]
        print(
            f"{t:4}  {v:10}  {r['n_train']:>15}  "
            f"{r['matched_training_rows']:>6}  {r['train_size_after']:>14}"
        )
    print("Duplicate signals can appear in different test runs. The runs are not independent.")


if __name__ == "__main__":
    main()
