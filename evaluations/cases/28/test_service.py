import unittest
from service import split


class Stock(unittest.TestCase):
    def test_totals(self):
        for share in range(101):
            east, west = split(137, share)
            self.assertEqual(east + west, 137)
