import unittest

from knapsack.bnb import branch_and_bound
from knapsack.solver import Item


class BranchAndBoundTest(unittest.TestCase):
    def test_best_pair(self):
        items = [Item("a", 2, 3), Item("b", 3, 4), Item("c", 4, 5)]
        result = branch_and_bound(items, 5)
        self.assertEqual(7, result.total_value)
        self.assertEqual(["a", "b"], sorted(item.name for item in result.chosen))

    def test_nothing_fits(self):
        result = branch_and_bound([Item("a", 9, 9)], 3)
        self.assertEqual(0, result.total_value)

    def test_no_items(self):
        self.assertEqual(0, branch_and_bound([], 3).total_value)
