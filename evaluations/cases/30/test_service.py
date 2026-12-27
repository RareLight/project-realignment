import unittest
from service import Counter


class Deliveries(unittest.TestCase):
    def test_repeat(self):
        counter = Counter()
        counter.receive(4, 3)
        self.assertEqual(counter.receive(4, 3), 3)
