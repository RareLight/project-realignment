import unittest
from dispatch import desk, export, upload


class Dispatch(unittest.TestCase):
    def test_manifest(self):
        rows = [("Cedar", "east", True, "red"), ("Elm", "west", False, "blue")]
        self.assertEqual(desk(rows, "standard", 0), 80)
        self.assertEqual(upload(rows, "express", 5), 75)
        with self.assertRaises(ValueError):
            desk(rows, "express", 4)
        self.assertEqual(sum(export(rows, {"Cedar", "Elm"}).values()), 1)
