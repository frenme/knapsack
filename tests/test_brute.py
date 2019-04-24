import unittest

from knapsack.brute import brute_force
from knapsack.solver import Item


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
