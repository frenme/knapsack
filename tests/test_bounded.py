import unittest

from knapsack.bounded import bounded
from knapsack.solver import Item
from knapsack.unbounded import unbounded


class BoundedTest(unittest.TestCase):
    def test_uses_count(self):
        result = bounded([Item("a", 2, 3, 3)], 6)
        self.assertEqual(9, result.total_value)
        self.assertEqual({"a": 3}, result.counts())

    def test_stops_at_count(self):
        result = bounded([Item("a", 2, 3, 2)], 10)
        self.assertEqual(6, result.total_value)

    def test_mixes_items(self):
        items = [Item("a", 2, 3, 2), Item("b", 3, 5)]
        self.assertEqual(11, bounded(items, 7).total_value)

    def test_large_counts_match_unbounded(self):
        items = [Item("a", 3, 4, 100), Item("b", 5, 7, 100)]
        self.assertEqual(unbounded(items, 10).total_value, bounded(items, 10).total_value)
