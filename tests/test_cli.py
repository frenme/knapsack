import contextlib
import io
import os
import unittest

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
