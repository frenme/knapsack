import glob
import os
import unittest

from knapsack.bnb import branch_and_bound
from knapsack.fast import best_value
from knapsack.reader import read_any
from knapsack.solver import solve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAMPLES = sorted(glob.glob(os.path.join(ROOT, "examples", "*")))


class ExamplesTest(unittest.TestCase):
    def test_examples_exist(self):
        self.assertTrue(len(EXAMPLES) >= 4)

    def test_solvers_agree_on_examples(self):
        for path in EXAMPLES:
            items = read_any(path)
            for capacity in (0, 5, 10, 25, 60):
                expected = solve(items, capacity).total_value
                self.assertEqual(expected, best_value(items, capacity), path)
                self.assertEqual(expected, branch_and_bound(items, capacity).total_value, path)
