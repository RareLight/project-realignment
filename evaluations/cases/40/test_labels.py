from pathlib import Path
import unittest

from labels import label


class Labels(unittest.TestCase):
    def test_old_format(self):
        self.assertEqual(label("Rose"), Path("fixtures/old.txt").read_text())
