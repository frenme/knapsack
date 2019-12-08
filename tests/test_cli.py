import contextlib
import io
import json
import os
import unittest
from unittest import mock

from helpers import remove_quietly, write_temp
from knapsack.cli import main


def run(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = main(argv)
    return code, out.getvalue()


class CliTest(unittest.TestCase):
    def setUp(self):
        self.path = write_temp("book 2 3\nlamp 3 4\nradio 4 5\n", ".txt")

    def tearDown(self):
        remove_quietly(self.path)

    def test_solves_file(self):
        code, text = run([self.path, "5"])
        self.assertEqual(0, code)
        self.assertIn("value 7", text)

    def test_bad_file_content(self):
        path = write_temp("book x 3\n", ".txt")
        try:
            code, text = run([path, "5"])
        finally:
            remove_quietly(path)
        self.assertEqual(1, code)
        self.assertIn("error:", text)

    def test_rejects_text_capacity(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as caught:
                main([self.path, "many"])
        self.assertEqual(2, caught.exception.code)

    def test_algo_option(self):
        for name in ("dp", "greedy", "brute", "bnb", "bounded"):
            code, text = run([self.path, "5", "--algo", name])
            self.assertEqual(0, code)
            self.assertIn("value 7", text)

    def test_unknown_algo(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                main([self.path, "5", "--algo", "magic"])

    def test_json_format(self):
        code, text = run([self.path, "5", "--format", "json"])
        self.assertEqual(0, code)
        self.assertEqual(7, json.loads(text)["value"])

    def test_csv_format(self):
        code, text = run([self.path, "5", "--format", "csv"])
        self.assertTrue(text.startswith("name,weight,value"))

    def test_sort_by_name(self):
        code, text = run([self.path, "7", "--sort", "name"])
        names = [line.split()[0] for line in text.split("\n")[1:4]]
        self.assertEqual(sorted(names), names)

    def test_sort_by_value_puts_best_first(self):
        code, text = run([self.path, "9", "--sort", "value"])
        first = text.split("\n")[1].split()
        self.assertEqual("radio", first[0])

    def test_quiet_prints_only_value(self):
        code, text = run([self.path, "5", "--quiet"])
        self.assertEqual(0, code)
        self.assertEqual("7\n", text)

    def test_reads_stdin(self):
        with mock.patch("sys.stdin", io.StringIO("book 2 3\nlamp 3 4\n")):
            code, text = run(["-", "5"])
        self.assertEqual(0, code)
        self.assertIn("value 7", text)

    def test_missing_file(self):
        code, text = run([self.path + ".missing", "5"])
        self.assertEqual(1, code)
        self.assertIn("error:", text)

    def test_version(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            with self.assertRaises(SystemExit) as caught:
                main(["--version"])
        self.assertEqual(0, caught.exception.code)
        self.assertIn("knapsack 0.1.0", out.getvalue())

    def test_verbose_prints_seconds(self):
        code, text = run([self.path, "5", "--verbose"])
        self.assertEqual(0, code)
        self.assertIn("seconds ", text)

    def test_no_seconds_without_verbose(self):
        code, text = run([self.path, "5"])
        self.assertNotIn("seconds", text)
