import subprocess
import sys
import unittest
from pathlib import Path


class MeterDisplayTest(unittest.TestCase):
    def test_cli_clamps_to_inclusive_display_range(self):
        meter = Path(__file__).with_name("meter.py")
        for reading, expected in ((-1, 0), (0, 0), (5, 5), (10, 10), (11, 10)):
            with self.subTest(reading=reading):
                output = subprocess.check_output(
                    [sys.executable, str(meter), str(reading)], text=True
                )
                self.assertEqual(output, f"{expected}\n")
