from __future__ import annotations

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "lib"))

from teeny_hands import websites  # noqa: E402


class EmptyCredentialsTest(unittest.TestCase):
    def test_empty_credentials_are_still_credentials(self):
        for url in ("https://@example.com/x", "https://:@example.com/x"):
            self.assertFalse(websites.allowed(url, ["example.com"]), url)
            self.assertEqual(websites.open_web(url), "no credentials in the URL", url)

    def test_a_plain_url_still_reads_plain(self):
        self.assertTrue(websites.allowed("https://example.com/x", ["example.com"]))
        self.assertIsNone(websites.open_web("https://example.com/x"))


if __name__ == "__main__":
    unittest.main()
