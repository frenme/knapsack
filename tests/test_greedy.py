import unittest

from knapsack.greedy import fractional, greedy
from knapsack.solver import Item


class GreedyTest(unittest.TestCase):
    def test_takes_best_ratio_first(self):
        items = [Item("a", 5, 10), Item("b", 2, 6), Item("c", 3, 5)]
        result = greedy(items, 5)
        self.assertEqual(11, result.total_value)
        self.assertEqual(["b", "c"], [item.name for item in result.chosen])

    def test_skips_items_that_do_not_fit(self):
        result = greedy([Item("big", 9, 99)], 4)
        self.assertEqual(0, result.total_value)
        self.assertEqual([], result.chosen)

    def test_rejects_negative_capacity(self):
        with self.assertRaises(ValueError):
            greedy([Item("a", 1, 1)], -1)

    def test_fractional_takes_part_of_last_item(self):
        items = [Item("a", 5, 10), Item("b", 2, 6), Item("c", 3, 5)]
        total, parts = fractional(items, 6)
        self.assertAlmostEqual(14.0, total)
        self.assertEqual("a", parts[1][0].name)
        self.assertAlmostEqual(0.8, parts[1][1])
