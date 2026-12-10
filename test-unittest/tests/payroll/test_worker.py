from unittest import TestCase
from src.payroll.worker import Woker
from datetime import datetime, timedelta

class TestWeekdayScheduledWorker(TestCase):
    """
    所定内労働者：Taroさんの勤怠時間
    出勤時間：2026-12-03 09:00
    退勤時間：2026-12-03 18:00
    休憩時間:1
    勤務日区分:平日
    """
    taro = Woker(
        "Taro",
        datetime(2026,12,3,9,0),
        datetime(2026,12,3,18,0),
        timedelta(hours=1),
        True
    )
    def test_total_worktime(self):
        """総合労働時間の評価"""
        self.assertEqual(self.taro.total_worktime,8.0)

    def test_scheduled_worktime(self):
        """所定内労働時間の評価"""
        self.assertEqual(self.taro.scheduled_worktime,8.0)

    def test_overtime(self):
        """所定外労働時間の評価"""
        self.assertEqual(self.taro.over_worktime,0.0)

    def test_holiday_overtime(self):
        """休日労働時間の評価"""
        self.assertEqual(self.taro.holiday_worktime,0.0)

class TestWeekdayOvertimeWorker(TestCase):
    """
    所定外労働者：Jiroさんの勤怠時間
    出勤時間：2026-12-03 08:30
    退勤時間：2026-12-03 18:30
    休憩時間:1
    勤務日区分:平日
    """
    jiro = Woker(
        "Jiro",
        datetime(2026,12,3,8,30),
        datetime(2026,12,3,18,30),
        timedelta(hours=1),
        True
    )

    def test_total_worktime(self):
        """総合労働時間の評価"""
        self.assertEqual(self.jiro.total_worktime, 9.0)

    def test_scheduled_worktime(self):
        """所定内労働時間の評価"""
        self.assertEqual(self.jiro.scheduled_worktime, 8.0)

    def test_overtime(self):
        """所定外労働時間の評価"""
        self.assertEqual(self.jiro.over_worktime, 1.0)

    def test_holiday_worktime(self):
        """休日労働時間の評価"""
        self.assertEqual(self.jiro.holiday_worktime, 0.0)

class TestHolidayWorker(TestCase):
    """
    所定外労働者：Saburoさんの勤怠時間
    出勤時間：2026-12-05 08:30
    退勤時間：2026-12-05 16:30
    休憩時間:1
    勤務日区分:休日
    """
    saburo = Woker(
        "Saburo",
        datetime(2026,12,5,8,30),
        datetime(2026,12,5,16,30),
        timedelta(hours=1),
        False
    )

    def test_total_worktime(self):
        """総合労働時間の評価"""
        self.assertEqual(self.saburo.total_worktime,7.0)

    def test_shceduled_worktime(self):
        """所定内労働時間の評価"""
        self.assertEqual(self.saburo.scheduled_worktime,0.0)

    def test_overtime(self):
        """所定外労働時間の評価"""
        self.assertEqual(self.saburo.over_worktime, 0.0)

    def test_holiday_worktime(self):
        """休日労働時間の評価"""
        self.assertEqual(self.saburo.holiday_worktime,7.0)
    