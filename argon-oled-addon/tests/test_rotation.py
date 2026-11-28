"""
Unit tests for the display rotation option
"""

import unittest

try:
    from argon_oled import rotation_to_luma
    IMPORT_OK = True
except ImportError:
    IMPORT_OK = False


@unittest.skipUnless(IMPORT_OK, "luma/PIL not installed")
class TestRotation(unittest.TestCase):

    def test_default_is_unrotated(self):
        self.assertEqual(rotation_to_luma(0), 0)
        self.assertEqual(rotation_to_luma("0"), 0)

    def test_180_maps_to_luma_rotate_2(self):
        self.assertEqual(rotation_to_luma(180), 2)
        self.assertEqual(rotation_to_luma("180"), 2)

    def test_invalid_values_fall_back_to_0(self):
        for value in (None, "", "abc", 90, 270):
            self.assertEqual(rotation_to_luma(value), 0)


if __name__ == '__main__':
    unittest.main()
