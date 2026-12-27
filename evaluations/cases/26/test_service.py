import unittest
from service import price


class Shipping(unittest.TestCase):
    def test_free(self):
        self.assertEqual(price(dict(zone="A", grams=500, label="Desk", cents=0)), 0)
