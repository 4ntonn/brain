from __future__ import annotations

import sys
import tomllib
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "bin" / "lib"))
import inbound_config  # noqa: E402


class TomlStrTest(unittest.TestCase):
    def test_del_and_c1_controls_round_trip_through_toml(self):
        value = "a\x7f\x85b"
        self.assertEqual(tomllib.loads("x = " + inbound_config._toml_str(value)), {"x": value})

    def test_a_plain_string_is_unchanged(self):
        self.assertEqual(tomllib.loads("x = " + inbound_config._toml_str("hello")), {"x": "hello"})


if __name__ == "__main__":
    unittest.main()
