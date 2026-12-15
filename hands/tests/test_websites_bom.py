"""Website list saved with a byte order mark (teeny_hands.websites)."""

from __future__ import annotations

import unittest

from teeny_hands import websites


class BomListTest(unittest.TestCase):
    def test_a_bom_before_the_first_host_reads_as_that_host(self):
        self.assertEqual(websites.parse("\ufeffexample.com\nother.example\n"), ["example.com", "other.example"])

    def test_a_bom_alone_is_still_an_empty_list(self):
        with self.assertRaises(websites.BadList):
            websites.parse("\ufeff\n")
