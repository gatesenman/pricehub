"""collect.parsing.num must parse fullwidth digits and decimals."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from app.domains.collect.parsing import num  # noqa: E402


class NumFullwidthTests(unittest.TestCase):
    def test_fullwidth_integer(self):
        self.assertEqual(num("１２３"), 123.0)

    def test_fullwidth_decimal(self):
        self.assertEqual(num("１２８．５"), 128.5)

    def test_ascii_still_works(self):
        self.assertEqual(num("1,234.50"), 1234.5)
        self.assertIsNone(num(None))


if __name__ == "__main__":
    unittest.main()
