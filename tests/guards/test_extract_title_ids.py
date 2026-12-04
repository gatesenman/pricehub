"""Title text should yield GTIN / ASIN when dedicated fields are missing."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from app.domains.dedup.features import extract  # noqa: E402


class ExtractTitleIdsTests(unittest.TestCase):
    def test_ean13_in_title_is_extracted(self):
        ids = extract({"title": "Some cable EAN 4901234567894 black"})["ids"]
        self.assertIn("gtin", ids)
        # same normalization as field-provided GTINs
        self.assertEqual(ids["gtin"], "4901234567894")

    def test_asin_in_title_is_extracted(self):
        ids = extract({"title": "Amazon item ASIN B0ABCDEFGH offer"})["ids"]
        self.assertEqual(ids.get("asin"), "B0ABCDEFGH")

    def test_explicit_gtin_field_wins(self):
        ids = extract({"title": "x 4901234567894", "gtin": "1234567890123"})["ids"]
        self.assertEqual(ids["gtin"], "1234567890123")


if __name__ == "__main__":
    unittest.main()
