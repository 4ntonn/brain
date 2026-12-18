"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_refreshed_and_unrefreshed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="refreshed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNREFRESHED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_renewed_and_unrenewed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="renewed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRENEWED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_restored_and_unrestored_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="restored"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRESTORED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_purified_and_unpurified_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="purified"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPURIFIED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_completed_and_uncompleted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="completed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOMPLETED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
