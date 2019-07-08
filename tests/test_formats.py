import unittest

from helpers import remove_quietly, write_temp
from knapsack.reader import read_any, read_csv_items, read_json_items


class CsvReaderTest(unittest.TestCase):
    def test_reads_rows(self):
        path = write_temp("name,weight,value\nbook,2,3\nlamp,3,4\n", ".csv")
        try:
            items = read_csv_items(path)
        finally:
            remove_quietly(path)
        self.assertEqual(["book", "lamp"], [item.name for item in items])
        self.assertEqual([3, 4], [item.value for item in items])

    def test_reads_count_column(self):
        path = write_temp("name,weight,value,count\nbook,2,3,5\n", ".csv")
        try:
            items = read_csv_items(path)
        finally:
            remove_quietly(path)
        self.assertEqual(5, items[0].count)

    def test_rejects_bad_row(self):
        path = write_temp("name,weight,value\nbook,x,3\n", ".csv")
        try:
            with self.assertRaises(ValueError):
                read_csv_items(path)
        finally:
            remove_quietly(path)


class JsonReaderTest(unittest.TestCase):
    def test_reads_list(self):
        path = write_temp('[{"name": "book", "weight": 2, "value": 3}]', ".json")
        try:
            items = read_json_items(path)
        finally:
            remove_quietly(path)
        self.assertEqual("book", items[0].name)

    def test_rejects_object(self):
        path = write_temp('{"name": "book"}', ".json")
        try:
            with self.assertRaises(ValueError):
                read_json_items(path)
        finally:
            remove_quietly(path)

    def test_rejects_missing_field(self):
        path = write_temp('[{"name": "book", "weight": 2}]', ".json")
        try:
            with self.assertRaises(ValueError):
                read_json_items(path)
        finally:
            remove_quietly(path)


class DispatchTest(unittest.TestCase):
    def test_picks_reader_by_extension(self):
        csv_path = write_temp("name,weight,value\nbook,2,3\n", ".csv")
        json_path = write_temp('[{"name": "lamp", "weight": 3, "value": 4}]', ".json")
        text_path = write_temp("radio 4 5\n", ".txt")
        try:
            self.assertEqual("book", read_any(csv_path)[0].name)
            self.assertEqual("lamp", read_any(json_path)[0].name)
            self.assertEqual("radio", read_any(text_path)[0].name)
        finally:
            remove_quietly(csv_path)
            remove_quietly(json_path)
            remove_quietly(text_path)
