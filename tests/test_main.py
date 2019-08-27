import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class MainModuleTest(unittest.TestCase):
    def test_runs_example(self):
        path = os.path.join(ROOT, "examples", "items.txt")
        out = subprocess.check_output([sys.executable, "-m", "knapsack", path, "5"], cwd=ROOT)
        self.assertIn("value 7", out.decode("utf-8"))

    def test_bad_arguments_exit_with_two(self):
        code = subprocess.call([sys.executable, "-m", "knapsack"], cwd=ROOT, stderr=subprocess.DEVNULL)
        self.assertEqual(2, code)
