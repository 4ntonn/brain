"""The secret scan a push passes (teeny_hands.gh.secretscan)."""

from __future__ import annotations

import unittest

from teeny_hands.gh import secretscan


class CredentialsPathTest(unittest.TestCase):
    def test_a_credentials_file_is_refused_wherever_it_sits(self):
        for path in (".aws/credentials", "config/credentials", "credentials.json", "deploy/CREDENTIALS.JSON"):
            self.assertIsNotNone(secretscan.path_finding(path), path)

    def test_an_ordinary_file_is_not_refused(self):
        self.assertIsNone(secretscan.path_finding("docs/credentials-guide.md"))
