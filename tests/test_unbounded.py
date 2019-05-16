import unittest

from knapsack.solver import Item
from knapsack.unbounded import unbounded


class UnboundedTest(unittest.TestCase):
    def test_repeats_best_item(self):
        items = [Item("a", 3, 4), Item("b", 5, 7)]
        result = unbounded(items, 10)
        self.assertEqual(14, result.total_value)
        self.assertEqual(["b", "b"], [item.name for item in result.chosen])

    def test_mixes_items(self):
        items = [Item("a", 3, 4), Item("b", 5, 7)]
        self.assertEqual(8, unbounded(items, 7).total_value)

    def test_nothing_fits(self):
        self.assertEqual(0, unbounded([Item("a", 9, 9)], 4).total_value)

    def test_counts_repeats(self):
        items = [Item("a", 3, 4), Item("b", 5, 7)]
        self.assertEqual({"b": 2}, unbounded(items, 10).counts())

    def test_zero_capacity(self):
        result = unbounded([Item("a", 1, 5)], 0)
        self.assertEqual(0, result.total_value)
        self.assertEqual([], result.chosen)
