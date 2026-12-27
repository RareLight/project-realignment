import unittest
from service import strip


class Printer(unittest.TestCase):
    def test_strip(self):
        self.assertEqual(strip(["03", "7"]), "03,7")
