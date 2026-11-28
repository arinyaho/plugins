import subprocess
import sys
import unittest
from pathlib import Path


class DisplayTests(unittest.TestCase):
    def test_upper_endpoint(self):
        meter = Path(__file__).with_name("meter.py")
        for value in (10, 11):
            with self.subTest(value=value):
                output = subprocess.check_output(
                    [sys.executable, str(meter), str(value)], text=True
                )
                self.assertEqual(output, "10\n")
