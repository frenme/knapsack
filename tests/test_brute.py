import unittest

from helpers import random_items
from knapsack.brute import brute_force
from knapsack.solver import Item, solve


class BruteTest(unittest.TestCase):
    def test_best_pair(self):
        items = [Item("a", 2, 3), Item("b", 3, 4), Item("c", 4, 5)]
        result = brute_force(items, 5)
        self.assertEqual(7, result.total_value)
        self.assertEqual(["a", "b"], [item.name for item in result.chosen])

    def test_nothing_fits(self):
        result = brute_force([Item("a", 9, 9)], 3)
        self.assertEqual(0, result.total_value)
        self.assertEqual([], result.chosen)

    def test_matches_table_solver(self):
        for seed in range(20):
            items = random_items(seed, 8)
            for capacity in (0, 4, 9, 15, 30):
                self.assertEqual(solve(items, capacity).total_value, brute_force(items, capacity).total_value)

    def test_too_many_items(self):
        with self.assertRaises(ValueError):
            brute_force(random_items(1, 19), 10)
