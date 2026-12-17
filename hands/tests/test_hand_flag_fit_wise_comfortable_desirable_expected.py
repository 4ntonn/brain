"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_fit_and_unfit_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="fit"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNFIT "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_wise_and_unwise_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="wise"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNWISE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_comfortable_and_uncomfortable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="comfortable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOMFORTABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_desirable_and_undesirable_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="desirable"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNDESIRABLE "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_expected_and_unexpected_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="expected"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNEXPECTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
