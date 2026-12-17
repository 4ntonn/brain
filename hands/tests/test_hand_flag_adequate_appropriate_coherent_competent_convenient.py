"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_adequate_and_inadequate_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="adequate"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INADEQUATE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_appropriate_and_inappropriate_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="appropriate"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INAPPROPRIATE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_coherent_and_incoherent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="coherent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INCOHERENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_competent_and_incompetent_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="competent"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INCOMPETENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_convenient_and_inconvenient_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="convenient"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" INCONVENIENT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
