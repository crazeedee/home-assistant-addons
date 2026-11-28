"""
Unit tests for parsing the configured screen list
"""

import unittest

try:
    from argon_oled import parse_screen_list, DEFAULT_SCREENS
    IMPORT_OK = True
except ImportError:
    IMPORT_OK = False


@unittest.skipUnless(IMPORT_OK, "luma/PIL not installed")
class TestScreenList(unittest.TestCase):

    def test_keeps_order(self):
        self.assertEqual(parse_screen_list("clock cpu ip"), ["clock", "cpu", "ip"])

    def test_drops_removed_screens(self):
        self.assertEqual(parse_screen_list("logo qr clock credits logo1v5 ram"), ["clock", "ram"])

    def test_falls_back_to_default_when_empty(self):
        self.assertEqual(parse_screen_list("logo qr"), DEFAULT_SCREENS.split())
        self.assertEqual(parse_screen_list(""), DEFAULT_SCREENS.split())


if __name__ == '__main__':
    unittest.main()
