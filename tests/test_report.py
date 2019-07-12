import unittest

from knapsack.report import format_text
from knapsack.solver import Item, PackResult


class TextTest(unittest.TestCase):
    def test_lists_items(self):
        result = PackResult(7, [Item("a", 2, 3), Item("b", 3, 4)])
        self.assertEqual("value 7\na 2 3\nb 3 4", format_text(result))

    def test_no_items(self):
        self.assertEqual("value 0\nno items", format_text(PackResult(0, [])))
