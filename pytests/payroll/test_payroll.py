import pytest
from datetime import datetime, timedelta
from src.payroll.worker import Woker
from src.payroll.payroll import Payroll

class TestPayrollWeekdayScheduledWorker:

    @pytest.fixture
    def setUp(self):
        """
        所定内労働の場合（時給：1000円）
        氏名：Hanako
        出勤時間：2026-12-08 09:00
        退勤時間：2026-12-08 18:00
        休憩時間:1
        勤務日区分:平日
        """
        self.worker = Woker(
            name="Hanako",
            starting_time=datetime(2026,12,8,9,0),
            finishing_time=datetime(2026,12,8,18,0),
            break_time=timedelta(hours=1),
            is_weekday=True
        )
        self.payroll = Payroll(self.worker, 1000)

    def test_total_salary(self,setUp):
        """総合労働時間の賃金"""
        assert self.payroll.total_salary == 8000

    def test_scheduled_salary(self,setUp):
        """所定内労働時間の賃金"""
        assert self.payroll.scheduled_salary == 8000

    def test_overtime_salary(self,setUp):
        """所定外労働時間の賃金"""
        assert self.payroll.overtime_salary == 0

    def test_holiday_salary(self,setUp):
        """休日労働時間の賃金"""
        assert self.payroll.holiday_salary == 0

class TestPayrollWeekdayOvertimeWorker:

    @pytest.fixture
    def setUp(self):
        """
        所定外労働の場合（時給：1000円）
        氏名：Taro
        出勤時間：2026-12-08 09:00
        退勤時間：2026-12-08 20:00
        休憩時間:1
        勤務日区分:平日
        """
        self.worker = Woker(
            name="Jiro",
            starting_time=datetime(2026,12,8,9,0),
            finishing_time=datetime(2026,12,8,20,0),
            break_time=timedelta(hours=1),
            is_weekday=True
        )
        self.payroll = Payroll(self.worker, 1000)

    def test_total_salary(self,setUp):
        """総合労働時間の賃金"""
        assert self.payroll.total_salary == 10500

    def test_scheduled_salary(self,setUp):
        """所定内労働時間の賃金"""
        assert self.payroll.scheduled_salary == 8000

    def test_overtime_salary(self,setUp):
        """所定外労働時間の賃金"""
        assert self.payroll.overtime_salary == 2500

    def test_holiday_salary(self,setUp):
        """休日労働時間の賃金"""
        assert self.payroll.holiday_salary == 0

class TestPayrollHolidayWorker:

    @pytest.fixture
    def setUp(self):
        """
        休日労働の場合（時給：1000円）
        氏名：Jiro
        出勤時間：2026-12-12 09:00
        退勤時間：2026-12-12 17:00
        休憩時間:1
        勤務日区分:休日
        """
        self.worker = Woker(
            name="Jiro",
            starting_time=datetime(2026,12,12,9,0),
            finishing_time=datetime(2026,12,12,17,0),
            break_time=timedelta(hours=1),
            is_weekday=False
        )
        self.payroll = Payroll(self.worker, 1000)

    def test_total_salary(self,setUp):
        """総合労働時間の賃金"""
        assert self.payroll.total_salary == 9450

    def test_scheduled_salary(self,setUp):
        """所定内労働時間の賃金"""
        assert self.payroll.scheduled_salary == 0

    def test_overtime_salary(self,setUp):
        """所定外労働時間の賃金"""
        assert self.payroll.overtime_salary == 0

    def test_holiday_salary(self,setUp):
        """休日労働時間の賃金"""
        assert self.payroll.holiday_salary == 9450