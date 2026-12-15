"""Website list hosts with a trailing dot (teeny_hands.websites)."""

from __future__ import annotations

import unittest

from teeny_hands import websites


class TrailingDotTest(unittest.TestCase):
    def test_a_trailing_dot_host_reads_as_that_host(self):
        self.assertEqual(websites.parse("example.com.\nother.example\n"), ["example.com", "other.example"])
        self.assertTrue(websites.allowed("https://example.com./page", websites.parse("example.com.\n")))

    def test_a_double_trailing_dot_is_still_refused(self):
        with self.assertRaises(websites.BadList):
            websites.parse("example.com..\n")
