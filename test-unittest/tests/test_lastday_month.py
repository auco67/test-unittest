from unittest import TestCase
import calendar
import datetime
from src.lastday import get_lastday, get_lastday_month

class TestLastdayMonth(TestCase):

    def test_today(self):
        today = datetime.date.today()
        lastday = calendar.monthrange(year=today.year, month=today.month)[1]
        self.assertEqual(get_lastday_month(), datetime.date(today.year, today.month, lastday))

    def test_january(self):
        lastday = 31
        self.assertEqual(get_lastday(datetime.date(2026,1,1)),lastday)

    def test_febrary(self):
        lastday = 28
        self.assertEqual(get_lastday(datetime.date(2026,2,1)),lastday)

    def test_march(self):
        lastday = 31
        self.assertEqual(get_lastday(datetime.date(2026,3,1)),lastday)

    def test_april(self):
        lastday = 30
        self.assertEqual(get_lastday(datetime.date(2026,4,1)),lastday)

    def test_may(self):
        lastday = 31
        self.assertEqual(get_lastday(datetime.date(2026,5,1)),lastday)

    def test_june(self):
        lastday = 30
        self.assertEqual(get_lastday(datetime.date(2026,6,1)),lastday)

    def test_july(self):
        lastday = 31
        self.assertEqual(get_lastday(datetime.date(2026,7,1)),lastday)

    def test_aurgust(self):
        lastday = 31
        self.assertEqual(get_lastday(datetime.date(2026,8,1)),lastday)

    def test_september(self):
        lastday = 30
        self.assertEqual(get_lastday(datetime.date(2026,9,1)),lastday)

    def test_octorber(self):
        lastday = 31
        self.assertEqual(get_lastday(datetime.date(2026,10,1)),lastday)

    def test_numbember(self):
        lastday = 30
        self.assertEqual(get_lastday(datetime.date(2026,11,1)),lastday)

    def test_december(self):
        lastday = 31
        self.assertEqual(get_lastday(datetime.date(2026,12,1)),lastday)