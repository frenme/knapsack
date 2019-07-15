import unittest

from knapsack.report import format_table, format_text
from knapsack.solver import Item, PackResult


class TextTest(unittest.TestCase):
    def test_lists_items(self):
        result = PackResult(7, [Item("a", 2, 3), Item("b", 3, 4)])
        self.assertEqual("value 7\na 2 3\nb 3 4", format_text(result))

    def test_no_items(self):
        self.assertEqual("value 0\nno items", format_text(PackResult(0, [])))


class TableTest(unittest.TestCase):
    def test_aligns_columns(self):
        result = PackResult(7, [Item("book", 2, 3), Item("a", 30, 4)])
        lines = format_table(result).split("\n")
        self.assertEqual("name  weight  value", lines[0])
        self.assertEqual("book  2       3", lines[1])
        self.assertEqual("a     30      4", lines[2])
        self.assertEqual("total 7", lines[3])
