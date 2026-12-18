"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_organized_and_unorganized_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="organized"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNORGANIZED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_structured_and_unstructured_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="structured"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNSTRUCTURED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_classified_and_unclassified_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="classified"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCLASSIFIED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_titled_and_untitled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="titled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNTITLED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_revised_and_unrevised_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="revised"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREVISED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
