"""Operator handle spelled with spaces (teeny_hands.x.profile)."""

from __future__ import annotations

import unittest

from teeny_hands.x import profile


class OperatorSpacesTest(unittest.TestCase):
    def test_an_operator_with_spaces_names_the_operator(self):
        ok, why = profile.disclosure("Automated account, run by @farhan", " farhan ")
        self.assertTrue(ok, why)
        ok, why = profile.disclosure("Automated account, run by @farhan", "farhan")
        self.assertTrue(ok, why)

    def test_a_different_operator_still_warns(self):
        ok, why = profile.disclosure("Automated account, run by @farhan", " someone ")
        self.assertFalse(ok)
        self.assertIn("@someone", why)
