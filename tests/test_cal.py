from unittest import TestCase
from src.cal import add, sub, multi, division, calc

class TestCalculation(TestCase):

    def test_add(self):
        result = add(1,2)
        self.assertEqual(result,3)

    def test_sub(self):
        result = sub(1,2)
        self.assertEqual(result, -1)

    def test_multi(self):
        result = multi(1,2)
        self.assertEqual(result,2)

    def test_division(self):
        result = division(1,2)
        self.assertEqual(result, 0.5)

class TestCalc(TestCase):
    def test_calc_add(self):
        add = calc("+")
        result = add(1,2,3)
        self.assertEqual(result,6)

    def test_calc_sub(self):
        sub = calc("-")
        result = sub(10,1,2,3,4)
        self.assertEqual(result, 0)

    def test_calc_multi(self):
        multi = calc("*")
        result = multi(2,4,6)
        self.assertEqual(result,48)

    def test_calc_division(self):
        division = calc("/")
        result = division(50,5,2)
        self.assertEqual(result, 5)