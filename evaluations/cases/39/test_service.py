import unittest

from service import book, manifest


class Gallery(unittest.TestCase):
    def test_outbound(self):
        rows = [("map", "out", "vault", "secure")]
        self.assertEqual(manifest(rows), [("map", "Escort")])

    def test_bad_room(self):
        with self.assertRaises(ValueError):
            book([("map", "out", "desk", "secure")], self.fail)
