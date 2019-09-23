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
