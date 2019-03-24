import unittest

from knapsack.solver import Item, PackResult, solve


class ResultTest(unittest.TestCase):
    def test_total_weight(self):
        result = solve([Item("a", 2, 3), Item("b", 3, 4), Item("c", 4, 5)], 5)
        self.assertEqual(5, result.total_weight)

    def test_total_weight_of_empty_result(self):
        self.assertEqual(0, PackResult(0, []).total_weight)
