import unittest

from knapsack import tools
from knapsack.solver import Item

ITEMS = [Item("a", 2, 3), Item("b", 3, 4), Item("c", 4, 5)]


class CapacitiesTest(unittest.TestCase):
    def test_values_for_capacities(self):
        self.assertEqual([0, 7, 4], tools.values_for_capacities(ITEMS, [0, 5, 3]))

    def test_empty_capacities(self):
        self.assertEqual([], tools.values_for_capacities(ITEMS, []))

    def test_negative_capacity(self):
        with self.assertRaises(ValueError):
            tools.values_for_capacities(ITEMS, [3, -1])


class MinWeightTest(unittest.TestCase):
    def test_smallest_weight_for_target(self):
        self.assertEqual(5, tools.min_weight_for_value(ITEMS, 7))
        self.assertEqual(6, tools.min_weight_for_value(ITEMS, 8))
        self.assertEqual(9, tools.min_weight_for_value(ITEMS, 12))

    def test_target_too_high(self):
        self.assertIsNone(tools.min_weight_for_value(ITEMS, 13))

    def test_zero_target(self):
        self.assertEqual(0, tools.min_weight_for_value(ITEMS, 0))
