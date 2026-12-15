"""hands/build jobs listing (teeny_hands.build.ledger)."""

from __future__ import annotations

import unittest

from teeny_hands import hand
from teeny_hands.build import ledger


class ListingLimitTest(unittest.TestCase):
    def test_a_limit_that_is_not_a_positive_whole_number_is_refused(self):
        for limit in (-1, 0, "5", 2.0, True, None):
            with self.assertRaises(hand.HandError, msg=repr(limit)):
                ledger.listing(limit=limit)
