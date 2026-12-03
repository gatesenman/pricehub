"""Task require tags/regions given as comma-separated strings must split."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from app.core import routing as R  # noqa: E402


class RoutingCsvTagsTests(unittest.TestCase):
    def test_comma_separated_tags_split(self):
        n = R.normalize({"tags": "playwright,residential-proxy"})
        self.assertIsNotNone(n)
        self.assertEqual(n["tags"], ["playwright", "residential-proxy"])

    def test_comma_separated_regions_split(self):
        n = R.normalize({"region": "cn,hk"})
        self.assertEqual(n["region"], ["cn", "hk"])

    def test_match_node_with_csv_require_tags(self):
        labels = {"region": "cn", "tags": ["playwright", "residential-proxy"]}
        self.assertTrue(R.match(labels, {"region": "cn", "tags": "playwright,residential-proxy"}))

    def test_list_tags_unchanged(self):
        n = R.normalize({"tags": ["PlayWright"]})
        self.assertEqual(n["tags"], ["playwright"])


if __name__ == "__main__":
    unittest.main()
