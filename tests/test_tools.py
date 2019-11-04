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


class SubsetSumTest(unittest.TestCase):
    def test_reachable_sums(self):
        numbers = [3, 34, 4, 12, 5, 2]
        self.assertTrue(tools.can_make(numbers, 9))
        self.assertFalse(tools.can_make(numbers, 30))

    def test_empty_set(self):
        self.assertTrue(tools.can_make([], 0))
        self.assertFalse(tools.can_make([], 1))

    def test_negative_number(self):
        with self.assertRaises(ValueError):
            tools.can_make([1, -2], 1)


class PartitionTest(unittest.TestCase):
    def test_can_split(self):
        self.assertTrue(tools.can_split([1, 5, 11, 5]))

    def test_cannot_split(self):
        self.assertFalse(tools.can_split([1, 2, 5]))
        self.assertFalse(tools.can_split([1, 2, 4]))


class ExactFillTest(unittest.TestCase):
    def test_fills_exactly(self):
        items = [Item("a", 2, 3), Item("b", 3, 4)]
        self.assertEqual(7, tools.solve_exact(items, 5))
        self.assertEqual(4, tools.solve_exact(items, 3))

    def test_cannot_fill(self):
        items = [Item("a", 2, 3), Item("b", 3, 4)]
        self.assertIsNone(tools.solve_exact(items, 4))

    def test_zero_capacity(self):
        self.assertEqual(0, tools.solve_exact([Item("a", 2, 3)], 0))


class LimitTest(unittest.TestCase):
    def test_limits_item_count(self):
        self.assertEqual(0, tools.best_with_limit(ITEMS, 9, 0))
        self.assertEqual(5, tools.best_with_limit(ITEMS, 9, 1))
        self.assertEqual(9, tools.best_with_limit(ITEMS, 9, 2))
        self.assertEqual(12, tools.best_with_limit(ITEMS, 9, 3))

    def test_negative_limit(self):
        with self.assertRaises(ValueError):
            tools.best_with_limit(ITEMS, 9, -1)


class TableTest(unittest.TestCase):
    def test_rows(self):
        table = tools.build_table([Item("a", 2, 3), Item("b", 3, 4)], 5)
        self.assertEqual([0, 0, 0, 0, 0, 0], table[0])
        self.assertEqual([0, 0, 3, 3, 3, 3], table[1])
        self.assertEqual([0, 0, 3, 4, 4, 7], table[2])

    def test_no_items(self):
        self.assertEqual([[0, 0, 0]], tools.build_table([], 2))


class ExplainTest(unittest.TestCase):
    def test_takes_both(self):
        items = [Item("a", 2, 3), Item("b", 3, 4)]
        self.assertEqual(["take a", "take b"], tools.explain(items, 5))

    def test_skips_lighter_value(self):
        items = [Item("a", 2, 3), Item("b", 3, 4)]
        self.assertEqual(["skip a", "take b"], tools.explain(items, 3))


class LightestTest(unittest.TestCase):
    def test_finds_lightest(self):
        self.assertEqual("a", tools.lightest(ITEMS).name)

    def test_first_wins_on_tie(self):
        items = [Item("x", 2, 1), Item("y", 2, 9)]
        self.assertEqual("x", tools.lightest(items).name)

    def test_empty_list(self):
        self.assertIsNone(tools.lightest([]))


class FitTest(unittest.TestCase):
    def test_drops_heavy_items(self):
        self.assertEqual(["a", "b"], [item.name for item in tools.fit_items(ITEMS, 3)])

    def test_nothing_fits(self):
        self.assertEqual([], tools.fit_items(ITEMS, 1))
