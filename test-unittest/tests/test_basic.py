from unittest import TestCase

def add(a:int, b:int):
    return a + b

def return_none():
    return None

class TestUnitTestCode(TestCase):

    def test_add(self):
        result = add(1, 2)
        self.assertEqual(result,3)

    def test_none(self):
        result = return_none()
        self.assertIsNone(result)

    def test_add_two(self):
        result = add(1,2)
        assert result == 3