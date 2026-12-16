"""Switch settings spelled busy/free (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagBusyFreeTest(unittest.TestCase):
    def test_busy_and_free_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="busy"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" FREE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
