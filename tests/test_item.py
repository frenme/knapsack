import unittest

from knapsack.solver import Item, solve


class ItemTest(unittest.TestCase):
    def test_equal_items(self):
        self.assertEqual(Item("a", 2, 3), Item("a", 2, 3))
        self.assertNotEqual(Item("a", 2, 3), Item("a", 2, 4))

    def test_hash_matches_equality(self):
        self.assertEqual(hash(Item("a", 2, 3)), hash(Item("a", 2, 3)))
        self.assertEqual(1, len(set([Item("a", 2, 3), Item("a", 2, 3)])))

    def test_not_equal_to_other_type(self):
        self.assertNotEqual(Item("a", 2, 3), "a")

    def test_ratio(self):
        self.assertEqual(1.5, Item("a", 2, 3).ratio)
        self.assertEqual(0.0, Item("b", 4, 0).ratio)

    def test_empty_name_is_rejected(self):
        with self.assertRaises(ValueError):
            solve([Item("", 1, 1)], 3)

    def test_name_must_be_text(self):
        with self.assertRaises(ValueError):
            solve([Item(5, 1, 1)], 3)
