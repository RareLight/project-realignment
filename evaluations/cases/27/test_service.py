import unittest
from service import replace


class Schedule(unittest.TestCase):
    def test_hall(self):
        saved = []
        replace([("Opening", "hall")], saved.append)
        self.assertEqual(saved, [[("Opening", "hall")]])
