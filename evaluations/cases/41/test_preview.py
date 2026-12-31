from pathlib import Path
import unittest

from preview import title


class Preview(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(title("Rose") + "\n", Path("fixtures/old.txt").read_text())
