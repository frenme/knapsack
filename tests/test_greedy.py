import unittest

from helpers import random_items
from knapsack.greedy import fractional, greedy
from knapsack.solver import Item, solve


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

    def test_fractional_is_never_below_exact(self):
        for seed in range(30):
            items = random_items(seed, 9)
            for capacity in (3, 7, 12, 20):
                total, parts = fractional(items, capacity)
                self.assertTrue(total + 1e-9 >= solve(items, capacity).total_value)

    def test_equal_ratios_go_by_name(self):
        items = [Item("b", 2, 4), Item("a", 3, 6)]
        result = greedy(items, 3)
        self.assertEqual(["a"], [item.name for item in result.chosen])
        self.assertEqual(6, result.total_value)
