import json
import unittest

from knapsack.report import format_csv, format_json, format_table, format_text, format_usage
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


class JsonTest(unittest.TestCase):
    def test_round_trip(self):
        result = PackResult(7, [Item("a", 2, 3), Item("b", 3, 4)])
        data = json.loads(format_json(result))
        self.assertEqual(7, data["value"])
        self.assertEqual(5, data["weight"])
        self.assertEqual(["a", "b"], [row["name"] for row in data["items"]])


class CsvTest(unittest.TestCase):
    def test_header_and_rows(self):
        result = PackResult(7, [Item("a", 2, 3), Item("b", 3, 4)])
        self.assertEqual("name,weight,value\na,2,3\nb,3,4", format_csv(result))

    def test_only_header_without_items(self):
        self.assertEqual("name,weight,value", format_csv(PackResult(0, [])))


class UsageTest(unittest.TestCase):
    def test_percent(self):
        result = PackResult(7, [Item("a", 2, 3), Item("b", 3, 4)])
        self.assertEqual("weight 5 of 10 (50%)", format_usage(result, 10))

    def test_zero_capacity(self):
        self.assertEqual("weight 0 of 0", format_usage(PackResult(0, []), 0))
