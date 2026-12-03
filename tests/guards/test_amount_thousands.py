"""amount() must accept thousands separators and leading currency symbols."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from app.core.price_input import amount  # noqa: E402


class AmountThousandsTests(unittest.TestCase):
    def test_us_thousands_separator(self):
        self.assertEqual(amount("1,234.56"), 1234.56)

    def test_yen_and_dollar_prefixes(self):
        self.assertEqual(amount("¥1,234"), 1234.0)
        self.assertEqual(amount("$12.50"), 12.5)

    def test_european_thousands_and_decimal(self):
        self.assertEqual(amount("€1.234,56"), 1234.56)

    def test_invalid_still_rejected(self):
        with self.assertRaises(ValueError):
            amount("not-a-price")
        with self.assertRaises(ValueError):
            amount(True)


if __name__ == "__main__":
    unittest.main()
