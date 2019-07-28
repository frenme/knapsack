import unittest

from knapsack.solver import Item, PackResult, solve


class ResultTest(unittest.TestCase):
    def test_total_weight(self):
        result = solve([Item("a", 2, 3), Item("b", 3, 4), Item("c", 4, 5)], 5)
        self.assertEqual(5, result.total_weight)

    def test_total_weight_of_empty_result(self):
        self.assertEqual(0, PackResult(0, []).total_weight)

    def test_repr(self):
        result = PackResult(7, [Item("a", 2, 3), Item("b", 3, 4)])
        self.assertEqual("PackResult(7, ['a', 'b'])", repr(result))

    def test_counts_repeated_items(self):
        item = Item("a", 2, 3)
        result = PackResult(6, [item, item, Item("b", 1, 1)])
        self.assertEqual({"a": 2, "b": 1}, result.counts())

    def test_leftover(self):
        result = PackResult(7, [Item("a", 2, 3), Item("b", 3, 4)])
        self.assertEqual(5, result.leftover(10))
        self.assertEqual(0, result.leftover(5))
