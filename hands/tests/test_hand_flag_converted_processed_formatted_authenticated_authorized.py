"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_converted_and_unconverted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="converted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCONVERTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_processed_and_unprocessed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="processed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPROCESSED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_formatted_and_unformatted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="formatted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFORMATTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_authenticated_and_unauthenticated_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="authenticated"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAUTHENTICATED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_authorized_and_unauthorized_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="authorized"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNAUTHORIZED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
