from unittest import TestCase

class TestUnitTestClass(TestCase):

    def test_raise_with(self):
        with self.assertRaises(ValueError):
            int("a")

    def test_raise_not_with(self):
        self.assertRaises(ValueError, int, "a")
        