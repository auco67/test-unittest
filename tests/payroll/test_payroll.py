from unittest import TestCase
from datetime import datetime, timedelta
from src.payroll.worker import Woker
from src.payroll.payroll import Payroll

class TestPayrollWeekdayScheduledWorker(TestCase):
    """
    所定内労働の場合（時給：1000円）
    氏名：Hanako
    出勤時間：2026-12-08 09:00
    退勤時間：2026-12-08 18:00
    休憩時間:1
    勤務日区分:平日
    """
    worker = Woker(
        "Hanako",
        datetime(2026,12,8,9,0),
        datetime(2026,12,8,18,0),
        timedelta(hours=1),
        True
    )
    payroll = Payroll(worker, 1000)

    def test_scheduled_salary(self):
        """総合労働時間の賃金"""
        self.assertEqual(self.payroll.scheduled_salary, 8000)

    def test_overtime_salary(self):
        """所定内労働時間の賃金"""
        self.assertEqual(self.payroll.overtime_salary,0)

    def test_holiday_salary(self):
        """所定外労働時間の賃金"""
        self.assertEqual(self.payroll.holiday_salary,0)

    def test_total_salary(self):
        """休日労働時間の賃金"""
        self.assertEqual(self.payroll.total_salary,8000)

class TestPayrollWeekdayOvertimeWorker(TestCase):
    """
    所定外労働の場合（時給：1000円）
    氏名：Taro
    出勤時間：2026-12-08 09:00
    退勤時間：2026-12-08 20:00
    休憩時間:1
    勤務日区分:平日
    """
    worker = Woker(
        "Taro",
        datetime(2026,12,8,9,0),
        datetime(2026,12,8,20,0),
        timedelta(hours=1),
        True
    )
    payroll = Payroll(worker, 1000)

    def test_scheduled_salary(self):
        """所定内労働時間の賃金"""
        self.assertEqual(self.payroll.scheduled_salary,8000)

    def test_overtime_salary(self):
        """所定外労働時間の賃金"""
        self.assertEqual(self.payroll.overtime_salary, 2500)

    def test_holiday_salary(self):
        """休日労働時間の賃金"""
        self.assertEqual(self.payroll.holiday_salary,0)

    def test_total_salary(self):
        """総合労働時間の賃金"""
        self.assertEqual(self.payroll.total_salary,10500)

class TestPayrollHolidayWorker(TestCase):
    """
    休日労働の場合（時給：1000円）
    氏名：Jiro
    出勤時間：2026-12-12 09:00
    退勤時間：2026-12-12 17:00
    休憩時間:1
    勤務日区分:休日
    """
    worker = Woker(
        "Jiro",
        datetime(2026,12,12,9,0),
        datetime(2026,12,12,17,0),
        timedelta(hours=1),
        False
    )
    payroll = Payroll(worker, 1000)

    def test_scheduled_salary(self):
        """所定内労働時間の賃金"""
        self.assertEqual(self.payroll.scheduled_salary,0)

    def test_overtime_salary(self):
        """所定外労働時間の賃金"""
        self.assertEqual(self.payroll.overtime_salary,0)

    def test_holiday_salary(self):
        """休日労働時間の賃金"""
        self.assertEqual(self.payroll.holiday_salary,9450)

    def test_total_salary(self):
        """総合労働時間の賃金"""
        self.assertEqual(self.payroll.total_salary, 9450)