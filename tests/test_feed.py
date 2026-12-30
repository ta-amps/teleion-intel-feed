import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import validate_feed  # noqa: E402


class TestTeleionIntelFeed(unittest.TestCase):
    def test_feed_passes_full_validation(self):
        result = validate_feed.validate_feed()
        self.assertTrue(result["ok"], f"Feed validation failed: {result['errors']}")
        self.assertGreaterEqual(result["count"], 3)
        self.assertLessEqual(result["count"], 2000)

    def test_all_reports_exist_and_non_empty(self):
        reports = sorted((ROOT / "reports").glob("*.md"))
        self.assertGreaterEqual(len(reports), 3)
        for rp in reports:
            self.assertGreater(rp.stat().st_size, 500, f"Report too small: {rp.name}")

    def test_mit_license_present(self):
        lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", lic)
        self.assertIn("Copyright (c) 2026 ta-amps", lic)


if __name__ == "__main__":
    unittest.main()
