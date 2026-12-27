import unittest
from service import paste


class Editor(unittest.TestCase):
    def test_text(self):
        self.assertEqual(paste("  text ", lambda value: None), "text")
