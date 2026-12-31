"""Offline, standard-library tests. No ECGs, record identifiers or network access."""

import unittest
from collections import Counter
from itertools import permutations
from pathlib import Path

from audit_overlap import classify, rotations
from schedule import BASE, read, solve


class RotationTest(unittest.TestCase):
    def test_rebuild_all_90_from_fold_pairs_only(self):
        # The four hash-sharing pairs and split sizes reproduce the file.
        # No actual record names or hashes are required.
        edges = [(2, 3), (2, 6), (5, 6), (5, 10)]
        occupied = Counter(i for e in edges for i in e)
        folds, sums = {}, {}
        for f in range(1, 11):
            for k in range(36 + (f <= 3) - occupied[f]):
                key = ("single", f, k)
                folds[key] = f
                sums[key] = key
        for edge in edges:
            for f in edge:
                key = ("pair", f, edge)
                folds[key] = f
                sums[key] = edge
        expected = read(Path(__file__).with_name("rotations.csv"))
        for r in rotations(sums, folds):
            saved = expected[r["test_fold"], r["val_fold"]]
            self.assertEqual(saved, {k: str(v) for k, v in r.items()})

    def test_removes_all_train_copies_of_both_held_out_sets(self):
        r = classify(["a", "a", "b", "c", "c"], ["b"], ["a"])
        self.assertEqual((r["matched_training_rows"], r["train_size_after"]), (3, 2))
        self.assertEqual(r["train_test_shared_digests"], 1)

    def test_globally_repeated_digest(self):
        r = classify(["a", "a", "b"], ["a"], ["a"])
        self.assertEqual(r["matched_training_rows"], 2)
        self.assertEqual(r["status"], "held_out_conflict")
        self.assertEqual(r["train_size_after"], "")

    def test_empty_after_filter(self):
        self.assertEqual(classify(["a"], ["b"], ["a"])["status"], "no_training_left")

    def test_schedule_by_exhaustive_enumeration(self):
        # Verify the memoized schedule search without using its algorithm or
        # scanning ECG data. Test 10 always uses validation 9. Check all 9! options.
        edges = {frozenset(x) for x in [(2, 3), (2, 6), (5, 6), (5, 10)]}
        degree = Counter(f for edge in edges for f in edge)
        ranks = Counter()
        first = {}
        for seq in permutations((1, 2, 3, 4, 5, 6, 7, 8, 10)):
            vals = seq + (9,)
            if any(t == v or frozenset((t, v)) in edges for t, v in enumerate(vals, 1)):
                continue
            sizes = [degree[t] + degree[v] for t, v in enumerate(vals, 1)]
            rank = (sum(a != b for a, b in zip(BASE, vals)), max(sizes), sum(sizes))
            ranks[rank] += 1
            first.setdefault(rank, vals)
        output = solve(read(Path(__file__).with_name("rotations.csv")))
        self.assertEqual(output, {key: (n, first[key]) for key, n in ranks.items()})
        self.assertEqual(sum(ranks.values()), 53478)
        self.assertEqual(min(ranks), (3, 3, 16))


if __name__ == "__main__":
    unittest.main()
