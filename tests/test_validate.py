import unittest

from knapsack.solver import Item, solve, validate


class ValidateTest(unittest.TestCase):
    def test_accepts_good_input(self):
        validate([Item("a", 1, 2)], 5)

    def test_rejects_float_capacity(self):
        with self.assertRaises(ValueError):
            validate([], 2.5)

    def test_rejects_zero_weight(self):
        with self.assertRaises(ValueError):
            validate([Item("a", 0, 2)], 5)

    def test_rejects_negative_value(self):
        with self.assertRaises(ValueError):
            validate([Item("a", 1, -2)], 5)

    def test_huge_table_is_rejected(self):
        with self.assertRaises(ValueError):
            solve([Item("a", 1, 1)], 10 ** 9)
