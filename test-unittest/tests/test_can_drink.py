from unittest import TestCase
from src.can_drink import can_drink_alcohol

class TestUnitCanDrinkAlcohole(TestCase):

    def test_float(self):
        with self.assertRaises(TypeError) as e:
            can_drink_alcohol(20.5)
            print(e.exception, type(e.exception))
        self.assertEqual(str(e.exception),"整数を入力してください")

    def test_not_int(self):
        with self.assertRaises(TypeError) as e:
            can_drink_alcohol("20")
            print(e.exception, type(e.exception))
        self.assertEqual(str(e.exception),"整数以外は判定できません")

        with self.assertRaises(TypeError) as e:
            can_drink_alcohol([20])
            print(e.exception, type(e.exception))
        self.assertEqual(str(e.exception),"整数以外は判定できません")

    def test_under_20(self):
        with self.assertRaises(ValueError) as e:
            can_drink_alcohol(19)
            print(e.exception, type(e.exception))
        self.assertEqual(str(e.exception),"飲酒不可です")

    def test_minus(self):
        with self.assertRaises(ValueError) as e:
            can_drink_alcohol(-1)
            print(e.exception, type(e.exception))
        self.assertEqual(str(e.exception),"正の数を入力してください")

    def test_can_drink(self):
        self.assertEqual(can_drink_alcohol(20),"飲酒可能です")