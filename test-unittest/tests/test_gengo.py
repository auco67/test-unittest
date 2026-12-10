from unittest import TestCase
from src.gengo import western_calender_year_to_gengo

class TestCaseGengo(TestCase):
    def test_edo_before(self):
        self.assertEqual(western_calender_year_to_gengo(1500),"江戸以前")

    def test_meiji(self):
        self.assertEqual(western_calender_year_to_gengo(1868),"明治1年")
        self.assertEqual(western_calender_year_to_gengo(1911),f"明治{1911-1867}年")

    def test_taisho(self):
        self.assertEqual(western_calender_year_to_gengo(1912),f"大正{1912-1911}年")
        self.assertEqual(western_calender_year_to_gengo(1925),f"大正{1925-1911}年")

    def test_showa(self):
        self.assertEqual(western_calender_year_to_gengo(1926),f"昭和{1926-1925}年")
        self.assertEqual(western_calender_year_to_gengo(1988),f"昭和{1988-1925}年")

    def test_heisei(self):
        self.assertEqual(western_calender_year_to_gengo(1989),f"平成{1989-1988}年")
        self.assertEqual(western_calender_year_to_gengo(2018),f"平成{2018-1988}年")

    def test_reiwa(self):
        self.assertEqual(western_calender_year_to_gengo(2019),f"令和{2019-2018}年")
        self.assertEqual(western_calender_year_to_gengo(2026),f"令和{2026-2018}年")