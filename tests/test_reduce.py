import unittest

from knapsack.solver import Item, reduce_weights, solve


class ReduceWeightsTest(unittest.TestCase):
    def test_divides_common_factor(self):
        items = [Item("a", 4, 3), Item("b", 6, 5)]
        scaled, small = reduce_weights(items, 10)
        self.assertEqual([2, 3], [item.weight for item in scaled])
        self.assertEqual(["a", "b"], [item.name for item in scaled])
        self.assertEqual(5, small)

    def test_keeps_items_without_common_factor(self):
        items = [Item("a", 2, 3), Item("b", 3, 5)]
        scaled, small = reduce_weights(items, 5)
        self.assertEqual([2, 3], [item.weight for item in scaled])
        self.assertEqual(5, small)

    def test_solve_with_big_weights(self):
        items = [Item("a", 2000, 3), Item("b", 3000, 4)]
        result = solve(items, 5000)
        self.assertEqual(7, result.total_value)
        self.assertEqual(["a", "b"], [item.name for item in result.chosen])
        self.assertEqual(5000, result.total_weight)
