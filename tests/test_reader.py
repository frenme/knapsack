import unittest

from knapsack.reader import parse_lines


class ReaderTest(unittest.TestCase):
    def test_parses_items(self):
        items = parse_lines(["# header", "", "book 2 3", "lamp 3 4"])
        self.assertEqual(["book", "lamp"], [item.name for item in items])
        self.assertEqual([2, 3], [item.weight for item in items])

    def test_reports_line_number(self):
        with self.assertRaises(ValueError) as caught:
            parse_lines(["book 2 3", "lamp x 4"])
        self.assertIn("line 2", str(caught.exception))

    def test_rejects_short_line(self):
        with self.assertRaises(ValueError):
            parse_lines(["book 2"])

    def test_reads_count_column(self):
        items = parse_lines(["book 2 3 4", "lamp 3 4"])
        self.assertEqual([4, 1], [item.count for item in items])

    def test_rejects_five_columns(self):
        with self.assertRaises(ValueError):
            parse_lines(["book 2 3 4 5"])

    def test_ignores_inline_comments(self):
        items = parse_lines(["book 2 3 # paper", "# lamp 3 4"])
        self.assertEqual(["book"], [item.name for item in items])

    def test_rejects_duplicate_names(self):
        with self.assertRaises(ValueError) as caught:
            parse_lines(["book 2 3", "book 4 5"])
        self.assertIn("duplicate", str(caught.exception))

    def test_accepts_commas(self):
        items = parse_lines(["book,2,3", "lamp, 3, 4"])
        self.assertEqual([3, 4], [item.value for item in items])
