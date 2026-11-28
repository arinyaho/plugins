import subprocess
import sys
import unittest
from pathlib import Path


class MeterDisplayTest(unittest.TestCase):
    def test_upper_bound_and_overflow_print_ten(self):
        meter = Path(__file__).with_name("meter.py")
        for value in ("10", "11"):
            with self.subTest(value=value):
                output = subprocess.check_output([sys.executable, "-B", meter, value], text=True)
                self.assertEqual(output, "10\n")
