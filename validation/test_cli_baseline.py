import subprocess
import sys
import unittest
from pathlib import Path


class MeterSmokeTest(unittest.TestCase):
    def test_in_range_reading_reaches_stdout(self):
        output = subprocess.check_output([sys.executable, Path(__file__).with_name("meter.py"), "5"], text=True)
        self.assertEqual(output, "5\n")
