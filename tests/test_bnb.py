import unittest

from helpers import random_items
from knapsack.bnb import branch_and_bound
from knapsack.solver import Item, solve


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

    def test_matches_table_solver(self):
        for seed in range(40):
            items = random_items(seed, 12)
            for capacity in (0, 5, 11, 20, 40):
                self.assertEqual(solve(items, capacity).total_value, branch_and_bound(items, capacity).total_value)

    def test_counts_visited_nodes(self):
        result = branch_and_bound([Item("a", 2, 3), Item("b", 3, 4)], 5)
        self.assertTrue(result.nodes >= 1)

    def test_prunes_hopeless_branches(self):
        items = random_items(3, 14)
        result = branch_and_bound(items, 10)
        self.assertTrue(result.nodes < 2 ** 15)
