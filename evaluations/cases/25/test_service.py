import unittest
from service import standings


class Race(unittest.TestCase):
    def test_order(self):
        runners = [{"name": "Jay", "laps": [4, 5], "best": 4},
                   {"name": "Lee", "laps": [3, 4], "best": 3}]
        self.assertEqual(standings(runners), ["Lee", "Jay"])
