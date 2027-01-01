import unittest

from functions import b10bin


class TestB10Bin(unittest.TestCase):
    def test_binary_digits(self):
        self.assertEqual(b10bin(10111), 23)
        self.assertEqual(b10bin(10), 2)
        self.assertEqual(b10bin(0), 0)

    def test_invalid_digit(self):
        with self.assertRaises(ValueError):
            b10bin(1201)
