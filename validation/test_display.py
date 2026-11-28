import subprocess
import sys
import unittest
from pathlib import Path


class DisplayTest(unittest.TestCase):
    def test_clamps_to_inclusive_display_range(self):
        meter = Path(__file__).with_name("meter.py")
        for value, expected in ((-1, 0), (0, 0), (5, 5), (10, 10), (11, 10)):
            with self.subTest(value=value):
                result = subprocess.run(
                    [sys.executable, str(meter), str(value)],
                    check=True,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.stdout.strip(), str(expected))


if __name__ == "__main__":
    unittest.main()
