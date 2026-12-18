"""Switch settings spelled as five plain pairs (teeny_hands.hand)."""

from __future__ import annotations

import unittest
from unittest import mock

from teeny_hands import hand


class FlagPlainPairsTest(unittest.TestCase):
    def test_encrypted_and_unencrypted_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="encrypted"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNENCRYPTED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_compressed_and_uncompressed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="compressed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOMPRESSED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_rendered_and_unrendered_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="rendered"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNRENDERED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_compiled_and_uncompiled_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="compiled"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNCOMPILED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_parsed_and_unparsed_read_as_named(self):
        with mock.patch.object(hand, "setting", return_value="parsed"):
            self.assertTrue(hand.flag("SWITCH", False))
        with mock.patch.object(hand, "setting", return_value=" UNPARSED "):
            self.assertFalse(hand.flag("SWITCH", True))

    def test_an_unrecognised_value_still_keeps_the_default(self):
        with mock.patch.object(hand, "setting", return_value="maybe"):
            self.assertTrue(hand.flag("SWITCH", True))
            self.assertFalse(hand.flag("SWITCH", False))
