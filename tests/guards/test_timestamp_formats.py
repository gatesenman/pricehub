"""timestamp() must accept slash dates and unix epoch seconds/millis."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from app.core.price_input import timestamp  # noqa: E402


class TimestampFormatTests(unittest.TestCase):
    def test_slash_datetime(self):
        self.assertEqual(timestamp("2024/01/15 14:30:00"), "2024-01-15 14:30:00")

    def test_unix_seconds_utc(self):
        self.assertEqual(timestamp("1704067200"), "2024-01-01 00:00:00")

    def test_unix_millis_utc(self):
        self.assertEqual(timestamp("1704067200000"), "2024-01-01 00:00:00")

    def test_iso_z_still_works(self):
        self.assertEqual(timestamp("2026-01-02T08:00:00+08:00"), "2026-01-02 00:00:00")


if __name__ == "__main__":
    unittest.main()
