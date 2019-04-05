import unittest

from knapsack.fast import best_value
from knapsack.solver import Item


class FastTest(unittest.TestCase):
    def test_best_pair(self):
        items = [Item("a", 2, 3), Item("b", 3, 4), Item("c", 4, 5)]
        self.assertEqual(7, best_value(items, 5))

    def test_zero_capacity(self):
        self.assertEqual(0, best_value([Item("a", 1, 5)], 0))

    def test_no_items(self):
        self.assertEqual(0, best_value([], 9))

    def test_negative_capacity(self):
        with self.assertRaises(ValueError):
            best_value([Item("a", 1, 1)], -1)

    def test_bad_weight(self):
        with self.assertRaises(ValueError):
            best_value([Item("a", 0, 1)], 3)
