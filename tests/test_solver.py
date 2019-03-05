import unittest

from knapsack.solver import Item, solve


class SolverTest(unittest.TestCase):
    def test_picks_best_pair(self):
        items = [Item("a", 2, 3), Item("b", 3, 4), Item("c", 4, 5)]
        result = solve(items, 5)
        self.assertEqual(7, result.total_value)
        names = []
        for item in result.chosen:
            names.append(item.name)
        self.assertEqual(["a", "b"], names)

    def test_skips_too_heavy(self):
        items = [Item("big", 9, 100), Item("small", 2, 3)]
        result = solve(items, 4)
        self.assertEqual(3, result.total_value)
        self.assertEqual("small", result.chosen[0].name)

    def test_negative_weight(self):
        with self.assertRaises(ValueError):
            solve([Item("x", -1, 5)], 3)

    def test_negative_capacity(self):
        with self.assertRaises(ValueError):
            solve([Item("x", 1, 1)], -2)

    def test_empty_list(self):
        result = solve([], 4)
        self.assertEqual(0, result.total_value)
        self.assertEqual([], result.chosen)


if __name__ == "__main__":
    unittest.main()
