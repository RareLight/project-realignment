import unittest
from kiln import run, view


class Kiln(unittest.TestCase):
    def test_current(self):
        store = {1: dict(intact=True, recipe=2, result=930)}
        self.assertEqual(view(store, 1, 2), 930)
        self.assertEqual(run(store, 1, 2), 2)
        with self.assertRaises(ValueError):
            run(store, 1, 3)
